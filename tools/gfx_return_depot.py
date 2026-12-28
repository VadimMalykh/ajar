"""MAP28's pictures for stage 3, the depot (tools/map_return_depot.py names them; PLAN.md, "MAP28, stage 3: the depot,
as built"). gfx_return.make calls make(out). Everything here is drawn as the night lab's (tools/gfx_night.py) and MAP22's
depot are: nothing new in kind.
  sprites AJNG / AJNS / AJNO <f>  the halt's clock at the hours night.zs AjarNight.FACES has after the night lab's
                 fourteen and stage 2's two (O 23.45 and P 22.00, drawn by tools/gfx_return_hill.py): Q 18.00
                 (FITTERS' last; FACES_MORE below), R 4.00 (LINE 5's first, the last part): going, stopped, NOW.
  sprites AJNP / AJNQ H  FITTERS 5.00-18.00, the bay's hour plate (night.zs PLATES[7]): THEN, NOW. LINE 4 and LINE N4
                 are the night lab's own plates (A and B: the same names and hours).
  AJ28DSV  64 by 96   the night shelter's shelves THEN: three boards on uprights, the night crew's supplies on them
  AJ28DSW  64 by 96   the same NOW: bare, a tin or two, dust, a board down
  AJ28DRK  64 by 112  the fitters' rack: steel uprights, hinges, handles, a leaf's fittings in boxes
The leaf store (make_store, 2026-12-10; PLAN.md, "MAP28: the leaf store, as built (2026-12-10)"):
  AJ28DLK  64 by 112  the leaf rack's side: uprights and leaves stood on edge in it
  AJ28DLT  64 by 64   its top, texture and flat: the leaves' edges between the uprights
  AJ28DLU  64 by 32   the rack fallen NOW: bent uprights, a leaf's corner, rust
  AJ28DBA  64 by 80   the partition's window bars (transparent between them; mid texture)
  AJ28DSH  96 by 160  the roller shutter from the shop: a lime-washed head with the enamel plate LEAF STORE, slats
  AJ28DSI  96 by 160  the same from the store: the roller's housing, slats
  AJ28DCH  32 by 160  the shutter's hand chain on the store's face of the partition
The last part, "The last bus" by the clock (make_last; tools/map_return_square.py):
  AJ28DN4  64 by 48   door 4's route plate on the 10: N4, 23.30-4.30 (MAP22's door 4 is blank)
  AJ28DN5  64 by 48   door 5's: 5 ВОКЗАЛ, 4.00-23.10
  AJ28DT4  64 by 128  the shelter's timetable on look 1's steel: the eight lines and their hours, N4's and 5's in
                      red (patch AJ28DT4H at twice the size, textures.txt)
  AJ28DBB  64 by 128  the brass door from the stair: its leaf on the passage's wall, no plate over it
  sprites AJJSF0..AJJSI0  the stop's post at 4.00, 4.30, 23.10, 23.30 (map28depot.zs sets the post's face to the
                      stop's clock: E 23.45 is the first version's)
  AJ28DKP  64 by 128  the kiosk's shut front with the 13th's paper (patch AJ28DKPH at twice the size, textures.txt)
  sprite AJJSE0       the stop's post THEN, look 1, its clock at a quarter to twelve (town.zs AjarTownStand args[0] 5)
  AJ28DBD  64 by 128  the shelter's brass door, look 1's (LINE 6 over it): MAP22 THEN's picture, lock plates 3 and 4 and all
  AJ28DMD  64 by 128  the museum's door from the square, AJQMD1's with the plain room door's leaf (no lock plate 1)
"""
import math
import random

import gfx_night as GN
from gfx import Img, shade, text, digit, unpng
import map_night
from map_return_depot import HOURS, LINES, hm

# night.zs AjarNight.FACES after the lab's fourteen: stage 2's two (gfx_return_hill.FACES_MORE, drawn there), then stage 3's
from gfx_return_hill import FACES_MORE as FACES_HILL       # noqa: E402
FACES_MORE = [18 * 60, 4 * 60]                  # 18.00, FITTERS' last; 4.00, LINE 5's first (the last part)
PLATE = 7                                       # night.zs PLATES[7], "FITTERS"

WOOD = (112, 84, 56)
STEEL = (88, 92, 96)


