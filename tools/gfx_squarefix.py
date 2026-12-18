"""The square's depot wall, mended after Vadim's play notes of 2026-12-16 (task notes-square; PLAN.md, "The square with
the bus: the bus's shut doors, YELLOW's canopy, the bus gate NOW, MAP28's strip"). Drawn in the family of the old
fence's pictures (gfx_square: the concrete CONC, the lime brick LIME, grime() and crack()), each part a body: lit along
its top and left edge, shaded along its bottom and right.

YELLOW's canopy's pier (square22.CANOPY_PIER: the depot's wall risen the canopy's width to its top, a solid 3D floor
from the wall's top at 144 to 160, its sides the upper of the lines round it, laid from the top):
  textures/AJQPC0   the pier's face by day, 64 by 16: a precast coping cap (its top lit, its drip's shadow under it)
                    on a course of the yard's lime brick
  textures/AJQPC    the same forty years on: the cap stained and chipped, moss on its top and in its joints, the brick
                    under it dirty, a rust stain from a cramp
  textures/AJQPL0, AJQPL   its face on the lane's side, over the fence's panels: the cap on the fence's concrete
YELLOW's canopy's posts (square22.canopy_posts: one under each outer corner, 8 square, from the yard's ground to the
canopy's underside at 144, a lower top-pegged there):
  textures/AJQPP0   a post's face by day, 8 by 96: square steel in the canopy's grey (AJTRIM's), its head and base
                    plates bolted
  textures/AJQPP    the same forty years on: the paint flaked to rust, rust run from the head plate and the bolts, the
                    foot rusted through and splashed with dirt, moss on the base plate
The depot's porch's posts on the lane (square22.porch_posts, task notes-porch-30, 2026-12-18: one under each outer
corner of the DEPOT porch, from the lane's ground to the porch's underside at 128):
  textures/AJQPD0, AJQPD   the same post by day and forty years on, drawn for its 128 (8 by 128), its columns turned
                           round by 4: laid by its place in the world, every face of the posts starting at 4 (mod 8)

The depot's bus gate NOW (map_dayreturn DGATE: the opening in the wall under the fence, opened THEN and left so for
forty years; its leaf sunk to 16 over the lane, three steps of 16 behind it up to the yard's 48). THEN stays the trim's
clean steel (AJTRIM, AJTRIMF). Vadim's note: opened THEN and left so for forty years, NOW it looked new.
  textures/AJ22GJN  the opening's jambs: the wall's concrete broken back, 64 by 144, row 0 at the wall's top (a lower,
                    top-pegged at 144), laid by its place along the wall: the edge at the top broken, bent ends of the
                    reinforcement standing out of it with their rust run down the face, spalled patches with a bar
                    showing, cracks, the damp rising from the steps with moss in it
  textures/AJ22GRN  a step's riser, 64 by 16, row 0 at the step's nosing: worn concrete, the nosing chipped, a crack,
                    dirt and moss in the joint at its foot, a blade of grass
  flats/AJ22GTN     a step's tread: worn concrete, its aggregate bare, cracks, moss and grass in the joints, dirt
  flats/AJ22GDN     the foot of the opening (the lowest step, level with the sunk leaf): dirt washed in, bits of
                    broken concrete, weeds along it
  flats/AJ22GKN     the leaf's top: its bottom rail rusted through the paint, dirt and weeds caught on it (shut, the top
                    of the wall over the opening; open, the sill at the foot of the steps)
"""
import random

from gfx import Img, shade
from gfx_bus import blend
from gfx_square import CONC, LIME, crack, grime

RUST, RUST_DARK = (112, 70, 40), (46, 32, 22)          # gfx_dayreturn's
MOSS, MOSS_DARK, GRASS = (72, 98, 46), (44, 62, 30), (96, 128, 52)
DIRT, DIRT_DARK = (92, 80, 62), (58, 50, 40)


