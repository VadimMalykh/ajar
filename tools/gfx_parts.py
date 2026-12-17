"""The pictures of MAP27's parts in the early maps (tools/map_parts.py), in the Institute's look 3:

  * a closed mouth of a part shows a way that is shut (map_parts.MOUTHS: one picture per mouth, the room's own wall
    carried over it, laid where the wall was): a mouth 112 to 128 wide shut double doors of the Institute (two leaves
    of its ordinary shut door, gfx_institute.leaf, meeting in the middle, in a steel frame); a wider one a steel
    roller shutter, down (slats, a guide rail each side, the roller's box over it, a bottom bar with a handle and a
    padlocked hasp), in the Institute's khaki steel (its benches' and cabinets' KHAKI).

(The shut doors along the wings' corridors, map_parts.FACES, are gfx_institute's: gfx.py draws them with the SIGNS.)
Names AJPM<the part's initial><id's line> (AJPMW546: the waiting hall's line 546). gfx.py calls make(out)."""
import random

import gfx_institute as G
from gfx import Img, shade
from gfx_bus import blend
from gfx_cinema import paste

STEEL = G.KHAKI                         # the Institute's khaki steel (look 3: its benches, cabinets, lockers)
FRAME = (60, 62, 60)                    # the steel over a door's leaf (gfx_institute.face, look 3)
DARK = (30, 30, 28)
LEAF = (96, 104, 96)                    # the leaf's sheet steel (gfx_institute.leaf, look 3)


def resized(src, w, h):
    """src to w by h, nearest pixel (a leaf drawn 64 by 96 to another opening)."""
    im = Img(w, h)
    for y in range(h):
        sy = min(src.h - 1, int((y + 0.5) * src.h / h))
        for x in range(w):
            sx = min(src.w - 1, int((x + 0.5) * src.w / w))
            im.px[y * w + x] = list(src.px[sy * src.w + sx])
    return im


def mirrored(src):
    im = Img(src.w, src.h)
    for y in range(src.h):
        for x in range(src.w):
            im.px[y * src.w + x] = list(src.px[y * src.w + src.w - 1 - x])
    return im


def speckle(im, x1, y1, x2, y2, amount, seed):
    """Noise on a part of the picture only (the wall round it keeps its own pixels, so that it runs on)."""
    rnd = random.Random(seed)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            p = im.px[y * im.w + x]
            d = rnd.randint(-amount, amount)
            for i in range(3):
                p[i] = max(0, min(255, p[i] + d))


def doors(part, w, hd, shift, seed):
    """Shut double doors of the Institute in an opening w wide (112 to 128) of the wall `part`: two leaves of its
    ordinary door (look 3: sheet steel on three rows of rivets, a spy-hole), hd high (at most the leaf's 96), the
    right one its mirror, meeting in the middle under a cover strip; a pull handle on each by the meeting edge; the
    steel frame round the opening; the wall over it."""
    im = G.on_wall(3, part, w, shift)
    H = im.h
    top = H - hd
    J = 3                                                       # the frame's jambs
    rnd = random.Random(seed)
    # the frame: a head over the leaves and a jamb each side, lit from above
    im.rect(0, top - 5, w, top, FRAME)
    im.rect(0, top - 5, w, top - 4, shade(FRAME, 1.45))
    im.rect(0, top - 1, w, top, shade(FRAME, 0.6))
    for x0 in (0, w - J):
        im.rect(x0, top, x0 + J, H, FRAME)
    im.rect(0, top, 1, H, shade(FRAME, 1.4))
    im.rect(w - J, top, w - J + 1, H, shade(FRAME, 0.7))
    lw = (w - 2 * J) // 2
    leaf = resized(G.leaf(3, ""), lw, hd)
    paste(im, leaf, J, top)
    paste(im, mirrored(leaf), w - J - lw, top)
    mid = w // 2
    # the meeting edge: a dark gap and the cover strip on the right leaf's edge
    im.rect(mid - 1, top, mid, H, DARK)
    im.rect(mid, top, mid + 2, H, shade(LEAF, 0.85))
    im.rect(mid + 2, top, mid + 3, H, shade(FRAME, 0.55))
    # the pull handles: a bar on two stand-offs, on a back plate
    hy = H - round(hd * 0.52)
    hh = max(10, round(hd * 0.17))
    for x in (mid - 8, mid + 6):
        im.rect(x - 1, hy - 3, x + 3, hy + hh + 3, shade(STEEL, 0.62))        # the plate
        im.rect(x, hy, x + 2, hy + hh, (168, 166, 150))                      # the bar
        im.rect(x + 1, hy, x + 2, hy + hh, (112, 110, 100))
        im.rect(x, hy + hh, x + 2, hy + hh + 1, (40, 40, 38))               # its shadow
    # the leaves' foot worn by boots, the frame's shadow under its head
    for x in range(J, w - J):
        blend(im, x, top, (20, 20, 20), 0.45)
        blend(im, x, top + 1, (20, 20, 20), 0.2)
        for k in range(rnd.randrange(3, 9)):
            blend(im, x, H - 1 - k, (52, 46, 38), 0.35 * (1 - k / 9))
    speckle(im, 0, top - 5, w, H, 2, seed)
    return im


