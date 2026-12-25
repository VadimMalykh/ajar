"""MAP22 "Day Return" (tools/map_dayreturn.py): what the level draws of its
own. Modest: the look of THEN is a look board for later (PLAN.md, "MAP22
"Day Return": the first version, as decided").

The two buses new (ajarmap.bus(livery=)): the old ones' drawing (gfx_bus.py)
forty years younger. Fresh paint, a clean cream roof and waist stripe, clean
glass in every window, no rust, no patches, no moss. Their plates are the
white route plates of the old ones, new.
  livery E, the 10 (red): 1 ГОСТИНИЦА, 2 ТЕАТР, 5 ВОКЗАЛ, 7 ДЕПО, 8 ПЕРЕСАДКА;
            3 and 6 the number only (6 as MAP10's brass door); 4 a blank
            white plate (nothing runs on line 4: PLAN.md, "MAP22 bigger")
  livery F, the 20 (amber, MAP10's C new): 1 ПЕРЕСАДКА, 2 ТЕАТР, 4
            ПЛАНЕТАРИЙ, as the old one's; 3 the number only
  AJ?US, AJ?US1..4   64x144   the body between two doors (the depot's buses too)
  AJ?USZ, AJ?USY     48x144   its two ends
  AJ?USF, AJ?USR    144x144   its front and its back
  AJ?USP, AJ?USQ    128x144   the same of a parked bus (the depot's: gfx_bus.narrowed)
  AJ?Nn              64x48    over door n

Others:
  AJ22SKY   1024x256  the day sky THEN (a sky transfer: map_dayreturn.py)
  AJ22D34     64x128  the shelter's brass door THEN, two locks (3 and 4) and
                      a plate over it, LINE 6: the shelter's ribbed steel over
                      the leaf (ajarmap.roomdoor(skin="AJ22D", keys="34"))
  AJ22TT      64x128  the shelter's wall piece with the stop's sign and its
                      timetable THEN, new (where the old one is AJQSA); line 4
                      has a dash
  (AJ22P4, the depot's brick with the fitters' tag over the clocked door: since
  task depot-fence on the garage's ground storey, gfx_depot.garage, AJBHDP0)
Doom's stone NOW (doors 1, 5 and 6 of the old bus, the shelter's brass frame)
is the IWAD's own TANROCK2, as MAP21's: nothing is drawn for it.
"""
import math
import random

import gfx
from gfx import Img, shade, digit, text, unpng
from gfx_bus import (cyr, mix, narrowed, window, plate, H, RED, CREAM, INK, PLATE, RUBBER, GLASS)

gfx.DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
gfx.DIGITS.setdefault(".", ("00000", "00000", "00000", "00000", "00100"))     # (the fitters' tag)
gfx.DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))     # (the kiosk's plate; gfx_cinema's if there)

FRESH = (204, 36, 30)           # the red when it was new
AMBER = (232, 170, 40)          # the 20's amber when it was new
STRIPE = (232, 222, 190)        # the cream, clean
BRASS = gfx.BRASS
# the new buses: letter, paint, number, where the lines that always run go (by door), doors whose plate is blank
LIVERIES = (("E", FRESH, "10", {1: "ГОСТИНИЦА", 2: "ТЕАТР", 5: "ВОКЗАЛ", 7: "ДЕПО", 8: "ПЕРЕСАДКА"}, (4,)),
            ("F", AMBER, "20", {1: "ПЕРЕСАДКА", 2: "ТЕАТР", 4: "ПЛАНЕТАРИЙ"}, ()))


def paint(w, seed, colour=FRESH):
    """A piece of a new bus's side, w wide: the cream roof and its gutter,
    its colour, the cream waist stripe, the black skirt; a faint even grain."""
    im = Img(w, H, colour)
    im.rect(0, 0, w, 9, STRIPE)
    im.rect(0, 9, w, 11, shade(STRIPE, 0.6))
    im.rect(0, 100, w, 105, STRIPE)
    im.rect(0, 105, w, 106, shade(colour, 0.7))
    im.rect(0, H - 10, w, H, (28, 26, 26))
    im.rect(0, 11, w, 12, shade(colour, 1.12))                                 # the light on the top of the panel
    im.noise(3, seed)
    return im


