"""THE FIRST DOOR (PLAN.md, "The first door's loop made readable", 2026-12-04): one painter for the painting, and the
two small pieces of MAP24 that name the door where it was found.

The painting: yard A of MAP24 as it is BEFORE, seen from about (320, 520) in NOW's coordinates (where the lobby's
mouth will stand) looking north at frame 141: the sky, the Institute's buildings round the courtyard, the site's
clay, the brick pier of frame A with the door leaf hanging ajar in it (as a door hangs in a frame in the game) and its
letter (and the fitters' tag) over the mouth, a watcher either side (AJ47, at (232, 880) and (400, 880)), staff in
white coats looking at it, the old building's west face at the right edge (brought in from x 1024: a painter's
licence). The places are projected from the map's own coordinates and drawn with MAP24's site look itself
(tools/gfx_look24_2.py, look 2 BEFORE: the pier, the neighbours, the old building, the clay, the watcher's sprite, the
letter A), shrunk, so that it is recognisably that place.

Since 2026-12-05 (PLAN.md, "MAP24: found only once he has been away; the painting shows the pier") the pier wears the
letter of the pier the door was left in (`letter`: "A" by default, C, D, E; None: no letter plate, the tag alone, the
brass pier 146, which wears no letter BEFORE); the rest of the scene (the yard, the buildings, the watchers, the staff)
stays yard A's: a painter's licence. MAP11's and MAP21's paintings (gfx_institute) keep the default, A.

    scene(w, h, aged, colour, letter)   the painted canvas, w x h (an Img); colour the leaf's (gfx.DOOR_COLOURS: 3
                                   GREEN, 2 BLUE); aged: forty years on (yellowed varnish, cracks, a few flakes); letter
                                   the pier's
    framed(w, h, aged, colour, letter)  the canvas in a gilt frame, its title plate THE FIRST DOOR under it (RGBA,
                                   transparent round it), and the boxes that throw a shadow
    on_img(im, x, y, ...)          hung on an Img (gfx_institute), its top-left at x, y
    p_painting(w, spec, time)      MAP24's picture kind "painting" (tools/look24.py, every look): THEN fresh, NOW
                                   aged; spec colour 3 or 2 and letter ("A" when not given; None: none), or bare:
                                   nothing painted (the wall as beside it)
    p_specimen(w, spec, time)      MAP24's plate beside frame A (every look): THE FIRST DOOR / FOUND HANGING / ON THIS
                                   SITE. / NOT OURS., brass, over the watcher that stands before that wall; and over
                                   it the pattern plate (spec pattern: FRAME A / THE PATTERN / ..., 2026-12-20)
    maker(w, lines, time), p_maker the ten-year door's maker's plate in bay C (2026-12-20): THE CLOCK DEPARTMENT /
                                   DOOR No. 1 / REACH TEN YEARS / BOOKED: EXPERIMENT 1, THE 15TH, riveted aluminium
    tag(w, spec)                   MAP24's fitters' tag on pier A BEFORE, under its letter: FOUND / HANGING. /
                                   NOT OURS., a card on a nail in MAP22's pencil hand (gfx_dayreturn.fitters_tag_on)

Users: gfx_institute.long_wall (look 1, 256 wide, its own gilt frame and plate), gfx_institute.first_door (AJIFD2
fresh, AJIFD3 aged: MAP11's lobby and MAP21's copy of it), gfx_look24 (MAP24's lobby, its plate and its tag).
"""
import math
import random

from gfx import DOOR_COLOURS, Img, shade
from gfx_bus import blend, mix
from gfx_power import Wall, h32, text_width

