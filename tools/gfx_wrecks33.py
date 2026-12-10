"""MAP33's wrecks and scorched walls: the pictures of what a bursting post's death leaves in the turbine hall R
(src/zscript/third.zs: AjarThirdLamp, AjarThirdScorch, AjarThirdSoot; PLAN.md, "MAP33: the wrecks and the scorched
walls (built 2026-12-10)"). In the power station's way (tools/gfx_detail33.py's sprites): plant paint and steel, a
warm lamp. Always in the package (not the detail's): they go with the bodies, in every look.

Sprite AJ3Q:
  A  a work floodlight on a tripod, standing, lit (56 high; a sprite that turns to the eye)
  B  the same toppled on its side, burnt (56 long, 30 high; a sprite that turns to the eye): two legs in the air,
     the lens burst and black; read against the floor and the light walls from the gantry
  C  a scorch on the floor (+FLATSPRITE, Translucent): soot black, a broken edge, streaks out from the burst;
     128 across, scaled to its post by third.zs
  D  soot up a wall (+WALLSPRITE, Translucent): 192 wide (dense over the middle 160) and 256 high, black at its
     foot, tongues and streaks up; on the hall's wall behind a post as the gantry sees it
  E  the burn spilled over a casing's edge (+WALLSPRITE, Translucent): 144 wide, a lip and runs down 64
"""
import math

from gfx import Img
from gfx_power import h32, mix, shade

PAINT = (86, 96, 84)            # the plant's green-grey paint (the lamp's housing)
STEEL = (128, 128, 122)         # the tripod's tubes
STEEL_D = (78, 78, 74)
LENS = (255, 246, 214)          # the lit lens
LENS_HOT = (255, 255, 244)
SOOT = (22, 20, 18)
CHAR = (40, 34, 28)


def _line(im, x1, y1, x2, y2, c, w=1.0):
    """A line of width w (pixels whose middles are within w / 2 of the segment)."""
    lo_x, hi_x = int(min(x1, x2) - w - 1), int(max(x1, x2) + w + 1)
    lo_y, hi_y = int(min(y1, y2) - w - 1), int(max(y1, y2) + w + 1)
    dx, dy = x2 - x1, y2 - y1
    n = dx * dx + dy * dy or 1
    for y in range(lo_y, hi_y + 1):
        for x in range(lo_x, hi_x + 1):
            px, py = x + .5, y + .5
            t = max(0, min(1, ((px - x1) * dx + (py - y1) * dy) / n))
            if math.hypot(px - x1 - t * dx, py - y1 - t * dy) <= w / 2:
                im.set(x, y, c)


def lamp_whole():
    """A: 32 by 58, its foot in the middle of the bottom row."""
    a = Img(32, 58, (0, 0, 0, 0))
    # the tripod: three legs from the collar at 40 down to the floor; the back leg shorter and darker
    _line(a, 16, 40, 17.5, 55, STEEL_D, 1.6)
    _line(a, 16, 40, 3, 57.5, STEEL, 1.8)
    _line(a, 16, 40, 29, 57.5, shade(STEEL, 0.85), 1.8)
    for fx in (3, 29):
        a.rect(fx - 2, 56, fx + 2, 58, (50, 50, 48, 255))            # rubber feet
    a.rect(14, 37, 19, 42, STEEL_D + (255,))                         # the collar and its clamp
    a.rect(19, 38, 21, 40, (40, 40, 38, 255))
    # the pole, the yoke over it
    a.rect(15, 18, 18, 38, STEEL + (255,))
    a.rect(15, 18, 16, 38, shade(STEEL, 1.15) + (255,))
    _line(a, 5, 9, 5, 19, STEEL_D, 2)
    _line(a, 27, 9, 27, 19, STEEL_D, 2)
    a.rect(5, 18, 28, 20, STEEL_D + (255,))
    # the housing: a box in the plant's paint, cooling ribs on top, the lens to the front
    a.rect(6, 2, 26, 17, PAINT + (255,))
    for x in range(8, 25, 3):
        a.rect(x, 0, x + 1, 3, shade(PAINT, 0.7) + (255,))
    a.frame(6, 2, 26, 17, shade(PAINT, 0.6), 1)
    a.rect(7, 3, 25, 4, shade(PAINT, 1.25) + (255,))
    for y in range(4, 16):
        for x in range(8, 24):
            d = math.hypot((x - 15.5) / 7.5, (y - 9.5) / 5.5)
            if d <= 1:
                a.set(x, y, LENS_HOT if d < 0.45 else mix(LENS_HOT, LENS, (d - 0.45) / 0.55))
    a.rect(8, 9, 24, 10, (236, 226, 196, 255))                       # the guard's bar across the lens
    a.rect(4, 12, 6, 15, (40, 40, 38, 255))                          # the yoke's knobs
    a.rect(26, 12, 28, 15, (40, 40, 38, 255))
    # its cable, down the pole and away along the floor
    _line(a, 18, 22, 19, 37, (34, 34, 32), 1)
    _line(a, 19, 41, 24, 57.5, (34, 34, 32), 1)
    return a