def clean_window(im, x1, y1, x2, y2, seed):
    """A window in new rubber: clear glass, the sky in its top half."""
    im.rect(x1 - 2, y1 - 2, x2 + 2, y2 + 2, RUBBER)
    for y in range(y1, y2):
        f = (y - y1) / (y2 - y1)
        for x in range(x1, x2):
            im.set(x, y, mix((150, 190, 222), (60, 80, 98), min(1, f * 1.4)))
    for k in range(x2 - x1 - 8):                                             # a glint
        im.set(x1 + 4 + k, y1 + 3 + k // 4, (226, 236, 244))


def new_plate(im, x1, y1, x2, y2):
    im.rect(x1, y1, x2, y2, (244, 242, 232))
    im.frame(x1, y1, x2, y2, INK, 1)
    for cx in (x1 + 3, x2 - 4):
        im.set(cx, y1 + 2, (120, 120, 124))


def bus(out, letter, colour, number, goes, blank, hook=None, prefix="AJ"):
    """One new bus in its livery (LIVERIES). MAP22's looks (tools/gfx_look22.py) may paint over it: `hook(im,
    letter, part, seed)` is called on each piece when it is drawn (part "side": a panel between two doors, "end",
    "front", "back"; "top": the piece over a door, before its route plate is put on it, so that the plate keeps its
    words), and the pieces are named `prefix` + the rest of their names (AJ: the build's own)."""
    seed = 2200 if letter == "E" else 2300
    done = hook or (lambda im, letter, part, seed: None)
    for v in range(5):                                                       # no two panels alike: only the grain differs
        body = paint(64, seed + v, colour)
        clean_window(body, 7, 46, 57, 90, seed + v)
        done(body, letter, "side", seed + v)
        out[f"textures/{prefix}{letter}US{v or ''}.png"] = body.png()
    for name, left in (("Z", True), ("Y", False)):
        end = paint(48, seed + 10 + left, colour)
        clean_window(end, 9, 46, 39, 90, seed + 11)
        cx = 24
        end.disc(cx, H - 20, 19, (24, 22, 22))
        end.disc(cx, H - 18, 16, (34, 34, 36))
        end.disc(cx, H - 18, 7, (200, 200, 196))
        end.disc(cx, H - 18, 3, (90, 90, 94))
        x = 0 if left else 44
        end.rect(x, 0, x + 4, H - 10, STRIPE)
        done(end, letter, "end", seed + 10 + left)
        out[f"textures/{prefix}{letter}US{name}.png"] = end.png()
    front = paint(144, seed + 20, colour)
    for pane in ((14, 40, 70, 92), (74, 40, 130, 92)):
        clean_window(front, *pane, seed + 21)
    new_plate(front, 14, 12, 132, 35)
    cyr(front, "АВТОБУС", 20, 19, INK, 2)
    digit(front, number[0], 108, 16, (170, 30, 26), 3)
    digit(front, number[1], 119, 16, (170, 30, 26), 3)
    for cx in (24, 120):
        front.disc(cx, 116, 10, (70, 68, 68))
        front.disc(cx, 116, 8, (236, 230, 196))
        front.disc(cx - 2, 114, 3, (255, 252, 230))
    front.rect(46, 108, 98, 126, (34, 32, 32))
    for gy in range(110, 126, 3):
        front.rect(48, gy, 96, gy + 1, (150, 150, 154))
    front.rect(0, H - 14, 144, H - 6, (176, 178, 182))
    front.rect(0, H - 14, 144, H - 13, (220, 222, 226))
    for x in (0, 140):
        front.rect(x, 0, x + 4, H - 14, STRIPE)
    done(front, letter, "front", seed + 20)
    out[f"textures/{prefix}{letter}USF.png"] = front.png()
    out[f"textures/{prefix}{letter}USP.png"] = narrowed(front).png()
    back = paint(144, seed + 30, colour)
    clean_window(back, 30, 44, 114, 84, seed + 31)
    back.rect(40, 108, 104, 130, shade(colour, 0.85))
    back.frame(40, 108, 104, 130, shade(colour, 0.55), 1)
    for gx in range(46, 100, 6):
        back.rect(gx, 112, gx + 2, 127, (40, 34, 32))
    for cx in (16, 128):
        back.rect(cx - 6, 108, cx + 6, 128, (40, 38, 38))
        back.rect(cx - 5, 109, cx + 5, 120, (210, 40, 32))
        back.rect(cx - 5, 121, cx + 5, 127, (236, 168, 60))
    digit(back, number[0], 58, 18, STRIPE, 4)
    digit(back, number[1], 76, 18, STRIPE, 4)
    back.rect(0, H - 14, 144, H - 6, (176, 178, 182))
    back.rect(0, H - 14, 144, H - 13, (220, 222, 226))
    for x in (0, 140):
        back.rect(x, 0, x + 4, H - 14, STRIPE)
    done(back, letter, "back", seed + 30)
    out[f"textures/{prefix}{letter}USR.png"] = back.png()
    out[f"textures/{prefix}{letter}USQ.png"] = narrowed(back).png()
    for n in range(10):                                                      # over each door
        top = Img(64, 48, colour)
        top.rect(0, 0, 64, 9, STRIPE)
        top.rect(0, 9, 64, 11, shade(STRIPE, 0.6))
        top.noise(3, seed + 40 + n)
        done(top, letter, "top", seed + 40 + n)
        name = goes.get(n, "")
        wide = 2 if len(name) > 9 else 0
        new_plate(top, 3 - wide, 15, 61 + wide, 45)
        if n and n not in blank:                                             # a blank plate: nothing runs there
            digit(top, str(n), 27, 18 if name else 21, INK, 3 if name else 4)
            if name:
                cyr(top, name, 32 - len(name) * 3, 37, (170, 30, 26), 1)
        out[f"textures/{prefix}{letter}N{n}.png"] = top.png()


def sky(out):
    out["textures/AJ22SKY.png"] = sky_image().png()


def sky_image():
    """A day sky, once round, 1024 by 256: blue going pale at the horizon, a few
    soft fair-weather clouds, a sun low in the south-east."""
    w, h = 1024, 256
    top, low = (78, 128, 196), (196, 214, 230)
    rows = [mix(top, low, (y / (h - 1)) ** 1.6) for y in range(h)]
    im = Img(w, h)
    for y in range(h):
        row = list(rows[y]) + [255]
        im.px[y * w:(y + 1) * w] = [list(row) for _ in range(w)]
    r = random.Random(2222)
    clouds = [(r.randrange(w), r.randrange(60, 190), r.randrange(40, 110), r.uniform(0.35, 0.8)) for _ in range(26)]
    for cx, cy, size, a in clouds:
        for _ in range(int(size * 1.2)):                                     # a cloud is puffs
            px, py = cx + r.gauss(0, size * 0.6), cy + r.gauss(0, size * 0.12)
            rad = r.uniform(size * 0.12, size * 0.28)
            for y in range(int(py - rad), int(py + rad) + 1):
                if not 0 <= y < h:
                    continue
                for x in range(int(px - rad), int(px + rad) + 1):
                    d = math.hypot(x - px, (y - py) * 1.6) / rad
                    if d < 1:
                        p = im.px[y * w + x % w]
                        lit = (250, 250, 248) if y < py else (214, 220, 230)
                        p[:3] = mix(p[:3], lit, a * (1 - d) ** 0.7)
    sx, sy = 300, 150
    for y in range(sy - 40, sy + 41):
        for x in range(sx - 40, sx + 41):
            d = math.hypot(x - sx, y - sy)
            if d < 40:
                p = im.px[y * w + x]
                p[:3] = mix(p[:3], (255, 250, 226), 1 if d < 9 else 0.45 * (1 - d / 40) ** 2)
    return im


def tiled(base, w, h):
    """A w x h image of the texture `base` repeated."""
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(base.px[(y % base.h) * base.w + x % base.w])
    return im


def brass_door(out):
    """The shelter's brass door THEN: the shelter's steel over a brass leaf (96)
    with two lock plates, 3 and 4, and LINE 6 over it."""
    out["textures/AJ22D34.png"] = brass_door_on(tiled(unpng(out["textures/AJQS.png"]), 64, 128)).png()


SMALL = {"E": "111100110100111", "H": "101101111101101", "I": "111010010010111", "N": "101111111111101",
         "S": "011100010001110", "T": "111010010010010", "U": "101101101101111", " ": "000000000000000"}


def small(im, s, x, y, c):
    """3x5 capitals, one pixel each, a column between (gfx_night's face, with its U)."""
    for n, ch in enumerate(s):
        for j in range(5):
            for i in range(3):
                if SMALL[ch][j * 3 + i] == "1":
                    im.set(x + n * 4 + i, y + j, c)


def brass_door_on(im, locks="34"):
    """The brass door drawn on `im` (64 x 128: the shelter's wall, its row 0 at the shelter's ceiling); `locks` its lock
    plates (MAP28's last part draws it with none: tools/gfx_return_depot.py make_last)."""
    im.rect(4, 10, 60, 26, (34, 32, 30))                                     # the plate over it: LINE 6 over
    im.frame(4, 10, 60, 26, BRASS, 1)                                       # THE INSTITUTE (PLAN.md, "MAP22 "Day
    text(im, "LINE 6", 32 - 17, 12, BRASS, 1)                               # Return": the first version, as decided";
    small(im, "THE INSTITUTE", 32 - 25, 19, BRASS)                          # the second line in the small face, 3 by 5)
    im.rect(0, 28, 64, 32, shade(BRASS, 0.6))                               # its lintel
    leaf = shade(BRASS, 0.92)
    im.rect(0, 32, 64, 128, leaf)
    im.frame(0, 32, 64, 128, shade(BRASS, 0.55), 3)
    for y1, y2 in ((42, 76), (84, 120)):
        im.frame(10, y1, 54, y2, shade(BRASS, 0.7), 2)
    for n, ch in enumerate(locks):                                          # the locks, as AJHK34's
        x = 32 - 9 * len(locks) + 18 * n + 1
        im.rect(x, 62, x + 16, 82, (60, 50, 30))
        im.frame(x, 62, x + 16, 82, (40, 30, 14), 1)
        digit(im, ch, x + 5, 65, BRASS)
        im.rect(x + 7, 77, x + 9, 80, (20, 14, 6))
    im.noise(3, 2231)
    return im


def timetable(out):
    """The shelter's wall piece THEN: the stop's sign and its timetable, new."""
    out["textures/AJ22TT.png"] = timetable_on(tiled(unpng(out["textures/AJQS.png"]), 64, 128)).png()


def timetable_on(im):
    """The stop's sign and the timetable drawn on `im` (64 x 128: the shelter's wall)."""
    im.rect(6, 6, 58, 34, (236, 232, 214))                                   # the stop's sign
    im.frame(6, 6, 58, 34, (40, 60, 100), 2)
    im.disc(32, 20, 9, (40, 60, 100))
    im.disc(32, 20, 7, (236, 232, 214))
    text(im, "A", 29, 18, (40, 60, 100), 1)
    im.rect(1, 40, 63, 118, (244, 242, 236))                                 # the timetable, pinned: the paper is
    im.frame(1, 40, 63, 118, (120, 118, 110), 1)                             # as wide as ГОСТИНИЦА needs (8..61)
    # the lines by number, 1 to 8 (PLAN.md, "Four small owed items", 2026-12-09): 3 the number only, as its plate
    # on the new bus (GREEN's far side: the design names no place for it); 4 a dash (nothing runs); 6 the institute,
    # the brass door's LINE 6 (closed only from tomorrow, by the institute's notice)
    for k, (n, words) in enumerate((("1", "ГОСТИНИЦА"), ("2", "ТЕАТР"), ("3", ""), ("4", "-"), ("5", "ВОКЗАЛ"),
                                    ("6", "ИНСТИТУТ"), ("7", "ДЕПО"), ("8", "ПЕРЕСАДКА"))):
        y = 44 + k * 9
        digit(im, n, 2, y, INK, 1)
        if words == "-":                                                     # line 4: nothing runs
            im.rect(8, y + 2, 20, y + 3, (60, 60, 70))
        elif words:
            cyr(im, words, 8, y, (60, 60, 70), 1)
    for x, y in ((3, 42), (60, 42), (3, 115), (60, 115)):
        im.set(x, y, (150, 40, 40))
    return im


def fitters_tag_on(im):
    """The fitters' tag drawn on `im` (128 x 512: the depot's wall, its last row at the depot's floor)."""
    w, h = im.w, im.h
    y1, y2 = h - 144, h - 104                                                # a manila card, a nail, its string
    nail = (64, y1 - 14)
    im.rect(nail[0] - 2, nail[1] - 2, nail[0] + 2, nail[1] + 2, (70, 70, 76))
    for k in range(1, 15):
        im.set(nail[0] - k * 2 // 3 - 1, nail[1] + k, (200, 190, 160))
        im.set(nail[0] + k * 2 // 3 + 1, nail[1] + k, (200, 190, 160))
    card = (226, 204, 150)
    im.rect(6, y1, 122, y2, card)
    im.frame(6, y1, 122, y2, shade(card, 0.72), 1)
    im.disc(64, y1 + 3, 2, shade(card, 0.6))                                  # its eyelet
    pencil = (52, 48, 60)
    text(im, "FOUND IN THE YARD.", 10, y1 + 10, pencil, 1)
    text(im, "NOT OURS.", 37, y1 + 24, pencil, 1)
    im.noise(2, 2240)
    return im


# --- the peace's long causes (PLAN.md, "MAP22: the second version of the peace"; tools/map_dayreturn.py) ----------
# The first-aid posts and the depot's bus gate, each THEN and NOW (N: forty years on). Those on a town wall are drawn
# on that wall (the fence AJQF, 144 high; the depot's brick AJQB, from its ceiling at 512), row 0 at the wall's top,
# and laid as the wall is; with a look (tools/look22.py) the same drawing goes on the look's wall THEN (the slots FQ,
# HQ, GL, KL of tools/gfx_look22.py: the *_on functions below). The kiosk's shutter (PLAN.md, "MAP22: the
# kiosk's shutter") wears the posts' slats, AJ22FS and AJ22FSN.
#   AJ22FQ            the shutter's box over a post's niche with the plate FIRST AID, on the fence
#   AJ22HQ            a post's handle beside its niche (a red box, a white cross, the handle down)
#   (the depot's post's, on the brick: since task depot-fence on the garage's ground storey, gfx_depot.garage)
#   AJ22GL            the bus gate's lever, on the depot's brick by the gate (a grey-blue box, the plate GATE)
#   AJ22KL            the kiosk's shutter's handle, on the fence beside the canopy: the gate's lever, the plate KIOSK
#                     (34 wide: GATE's is 30), the slot KL
#   AJ22FS            a post's roll shutter (galvanised slats, its bottom rail), 64 x 128, laid from its edge
#   AJ22GS            the bus gate's shutter (painted slats, its bottom rail), 64 x 256, laid from its edge
# THEN thrown: AJ22HQU, AJ22GLU, AJ22KLU, each handle's twin with the handle turned up in its slot, shown
# while its cause is not in setting 0 (then.zs, AjarThenHandler.Handles: a lever picture NAME with a twin NAME + U)
# NOW: AJ22FQN (the box rusted, the plate faded), AJ22HQN, AJ22GLN, AJ22KLN (the box rusted, the
# handle gone, two bolt holes), AJ22FSN (what is left of the shutter: a rusted stub under its box), AJ22GSN (the gate's
# shutter rusted through)
RUST, RUST_DARK = (112, 70, 40), (46, 32, 22)
ENAMEL, CROSS = (240, 238, 228), (196, 34, 30)
STEEL = (118, 128, 122)                 # the shutters' boxes, painted
POST_RED, GATE_BLUE = (174, 44, 36), (70, 92, 124)
POST_TOP, DEPOT_D = 120, 48             # (map_dayreturn: a niche's top over the ground; the depot's ground)


def rusted(im, x1, y1, x2, y2, seed, f=0.6):
    """Rust over a part of `im`, blotched."""
    rnd = random.Random(seed)
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            p = im.px[y * im.w + x]
            k = min(1.0, f * (0.5 + rnd.random()))
            im.set(x, y, mix(p[:3], RUST if rnd.random() < 0.8 else RUST_DARK, k))


def streaks(im, x, y, n, seed, length=30):
    """Rust run down from (x, y): n thin streaks."""
    rnd = random.Random(seed)
    for _ in range(n):
        sx, ln = x + rnd.randint(-3, 3), rnd.randint(length // 2, length)
        for k in range(ln):
            yy = y + k
            if 0 <= sx < im.w and 0 <= yy < im.h:
                p = im.px[yy * im.w + sx]
                im.set(sx, yy, mix(p[:3], RUST, 0.55 * (1 - k / ln)))


def plate_on(im, z0, top, now=False, seed=2250):
    """The roll shutter's box over a niche whose top is at `top`, and on the wall over it the plate FIRST AID: drawn
    on `im`, a wall whose row 0 is at the height z0. NOW the box rusted, the plate faded and stained."""
    r = z0 - top                                                             # the row at the niche's top
    im.rect(0, r - 8, 64, r, shade(STEEL, 0.6))                              # the box
    im.rect(1, r - 7, 63, r - 1, STEEL)
    im.rect(1, r - 7, 63, r - 6, shade(STEEL, 1.22))
    im.rect(1, r - 2, 63, r - 1, shade(STEEL, 0.78))
    im.rect(2, r - 23, 62, r - 9, shade(ENAMEL, 0.55))                      # the plate
    im.rect(3, r - 22, 61, r - 10, ENAMEL)
    im.frame(4, r - 21, 60, r - 11, CROSS, 1)
    text(im, "FIRST AID", 6, r - 19, CROSS, 1)
    for x in (3, 60):
        im.set(x, r - 16, (120, 120, 124))
    if now:
        for y in range(r - 23, r - 9):                                       # the enamel gone yellow-grey, the red
            for x in range(2, 62):                                           # pale
                p = im.px[y * im.w + x]
                im.set(x, y, mix(p[:3], (150, 136, 110), 0.45))
        rusted(im, 0, r - 8, 64, r, seed, 0.75)
        rusted(im, 2, r - 23, 12, r - 15, seed + 1, 0.5)                    # a chipped corner, rust under it
        rusted(im, 50, r - 13, 62, r - 9, seed + 2, 0.45)
        streaks(im, 3, r - 16, 2, seed + 3, 14)
        streaks(im, 60, r - 16, 2, seed + 4, 14)
    return im


def handle_on(im, z0, ground, now=False, gate=False, seed=2260, word="GATE", up=False, hand=72):
    """A post's handle (`gate`: the bus gate's lever, its plate `word`: GATE, or KIOSK for the kiosk's shutter) on
    `im`, a wall whose row 0 is at z0: a box at hand height over `ground`, the handle down in its slot. NOW the box
    rusted, the handle gone, two bolt holes where it was. `up` (THEN): the same handle thrown, its arm turned over in
    the same slot so that the knob stands at the slot's top (the cause's other setting: then.zs shows the twin NAME + U
    of a lever picture while its cause is not in setting 0; PLAN.md, "Long causes are heard; MAP22's handles move and
    click"). `hand`: the box's middle over the ground (the depot's gate lever lower, GATE_HAND: its plate under the
    fence's top since task depot-fence, the wall it is on a step under the fence)."""
    cy = z0 - (ground + hand)
    x1, x2, y1, y2 = 20, 44, cy - 22, cy + 22
    body = GATE_BLUE if gate else POST_RED
    im.rect(x1 - 1, y1 - 1, x2 + 1, y2 + 1, shade(body, 0.45))
    im.rect(x1, y1, x2, y2, body)
    im.rect(x1, y1, x1 + 2, y2, shade(body, 1.25))
    im.rect(x2 - 2, y1, x2, y2, shade(body, 0.75))
    tw = 6 * len(word) - 1                                                   # the word's width (5 x 5 letters)
    px1 = 32 - (tw + 5) // 2                                                 # the plate's yellow (GATE: 18..46)
    px2 = px1 + tw + 5
    if gate:                                                                 # the plate over the box
        im.rect(px1 - 1, y1 - 13, px2 + 1, y1 - 3, (40, 40, 44))
        im.rect(px1, y1 - 12, px2, y1 - 4, (232, 200, 60))
        text(im, word, px1 + 3, y1 - 10, (30, 30, 30), 1)
    else:                                                                    # a white square with a red cross
        im.rect(25, y1 + 3, 39, y1 + 17, ENAMEL)
        im.rect(30, y1 + 5, 34, y1 + 15, CROSS)
        im.rect(27, y1 + 8, 37, y1 + 12, CROSS)
    im.rect(31, cy - 2, 33, y2 - 3, (24, 22, 22))                            # the slot
    if not now and not up:
        for k in range(16):                                                  # the handle, down: its arm, its knob
            im.set(32 + k // 3, cy + k, (34, 34, 38))
            im.set(33 + k // 3, cy + k, (70, 70, 76))
        im.disc(38, cy + 17, 3.2, (20, 20, 20) if gate else (230, 230, 226))
    elif not now:
        for k in range(16):                                                  # thrown: the arm from the slot's foot up
            im.set(32 + k // 3, cy + 16 - k, (34, 34, 38))
            im.set(33 + k // 3, cy + 16 - k, (70, 70, 76))
        im.disc(38, cy - 1, 3.2, (20, 20, 20) if gate else (230, 230, 226))
    else:
        rusted(im, x1 - 1, y1 - 1, x2 + 1, y2 + 1, seed, 0.7)
        if gate:
            rusted(im, px1 - 1, y1 - 13, px2 + 1, y1 - 3, seed + 1, 0.55)
        for y in (cy - 8, cy + 10):                                          # the bolt holes, the slot empty
            im.rect(31, y, 34, y + 3, (16, 12, 10))
        streaks(im, 32, y2, 3, seed + 2, 24)
    im.noise(2, seed + 9)
    return im


def slats(w, h, colour, now=False, seed=2270, rail=6):
    """A roll shutter, laid from its bottom edge (the last row): slats 8 high, the bottom rail and its hasp. NOW
    rusted through, holes in it."""
    im = Img(w, h, colour)
    for y in range(h - rail):
        k = (h - rail - 1 - y) % 8
        if k in (0, 1):
            im.rect(0, y, w, y + 1, shade(colour, 0.62 if k == 0 else 0.8))
        elif k == 2:
            im.rect(0, y, w, y + 1, shade(colour, 1.15))
    im.rect(0, h - rail, w, h, shade(colour, 0.7))                           # the bottom rail
    im.rect(0, h - rail, w, h - rail + 1, shade(colour, 0.45))
    im.rect(w // 2 - 4, h - rail + 1, w // 2 + 4, h - 1, (40, 40, 44))      # its hasp
    if now:
        rusted(im, 0, 0, w, h, seed, 0.8)
        rnd = random.Random(seed + 1)
        for _ in range(h // 24):
            x, y = rnd.randint(2, w - 10), rnd.randint(0, h - 12)
            im.rect(x, y, x + rnd.randint(3, 8), y + rnd.randint(2, 5), RUST_DARK)
    im.noise(3, seed + 2)
    return im


def first_aid_fence_on(im):
    return plate_on(im, 144, POST_TOP)


def first_aid_brick_on(im):
    return plate_on(im, 512, DEPOT_D + POST_TOP)


def handle_fence_on(im):
    return handle_on(im, 144, 0)


def handle_brick_on(im):
    return handle_on(im, 512, DEPOT_D)


GATE_HAND = 56                          # the depot's gate lever's box's middle over the yard's ground (its plate's top
                                        # 139: under the fence's 144, the wall's top since task depot-fence)


def gate_lever_on(im):
    return handle_on(im, 512, DEPOT_D, gate=True, hand=GATE_HAND)


def kiosk_lever_fence_on(im):
    return handle_on(im, 144, 0, gate=True, seed=2300, word="KIOSK")


# the same handles thrown (THEN, the cause's setting 1): NAME + U, shown by then.zs (AjarThenHandler.Handles)
def handle_fence_up_on(im):
    return handle_on(im, 144, 0, up=True)


def handle_brick_up_on(im):
    return handle_on(im, 512, DEPOT_D, up=True)


def gate_lever_up_on(im):
    return handle_on(im, 512, DEPOT_D, gate=True, up=True, hand=GATE_HAND)


def kiosk_lever_fence_up_on(im):
    return handle_on(im, 144, 0, gate=True, seed=2300, word="KIOSK", up=True)


THROWN = {"handle_fence_on": handle_fence_up_on, "handle_brick_on": handle_brick_up_on,
          "gate_lever_on": gate_lever_up_on, "kiosk_lever_fence_on": kiosk_lever_fence_up_on}


def thrown(name):
    """A handle's picture NAME and its twin NAME + U, set by the game's code (then.zs), not ANIMDEFS: named for the
    build's check of switch walls (gfx.PICTURE_SWITCHES)."""
    for n in (name, name + "U"):
        if n not in gfx.PICTURE_SWITCHES:
            gfx.PICTURE_SWITCHES.append(n)


def long_causes(out):
    fence, brick = unpng(out["textures/AJQF.png"]), unpng(out["textures/AJQB.png"])
    F = lambda: tiled(fence, 64, 144)                                       # row 0 at the wall's top
    B = lambda: tiled(brick, 64, 512)
    out["textures/AJ22FQ.png"] = first_aid_fence_on(F()).png()
    out["textures/AJ22FQN.png"] = plate_on(F(), 144, POST_TOP, now=True).png()
    out["textures/AJ22HQ.png"] = handle_fence_on(F()).png()
    out["textures/AJ22HQN.png"] = handle_on(F(), 144, 0, now=True).png()
    # (AJ22FD, AJ22FDN, AJ22HD, AJ22HDN, the depot's post's plate and handle: since task depot-fence on the garage's
    # ground storey, gfx_depot.garage: AJBHFD0, AJBHFDN, AJBHHD0, AJBHHDN)
    out["textures/AJ22GL.png"] = gate_lever_on(B()).png()
    out["textures/AJ22GLN.png"] = handle_on(B(), 512, DEPOT_D, now=True, gate=True, hand=GATE_HAND).png()
    out["textures/AJ22KL.png"] = kiosk_lever_fence_on(F()).png()
    out["textures/AJ22KLN.png"] = handle_on(F(), 144, 0, now=True, gate=True, seed=2300, word="KIOSK").png()
    for name, wall, fn in (("AJ22HQ", F, handle_fence_up_on),
                           ("AJ22GL", B, gate_lever_up_on), ("AJ22KL", F, kiosk_lever_fence_up_on)):
        out[f"textures/{name}U.png"] = fn(wall()).png()
        thrown(name)
    out["textures/AJ22FS.png"] = slats(64, 128, (178, 182, 184)).png()
    out["textures/AJ22FSN.png"] = slats(64, 128, (150, 140, 128), now=True).png()
    out["textures/AJ22GS.png"] = slats(64, 256, (146, 162, 178), seed=2280, rail=8).png()
    out["textures/AJ22GSN.png"] = slats(64, 256, (120, 120, 116), now=True, seed=2290, rail=8).png()


# --- the gateway in the square's south side (map_dayreturn.py, THE GATE AND THE HIGH STREET) -------------------------
#   AJ22GP    64x144  THEN: the gateway's stone, new (the piers' faces and returns, the lintel over the gate), laid from
#                     the ground: ashlar in the safe deposit's stone (MAP29's front, gfx_secondfix.STONE), four courses
#                     of 32 with the joints broken by half a block, and over them, z 128..144, the lintel's course in
#                     one length (no head joint), its top arris lit, a shadow under its edge
#   AJ22GPN   64x144  NOW: the same forty years on, as NOW's square has its walls (gfx_square.grime): rain streaks from
#                     the top, the foot dark and mossed, the arrises worn, a crack through two courses
GATE_STONE = (176, 168, 152)                # gfx_secondfix.STONE: MAP29's safe deposit, the High Street's stone


def gateway_stone(now=False, seed=2310):
    from gfx_bus import blend
    from gfx_square import grime, crack
    s = GATE_STONE
    im = Img(64, 144, s)
    im.noise(8, seed)
    rnd = random.Random(seed + 1)
    for k in range(4):                                                       # the courses from the ground, 32 high
        y = 143 - 32 * k
        im.rect(0, y, 64, y + 1, shade(s, 0.62))                             # the bed joint
        im.rect(0, y - 31, 64, y - 30, shade(s, 1.1))                        # the arris lit from above
        x = 0 if k % 2 == 0 else 32
        im.rect(x, y - 31, x + 1, y, shade(s, 0.66))                         # the head joint
        for _ in range(6):                                                   # a little tooling on each block
            tx, ty = rnd.randrange(2, 62), y - rnd.randrange(4, 28)
            im.rect(tx, ty, tx + rnd.randrange(2, 6), ty + 1, shade(s, 0.9))
    im.rect(0, 0, 64, 2, shade(s, 1.16))                                     # the lintel's course: its top lit,
    im.rect(0, 14, 64, 15, shade(s, 0.78))                                   # its edge's underside in shade,
    im.rect(0, 15, 64, 16, shade(s, 0.52))                                   # the bed joint under it, and its
    for y in (16, 17):                                                       # shadow on the course below
        for x in range(64):
            blend(im, x, y, (40, 38, 34), 0.35 if y == 16 else 0.18)
    for _ in range(5):
        tx, ty = rnd.randrange(2, 62), rnd.randrange(4, 12)
        im.rect(tx, ty, tx + rnd.randrange(3, 8), ty + 1, shade(s, 0.9))
    if now:
        for y in range(im.h):                                                # forty years: greyer, darker
            for x in range(im.w):
                blend(im, x, y, (96, 94, 88), 0.32)
        grime(im, seed + 2, foot=34, moss=True, streaks=6)
        crack(im, 40, 50, 60, random.Random(seed + 3), f=0.6)
        for k in range(4):                                                   # the arrises worn: a block's lit top
            y = 143 - 32 * k - 31                                            # edge gone here and there
            for _ in range(3):
                cx, n = rnd.randrange(2, 56), rnd.randrange(3, 8)
                for x in range(cx, cx + n):
                    blend(im, x, y, (118, 112, 100), 0.7)
                    blend(im, x, y + 1, (70, 66, 60), 0.35)
    return im


def gateway(out):
    out["textures/AJ22GP.png"] = gateway_stone().png()
    out["textures/AJ22GPN.png"] = gateway_stone(now=True).png()


def make(out):
    for livery in LIVERIES:
        bus(out, *livery)
    sky(out)
    brass_door(out)
    timetable(out)
    long_causes(out)
    gateway(out)