def coping(now, lane=False):
    """The pier's face, 64 by 16: the cap rows 0..6, its drip's shadow, under it a course of lime brick rows 8..15 (the
    yard's face and the pier's ends), or (`lane`) the fence's concrete, as the panels under it on the lane's side."""
    rnd = random.Random(2961 if now else 2960)
    cap = shade(CONC, 1.08)
    im = Img(64, 16, cap)
    im.noise(5, 2962)
    im.rect(0, 0, 64, 1, shade(cap, 1.16))                                   # the cap's top edge, lit
    im.rect(0, 6, 64, 7, shade(cap, 0.78))                                   # its drip
    im.rect(0, 7, 64, 8, shade(CONC, 0.42))                                  # the shadow under it
    for x in (0, 32):                                                        # the caps' joints
        im.rect(x, 0, x + 1, 7, shade(cap, 0.62))
        im.rect(x + 1, 0, x + 2, 7, shade(cap, 1.1))
    if lane:                                                                 # the fence's concrete, cast
        for y in range(8, 16):
            for x in range(64):
                im.set(x, y, shade(CONC, 0.94 + 0.02 * ((x * 7 + y * 3) % 5) / 4))
        im.rect(0, 8, 64, 9, shade(CONC, 1.08))
        for x in (0, 63):                                                    # the joints of the panels under it
            im.rect(x, 8, x + 1, 16, shade(CONC, 0.62))
    else:
        for x0 in range(-8, 64, 16):                                         # a course of brick, 16 by 8
            c = shade(LIME, rnd.uniform(0.88, 1.06))
            im.rect(max(0, x0), 8, min(64, x0 + 15), 15, c)
            im.rect(max(0, x0), 8, min(64, x0 + 15), 9, shade(c, 1.1))
            if 0 <= x0 + 15 < 64:
                im.rect(x0 + 15, 8, x0 + 16, 16, shade(LIME, 0.66))          # the mortar
        im.rect(0, 15, 64, 16, shade(LIME, 0.66))
    if now:
        for _ in range(5):                                                   # stains run from the cap down
            x, n = rnd.randrange(64), rnd.randrange(4, 14)
            for k in range(n):
                blend(im, x, 1 + k, (46, 44, 38), 0.35 * (1 - k / n))
        for x in range(64):                                                  # moss on the cap's top, in tufts
            if rnd.random() < 0.3:
                for k in range(rnd.randrange(1, 3)):
                    blend(im, x, k, MOSS if k == 0 else MOSS_DARK, 0.75)
        for x1 in (rnd.randrange(4, 20), rnd.randrange(40, 58)):             # chips knocked off the cap's edge
            w = rnd.randrange(3, 6)
            for x in range(x1, x1 + w):
                d = 1 + (x - x1) % 3
                im.rect(x, 0, x + 1, d, shade(CONC, 0.62))
                im.set(x, d, shade(CONC, 0.5))
        for y in range(8, 16):                                               # under it dirty, a rust stain
            for x in range(64):
                blend(im, x, y, (60, 56, 46), 0.18 + 0.02 * (y - 8))
        for k in range(8):
            blend(im, 44, 7 + k, RUST, 0.55 - k * 0.05)
            blend(im, 45, 7 + k, RUST, 0.35 - k * 0.04)
        im.noise(4, 2963)
    return im


