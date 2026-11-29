"""MAP25 "Open Door Policy": its notices (tools/map_opendoor.py hangs them). Beside every fire door, on each face, a
card on the wall: FIRE DOOR / KEEP SHUT, with the name of what lies beyond where the door leads off the corridor
(as MAP24's notice, gfx_lefthanging: a card pinned to the wall of the look and part it hangs on, the wall laid from
where the piece starts in its 64). NOW in look 3, THEN in look 2; NOW taken, the card goes with the wall (the
region's look names Doom's wall for it). Since 2026-11-29 under each card the door's release button (button(): a red
box at hand height, FIRE DOOR / RELEASE, a lamp and a push), three pictures a piece: THEN lit green (open) and red
(shut), the leak swapping them by the door's setting (leak.zs Lamps); NOW dead, the box dulled. D9's card (held
open by the cables) has none. DN's face in the night room is on that room's wall (night_wall, AJXW2's own picture).

And the court's (map_opendoor.court; never anyone's but the institute's): its paving (AJ5CF2 THEN, AJ5CF3 NOW) and
the brick of the blocks round it (AJ5CW2, AJ5CW3, 64 by 128). THEN a fine day: pale slabs swept, clean brick with
white joints; NOW grey and cracked, moss in the joints, the brick sooty and streaked under the windows.

The windows to the sky's glazing bars (map_opendoor.SKY_BARS, sky_bars), as tall as their opening.

The stairs' walls (map_opendoor.stair_wall, stair_wall): the wing's wall at the height of each step's wall, laid
from the ceiling, its foot at the step (MAP11's 256 ran on down a stair's 400 and began again mid-wall).

The duct's own (map_opendoor.Level.duct, which wears MAP11's pump room): its stairwells' wall, 256 high (DUCT_TALL,
duct_tall), and NOW a dead lamp (DUCT_DEAD, duct_dead_lamp). The pipes' paint is the look's (tools/gfx_look25.py)."""
import random
import gfx_institute as GI
from gfx import Img, shade
from gfx_lefthanging import words


def night_wall():
    """The night room's wall, AJXW2, as tools/gfx.py draws it (the same seeds: the same picture), for DN's button."""
    INK, BRASSY = (20, 22, 36), (204, 170, 92)
    night = Img(64, 160, INK)
    night.noise(3, 62)
    rnd = random.Random(62)
    for _ in range(14):
        x, y, big = rnd.randrange(4, 60), rnd.randrange(6, 146), rnd.random() < 0.3
        night.set(x, y, (255, 226, 140))
        if big:
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                night.set(x + dx, y + dy, BRASSY)
    night.rect(0, 150, 64, 152, BRASSY)
    night.rect(0, 152, 64, 160, (8, 8, 14))
    return night