def _vn(x, y, cell, seed):
    """Value noise in [0, 1): h32 at the corners of cells `cell` wide, smoothly between."""
    gx, gy = x / cell, y / cell
    ix, iy = math.floor(gx), math.floor(gy)
    fx, fy = gx - ix, gy - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a, b = h32(ix, iy, seed), h32(ix + 1, iy, seed)
    c, d = h32(ix, iy + 1, seed), h32(ix + 1, iy + 1, seed)
    return (a + (b - a) * fx) * (1 - fy) + (c + (d - c) * fx) * fy


def lamp_wreck():
    """B: 56 by 30, its foot in the middle of the bottom row: the same floodlight toppled on its side, seen from the
    side as it lies (a sprite that turns to the eye, like A): the housing (A's box, ribs and yoke) on the floor at
    one end, its lens burst and black, the paint burnt; the pole along the floor, bent; the tripod's collar at the
    other end with two legs up in the air and the third on the floor. Not lit."""
    b = Img(56, 30, (0, 0, 0, 0))
    leg, leg2 = shade(STEEL, 0.78), shade(STEEL, 0.6)
    # the tripod: its collar on the floor at the left, two legs up in the air (a V), the third along the floor
    _line(b, 11, 24, 3.5, 5, leg, 1.8)
    _line(b, 11, 24, 21, 7, leg2, 1.8)
    _line(b, 11, 24, 1, 28.5, shade(STEEL, 0.55), 1.8)
    for fx, fy in ((3.5, 5), (21, 7)):
        b.rect(int(fx) - 2, int(fy) - 2, int(fx) + 2, int(fy) + 1, (46, 46, 44, 255))       # rubber feet, in the air
    b.rect(0, 27, 3, 30, (46, 46, 44, 255))
    b.rect(8, 21, 14, 27, STEEL_D + (255,))                          # the collar and its clamp
    b.rect(13, 22, 15, 24, (40, 40, 38, 255))
    # the pole along the floor, bent up near the housing; the yoke's arm twisted off its side
    _line(b, 14, 25.5, 26, 27, shade(STEEL, 0.75), 2.6)
    _line(b, 26, 27, 32, 23, shade(STEEL, 0.6), 2.6)
    _line(b, 33, 14, 30, 24, shade(STEEL_D, 0.85), 2)
    # the housing (A's: 20 by 15, ribs on its top, the plant's paint) fallen against the floor, tilted, burnt black
    # from its lens back in patches
    for y in range(11, 29):
        for x in range(33, 55):
            # (tilted: its top edge falls 3 over its length)
            top = 13 + (x - 33) * 3 / 21
            if y < top or y > top + 15:
                continue
            burnt = _vn(x, y, 4, 761) * 0.75 + (x - 33) / 21 * 0.35
            b.set(x, y, mix(shade(PAINT, 0.85), (28, 26, 22), min(1, burnt)))
    for x in range(35, 53, 3):                                        # the cooling ribs on its top, bare steel
        t = 13 + (x - 33) * 3 / 21
        b.rect(x, int(t) - 3, x + 1, int(t), shade(STEEL, 0.62) + (255,))
    for x in range(33, 55):                                           # its outline
        t = 13 + (x - 33) * 3 / 21
        b.set(x, int(t), (34, 32, 28))
        b.set(x, int(t + 15), (26, 24, 22))
    # the lens face, toward the eye: its ring bent, the glass gone, black inside; shards on the floor below it
    for y in range(13, 29):
        for x in range(36, 54):
            d = ((x - 44.5) / 7.5) ** 2 + ((y - 21.5) / 5.6) ** 2
            if d <= 1:
                rim = d > 0.62 and h32(x, y, 737) > 0.22
                b.set(x, y, (132, 128, 118) if rim else mix((8, 8, 8), (34, 30, 26), _vn(x, y, 3, 738)))
    for k, (sx, sy) in enumerate(((39, 17), (47, 16), (50, 24), (41, 26))):
        b.set(sx, sy, (210, 214, 206) if k % 2 else (156, 162, 158))  # glass left in the ring
    for k in range(9):
        sx = 30 + int(h32(k, 0, 735) * 26)
        b.set(min(55, sx), 29, (214, 218, 212) if k % 3 else (150, 160, 158))      # glass on the floor
    _line(b, 33, 27, 18, 29, (30, 30, 28), 1)                         # the cable, burnt through
    return b


