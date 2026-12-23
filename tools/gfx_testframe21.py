"""MAP21's test frame and the night keys' box (Vadim, 2026-12-23; PLAN.md, "MAP21: the forty-year door in a test
frame, a rough version" and "The test frame in MAP25 and MAP28"; tools/stand21.py, tools/post21.py key_box()).

The test frame, THEN new pine, NOW (the name + N) the same forty years on, grey and dusty, the paper tag gone:
  AJ21TW   64x64    plain timber (a wall and a flat): the feet, every top
  AJ21TP   16x144   a post's face (twice the size)
  AJ21TS   64x128   the boards that close its sides, laid from their top
  AJ21TF   64x160   over the mouth, z 96 to the ceiling (three times the size): the lintel with the plate TEST FRAME and
                    the paper tag, FOUND HUNG ON A TOWN BUS. NOT OURS., in the depot fitters' look
                    (gfx_dayreturn.fitters_tag_on), over it the props and their brace up to the ceiling
  AJ21TC   64x160   the same height on its sides and its back: boards between two props
  AJ21TB   96x144   its back (twice the size): boards, two battens, TEST FRAME stencilled
The night keys' box THEN:
  AJ21KB0, AJ21KB1  64x64 (four times the size): the plate DUTY ROOM / NIGHT KEYS 1 AND 2 over two locks; the locks
                    empty, both keys turned
  AJ21KB2  64x64    MAP25, the 15th: the same cabinet and plate, a steel lid shut over the locks, hinged under the plate,
                    its hasp padlocked
  AJ21KS   64x64    its sides; AJ21KT its top (a flat)
The wreck of the stand, eighty years on in the roofless hall (MAP25 and MAP28 AFTER; stand21.WRECK), grey rotten timber:
  AJ21TGR  64x64    a flat (twice the size): the grain, running east (turned along each timber), every top
  AJ21TLR  64x32    a lying timber's side (twice the size), its top edge rounded with rot
  AJ21TPR  16x112   the post left standing and the other's stump (four times the size), splintered at the break
  AJ21TWR  64x64    what is left of the side's boards (twice the size), laid from their top
  AJ21TFR  88.4x17  the fallen lintel's face (four times the size) with the plate, TEST FRAME barely to be read
"""
import random

from gfx import Img, shade, text
from gfx_longrun import ALU, GB, INK, bevel, lamp, screw

PINE, GREY = (208, 172, 116), (124, 110, 92)
PLATE, PLATE_OLD = (240, 238, 228), (164, 156, 136)
CARD, PENCIL = (226, 204, 150), (52, 48, 60)


