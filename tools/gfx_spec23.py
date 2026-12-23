"""MAP23's keepers' specimen room (PLAN.md, "MAP23: the keepers' specimen room"): what is drawn for it. The room's
furniture is MAP27's study's (tools/gfx_study27.py: the plinths, pallets, tags, the finds' table, the skull under its
bell, the log page); here only what is MAP23's own:

  * the three animal things on the first plinths (sprite AJYC; src/zscript/study27.zs AjarStudy27Part shows it, args[0]
    52 and up): ROSIE's collar on a turned wooden block, DUKE's shed horn on its cradle, TINY's prints cast in a plaster
    slab with a rule beside them; and the card on the front of each of the three plinths;
  * the door's leaf (textures AJSPDT and AJSPDN, 64 by 96, drawn at twice the size): THEN with its latch, NOW the same
    leaf whole and clean, the latch gone under a blank plate, with the notice SEALED / BY ORDER / NO ENTRY on it (MAP27's
    n_sealed, without its boards); and AJSPLT, the light under it (a texture and a flat).

The collar, the horn and the slab are shaded from their own shapes (a light over the viewer's left shoulder), at three
times the size. A flat part is drawn as seen from above, its row 0 at the back, and laid by gfx_eve27.laid.
"""
import math

import gfx_highwater                                        # noqa: F401  (the comma of the cards)
from gfx import Img, shade, text
from gfx_eve27 import grain, laid, spr
from gfx_highwater import h32, mix
from gfx_look17_4 import INK, RED, WOOD, WOOD_D, board, words

SPR = "AJYC"
FIRST = 52                          # args[0] of the first part (after AJYA's and AJYB's 26 each)
HI = 33                             # the three things' scale in hundredths (drawn three times the size)

LIGHT = (-0.42, 0.62, 0.66)         # right, up, out of the picture
HALF = tuple(v / math.sqrt(LIGHT[0] ** 2 + LIGHT[1] ** 2 + (LIGHT[2] + 1) ** 2) for v in (LIGHT[0], LIGHT[1], LIGHT[2] + 1))


def lit(c, n, amb=0.42, spec=0.0, power=24, dark=1.0):
    """Colour c on a face whose normal is n (right, up, out), under LIGHT; `dark` an extra factor (a shadow)."""
    ln = math.sqrt(sum(v * v for v in n)) or 1
    n = tuple(v / ln for v in n)
    d = max(0.0, sum(a * b for a, b in zip(n, LIGHT)))
    s = spec * max(0.0, sum(a * b for a, b in zip(n, HALF))) ** power
    k = (amb + (1.12 - amb) * d) * dark
    return tuple(max(0, min(255, int(v * k + 255 * s * dark))) for v in c)


def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


# === 1: ROSIE's collar ================================================================================================
LEATHER = (112, 58, 34)
BLOCK = (176, 132, 84)
PLATE = (208, 172, 88)
STEEL = (150, 152, 156)
COLLAR_W, COLLAR_H = 108, 114


def _block_r(y):
    """The turned block's half width at row y (from the top): a domed head, the drum, a bead, a neck, a wide foot."""
    prof = ((6, 0), (8, 15), (12, 24), (18, 29), (26, 31.5), (62, 32.5), (68, 31), (70, 27), (72, 28), (75, 31), (78, 28),
            (80, 20), (86, 17), (92, 18), (96, 24), (99, 38), (101, 44), (104, 46), (110, 46), (112, 44))
    for (y0, r0), (y1, r1) in zip(prof, prof[1:]):
        if y0 <= y <= y1:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return 0