def scorch():
    """C: 128 by 128, its middle under the post. Black in the middle (never opaque: the floor shows through), a broken
    edge, thin soot streaks out from the burst and spatters beyond it; ash paler in places."""
    c = Img(128, 128, (0, 0, 0, 0))
    rays = [(h32(k, 2, 742) * 2 * math.pi, 0.08 + 0.26 * h32(k, 3, 742), 150 + 900 * h32(k, 4, 742)) for k in range(29)]
    for y in range(128):
        for x in range(128):
            dx, dy = x + .5 - 64, y + .5 - 64
            d = math.hypot(dx, dy) / 64
            a = math.atan2(dy, dx)
            # the edge: a slow wander round the burst, a quick ragged one over it, the streaks out of it
            u = (a + math.pi) / (2 * math.pi)
            edge = 0.56 + 0.16 * _vn(u * 12, 0, 1, 746) + 0.08 * _vn(u * 48, 0, 1, 747)
            ray = max((max(0.0, math.cos(a - ra)) ** k) * rl for ra, rl, k in rays)
            edge = min(0.97, edge + ray)
            tex = _vn(x, y, 6, 743)
            if d < edge:
                t = d / edge
                alpha = 236 - 90 * t ** 1.5 - 50 * tex
                col = mix(SOOT, CHAR, tex)
                ash = _vn(x, y, 9, 744)
                if 0.3 < t < 0.85 and ash > 0.68:
                    col = mix(col, (96, 92, 86), (ash - 0.68) * 2.5)          # pale ash
                    alpha -= 40 * (ash - 0.68) * 3
                if t > 0.8:
                    alpha *= 1 - (t - 0.8) / 0.2 * 0.55
            elif d < edge + 0.12 and _vn(x, y, 2.2, 745) > 0.74:
                col, alpha = SOOT, 170 * (1 - (d - edge) / 0.12)            # spatter past the edge
            else:
                continue
            c.set(x, y, col + (max(0, min(255, int(alpha))),))
    return c