def boards(im, x1, y1, x2, y2, c, wide, seed, across=False, seam=1):
    """Boards `wide` pixels wide in the box (upright; `across`: lying), each its own shade, with grain and a seam."""
    rnd = random.Random(seed)
    n = (y2 - y1 if across else x2 - x1)
    tone = [0.93 + 0.14 * rnd.random() for _ in range(n // wide + 2)]
    grain = [0.96 + 0.08 * rnd.random() for _ in range(n)]
    for y in range(y1, y2):
        for x in range(x1, x2):
            u, v = (y - y1, x) if across else (x - x1, y)
            k = tone[u // wide] * grain[u] * (0.98 + 0.03 * ((v // 7 + u * 5) % 3 == 0))
            if u % wide < seam:
                k *= 0.6
            im.set(x, y, shade(c, k))
    return im


def beam(im, x1, y1, x2, y2, c, seed, across=False):
    """One sawn timber: its grain, a light and a dark edge."""
    boards(im, x1, y1, x2, y2, c, 10 ** 4, seed, across, 0)
    im.rect(x1, y1, x2, y1 + 2, shade(c, 1.15)) if across else im.rect(x1, y1, x1 + 2, y2, shade(c, 1.15))
    im.rect(x1, y2 - 2, x2, y2, shade(c, 0.6)) if across else im.rect(x2 - 2, y1, x2, y2, shade(c, 0.6))


def batten(im, x1, y1, x2, y2, half, c):
    """A brace from (x1, y1) to (x2, y2), `half` its half width, with its shadow under it."""
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    for y in range(min(y1, y2), max(y1, y2)):
        for x in range(min(x1, x2) - half * 2, max(x1, x2) + half * 2):
            d = ((x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)) / L
            if abs(d) <= half:
                im.set(x, y, shade(c, 1.1 if d > half - 2 else 0.7 if d < 2 - half else 1.0))


def bolt(im, x, y, r, old):
    im.disc(x + 1, y + 1, r, (50, 44, 38))
    im.disc(x, y, r, (124, 78, 48) if old else (176, 180, 186))
    im.set(x - 1, y - 1, (170, 120, 84) if old else (232, 234, 238))


def age(im, seed):
    """Forty years: dust lying lighter, dark runs, cracks along the grain."""
    rnd = random.Random(seed)
    for _ in range(im.w * im.h // 500):
        x, y, n = rnd.randrange(im.w), rnd.randrange(im.h), rnd.randrange(6, 30)
        k = rnd.choice((0.72, 0.82, 1.14))
        for d in range(n):
            if y + d < im.h:
                im.set(x, y + d, shade(im.px[(y + d) * im.w + x][:3], k))
    im.noise(5, seed + 1)


def finish(im, old, seed):
    age(im, seed) if old else im.noise(3, seed)
    return im


def words(im, s, cx, y, c, scale):
    """`s` in the 5x5 face, its middle at cx; a word's space narrower than a letter's place."""
    step = [3 * scale if ch == " " else 6 * scale for ch in s]
    x = cx - (sum(step) - scale) // 2
    for ch, d in zip(s, step):
        if ch != " ":
            text(im, ch, x, y, c, scale)
        x += d


def plate(im, x1, y1, x2, y2, s, scale, old):
    c = PLATE_OLD if old else PLATE
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 48, 36))
    im.rect(x1, y1, x2, y2, c)
    im.frame(x1, y1, x2, y2, (84, 66, 58) if old else (30, 44, 92), 2)
    words(im, s, (x1 + x2) // 2, (y1 + y2 - 5 * scale) // 2, (70, 58, 54) if old else (24, 36, 84), scale)


def front(old):
    k = 3
    w, h = 64 * k, 160 * k
    c = GREY if old else PINE
    im = Img(w, h)
    boards(im, 0, 0, w, h, shade(c, 0.86), 32, 11)                            # a sheet of boards behind
    batten(im, 24, 24, w - 24, 330, 9, c)                                     # its brace
    batten(im, w - 24, 24, 24, 330, 9, shade(c, 1.05))
    for x in (0, w - 24):                                                     # the props, to the ceiling
        beam(im, x, 0, x + 24, 336, c, 12 + x)
        for y in (40, 180, 310):
            bolt(im, x + 12, y, 4, old)
    beam(im, 0, 0, w, 24, shade(c, 0.95), 14, across=True)                    # the head plate
    beam(im, 0, 336, w, h, shade(c, 1.04), 15, across=True)                   # the lintel, z 96 to 144
    for x in (6, w - 7):
        bolt(im, x, 470, 4, old)
    finish(im, old, 21)
    plate(im, 4, 342, w - 6, 372, "TEST FRAME", 3, old)
    nail = (96, 380)
    if old:                                                                   # the tag gone: its nail, a torn corner
        for i in range(9):
            im.rect(88 + i % 2, 382 + i, 88 + 16 - i - i % 3, 383 + i, (176, 160, 122))
    else:
        im.rect(12, 387, 182, 448, (96, 76, 48))                              # its shadow on the wood
        im.rect(10, 385, 180, 446, CARD)
        im.frame(10, 385, 180, 446, shade(CARD, 0.72), 1)
        for y, s in ((393, "FOUND HUNG"), (410, "ON A TOWN BUS."), (427, "NOT OURS.")):
            words(im, s, 95, y, PENCIL, 2)
    im.disc(*nail, 3, (110, 72, 48) if old else (70, 70, 76))
    return im


def column(old):
    c = GREY if old else PINE
    im = boards(Img(64, 160), 0, 0, 64, 160, shade(c, 0.86), 16, 31)
    beam(im, 0, 0, 64, 8, c, 33, across=True)
    beam(im, 0, 76, 64, 84, c, 34, across=True)
    return finish(im, old, 35)


def back(old):
    c = GREY if old else PINE
    im = boards(Img(192, 288), 0, 0, 192, 288, shade(c, 0.9), 24, 41)
    batten(im, 14, 280, 178, 150, 8, c)
    for y in (0, 122, 268):
        beam(im, 0, y, 192, y + (44 if y == 122 else 20), c, 42 + y, across=True)
        for x in (8, 183):
            bolt(im, x, y + 10, 3, old)
    finish(im, old, 45)
    words(im, "TEST FRAME", 96, 136, (74, 62, 54) if old else (44, 40, 44), 3)
    return im


def post(old):
    c = GREY if old else PINE
    im = Img(32, 288)
    beam(im, 0, 0, 32, 288, c, 51)
    for y in (12, 100, 200, 276):
        bolt(im, 16, y, 3, old)
    return finish(im, old, 53)


def box_front(turned):
    k = 4
    im = Img(64 * k, 64 * k, GB)
    bevel(im, 0, 0, im.w, im.h, GB, 4, True)
    im.noise(3, 61)
    x1, y1, x2, y2 = 10, 12, 246, 84                                          # the plate
    im.rect(x1 + 3, y1 + 3, x2 + 3, y2 + 3, shade(GB, 0.5))
    im.rect(x1, y1, x2, y2, PLATE)
    im.frame(x1, y1, x2, y2, (30, 44, 92), 3)
    words(im, "DUTY ROOM", 128, 24, (24, 36, 84), 4)
    words(im, "NIGHT KEYS 1 AND 2", 128, 62, INK, 2)
    for n, cx in ((1, 76), (2, 180)):                                         # the two locks
        im.disc(cx + 3, 165, 34, shade(GB, 0.5))
        im.disc(cx, 162, 34, shade(ALU, 0.72))
        im.disc(cx, 162, 31, ALU)
        text(im, str(n), cx - 7, 100, INK, 4)
        im.disc(cx, 162, 13, (150, 118, 52))
        im.disc(cx, 162, 11, (214, 176, 86))
        if turned:                                                            # the key in it, turned: its bow lying across
            im.rect(cx - 12, 157, cx + 13, 167, (120, 92, 36))
            im.disc(cx + 26, 162, 13, (120, 92, 36))
            im.disc(cx + 26, 162, 11, (226, 190, 98))
            im.disc(cx + 26, 162, 5, ALU)
            im.rect(cx - 11, 158, cx + 14, 165, (226, 190, 98))
        else:                                                                 # the slot, upright
            im.rect(cx - 2, 153, cx + 3, 172, (20, 18, 16))
            im.disc(cx, 157, 4, (20, 18, 16))
    lamp(im, 128, 224, 9, (110, 240, 130) if turned else (240, 72, 52), True)
    for x in (14, 238):
        for y in (98, 238):
            screw(im, x, y, GB)
    return im


def box_side():
    im = Img(64, 64, GB)
    bevel(im, 0, 0, 64, 64, GB, 1, True)
    im.noise(3, 71)
    return im


def box_lid():
    """The box under its shut lid: box_front's cabinet, plate and screws, no lock to be seen."""
    k = 4
    im = Img(64 * k, 64 * k, GB)
    bevel(im, 0, 0, im.w, im.h, GB, 4, True)
    im.noise(3, 61)
    im.rect(13, 15, 249, 87, shade(GB, 0.5))                                  # the plate, as box_front's
    im.rect(10, 12, 246, 84, PLATE)
    im.frame(10, 12, 246, 84, (30, 44, 92), 3)
    words(im, "DUTY ROOM", 128, 24, (24, 36, 84), 4)
    words(im, "NIGHT KEYS 1 AND 2", 128, 62, INK, 2)
    lid = shade(GB, 1.12)
    x1, y1, x2, y2 = 16, 100, 240, 236                                        # the lid, standing out from the front
    im.rect(x1 + 5, y1 + 6, x2 + 6, y2 + 7, shade(GB, 0.42))                  # its shadow
    im.rect(x1, y1, x2, y2, lid)
    for i in range(5):                                                        # its edges turned: light above, dark below
        im.rect(x1 + i, y1 + i, x2 - i, y1 + i + 1, shade(lid, 1.28 - 0.05 * i))
        im.rect(x1 + i, y1 + i, x1 + i + 1, y2 - i, shade(lid, 1.18 - 0.03 * i))
        im.rect(x1 + i, y2 - i - 1, x2 - i, y2 - i, shade(lid, 0.6 + 0.06 * i))
        im.rect(x2 - i - 1, y1 + i, x2 - i, y2 - i, shade(lid, 0.7 + 0.05 * i))
    im.rect(36, 124, 220, 126, shade(lid, 0.66))                              # a pressed panel
    im.rect(36, 124, 38, 196, shade(lid, 0.72))
    im.rect(36, 194, 220, 196, shade(lid, 1.22))
    im.rect(218, 124, 220, 196, shade(lid, 1.16))
    for cx in (62, 194):                                                      # two hinges: the leaf, the knuckles
        im.rect(cx - 22, 94, cx + 22, 116, shade(ALU, 0.62))
        im.rect(cx - 23, 92, cx + 21, 114, shade(ALU, 0.88))
        for i in range(3):
            a = cx - 22 + 15 * i
            for y in range(90, 102):
                im.rect(a, y, a + 13, y + 1, shade(ALU, 1.12 - 0.06 * abs(y - 94)))
            im.rect(a + 13, 90, a + 15, 102, shade(ALU, 0.42))
        screw(im, cx - 14, 108, ALU)
        screw(im, cx + 12, 108, ALU)
    steel, brass = shade(ALU, 0.94), (206, 166, 78)
    im.rect(115, 172, 145, 226, shade(lid, 0.5))                              # the hasp: a strap over the lid's edge
    im.rect(112, 168, 142, 222, steel)
    im.rect(112, 168, 142, 170, shade(steel, 1.2))
    im.rect(140, 168, 142, 222, shade(steel, 0.66))
    for y in (176, 188):
        screw(im, 127, y, ALU)
    for y in range(196, 222):                                                 # the padlock's shackle through its staple
        for x in range(112, 143):
            d = ((x - 127) ** 2 + (max(0, 208 - y)) ** 2) ** 0.5
            if 8 <= d <= 12:
                im.set(x, y, shade(ALU, 1.2 if x < 127 else 0.74))
    im.rect(111, 219, 147, 249, shade(GB, 0.4))                               # its brass body
    im.rect(108, 216, 144, 246, brass)
    im.rect(108, 216, 144, 219, shade(brass, 1.22))
    im.rect(108, 216, 111, 246, shade(brass, 1.12))
    im.rect(108, 243, 144, 246, shade(brass, 0.58))
    im.rect(141, 216, 144, 246, shade(brass, 0.66))
    im.disc(126, 229, 4, (36, 28, 18))
    im.rect(125, 230, 128, 239, (36, 28, 18))
    for x in (14, 244):
        for y in (92, 246):
            screw(im, x, y, GB)
    return im


# --- the wreck: eighty years in the open ------------------------------------------------------------------------------
def rot(im, seed, along=True):
    """Eighty years of rain: the grain opened in long dark checks, pale ridges, black damp, a little moss. `along`: the
    grain runs across the picture (a lying timber), else upright. The picture repeats, so the marks wrap round it."""
    rnd = random.Random(seed)
    w, h = (im.w, im.h) if along else (im.h, im.w)
    def dab(u, v, k=None, c=None):
        x, y = (u % w, v % h) if along else (v % h, u % w)
        p = im.px[y * im.w + x]
        im.set(x, y, shade(p[:3], k) if c is None else tuple(int(p[i] * 0.55 + c[i] * 0.45) for i in range(3)))
    for v in range(h):                                                        # the grain: every line its own tone
        k = 0.82 + 0.3 * rnd.random()
        for u in range(w):
            dab(u, v, k)
    for _ in range(w * h // 420):                                             # checks, a light lip under each
        u, v, n = rnd.randrange(w), rnd.randrange(h), rnd.randrange(12, 60)
        for i in range(n):
            if i and rnd.random() < 0.06:
                v += rnd.choice((-1, 1))
            dab(u + i, v, 0.42)
            dab(u + i, v + 1, 1.16)
    for _ in range(max(1, w * h // 5000)):                                    # damp, black; moss
        u, v, r = rnd.randrange(w), rnd.randrange(h), rnd.randrange(4, 11)
        c = rnd.choice(((44, 42, 38), (44, 42, 38), (84, 98, 52)))
        for _ in range(r * r * 2):
            a, b = rnd.gauss(0, r), rnd.gauss(0, r * 0.45)
            dab(int(u + a), int(v + b), c=c)
    im.noise(4, seed + 1)
    return im


ROTTEN = (128, 123, 110)


def grain():
    return rot(Img(128, 128, shade(ROTTEN, 0.94)), 81)


def lying():
    im = rot(Img(128, 64, shade(ROTTEN, 0.84)), 83)
    rnd = random.Random(84)
    for x in range(im.w):
        for y in range(0, 2 + int(2 * rnd.random())):                         # the upper arris worn pale
            im.set(x, y, shade(ROTTEN, 1.18 - 0.08 * y))
    return im


def standing():
    """The post, 16 by 112 at four times the size: one timber, splintered where it broke (each splinter of the map's
    is laid from its own top), its bolts bleeding rust."""
    im = rot(Img(64, 448, shade(ROTTEN, 0.92)), 85, along=False)
    rnd = random.Random(86)
    im.rect(0, 0, 3, im.h, shade(ROTTEN, 1.1))
    im.rect(61, 0, 64, im.h, shade(ROTTEN, 0.5))
    for x in range(64):                                                       # the break: fresh-torn wood gone brown, spikes
        n = 5 + int(16 * abs(((x * 5) % 17) / 17 - 0.5) + 6 * rnd.random())
        for y in range(n):
            im.set(x, y, shade((104, 84, 60), 1.2 - 0.7 * y / n if (x // 2) % 3 else 0.55))
    for y in (120, 300):
        for i in range(46):                                                   # rust run down from the bolt
            for x in range(-3, 4):
                if rnd.random() < 0.8 - i / 60:
                    im.set(32 + x, y + i, shade((112, 70, 42), 0.8 + 0.3 * rnd.random()))
        im.disc(33, y + 1, 6, (40, 32, 26))
        im.disc(32, y, 6, (116, 74, 46))
        im.disc(30, y - 2, 2, (150, 104, 70))
    return im


def side_boards():
    """What is left of the boards at its side: upright, rotted through at their upper ends, gaps between them."""
    im = rot(Img(128, 128, shade(ROTTEN, 0.86)), 87, along=False)
    rnd = random.Random(88)
    for x in range(0, 128, 16):
        im.rect(x, 0, x + 2, 128, (34, 31, 28))
        im.rect(x + 2, 0, x + 3, 128, shade(ROTTEN, 1.08))
    for x in range(128):
        for y in range(2 + int(9 * rnd.random() ** 2)):
            im.set(x, y, shade((78, 66, 50), 0.7 + 0.5 * rnd.random()))
    for x in range(9, 128, 16):
        im.disc(x, 34, 2, (104, 64, 40))
    return im


def fallen_front():
    """The lintel's face as it lies, 88.4 by 17 at four times the size: the enamel plate hangs from one screw, chipped to
    the rusted steel; of TEST FRAME what the rust has left."""
    w, h = 354, 68
    im = rot(Img(w, h, shade(ROTTEN, 0.9)), 89)
    rnd = random.Random(90)
    for x in range(w):
        for y in range(2 + int(3 * rnd.random())):
            im.set(x, y, shade(ROTTEN, 1.18 - 0.06 * y))
        for y in range(h - 8, h):                                             # the foot of it in the wet
            im.set(x, y, shade(im.px[y * w + x][:3], 0.62))
    pw, ph = 246, 40                                                          # the plate, as front()'s, then turned a little
    pl = Img(pw, ph, (170, 164, 144))
    pl.frame(0, 0, pw, ph, (78, 64, 58), 2)
    words(pl, "TEST FRAME", pw // 2, 10, (126, 117, 105), 4)
    for _ in range(44):                                                       # the enamel gone in chips, from the edges in
        x, r = rnd.randrange(pw), rnd.randrange(2, 7)
        y = rnd.choice((0, ph - 1, 0, ph - 1, rnd.randrange(ph)))
        for yy in range(y - r, y + r + 1):
            for xx in range(x - r - 2, x + r + 3):
                if 0 <= xx < pw and 0 <= yy < ph and ((xx - x) / (r + 2)) ** 2 + ((yy - y) / r) ** 2 < 0.7 + 0.5 * rnd.random():
                    pl.set(xx, yy, shade((104, 62, 38), 0.75 + 0.45 * rnd.random()))
    for _ in range(14):                                                       # rust run down over it
        x, n = rnd.randrange(pw), rnd.randrange(8, ph)
        for y in range(n):
            p = pl.px[y * pw + x]
            pl.set(x, y, tuple(int(p[i] * 0.6 + (118, 74, 46)[i] * 0.4) for i in range(3)))
    slope, x0, y0 = 0.045, 40, 8
    for pas in (0, 1):                                                        # its shadow, then itself
        for y in range(ph):
            for x in range(pw):
                X, Y = x0 + x + (3 if pas == 0 else 0), y0 + y + int(x * slope) + (3 if pas == 0 else 0)
                if 0 <= Y < h:
                    im.set(X, Y, (36, 32, 28) if pas == 0 else pl.px[y * pw + x][:3])
    im.disc(x0 + 8, y0 + 8, 3, (96, 60, 38))                                  # the screw that holds, the hole of the other
    im.disc(x0 + pw - 9, y0 + 8 + int(pw * slope), 3, (30, 26, 22))
    for x in (12, 338):
        im.disc(x + 1, 31, 5, (38, 32, 26))
        im.disc(x, 30, 5, (110, 70, 44))
        im.disc(x - 1, 28, 2, (146, 102, 68))
    return im


def make(out):
    """Called late, once textures.txt is made (gfx.py): the pictures drawn larger are put together there."""
    entries = []

    def big(name, im, k, kind="WallTexture"):
        key = f"patches/{name}H.png"
        assert key not in out, key
        out[key] = im.png()
        entries.append(f'{kind} "{name}", {im.w}, {im.h}\n{{\n\tXScale {k}.0\n\tYScale {k}.0\n\tWorldPanning\n'
                       f'\tPatch "{name}H", 0, 0\n}}\n')

    for old, s in ((False, ""), (True, "N")):
        c = GREY if old else PINE
        wood = finish(boards(Img(64, 64), 0, 0, 64, 64, c, 32, 1), old, 3)
        out[f"textures/AJ21TW{s}.png"] = out[f"flats/AJ21TW{s}.png"] = wood.png()
        out[f"textures/AJ21TS{s}.png"] = finish(boards(Img(64, 128), 0, 0, 64, 128, shade(c, 0.9), 16, 5), old, 7).png()
        out[f"textures/AJ21TC{s}.png"] = column(old).png()
        big("AJ21TF" + s, front(old), 3)
        big("AJ21TB" + s, back(old), 2)
        big("AJ21TP" + s, post(old), 2)
    big("AJ21KB0", box_front(False), 4)
    big("AJ21KB1", box_front(True), 4)
    big("AJ21KB2", box_lid(), 4)
    big("AJ21TGR", grain(), 2, "Flat")
    big("AJ21TLR", lying(), 2)
    big("AJ21TPR", standing(), 4)
    big("AJ21TWR", side_boards(), 2)
    big("AJ21TFR", fallen_front(), 4)
    out["textures/AJ21KS.png"] = out["flats/AJ21KT.png"] = box_side().png()
    was = out.get("textures.txt", b"")
    was = was if isinstance(was, bytes) else was.encode()
    out["textures.txt"] = was + ("\n// MAP21's test frame and night keys' box (tools/gfx_testframe21.py), drawn larger\n"
                                 + "".join(entries)).encode()


if __name__ == "__main__":                      # python3 tools/gfx_testframe21.py <folder>: the pictures, to look at
    import os
    import sys
    pics = {}
    make(pics)
    for name, data in pics.items():
        if name.endswith(".png"):
            with open(os.path.join(sys.argv[1], name.replace("/", "_")), "wb") as f:
                f.write(data)