def shelves(now):
    im = Img(64, 96, (30, 26, 22))
    rnd = random.Random(2851 if not now else 2852)
    back = (46, 40, 34) if not now else (40, 38, 36)
    im.rect(0, 0, 64, 96, back)
    for x in (0, 60):
        im.rect(x, 0, x + 4, 96, shade(WOOD, 0.8 if not now else 0.55))      # the uprights
    boards = (4, 36, 68)
    for k, y in enumerate(boards):
        if now and k == 1:
            for i in range(30):                                              # NOW: the middle board down, aslant
                im.rect(4 + i * 2, y + 10 + i // 3, 6 + i * 2, y + 14 + i // 3, shade(WOOD, 0.45))
            continue
        im.rect(4, y + 24, 60, y + 28, shade(WOOD, 0.95 if not now else 0.6))
        x = 6
        while x < 56:                                                        # what stands on it
            w = rnd.randint(6, 12)
            h = rnd.randint(8, 20)
            if now and rnd.random() < 0.7:
                x += w + 2
                continue
            c = rnd.choice(((150, 40, 36), (60, 96, 140), (176, 160, 120), (90, 120, 70), (200, 200, 190)))
            c = shade(c, 0.85) if not now else shade(c, 0.45)
            top = y + 24 - h
            im.rect(x, top, min(x + w, 58), y + 24, c)
            im.rect(x, top, min(x + w, 58), top + 2, shade(c, 1.25))         # a lid, a label's edge
            if w > 8 and h > 12:
                im.rect(x + 2, top + 5, min(x + w, 58) - 2, top + 9, shade(c, 0.6))
            x += w + rnd.randint(1, 3)
    if now:                                                                  # forty years of dust
        for _ in range(140):
            im.set(rnd.randint(0, 63), rnd.randint(0, 95), (96, 92, 84))
    im.noise(4, 2853 if now else 2854)
    return im


def rack():
    im = Img(64, 112, (34, 34, 36))
    rnd = random.Random(2855)
    for x in (0, 30, 60):
        im.rect(x, 0, x + 4, 112, STEEL)                                     # the uprights
        for y in range(4, 112, 8):
            im.set(x + 1, y, (40, 40, 44))                                   # their holes
            im.set(x + 2, y, (40, 40, 44))
    for y in (6, 40, 76, 108):
        im.rect(0, y, 64, y + 3, shade(STEEL, 1.1))                          # the shelves' edges
    for y in (6, 40, 76):
        for x0 in (4, 34):
            x = x0 + 1
            while x < x0 + 25:
                kind = rnd.randint(0, 2)
                if kind == 0:                                                # a box of fittings
                    w = rnd.randint(8, 12)
                    im.rect(x, y + 34 - 16, x + w, y + 34, (128, 100, 64))
                    im.rect(x + 2, y + 34 - 12, x + w - 2, y + 34 - 9, (200, 196, 180))
                elif kind == 1:                                              # a hinge, hung
                    w = 6
                    im.rect(x, y + 4, x + w, y + 22, (150, 140, 110))
                    im.rect(x + 2, y + 6, x + 4, y + 20, (90, 84, 64))
                else:                                                        # a handle
                    w = 7
                    im.rect(x, y + 10, x + 2, y + 24, (190, 170, 90))
                    im.rect(x, y + 10, x + w, y + 12, (190, 170, 90))
                x += w + 2
    im.noise(5, 2856)
    return im


# =================================================================================================================
# THE SECOND VERSION (PLAN.md, "MAP28, the second version: the depot dressed"): the depot's things as bodies (raised
# sectors: their sides these textures, their tops these flats), THEN new and in use, NOW the same forty years on;
# the pictures on the shop's walls; the town's lit windows at the lane's ends. All in MAP22's manner: its brick
# (gfx_square's AJQB, the same drawing), its plain paint, its asphalt.
# =================================================================================================================
from gfx_bus import blend, mix, RUST                    # noqa: E402
from gfx_square import bricks, LIME                     # noqa: E402

PINE = (170, 132, 84)
GREEN_P = (62, 92, 70)                                  # the depot's green paint (barrow, lamp posts)
IRON = (46, 46, 50)
OIL = (64, 58, 50)


def lime_brick(w, h):
    """MAP22's sand-lime brick (gfx_square's AJQB, the same drawing) tiled to w by h, row 0 at its top."""
    tile = bricks(64, 64, LIME, 321, mortar=0.78)
    rnd = random.Random(322)
    for _ in range(5):
        x, n = rnd.randrange(64), rnd.randrange(10, 40)
        for k in range(n):
            blend(tile, x, k, (60, 56, 50), 0.25 * (1 - k / n))
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(tile.px[(y % 64) * 64 + x % 64])
    return im


def planks(w, h, c, seed, step=8, gaps=True, aged=0.0):
    """Boards across (a crate's side, a pallet), each a little another tone, the gap between them dark."""
    im = Img(w, h, c)
    rnd = random.Random(seed)
    for y in range(0, h, step):
        t = shade(c, rnd.uniform(0.86, 1.08))
        im.rect(0, y, w, min(h, y + step), t)
        for _ in range(w // 6):                                              # the grain
            x0, yy = rnd.randrange(w), y + rnd.randrange(step)
            im.rect(x0, yy, min(w, x0 + rnd.randrange(4, 14)), yy + 1, shade(t, 0.9))
        if gaps:
            im.rect(0, min(h, y + step) - 1, w, min(h, y + step), shade(c, 0.45))
    if aged:
        rot(im, seed + 7, aged)
    im.noise(4, seed)
    return im


def rot(im, seed, f):
    """Forty years: greyed, streaked, split, a hole or two."""
    rnd = random.Random(seed)
    for i, p in enumerate(im.px):
        g = sum(p[:3]) // 3
        im.px[i] = list(mix(p, (g + 10, g + 8, g + 4), f * 0.8)) + [255]
        im.px[i] = list(shade(im.px[i][:3], 1 - 0.25 * f)) + [255]
    for _ in range(int(6 * f) + 1):                                          # splits and holes
        x, y = rnd.randrange(im.w), rnd.randrange(im.h)
        for k in range(rnd.randrange(6, 18)):
            blend(im, x, y + k, (20, 18, 16), 0.8)
            x += rnd.choice((-1, 0, 0, 1))
    for _ in range(int(3 * f)):
        x, y = rnd.randrange(im.w - 6), rnd.randrange(im.h - 5)
        im.rect(x, y, x + rnd.randrange(3, 7), y + rnd.randrange(2, 5), (16, 14, 12))
    for y in range(im.h - 6, im.h):                                         # damp at the foot
        for x in range(im.w):
            blend(im, x, y, (40, 50, 34), 0.25 * f * (y - im.h + 7) / 6)


def rusted(im, seed, f=0.6):
    """Paint gone to rust: blotches, runs down."""
    rnd = random.Random(seed)
    for _ in range(int(im.w * im.h * f / 40)):
        x, y, r = rnd.randrange(im.w), rnd.randrange(im.h), rnd.randrange(2, 6)
        for yy in range(y - r, y + r):
            for xx in range(x - r, x + r):
                if (xx - x) ** 2 + (yy - y) ** 2 < r * r:
                    blend(im, xx, yy, shade(RUST, rnd.uniform(0.7, 1.1)), 0.7)
    for _ in range(int(im.w * f / 3)):
        x, y = rnd.randrange(im.w), rnd.randrange(im.h)
        for k in range(rnd.randrange(4, 16)):
            blend(im, x, y + k, (96, 52, 30), 0.5)
    im.noise(5, seed)


def crate(now):
    """64 by 64: a porters' crate's side (two crates of 32 one on another as the stack is laid): pine boards, a
    batten framing each, a stencil; NOW grey, split, sagging."""
    im = planks(64, 64, PINE, 2861, step=8, aged=0.9 if now else 0)
    for y0 in (0, 32):
        c = shade(PINE, 0.72) if not now else (88, 84, 76)
        im.frame(0, y0, 64, y0 + 32, c, 3)
        for k in range(26):                                                  # the diagonal brace
            im.rect(4 + k * 2, y0 + 28 - k, 7 + k * 2, y0 + 30 - k, c)
    if not now:
        text(im, "DEPOT", 8, 9, (40, 34, 30), 1)
        text(im, "UP", 26, 42, (40, 34, 30), 1)
    return im


def crate_top(now):
    im = planks(64, 64, shade(PINE, 1.05), 2862, step=16, aged=0.9 if now else 0)
    for x in (0, 32):
        im.rect(x, 0, x + 3, 64, shade(PINE, 0.7) if not now else (80, 76, 70))
    return im


def parcel(now):
    """64 by 32: parcels in brown paper and string stacked on the crates."""
    im = Img(64, 32, (150, 116, 76))
    rnd = random.Random(2863)
    x = 0
    while x < 64:
        w = rnd.randrange(14, 26)
        c = shade((156, 120, 78), rnd.uniform(0.85, 1.1))
        h = rnd.randrange(14, 32)
        im.rect(x, 32 - h, min(64, x + w), 32, c)
        im.rect(x, 32 - h, min(64, x + w), 32 - h + 1, shade(c, 1.2))
        im.rect(x + w // 2, 32 - h, x + w // 2 + 1, 32, (210, 200, 170))   # the string
        im.rect(x, 32 - h // 2, min(64, x + w), 32 - h // 2 + 1, (210, 200, 170))
        im.rect(min(63, x + w - 1), 32 - h, min(64, x + w), 32, shade(c, 0.6))
        if rnd.random() < 0.5:                                               # a label
            im.rect(x + 3, 32 - h + 3, x + 10, 32 - h + 7, (230, 226, 210))
        x += w
    if now:
        rot(im, 2864, 1.0)
    im.noise(3, 2865)
    return im


def heap_flat():
    """64 square: rotted boards and paper fallen together, grey, weeds through."""
    im = Img(64, 64, (78, 74, 66))
    rnd = random.Random(2866)
    for _ in range(40):
        x, y, w = rnd.randrange(64), rnd.randrange(64), rnd.randrange(8, 24)
        c = shade((104, 98, 86), rnd.uniform(0.7, 1.1))
        for k in range(w):
            blend(im, (x + k) % 64, (y + k // 4) % 64, c, 0.9)
            blend(im, (x + k) % 64, (y + k // 4 + 1) % 64, c, 0.9)
    for _ in range(60):
        blend(im, rnd.randrange(64), rnd.randrange(64), (70, 104, 52), 0.8)
    im.noise(6, 2867)
    return im


def barrow(now):
    """64 by 32: the porters' barrow's side: a green-painted box on its iron frame, the wheel's half showing under
    it (the wheel is in the side, as on a cart seen square on); NOW rust, the wheel's spokes gone."""
    im = Img(64, 32, (0, 0, 0))
    im.rect(0, 0, 64, 32, (30, 30, 32))                                     # under it: shadow
    box = GREEN_P if not now else (92, 70, 54)
    im.rect(0, 0, 64, 20, box)
    for x in (0, 21, 42, 63):
        im.rect(x, 0, x + 1, 20, shade(box, 0.6))
    im.rect(0, 0, 64, 2, shade(box, 1.3))
    im.rect(0, 18, 64, 21, IRON)                                             # the frame
    cx, cy, r = 20, 22, 10                                                   # the wheel
    for y in range(32):
        for x in range(64):
            d = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
            if r - 2 <= d <= r:
                im.set(x, y, (24, 24, 26))
            elif d < r - 2 and y > 20:
                im.set(x, y, (60, 60, 64) if not now else (40, 36, 34))
    if not now:
        for a in range(0, 360, 45):
            for k in range(1, r - 2):
                im.set(cx + int(k * math.cos(math.radians(a))), cy + int(k * math.sin(math.radians(a))), (110, 110, 116))
    im.rect(56, 20, 59, 32, IRON)                                            # its leg
    if now:
        rusted(im, 2868, 0.8)
    im.noise(3, 2869)
    return im


def drum(now):
    """64 by 48: an oil drum's side (an octagon's eight faces each show a part): paint, two rolled hoops, a run of
    oil; NOW rust through, dented."""
    c = (40, 70, 120) if not now else (96, 62, 44)
    im = Img(64, 48, c)
    for x in range(64):                                                       # round: lit at the middle
        f = 0.8 + 0.35 * (1 - abs(x - 32) / 32)
        im.rect(x, 0, x + 1, 48, shade(c, f))
    for y in (0, 15, 31, 46):
        im.rect(0, y, 64, y + 2, shade(c, 0.6))
        im.rect(0, y + 2, 64, y + 3, shade(c, 1.3))
    if not now:
        im.rect(20, 18, 44, 28, (220, 200, 60))                              # its label
        text(im, "OIL", 23, 21, (30, 30, 30), 1)
        for k in range(14):
            blend(im, 50, 3 + k, OIL, 0.6)
    else:
        rusted(im, 2870, 1.0)
        for y in range(8, 30):
            blend(im, 30 + (y % 5), y, (40, 24, 16), 0.5)                    # a dent
    im.noise(3, 2871)
    return im


def drum_top(now):
    im = Img(64, 64, (52, 80, 128) if not now else (100, 64, 44))
    rnd = random.Random(2872)
    for x in range(0, 64, 4):
        im.rect(x, 0, x + 1, 64, shade(im.px[0][:3], 0.85))
    for cx, cy in ((16, 16), (48, 48), (48, 16), (16, 48)):                   # bungs, wherever a lid falls
        im.disc(cx, cy, 3, (30, 30, 34))
        im.disc(cx, cy, 1, (140, 140, 140))
    if now:
        rusted(im, 2873, 1.2)
    im.noise(4, rnd.randrange(1000))
    return im


def dustbin(now):
    """64 by 64: a galvanised dustbin's side, ribbed, its handles; NOW dull, dented, rust at the foot."""
    c = (150, 154, 156) if not now else (104, 100, 92)
    im = Img(64, 64, c)
    for x in range(64):
        f = 0.78 + 0.35 * (1 - abs(x - 32) / 32)
        im.rect(x, 0, x + 1, 64, shade(c, f))
    for y in range(10, 60, 6):
        im.rect(0, y, 64, y + 1, shade(c, 0.7))
        im.rect(0, y + 1, 64, y + 2, shade(c, 1.15))
    im.rect(0, 0, 64, 6, shade(c, 0.9))                                      # the lid's rim
    im.rect(0, 5, 64, 6, (40, 40, 42))
    im.rect(26, 10, 38, 13, (60, 60, 62))                                    # a handle
    if now:
        rusted(im, 2874, 0.5)
        for y in range(48, 64):
            for x in range(64):
                blend(im, x, y, (110, 56, 30), 0.5 * (y - 47) / 16)
    im.noise(3, 2875)
    return im


def hazard(now):
    """64 by 16: the hoist's platform's edge: black and yellow stripes; NOW rust through the yellow."""
    im = Img(64, 16, (28, 28, 28))
    for x in range(64):
        for y in range(16):
            if ((x + y) // 8) % 2 == 0:
                im.set(x, y, (226, 186, 40))
    im.rect(0, 0, 64, 2, (70, 70, 74))
    if now:
        rusted(im, 2876, 1.3)
    im.noise(4, 2877)
    return im


def checker(now):
    """64 square: the hoist's floor, steel checker plate; NOW rust."""
    im = Img(64, 64, (96, 98, 102))
    for y in range(2, 64, 8):
        for x in range(2, 64, 8):
            o = 4 if (y // 8) % 2 else 0
            im.rect((x + o) % 64, y, (x + o) % 64 + 3, y + 1, (140, 142, 146))
            im.rect((x + o) % 64, y + 1, (x + o) % 64 + 3, y + 2, (60, 60, 64))
    if now:
        rusted(im, 2878, 1.5)
    im.noise(4, 2879)
    return im


def rails():
    """96 by 96 (the mouth's face over the back lane, x 1440, y 2448..2544, z -224..-128, its lower texture, one
    picture from the face's south end, u 0 at y 2448 as seen from the lane looking west): the brick with the hoist's
    two steel guide channels up it either side of the walkway (u 0..8 and 56..64), its plate between, a hazard band
    at the top; the channel's part (u 64..96) wet under the stream."""
    im = lime_brick(96, 96)
    for x0 in (0, 56):
        im.rect(x0, 0, x0 + 8, 96, (70, 74, 78))
        im.rect(x0 + 2, 0, x0 + 6, 96, (34, 36, 40))
        for y in range(4, 96, 16):
            im.rect(x0, y, x0 + 8, y + 2, (110, 112, 116))                  # the bolts' plates
    for x in range(64):                                                      # the walkway's edge
        for y in range(0, 6):
            im.set(x, y, (226, 186, 40) if ((x + y) // 6) % 2 == 0 else (28, 28, 28))
    im.rect(12, 30, 52, 50, (230, 226, 210))                                 # GOODS HOIST, its plate
    im.frame(12, 30, 52, 50, (40, 40, 44), 1)
    text(im, "GOODS", 17, 34, (30, 30, 34), 1)
    text(im, "HOIST", 17, 42, (180, 40, 30), 1)
    for x in range(64, 96):                                                  # under the stream: wet, green
        for y in range(96):
            blend(im, x, y, (40, 52, 48), 0.25 + 0.3 * y / 96)
    im.noise(2, 2880)
    return im


def rails_now():
    """96 by 256 (NOW the same face, x 1440, y 2448..2544, the plain wall from the sky down to the lane, mid texture,
    u 0 at y 2448 as rails() is): the hoist's two guide channels rusted in their bolts up to 96 from the ground, the
    plate gone (its four holes and a paler patch), the walkway's band a ghost; a stain down where the stream fell into
    the trough, long dry; weeds at the foot."""
    im = lime_brick(96, 256)
    y0 = 256 - 96                                                            # the ground's 96, rows 160..255
    for x in range(64):                                                      # the band's ghost under the old edge
        for y in range(y0, y0 + 6):
            if ((x + y) // 6) % 2 == 0:
                blend(im, x, y, (150, 120, 50), 0.35)
    for x0 in (0, 56):
        im.rect(x0, y0, x0 + 8, 256, (96, 64, 44))
        im.rect(x0 + 2, y0, x0 + 6, 256, (44, 30, 22))
        for y in range(y0 + 4, 256, 16):
            im.rect(x0, y, x0 + 8, y + 2, (120, 78, 48))                     # the bolts' plates, rust
        for k in range(14):                                                  # rust run down the brick under them
            blend(im, x0 + 3 + (k % 3) - 1, y0 - 6 + k, (110, 62, 36), 0.5 * (1 - k / 14))
    for x in range(14, 50):                                                  # where the plate was
        for y in range(y0 + 32, y0 + 48):
            blend(im, x, y, (236, 232, 220), 0.25)
    for x, y in ((15, y0 + 33), (47, y0 + 33), (15, y0 + 46), (47, y0 + 46)):
        im.rect(x, y, x + 2, y + 2, (40, 30, 26))
    rnd = random.Random(2885)
    for x in range(64, 96):                                                  # the stream's stain, dry
        for y in range(y0 - 8, 256):
            blend(im, x, y, (58, 60, 50), 0.12 + 0.25 * max(0, y - y0) / 96 + rnd.uniform(0, 0.06))
    for _ in range(70):                                                      # weeds at the foot
        x, h = rnd.randrange(96), rnd.randrange(3, 14)
        for k in range(h):
            blend(im, x, 255 - k, shade((70, 110, 50), rnd.uniform(0.7, 1.1)), 0.8)
    im.noise(3, 2886)
    return im


def stripes(now):
    """64 square: hazard stripes for the floor round the hoist's platform (flush with the lane)."""
    im = Img(64, 64, (28, 28, 28))
    for y in range(64):
        for x in range(64):
            if ((x + y) // 8) % 2 == 0:
                im.set(x, y, (214, 176, 40))
    if now:
        rusted(im, 2912, 1.6)
    im.noise(5, 2913)
    return im


def bin_lid(now):
    im = Img(64, 64, (140, 144, 146) if not now else (100, 96, 88))
    for y in range(0, 64, 8):
        im.rect(0, y, 64, y + 1, shade(im.px[0][:3], 0.8))
    im.rect(28, 0, 36, 64, shade(im.px[0][:3], 1.15))                       # its handle
    if now:
        rusted(im, 2914, 0.6)
    im.noise(3, 2915)
    return im


def grate(now):
    """64 by 16: the trough's iron grate on its east side; NOW rusted, a bar gone."""
    im = Img(64, 16, (20, 22, 24))
    for x in range(0, 64, 6):
        if now and x in (18, 42):
            continue
        im.rect(x, 0, x + 3, 16, (70, 72, 76) if not now else (110, 64, 40))
    im.rect(0, 0, 64, 3, (90, 92, 96) if not now else (120, 70, 44))
    if now:
        rusted(im, 2881, 0.8)
    im.noise(3, 2882)
    return im


def kerb():
    """64 by 16: the trough's stone kerb."""
    im = Img(64, 16, (150, 146, 136))
    for x in (0, 31):
        im.rect(x, 0, x + 1, 16, (96, 94, 88))
    im.rect(0, 0, 64, 2, (176, 172, 160))
    im.noise(7, 2883)
    return im


def weeds(base, seed, thick):
    """64 square: the asphalt (or a flat given) with what grows forty years on: grass, dock, a nettle."""
    im = Img(64, 64)
    im.px = [list(p) for p in base.px]
    rnd = random.Random(seed)
    for _ in range(int(220 * thick)):
        x, y = rnd.randrange(64), rnd.randrange(64)
        c = rnd.choice(((72, 112, 48), (96, 128, 56), (58, 88, 40), (120, 136, 64)))
        for k in range(rnd.randrange(2, 6)):
            blend(im, (x + rnd.choice((-1, 0, 1))) % 64, (y + k) % 64, c, 0.9)
    for _ in range(int(8 * thick)):                                           # leaves
        x, y = rnd.randrange(64), rnd.randrange(64)
        for yy in range(y - 2, y + 3):
            for xx in range(x - 3, x + 4):
                if (xx - x) ** 2 / 9 + (yy - y) ** 2 / 4 <= 1:
                    blend(im, xx % 64, yy % 64, (64, 100, 44), 0.85)
    return im


def asphalt_like():
    """gfx_square's AJQAS's ground tone (without its patches), for weeds to grow on."""
    im = Img(64, 64, (62, 62, 66))
    im.noise(9, 361)
    return im


def lamp_post(now):
    """64 by 16: a fallen lamp post seen from its side: green iron, its seams (NOW; THEN the post stands)."""
    im = Img(64, 16, GREEN_P)
    for y in range(16):
        im.rect(0, y, 64, y + 1, shade(GREEN_P, 0.7 + 0.5 * (1 - abs(y - 6) / 8)))
    for x in (0, 30, 60):
        im.rect(x, 0, x + 2, 16, shade(GREEN_P, 0.5))
    rusted(im, 2884, 0.7)
    return im


def lantern(now):
    """32 by 256: the halt's wall (the back lane is 256 to its sky) with a lantern on a bracket over the clock's
    side, its glass at 144..176 over the ground (rows 80..112 from the top); NOW the bracket alone, rusted."""
    im = lime_brick(32, 256)
    top = 256 - 180
    im.rect(14, top - 8, 18, top + 6, IRON)                                  # the bracket from the wall
    im.rect(6, top - 10, 26, top - 6, IRON)
    if not now:
        im.rect(8, top, 24, top + 28, (40, 40, 44))                          # the lantern: a cage, lit glass
        im.rect(10, top + 2, 22, top + 26, (255, 230, 160))
        im.rect(13, top + 4, 19, top + 24, (255, 250, 220))
        im.rect(8, top + 28, 24, top + 31, (30, 30, 32))
        for y in range(top - 30, top + 60):                                  # its light on the brick
            for x in range(32):
                d = ((x - 16) ** 2 + (y - top - 14) ** 2) ** 0.5
                if d > 14:
                    blend(im, x, y, (255, 220, 150), max(0, 0.35 - d / 120))
    else:
        im.rect(14, top - 8, 18, top + 2, (110, 60, 36))
        for k in range(30):
            blend(im, 16, top + 2 + k, (110, 60, 36), 0.5 - k / 60)          # a rust run
    im.noise(2, 2885)
    return im


def stove(now):
    """64 by 48: the shop's iron stove: its door with a grille, the ash door under, two legs; NOW rust, the door
    hanging."""
    im = Img(64, 48, IRON)
    for x in range(64):
        im.rect(x, 0, x + 1, 48, shade(IRON, 0.85 + 0.4 * (1 - abs(x - 32) / 32)))
    im.rect(0, 0, 64, 3, (70, 70, 74))
    door = (16, 8, 48, 30)
    im.rect(*door, (30, 30, 32))
    im.frame(*door, (84, 84, 88), 2)
    for x in range(20, 46, 4):
        im.rect(x, 12, x + 2, 26, (200, 90, 30) if not now else (24, 22, 22))   # the fire behind the grille
    im.rect(22, 34, 42, 40, (28, 28, 30))                                    # the ash door
    im.rect(4, 42, 10, 48, (20, 20, 22))
    im.rect(54, 42, 60, 48, (20, 20, 22))
    im.rect(0, 42, 64, 44, (36, 36, 38))
    if now:
        rusted(im, 2886, 1.2)
        im.rect(14, 8, 18, 30, (20, 18, 18))                                 # the door hangs open
    im.noise(3, 2887)
    return im


def stove_top(now):
    im = Img(64, 64, (52, 52, 56))
    for cx, cy in ((16, 16), (48, 48), (48, 16), (16, 48)):
        for r in (12, 8, 4):
            for y in range(cy - r, cy + r + 1):
                for x in range(cx - r, cx + r + 1):
                    if abs(((x - cx) ** 2 + (y - cy) ** 2) ** 0.5 - r) < 0.7:
                        im.set(x, y, (84, 84, 88))
    if now:
        rusted(im, 2888, 1.4)
    im.noise(3, 2889)
    return im


def pipe(now):
    im = Img(16, 64, (34, 34, 36))
    for x in range(16):
        im.rect(x, 0, x + 1, 64, shade((40, 40, 44), 0.7 + 0.6 * (1 - abs(x - 6) / 8)))
    for y in (0, 32):
        im.rect(0, y, 16, y + 2, (70, 70, 74))
    if now:
        rusted(im, 2890, 1.0)
    return im


def tyres(now):
    """64 by 32: two lorry tyres lying one on the other, seen from the side: the tread; NOW cracked, grey."""
    c = (36, 36, 38) if not now else (70, 68, 66)
    im = Img(64, 32, c)
    for y0 in (0, 16):
        for y in range(16):
            f = 0.7 + 0.5 * (1 - abs(y - 8) / 8)
            im.rect(0, y0 + y, 64, y0 + y + 1, shade(c, f))
        for x in range(0, 64, 6):                                             # the tread
            im.rect(x, y0 + 4, x + 3, y0 + 12, shade(c, 0.6))
        im.rect(0, y0 + 15, 64, y0 + 16, (10, 10, 10))
    if now:
        rnd = random.Random(2891)
        for _ in range(30):
            x, y = rnd.randrange(64), rnd.randrange(32)
            im.rect(x, y, x + rnd.randrange(3, 9), y + 1, (30, 30, 30))
    im.noise(3, 2892)
    return im


def tyre_top(now):
    """64 square: a tyre lying flat from above: the ring, the hole dark."""
    c = (36, 36, 38) if not now else (70, 68, 66)
    im = Img(64, 64, (14, 14, 14))
    for y in range(64):
        for x in range(64):
            d = ((x - 32) ** 2 + (y - 32) ** 2) ** 0.5
            if 14 <= d <= 31:
                im.set(x, y, shade(c, 0.8 + 0.4 * (1 - abs(d - 22) / 9)))
            elif d > 31:
                im.set(x, y, c)
    im.noise(3, 2893)
    return im


def bench_front(now):
    """64 by 40: a fitters' workbench seen from the front: the top's thick edge, two drawers with handles, a shelf
    under with what is kept there (a can, rags, a box of bolts); NOW the drawers gone, the shelf rotted down."""
    W = (118, 84, 50)
    im = Img(64, 40, shade(W, 0.5))
    rnd = random.Random(2894 + now)
    im.rect(0, 0, 64, 5, shade(W, 1.1))                                     # the top's edge
    im.rect(0, 4, 64, 5, shade(W, 0.6))
    for x in (0, 60):
        im.rect(x, 0, x + 4, 40, shade(W, 0.85))                             # legs
    for x0 in (6, 34):                                                       # the drawers
        im.rect(x0, 7, x0 + 24, 17, shade(W, 0.95))
        im.frame(x0, 7, x0 + 24, 17, shade(W, 0.6), 1)
        im.rect(x0 + 9, 11, x0 + 15, 13, (170, 160, 120))
    im.rect(4, 30, 60, 33, shade(W, 0.9))                                    # the shelf
    if not now:
        im.rect(8, 21, 16, 30, (170, 40, 34))                                # an oil can
        im.rect(11, 19, 13, 21, (170, 40, 34))
        im.rect(22, 25, 38, 30, (190, 180, 150))                             # rags
        im.rect(44, 23, 56, 30, (90, 90, 96))                                # a box of bolts
        im.rect(45, 22, 55, 23, (140, 140, 146))
    else:
        for x0 in (6, 34):
            im.rect(x0, 7, x0 + 24, 17, (22, 18, 14))                        # the drawers gone
        im.rect(4, 30, 30, 33, (22, 18, 14))
        rot(im, 2896, 0.9)
    im.noise(3, 2895)
    return im


def gearbox(now):
    """64 by 24: a part in work on the middle bench: a gearbox casing opened, its cover off beside it."""
    im = Img(64, 24, (70, 84, 90))
    for x in range(64):
        im.rect(x, 0, x + 1, 24, shade((70, 84, 90), 0.8 + 0.3 * (1 - abs(x - 32) / 32)))
    im.rect(0, 0, 64, 2, (120, 130, 136))
    for x in range(4, 64, 12):
        im.disc(x, 4, 1, (160, 160, 150))                                    # the bolts round its flange
    im.rect(10, 8, 54, 20, (40, 44, 46))
    for x in range(14, 50, 6):                                               # the gears inside
        im.rect(x, 10, x + 4, 18, (150, 150, 140))
    if now:
        rusted(im, 2897, 1.5)
    im.noise(3, 2898)
    return im


def vice():
    """16 by 16: a bench vice at the bench's front edge: its jaws, the screw, the bar through it."""
    im = Img(16, 16, (70, 84, 96))
    im.rect(0, 0, 16, 5, (96, 110, 122))                                     # the jaws
    im.rect(7, 0, 9, 5, (30, 30, 34))
    im.rect(0, 8, 16, 10, (180, 180, 176))                                   # the bar
    im.rect(6, 5, 10, 16, (60, 70, 80))
    im.noise(4, 2950)
    return im


def toolbox():
    """32 by 16: a red toolbox, its lid's edge, the catch, the handle's shadow."""
    im = Img(32, 16, (176, 40, 34))
    im.rect(0, 0, 32, 3, (200, 60, 50))
    im.rect(0, 5, 32, 6, (110, 24, 20))
    im.rect(14, 6, 18, 9, (200, 196, 180))
    im.noise(4, 2951)
    return im


def toolbox_top():
    im = Img(64, 64, (186, 46, 38))
    for x in range(0, 64, 16):
        im.rect(x, 0, x + 1, 64, (120, 28, 22))
    im.rect(0, 30, 64, 34, (60, 60, 64))                                     # the handle
    im.noise(4, 2952)
    return im


def parts_tray():
    """64 by 8: a tray of parts: bolts, a bearing, a spring."""
    im = Img(64, 8, (90, 92, 96))
    rnd = random.Random(2953)
    for x in range(2, 62, 5):
        im.rect(x, 1, x + 3, 6, rnd.choice(((170, 170, 160), (140, 120, 70), (110, 110, 116))))
    im.rect(0, 0, 64, 1, (130, 132, 136))
    return im


def board_on_brick(w, h, now, what, seed):
    """w by h: the shop's brick (h is the shop's height, 160, from its ceiling) with a board on it at z 56..120 over
    the floor: `what` paints the board's face (im, x1, y1, x2, y2)."""
    im = lime_brick(w, h)
    y1, y2 = h - 124, h - 52
    x1, x2 = 6, w - 6
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 56, 50))
    what(im, x1, y1, x2, y2)
    if now:
        rnd = random.Random(seed)
        for _ in range(120):
            blend(im, rnd.randrange(w), rnd.randrange(h), (90, 84, 70), 0.5)
    im.noise(2, seed)
    return im


def toolboard(now):
    """128 by 160: the tool board over the west bench: painted outlines, a tool in each THEN; NOW the outlines alone,
    one spanner left, the paint flaking."""
    def paint(im, x1, y1, x2, y2):
        im.rect(x1, y1, x2, y2, (64, 88, 74) if not now else (96, 108, 96))
        im.frame(x1, y1, x2, y2, (40, 30, 22), 2)
        rnd = random.Random(2899)
        x = x1 + 6
        while x < x2 - 10:
            kind = rnd.randrange(4)
            ln = rnd.randrange(22, 44)
            yy = y1 + 6 + rnd.randrange(0, 12)
            w = 4 if kind < 2 else 8
            outline = (220, 220, 200) if not now else (180, 186, 170)
            im.frame(x - 1, yy - 1, x + w + 1, yy + ln + 1, outline, 1)
            if not now or (kind == 0 and x < x1 + 30):
                c = ((150, 150, 156), (170, 40, 34), (60, 60, 64), (200, 170, 60))[kind]
                im.rect(x, yy, x + w, yy + ln, c)
                if kind == 0:
                    im.rect(x - 2, yy, x + w + 2, yy + 6, c)                # a spanner's jaw
                if kind == 1:
                    im.rect(x - 2, yy + ln - 10, x + w + 2, yy + ln, (120, 80, 40))   # a handle
            im.rect(x + w // 2, yy - 4, x + w // 2 + 1, yy - 1, (40, 40, 40))  # its hook
            x += w + rnd.randrange(5, 10)
    return board_on_brick(128, 256 if now else 160, now, paint, 2900 + now)     # (NOW the roof is gone over it)


def jobboard(now):
    """128 by 160: the fitters' job board, chalk on black: a heading, bus numbers, a few lines; NOW faded grey,
    the chalk all but gone."""
    def paint(im, x1, y1, x2, y2):
        im.rect(x1, y1, x2, y2, (28, 32, 30) if not now else (70, 72, 68))
        im.frame(x1, y1, x2, y2, (110, 78, 46), 3)
        ink = (226, 226, 214) if not now else (110, 112, 106)
        text(im, "JOBS", x1 + 8, y1 + 6, ink, 1)
        rnd = random.Random(2901)
        for k in range(6):
            yy = y1 + 18 + k * 8
            if now and rnd.random() < 0.6:
                continue
            text(im, str(rnd.choice((10, 20, 4, 7, 12, 31))), x1 + 8, yy, ink, 1)
            im.rect(x1 + 24, yy + 2, x1 + 24 + rnd.randrange(30, 80), yy + 3, ink)
            if rnd.random() < 0.5:
                im.rect(x2 - 14, yy, x2 - 8, yy + 5, ink)                   # a tick
    return board_on_brick(128, 160, now, paint, 2902 + now)


def calendar(now):
    """32 by 160: the depot's tear-off calendar by the shop's door, showing 13 (THEN); NOW (32 by 256: the roof gone
    over it) a nail and a scrap. Laid from the floor. (Since 2026-12-16 NOW's is not laid: its wall is the breach;
    calendar(True) is kept for a wall that stands.)"""
    h = 256 if now else 160
    im = lime_brick(32, h)
    x1, x2, y1 = 3, 29, h - 124
    if not now:
        im.rect(x1 + 1, y1 + 1, x2 + 1, y1 + 47, (50, 46, 40))
        im.rect(x1, y1, x2, y1 + 9, (30, 60, 120))                           # the depot's blue head
        text(im, "BUS", x1 + 4, y1 + 2, (230, 230, 230), 1)
        im.rect(x1, y1 + 9, x2, y1 + 46, (246, 244, 236))
        for k, ch in enumerate("13"):
            digit(im, ch, 16 - 9 + k * 10, y1 + 14, (30, 30, 34), 3)
        for x in range(x1 + 3, x2 - 3, 3):
            im.rect(x, y1 + 34, x + 2, y1 + 35, (206, 36, 30))
        im.rect(x1, y1 + 44, x2, y1 + 46, (200, 198, 190))
    else:
        im.rect(15, y1 - 2, 17, y1 + 1, (90, 60, 40))                        # the nail
        im.rect(12, y1, 21, y1 + 7, (190, 170, 120))                         # what is left of the head
        for x in range(12, 21):
            im.rect(x, y1 + 7, x + 1, y1 + 7 + (x * 7) % 5, (190, 170, 120))
    im.noise(1, 2903)
    return im


def beam(now):
    """64 by 16: an old roof timber (NOW fallen: the ruin's beams); its sawn face's grain, rot."""
    im = planks(64, 16, (96, 72, 48), 2904, step=16, gaps=False, aged=1.0)
    for x in range(0, 64, 21):
        im.rect(x, 0, x + 1, 16, (30, 24, 18))
    return im


def rubble():
    """64 square: the yard's sand-lime brick broken down: halves and pieces at all angles in a dark heap, mortar
    dust, a whole brick here and there (it tiles both ways: a heap's side and its top)."""
    im = Img(64, 64, (46, 44, 40))
    rnd = random.Random(2905)
    for _ in range(90):
        x, y = rnd.randrange(64), rnd.randrange(64)
        w, h = rnd.choice(((8, 4), (6, 4), (5, 3), (8, 3), (4, 3), (16, 7)))
        c = shade(LIME, rnd.uniform(0.45, 0.85))
        if rnd.random() < 0.15:
            c = shade((150, 110, 80), rnd.uniform(0.6, 0.9))                 # the odd old red brick
        for yy in range(h):
            for xx in range(w):
                im.set((x + xx) % 64, (y + yy) % 64, c)
        for xx in range(w):
            im.set((x + xx) % 64, (y + h) % 64, shade(c, 0.4))               # its shadow
    for _ in range(260):
        blend(im, rnd.randrange(64), rnd.randrange(64), (120, 116, 106), 0.45)
    im.noise(8, 2906)
    return im


def make_second(out):
    def tex(name, im):
        out[f"textures/{name}.png"] = im.png()

    def both(name, im):
        out[f"textures/{name}.png"] = out[f"flats/{name}.png"] = im.png()

    tex("AJ28DCR", crate(False))
    tex("AJ28DCN", crate(True))
    both("AJ28DCT", crate_top(False))
    both("AJ28DCU", crate_top(True))
    tex("AJ28DPK", parcel(False))
    tex("AJ28DPN", parcel(True))
    both("AJ28DHP", heap_flat())
    tex("AJ28DBX", barrow(False))
    tex("AJ28DBY", barrow(True))
    tex("AJ28DDR", drum(False))
    tex("AJ28DDN", drum(True))
    both("AJ28DDT", drum_top(False))
    both("AJ28DDU", drum_top(True))
    tex("AJ28DBN", dustbin(False))
    tex("AJ28DBO", dustbin(True))
    tex("AJ28DHZ", hazard(False))
    tex("AJ28DHR", hazard(True))
    both("AJ28DHF", checker(False))
    both("AJ28DHG", checker(True))
    tex("AJ28DRL", rails())
    tex("AJ28DRM", rails_now())
    both("AJ28DHS", stripes(False))
    both("AJ28DHT", stripes(True))
    both("AJ28DBL", bin_lid(False))
    both("AJ28DBK", bin_lid(True))
    tex("AJ28DGR", grate(False))
    tex("AJ28DGS", grate(True))
    tex("AJ28DKB", kerb())
    ground = asphalt_like()
    both("AJ28DWE", weeds(ground, 2908, 0.6))
    both("AJ28DWF", weeds(ground, 2909, 1.6))
    rock = Img(64, 64, (96, 88, 76))
    rock.noise(10, 2910)
    both("AJ28DWG", weeds(rock, 2911, 1.0))                                 # the dry trough, weeds in it
    tex("AJ28DLP", lamp_post(True))
    tex("AJ28DLW", lantern(False))
    tex("AJ28DLX", lantern(True))
    tex("AJ28DST", stove(False))
    tex("AJ28DSR", stove(True))
    both("AJ28DSF", stove_top(False))
    both("AJ28DSG", stove_top(True))
    tex("AJ28DFP", pipe(False))
    tex("AJ28DFQ", pipe(True))
    tex("AJ28DTY", tyres(False))
    tex("AJ28DTZ", tyres(True))
    both("AJ28DTT", tyre_top(False))
    both("AJ28DTU", tyre_top(True))
    tex("AJ28DWB", bench_front(False))
    tex("AJ28DWR", bench_front(True))
    tex("AJ28DGB", gearbox(False))
    tex("AJ28DTB", toolboard(False))
    tex("AJ28DTO", toolboard(True))
    tex("AJ28DJB", jobboard(False))
    tex("AJ28DJN", jobboard(True))
    tex("AJ28DCL", calendar(False))
    tex("AJ28DBM", beam(True))
    both("AJ28DRU", rubble())
    tex("AJ28DVC", vice())
    tex("AJ28DTX", toolbox())
    both("AJ28DTF", toolbox_top())
    tex("AJ28DPT", parts_tray())


def make(out):
    make_second(out)
    faces = map_night.HOURS + FACES_HILL + FACES_MORE
    assert map_night.HOURS == [20, 40, 270, 290, 300, 330, 360, 400, 705, 1170, 1200, 1390, 1410, 1430], \
        "night.zs AjarNight.FACES: the night lab's fourteen hours, then stage 2's, then FACES_MORE"
    assert all(v in faces for v in HOURS), "every hour the halt's clock can show has its face"
    first = len(map_night.HOURS) + len(FACES_HILL)           # O and P are gfx_return_hill's
    for f, v in enumerate(faces[first:], first):
        L = chr(65 + f)
        out[f"sprites/AJNG{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = GN.clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = GN.clock(v, "now").png(grab=(20, 40))
    for label, first, last, plate, _ in LINES:
        if plate == PLATE:
            out[f"sprites/AJNP{chr(65 + PLATE)}0.png"] = GN.plate(label, hm(first), hm(last), False).png(grab=(30, 24))
            out[f"sprites/AJNQ{chr(65 + PLATE)}0.png"] = GN.plate(label, hm(first), hm(last), True).png(grab=(30, 24))
    out["textures/AJ28DSV.png"] = shelves(False).png()
    out["textures/AJ28DSW.png"] = shelves(True).png()
    out["textures/AJ28DRK.png"] = rack().png()
    make_store(out)
    make_last(out)


# --- the leaf store (2026-12-10, task map28-store; tools/map_return_depot.py, STORE): the fitters' leaf store THEN behind
# its partition, NOW its racks down. In the second version's manner: bodies with depth, MAP22's brick, plain paint.
#   AJ28DLK  64 by 112  a leaf rack's side THEN: steel uprights, door leaves on edge in it (raw, primed, one red), tags
#   AJ28DLT  64 by 64   its top (texture and flat): the rails and the leaves' top edges
#   AJ28DLU  64 by 32   the rack NOW: its base rusted, the leaves' rotted stumps (texture)
#   AJ28DBA  64 by 80   the partition's window: steel bars and a crossbar, see-through
#   AJ28DSH  96 by 160  the shutter from the shop: the store's plate (LEAF STORE) on the brick over the opening, the
#                       slats under it (upper, pegged to the ceiling: rolled up, the plate alone stays)
#   AJ28DSI  96 by 160  the same from the store: the roller's housing over the slats
#   AJ28DCH  32 by 160  the shutter's hand chain on the store's brick: its wheel at the top, the loop, the cleat
LEAF_PAINT = ((150, 118, 80), (168, 134, 92), (128, 130, 126), (146, 148, 142), (126, 64, 48))   # raw, primer, oxide


def leaf_rack(now=False):
    im = Img(64, 112, (28, 26, 24))
    rnd = random.Random(2861)
    x = 5
    while x < 58:
        w = rnd.randint(4, 6)
        c = rnd.choice(LEAF_PAINT)
        top = rnd.randint(6, 14)
        im.rect(x, top, x + w, 106, c)                                       # a leaf on edge
        im.rect(x, top, x + 1, 106, shade(c, 1.2))                           # its lit edge
        im.rect(x + w - 1, top, x + w, 106, shade(c, 0.6))
        if rnd.random() < 0.5:
            ty = rnd.randint(30, 60)
            im.rect(x + 1, ty, x + w - 1, ty + 6, (222, 214, 186))             # a fitter's tag
            im.set(x + 2, ty + 2, (60, 60, 60))
        if rnd.random() < 0.6:
            hy = rnd.randint(20, 90)
            im.rect(x + 1, hy, x + w - 1, hy + 3, (60, 58, 54))                # a hinge's leaf
        x += w + 2
    for xx in (0, 60):
        im.rect(xx, 0, xx + 4, 112, STEEL)                                   # the uprights
    for y in (0, 60, 106):
        im.rect(0, y, 64, y + 4, shade(STEEL, 1.08))                         # the rails
    im.noise(5, 2862)
    return im


def leaf_rack_top():
    im = Img(64, 64, (30, 28, 26))
    rnd = random.Random(2863)
    y = 4
    while y < 60:
        h = rnd.randint(4, 6)
        c = rnd.choice(LEAF_PAINT)
        im.rect(6, y, 58, y + h, shade(c, 1.05))                             # the leaves' top edges
        y += h + 2
    for x in (0, 60):
        im.rect(x, 0, x + 4, 64, STEEL)
    im.noise(4, 2864)
    return im


def leaf_rack_now():
    im = Img(64, 32, (34, 30, 26))
    rnd = random.Random(2865)
    for x in range(2, 62, 7):
        h = rnd.randint(4, 20)
        im.rect(x, 32 - h, x + 5, 28, shade(rnd.choice(LEAF_PAINT), 0.45))   # rotted stumps
    im.rect(0, 26, 64, 32, mix(STEEL, RUST, 0.7))                            # the base, rusted
    for x in (0, 60):
        im.rect(x, 8, x + 4, 32, mix(STEEL, RUST, 0.8))
    im.noise(7, 2866)
    return im


def bars():
    im = Img(64, 80, (0, 0, 0, 0))
    steel = (70, 74, 80)
    for x in range(6, 64, 16):
        im.rect(x, 0, x + 3, 80, steel)
        im.rect(x, 0, x + 1, 80, shade(steel, 1.4))
    for y in (2, 38, 74):
        im.rect(0, y, 64, y + 4, shade(steel, 1.1))
    return im


def slats(w, h, top):
    """The shutter's slats, steel, from row `top` down to h."""
    im = Img(w, h)
    steel = (112, 116, 120)
    im.rect(0, top, w, h, steel)
    for y in range(top, h, 8):
        im.rect(0, y, w, y + 1, shade(steel, 0.5))
        im.rect(0, y + 1, w, y + 2, (176, 182, 192))
    im.rect(0, h - 8, w, h, shade(steel, 0.6))                               # the bottom bar
    return im


def shutter_shop():
    im = slats(96, 160, 48)
    br = lime_brick(96, 48)
    for y in range(48):
        for x in range(96):
            im.px[y * 96 + x] = list(br.px[y * 96 + x])
    blue, white = (28, 52, 120), (240, 240, 232)                             # the store's plate, enamel
    im.rect(14, 8, 82, 40, shade(blue, 0.6))
    im.rect(15, 9, 81, 39, blue)
    text(im, "LEAF", 48 - 23, 12, white)
    text(im, "STORE", 48 - 29, 26, white)
    im.noise(3, 2867)
    return im


def shutter_store():
    im = slats(96, 160, 48)
    housing = (84, 88, 92)
    im.rect(0, 0, 96, 48, housing)                                           # the roller's housing
    for y in (0, 46):
        im.rect(0, y, 96, y + 2, shade(housing, 0.6))
    for x in (2, 90):
        im.rect(x, 6, x + 4, 42, shade(housing, 1.25))                       # its end plates
    im.noise(3, 2868)
    return im


def hand_chain():
    im = lime_brick(32, 160)
    steel = (150, 152, 150)
    im.disc(16, 12, 9, (60, 62, 66))                                         # the chain wheel, up by the shutter
    im.disc(16, 12, 3, (120, 120, 118))
    for x in (8, 24):                                                        # the loop: two runs of links
        for y in range(18, 116, 4):
            if (y // 4) % 2:
                im.rect(x - 1, y, x + 2, y + 4, steel)
            else:
                im.rect(x - 2, y, x + 3, y + 1, steel)
                im.rect(x - 2, y + 3, x + 3, y + 4, steel)
                im.set(x - 2, y + 1, steel); im.set(x - 2, y + 2, steel)
                im.set(x + 2, y + 1, steel); im.set(x + 2, y + 2, steel)
    for y in range(116, 124, 2):
        im.rect(8, y, 25, y + 1, steel)                                      # the loop's foot
    im.rect(4, 96, 28, 102, (54, 56, 60))                                    # the cleat
    im.rect(6, 92, 10, 106, (54, 56, 60))
    im.rect(22, 92, 26, 106, (54, 56, 60))
    return im


def make_store(out):
    out["textures/AJ28DLK.png"] = leaf_rack().png()
    out["textures/AJ28DLT.png"] = out["flats/AJ28DLT.png"] = leaf_rack_top().png()
    out["textures/AJ28DLU.png"] = leaf_rack_now().png()
    out["textures/AJ28DBA.png"] = bars().png()
    out["textures/AJ28DSH.png"] = shutter_shop().png()
    out["textures/AJ28DSI.png"] = shutter_store().png()
    out["textures/AJ28DCH.png"] = hand_chain().png()


# --- the last part, "The last bus" (tools/map_return_square.py): MAP22's look 1 at night, the 13th -------------------
def make_last(out):
    """AJ28DN4 door 4's route plate (the bus's piece over the door, as gfx_dayreturn draws AJEN4, its plate N4 and the
    hours 23.30 - 4.30); AJ28DT4 the shelter's timetable on look 1's steel, the eight lines as MAP22's lists them (line
    4 N4 with its hours where MAP22's has a dash), drawn at twice the size: patch AJ28DT4H; AJ28DKP the kiosk's shut
    front with the 13th's paper in its glazed board (look 1's painter, drawn at twice the size as MAP22's pictures:
    patch AJ28DKPH, scaled in textures.txt); sprite AJJSE0 the stop's post as look 1 draws it THEN, its clock at a
    quarter to twelve (town.zs AjarTownStand args[0] 5); AJ28DBD the shelter's brass door (look 1's, with its lock plates
    3 and 4 since task same-town: one face of the door in every map) and AJ28DMD the museum's door (AJQMD1's) without."""
    import gfx_dayreturn as GD
    import gfx_look22
    import gfx_clock
    from gfx_power import Wall
    look1 = gfx_look22.module(1)
    red = (170, 30, 26)

    def big(im, s, x, y, c, k=2):                       # gfx_night's 3x5 face, k pixels a dot
        for n, ch in enumerate(s):
            g = GN.FONT[ch]
            for j in range(5):
                for i in range(3):
                    if g[j * 3 + i] == "1":
                        im.rect(x + (n * 4 + i) * k, y + j * k, x + (n * 4 + i + 1) * k, y + (j + 1) * k, c)

    def hours(im, x, y, c, first="23.30", last="4.30"):    # FIRST-LAST in gfx_night's face, the dash drawn
        GN.text(im, first, x, y, c)
        w = len(first) * 4
        im.rect(x + w, y + 2, x + w + 3, y + 3, c)
        GN.text(im, last, x + w + 4, y, c)

    top = Img(64, 48, GD.FRESH)                         # as gfx_dayreturn.bus draws the piece over door 4 of the 10
    top.rect(0, 0, 64, 9, GD.STRIPE)
    top.rect(0, 9, 64, 11, shade(GD.STRIPE, 0.6))
    top.noise(3, 2200 + 40 + 4)
    GD.new_plate(top, 3, 15, 61, 45)
    big(top, "N4", 32 - 7, 18, GD.INK)
    hours(top, 32 - 19, 35, red)
    out["textures/AJ28DN4.png"] = top.png()

    top = Img(64, 48, GD.FRESH)                         # door 5's piece: 5 ВОКЗАЛ, 4.00-23.10
    top.rect(0, 0, 64, 9, GD.STRIPE)
    top.rect(0, 9, 64, 11, shade(GD.STRIPE, 0.6))
    top.noise(3, 2200 + 40 + 5)
    GD.new_plate(top, 3, 15, 61, 45)
    big(top, "5", 9, 18, GD.INK)
    GD.cyr(top, "ВОКЗАЛ", 20, 21, GD.INK, 1)
    hours(top, 12, 35, red, "4.00", "23.10")
    out["textures/AJ28DN5.png"] = top.png()

    # the timetable on look 1's shelter steel (its slot TT's way), drawn at twice the size as the kiosk's paper (patch
    # AJ28DT4H, scaled in textures.txt): the stop's sign, then the eight lines as MAP22's timetable lists them (branch
    # owed-small, gfx_dayreturn.timetable_on: 3 the number alone, 6 ИНСТИТУТ), each with its first and last bus; line 4
    # is N4 here, and N4's and 5's hours are in red (the night line, and 5 with the first bus of the morning)
    def timetable(night_lines):
        w = Wall(64, 128, 128, 0, 64)
        look1.WALLS["SS"](w)
        tt = gfx_look22.double(w)
        im = tt.im
        im.rect(12, 4, 116, 40, (236, 232, 214))           # the stop's sign
        im.frame(12, 4, 116, 40, (40, 60, 100), 3)
        im.disc(64, 22, 14, (40, 60, 100))
        im.disc(64, 22, 11, (236, 232, 214))
        text(im, "A", 60, 17, (40, 60, 100), 2)
        im.rect(2, 44, 126, 252, (244, 242, 236))          # the timetable, pinned
        im.frame(2, 44, 126, 252, (120, 118, 110), 2)
        day = (60, 60, 70)
        for k, (n, words, first, last) in enumerate((("1", "ГОСТИНИЦА", "5.30", "23.00"), ("2", "ТЕАТР", "6.00", "22.30"),
                                                     ("3", "", "6.30", "22.00"), ("N4", None, "23.30", "4.30"),
                                                     ("5", "ВОКЗАЛ", "4.00", "23.10"), ("6", "ИНСТИТУТ", "6.00", "21.30"),
                                                     ("7", "ДЕПО", "5.45", "23.15"), ("8", "ПЕРЕСАДКА", "6.15", "22.45"))):
            y = 48 + k * 25                                 # a row: the number and the place 10 high, the hours 10 high
            night = n in night_lines
            if words is None:                               # line 4: the night line, N4
                big(im, "N4", 4, y, GD.INK)
            else:
                digit(im, n, 4, y, GD.INK, 2)
                if words:
                    GD.cyr(im, words, 14, y, day, 2)
            c = red if night else day
            big(im, first, 14, y + 13, c)
            x = 14 + len(first) * 8
            im.rect(x, y + 17, x + 6, y + 19, c)
            big(im, last, x + 8, y + 13, c)
        for x, y in ((5, 47), (121, 47), (5, 247), (121, 247)):
            im.rect(x, y, x + 2, y + 2, (150, 40, 40))
        return tt, im

    tt, im = timetable(("N4", "5"))
    out["patches/AJ28DT4H.png"] = im.png()
    # >>> the last part's third version (task map28-lines): MAP28's own timetable, LINE 2's hours in red too (it runs on
    # the stop's clock); AJ28DT4 stays as it was (MAP29's square shows it)
    # (the dressing, task map28-dress-b: MAP22's sheet at night, its eight rows and N4 as a row of its own:
    # gfx_return_dressb.timetable28)
    import gfx_return_dressb
    tt2, im2 = gfx_return_dressb.timetable28(look1)
    out["patches/AJ28DT2H.png"] = im2.png()
    # <<< the third version

    b = Wall(64, 128, 128, 0, 64)                       # the kiosk's front (look 1's KS, shown 0..128) and the paper
    look1.WALLS["KS"](b)
    p = gfx_look22.double(b)
    look1.PICTURES["paper"](p, dict(w=64, words=("THE 13TH", "THE INSTITUTE: THE 15TH")))
    out["patches/AJ28DKPH.png"] = p.im.png()
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP28's last part (tools/gfx_return_depot.py make_last): the kiosk's paper, twice the size\n"
                                 f'WallTexture "AJ28DKP", {p.w}, {p.H}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                                 '\tPatch "AJ28DKPH", 0, 0\n}\n'
                                 "// the shelter's timetable, twice the size\n"
                                 f'WallTexture "AJ28DT4", {tt.w}, {tt.H}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                                 '\tPatch "AJ28DT4H", 0, 0\n}\n'
                                 "// the third version's: MAP28's own, LINE 2 in red (map_return_square.TIMETABLE2)\n"
                                 f'WallTexture "AJ28DT2", {tt2.w}, {tt2.H}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                                 '\tPatch "AJ28DT2H", 0, 0\n}\n').encode()

    im, grab = look1.s_stand(hm=gfx_clock.STOPPED)
    out["sprites/AJJSE0.png"] = im.png(grab=grab)
    for L, (h, mi) in zip("FGHI", ((4, 0), (4, 30), (23, 10), (23, 30))):     # the post at the stop's clock's hours
        im, grab = look1.s_stand(hm=(h % 12, mi))
        out[f"sprites/AJJS{L}0.png"] = im.png(grab=grab)

    # the shelter's brass door as look 1 draws its slot SD (gfx_look22.on_image: gfx_dayreturn.brass_door_on on the
    # shelter's steel), LINE 6 over it, its lock plates 3 and 4 as MAP22 THEN's: the same door on the same days (task
    # same-town, 2026-12-28; without them until then, MAP28 having no numbered keys)
    w = Wall(64, 128, 128, 0, 64)
    look1.WALLS["SS"](w)
    out["textures/AJ28DBD.png"] = GD.brass_door_on(w.im).png()
    # the same door from the stair (AJ28DBB): its leaf and lintel on the passage's wall (the night room's AJXW2), no
    # plate over it
    base = unpng(out["textures/AJXW2.png"]) if "textures/AJXW2.png" in out else None
    back = Img(64, 128, (92, 88, 96))
    if base:
        for y in range(128):
            for x in range(64):
                back.px[y * 64 + x] = list(base.px[(y % base.h) * base.w + x % base.w])
    keep = [list(q) for q in back.px[:28 * 64]]
    back = GD.brass_door_on(back, locks="")
    back.px[:28 * 64] = keep
    out["textures/AJ28DBB.png"] = back.png()

    # the museum's door from the square as gfx_square draws AJQMD1 (the museum's front over 32 rows, its lintel, the
    # leaf under it), the leaf the plain room door's (gfx.py AJHDOR: its small brass plate and its knob) in place of
    # the locked one's (AJHK1, the lock plate 1)
    face, leaf = unpng(out["textures/AJQMD1.png"]), unpng(out["textures/AJHDOR.png"])
    for y in range(96):
        face.px[(32 + y) * 64:(33 + y) * 64] = [list(q) for q in leaf.px[(leaf.h - 96 + y) * 64:(leaf.h - 95 + y) * 64]]
    out["textures/AJ28DMD.png"] = face.png()
    make_theatre(out, big, hours, red)


# >>> the last part's third version (task map28-lines, 2026-12-10): line 2 to the theatre --------------------------------
FACES_LAST = [22 * 60 + 30]             # night.zs AjarNight.FACES after FACES_MORE: 22.30, LINE 2's last (frame S)


def playbill():
    """The playbill stand's face (AJ28LPB), drawn at twice the size: a patch 128 by 208 (2 pixels a unit), shown 64 by
    104 through textures.txt. Redrawn 2026-12-11 (Vadim of the first, image5: "is this real graphics or just draft?":
    smileys in rings, grey bars for print, two legs painted on a black field on what is a solid block, 64 by 16 and 104
    high, map_return_theatre.STANDS). Now the block is drawn as what it is, a theatre's free-standing display case, from
    the floor up: a skirting; a panelled timber base (one sunk panel, its moulding and raised field lit from the upper
    left, as the foyer's panels); a sill; the bill in a moulded frame with a gilt inner edge; a top rail with a small
    cornice. The bill: the red head band with ТЕАТР, the two theatre masks in gilt (comedy before tragedy, tilted apart,
    a ribbon tied between them), the red 13 (the day), three lines of print (ОПЕРА / НАЧАЛО В 19.00 / КАССА С 12.00),
    a printed border; the paper a little yellowed, in the frame's shade along its top and left."""
    from gfx_bus import cyr, CYR
    timber, gilt, red, ink = (128, 92, 58), (204, 168, 84), (150, 32, 36), (44, 36, 32)
    W, H = 128, 208
    im = Img(W, H, timber)

    def grain(x0, y0, x1, y1, base, across, seed):
        """Timber with its grain: streaks along the member, a little lighter and darker."""
        r = random.Random(seed)
        im.rect(x0, y0, x1, y1, base)
        n = (y1 - y0) if across else (x1 - x0)
        length = (x1 - x0) if across else (y1 - y0)
        for k in range(n):
            if r.random() < 0.45:
                f = r.choice((0.86, 0.9, 1.08))
                a = r.randrange(max(1, length))
                b = min(length, a + r.randint(length // 4 + 1, length))
                for t in range(a, b):
                    x, y = (x0 + t, y0 + k) if across else (x0 + k, y0 + t)
                    im.set(x, y, shade(base, f))

    def profile(x0, y0, x1, y1, bands):
        """A moulding round a rectangle: `bands` from the outer edge in, each (lit, shaded): the top and left members
        take the first colour, the bottom and right the second, mitred at the corners; None leaves what is there."""
        for y in range(y0, y1):
            for x in range(x0, x1):
                d = min(x - x0, x1 - 1 - x, y - y0, y1 - 1 - y)
                if d >= len(bands):
                    continue
                lit = min(x - x0, y - y0) <= min(x1 - 1 - x, y1 - 1 - y)
                c = bands[d][0 if lit else 1]
                if c is not None:
                    im.set(x, y, c)

    def tone(f, g):
        return (shade(timber, f), shade(timber, g))

    # --- the case, from the floor up
    grain(0, 0, W, H, timber, False, 1)
    # the skirting (rows 196..207): darker, a bead at its top
    grain(0, 196, W, H, shade(timber, 0.62), True, 2)
    im.rect(0, 196, W, 197, shade(timber, 0.95))
    im.rect(0, 197, W, 198, shade(timber, 0.45))
    im.rect(0, 207, W, 208, shade(timber, 0.35))
    # the base (154..196): stiles and rails, one sunk panel in a moulding, its field raised
    grain(0, 154, W, 196, timber, True, 3)
    grain(12, 160, 116, 191, shade(timber, 0.96), True, 4)
    profile(12, 160, 116, 191, [(shade(timber, 0.5), shade(timber, 0.5)),         # the moulding's sunk edge
                                tone(0.72, 1.22), tone(0.8, 1.12), tone(0.62, 1.3),   # its slopes: shade top left
                                (None, None),
                                tone(1.24, 0.74), tone(1.16, 0.8), tone(1.08, 0.86)])   # the field's bevel, lit top left
    # the sill (148..154): its lit nose, its face, the shadow under it
    grain(0, 148, W, 154, shade(timber, 1.04), True, 5)
    im.rect(0, 148, W, 150, shade(timber, 1.32))
    im.rect(0, 152, W, 154, shade(timber, 0.5))
    # the top rail and its cornice (0..10)
    grain(0, 0, W, 10, timber, True, 6)
    im.rect(0, 0, W, 2, shade(timber, 0.82))                     # the cornice's fascia
    im.rect(0, 2, W, 4, shade(timber, 1.3))                      # its bead, lit
    im.rect(0, 4, W, 6, shade(timber, 0.55))                     # the cove under it, in shade
    im.rect(0, 9, W, 10, shade(timber, 0.7))
    # the bill's frame (10..148): stiles and rails with grain, then the moulding and its gilt inner edge
    grain(0, 10, 12, 148, timber, False, 7)
    grain(W - 12, 10, W, 148, timber, False, 8)
    grain(0, 10, W, 20, timber, True, 9)
    grain(0, 138, W, 148, timber, True, 10)
    profile(2, 10, W - 2, 148, [(shade(timber, 0.55), shade(timber, 0.45)), tone(1.3, 0.78), tone(1.18, 0.84),
                                (None, None), (None, None), (None, None), tone(0.95, 0.82),
                                tone(0.7, 0.62), (shade(gilt, 1.22), shade(gilt, 0.72)),
                                (shade(gilt, 1.05), shade(gilt, 0.62)), ((40, 30, 22), (40, 30, 22))])
    for x in (0, 1):                                             # the case's arrises: lit left, shaded right
        im.rect(x, 0, x + 1, H, shade(timber, 1.2 - 0.1 * x))
        im.rect(W - 1 - x, 0, W - x, H, shade(timber, 0.6 + 0.1 * x))

    # --- the bill (13..115 across, 21..137 down), a little yellowed, the frame's shade along its top and left
    x0, y0, x1, y1 = 13, 21, W - 13, 137
    paper = (230, 220, 186)
    im.rect(x0, y0, x1, y1, paper)
    for y in range(y0, y1):
        for x in range(x0, x1):
            d = min(x - x0, y - y0)
            if d < 4:
                im.set(x, y, shade(paper, 0.8 if d < 2 else 0.9))
    im.frame(x0 + 5, y0 + 5, x1 - 4, y1 - 4, shade(red, 0.9), 1)        # the printed border, a double rule
    im.frame(x0 + 7, y0 + 7, x1 - 6, y1 - 6, shade(red, 0.9), 1)
    bx0, bx1 = x0 + 9, x1 - 8                                    # the head band: ТЕАТР
    im.rect(bx0, y0 + 9, bx1, y0 + 25, red)
    im.rect(bx0, y0 + 24, bx1, y0 + 25, shade(red, 0.7))
    word = "ТЕАТР"
    cyr(im, word, (bx0 + bx1) // 2 - (len(word) * 12 - 2) // 2, y0 + 12, (240, 228, 196), 2)

    # --- the masks: comedy before tragedy, tilted apart, a ribbon tied between their brows
    rib = (168, 30, 40)

    def strip(pts, w, c, dark):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            n = max(1, int(math.hypot(bx - ax, by - ay) * 2))
            for k in range(n + 1):
                im.disc(ax + (bx - ax) * k / n, ay + (by - ay) * k / n, w, c)
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):             # its fold: a darker line along its lower edge
            n = max(1, int(math.hypot(bx - ax, by - ay) * 2))
            for k in range(n + 1):
                im.set(int(ax + (bx - ax) * k / n + w * 0.6), int(ay + (by - ay) * k / n + w * 0.6), dark)

    my = y0 + 47                                                 # the masks' middle row
    for s in (-1, 1):                                            # the ribbon's two ends, trailing down behind them
        strip([(64, my - 15), (64 + s * 12, my - 18), (64 + s * 24, my - 14), (64 + s * 32, my - 2),
               (64 + s * 34, my + 12), (64 + s * 38, my + 20)], 2.0, rib, shade(rib, 0.6))

    def mask(cx, cy, tilt, happy):
        a, b = 13.5, 17.0                                        # half width, half height
        ca, sa = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))
        rim = shade(gilt, 0.42)

        def local(x, y):
            dx, dy = x + 0.5 - cx, y + 0.5 - cy
            return (dx * ca + dy * sa) / a, (-dx * sa + dy * ca) / b

        def inside(u, v):
            narrow = 1 - 0.42 * max(0.0, v) ** 1.3               # an oval narrowing to the chin
            return (u / narrow) ** 2 + v * v <= 1

        def eye(u, v):
            for ex in (-0.42, 0.42):
                du, dv = u - ex, v + 0.2
                if happy:                                        # arched up: a crescent, its points down
                    if (du / 0.24) ** 2 + (dv / 0.17) ** 2 <= 1 and (du / 0.19) ** 2 + ((dv - 0.1) / 0.13) ** 2 > 1:
                        return True
                else:                                            # slanting down to the outside
                    k = 0.55 if ex > 0 else -0.55
                    if (du / 0.22) ** 2 + ((dv - k * du) / 0.09) ** 2 <= 1:
                        return True
            return False

        def mouth(u, v):
            if happy:                                            # open, laughing, its corners up
                q = 1 - (u / 0.52) ** 2
                return q > 0 and 0.28 + 0.1 * q <= v <= 0.28 + 0.42 * q
            q = 1 - (u / 0.46) ** 2                              # open, its corners down
            return q > 0 and 0.78 - 0.4 * q <= v <= 0.78 - 0.2 * q

        def brow(u, v):
            for ex in (-0.42, 0.42):
                du = u - ex
                if abs(du) > 0.3:
                    continue
                if happy:
                    ln = -0.5 - 0.1 * (1 - (du / 0.3) ** 2)      # arched
                else:
                    ln = -0.46 - 0.16 * (du if ex < 0 else -du) / 0.3     # its inner end raised
                if abs(v - ln) < 0.055:
                    return True
            return False

        box = int(max(a, b)) + 2
        cells = {}
        for y in range(int(cy) - box, int(cy) + box + 1):
            for x in range(int(cx) - box, int(cx) + box + 1):
                cells[(x, y)] = inside(*local(x, y))
        for (x, y), ins in cells.items():
            if not ins:
                continue
            u, v = local(x, y)
            if not all(cells.get((x + i, y + j), False) for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                c = rim                                          # its edge
            elif eye(u, v) or mouth(u, v):
                c = (34, 22, 18)                                 # cut through: the dark behind
            elif eye(u, v - 0.06) or mouth(u, v - 0.06):
                c = shade(gilt, 0.55)                            # the cut's lower lip, in its own shade
            elif brow(u, v):
                c = shade(gilt, 0.58)
            else:
                lx = u * ca - v * sa * (b / a)                   # where it faces, the page's way: lit from the left
                r = (u * u + v * v) ** 0.5
                if lx < -0.5 and v < -0.2:
                    f = 1.34
                elif lx < -0.2:
                    f = 1.16
                elif lx > 0.5 or (r > 0.86 and lx > 0):
                    f = 0.7
                elif lx > 0.15:
                    f = 0.86
                else:
                    f = 1.0
                if 0.05 < v < 0.25 and abs(u) > 0.45:            # the cheeks' round
                    f *= 1.08 if u < 0 else 0.92
                c = shade(gilt, f)
            im.set(x, y, c)

    mask(75, my + 1, 14, False)                                  # tragedy, behind, to the right, tilted right
    mask(53, my, -14, True)                                      # comedy, in front, to the left, tilted left
    im.disc(64, my - 15, 3.2, rib)                               # the knot and the bow's two loops
    for s in (-1, 1):
        for k in range(6):
            im.disc(64 + s * (3 + k), my - 16 - (k < 3) * 2 + (k > 3), 2.8 - k * 0.15, rib)
        im.set(64 + s * 6, my - 18, shade(rib, 0.6))                  # the loop's hollow
    im.set(63, my - 16, shade(rib, 1.4))
    im.set(64, my - 13, shade(rib, 0.6))

    # --- the 13th, large: the day everything in MAP28 points at
    digit(im, "1", 46, y0 + 66, red, 4)
    digit(im, "3", 66, y0 + 66, red, 4)

    # --- the print: three lines, cyr's capitals and gfx_night's figures
    def width(s):
        return sum(6 if ch in CYR else 4 for ch in s) - 1

    def line(s, y, c):
        x = 64 - width(s) // 2
        for ch in s:
            if ch in CYR:
                cyr(im, ch, x, y, c, 1)
                x += 6
            else:
                GN.text(im, ch, x, y, c)
                x += 4

    line("ОПЕРА", y0 + 89, ink)
    im.rect(64 - 18, y0 + 95, 64 + 18, y0 + 96, shade(red, 0.9))        # a rule under the play's name
    line("НАЧАЛО В 19.00", y0 + 97, ink)
    line("КАССА С 12.00", y0 + 104, ink)

    # a little noise: less over the paper than over the timber
    r2 = random.Random(2990)
    for y in range(H):
        for x in range(W):
            p = im.px[y * W + x]
            n = 3 if x0 <= x < x1 and y0 <= y < y1 else 4
            d = r2.randint(-n, n)
            for i in range(3):
                p[i] = max(0, min(255, p[i] + d))
    return im


def make_theatre(out, big, hours, red):
    """The third version's pictures (tools/map_return_square.py, tools/map_return_theatre.py):
      AJ28DN2  64 by 48   door 2's route plate on the 10: 2 ТЕАТР, 6.00-22.30 (as door 5's)
      sprites AJNG / AJNS / AJNO S  the stop's and the master clock at 22.30 (FACES_LAST: night.zs FACES[18])
      sprites AJJSJ0, AJJSK0  the stop's post at 6.00 and 22.30 (map28depot.zs POST_HOURS)
      AJ28LPB  64 by 104  a playbill stand in the theatre's foyer: a display case, the bill in its frame (playbill();
                          patch AJ28LPBH at twice the size, textures.txt)
      AJ28LPS  64 by 112  the property store's prop shelves: masks, crowns, goblets, a skull, candlesticks, a globe
      AJ28LCR  64 by 80   a costume rail: the steel rail, the costumes hanging on it
      AJ28LFL  64 by 128  a painted flat's face: a column and a drape on a dark painted wall (AJ28LFB its back: raw
                          canvas, the timber frame and brace)
      AJ28LHM  64 by 40   a wicker hamper's side, two straps; AJ28LHT its lid (texture and flat)"""
    import gfx_dayreturn as GD
    import gfx_look22
    look1 = gfx_look22.module(1)
    top = Img(64, 48, GD.FRESH)
    top.rect(0, 0, 64, 9, GD.STRIPE)
    top.rect(0, 9, 64, 11, shade(GD.STRIPE, 0.6))
    top.noise(3, 2200 + 40 + 2)
    GD.new_plate(top, 3, 15, 61, 45)
    big(top, "2", 9, 18, GD.INK)
    GD.cyr(top, "ТЕАТР", 20, 21, GD.INK, 1)
    hours(top, 12, 35, red, "6.00", "22.30")
    out["textures/AJ28DN2.png"] = top.png()

    first = len(map_night.HOURS) + len(FACES_HILL) + len(FACES_MORE)
    for f, v in enumerate(FACES_LAST, first):
        L = chr(65 + f)
        out[f"sprites/AJNG{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = GN.clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = GN.clock(v, "now").png(grab=(20, 40))
    for L, (h, mi) in zip("JK", ((6, 0), (22, 30))):
        im, grab = look1.s_stand(hm=(h % 12, mi))
        out[f"sprites/AJJS{L}0.png"] = im.png(grab=grab)

    def tex(name, im):
        out[f"textures/{name}.png"] = im.png()

    timber, dark = (128, 92, 58), (26, 22, 20)
    # the playbill stand: a display case with the bill in its frame (playbill()), drawn at twice the size as the kiosk's
    # paper (make_last: patch AJ28DKPH), the texture AJ28LPB 64 by 104 in the map as before (textures.txt gives the
    # patch's own size in its pixels, 128 by 208, and the scale)
    im = playbill()
    out["patches/AJ28LPBH.png"] = im.png()
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("// MAP28's theatre (tools/gfx_return_depot.py playbill): the playbill stand, twice the size\n"
                                 f'WallTexture "AJ28LPB", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                                 '\tWorldPanning\n'             # (the foyer's pools cut the stands' long sides)
                                 '\tPatch "AJ28LPBH", 0, 0\n}\n').encode()

    # the prop shelves: three boards on uprights, what a theatre keeps on them
    rnd = random.Random(2992)
    im = Img(64, 112, (34, 30, 28))
    for x in (0, 60):
        im.rect(x, 0, x + 4, 112, shade(timber, 0.85))
    gold, white, silver = (214, 176, 72), (232, 226, 210), (180, 184, 190)
    for y in (34, 72, 108):
        im.rect(4, y, 60, y + 4, shade(timber, 1.0))
        x = 6
        while x < 54:
            kind = rnd.choice(("mask", "crown", "goblet", "skull", "candle", "globe", "box"))
            if kind == "mask":
                im.disc(x + 6, y - 9, 6, white)
                im.rect(x + 3, y - 11, x + 5, y - 9, dark)
                im.rect(x + 7, y - 11, x + 9, y - 9, dark)
                w = 12
            elif kind == "crown":
                im.rect(x, y - 8, x + 12, y, gold)
                for k in range(3):
                    im.rect(x + k * 5, y - 13, x + k * 5 + 2, y - 8, gold)
                im.set(x + 6, y - 5, (180, 30, 40))
                w = 12
            elif kind == "goblet":
                im.rect(x + 1, y - 14, x + 9, y - 9, gold)
                im.rect(x + 4, y - 9, x + 6, y - 2, gold)
                im.rect(x + 2, y - 2, x + 8, y, gold)
                w = 10
            elif kind == "skull":
                im.disc(x + 5, y - 7, 5, white)
                im.rect(x + 2, y - 8, x + 4, y - 6, dark)
                im.rect(x + 6, y - 8, x + 8, y - 6, dark)
                w = 10
            elif kind == "candle":
                im.rect(x + 2, y - 4, x + 8, y, silver)
                im.rect(x + 4, y - 18, x + 6, y - 4, silver)
                im.rect(x + 4, y - 24, x + 6, y - 18, white)
                w = 10
            elif kind == "globe":
                im.disc(x + 7, y - 10, 7, (70, 110, 150))
                im.rect(x + 3, y - 12, x + 9, y - 10, (90, 140, 80))
                im.rect(x + 6, y - 3, x + 8, y, gold)
                w = 14
            else:
                c = rnd.choice(((150, 40, 36), (60, 96, 140), (176, 160, 120)))
                im.rect(x, y - 12, x + 12, y, c)
                im.rect(x, y - 12, x + 12, y - 10, shade(c, 1.3))
                w = 12
            x += w + rnd.randint(1, 3)
    im.noise(4, 2993)
    tex("AJ28LPS", im)

    # the costume rail: the rail on its uprights, the costumes on hangers
    rnd = random.Random(2994)
    im = Img(64, 80, (22, 20, 22))
    steel = (150, 154, 160)
    im.rect(0, 4, 64, 7, steel)
    im.rect(0, 4, 64, 5, shade(steel, 1.3))
    x = 1
    colours = ((150, 30, 40), (40, 60, 120), (200, 170, 60), (60, 110, 70), (120, 60, 140), (220, 214, 200),
               (30, 30, 34), (170, 90, 40))
    while x < 62:
        w = rnd.randint(7, 12)
        c = rnd.choice(colours)
        long = rnd.random() < 0.5
        bottom = 76 if long else rnd.randint(48, 60)
        im.rect(x + w // 2, 7, x + w // 2 + 1, 10, steel)        # the hanger's hook
        im.rect(x + 1, 10, min(62, x + w - 1), 14, shade(c, 1.15))  # the shoulders
        im.rect(x, 14, min(63, x + w), bottom, c)
        for k in range(x + 2, min(63, x + w), 3):                # its folds
            im.rect(k, 18, k + 1, bottom, shade(c, 0.72))
        if rnd.random() < 0.4:                                   # gold braid, buttons
            im.rect(x, 22, min(63, x + w), 24, (214, 176, 72))
        x += w - rnd.randint(0, 2)
    im.noise(4, 2995)
    tex("AJ28LCR", im)

    # the painted flat's face (mended 2026-12-10: the garden under a summer sky read as a window onto day): a fluted
    # column and a crimson drape caught up with a gold cord, on a dark painted wall, brush-marked, the timber frame showing
    # at its edges; nothing in it could be glass
    im = Img(64, 128, (58, 40, 44))
    for y in range(0, 128, 3):                                   # the painted wall: uneven brushing
        im.rect(0, y, 64, y + 2, shade((58, 40, 44), 0.9 + 0.2 * rnd.random()))
    stone = (206, 194, 168)
    im.rect(6, 12, 26, 20, stone)                                # the capital
    im.rect(4, 8, 28, 12, shade(stone, 1.1))
    im.rect(8, 20, 24, 112, stone)                               # the shaft, fluted
    for x0 in range(9, 24, 4):
        im.rect(x0, 22, x0 + 1, 110, shade(stone, 0.75))
    im.rect(8, 20, 10, 112, shade(stone, 1.15))
    im.rect(4, 112, 28, 120, shade(stone, 0.9))                  # the base
    crimson = (150, 24, 36)
    for x0 in range(30, 62, 4):                                  # the drape, in folds, caught up at its middle
        c = shade(crimson, 1.15 if (x0 // 4) % 2 else 0.8)
        im.rect(x0, 4, x0 + 4, 60, c)
        im.rect(x0 + (x0 - 30) // 4, 60, x0 + 4 + (x0 - 30) // 4, 122, c)
    im.rect(30, 56, 62, 60, (214, 176, 72))                      # the gold cord
    im.disc(44, 66, 3, (214, 176, 72))
    im.rect(43, 66, 45, 76, (214, 176, 72))
    im.rect(28, 0, 64, 4, (200, 160, 60))                        # the pelmet's fringe
    for x in (0, 61):                                            # the frame's timber at the edges
        im.rect(x, 0, x + 3, 128, shade(timber, 1.0))
    im.rect(0, 0, 64, 2, shade(timber, 1.0))
    im.rect(0, 125, 64, 128, shade(timber, 0.8))
    im.noise(5, 2996)
    tex("AJ28LFL", im)
    # its back: raw canvas on the timber frame, a toggle rail across and a diagonal brace, the scene's number stencilled
    im = Img(64, 128, (196, 184, 156))
    im.noise(8, 2999)
    for x in (0, 58):
        im.rect(x, 0, x + 6, 128, shade(timber, 1.0))
        im.rect(x, 0, x + 1, 128, shade(timber, 1.2))
    for y in (0, 60, 122):                                       # the top, the toggle rail, the bottom
        im.rect(0, y, 64, y + 6, shade(timber, 0.95))
        im.rect(0, y, 64, y + 1, shade(timber, 1.2))
    for k in range(52):                                          # the brace, corner to rail
        im.rect(6 + k, 120 - k, 10 + k, 124 - k, shade(timber, 0.85))
    text(im, "II", 30, 20, (70, 60, 50), 2)
    im.rect(20, 86, 24, 90, (40, 40, 44))                        # a cleat, the lash line's
    tex("AJ28LFB", im)

    # the hamper: wicker, two leather straps, a brass label
    def wicker(w, h, seed):
        im = Img(w, h, (150, 118, 70))
        for y in range(0, h, 4):
            for x in range(0, w, 4):
                c = (176, 140, 86) if (x // 4 + y // 4) % 2 else (124, 96, 56)
                im.rect(x, y, x + 4, y + 2, c)
                im.rect(x, y + 2, x + 4, y + 4, shade(c, 0.85))
        im.noise(5, seed)
        return im
    im = wicker(64, 40, 2997)
    for x in (12, 46):
        im.rect(x, 0, x + 6, 40, (92, 52, 30))
        im.rect(x + 1, 18, x + 5, 22, (200, 170, 80))
    im.rect(26, 14, 38, 24, (200, 170, 80))
    im.frame(26, 14, 38, 24, (120, 96, 40), 1)
    im.rect(0, 0, 64, 2, (100, 72, 40))
    tex("AJ28LHM", im)
    im = wicker(64, 64, 2998)
    for x in (12, 46):
        im.rect(x, 0, x + 6, 64, (92, 52, 30))
    out["textures/AJ28LHT.png"] = out["flats/AJ28LHT.png"] = im.png()
# <<< the last part's third version


if __name__ == "__main__":
    o = {}
    make(o)
    print(sorted(o))