def soot():
    """D: 192 by 256, its foot in the middle of the bottom row: the soot a burst's fire threw up a wall. Black and
    dense at the foot, broken and ragged at its sides, climbing in tongues of uneven height and streaks, thinning
    as it climbs; never a clean shape: no straight edge, no even fill (not a doorway, not a triangle)."""
    W, H = 192, 256
    s = Img(W, H, (0, 0, 0, 0))
    for y in range(H):
        h = (H - 1 - y) / (H - 1)                                    # 0 at the foot, 1 at the top
        for x in range(W):
            u = (x + .5 - W / 2) / (W / 2)                           # -1 .. 1 across
            # how high the soot climbs over this column: tongues of uneven height, a slow wander and a quick one
            reach = 0.42 + 0.38 * _vn(x, 0, 23, 771) + 0.22 * _vn(x, 0, 7, 772) - 0.38 * abs(u) ** 1.6
            # how wide it is at this height: wide at the foot, wider over it, then in to the tongues
            half = 0.62 + 0.3 * math.sin(min(1, h / 0.55) * math.pi / 2) - 0.2 * max(0, h - 0.55) / 0.45
            half += (_vn(x * 0.2, y, 9, 773) - 0.5) * 0.28                 # (a ragged side)
            if abs(u) > half or h > reach:
                # spatter beyond the edge, at the foot and the sides
                if h < 0.35 and _vn(x, y, 2.2, 774) > 0.8 and abs(u) < half + 0.18:
                    s.set(x, y, SOOT + (int(150 * (1 - h / 0.35)),))
                continue
            k = h / max(0.05, reach)                                 # 0 at the foot .. 1 at this column's tip
            streak = 0.8 + 0.2 * _vn(x * 2.2, y * 0.18, 3, 775)          # streaks up the wall
            side = min(1, (half - abs(u)) / 0.22)                    # fading over the last of the width
            alpha = 255 * (1 - k ** 2.2) * streak * (0.55 + 0.45 * side)
            if h < 0.1:
                alpha = max(alpha, 250 * (1 - h / 0.1) * (0.7 + 0.3 * _vn(x, y, 3, 776)) * side)   # dense at the foot
            col = mix(SOOT, CHAR, _vn(x, y, 5, 753) * 0.6)
            s.set(x, y, col + (max(0, min(255, int(alpha))),))
    return s


def drip():
    """E: 144 by 64, its top's middle at the top edge of a casing's face toward the gantry: the burn spilled over
    the edge, a dark ragged lip along it and soot runs down the metal from it, of uneven lengths, thinning as they
    run; its two ends broken."""
    W, H = 144, 64
    e = Img(W, H, (0, 0, 0, 0))
    runs = [(int(h32(k, 0, 781) * W), 1.2 + 3.2 * h32(k, 1, 781), 18 + 46 * h32(k, 2, 781)) for k in range(26)]
    for y in range(H):
        for x in range(W):
            u = abs(x + .5 - W / 2) / (W / 2)                        # 0 middle .. 1 the ends
            end = max(0.0, 1 - max(0.0, u - 0.62) / 0.38 - (_vn(x, y, 6, 782) - 0.5) * 0.5)
            lip = 10 + 9 * _vn(x, 0, 9, 783) + 4 * _vn(x, 0, 3, 784) - 8 * u
            a = 0.0
            if y < lip:
                a = 245 * (1 - (y / max(1, lip)) ** 3)
            for rx, rw, rl in runs:
                if abs(x + .5 - rx) <= rw / 2 and y < rl * (1 - 0.5 * u):
                    a = max(a, 210 * (1 - y / rl) ** 0.8)
            a *= end * (0.75 + 0.25 * _vn(x, y, 3, 785))
            if a <= 0:
                continue
            e.set(x, y, mix(SOOT, CHAR, _vn(x, y, 5, 786) * 0.5) + (max(0, min(255, int(a))),))
    return e


def make(out):
    out["sprites/AJ3QA0.png"] = lamp_whole().png(grab=(16, 58))
    out["sprites/AJ3QB0.png"] = lamp_wreck().png(grab=(28, 30))
    out["sprites/AJ3QC0.png"] = scorch().png(grab=(64, 64))
    out["sprites/AJ3QD0.png"] = soot().png(grab=(96, 256))
    out["sprites/AJ3QE0.png"] = drip().png(grab=(72, 64))


if __name__ == "__main__":
    import sys
    o = {}
    make(o)
    for k, v in o.items():
        with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
            f.write(v)
