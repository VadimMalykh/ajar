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

The fight at the end (PLAN.md, "MAP34 "Borrowed Time": the sixth room and the fight" and "MAP34: the fight, the
second version: a horde in the hub"), on the lab wall:
  AJ34F<n><l><k>     fire door n's (1, 2, 3, 5) release button under its card, as MAP25's (gfx_opendoor.button),
                     laid from 0 in its 64; the card says FIRE DOOR, the door's number large, KEEP SHUT (since
                     2026-12-02: the numbers of the fire plan): l D dead (look 3, NOW), O lit green and S red
                     (look 2, THEN); k 3 on a wall 192 high, 4 on one 256 high
  AJ34CBL            THEN, beside the west wing's door to the breach room (fd4): the cables that hold it open,
                     three of them up the lab wall of look 2 (192 high) from the floor and over into the doorway
  AJ34FP<look>       the fire plan in A beside the clocked doorway (2026-12-02), 128 wide on the lab wall (192
                     high, laid from the ceiling): the wing from above, turned to the reader (ahead, east, is up:
                     north to the left), YOU ARE HERE at the doorway, the hub, the east and the west room, the long
                     hall and its exit, the five fire doors with their numbers. THEN fresh (look 2), NOW faded (3)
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


GLYPHS = dict(DIGITS, W=("10001", "10001", "10101", "11011", "10001"))     # (gfx's font has no W)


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