def collar():
    """ROSIE's collar: a broad leather collar, stitched along both edges and studded, buckled round a turned wooden block;
    on its front a brass name plate riveted on, an iron ring hanging under it."""
    im = spr(COLLAR_W, COLLAR_H)
    cx = COLLAR_W / 2 - 0.5
    for y in range(COLLAR_H):
        r = _block_r(y)
        if r <= 0:
            continue
        slope = (_block_r(y - 1) - _block_r(y + 1)) / 2 if y > 7 else -3
        for x in range(COLLAR_W):
            u = (x - cx) / r
            if abs(u) > 1:
                continue
            nz = math.sqrt(1 - u * u)
            ring = math.sin(y * 0.9 + 0.6 * math.sin(x * 0.09)) * 0.035 + (h32(x // 2, y // 5, 811) - 0.5) * 0.07
            c = shade(BLOCK, 1 + ring)
            im.set(x, y, lit(c, (u, slope, nz), 0.4, 0.16, 18))
    # the collar: a band round the drum, seen a little from above (its front hangs lower than its sides)
    R, top, high, sag = 38.0, 24.0, 27.0, 6.0
    for x in range(COLLAR_W):
        u = (x - cx) / R
        if abs(u) >= 1:
            continue
        nz = math.sqrt(1 - u * u)
        y0 = top + sag * nz                                          # the band's upper edge in front
        # behind the block the collar's far side shows over the near edge only at the ends: the leather's thickness
        for y in range(int(y0) - 3, int(y0)):
            if abs(x - cx) > _block_r(y) - 1:
                im.set(x, y, lit(LEATHER, (u, 0.5, 0.2), 0.3, dark=0.62))
        for y in range(int(y0), int(y0 + high) + 1):
            v = (y - y0) / high
            bulge = (0.5 - v) * 0.7 + (0.9 if v < 0.06 else 0) - (0.9 if v > 0.94 else 0)
            a = math.asin(u)                                         # along the leather
            c = shade(LEATHER, 1 + (h32(int(a * 30), y // 2, 812) - 0.5) * 0.16 + 0.06 * math.sin(a * 23 + y * 0.4))
            if v < 0.05 or v > 0.95:
                c = shade(LEATHER, 0.62)                             # the cut edge
            elif abs(v - 0.13) < 0.03 or abs(v - 0.87) < 0.03:
                c = (206, 178, 132) if int((a + 2) * 26) % 3 else shade(LEATHER, 0.55)      # the stitches
            im.set(x, y, lit(c, (u, bulge, nz), 0.36, 0.24, 14))
        for y in range(int(y0 + high) + 1, int(y0 + high) + 5):      # its shadow on the block
            if 0 <= y < COLLAR_H and im.px[y * COLLAR_W + x][3]:
                p = im.px[y * COLLAR_W + x]
                k = 0.52 + 0.12 * (y - y0 - high)
                im.px[y * COLLAR_W + x] = [int(p[0] * k), int(p[1] * k), int(p[2] * k), 255]
    # studs either side of the plate
    for a in (-1.2, -0.98, 0.98, 1.2):
        sx, sy = cx + R * math.sin(a), top + sag * math.cos(a) + high / 2
        _dome(im, sx, sy, 3.2 * max(0.55, math.cos(a)), 3.4, PLATE)
    # the plate, bent round the front, a rivet at each end
    pw, ph = 0.79, 15
    for x in range(COLLAR_W):
        u = (x - cx) / R
        a = math.asin(u) if abs(u) < 1 else 9
        if abs(a) > pw:
            continue
        nz = math.cos(a)
        y0 = round(top + sag * nz + high / 2 - ph / 2)
        for k in range(-1, ph + 2):
            y = y0 + k
            if k in (-1, ph + 1) or abs(a) > pw - 0.03:
                im.set(x, y, lit(PLATE, (u, 0.2, nz), 0.2, dark=0.5))
                continue
            up = 1.3 if k == 0 else -1.0 if k == ph else 0.05
            c = shade(PLATE, 1 + (h32(x // 3, y, 813) - 0.5) * 0.1)
            im.set(x, y, lit(c, (u, up, nz), 0.42, 0.5, 10))
    s = "ROSIE"
    x0 = round(cx - (len(s) * 9 - 2) / 2)
    mark = Img(len(s) * 9, 10, (0, 0, 0, 0))
    for n, ch in enumerate(s):                                       # the letters 7 wide and 10 high, engraved
        one = Img(5, 5, (0, 0, 0, 0))
        text(one, ch, 0, 0, (255, 255, 255), 1)
        for yy in range(10):
            for xx in range(7):
                if one.px[(yy // 2) * 5 + min(4, xx * 5 // 7)][3]:
                    mark.set(n * 9 + xx, yy, (255, 255, 255))
    for yy in range(10):
        for xx in range(mark.w):
            if mark.px[yy * mark.w + xx][3]:
                x = x0 + xx
                u = (x - cx) / R
                y = round(top + sag * math.sqrt(max(0, 1 - u * u)) + high / 2 - ph / 2) + 3 + yy
                im.set(x, y, (62, 40, 18))
                if not (yy + 1 < 10 and mark.px[(yy + 1) * mark.w + xx][3]):
                    im.set(x, y + 1, lit(PLATE, (u, 1, 0.8), 0.7, 0.4, 6))
    # the ring under the plate, in its staple
    ry = top + sag + high + 5
    for y in range(int(ry) - 8, int(ry) + 11):
        for x in range(int(cx) - 10, int(cx) + 12):
            d = math.hypot(x - cx, (y - ry) * 1.02)
            if 6.0 <= d <= 9.2 and y > top + sag + high - 4:
                t = (d - 7.6) / 1.6
                k = ((x - cx) / d * t, -(y - ry) / d * t, math.sqrt(max(0.05, 1 - t * t)))
                im.set(x, y, lit(STEEL, k, 0.3, 0.55, 12))
    im.rect(int(cx) - 3, int(ry) - 11, int(cx) + 5, int(ry) - 5, shade(LEATHER, 0.55))
    im.rect(int(cx) - 2, int(ry) - 10, int(cx) + 4, int(ry) - 6, shade(LEATHER, 0.95))
    return im


def _dome(im, cx, cy, rx, ry, c):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            u, v = (x - cx) / rx, (y - cy) / ry
            d = u * u + v * v
            if d <= 1:
                im.set(x, y, lit(c, (u, -v, math.sqrt(1 - d)), 0.3, 0.6, 12))
            elif d <= 1.9 and v > 0 and 0 <= y < im.h and 0 <= x < im.w and im.px[y * im.w + x][3]:
                p = im.px[y * im.w + x]
                im.px[y * im.w + x] = [int(q * 0.7) for q in p[:3]] + [255]


# === 2: DUKE's horn ===================================================================================================
HORN = (206, 186, 146)
HORN_TIP = (70, 54, 42)
HORN_W, HORN_H = 126, 102


def _curve(t):
    """The horn's middle line, t 0 (its broken base, low at the left) to 1 (the tip, high at the right)."""
    p = ((18, 63), (54, 92), (112, 78), (104, 8))
    q = 1 - t
    return tuple(q ** 3 * p[0][i] + 3 * q * q * t * p[1][i] + 3 * q * t * t * p[2][i] + t ** 3 * p[3][i] for i in (0, 1))


def horn():
    """DUKE's horn, shed: one big curved horn, ringed toward its base and dark at its tip, its base hollow and ragged,
    lying in a small wooden cradle: two notched uprights on a board."""
    im = spr(HORN_W, HORN_H)
    n = 400
    pts = [_curve(k / n) for k in range(n + 1)]
    rad = [15.5 * (1 - k / n) ** 0.72 + 0.7 for k in range(n + 1)]
    base = HORN_H - 11
    _plank(im, 12, base, 114, HORN_H, 821)
    for x0, x1 in ((28, 38), (84, 94)):                              # the far cheeks of the uprights, behind the horn
        for x in range(x0 + 2, x1 + 2):
            for y in range(60 if x0 < 50 else 58, base):
                im.set(x, y, lit(shade(WOOD, 1 + (h32(x, y // 6, 822) - 0.5) * 0.1), (0.1, 0, 1), 0.3, dark=0.6))
    for y in range(HORN_H):
        for x in range(HORN_W):
            best = None
            for k in range(0, n + 1, 4):
                px, py = pts[k]
                d = math.hypot(x - px, y - py) / rad[k]
                if best is None or d < best[0]:
                    best = (d, k)
            if best[0] > 1.25:
                continue
            for k in range(max(0, best[1] - 4), min(n, best[1] + 4) + 1):
                px, py = pts[k]
                d = math.hypot(x - px, y - py) / rad[k]
                if d < best[0]:
                    best = (d, k)
            d, k = best
            if d > 1:
                continue
            t = k / n
            a, b = pts[max(0, k - 1)], pts[min(n, k + 1)]
            tx, ty = b[0] - a[0], b[1] - a[1]
            tl = math.hypot(tx, ty)
            tx, ty = tx / tl, ty / tl
            if k == 0 and (x - pts[0][0]) * tx + (y - pts[0][1]) * ty < -1.5 - 1.5 * h32(int(8 * math.atan2(y - pts[0][1], x - pts[0][0])), 0, 823):
                continue
            ux, uy = (x - pts[k][0]) / rad[k], (y - pts[k][1]) / rad[k]
            nz = math.sqrt(max(0, 1 - d * d))
            wave = 24 * (1 - (1 - t) ** 1.5) + 0.25 * (ux * ty - uy * tx)  # the rings, closer toward the tip, wavering
            ph = (wave * 1.0) % 1
            amp = 0.75 * (1 - smooth(0.5, 0.75, t))
            groove = math.exp(-((ph - 0.5) / 0.16) ** 2) * amp
            tilt = (0.5 - ph) * amp * 1.1
            c = mix(HORN, HORN_TIP, smooth(0.5, 0.97, t))
            c = mix(c, (150, 112, 72), 0.4 * smooth(0.25, 0.0, t))
            c = shade(c, 1 + (h32(int((ux * ty - uy * tx) * 14), k // 14, 824) - 0.5) * 0.14)
            im.set(x, y, lit(c, (ux + tx * tilt, -uy - ty * tilt, nz), 0.36, 0.2 + 0.25 * t, 16, 1 - 0.4 * groove))
    # the hollow at the base: the horn's wall, the dark inside
    bx, by = pts[0]
    dx, dy = pts[4][0] - bx, pts[4][1] - by
    dl = math.hypot(dx, dy)
    dx, dy = dx / dl, dy / dl
    for y in range(int(by) - 18, int(by) + 19):
        for x in range(int(bx) - 14, int(bx) + 15):
            al, ac = (x - bx) * dx + (y - by) * dy, -(x - bx) * dy + (y - by) * dx
            e = (al / 6.2) ** 2 + (ac / 15.4) ** 2
            rag = 0.9 + 0.2 * h32(int(5 * math.atan2(ac / 15.4, al / 6.2)), 1, 825)
            if e <= rag:
                if e > 0.62:
                    im.set(x, y, lit((222, 204, 168), (-0.6, 0.5, 0.6), 0.5))
                else:
                    im.set(x, y, shade((54, 40, 30), 0.55 + 0.7 * max(0, ac / 15.4) + 0.2 * e))
    # the near cheeks of the uprights, over the horn's lower side
    for x0, x1, top in ((28, 38, 84), (84, 94, 79)):
        for x in range(x0, x1):
            notch = top + round(abs(x - (x0 + x1 - 1) / 2) * -0.5) + 2
            for y in range(notch, base):
                c = shade(WOOD, 1 + (h32(x, y // 7, 826) - 0.5) * 0.12)
                nx = -0.8 if x == x0 else 0.8 if x == x1 - 1 else 0
                im.set(x, y, lit(c, (nx, 1.4 if y == notch else 0, 1), 0.42, 0.08))
        im.rect(x0 - 1, base - 1, x1 + 1, base, shade(WOOD_D, 0.6))
    return im


def _plank(im, x1, y1, x2, y2, seed):
    """A board seen from the front: its top edge lit, a chamfer, the grain along it, its foot in shade."""
    for y in range(y1, y2):
        for x in range(x1, x2):
            c = shade(WOOD, 1 + (h32(x // 9, y, seed) - 0.5) * 0.16)
            k = y - y1
            n = (0, 1.6, 0.6) if k < 2 else (0, 0, 1) if y < y2 - 2 else (0, -0.6, 1)
            im.set(x, y, lit(c, ((-0.8 if x == x1 else 0.8 if x == x2 - 1 else 0), n[1], n[2]), 0.42, 0.08))


# === 3: TINY's prints =================================================================================================
PLASTER = (226, 220, 204)
SLAB_W, SLAB_D, SLAB_H = 38, 6, 36                 # on its plinth: wide, deep, high
REST_W, REST_D, REST_H = 40, 14, 4                 # the wooden rest it stands in
RULE = (196, 160, 92)


def _hoof(x, y, cx, cy, s):
    """The depth (0 to 1) of a cloven print of half height s at (cx, cy), its toes up: two halves, each round and broad
    at the heel and drawn in to a blunt point at the toe, the cleft a ridge between them that opens toward the toes; two
    small dew claws behind."""
    u, v = (x - cx) / s, (y - cy) / s
    best = 0.0
    for side in (-1, 1):
        w = u * side - 0.05 - 0.10 * smooth(0.6, -1.0, v)            # from the cleft outward
        lo, hi = -1.0, 0.66
        if lo < v < hi and w > 0:
            f = (v - lo) / (hi - lo)                                 # 0 the toe, 1 the heel
            wide = 0.66 * math.sin(math.pi * (0.10 + 0.86 * f ** 1.25)) ** 0.62
            e = min(w / 0.10, (wide - w) / 0.12, (v - lo) / 0.10, (hi - v) / 0.12)
            if e > 0:
                best = max(best, smooth(0, 1, e) * (1.0 - 0.25 * f))
        d = math.hypot((u * side - 0.40) / 0.16, (v - 0.86) / 0.12)
        if d < 1:
            best = max(best, 0.75 * smooth(0, 0.6, 1 - d))
    return best


def slab_front():
    """The slab's face: two cloven prints cast in plaster, the small one of day 212, the huge one of day 1 000; a boxwood
    rule let in beside them, its divisions; a knock or two at the plaster's edges."""
    w, h = SLAB_W * 3, SLAB_H * 3
    H = [[0.0] * (w + 2) for _ in range(h + 2)]
    for y in range(h + 2):
        for x in range(w + 2):
            z = 0.35 * math.sin(x * 0.11 + 1.7) * math.sin(y * 0.083 + 0.4) + 0.5 * (h32(x // 3, y // 3, 831) - 0.5) + 0.35 * (h32(x, y, 832) - 0.5)
            for cx, cy, s, deep in ((19, 34, 13, 6.5), (72, 45, 36, 12.0)):
                d = _hoof(x + 1.2 * (h32(x // 4, y // 4, 833) - 0.5), y, cx, cy, s)
                z -= deep * d
                e = math.hypot((x - cx) / (s * 1.05), (y - cy) / (s * 1.2))
                if 0.72 < e < 1.12 and d == 0:                       # the ground pushed up round the print
                    z += deep * 0.16 * (1 - abs(e - 0.92) / 0.2)
            H[y][x] = z
    im = spr(w, h)
    for y in range(h):
        for x in range(w):
            edge = min(x, y, w - 1 - x, h - 1 - y)
            nx, ny = H[y][x] - H[y][x + 1], H[y + 1][x] - H[y][x]
            if edge < 3:
                nx += (-1 if x < 3 else 1 if x > w - 4 else 0) * 0.8
                ny += (1 if y < 3 else -1 if y > h - 4 else 0) * 0.8
            deep = max(0.0, -H[y][x])
            c = shade(PLASTER, 1 + (h32(x // 2, y // 2, 835) - 0.5) * 0.05)
            c = mix(c, (168, 146, 112), min(0.5, deep * 0.05))       # earth left in the print
            im.set(x, y, lit(c, (nx, ny, 1.15), 0.4, dark=1 - min(0.32, deep * 0.03)))
    _rule(im, 6, h - 16, w - 8, h - 6)
    for cx, cy, r in ((w - 4, 6, 6), (2, h - 20, 5)):                # knocks at its edge
        for y in range(int(cy - r), int(cy + r) + 1):
            for x in range(int(cx - r), int(cx + r) + 1):
                if 0 <= x < w and 0 <= y < h and math.hypot(x - cx, y - cy) < r * (0.6 + 0.4 * h32(x, y, 836)):
                    im.set(x, y, lit(shade(PLASTER, 0.93), (-0.3 if x > w / 2 else 0.5, 0.7 * (h32(x, y, 837) - 0.3), 1), 0.34))
    return im


def _rule(im, x1, y1, x2, y2):
    """A boxwood rule lying along the slab under the prints, brass at its ends, its divisions from the left."""
    im.rect(x1 + 1, y2, x2 + 1, y2 + 2, shade(PLASTER, 0.52))
    for y in range(y1, y2):
        for x in range(x1, x2):
            c = shade(RULE, 1 + (h32(x // 7, y, 838) - 0.5) * 0.1)
            if x < x1 + 3 or x >= x2 - 3:
                c = PLATE
            im.set(x, y, lit(c, (0, 1.2 if y == y1 else -0.8 if y == y2 - 1 else 0, 1), 0.44, 0.1))
    for k, x in enumerate(range(x1 + 6, x2 - 4, 3)):
        ln = 6 if k % 10 == 0 else 5 if k % 5 == 0 else 3
        im.rect(x, y1 + 1, x + 1, y1 + 1 + ln, (54, 38, 22))


def slab_back():
    w, h = SLAB_W * 3, SLAB_H * 3
    im = spr(w, h)
    for y in range(h):
        for x in range(w):
            nx = 0.5 * math.sin(x * 0.13 + 2 * math.sin(y * 0.05)) + 0.7 * (h32(x, y // 2, 842) - 0.5)
            im.set(x, y, lit(shade(PLASTER, 0.92), (nx * 0.3, 0.2 * (h32(x // 2, y, 843) - 0.5), 1), 0.4))
    return im


def slab_end():
    w, h = SLAB_D * 3, SLAB_H * 3
    im = spr(w, h)
    for y in range(h):
        for x in range(w):
            n = (-0.7 if x < 2 else 0.7 if x > w - 3 else 0, 0.8 if y < 2 else 0.25 * (h32(x, y // 2, 844) - 0.5), 1)
            im.set(x, y, lit(shade(PLASTER, 0.95), n, 0.4))
    return im


def slab_top():
    w, h = SLAB_W * 3, SLAB_D * 3
    im = spr(w, h)
    for y in range(h):
        for x in range(w):
            im.set(x, y, shade(PLASTER, 1.04 + 0.08 * (h32(x // 2, y, 845) - 0.5) - (0.12 if y in (0, h - 1) else 0)))
    return im


def rest_side(w=REST_W):
    im = spr(w * 3, REST_H * 3)
    _plank(im, 0, 0, w * 3, REST_H * 3, 851 + w)
    return im


def rest_top():
    w, h = REST_W * 3, REST_D * 3
    im = spr(w, h)
    for y in range(h):
        for x in range(w):
            c = shade(WOOD, 1.1 + (h32(x // 11, y, 853) - 0.5) * 0.16)
            slot = abs(y - h / 2) < SLAB_D * 1.5 + 2
            im.set(x, y, shade(c, 0.55) if slot else shade(c, 0.8) if y in (0, h - 1) else c)
    return im


# === the cards ========================================================================================================
CARD_TEXT = {1: ("ROSIE", "COLLAR", "DAY 1"), 2: ("DUKE", "HORN, SHED"), 3: ("TINY", "PRINT, DAY 212", "PRINT, DAY 1 000")}
CARD_S = 38                         # their scale in hundredths
CARD = (222, 210, 172)              # the house's card (gfx_dogs3.card): cream, black capitals, a pin each side
CARD_INK = (30, 26, 22)


def card(n):
    ls = CARD_TEXT[n]
    tw = max(len(s) * 6 - 1 for s in ls)
    w, h = tw + 8, 8 * len(ls) + 4
    im = spr(w, h)
    im.rect(0, 0, w, h, CARD)
    grain(im, 0, 0, w, h, 3, 861 + n)
    im.rect(0, 0, w, 1, shade(CARD, 1.1))
    im.rect(0, h - 1, w, h, shade(CARD, 0.62))
    im.rect(w - 1, 0, w, h, shade(CARD, 0.72))
    for k, s in enumerate(ls):
        words(im, s, w // 2, 3 + 8 * k, CARD_INK)
    for x in (2, w - 3):
        im.set(x, 2, (88, 92, 98))
        im.set(x, 3, shade(CARD, 0.7))
    return im


PARTS = [
    ("collar", collar, "free", HI),
    ("horn", horn, "free", HI),
    ("print_front", slab_front, "wall", HI),
    ("print_back", slab_back, "wall", HI),
    ("print_end", slab_end, "wall", HI),
    ("print_top", slab_top, "flat", HI),
    ("rest_side", rest_side, "wall", HI),
    ("rest_end", lambda: rest_side(REST_D), "wall", HI),
    ("rest_top", rest_top, "flat", HI),
] + [(f"card{n}", (lambda n: lambda: card(n))(n), "wall", CARD_S) for n in (1, 2, 3)]
PART_OF = {k: i for i, (k, *_r) in enumerate(PARTS)}
assert len(PARTS) <= 26

_CACHE = {}


def draw(key):
    if key not in _CACHE:
        _CACHE[key] = PARTS[PART_OF[key]][1]()
    return _CACHE[key]


# === the door's leaf ==================================================================================================
DOOR_W, DOOR_H = 64, 96
PAINT = (78, 96, 116)               # the house's front door's paint (gfx_dogs3.BLUEDOOR)
FRAME = (28, 28, 28)
IRON = (46, 48, 52)
WARM = (255, 214, 136)              # the light under it


def leaf(sealed):
    """The leaf, 64 by 96 at twice the size: matchboards in the house's blue-grey between a black frame's posts, a rail at
    the foot, the lock's and the head's; two strap hinges at the left. THEN a thumb latch and its plate; sealed: a blank
    steel plate where the latch was, and the notice."""
    w, h = DOOR_W * 2, DOOR_H * 2
    im = Img(w, h)
    f = 8                                                            # the frame's posts and head
    rails = ((f, f + 18), (92, 110), (h - 26, h))
    for y in range(h):
        for x in range(w):
            if x < f or x >= w - f or y < f:
                edge = x in (0, w - 1) or y == 0
                inner = x in (f - 1, w - f) or y == f - 1
                im.set(x, y, shade(FRAME, (1.9 if edge else 0.4 if inner else 1.15) + (h32(x // 2, y // 5, 871) - 0.5) * 0.16))
                continue
            b = (x - f) % 16
            c = shade(PAINT, 1 + (h32((x - f) // 16, 0, 872) - 0.5) * 0.07 + (h32(x // 2, y // 9, 873) - 0.5) * 0.05)
            k = 0.52 if b == 0 else 1.16 if b == 1 else 0.88 if b == 15 else 1.0
            for y1, y2 in rails:                                     # a rail stands before the boards
                if y1 <= y < y2:
                    k = 1.22 if y == y1 else 0.62 if y == y2 - 1 else 1.05
                elif y2 <= y < y2 + 3:
                    k *= 0.72                                        # its shadow
            im.set(x, y, shade(c, k * (1.06 - 0.1 * y / h)))
    im.rect(f, h - 2, w - f, h, shade(PAINT, 0.45))
    for yc in (f + 9, h - 14):                                       # the strap hinges, on the head's and the foot's rail
        for y in range(yc - 4, yc + 4):
            for x in range(f, 86):
                half = 4 if x < 60 else 4 - (x - 60) * 3 / 26
                if abs(y + 0.5 - yc) <= half:
                    im.set(x, y, shade(IRON, 1.6 if y + 0.5 - yc < -half + 1 else 0.6 if y + 0.5 - yc > half - 1 else 1.0))
        for x in (16, 34, 52, 70):
            _dome(im, x, yc - 0.5, 2.2, 2.2, (120, 122, 126))
    x1, y1, x2, y2 = w - f - 18, 84, w - f - 5, 116                  # the latch's plate by the right post
    im.rect(x1 + 1, y1 + 1, x2 + 2, y2 + 2, shade(PAINT, 0.5))
    for y in range(y1, y2):
        for x in range(x1, x2):
            k = 1.35 if y == y1 or x == x1 else 0.6 if y == y2 - 1 or x == x2 - 1 else 1 + (h32(x, y // 3, 874) - 0.5) * 0.08
            im.set(x, y, shade((112, 114, 116) if sealed else IRON, k))
    for x, y in ((x1 + 3, y1 + 3), (x2 - 4, y1 + 3), (x1 + 3, y2 - 4), (x2 - 4, y2 - 4)):
        im.set(x, y, (40, 40, 42))
        im.set(x, y - 1, (170, 172, 174))
    if not sealed:
        for y in range(y1 + 8, y2 - 6):                              # the pull: a bent bar standing off the plate
            for x in range(x1 + 4, x1 + 10):
                u = (x - x1 - 6.5) / 2.6
                if abs(u) <= 1:
                    im.set(x, y, lit((150, 152, 156), (u, 0, math.sqrt(1 - u * u)), 0.3, 0.5, 12))
        _dome(im, x1 + 6.5, y1 + 5.5, 3.4, 2.2, (160, 162, 166))     # the thumb piece
        return im
    # the notice: MAP27's (gfx_eve27.n_sealed), its board without the planks, twice the size of its small lines
    bx1, by1, bx2, by2 = 12, 24, 116, 83
    board(im, bx1, by1, bx2, by2, seed=2892, screws=False)
    for x, y in ((bx1 + 5, by1 + 5), (bx2 - 6, by1 + 5), (bx1 + 5, by2 - 5), (bx2 - 6, by2 - 5)):
        _dome(im, x, y, 1.8, 1.8, (150, 146, 130))
    mid = (bx1 + bx2) // 2
    big = Img(35, 5, (0, 0, 0, 0))
    words(big, "SEALED", 17, 0, (255, 255, 255))
    for y in range(15):                                              # the first line twice as wide and three times as high
        for x in range(70):
            if big.px[(y // 3) * 35 + x // 2][3]:
                im.set(mid - 35 + x, by1 + 7 + y, RED)
    words(im, "BY ORDER", mid, by1 + 28, INK, 2)
    words(im, "NO ENTRY", mid, by1 + 42, INK, 2)
    return im


def light():
    im = Img(64, 64, WARM)
    return im


TEXTURES = {"AJSPDT": lambda: leaf(False), "AJSPDN": lambda: leaf(True)}


def make(out):
    """The parts' sprites, the door's two leaves (patches, put together at half size in textures.txt), the light."""
    for i, (key, _f, kind, _s) in enumerate(PARTS):
        im = laid(draw(key)) if kind == "flat" else draw(key)
        out[f"sprites/{SPR}{chr(65 + i)}0.png"] = im.png(grab=(im.w // 2, im.h // 2 if kind == "flat" else im.h))
    txt = "\n// MAP23's specimen room's door, twice the size (tools/gfx_spec23.py)\n"
    for name, f in TEXTURES.items():
        im = f()
        out[f"patches/{name}P.png"] = im.png()
        txt += f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tPatch "{name}P", 0, 0\n}}\n'
    out["textures/AJSPLT.png"] = out["flats/AJSPLT.png"] = light().png()
    old = out["textures.txt"]
    out["textures.txt"] = (old if isinstance(old, bytes) else old.encode()) + txt.encode()


def sheet_art(d):
    """The pictures as drawn, 1 to 1, for a sheet: <d>/<key>.png."""
    import os
    os.makedirs(d, exist_ok=True)
    for key, *_r in PARTS:
        with open(os.path.join(d, f"{key}.png"), "wb") as f:
            f.write(draw(key).png())
    for name, fn in TEXTURES.items():
        with open(os.path.join(d, f"{name}.png"), "wb") as f:
            f.write(fn().png())