GREEN, BLUE = 3, 2
TITLE = "THE FIRST DOOR"
# MAP24's places (tools/map_lefthanging.py, look24.py), NOW's coordinates
VIEW = (320, 520, 48)                       # the eye: where the lobby's mouth will stand, a man's eye over the clay
PIER = (272, 912, 368)                      # frame A's pier BEFORE: x 272..368, its face to the yard on y 912
MOUTH = (288, 352, 96)                      # its mouth: x 288..352, 96 high
LEAF_OPEN = 62                              # the leaf's swing out of the wall's plane, in degrees (as it stands ajar)
WATCHERS = ((232, 880), (400, 880))         # look24.SPOTS: the watchers either side of frame A
NORTH = 1216                                # yard A's north edge: the Institute's buildings (the slot SB)
OLD_FACE = 694                              # the old building's west face (x 1024), brought into the picture
STAFF = ((220, 700, 0), (268, 762, 1), (372, 748, 2), (430, 692, 3))      # four staff: x, y, which
LETTER_Z = 144                              # pier A's letter BEFORE (look24.py raises it 48: the tag is under it)
TAG = ("FOUND", "HANGING.", "NOT OURS.")
TAG_TOP, TAG_BOT = 130, 99                  # the card on pier A's face over the mouth (the mouth's head is 96)
SPECIMEN_TOP = 152                          # the plate's top beside frame A (the watcher before it is 96 high)
GILT = (204, 168, 86)
BRASS, BRASS_INK = (200, 166, 88), (44, 34, 22)

_SITE = {}                                  # letter -> the site's surfaces with that letter on the pier


def site(letter="A"):
    """The site's own surfaces, drawn once (for each letter) by MAP24's look 2 at BEFORE: the pier with its letter
    (None: none) and the tag over its mouth (96 x 256, row 0 at 256), a 64 of the neighbours and of the old building,
    the clay, the watcher."""
    if letter not in _SITE:
        import gfx_look24_2 as L2
        pier = Wall(96, 256, 256, PIER[0] % 64, 64)
        L2.pier(pier, "B")
        face = Wall(64, 160, 256, MOUTH[0] % 64, 64)              # the face over the mouth (96..256): its letter
        L2.pier(face, "B")
        if letter:
            L2.p_letter(face, dict(letter=letter, z=LETTER_Z), "B")
        tag(face, {})
        for r in range(160):
            pier.im.px[r * 96 + 16:r * 96 + 80] = [list(p) for p in face.im.px[r * 64:(r + 1) * 64]]
        north = Wall(64, 256, 256, 0, 64)
        L2.neighbours(north, "B")
        old = Wall(64, 256, 256, 0, 64)
        L2.old_building(old, "B")
        _SITE[letter] = dict(pier=pier.im, north=north.im, old=old.im, clay=L2.clay("B"), watcher=L2.s_watcher("B"))
    return _SITE[letter]


def area(img, u0, v0, u1, v1, wrap=False, wrapv=False):
    """The mean colour (and cover) of img over [u0, u1) x [v0, v1), by whole pixels; u (and v) wrap if asked."""
    s = [0.0, 0.0, 0.0, 0.0]
    iu0, iu1 = int(math.floor(u0)), max(int(math.floor(u0)) + 1, int(math.ceil(u1)))
    iv0, iv1 = int(math.floor(v0)), max(int(math.floor(v0)) + 1, int(math.ceil(v1)))
    n = 0
    for v in range(iv0, iv1):
        if wrapv:
            v %= img.h
        elif not 0 <= v < img.h:
            continue
        for u in range(iu0, iu1):
            if wrap:
                u %= img.w
            elif not 0 <= u < img.w:
                continue
            p = img.px[v * img.w + u]
            a = p[3] / 255
            s[0] += p[0] * a
            s[1] += p[1] * a
            s[2] += p[2] * a
            s[3] += a
            n += 1
    if not n or s[3] <= 0:
        return None, 0.0
    return (s[0] / s[3], s[1] / s[3], s[2] / s[3]), s[3] / n


def over(im, x, y, c, a=1.0):
    if 0 <= x < im.w and 0 <= y < im.h and a > 0:
        p = im.px[y * im.w + x]
        a = min(1.0, a)
        im.px[y * im.w + x] = [int(p[i] + (c[i] - p[i]) * a) for i in range(3)] + [255]