def notice(look, part, shift, label, h=192, lamp=None, z=48):
    """The card beside a fire door (map_opendoor.notice_name), on a wall `h` high laid from its ceiling. With `lamp`
    (2026-11-29, PLAN.md "MAP25: fire doors that show they can be shut") the door's release button under it: a red
    box 56 by 32, its centre `z` over the floor, FIRE DOOR / RELEASE in white, a lamp (left) and a push (right) in
    black bezels; the lamp "open" lit green, "shut" red, "dead" dark (NOW: the box dulled with the years); the card
    goes up as far as the box needs (a low room: the duct's landings, the passage by DN)."""
    if part == "XW":
        im = Img(64, 160)
        im.px = [list(p) for p in night_wall().px]
    else:
        im = GI.on_wall(look, part, 64, shift)
    red, ink, card = (186, 40, 32), (40, 52, 96), (240, 238, 228) if look == 2 else (222, 218, 200)
    lines = ([(label, ink), ("-", red)] if label else []) + [("FIRE DOOR", red), ("KEEP SHUT", red)]
    ch = 8 + 10 * len(lines) - (3 if label else 0)
    x1, y1, x2 = 3, 72, 61
    if lamp:
        by = h - z - 16                          # the box's top row (the picture is laid from the ceiling)
        y1 = max(4, min(y1, by - 6 - ch))
        button(im, by, lamp, look)
    y2 = y1 + ch
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (40, 40, 40))
    im.rect(x1, y1, x2, y2, card)
    im.frame(x1, y1, x2, y2, red, 1)
    y = y1 + 5
    for s, c in lines:
        if s == "-":
            im.rect(12, y - 2, 52, y - 1, red)
            y += 3
            continue
        w = len(s) * 6 - 1
        words(im, s, 32 - w // 2, y, c)
        y += 10
    im.disc(32, y1 - 0.5, 1.5, (80, 80, 84))
    return im


LAMPS = {"open": ((70, 230, 96), (214, 255, 214)), "shut": ((240, 52, 36), (255, 196, 170)),
         "dead": ((58, 52, 48), (76, 70, 64))}     # a lamp's glass and its highlight


def button(im, by, lamp, look):
    """A fire door's release button on `im` (64 wide), the box's top at row `by` (notice)."""
    old = look == 3
    red = (150, 54, 44) if old else (196, 30, 26)
    edge, white = shade(red, 0.55), (214, 204, 186) if old else (250, 248, 240)
    x1, x2, y2 = 3, 61, by + 32
    im.rect(x1 + 1, by + 1, x2 + 1, y2 + 1, (36, 34, 34))        # its shadow on the wall
    im.rect(x1, by, x2, y2, red)
    im.frame(x1, by, x2, y2, edge, 1)
    words(im, "FIRE DOOR", 32 - 53 // 2, by + 4, white)
    words(im, "RELEASE", 32 - 41 // 2, by + 11, white)
    glass, hi = LAMPS[lamp]
    im.disc(19, by + 23, 6, (24, 24, 26))                         # the lamp in its bezel
    im.disc(19, by + 23, 4.5, glass)
    if lamp != "dead":
        im.disc(18, by + 22, 1.6, hi)
    im.disc(45, by + 23, 6, (24, 24, 26))                         # the push
    im.disc(45, by + 23, 4.5, (176, 170, 160) if old else (226, 222, 212))
    im.disc(44, by + 22, 2, (200, 194, 184) if old else (250, 250, 246))


def paving(now):
    """64 by 64: four slabs of 32, staggered by half a slab every other row."""
    rnd = random.Random(25 + now)
    base = (150, 148, 140) if now else (204, 200, 186)
    joint = (72, 82, 52) if now else (150, 146, 134)
    im = Img(64, 64, base)
    im.noise(7 if now else 4, 250 + now)
    for row in range(2):
        y0 = row * 32
        im.rect(0, y0, 64, y0 + 2, joint)
        for x in ((0, 32) if row == 0 else (16, 48)):
            im.rect(x, y0, x + 2, y0 + 32, joint)
        for k in range(2):                                           # each slab a little lighter or darker
            x0 = (k * 32 + (16 if row else 0)) % 64
            d = rnd.uniform(0.92, 1.06)
            for y in range(y0 + 2, y0 + 32):
                for x in range(x0 + 2, x0 + 32):
                    p = im.px[y * 64 + x % 64]
                    im.px[y * 64 + x % 64] = [max(0, min(255, int(v * d))) for v in p[:3]] + [255]
    if now:                                                          # cracks, moss, a weed or two
        for _ in range(5):
            x, y = rnd.randrange(64), rnd.randrange(64)
            for _ in range(rnd.randint(6, 14)):
                im.set(x % 64, y % 64, (88, 86, 80))
                x += rnd.choice((-1, 0, 1, 1))
                y += rnd.choice((-1, 1, 1))
        for _ in range(60):
            x, y = rnd.randrange(64), rnd.choice((0, 1, 32, 33))
            im.set(x, y, shade((70, 104, 48), rnd.uniform(0.8, 1.2)))
        for _ in range(4):
            x, y = rnd.randrange(64), rnd.choice((1, 33))
            for k in range(3):
                im.set(x + k - 1, y + 1 - abs(k - 1), (64, 120, 44))
    return im


def brick(now):
    """64 by 128: courses of 8 (brick 7, joint 1), bricks 16 long, stretcher bond."""
    rnd = random.Random(52 + now)
    red = (128, 82, 66) if now else (168, 92, 64)
    joint = (96, 92, 84) if now else (226, 220, 204)
    im = Img(64, 128, joint)
    for course in range(16):
        y0 = course * 8
        off = 8 if course % 2 else 0
        for k in range(5):
            x0 = k * 16 - off
            c = shade(red, rnd.uniform(0.86, 1.1))
            for y in range(y0, y0 + 7):
                for x in range(max(0, x0), min(64, x0 + 15)):
                    im.set(x, y, shade(c, rnd.uniform(0.95, 1.04)))
    if now:                                                          # soot and rain streaks
        for x in range(64):
            if rnd.random() < 0.35:
                top, d = rnd.randrange(128), rnd.uniform(0.6, 0.85)
                for y in range(top, min(128, top + rnd.randint(20, 70))):
                    p = im.px[y * 64 + x]
                    im.px[y * 64 + x] = [int(v * d) for v in p[:3]] + [255]
        im.noise(6, 77)
    return im


def duct_tall(look):
    """The duct's stairwells' wall (map_opendoor.DUCT_TALL), 256 high: MAP11's pump room wall (AJIPU<look>, 192) laid
    from the stairwell's ceiling as it is, its lower band going on down past row 164 (row r shows the wall's r - 64:
    the concrete's lines and ties and the tar's courses repeat every 32 and 64), so that the steps' walls, up to 240
    high, do not show it twice. MAP11's own wall is not changed."""
    from gfx import Img
    base = GI.wall(look, "PU")
    im = Img(64, 256)
    for r in range(256):
        src = r if r < 164 else r - 64
        im.px[r * 64:(r + 1) * 64] = [list(p) for p in base.px[src * 64:(src + 1) * 64]]
    return im


def duct_dead_lamp():
    """NOW, a dead lamp of the duct (map_opendoor.DUCT_DEAD): MAP11's pump room lamp (AJIKQ3), its glass dark."""
    im = GI.pump_lamp(3)
    glass, dark = [255, 232, 170, 255], (58, 54, 46)
    for i, p in enumerate(im.px):
        if p == glass:
            x, y = i % 64, i // 64
            im.px[i] = [v + (14 if (x + 2 * y) % 9 == 0 else 0) for v in dark] + [255]
    im.noise(3, 2531)
    return im


def sky_bars():
    """The glazing bars of the windows to the sky (map_opendoor.SKY_BARS), 64 by 128: as tall as the opening (SILL 32
    to HEAD 160), so that they fill it (ajarmap.window's AJWIN is 56 high, for an opening of 56: in MAP25's 128 it
    filled the lower part and left bare sky above). AJWIN's manner: a pale frame 4 wide, a mullion in the middle,
    and two transoms, six panes, see-through."""
    im = Img(64, 128, (0, 0, 0, 0))
    pale = (232, 228, 214)
    im.frame(0, 0, 64, 128, pale, 4)
    im.rect(30, 0, 34, 128, pale)
    for y in (41, 83):
        im.rect(0, y, 64, y + 4, pale)
    im.frame(0, 0, 64, 128, (150, 146, 136), 1)
    return im


def stair_wall(look, h):
    """A stair's wall h high (map_opendoor.stair_wall, Level.stair_faces): the wing's wall (MAP11's LA) as a room of
    that height would show it, laid from its ceiling. Look 2 (THEN): the head (rows 0..24 of MAP11's, the cap and a
    part tile), the tiles on down (its five whole rows of 32 in turn, so that the rows are level from the ceiling
    whatever the height), and its foot (rows 184..192: the rail and the white under it, what a room of 192 shows at
    its floor). Look 3 (NOW): MAP11's wall drawn h + 64 high (its plain upper part takes the height) and its top h,
    as a room of 192 shows the top 192 of 256: the tiles' dado follows the step (tiles of 16, steps of 16)."""
    im = Img(64, h)
    if look == 2:
        base = GI.wall(2, "LA")
        for r in range(h):
            src = r if r < 24 else 184 + r - (h - 8) if r >= h - 8 else 24 + (r - 24) % 160
            im.px[r * 64:(r + 1) * 64] = [list(p) for p in base.px[src * 64:(src + 1) * 64]]
    else:
        base = GI.wall(look, "LA", h + 64)
        for r in range(h):
            im.px[r * 64:(r + 1) * 64] = [list(p) for p in base.px[r * 64:(r + 1) * 64]]
    return im


def make(out):
    for now in (0, 1):
        n = 3 if now else 2
        out[f"flats/AJ5CF{n}.png"] = paving(now).png()
        out[f"textures/AJ5CW{n}.png"] = brick(now).png()
    import map_opendoor
    for name, (look, part, shift, label, h, lamp) in map_opendoor.NOTICES.items():
        out[f"textures/{name}.png"] = notice(look, part, shift, label, h, lamp, map_opendoor.BUTTON_Z).png()
    for look, name in map_opendoor.DUCT_TALL.items():
        out[f"textures/{name}.png"] = duct_tall(look).png()
    out[f"flats/{map_opendoor.DUCT_DEAD}.png"] = duct_dead_lamp().png()
    out[f"textures/{map_opendoor.SKY_BARS}.png"] = sky_bars().png()
    for name in map_opendoor._lv.stair_tex:
        out[f"textures/{name}.png"] = stair_wall(int(name[4]), int(name[5:])).png()