def jamb():
    """The bus gate's jambs NOW, 64 by 144: row 0 at the wall's top, its foot (rows 96..128) at the steps."""
    rnd = random.Random(2970)
    base = shade(CONC, 0.86)
    im = Img(64, 144, base)
    im.noise(9, 2971)
    for _ in range(260):                                                     # the aggregate, where the skin has gone
        x, y = rnd.randrange(64), rnd.randrange(144)
        c = shade(base, rnd.choice((0.7, 0.78, 1.12, 1.2)))
        im.set(x, y, c)
        if rnd.random() < 0.4:
            im.set(x + 1, y, shade(c, 0.9))
    # the broken top: the edge bitten back, dark where it is deep
    edge = [rnd.choice((1, 2, 3, 4, 6, 8, 10, 12)) for _ in range(64)]
    for _ in range(2):
        edge = [(edge[max(0, x - 1)] + edge[x] + edge[min(63, x + 1)]) // 3 for x in range(64)]
    for x in range(64):
        for y in range(edge[x]):
            im.set(x, y, shade(CONC, 0.3 + 0.03 * y))                        # the break's far side, in shadow
        im.set(x, edge[x], shade(CONC, 1.22))                                # the broken lip, lit
        im.set(x, edge[x] + 1, shade(CONC, 1.06))
    # spalled patches: the skin gone, rough and darker, a bar showing across each
    for px, py, pw, ph in ((6, 26, 20, 14), (38, 58, 18, 12), (14, 84, 16, 10)):
        for y in range(py, py + ph):
            for x in range(px, px + pw):
                u, v = (x - px - pw / 2) / (pw / 2), (y - py - ph / 2) / (ph / 2)
                if u * u + v * v <= 1 - rnd.random() * 0.25:
                    im.set(x, y, shade(base, rnd.uniform(0.56, 0.7)))
        yy = py + ph // 2
        for x in range(px + 2, px + pw - 2):                                 # the bar: round, rusted, ribbed
            im.set(x, yy - 1, shade(RUST, 1.3))
            im.set(x, yy, RUST if x % 3 else shade(RUST, 0.8))
            im.set(x, yy + 1, RUST_DARK)
        for k in range(rnd.randrange(14, 26)):                               # its rust run down the face
            blend(im, px + pw // 2 + (k // 9) % 2, yy + 2 + k, RUST, 0.55 * (1 - k / 26))
    # the bent ends of the reinforcement out of the broken top: each a bar from the break, bent down over the face,
    # its shadow on the concrete beside it, its rust run under it
    for bx, n, lean in ((7, 12, 1), (26, 16, -1), (45, 10, 1), (58, 14, -1)):
        y0 = edge[bx] - 2
        for k in range(n):
            x = bx + lean * (k // 5)
            y = y0 + k
            im.set(x, y, shade(RUST, 1.25) if k % 4 else RUST)
            im.set(x + 1, y, RUST_DARK)
            blend(im, x + 2, y + 1, (30, 28, 24), 0.45)                      # its shadow
        im.set(bx + lean * ((n - 1) // 5), y0 + n, RUST_DARK)
        for k in range(rnd.randrange(30, 60)):                               # the run under it
            blend(im, bx + lean * ((n - 1) // 5) + (1 if k % 7 > 4 else 0), y0 + n + 1 + k, RUST, 0.5 * (1 - k / 60))
    for _ in range(4):                                                       # cracks
        crack(im, rnd.randrange(4, 60), rnd.randrange(4, 60), rnd.randrange(30, 70), rnd, c=(40, 38, 34), f=0.6)
    for _ in range(6):                                                       # rain streaks from the top
        x, n = rnd.randrange(64), rnd.randrange(30, 90)
        for k in range(n):
            blend(im, x, 4 + k, (48, 46, 40), 0.28 * (1 - k / n))
    for y in range(70, 144):                                                 # the damp rising from the steps
        f = ((y - 70) / 74) ** 1.6
        for x in range(64):
            blend(im, x, y, (40, 42, 32), 0.5 * f)
    for _ in range(9):                                                       # moss in the damp, in cushions
        cx, cy, rx, ry = rnd.randrange(64), rnd.randrange(110, 140), rnd.randrange(4, 10), rnd.randrange(3, 7)
        for y in range(cy - ry, cy + ry + 1):
            for x in range(cx - rx, cx + rx + 1):
                u, v = (x - cx) / rx, (y - cy) / ry
                if u * u + v * v <= 1 - rnd.random() * 0.4:
                    c = MOSS if v > -0.4 else shade(MOSS, 1.25)               # lit on its top
                    blend(im, x % 64, y, c if rnd.random() < 0.8 else MOSS_DARK, 0.8)
    return im


def riser():
    """A step's riser NOW, 64 by 16: row 0 the nosing."""
    rnd = random.Random(2975)
    base = shade(CONC, 0.82)
    im = Img(64, 16, base)
    im.noise(8, 2976)
    im.rect(0, 0, 64, 1, shade(base, 1.22))                                  # the nosing, lit, worn round
    im.rect(0, 1, 64, 2, shade(base, 1.08))
    for x1 in (rnd.randrange(2, 14), rnd.randrange(24, 34), rnd.randrange(46, 56)):     # chips out of it
        w = rnd.randrange(3, 8)
        for x in range(x1, x1 + w):
            d = 2 + min(x - x1, x1 + w - 1 - x)
            im.rect(x, 0, x + 1, d, shade(base, 0.62))
            im.set(x, d, shade(base, 1.12))
    crack(im, rnd.randrange(16, 48), 2, 14, rnd, c=(40, 38, 34), f=0.6)
    for y in range(9, 16):                                                   # dirt and damp at its foot
        for x in range(64):
            blend(im, x, y, DIRT_DARK, 0.18 + 0.07 * (y - 9))
    for x in range(64):                                                      # moss in the joint
        for k in range(rnd.choice((0, 0, 1, 2, 3))):
            blend(im, x, 15 - k, MOSS if k else MOSS_DARK, 0.7)
    for gx in (rnd.randrange(6, 20), rnd.randrange(38, 58)):                 # a blade or two of grass out of it
        for k in range(rnd.randrange(5, 9)):
            im.set(gx + k // 4, 15 - k, GRASS if k % 2 else shade(GRASS, 0.8))
        for k in range(rnd.randrange(3, 6)):
            im.set(gx + 2 - k // 3, 15 - k, shade(GRASS, 0.9))
    return im


def tufts(im, rnd, n, *, spread=3):
    """Grass and weeds in tufts over a flat."""
    for _ in range(n):
        cx, cy = rnd.randrange(64), rnd.randrange(64)
        for _ in range(rnd.randrange(6, 14)):
            x, y = (cx + rnd.randint(-spread, spread)) % 64, (cy + rnd.randint(-spread, spread)) % 64
            im.set(x, y, rnd.choice((GRASS, shade(GRASS, 0.8), MOSS, shade(GRASS, 1.15))))


def rubble(im, rnd, n):
    """Bits of broken concrete on a flat: each lit on one side, its shadow on the other."""
    for _ in range(n):
        x, y, w, h = rnd.randrange(64), rnd.randrange(64), rnd.randrange(2, 5), rnd.randrange(2, 4)
        c = shade(CONC, rnd.uniform(0.9, 1.15))
        for j in range(h):
            for i in range(w):
                im.set((x + i) % 64, (y + j) % 64, shade(c, 1.15 if j == 0 else 1.0 if i < w - 1 else 0.8))
        for i in range(w):
            im.set((x + i + 1) % 64, (y + h) % 64, shade(DIRT_DARK, 0.8))


def tread():
    """A step's tread NOW, 64 by 64."""
    rnd = random.Random(2980)
    base = shade(CONC, 0.8)
    im = Img(64, 64, base)
    im.noise(9, 2981)
    for _ in range(320):                                                     # the aggregate, worn bare
        x, y = rnd.randrange(64), rnd.randrange(64)
        im.set(x, y, shade(base, rnd.choice((0.7, 0.8, 1.15, 1.25))))
    for y in range(64):                                                      # worn smoother down the middle
        for x in range(64):
            if 22 < x < 42:
                blend(im, x, y, shade(base, 1.1), 0.25)
    for _ in range(3):
        crack(im, rnd.randrange(64), rnd.randrange(64), rnd.randrange(20, 50), rnd, c=(40, 38, 34), f=0.7, wrap=True)
    for x in range(64):                                                      # a joint across, moss in it
        im.set(x, 0, shade(base, 0.55))
        if rnd.random() < 0.6:
            im.set(x, 1, MOSS_DARK)
            if rnd.random() < 0.5:
                im.set(x, 63, MOSS)
    for _ in range(5):                                                       # dirt washed in
        cx, cy = rnd.randrange(64), rnd.randrange(64)
        for _ in range(40):
            x, y = (cx + rnd.randint(-5, 5)) % 64, (cy + rnd.randint(-3, 3)) % 64
            blend(im, x, y, DIRT, 0.55)
    tufts(im, rnd, 4)
    rubble(im, rnd, 3)
    return im


def foot():
    """The foot of the opening NOW, 64 by 64: dirt over the sunk leaf, broken concrete, weeds."""
    rnd = random.Random(2985)
    im = Img(64, 64, DIRT)
    im.noise(12, 2986)
    for _ in range(50):
        cx, cy = rnd.randrange(64), rnd.randrange(64)
        for _ in range(10):
            x, y = (cx + rnd.randint(-3, 3)) % 64, (cy + rnd.randint(-2, 2)) % 64
            blend(im, x, y, rnd.choice((DIRT_DARK, shade(DIRT, 1.2), RUST)), 0.4)
    rubble(im, rnd, 14)
    tufts(im, rnd, 10, spread=4)
    return im


def leaf_top():
    """The bus gate's leaf's top NOW, 64 by 64: the rolled shutter's bottom rail seen from above, rusted through its
    paint (the leaf stands as it was left THEN: shut, its top the wall's; open, sunk to 16 at the opening's foot), dirt
    and weeds caught along it."""
    rnd = random.Random(2990)
    im = Img(64, 64, RUST)
    im.noise(14, 2991)
    for y in range(0, 64, 8):                                                # the slats' edges, rolled
        im.rect(0, y, 64, y + 1, RUST_DARK)
        im.rect(0, y + 1, 64, y + 2, shade(RUST, 1.25))
    for _ in range(40):                                                      # the paint left in flakes, blue-grey
        x, y = rnd.randrange(64), rnd.randrange(64)
        im.rect(x, y, x + rnd.randrange(2, 5), y + rnd.randrange(1, 3), (70, 84, 104))
    for _ in range(25):                                                      # holes rusted through
        x, y = rnd.randrange(64), rnd.randrange(64)
        im.rect(x, y, x + rnd.randrange(1, 3), y + 1, (26, 18, 12))
    for _ in range(8):                                                       # dirt caught on it
        cx, cy = rnd.randrange(64), rnd.randrange(64)
        for _ in range(30):
            x, y = (cx + rnd.randint(-4, 4)) % 64, (cy + rnd.randint(-2, 2)) % 64
            blend(im, x, y, DIRT, 0.6)
    tufts(im, rnd, 4, spread=2)
    return im


IRON = (70, 74, 82)                                     # the depot's iron: the canopy's edge's grey (AJTRIM)
POST_W, POST_H = 8, 96
PORCH_POST_H = 128                                      # the depot's porch's posts (square22.PORCH_POST_H)
PORCH_POST_PHASE = 4                                    # ... laid by world position: a face's start at 4 (mod 8)


def post(now, h=POST_H, phase=0):
    """A face of a post under YELLOW's canopy, 8 by 96 (row 0 under the canopy at 144, the foot at the yard's ground):
    a square steel post in the canopy's grey, lit along its left edge, shaded along its right; its head plate under
    the canopy and its base plate on the ground, each bolted. NOW forty years on: the paint flaked to rust in patches,
    rust run down from the head plate and from the bolts, the foot rusted through, dirt splashed up it, moss at the
    base plate. `h`: the same post drawn for another height (the depot's porch's, 128: square22.PORCH_POST_H), not
    stretched: its plates, its foot's rust and dirt the same size, its run of rust as long. `phase`: the picture's
    columns turned round by so many, for a face laid by its place in the world (udmf align) whose start lies at that
    column (square22.porch_posts: a post that a map's grid cuts shows each piece's own part of it)."""
    rnd = random.Random((2971 if now else 2970) + (0 if h == 96 else 10 * h))
    im = Img(POST_W, h, IRON)
    im.noise(3, 2972)
    for y in range(h):                                                       # the box section: lit left, shaded right
        for x, f in ((0, 1.3), (1, 1.12), (6, 0.82), (7, 0.62)):
            im.set(x, y, shade(im.px[y * POST_W + x][:3], f))
    for y0, y1 in ((0, 4), (h - 5, h)):                                     # the head plate, the base plate
        im.rect(0, y0, POST_W, y1, shade(IRON, 0.92))
        im.rect(0, y0, POST_W, y0 + 1, shade(IRON, 1.24))
        im.rect(0, y1 - 1, POST_W, y1, shade(IRON, 0.5))
        for x in (2, 5):                                                     # its bolts: a lit head, its shadow under
            im.set(x, y0 + 1, shade(IRON, 1.5))
            im.set(x, y0 + 2, shade(IRON, 0.5))
    if now:
        for _ in range(7):                                                   # the paint flaked to rust in patches
            x, y, ph = rnd.randrange(POST_W), rnd.randrange(6, h - 8), rnd.randrange(2, 7)
            for k in range(ph):
                for dx in range(rnd.randrange(1, 4)):
                    if 0 <= x + dx < POST_W:
                        blend(im, x + dx, y + k, RUST if (dx + k) % 3 else RUST_DARK, 0.8)
        for x in (2, 5, rnd.randrange(POST_W)):                              # rust run down from the head and its bolts
            n = rnd.randrange(12, 40)
            for k in range(n):
                blend(im, x, 4 + k, RUST, 0.55 * (1 - k / n))
        for y in range(h - 22, h):                                           # the foot rusted, dirt splashed up it
            f = (y - (h - 22)) / 22
            for x in range(POST_W):
                if rnd.random() < 0.25 + 0.6 * f:
                    blend(im, x, y, RUST_DARK if rnd.random() < 0.4 else RUST, 0.35 + 0.5 * f)
                if rnd.random() < 0.5 * f:
                    blend(im, x, y, DIRT, 0.4)
        for x in range(POST_W):                                              # moss on the base plate, in tufts
            if rnd.random() < 0.45:
                for k in range(rnd.randrange(1, 4)):
                    blend(im, x, h - 5 - k, MOSS if k else MOSS_DARK, 0.7)
    else:
        for x in (2, 5):                                                     # THEN: new paint, a little dust at the foot
            blend(im, x, h - 6, DIRT, 0.25)
    if phase:
        for y in range(h):
            row = im.px[y * POST_W:(y + 1) * POST_W]
            im.px[y * POST_W:(y + 1) * POST_W] = row[-phase:] + row[:-phase]
    return im


def make(out):
    out["textures/AJQPC0.png"] = coping(False).png()
    out["textures/AJQPC.png"] = coping(True).png()
    out["textures/AJQPL0.png"] = coping(False, lane=True).png()
    out["textures/AJQPL.png"] = coping(True, lane=True).png()
    out["textures/AJ22GJN.png"] = jamb().png()
    out["textures/AJ22GRN.png"] = riser().png()
    out["flats/AJ22GTN.png"] = tread().png()
    out["flats/AJ22GDN.png"] = foot().png()
    out["flats/AJ22GKN.png"] = leaf_top().png()
    out["textures/AJQPP0.png"] = post(False).png()
    out["textures/AJQPP.png"] = post(True).png()
    out["textures/AJQPD0.png"] = post(False, PORCH_POST_H, PORCH_POST_PHASE).png()
    out["textures/AJQPD.png"] = post(True, PORCH_POST_H, PORCH_POST_PHASE).png()