def leaf(colour):
    """The door leaf as it hangs in the mouth, 64 x 96 (gfx's door: a frame, two panels, the knob), lit from the
    left; a dark gap at its head and its hinge side."""
    c = DOOR_COLOURS[colour]
    im = Img(64, 96, shade(c, 0.9))
    for y in range(96):
        for x in range(64):
            im.set(x, y, shade(c, 0.95 + 0.12 * (1 - y / 96) - 0.1 * x / 64))
    im.frame(0, 0, 64, 96, shade(c, 0.55), 3)
    for y1, y2 in ((8, 44), (52, 88)):
        im.frame(9, y1, 55, y2, shade(c, 0.62), 2)
        im.rect(11, y1 + 2, 53, y1 + 3, shade(c, 1.15))
    im.disc(53, 49, 3, (235, 215, 140))
    im.rect(0, 0, 64, 2, (24, 22, 20))
    im.rect(0, 0, 2, 96, (24, 22, 20))
    return im


def person(im, bx, by, hp, which):
    """A member of staff in a white coat, seen from behind (a little turned), feet at (bx, by), hp high."""
    coat, shadow = (234, 232, 222), (190, 190, 186)
    hair = ((58, 46, 38), (150, 148, 142), (96, 70, 46), (40, 36, 34))[which % 4]
    trousers = ((52, 52, 60), (70, 62, 54), (46, 48, 56), (60, 60, 64))[which % 4]
    sh = max(1.0, hp * 0.13)                                   # half the shoulders
    for k in range(int(hp * 0.1)):                             # its shadow on the clay
        over(im, int(bx - sh + k), int(by), (70, 56, 40), 0.35)
    leg = max(1, int(round(hp * 0.07)))
    top_leg = by - hp * 0.27
    for dx in (-leg - 0.3, 0.3):
        for y in range(int(top_leg), int(by)):
            for x in range(int(round(bx + dx)), int(round(bx + dx)) + leg):
                over(im, x, y, trousers)
    y_sh, y_hem = by - hp * 0.80, by - hp * 0.24
    for y in range(int(y_sh), int(y_hem) + 1):
        t = (y - y_sh) / max(1, y_hem - y_sh)
        half = sh * (0.95 + 0.2 * t)
        for x in range(int(math.floor(bx - half)), int(math.ceil(bx + half))):
            f = (x + 0.5 - (bx - half)) / (2 * half)
            col = mix(coat, shadow, max(0.0, f - 0.45) * 1.4)
            over(im, x, y, col, min(1.0, x + 1 - (bx - half), bx + half - x))
    if which == 3:                                             # a clipboard held out at his side
        cx = int(bx + sh + 1)
        for y in range(int(by - hp * 0.6), int(by - hp * 0.42)):
            over(im, cx, y, (150, 120, 80))
            over(im, cx + 1, y, (236, 232, 214))
    rad = max(1.0, hp * 0.085)
    hx, hy = bx + (0.3 if which % 2 else -0.3), by - hp * 0.89
    for y in range(int(hy - rad) - 1, int(hy + rad) + 2):
        for x in range(int(hx - rad) - 1, int(hx + rad) + 2):
            d = math.hypot(x + 0.5 - hx, y + 0.5 - hy)
            if d <= rad + 0.5:
                side = x + 0.5 > hx + rad * 0.4 and y + 0.5 > hy - rad * 0.2
                over(im, x, y, (204, 164, 132) if side else hair, min(1.0, rad + 0.5 - d))
    over(im, int(bx), int(y_sh) - 1, shade(coat, 0.9), 0.7)       # the collar


