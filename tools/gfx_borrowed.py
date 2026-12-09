"""MAP34 "Borrowed Time"'s own pictures (tools/map_borrowed.py; PLAN.md, "MAP34 "Borrowed Time": the second
version"). Rooms 2 and 3 are one hall at two ages: THEN MAP11's look 2 (Thaw, new), NOW look 3 (Post Box, forty
years on), as the then and now maps wear them (tools/ajarthen.py). What those looks have not got:

  AJ34RU, AJ34RUN    the lever NOW on the lab wall of look 3, seized with rust: up (as the past left it in
                     setting 0) and down (any other); gfx.lever's switch, its lamp dead, the plate and the arm
                     rusted over (not a switch: then.zs, AjarThenSeized, draws the one the cause asks for)
  AJ34N<d><look>     the bay number d (1 to 3) painted on the lab wall by a bridge, 64 wide, laid from the
                     ceiling: THEN fresh (look 2's plate, blue on white, large), NOW faded and flaking (look 3)
  AJ34BR3 (flat)     a bridge's deck NOW: look 3's tread plate, rusted
  AJ34BS3            a bridge's side NOW: steel gone to rust, 64 by 64
  AJ34ST3 (flat)     the lab floor NOW (look 3's lino) stained and cracked

The third version (2026-12-09; the fight is gone, and its pictures with it):
  AJKWA0 (sprite)    the plate TEST WING. NO ARMS PAST THIS DOOR. over the hatch behind the start (map34.zs,
                     Map34ArmsPlate): brass, as the rig's plate TEST RIG. CREW OF FOUR (gfx_rig.plate)
"""
import random

from gfx import DIGITS, Img, lever, shade, unpng
from gfx_cinema import blot
from gfx_institute import floors, on_wall, plate, tops

RUST, RUST_D, RUST_L = (124, 70, 38), (70, 40, 24), (160, 96, 54)


def _rusted(im, x1, y1, x2, y2, seed, amount=0.6):
    """Rust over the box: blots and a speckle, heavier at the foot."""
    rnd = random.Random(seed)
    for _ in range(int((x2 - x1) * (y2 - y1) / 40 * amount)):
        x, y = rnd.randint(x1, x2 - 1), rnd.randint(y1, y2 - 1)
        p = im.px[y * im.w + x]
        if len(p) > 3 and not p[3]:
            continue
        c = rnd.choice((RUST, RUST_D, RUST_L))
        im.set(x, y, shade(c, rnd.uniform(0.75, 1.1)))
    for _ in range(3):
        blot(im, rnd.randint(x1, x2), rnd.randint(y1, y2), rnd.randint(3, 6), RUST_D, 0.5)


def seized(wall, down):
    """gfx.lever's switch on `wall`, NOW: seized with rust, its lamp dead; the arm `down` or up."""
    im = lever(wall, down, 256)
    cy = 256 - 52
    _rusted(im, 18, cy - 26, 46, cy + 24, 3401 + down, 0.9)
    im.disc(32, cy - 18, 3, (46, 30, 24))                            # the lamp, dead and dirty
    im.disc(32, cy - 18, 1, (70, 52, 40))
    y1, y2 = (cy + 3, cy + 15) if down else (cy - 9, cy + 3)
    im.rect(31, y1, 33, y2, shade(RUST, 0.9))                        # the arm, rusted in place
    gy = cy + 15 if down else cy - 9
    im.rect(27, gy - 3, 37, gy + 3, (110, 52, 40))                   # the grip, its paint gone dull
    im.rect(27, gy - 3, 37, gy - 2, (130, 70, 52))
    rnd = random.Random(3403 + down)
    for k in range(5):                                               # rust run down the wall under the plate
        x = 22 + k * 5 + rnd.randint(-1, 1)
        for y in range(cy + 24, cy + 24 + rnd.randint(8, 30)):
            im.set(x, y, shade(RUST, rnd.uniform(0.55, 0.9)))
    return im