def _faded(im, x1, y1, x2, y2, seed, amount=0.45):
    """Forty years on: the colours in the box gone towards a yellowed grey, flakes off, a stain or two."""
    rnd = random.Random(seed)
    for y in range(y1, y2):
        for x in range(x1, x2):
            p = im.px[y * im.w + x]
            g = sum(p[:3]) / 3
            im.set(x, y, (int(p[0] + (g + 8 - p[0]) * amount), int(p[1] + (g + 2 - p[1]) * amount),
                          int(p[2] + (g - 22 - p[2]) * amount)))
    for _ in range((x2 - x1) * (y2 - y1) // 700):
        blot(im, rnd.randint(x1, x2 - 1), rnd.randint(y1, y2 - 1), rnd.randint(2, 4), (150, 140, 118), 0.5)
    for _ in range(2):
        blot(im, rnd.randint(x1, x2 - 1), rnd.randint(y1, y2 - 1), rnd.randint(6, 10), (120, 98, 60), 0.25)


def release_card(n, look, h, lamp):
    """Fire door n's card and its release button under it (gfx_opendoor.notice's, the door's number large)."""
    import gfx_opendoor
    im = on_wall(look, "LA", 64)
    red, card = (186, 40, 32), (240, 238, 228) if look == 2 else (222, 218, 200)
    by = h - 48 - 16                                                 # the box's top row (laid from the ceiling)
    ch = 46
    x1, x2 = 3, 61
    y1 = max(4, min(72, by - 6 - ch))
    gfx_opendoor.button(im, by, lamp, look)
    y2 = y1 + ch
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (40, 40, 40))
    im.rect(x1, y1, x2, y2, card)
    im.frame(x1, y1, x2, y2, red, 1)
    write(im, "FIRE DOOR", 32 - width("FIRE DOOR") // 2, y1 + 5, red)
    write(im, str(n), 32 - width(str(n), 3) // 2, y1 + 14, red, 3)
    write(im, "KEEP SHUT", 32 - width("KEEP SHUT") // 2, y1 + 35, red)
    im.disc(32, y1 - 0.5, 1.5, (80, 80, 84))
    if look == 3:
        _faded(im, x1, y1, x2 + 1, y2 + 1, 3440 + n, 0.25)
    return im


# The fire plan: the wing (tools/map_borrowed.py: x 4752..6704, y 4224..6128) turned to the reader, who stands in A
# facing east at its east wall: east is up, north to the left; a pixel is 16 units
PLAN_S = 16
PLAN_X, PLAN_Y = 6704, 6128                       # the plan's top (east) and left (north) edges
PLAN_ROOMS = {"A": (5280, 5728, 5792, 6128), "H": (5280, 4752, 6304, 5712), "E": (6320, 4752, 6704, 5136),
              "W": (4752, 4752, 5264, 5712), "N": (4752, 4224, 6704, 4736)}
# each fire door's middle; "y" a door in a wall along x (on the plan: up and down); where its number stands from it
PLAN_DOORS = {1: (5824, 4744, "y", (11, 0)), 2: (6528, 4744, "y", (11, 0)), 3: (6312, 4928, "x", (0, 11)),
              4: (4992, 4744, "y", (11, 0)), 5: (5272, 5248, "x", (0, -11))}
PLAN_YOU = (5792, 5920)                           # the clocked doorway
PLAN_EXIT = (5760, 4224)                          # the exit, in the long hall's south wall
PLAN_NAMES = (("HUB", (5880, 5240), 2), ("EAST", (6600, 4944), 1), ("WEST", (5010, 5232), 1),
              ("ROOM", (4890, 5232), 1), ("LONG", (5600, 4480), 1), ("HALL", (5488, 4480), 1))


def plan(look):
    """AJ34FP<look>: the fire plan, 128 wide, laid from the ceiling of a wall 192 high."""
    im = on_wall(look, "LA", 128)
    paper, ink, red = (242, 240, 230), (34, 46, 96), (190, 30, 26)
    fill, you_fill, green = (206, 218, 232), (248, 206, 192), (40, 150, 60)
    X0, Y0 = 4, 50                                 # the plan's top left on the picture
    cx1, cy1, cx2, cy2 = 1, 32, 127, 182           # the card: 10 to 160 over the floor, its middle near the eye

    def P(x, y):
        return (X0 + (PLAN_Y - y) / PLAN_S, Y0 + (PLAN_X - x) / PLAN_S)

    im.rect(cx1 + 1, cy1 + 1, cx2 + 1, cy2 + 1, (40, 40, 40))       # its shadow on the wall
    im.rect(cx1, cy1, cx2, cy2, paper)
    im.frame(cx1, cy1, cx2, cy2, red, 1)
    write(im, "FIRE PLAN", 64 - width("FIRE PLAN") // 2, cy1 + 5, red)
    for name, (x1, y1, x2, y2) in PLAN_ROOMS.items():
        u1, v1 = (int(round(c)) for c in P(x2, y2))
        u2, v2 = (int(round(c)) for c in P(x1, y1))
        im.rect(u1, v1, u2, v2, you_fill if name == "A" else fill)
        im.frame(u1, v1, u2 + 1, v2 + 1, ink, 1)
    u, v = (int(round(c)) for c in P(*PLAN_EXIT))                   # the exit: a green mark in the wall
    im.rect(u - 1, v - 4, u + 3, v + 4, green)
    for n, (x, y, axis, (du, dv)) in PLAN_DOORS.items():           # the fire doors: a red bar, the number by it
        u, v = (int(c) for c in P(x, y))
        if axis == "y":
            im.rect(u - 1, v - 4, u + 2, v + 4, red)
        else:
            im.rect(u - 4, v - 1, u + 4, v + 2, red)
        cu, cv = u + du, v + dv
        im.disc(cu, cv, 7.5, red)
        im.disc(cu, cv, 6, paper)
        write(im, str(n), cu - 2, cv - 4, red, 2)
    for s, (x, y), sc in PLAN_NAMES:
        u, v = P(x, y)
        write(im, s, int(u) - width(s, sc) // 2, int(v) - 5 * sc // 2, ink, sc)
    u, v = (int(round(c)) for c in P(*PLAN_YOU))                   # you are here: a red dot at the doorway
    im.disc(u, v, 3.2, red)
    im.rect(u, v - 7, u + 1, v - 3, red)
    for k, s in enumerate(("YOU", "ARE", "HERE")):
        write(im, s, u - width(s) // 2, v - 29 + 7 * k, red)
    im.disc(64, cy1 - 0.5, 1.5, (80, 80, 84))                     # the pin
    if look == 3:
        _faded(im, cx1, cy1, cx2 + 1, cy2 + 1, 3450)
        _rusted(im, cx1 + 1, cy2 - 3, cx2 - 1, cy2 + 1, 3451, 0.4)
    return im


def make(out):
    for h, k in ((192, 3), (256, 4)):                                       # the fight's release buttons
        for lamp, look, c in (("dead", 3, "D"), ("open", 2, "O"), ("shut", 2, "S")):
            for n in (1, 2, 3, 5):
                out[f"textures/AJ34F{n}{c}{k}.png"] = release_card(n, look, h, lamp).png()
    for look in (2, 3):
        out[f"textures/AJ34FP{look}.png"] = plan(look).png()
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