def scene(w, h, aged=False, colour=GREEN, letter="A"):
    """THE FIRST DOOR's canvas, w x h; the pier wears `letter` (None: no letter plate)."""
    S = site(letter)
    f, hy, cx = 1.15 * h, 0.70 * h, w / 2
    vx, vy, vz = VIEW
    im = Img(w, h)

    def to_world(i, j, d):
        """The point of the plane at depth d that the pixel (i, j) shows: x, z, and the size of a pixel there."""
        s = d / f
        return vx + (i + 0.5 - cx) * s, vz + (hy - (j + 0.5)) * s, s

    def proj(x, y, z):
        d = y - vy
        return cx + f * (x - vx) / d, hy - f * (z - vz) / d

    # the sky: grey-blue to a warm haze at the roofs
    for j in range(h):
        t = min(1.0, j / (hy * 0.9))
        sky = mix((146, 166, 188), (224, 218, 200), t ** 1.3)
        for i in range(w):
            cl = h32(i // 3, j // 2, 811) * 0.6 + h32(i // 7, j // 3, 812) * 0.4
            k = max(0.0, cl - 0.62) * 1.6 * (1 - t)
            im.set(i, j, mix(sky, (238, 236, 228), min(0.7, k)))
    # the Institute's buildings round the courtyard (yard A's north edge), hazed by the distance
    d = NORTH - vy
    top, base = proj(0, NORTH, 256)[1], proj(0, NORTH, 0)[1]
    for j in range(max(0, int(top)), min(h, int(math.ceil(base)))):
        for i in range(w):
            x, z, s = to_world(i, j, d)
            if z > 256:
                continue
            col, a = area(S["north"], x - s / 2, 256 - z - s / 2, x + s / 2, 256 - z + s / 2, wrap=True)
            if col:
                over(im, i, j, mix(col, (206, 204, 196), 0.22), min(1.0, a * min(1.0, 256 - z + 0.5)))
    # the clay, from the buildings' foot to the picture's foot
    for j in range(int(base), h):
        dz = j + 0.5 - hy
        if dz <= 0:
            continue
        d = f * vz / dz
        if d > NORTH - vy:
            continue
        for i in range(w):
            x, _, s = to_world(i, j, d)
            y = vy + d
            col, _ = area(S["clay"], x - s / 2, y - s / 2, x + s / 2, y + s / 2, True, True) if s < 8 else \
                (CLAY_MEAN(S), 1)
            col = shade(col, 0.9 + 0.12 * min(1.0, (j - base) / max(1.0, h - base)))
            im.set(i, j, mix(col, (206, 204, 196), 0.15 * max(0.0, 1 - (j - base) / max(1.0, h - base))))
    # the old building's west face at the right edge (its far end at the courtyard's north edge)
    x0 = proj(OLD_FACE, NORTH, 0)[0]
    for i in range(int(x0), w):
        dx = i + 0.5 - cx
        if dx <= 0:
            continue
        d = f * (OLD_FACE - vx) / dx
        if d > NORTH - vy:
            continue
        u = (vy + d) % 64
        jt, jb = hy - f * (256 - vz) / d, hy + f * vz / d
        s = d / f
        for j in range(max(0, int(jt)), min(h, int(math.ceil(jb)))):
            z = vz + (hy - (j + 0.5)) * s
            col, _ = area(S["old"], u - s / 2, 256 - z - s / 2, u + s / 2, 256 - z + s / 2, wrap=True)
            if col:
                over(im, i, j, mix(shade(col, 0.86), (200, 198, 190), 0.12), min(1.0, jb - j, j + 1 - jt))
    # pier A with the door in its mouth (its face at y 912)
    d = PIER[1] - vy
    pl, pt = proj(PIER[0], PIER[1], 256)
    pr, pb = proj(PIER[2], PIER[1], 0)
    for j in range(max(0, int(pt)), min(h, int(math.ceil(pb)))):
        for i in range(max(0, int(pl)), min(w, int(math.ceil(pr)))):
            x, z, s = to_world(i, j, d)
            u0, u1 = max(PIER[0], x - s / 2), min(PIER[2], x + s / 2)
            z1, z0 = min(256, z + s / 2), max(0, z - s / 2)
            if u1 <= u0 or z1 <= z0:
                continue
            cover = (u1 - u0) * (z1 - z0) / (s * s)
            col, _ = area(S["pier"], u0 - PIER[0], 256 - z1, u1 - PIER[0], 256 - z0)
            m0, m1 = max(u0, MOUTH[0]), min(u1, MOUTH[1])
            if m1 > m0 and z0 < MOUTH[2]:                       # the mouth: the recess, dark
                k = (m1 - m0) * (min(z1, MOUTH[2]) - z0) / ((u1 - u0) * (z1 - z0))
                dark = mix((26, 24, 22), (58, 52, 46), max(0.0, min(1.0, z / MOUTH[2])))
                col = mix(col, dark, k) if col else dark
            if col:
                over(im, i, j, col, cover)
    # the leaf, hanging ajar as a door hangs in its frame: hinged on the mouth's west jamb, swung out into the yard
    lf = leaf(colour)
    acc = {}
    a = math.radians(LEAF_OPEN)
    n_s, n_t = 128, 192
    for si in range(n_s):
        u = (si + 0.5) / n_s * 64
        x, y = MOUTH[0] - u * math.cos(a), PIER[1] - u * math.sin(a)
        for ti in range(n_t):
            z = (ti + 0.5) / n_t * MOUTH[2]
            px, py = proj(x, y, z)
            key = (int(px), int(py))
            c = lf.px[min(95, int(MOUTH[2] - z)) * 64 + min(63, int(u))]
            e = acc.setdefault(key, [0, 0, 0, 0])
            e[0] += c[0]
            e[1] += c[1]
            e[2] += c[2]
            e[3] += 1
    full = max(e[3] for e in acc.values())
    for (i, j), e in acc.items():
        if 0 <= i < w and 0 <= j < h:
            over(im, i, j, shade((e[0] / e[3], e[1] / e[3], e[2] / e[3]), 0.92), min(1.0, 2.0 * e[3] / full))
    # the watchers and the staff, far to near
    things = [(y, "w", x, 0) for x, y in WATCHERS] + [(y, "p", x, k) for x, y, k in STAFF]
    for y, kind, x, k in sorted(things, reverse=True):
        d = y - vy
        bx, by = proj(x, y, 0)
        if kind == "w":
            spr, grab = S["watcher"]
            sc = f / d
            sw, sh = spr.w * sc, spr.h * sc
            left, topy = bx - grab[0] * sc, by - grab[1] * sc
            for k2 in range(int(sw * 0.8)):                     # its shadow
                over(im, int(left + sw * 0.1 + k2), int(by), (70, 56, 40), 0.3)
            for j in range(max(0, int(topy)), min(h, int(math.ceil(by)))):
                for i in range(max(0, int(left)), min(w, int(math.ceil(left + sw)))):
                    col, a = area(spr, (i - left) / sc, (j - topy) / sc, (i + 1 - left) / sc, (j + 1 - topy) / sc)
                    if col:
                        over(im, i, j, col, a)
        else:
            person(im, bx, by, f * 56 / d, k)
    # paint: brushwork, and the years
    for j in range(h):
        for i in range(w):
            p = im.px[j * w + i]
            k = 1 + (h32((i + j // 2) // 2, j // 2, 917) - 0.5) * 0.07
            c = shade(p[:3], k)
            if aged:
                c = mix(c, (172, 140, 76), 0.22)                # the varnish gone yellow
                g = (c[0] + c[1] + c[2]) / 3
                c = shade(mix(c, (g, g, g), 0.15), 0.86)
            im.px[j * w + i] = list(c) + [255]
    if aged:
        crackle(im, 0, 0, w, h, 4400 + w)
    return im


def CLAY_MEAN(S):
    if "clay_mean" not in S:
        S["clay_mean"] = area(S["clay"], 0, 0, 64, 64)[0]
    return S["clay_mean"]


def crackle(im, x1, y1, x2, y2, seed, n=None):
    """Forty years on a canvas: a net of fine cracks, a few flakes of paint gone to the ground."""
    r = random.Random(seed)
    for _ in range(n or (x2 - x1) * (y2 - y1) // 140):
        x, y = r.uniform(x1, x2), r.uniform(y1, y2)
        a = r.uniform(0, math.pi)
        for _k in range(r.randrange(3, 8)):
            if not (x1 <= x < x2 and y1 <= y < y2):
                break
            p = im.px[int(y) * im.w + int(x)]
            im.px[int(y) * im.w + int(x)] = list(shade(p[:3], 0.87)) + [255]
            a += r.uniform(-0.9, 0.9)
            x, y = x + math.cos(a), y + math.sin(a)
    for _ in range(max(1, (x2 - x1) * (y2 - y1) // 1400)):
        x, y = r.randrange(x1, x2 - 2), r.randrange(y1, y2 - 2)
        for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1), (2, 1))[:r.randrange(2, 6)]:
            if x + dx < x2 and y + dy < y2:
                im.set(x + dx, y + dy, (206, 194, 160))


FRAME_W = 5
PLATE_H = 11


def gilt(aged):
    return mix(GILT, (118, 102, 74), 0.4) if aged else GILT


def framed(w, h, aged=False, colour=GREEN, letter="A"):
    """The canvas w x h in its gilt frame (FRAME_W), its title plate under it; RGBA, transparent round it. Also the
    boxes (x1, y1, x2, y2) that throw a shadow on the wall."""
    F = FRAME_W
    pw = text_width(TITLE) + 6
    W, H = w + 2 * F, h + 2 * F + 3 + PLATE_H
    im = Img(W, H, (0, 0, 0, 0))
    g = gilt(aged)
    for y in range(h + 2 * F):
        for x in range(W):
            k = min(x, y, W - 1 - x, h + 2 * F - 1 - y)
            if k >= F:
                continue
            if k == 0:
                c = shade(g, 0.45)
            elif k == F - 1:
                c = shade(g, 0.5)
            else:
                lit = (x < W - 1 - x and k == x) or (y < h + 2 * F - 1 - y and k == y)
                c = shade(g, (1.18 if lit else 0.78) * (1.1 if k == 2 else 1.0))
                if k == 2 and (x + y) % 4 == 0:
                    c = shade(g, 1.35 if lit else 1.0)             # the carved beads
            if aged:
                c = shade(c, 0.9 + 0.2 * h32(x, y, 921))
            im.set(x, y, c)
    sc = scene(w, h, aged, colour, letter)
    for y in range(h):
        im.px[(y + F) * W + F:(y + F) * W + F + w] = [list(p) for p in sc.px[y * w:(y + 1) * w]]
    px, py = (W - pw) // 2, h + 2 * F + 3
    brass = mix(BRASS, (120, 106, 72), 0.4) if aged else BRASS
    im.rect(px, py, px + pw, py + PLATE_H, brass)
    im.rect(px, py, px + pw, py + 1, shade(brass, 1.25))
    im.rect(px, py + PLATE_H - 1, px + pw, py + PLATE_H, shade(brass, 0.6))
    from gfx import text
    text(im, TITLE, px + 3, py + 3, BRASS_INK, 1)
    if aged:
        rr = random.Random(931)
        for _ in range(pw * PLATE_H // 6):
            x, y = px + rr.randrange(pw), py + rr.randrange(PLATE_H)
            p = im.px[y * W + x]
            im.px[y * W + x] = list(mix(p[:3], (96, 86, 62), rr.uniform(0.2, 0.5))) + [255]
    return im, [(0, 0, W, h + 2 * F), (px, py, px + pw, py + PLATE_H)]


def on_img(dst, x, y, w, h, aged=False, colour=GREEN, letter="A"):
    """The framed painting hung on an Img (a wall texture), its top-left at x, y, with its shadow."""
    pic, boxes = framed(w, h, aged, colour, letter)
    for x1, y1, x2, y2 in boxes:
        for yy in range(y1 + 1, y2 + 1):
            for xx in range(x1 + 1, x2 + 1):
                blend(dst, x + xx, y + yy, (20, 18, 16), 0.4)
    for yy in range(pic.h):
        for xx in range(pic.w):
            p = pic.px[yy * pic.w + xx]
            if p[3]:
                dst.set(x + xx, y + yy, p[:3])


# === MAP24 (tools/look24.py: pictures on a gfx_power.Wall, row r at the height z0 - r) =============================
PAINT_W, PAINT_H = 104, 64                  # the canvas on a 128 piece (MAP24's lobby; MAP11's, MAP21's)
PAINT_TOP = 196                             # the frame's top over the floor


def p_painting(w, spec, time):
    """THE FIRST DOOR on the lobby's west wall: THEN fresh, NOW aged; colour (3 GREEN, 2 BLUE) the leaf's; letter the
    pier's (the pier the door was left in: "A" when not given, None none); bare: nothing (the painting was never
    painted: the wall as beside it)."""
    if spec.get("bare"):
        return
    pic, boxes = framed(PAINT_W, PAINT_H, time == "N", spec.get("colour", GREEN), spec.get("letter", "A"))
    c1, ztop = (w.w - pic.w) // 2, spec.get("z", 0) + PAINT_TOP
    for x1, y1, x2, y2 in boxes:
        w.rect(c1 + x1 + 1, ztop - y1 - 1, c1 + x2 + 1, ztop - y2 - 1, (20, 18, 16), 0.4)
    w.paste(pic, c1, ztop)


def p_specimen(w, spec, time):
    """The plate beside frame A, THEN and NOW: brass engraved black in the narrow face (4 lines in 72), over the
    watcher that stands before this wall; NOW tarnished, still legible. With spec pattern (2026-12-20, PLAN.md
    "BEFORE's frames are builders' doorways, the pattern plate, the maker's plate"): the pattern plate, the same
    brass, PATTERN_GAP over it (FRAME A / THE PATTERN / EVERY FRAME OF / THE INSTITUTE / IS CUT TO IT)."""
    lines = spec["lines"]
    aged = time == "N"
    cx = w.w // 2
    brass = mix(BRASS, (116, 104, 74), 0.45) if aged else BRASS
    bot = engraved(w, lines, cx, SPECIMEN_TOP, brass, BRASS_INK, aged, 941)
    if spec.get("pattern"):
        pat = spec["pattern"]
        engraved(w, pat, cx, SPECIMEN_TOP + PATTERN_GAP + plate_height(pat), brass, BRASS_INK, aged, 947)
    return bot


PATTERN_GAP = 10                            # the pattern plate's foot over the specimen's top
SMALL = {"o": "000000010101010"}            # the narrow face's small o (No.), beside gfx_look22.NARROW's capitals


def plate_height(lines):
    return 5 * len(lines) + 3 * (len(lines) - 1) + 12


def plate_text_width(s, space=4):
    return sum(space if ch == " " else 4 for ch in s) - 1


def plate_text(w, s, cx, ztop, col, space=4):
    """s in the narrow face (gfx_look22.NARROW, and SMALL), centred on cx, its top at ztop; a space `space` wide."""
    from gfx_look22 import NARROW
    c = cx - plate_text_width(s, space) // 2
    for ch in s:
        if ch == " ":
            c += space
            continue
        g = SMALL.get(ch) or NARROW[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    w.rect(c + i, ztop - j, c + i + 1, ztop - j - 1, col)
        c += 4


def engraved(w, lines, cx, top, metal, ink, aged, seed, space=4, rivets=False, pad=10):
    """An engraved plate centred on cx, its top at `top`: the metal with a lit top and left edge and a shadow under
    and right, four screws (rivets: domed rivets), the lines in the narrow face, a rule under the first; aged:
    tarnish dark in the corners, rubbed in the middle, dust on its top edge. Its foot."""
    pw = max(plate_text_width(s, space) for s in lines) + pad
    ph = plate_height(lines)
    c1, c2 = cx - pw // 2, cx - pw // 2 + pw
    bot = top - ph
    w.rect(c1 + 1, top - 1, c2 + 1, bot - 1, (20, 18, 16), 0.4)
    w.rect(c1, top, c2, bot, metal)
    w.rect(c1, top, c2, top - 1, shade(metal, 1.3))
    w.rect(c1, top, c1 + 1, bot, shade(metal, 1.15))
    w.rect(c1, bot + 1, c2, bot, shade(metal, 0.55))
    w.rect(c2 - 1, top, c2, bot, shade(metal, 0.65))
    for sx, sz in ((c1 + 2, top - 2), (c2 - 3, top - 2), (c1 + 2, bot + 3), (c2 - 3, bot + 3)):
        w.at(sx, sz, shade(metal, 0.45))
        w.at(sx + 1, sz, shade(metal, 1.4))
        if rivets:
            w.at(sx, sz + 1, shade(metal, 1.25))
            w.at(sx + 1, sz - 1, shade(metal, 0.6))
    z = top - 6
    for k, s in enumerate(lines):
        plate_text(w, s, cx, z, ink, space)
        z -= 8
        if k == 0:
            tw = plate_text_width(s, space)
            w.rect(cx - tw // 2, z + 2, cx + tw // 2 + 1, z + 1, shade(metal, 0.6))
    if aged:
        r = random.Random(seed)
        for _ in range(pw * ph // 5):                          # tarnish, dark in the corners, rubbed in the middle
            c, zz = r.randrange(c1 + 1, c2 - 1), r.randrange(bot + 1, top - 1)
            p = w.get(c, zz)
            if p and p != ink:
                w.at(c, zz, mix(p, (70, 64, 48), r.uniform(0.1, 0.35)))
        for c in range(c1, c2):                                 # dust on its top edge
            w.at(c, top - 1, (150, 140, 116), 0.6)
    return bot


# The ten-year door's maker's plate (2026-12-20, PLAN.md "BEFORE's frames are builders' doorways, the pattern plate,
# the maker's plate"): the clock department's, at frame 122 in bay C THEN under the rig's second notice (its card from
# z 90 up), so at a standing man's eye from where he takes the door; NOW at the same place where the rig was. Spun
# aluminium (MAP21's apparatus edge, gfx_longrun.ALU) riveted, engraved black, the spaces 2 wide (seven lines, 62 in 64)
MAKER_TOP = 84
ALU_PLATE, ALU_INK = (196, 200, 204), (24, 26, 30)


def maker(w, lines, time):
    aged = time == "N"
    metal = mix(ALU_PLATE, (120, 116, 100), 0.4) if aged else ALU_PLATE
    engraved(w, lines, w.w // 2, MAKER_TOP, metal, ALU_INK, aged, 953, space=2, rivets=True, pad=7)     # (62 in 64)
    if aged:                                                    # a white bloom of corrosion along its foot
        r = random.Random(957)
        bot = MAKER_TOP - plate_height(lines)
        for _ in range(40):
            c, zz = r.randrange(w.w // 2 - 28, w.w // 2 + 28), bot + r.randrange(1, 6)
            w.at(c, zz, (214, 214, 206), r.uniform(0.2, 0.5))


def p_maker(w, spec, time):
    """MAP24's picture kind "maker": the plate alone on its wall (NOW, where the rig stood)."""
    maker(w, spec["lines"], time)


def tag(w, spec):
    """The fitters' tag on pier A BEFORE, under its letter (look24.py raises the letter to LETTER_Z): a manila card
    on a string from a nail, FOUND / HANGING. / NOT OURS. in pencil, as MAP22's depot tag."""
    cx = w.w // 2
    card, pencil = (226, 204, 150), (52, 48, 60)
    nail = (cx, TAG_TOP + 10)
    w.rect(nail[0] - 2, nail[1] + 2, nail[0] + 2, nail[1] - 2, (70, 70, 76))
    for k in range(1, 9):                                       # the string, down from the nail to the card
        w.at(nail[0] - k - 1, nail[1] - k, (200, 190, 160))
        w.at(nail[0] + k + 1, nail[1] - k, (200, 190, 160))
    c1, c2 = cx - 29, cx + 30
    w.rect(c1 + 1, TAG_TOP - 1, c2 + 1, TAG_BOT - 1, (40, 30, 24), 0.35)
    w.rect(c1, TAG_TOP, c2, TAG_BOT, card)
    w.frame(c1, TAG_TOP, c2, TAG_BOT, shade(card, 0.72), 1)
    for c, z in ((nail[0] - 9, TAG_TOP - 2), (nail[0] + 9, TAG_TOP - 2)):
        w.disc(c, z, 1.5, shade(card, 0.6))                    # its eyelets
    z = TAG_TOP - 6
    for s in spec.get("tag") or TAG:
        w.centre(s, cx, z, pencil, 1)
        z -= 8
    for c in range(c1, c2):                                     # a pencil card's grain
        for zz in range(TAG_BOT, TAG_TOP):
            if h32(c, zz, 951) > 0.93:
                w.at(c, zz, shade(card, 0.93))