def bay(n, look):
    """The bay number n painted on the lab wall of `look` (2 THEN, 3 NOW), its top 60 under the ceiling."""
    im = on_wall(look, "LA", 64)
    plate(im, str(n), 32, 60, look, 6)
    if look == 3:                                                    # forty years on: faded, flaking
        rnd = random.Random(3410 + n)
        for y in range(58, 104):
            for x in range(10, 54):
                p = im.px[y * 64 + x]
                g = sum(p[:3]) / 3
                im.set(x, y, tuple(int(c + (g - c) * 0.45) for c in p[:3]))        # the colour gone grey
        for _ in range(9):                                           # flakes off, the wall under them
            blot(im, rnd.randint(12, 52), rnd.randint(60, 100), rnd.randint(2, 5), (150, 140, 118), 0.7)
        _rusted(im, 14, 96, 50, 104, 3415 + n, 0.3)
    return im


GLYPHS = dict(DIGITS, W=("10001", "10001", "10101", "11011", "10001"),      # (gfx's font has no W nor a stop)
              **{".": ("00000", "00000", "00000", "00000", "00100")})


def write(im, s, x, y, c, sc=1):
    """gfx.text, with the W it lacks."""
    for n, ch in enumerate(s):
        for j, row in enumerate(GLYPHS[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    x0, y0 = x + n * 6 * sc + i * sc, y + j * sc
                    im.rect(x0, y0, x0 + sc, y0 + sc, c)


def width(s, sc=1):
    return len(s) * 6 * sc - sc


def arms_plate():
    """AJKWA0: the plate TEST WING. NO ARMS PAST THIS DOOR. over the hatch behind the start (map34.zs,
    Map34ArmsPlate), brass as the rig's (gfx_rig.plate), the letters 10 high."""
    lines = ("TEST WING.", "NO ARMS PAST THIS DOOR.")
    w = max(width(s, 2) for s in lines) + 24
    im = Img(w, 44, (196, 168, 92))
    im.frame(0, 0, w, 44, (120, 96, 40), 2)
    for s, y in zip(lines, (7, 25)):
        write(im, s, (w - width(s, 2)) // 2, y, (40, 32, 20), 2)
    return im


def make(out):
    pl = arms_plate()
    out["sprites/AJKWA0.png"] = pl.png(grab=(pl.w // 2, pl.h))
    wall3 = unpng(out["textures/AJILA3.png"])
    out["textures/AJ34RU.png"] = seized(wall3, False).png()
    out["textures/AJ34RUN.png"] = seized(wall3, True).png()
    for n in (1, 2, 3):
        for look in (2, 3):
            out[f"textures/AJ34N{n}{look}.png"] = bay(n, look).png()
    deck = tops(3)["PT"]                                             # the tread plate, rusted
    rnd = random.Random(3420)
    for _ in range(14):
        blot(deck, rnd.randrange(64), rnd.randrange(64), rnd.randint(4, 10), RUST, 0.55, wrap=True)
    _rusted(deck, 0, 0, 64, 64, 3421, 0.5)
    out["flats/AJ34BR3.png"] = deck.png()
    side = Img(64, 64, (84, 70, 58))
    side.noise(12, 3422)
    side.rect(0, 0, 64, 3, (110, 96, 84))
    _rusted(side, 0, 0, 64, 64, 3423, 1.2)
    out["textures/AJ34BS3.png"] = side.png()
    lab = floors(3)["FA"]                                            # the lab's lino, stained and cracked
    rnd = random.Random(3430)
    for _ in range(4):
        blot(lab, rnd.randrange(64), rnd.randrange(64), rnd.randint(8, 16), (70, 62, 44), 0.4, wrap=True)
    for _ in range(3):
        x, y = rnd.randrange(64), rnd.randrange(64)
        for _k in range(rnd.randrange(16, 40)):
            lab.set(x % 64, y % 64, (44, 40, 32))
            x += rnd.choice((-1, 0, 1, 1))
            y += rnd.choice((0, 1, 1))
    out["flats/AJ34ST3.png"] = lab.png()