def shutter(part, w, hs, shift, seed):
    """A steel roller shutter, down, in an opening w wide and hs high of the wall `part`: the roller's box over it,
    a guide rail each side, slats with their bends lit from above, a bottom bar with a handle and a hasp padlocked
    to the right rail; khaki steel, rust run down from the joints, dirt up from the floor; the wall over it, and a
    steel lintel."""
    im = G.on_wall(3, part, w, shift)
    H = im.h
    top = H - hs
    rnd = random.Random(seed)
    st = STEEL
    # the lintel, then the roller's box: a steel case across the opening, its front lit from above, a lip under it,
    # end plates bolted to the wall
    im.rect(0, top - 3, w, top, shade(st, 0.6))
    im.rect(0, top - 3, w, top - 2, shade(st, 0.95))
    bh = max(10, min(18, hs // 9))
    for y in range(top, top + bh):
        k = y - top
        f = 1.3 if k == 0 else 1.12 if k == 1 else 0.62 if k == bh - 2 else 0.4 if k == bh - 1 else 1.02 - 0.16 * k / bh
        for x in range(w):
            im.set(x, y, shade(st, f))
    for x0 in (0, w - 5):                                               # the end plates
        im.rect(x0, top - 2, x0 + 5, top + bh, shade(st, 0.78))
        im.rect(x0 + (0 if x0 == 0 else 4), top - 2, x0 + (1 if x0 == 0 else 5), top + bh, shade(st, 0.5))
        im.rect(x0 + 2, top + bh // 2 - 1, x0 + 4, top + bh // 2 + 1, shade(st, 1.5))
    for x in range(16, w - 12, 48):                                    # the case's seams, each with two screws
        im.rect(x, top + 2, x + 1, top + bh - 2, shade(st, 0.7))
        for cy in (top + 4, top + bh - 5):
            im.set(x - 3, cy, shade(st, 1.5))
            im.set(x + 3, cy, shade(st, 1.5))
    # the guide rails: a channel each side, its outer flange lit, the slats' ends in its dark slot, bolted to the jamb
    rw = 9
    prof_rail = (0.45, 1.38, 1.22, 1.08, 0.98, 0.86, 0.6, 0.36, 0.26)
    y0 = top + bh
    for y in range(y0, H):
        for k, f in enumerate(prof_rail):
            im.set(k, y, shade(st, f))
            im.set(w - 1 - k, y, shade(st, f * (0.86 if 1 <= k <= 3 else 1)))
    for y in range(y0 + 10, H - 14, 36):                                # the rails' bolts
        for x in (3, w - 5):
            im.rect(x, y, x + 2, y + 2, shade(st, 1.55))
            im.set(x + 1, y + 1, shade(st, 0.55))
    # the bottom bar
    bar = 10
    yb = H - bar
    # the slats, between the rails, under the box, down to the bar: each 6 high, its crown lit, its fold in shadow;
    # a little less light toward the floor
    pitch = 6
    prof = (1.34, 1.14, 1.02, 0.92, 0.74, 0.44)
    x1, x2 = rw, w - rw
    for y in range(y0 + 1, yb):
        k = (y - y0 - 1) % pitch
        slat = (y - y0 - 1) // pitch
        down = 1.04 - 0.12 * (y - y0) / max(1, yb - y0)
        for x in range(x1, x2):
            edge = min(x - x1, x2 - 1 - x)
            f = prof[k] * down * (0.88 + 0.12 * min(1, edge / 8))       # darker into the rails
            im.set(x, y, shade(st, f * (1 + ((slat * 7 + x // 9) % 5 - 2) * 0.004)))
    im.rect(x1, y0, x2, y0 + 1, (36, 36, 32))                         # the slot under the box
    # rust run down from the slats' joints and from the box's bolts
    for _ in range(max(3, w // 22)):
        x = rnd.randrange(x1 + 2, x2 - 2)
        ys = y0 + 1 + pitch * rnd.randrange(0, max(1, (yb - y0) // pitch)) + pitch - 1
        n = rnd.randrange(8, 40)
        for i in range(n):
            blend(im, x, ys + i, G.RUST, 0.38 * (1 - i / n))
            blend(im, x + 1, ys + i, G.RUST, 0.18 * (1 - i / n))
    # dirt up from the floor, the shadow under the box
    for x in range(x1, x2):
        blend(im, x, y0 + 1, (16, 16, 14), 0.35)
        for k in range(rnd.randrange(4, 14)):
            blend(im, x, yb - 1 - k, (60, 52, 40), 0.3 * (1 - k / 14))
    # the bottom bar: a steel angle across, its lip lit, its face a shade darker than the slats, a rubber seal
    bar_prof = (1.42, 1.16, 0.46, 0.86, 0.84, 0.82, 0.8, 0.76, 0.5)
    for k, f in enumerate(bar_prof):
        for x in range(x1 - 2, x2 + 2):
            im.set(x, yb + k, shade(st, f * (0.92 if x < x1 or x >= x2 else 1)))
    im.rect(x1 - 2, H - 1, x2 + 2, H, (24, 24, 22))
    for x in range(x1 + 3, x2 - 3):                                     # boots' scuffs on the bar
        if rnd.random() < 0.12:
            blend(im, x, yb + 4 + rnd.randrange(3), (40, 36, 30), 0.5)
    # the handle: a bright steel grip on two posts, bolted to the bar, its shadow under it
    cx = w // 2
    for px in (cx - 12, cx + 10):
        im.rect(px - 1, yb + 4, px + 4, yb + 8, shade(st, 0.55))         # the posts' feet on the bar
        im.rect(px, yb - 7, px + 3, yb + 5, (156, 154, 140))
        im.rect(px + 2, yb - 7, px + 3, yb + 5, (92, 90, 80))
    im.rect(cx - 12, yb - 10, cx + 13, yb - 7, (184, 182, 166))
    im.rect(cx - 12, yb - 10, cx + 13, yb - 9, (222, 220, 204))
    im.rect(cx - 11, yb - 7, cx + 12, yb - 6, (30, 30, 26))
    # the hasp: its plate hinged on the bar by the right rail, folded over the staple on the rail; the padlock through
    # the staple, a brass body hanging in front of the bar
    hx = x2 - 22
    im.rect(hx, yb - 2, hx + 16, yb + 6, (140, 138, 122))
    im.frame(hx, yb - 2, hx + 16, yb + 6, (62, 60, 52), 1)
    im.rect(hx, yb - 2, hx + 3, yb + 6, (112, 110, 98))                 # the hinge's knuckle
    for ry in (yb, yb + 3):
        im.set(hx + 1, ry, (210, 208, 190))
    im.rect(hx + 12, yb - 5, x2 + 1, yb + 1, (156, 154, 140))          # the staple through the hasp's slot
    im.rect(hx + 13, yb - 4, x2, yb, (34, 34, 30))
    lx, ly = hx + 13, yb + 1                                            # the padlock
    for (sx, sy) in ((lx, ly), (lx, ly - 1), (lx, ly - 2), (lx + 1, ly - 3), (lx + 2, ly - 3), (lx + 3, ly - 3),
                     (lx + 4, ly - 2), (lx + 4, ly - 1), (lx + 4, ly)):
        im.set(sx, sy, (196, 196, 186))
    im.rect(lx - 2, ly + 1, lx + 7, ly + 9, (160, 128, 56))             # its brass body
    im.rect(lx - 2, ly + 1, lx + 7, ly + 2, (214, 182, 100))
    im.rect(lx - 2, ly + 2, lx - 1, ly + 9, (196, 160, 80))
    im.rect(lx + 6, ly + 2, lx + 7, ly + 9, (92, 72, 30))
    im.rect(lx - 2, ly + 8, lx + 7, ly + 9, (100, 78, 34))
    im.rect(lx + 2, ly + 4, lx + 3, ly + 7, (36, 28, 12))               # the keyhole
    speckle(im, 0, top - 3, w, H, 2, seed)
    return im


def hatch(part, w, hs, shift, seed):
    """MAP14's own picture for id's low mouths of the store (68 under a room 72 high, where the parts lab shows squat
    double doors): a goods hatch, down. The roller shutter (shutter()) with GOODS stencilled across its slats in a worn
    yellow, its bottom bar striped yellow and black as a hatch's edge is, a small brass plate on the left rail. Names
    AJPQ<the part's initial><id's line> (map_parts.HATCH14)."""
    import gfx_institute2 as G2
    im = shutter(part, w, hs, shift, seed)
    H = im.h
    top = H - hs
    rnd = random.Random(seed + 14)
    rw, bar = 9, 10
    bh = max(10, min(18, hs // 9))
    yb = H - bar
    # the stencil: GOODS, 2 to a pixel, between the box and the bar, its letters broken where a stencil's ties are
    s, sc = "GOODS", 2
    mask = Img(w, H, (0, 0, 0))
    tw = G2.wide(s, sc)
    x0, y0 = (w - tw) // 2, top + bh + (yb - top - bh - 5 * sc) // 2
    G2.words(mask, s, x0, y0, (255, 255, 255), sc)
    paint = (196, 164, 64)
    for y in range(y0, y0 + 5 * sc):
        for x in range(x0, x0 + tw):
            if mask.px[y * w + x][0] < 128 or (y - y0) == 2 * sc:            # (the stencil's tie across each letter)
                continue
            blend(im, x, y, paint, 0.8 * rnd.uniform(0.7, 1.0))
    # the bottom bar's face striped, worn where boots have kicked it
    for y in range(yb + 3, yb + 8):
        for x in range(rw - 2, w - rw + 2):
            if ((x + y) // 6) % 2 == 0:
                blend(im, x, y, (204, 170, 40), 0.75 * rnd.uniform(0.6, 1.0))
            else:
                blend(im, x, y, (24, 22, 18), 0.6)
    # a small brass plate on the left rail, its two screws
    px, py = 1, top + bh + 6
    im.rect(px, py, px + 7, py + 12, (150, 120, 52))
    im.rect(px, py, px + 7, py + 1, (206, 176, 96))
    im.rect(px, py + 11, px + 7, py + 12, (90, 70, 30))
    for sy in (py + 3, py + 9):
        im.set(px + 3, sy, (70, 54, 22))
    speckle(im, 0, top, w, H, 2, seed + 1)
    return im


def make(out):
    import map_parts as P

    def put(nm, im):
        key = f"textures/{nm}.png"
        assert key not in out, key
        out[key] = im.png()

    for (part, line), s in P.MOUTHS.items():
        if s["kind"] == "doors":
            put(s["name"], doors(s["wall"], s["w"], s["shut"], s["shift"], 7100 + line))
        else:
            put(s["name"], shutter(s["wall"], s["w"], s["shut"], s["shift"], 7100 + line))
    # MAP14's store in the classic package (map_parts.level14): id's two low mouths as goods hatches, the plates over
    # the squeeze (both sides), the lever in closet 12 on its wall CK
    import gfx
    import gfx_institute2 as G2
    for key, nm in P.HATCH14.items():
        s = P.MOUTHS[key]
        put(nm, hatch(s["wall"], s["w"], s["shut"], s["shift"], 7400 + key[1]))
    for nm, (wall, shift, w, words, oh) in P.PLATES14.items():
        put(nm, G2.bay_sign(P.LOOK, wall, shift, w, words, oh))
    gfx.levers(out, P.LEVER14_TEX, G.on_wall(P.LOOK, "CK", 64, P.LEVER14_SHIFT))
