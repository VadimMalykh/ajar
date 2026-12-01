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

The fight at the end (PLAN.md, "MAP34 "Borrowed Time": the sixth room and the fight"), on the lab wall:
  AJ34RB<l><k>       a fire door's release button under its card, as MAP25's (gfx_opendoor.notice), laid from 0
                     in its 64: l D dead (look 3, NOW), O lit green and S red (look 2, THEN); k 3 on a wall 192
                     high, 4 on one 256 high
  AJ34CBL            THEN, beside the west wing's door to the breach room (fd4): the cables that hold it open,
                     three of them up the lab wall of look 2 (192 high) from the floor and over into the doorway
"""
import random

from gfx import Img, lever, shade, unpng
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


def cables(h=192):
    """AJ34CBL: three cables (black, red, yellow) up look 2's lab wall from the floor, each turning at its own
    height into the doorway on the picture's left; clipped to the wall every 40."""
    im = on_wall(2, "LA", 64)
    for k, c in enumerate(((34, 34, 38), (156, 34, 28), (196, 156, 44))):
        x, top = 44 + k * 6, 56 + k * 10
        im.rect(x + 1, top + 1, x + 6, h, (60, 56, 50))                   # its shadow on the wall
        im.rect(0, top + 5, x + 1, top + 6, (60, 56, 50))
        im.rect(x, top, x + 5, h, c)
        im.rect(0, top, x + 5, top + 5, c)
        im.rect(x + 1, top, x + 2, h, shade(c, 1.5))                       # the light along it
        im.rect(0, top + 1, x + 1, top + 2, shade(c, 1.5))
    for y in range(76, h - 8, 40):                                          # the clips
        im.rect(42, y, 64, y + 3, (150, 150, 156))
    return im


def make(out):
    import gfx_opendoor
    for h, k in ((192, 3), (256, 4)):                                       # the fight's release buttons
        for lamp, look, c in (("dead", 3, "D"), ("open", 2, "O"), ("shut", 2, "S")):
            out[f"textures/AJ34RB{c}{k}.png"] = gfx_opendoor.notice(look, "LA", 0, None, h, lamp, 48).png()
    out["textures/AJ34CBL.png"] = cables().png()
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
