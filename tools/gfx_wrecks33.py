"""MAP33's wrecks and scorched walls: the pictures of what a bursting post's death leaves in the turbine hall R
(src/zscript/third.zs: AjarThirdLamp, AjarThirdScorch, AjarThirdSoot; PLAN.md, "MAP33: the wrecks and the scorched
walls (built 2026-12-10)"). In the power station's way (tools/gfx_detail33.py's sprites): plant paint and steel, a
warm lamp. Always in the package (not the detail's): they go with the bodies, in every look.

Sprite AJ3Q:
  A  a work floodlight on a tripod, standing, lit (56 high; a sprite that turns to the eye)
  B  the same fallen and burnt, lying flat (+FLATSPRITE, 64 long): the tripod bent, the lamp burst and black
  C  a scorch on the floor (+FLATSPRITE, Translucent): soot black, a broken edge, streaks out from the burst;
     128 across, scaled to its post by third.zs
  D  soot on a wall (+WALLSPRITE, Translucent): a fan 96 wide and 128 high rising from the floor, darkest at the
     bottom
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
    """B: 64 by 28, seen from above: its foot (the tripod) at the left end, the lamp at the right, flung there and
    burst. No soot of its own (the scorch under it is the post's)."""
    b = Img(64, 28, (0, 0, 0, 0))
    leg, leg2 = shade(STEEL, 0.62), shade(STEEL, 0.5)
    # the legs: splayed, one bent back on itself, one snapped short; their rubber feet
    _line(b, 16, 14, 3, 3, leg, 2)
    _line(b, 16, 14, 6, 25, leg2, 2)
    _line(b, 6, 25, 12, 26, leg2, 2)                                  # (bent)
    _line(b, 16, 14, 9, 16, leg, 2)                                   # (snapped short)
    for fx, fy in ((3, 3), (12, 26)):
        b.rect(fx - 1, fy - 1, fx + 2, fy + 2, (36, 36, 34, 255))
    b.rect(13, 11, 19, 18, (58, 58, 54, 255))                         # the collar
    # the pole, bent near its top; the yoke twisted
    _line(b, 18, 14, 34, 12, shade(STEEL, 0.72), 2.6)
    _line(b, 34, 12, 40, 16, shade(STEEL, 0.6), 2.6)
    _line(b, 38, 6, 42, 24, shade(STEEL_D, 0.8), 2)
    # the housing on its side: the plant's paint blistered and burnt black along its back, the ribs bare steel
    for y in range(5, 25):
        for x in range(41, 59):
            burnt = _vn(x, y, 5, 761) * 0.7 + (59 - x) / 18 * 0.4
            col = mix(shade(PAINT, 0.8), (30, 28, 24), min(1, burnt))
            b.set(x, y, col)
    for y in range(5, 25, 3):
        b.rect(41, y, 45, y + 1, shade(STEEL, 0.55) + (255,))           # cooling ribs
    b.frame(41, 5, 59, 25, (34, 32, 28), 1)
    # the lens's end: its rim bent, the glass gone, dark inside; shards on the floor beyond
    for y in range(7, 23):
        for x in range(55, 63):
            d = ((x - 58.5) / 4) ** 2 + ((y - 15) / 8) ** 2
            if d <= 1:
                b.set(x, y, (150, 146, 136) if d > 0.6 else (20, 20, 20))
    for k in range(16):
        sx = 48 + int(h32(k, 0, 735) * 16)
        sy = 1 + int(h32(k, 1, 735) * 26)
        if not (41 <= sx < 63 and 5 <= sy < 25):
            b.set(sx, sy, (214, 218, 212) if k % 3 else (150, 160, 158))         # glass
    _line(b, 41, 19, 28, 24, (30, 30, 28), 1)                         # the cable, burnt through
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
    """D: 96 by 128, its foot in the middle of the bottom row: soot that rose from a fire on the floor, a tongue
    narrow and black at the floor, widening and fading as it climbs, ragged at its sides; a smear along the foot."""
    s = Img(96, 128, (0, 0, 0, 0))
    for y in range(128):
        h = (127 - y) / 127                                          # 0 at the floor, 1 at the top
        lean = (_vn(0, y, 30, 754) - 0.5) * 14 * h
        half = 12 + 34 * h ** 0.75 + (_vn(0, y, 11, 755) - 0.5) * 12 * (0.3 + h)
        if h < 0.06:
            half = max(half, 40 * (1 - h / 0.06) + half * h / 0.06)      # (the smear along the foot)
        for x in range(96):
            u = (x + .5 - 48 - lean) / half
            if abs(u) >= 1:
                continue
            fall = (1 - u * u) ** 1.4
            plume = 0.75 + 0.25 * _vn(x * 1.6, y * 0.35, 4, 756)           # streaks up the wall
            alpha = 240 * (1 - h) ** 1.25 * fall * plume
            col = mix(SOOT, CHAR, _vn(x, y, 5, 753) * 0.7)
            s.set(x, y, col + (max(0, min(255, int(alpha))),))
    return s


def make(out):
    out["sprites/AJ3QA0.png"] = lamp_whole().png(grab=(16, 58))
    out["sprites/AJ3QB0.png"] = lamp_wreck().png(grab=(32, 14))
    out["sprites/AJ3QC0.png"] = scorch().png(grab=(64, 64))
    out["sprites/AJ3QD0.png"] = soot().png(grab=(48, 128))


if __name__ == "__main__":
    import sys
    o = {}
    make(o)
    for k, v in o.items():
        with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
            f.write(v)
