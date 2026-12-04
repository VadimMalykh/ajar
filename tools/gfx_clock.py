"""The hands of a clock (PLAN.md, "Every stopped clock at 11:45 (built 2026-12-04)"). Forty years ago EXPERIMENT 1 ran
"at a quarter to" and took the power station's whole output, and every clock of the town and the institute stopped at
that minute: a clock stopped NOW or AFTER shows STOPPED, 11:45 (the minute hand on the 9, the hour hand just short of
12). A clock that goes THEN shows GOING, 11:40 (the minute hand on the 8), five minutes before; MAP25's THEN clocks
click to STOPPED at the machine's first start (ledger25.zs). Left alone, on purpose: the carried clocked door's faces
(gfx_clockdoor.hands, ten past ten), MAP31's poster clock, the small clock signs of gfx_time.py after time_door().

hands() draws the two hands on an Img (y down), hands_up() on a canvas whose z goes up (gfx_highwater's: .at(x, z, c));
face() is a whole wall clock on an Img, in the colours its painter gives (the new stopped clocks of MAP02, MAP05,
MAP08, MAP09 and MAP10's stop)."""
import math
import random

STOPPED = (11, 45)
GOING = (11, 40)


def angles(hm):
    """(hour hand, minute hand), radians clockwise from twelve."""
    h, m = hm
    return (h % 12 + m / 60) / 12 * 2 * math.pi, m / 60 * 2 * math.pi


def _r(v):
    return int(math.floor(v + 0.5))


def _hand(put, cx, cy, a, ln, up, width):
    n = max(2, int(ln * 3))
    s = 1 if up else -1
    for i in range(n + 1):
        r = ln * i / n
        x, y = cx + r * math.sin(a), cy + s * r * math.cos(a)
        for dx in range(width):
            for dy in range(width):
                put(_r(x - (width - 1) / 2 + dx), _r(y - (width - 1) / 2 + dy))


def hands(im, cx, cy, hm, hour, minute, c, width=1, hour_width=None):
    """The two hands on an Img from (cx, cy): the hour hand `hour` long, the minute hand `minute` (the longer)."""
    assert minute > hour, (hour, minute)
    ah, am = angles(hm)
    _hand(lambda x, y: im.set(x, y, c), cx, cy, ah, hour, False, hour_width or width)
    _hand(lambda x, y: im.set(x, y, c), cx, cy, am, minute, False, width)


def hands_up(w, cx, cz, hm, hour, minute, c, width=1, hour_width=None):
    """The same on a canvas whose z goes up (w.at(x, z, c))."""
    assert minute > hour, (hour, minute)
    ah, am = angles(hm)
    _hand(lambda x, z: w.at(x, z, c), cx, cz, ah, hour, True, hour_width or width)
    _hand(lambda x, z: w.at(x, z, c), cx, cz, am, minute, True, width)


def _mix(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))


def face(im, cx, cy, r, rim, dial, ink, hm=STOPPED, rim_w=2, bezel=None, shadow=None, marks="bars", aged=0.0,
         seed=1, crack=False, boss=None):
    """A round wall clock on an Img, its middle at (cx, cy), the dial r across the middle: a rim `rim_w` wide (an inner
    `bezel` ring if given), a shadow on the wall under it, twelve hour marks (the quarters longer: "bars"; "dots"
    small round ones), the hands at hm (hour 0.55 r, minute 0.85 r, two wide from r 14). `aged` 0..1: forty years on,
    the dial yellowed, the rim dulled and spotted, dust; `crack`: its glass cracked across."""
    rnd = random.Random(seed)
    if aged:
        dial = _mix(dial, (196, 172, 116), 0.45 * aged)
        rim = _mix(rim, (96, 84, 66), 0.35 * aged)
        ink = _mix(ink, (90, 74, 52), 0.3 * aged)
    if shadow:
        im.disc(cx + 1, cy + 2, r + rim_w, shadow)
    im.disc(cx, cy, r + rim_w, rim)
    for k in range(int(2 * math.pi * (r + rim_w))):                 # the rim's light from above, its dark below
        a = k / (r + rim_w)
        for d in range(rim_w):
            x, y = _r(cx + (r + d + 0.5) * math.sin(a)), _r(cy - (r + d + 0.5) * math.cos(a))
            lit = 1.18 if math.cos(a) > 0.5 else 0.78 if math.cos(a) < -0.5 else 1.0
            im.set(x, y, tuple(min(255, int(v * lit)) for v in rim))
    if bezel:
        im.disc(cx, cy, r, bezel)
        im.disc(cx, cy, r - 1, dial)
    else:
        im.disc(cx, cy, r, dial)
    for k in range(12):
        a = k * math.pi / 6
        if marks == "dots":
            rr = r - 2.5
            im.disc(_r(cx + rr * math.sin(a)), _r(cy - rr * math.cos(a)), 1.2 if k % 3 == 0 else 0.6, ink)
            continue
        ln = max(2, r // 5) if k % 3 == 0 else max(1, r // 9)
        for j in range(ln):
            rr = r - 1.5 - j
            im.set(_r(cx + rr * math.sin(a)), _r(cy - rr * math.cos(a)), ink)
            if k % 3 == 0 and r >= 14:                              # the quarters two wide
                im.set(_r(cx + rr * math.sin(a) + math.cos(a) * 0.9), _r(cy - rr * math.cos(a) + math.sin(a) * 0.9), ink)
    w = 2 if r >= 14 else 1
    hands(im, cx, cy, hm, r * 0.55, r * 0.85, ink, width=w)
    im.disc(cx, cy, 1.5 if r >= 14 else 1, boss or ink)
    if aged:                                                         # dust and spots on dial and rim
        for _ in range(int(r * r * 0.25 * aged)):
            a, d = rnd.uniform(0, 2 * math.pi), rnd.uniform(0, r + rim_w)
            x, y = _r(cx + d * math.sin(a)), _r(cy - d * math.cos(a))
            if 0 <= x < im.w and 0 <= y < im.h:
                p = im.px[y * im.w + x]
                im.set(x, y, _mix(p, (120, 104, 80) if d < r else (70, 56, 40), rnd.uniform(0.15, 0.45)))
    if crack:                                                        # the glass cracked from a point off the middle
        a0 = rnd.uniform(0, 2 * math.pi)
        ox, oy = cx + r * 0.35 * math.sin(a0), cy - r * 0.35 * math.cos(a0)
        for k in range(3):
            b = a0 + k * 2.1 + rnd.uniform(-0.4, 0.4)
            n = int(r * 2)
            for i in range(n):
                t = i / n * r * 1.4
                x, y = _r(ox + t * math.sin(b)), _r(oy - t * math.cos(b))
                if (x - cx) ** 2 + (y - cy) ** 2 >= (r - 0.5) ** 2:
                    break
                p = im.px[y * im.w + x]
                im.set(x, y, _mix(p, (236, 236, 228), 0.55))
