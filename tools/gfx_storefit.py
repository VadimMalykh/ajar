"""PINK's store fitted out (PLAN.md, "PINK's store fitted out"; the room: ajarmap.store_fit): the field trial's issue
store no. 6, THEN in use (MAP25), NOW the same pieces forty years on (MAP03 to MAP06; timelabel.zs: MAP25 -40).

Pictures of the bodies, drawn at twice their size (patches NAME + H, put together in textures.txt), each THEN and, with an
N after it, NOW, which is the THEN picture aged (age(), dusty()):
  AJSFBF   192 x 32   the issue bench's front: a hardwood top in a steel nosing, a painted angle-iron frame of four bays,
                      each a drawer with its card over a sheet-steel panel; NOW one drawer gone
  AJSFBE    48 x 32   its ends
  AJSFBT    48 x 192  (flat) its top, three boards and a ribbed rubber mat; column 0 the front's edge, row 0 its north end
  AJSFCA, AJSFCB   48 x 24   a crate's side, stencilled ARMOUR or AMMO: boards, corner battens, steel straps
  AJSFLA, AJSFLB   48 x 48   (flats) their lids
  AJ6QSF, AJSTORS  96 x 128  the store's shutter THEN and NOW (gfx_dayreturn.slats), its last 8 rows the bottom bar and
                      nothing else: up, the bar alone hangs under the opening's head
  AJSFU     64 x 64   (flat, NAME alone, one size) the bar's underside: steel, the rubber lip along its middle (every 8)
  AJ6QSL, AJ6QSLU  64 x 256  the wall behind the handle, with its shadow; the twin for the other setting (then.zs: a lever
                      with a twin clicks)
Models, the class AjarStorePart (theatre25.zs), frames of the sprite AJSG, x out of the wall the thing stands at, y along
it, z from the floor (gfx_bay22.Bay):
  A  the goods rack THEN (gfx_crew22.rack: MAP22's, its file ajcrew22c)          D  the same NOW: bare but for a few things
  B  three lockers THEN (gfx_crew22.lockers: ajcrew22d); C the same, other things on them
  E, F  the two NOW; F's last door hangs open
  G, H  the shutter's handle, a switch box on its wall: its arm up (the shutter up), down
  I  MAP22's lamp over the counter NOW (gfx_depotroom.lamp_old)
Skins: A to C MAP22's ajbay22.png; D to F ajstoren.png (forty years: rust, dust, the lockers' doors as pictures); G and H
ajstore.png (new, with the plate STORE)."""
import math

import gfx_bay22 as B
import gfx_crew22 as C
from gfx import Img, shade
from gfx_bus import blend
from gfx_dogs3 import vn
from gfx_look22_3 import img_put, spray, stencil_mask, width
from gfx_power import h32, mix

PAINT = (84, 112, 134)                  # the bench's steel: the racks' and lockers' paint, a little lighter
WOOD = (176, 136, 88)                   # the crates' deal
TOPWOOD = (168, 126, 80)
STEEL = (150, 156, 160)
INK = (28, 28, 30)
CARD = (232, 226, 204)
RUBBER = (44, 44, 48)
DUST = (150, 144, 132)                  # (gfx_then's, the dusty crates')
RUST = ((58, 36, 26), (98, 58, 36), (134, 80, 46))
WORDS = ("FUSES", "SHELLS", "TOOLS", "FORMS")          # the bench's drawers


# --- painting ---------------------------------------------------------------------------------------------------------
def px(im, x, y):
    return im.px[y * im.w + x][:3]


def lift(im, x1, y1, x2, y2, f):
    """Lighten or darken what is there."""
    for y in range(max(0, y1), min(im.h, y2)):
        for x in range(max(0, x1), min(im.w, x2)):
            im.set(x, y, shade(px(im, x, y), f))


def sheet(im, x1, y1, x2, y2, c, seed, fall=0.16):
    """Painted sheet steel: lit from above, faintly uneven."""
    for y in range(y1, y2):
        k = 1 + fall * (0.5 - (y - y1) / max(1, y2 - y1))
        for x in range(x1, x2):
            im.set(x, y, shade(c, k * (0.95 + 0.07 * vn(x, y, seed, 11) + 0.04 * h32(x, y, seed))))


def rim(im, x1, y1, x2, y2, up=True, f=0.34, t=1):
    """The edge of a pressed or proud part, lit from the top left."""
    a, b = (1 + f, 1 - f) if up else (1 - f, 1 + f)
    for k in range(t):
        lift(im, x1 + k, y1 + k, x2 - k, y1 + k + 1, a)
        lift(im, x1 + k, y1 + k + 1, x1 + k + 1, y2 - k, a)
        lift(im, x1 + k + 1, y2 - 1 - k, x2 - k, y2 - k, b)
        lift(im, x2 - 1 - k, y1 + k + 1, x2 - k, y2 - 1 - k, b)


def bolt(im, x, y, c=STEEL, r=1.6):
    """A bolt's head: round, lit, its shadow under it."""
    for j in range(-3, 4):
        for i in range(-3, 4):
            if math.hypot(i, j - 1) <= r + 0.8:
                im.set(x + i, y + j, shade(px(im, min(im.w - 1, max(0, x + i)), min(im.h - 1, max(0, y + j))), 0.62))
    for j in range(-2, 3):
        for i in range(-2, 3):
            if math.hypot(i, j) <= r:
                im.set(x + i, y + j, shade(c, 1.15 - 0.16 * (i + j)))


def boards(im, x1, y1, x2, y2, c, seed, n, down=False):
    """`n` boards with their grain along x (`down`: along y), the joints between them."""
    w, h = (y2 - y1, x2 - x1) if down else (x2 - x1, y2 - y1)
    for k in range(n):
        a, b = h * k // n, h * (k + 1) // n
        g = B.grain(w, max(b - a, 12), shade(c, 0.94 + 0.13 * h32(k, 3, seed)), seed + k, False)
        for j in range(b - a):
            f = 1.14 if j == 0 else 0.55 if j == b - a - 1 else 1
            for i in range(w):
                p = shade(g.px[j * w + i][:3], f)
                if down:
                    im.set(x1 + a + j, y1 + i, p)
                else:
                    im.set(x1 + i, y1 + a + j, p)


def card(im, x, y, word):
    """A card in its brass holder, typed."""
    w = width(word, 1, "w") + 8
    im.rect(x - 2, y - 2, x + w + 2, y + 11, shade((178, 144, 76), 0.6))
    im.rect(x - 2, y - 2, x + w + 1, y + 10, (190, 154, 82))
    im.rect(x, y, x + w, y + 9, CARD)
    lift(im, x, y, x + w, y + 1, 0.7)
    for i, j in stencil_mask(word, 1, "w", bridged=False):
        im.set(x + 4 + i, y + 2 + j, INK)
    return w


# --- forty years ------------------------------------------------------------------------------------------------------
def age(im, seed, dust=0.16, rust=1.0, foot=10, start=0.66, paper=()):
    """Painted steel after forty years in a shut room, from its picture new: the paint gone chalky, rust begun wherever
    there is an edge or a bolt (where the picture's light jumps) and along the foot, run down from there, chips of paint
    off it, dust on what looks up. `start`: how far the rust has come (lower: further); `paper` [(x1, y1, x2, y2)]: cards,
    which go brown and do not rust."""
    w, h = im.w, im.h
    lum = [sum(p[:3]) / 3 for p in im.px]
    jump = [0.0] * (w * h)
    for y in range(h):
        for x in range(w):
            i = y * w + x
            d = max(abs(lum[i] - lum[i + 1]) if x < w - 1 else 0, abs(lum[i] - lum[i + w]) if y < h - 1 else 0)
            if d > 24:
                for dy in (-1, 0, 1, 2):
                    for dx in (-1, 0, 1):
                        if 0 <= x + dx < w and 0 <= y + dy < h:
                            jump[(y + dy) * w + x + dx] = max(jump[(y + dy) * w + x + dx], 0.13 if dx or dy else 0.17)
    out = Img(w, h)
    run = [0.0] * w                                                                 # rust running down a column
    for y in range(h):
        for x in range(w):
            i = y * w + x
            c = im.px[i][:3]
            g = sum(c) / 3
            c = shade(mix(c, (g * 1.02, g * 0.98, g * 0.9), 0.42), 0.8)
            f = 0.6 * vn(x, y, seed, 13) + 0.28 * vn(x, y, seed + 1, 5) + 0.12 * h32(x, y, seed + 2)
            f += jump[i] * rust + max(0, foot - (h - y)) / foot * 0.2 * rust
            if any(x1 <= x < x2 and y1 <= y < y2 for x1, y1, x2, y2 in paper):
                c = mix(im.px[i][:3], (150, 116, 66), 0.3 + 0.35 * vn(x, y, seed + 6, 7))
            elif f > start:                                                         # rust, darker at its heart
                t = min(1.0, (f - start) * 9)
                c = mix(c, RUST[min(2, int(3.2 * vn(x, y, seed + 3, 4)))], 0.35 + 0.6 * t)
                run[x] = max(run[x], 0.5 * t * (h32(x, 1, seed + 4) > 0.5))
            else:
                if f > start - 0.025:                                                       # the paint's lifted edge round it
                    c = shade(c, 1.22)
                if run[x] > 0.02:
                    c = mix(c, RUST[2], run[x])
            run[x] *= 0.93
            up = y > 0 and lum[i] - lum[i - w] > 14                                 # (a ledge: lighter than what is over it)
            c = mix(c, DUST, min(0.8, dust * (0.5 + vn(x, y, seed + 5, 9)) + (0.36 if up else 0)))
            out.px[i] = list(c) + [255]
    return out


def dusty(im, seed, top=False, iron=()):
    """Wood after them: dried grey, checked along its grain, dust: a film on a side, thick on a `top`."""
    w, h = im.w, im.h
    out = Img(w, h)
    for y in range(h):
        for x in range(w):
            c = im.px[y * w + x][:3]
            g = sum(c) / 3
            c = shade(mix(c, (g, g * 0.93, g * 0.82), 0.55), 0.8)
            if top:
                f = 0.42 + 0.34 * vn(x, y, seed, 19) + 0.08 * h32(x, y, seed + 1)
                f *= min(1.0, 0.55 + min(x, y, w - 1 - x, h - 1 - y) / 12)           # (thinner by the edges)
            else:
                f = 0.12 + 0.16 * vn(x, y, seed, 12) + max(0.0, 0.5 - 0.07 * y - 0.25 * h32(x, 0, seed + 2))
            out.px[y * w + x] = list(mix(c, DUST, f)) + [255]
    for k in range(w * h // 500):                                                   # drying checks
        x, y, n = int(h32(k, 1, seed + 3) * w), int(h32(k, 2, seed + 3) * h), 4 + int(12 * h32(k, 3, seed + 3))
        for i in range(n):
            if x + i < w:
                out.set(x + i, y, shade(px(out, x + i, y), 0.66))
    return out


def web(im, x0, y0, sx, sy, r):
    """A cobweb in a corner."""
    for t in range(0, 91, 18):
        for q in range(r):
            a = math.radians(t)
            blend(im, x0 + sx * round(q * math.cos(a)), y0 + sy * round(q * math.sin(a)), (196, 194, 188), 0.5)
    for q in range(4, r, 4):
        for t in range(0, 91, 4):
            a = math.radians(t)
            s = q * (1 - 0.1 * abs(math.sin(math.radians(5 * t))))
            blend(im, x0 + sx * round(s * math.cos(a)), y0 + sy * round(s * math.sin(a)), (196, 194, 188), 0.4)


# --- the issue bench ----------------------------------------------------------------------------------------------------
def nosing(im, seed):
    """The top's edge along the front of a picture: the boards' end over a steel angle with its screws."""
    boards(im, 0, 0, im.w, 3, shade(TOPWOOD, 1.1), seed, 1)
    sheet(im, 0, 3, im.w, 9, STEEL, seed + 5)
    lift(im, 0, 3, im.w, 4, 1.3)
    lift(im, 0, 8, im.w, 9, 0.6)
    for x in range(12, im.w, 24):
        im.disc(x, 6, 1, shade(STEEL, 0.55))
        im.set(x - 1, 5, shade(STEEL, 1.35))


def leg(im, x, seed, w=10):
    """An angle-iron leg from the nosing to the floor, its foot plate bolted down."""
    sheet(im, x, 9, x + w, 64, shade(PAINT, 1.12), seed)
    lift(im, x, 9, x + 1, 60, 1.3)
    lift(im, x + w - 1, 9, x + w, 60, 0.6)
    lift(im, x + w - 3, 9, x + w - 1, 60, 0.86)
    bolt(im, x + w // 2 - 1, 14)
    bolt(im, x + w // 2 - 1, 53)
    x1, x2 = max(0, x - 4), min(im.w, x + w + 4)
    sheet(im, x1, 60, x2, 64, shade(PAINT, 0.95), seed + 1)
    lift(im, x1, 60, x2, 61, 1.3)


def bench_front(now):
    im, cards = Img(384, 64, (30, 34, 40)), []
    for k in range(4):
        a, b = 96 * k + 9, 96 * k + 87
        gone = now and k == 2
        # the drawer
        if not gone:
            sheet(im, a, 11, b, 29, PAINT, 3100 + k)
            rim(im, a, 11, b, 29, t=2)
            cards.append((a + 5, 15, a + 5 + card(im, a + 5, 15, WORDS[k]), 24))
            x = b - 25                                                              # its pull: a bar on two feet
            im.rect(x + 1, 22, b - 5, 24, shade(PAINT, 0.5))
            im.rect(x, 18, b - 6, 21, STEEL)
            im.rect(x, 18, b - 6, 19, shade(STEEL, 1.4))
            im.rect(x, 20, b - 6, 22, shade(STEEL, 0.66))
            for u in (x, b - 8):
                im.rect(u, 17, u + 2, 23, shade(STEEL, 0.85))
        # the sheet-steel panel under it, pressed in, on four bolts
        sheet(im, a, 31, b, 57, shade(PAINT, 0.9), 3120 + k)
        rim(im, a, 31, b, 57, f=0.24)
        sheet(im, a + 8, 36, b - 8, 52, shade(PAINT, 0.8), 3130 + k)
        rim(im, a + 8, 36, b - 8, 52, up=False, t=2)
        for x in (a + 4, b - 5):
            for y in (35, 53):
                im.disc(x, y, 1, shade(STEEL, 0.75))
                im.set(x - 1, y - 1, shade(STEEL, 1.3))
        im.rect(a, 57, b, 58, (20, 22, 26))
        sheet(im, a, 58, b, 64, (52, 54, 58), 3140 + k)                             # the kick board, set back
        lift(im, a, 58, b, 60, 0.6)
    for k in range(5):
        leg(im, min(384 - 10, max(0, 96 * k - 5)), 3150 + k)
    nosing(im, 3160)
    lift(im, 0, 9, im.w, 11, 0.55)                                                  # the top's shadow
    if now:
        im = age(im, 3170, start=0.76, paper=cards)
        a, b = 96 * 2 + 9, 96 * 2 + 87                                              # the drawer gone: its hole, the runners
        for y in range(10, 31):
            for x in range(a, b):
                d = min(x - a, b - 1 - x, 30 - y)
                im.set(x, y, shade((92, 90, 84), 0.1 + max(0, 7 - d) * 0.05 + (0.12 if y > 26 else 0)))
        for x1, x2 in ((a, a + 7), (b - 7, b)):
            im.rect(x1, 24, x2, 26, shade(STEEL, 0.5))
            im.rect(x1, 26, x2, 27, (24, 22, 20))
        web(im, a, 10, 1, 1, 13)
    return im


def bench_end(now):
    im = Img(96, 64, (30, 34, 40))
    sheet(im, 9, 10, 87, 57, shade(PAINT, 0.92), 3200)
    rim(im, 9, 10, 87, 57, f=0.24)
    sheet(im, 18, 17, 78, 50, shade(PAINT, 0.82), 3201)
    rim(im, 18, 17, 78, 50, up=False, t=2)
    spray(img_put(im, 48 - width("STORE 6", 1, "w") // 2, 31), stencil_mask("STORE 6", 1, bridged=False), (222, 220, 206), 3202, 0.05)
    for x in (13, 82):
        for y in (14, 33, 53):
            im.disc(x, y, 1, shade(STEEL, 0.75))
            im.set(x - 1, y - 1, shade(STEEL, 1.3))
    sheet(im, 9, 58, 87, 64, (52, 54, 58), 3203)
    lift(im, 9, 57, 87, 60, 0.55)
    leg(im, 0, 3204)
    leg(im, 86, 3205)
    nosing(im, 3206)
    lift(im, 0, 9, im.w, 11, 0.55)
    return age(im, 3210, start=0.76) if now else im


def bench_top(now):
    """As the man at the counter looks at it (his right the picture's right, the wall at its top), then turned to lie."""
    im = Img(384, 96)
    boards(im, 0, 0, 384, 96, TOPWOOD, 3300, 3)
    for y in (16, 48, 80):
        for x in range(12, 384, 90):
            im.disc(x, y, 1, shade(STEEL, 0.6))
    x1, y1, x2, y2 = 14, 36, 370, 86                                                # the mat the goods are laid out on
    for y in range(y1, y2):
        for x in range(x1, x2):
            k = 1.35 if (y - y1) % 4 == 0 else 0.8 if (y - y1) % 4 == 2 else 1
            im.set(x, y, shade(RUBBER, k * (0.94 + 0.12 * h32(x, y, 3301))))
    rim(im, x1, y1, x2, y2, f=0.4, t=2)
    lift(im, x1 + 2, y2, x2 + 2, y2 + 2, 0.66)
    if now:
        im = dusty(im, 3310, top=True)
        for k in range(5):                                                          # the mat split and shrunk
            x = 40 + 74 * k + int(20 * h32(k, 0, 3311))
            for t in range(6 + int(26 * h32(k, 1, 3311))):
                x += int(3 * h32(k, t, 3312)) - 1
                im.set(x, y2 - 1 - t, (34, 32, 30))
                im.set(x + 1, y2 - 1 - t, (62, 58, 52))
    for a, b, c, d in ((0, 92, 384, 96), (0, 0, 4, 96), (380, 0, 384, 96)):         # the nosing's upper face
        sheet(im, a, b, c, d, shade(STEEL, 0.95), 3320, 0)
        rim(im, a, b, c, d, f=0.25)
    for x in range(12, 384, 24):
        im.disc(x, 94, 1, shade(STEEL, 0.55))
    if now:
        edge = age(im, 3330, dust=0.3, start=0.7)
        for y in range(96):
            for x in range(384):
                if y >= 92 or x < 4 or x >= 380:
                    im.px[y * 384 + x] = edge.px[y * 384 + x]
    out = Img(96, 384)
    for y in range(96):
        for x in range(384):
            out.px[x * 96 + 95 - y] = im.px[y * 384 + x]
    return out


# --- the crates ---------------------------------------------------------------------------------------------------------
def strap(im, x, seed, w=5):
    """A steel strap over the boards, from top to foot, nailed."""
    lift(im, x + w, 0, x + w + 1, im.h, 0.6)
    for y in range(im.h):
        for i in range(w):
            im.set(x + i, y, shade((118, 122, 124), (1.25, 1.05, 1, 0.95, 0.7)[i] * (0.94 + 0.1 * h32(i, y, seed))))
    for y in range(5, im.h, max(10, im.h // 4 - 1)):
        im.disc(x + w // 2, y, 1, (60, 60, 64))
        im.set(x + w // 2 - 1, y - 1, (190, 192, 194))


def batten(im, x1, y1, x2, y2, seed):
    down = y2 - y1 > x2 - x1
    boards(im, x1, y1, x2, y2, shade(WOOD, 0.86), seed, 1, down)
    rim(im, x1, y1, x2, y2, f=0.28)
    lift(im, x1, y2, x2, y2 + 1, 0.6)
    if down:
        lift(im, x2, y1, x2 + 1, y2, 0.6)
    n = max(2, (y2 - y1 if down else x2 - x1) // 20)
    for k in range(n):
        t = (k + 0.5) / n
        x, y = ((x1 + x2) // 2, int(y1 + t * (y2 - y1))) if down else (int(x1 + t * (x2 - x1)), (y1 + y2) // 2)
        im.disc(x, y, 1, (70, 66, 62))
        im.set(x - 1, y - 1, (170, 164, 150))


def rusty(im, x1, x2, seed):
    """The straps' iron, rusted through its shine."""
    for y in range(im.h):
        for x in range(x1, x2):
            f = 0.35 + 0.65 * vn(x, y, seed, 6)
            im.set(x, y, mix(px(im, x, y), RUST[min(2, int(3 * vn(x, y, seed + 1, 3)))], f * 0.85))


def crate_side(word, now, seed):
    im = Img(96, 48)
    boards(im, 0, 5, 96, 48, WOOD, seed, 3)
    spray(img_put(im, 48 - width(word, 2, "w") // 2, 13), stencil_mask(word, 2), INK, seed + 9)
    small = "STORE 6"
    spray(img_put(im, 48 - width(small, 1, "w") // 2, 34), stencil_mask(small, 1, bridged=False), INK, seed + 10, 0.05)
    batten(im, 0, 5, 9, 48, seed + 11)
    batten(im, 87, 5, 96, 48, seed + 12)
    batten(im, 0, 0, 96, 5, seed + 13)                                              # the lid's edge
    lift(im, 9, 5, 87, 7, 0.55)
    lift(im, 0, 46, 96, 48, 0.55)
    if now:
        im = dusty(im, seed + 20)
        if word == "AMMO":
            web(im, 9, 6, 1, 1, 14)
    return im


def crate_lid(now, seed):
    im = Img(96, 96)
    boards(im, 0, 0, 96, 96, WOOD, seed, 5)
    from gfx_theatre25 import stencil_six                                           # (the store's number, as over its opening)
    stencil_six(im, 48, 48, 44, seed + 9)
    if now:
        im = dusty(im, seed + 20, top=True)
    for x in (12, 79):
        strap(im, x, seed + 11)
        if now:
            rusty(im, x, x + 5, seed + 21)
    if now:                                                                         # (the dust lies on the straps as well)
        for y in range(96):
            for x in range(96):
                if 12 <= x < 17 or 79 <= x < 84:
                    im.set(x, y, mix(px(im, x, y), DUST, 0.2 + 0.3 * vn(x, y, seed + 22, 9)))
        web(im, 1, 1, 1, 1, 18)
    rim(im, 0, 0, 96, 96, f=0.3, t=2)
    return im


# --- the shutter's bottom bar, the wall behind the handle ---------------------------------------------------------------
def shutter(im, now, seed):
    """`im`, slats (gfx_dayreturn.slats) at their own size: twice that, the last 16 rows (8 units) the bottom bar: a
    steel channel with its bolts, a rubber lip under it."""
    w, h = im.w * 2, im.h * 2
    out = Img(w, h)
    for y in range(h):
        for x in range(w):
            out.px[y * w + x] = list(im.px[(y // 2) * im.w + x // 2])
    bar = Img(w, 16)
    c = (168, 174, 178) if not now else (140, 146, 150)
    sheet(bar, 0, 0, w, 11, c, seed, 0.3)
    lift(bar, 0, 0, w, 1, 1.3)
    lift(bar, 0, 1, w, 2, 1.12)
    lift(bar, 0, 9, w, 10, 0.8)
    lift(bar, 0, 10, w, 11, 0.55)
    for x in range(12, w, 24):
        bolt(bar, x, 5, shade(c, 1.05))
    for y in range(11, 16):
        for x in range(w):
            bar.set(x, y, shade(RUBBER, (0.7, 1.35, 1.05, 0.9, 0.6)[y - 11] * (0.94 + 0.12 * h32(x, y, seed + 1))))
    if now:
        bar = age(bar, seed + 2, rust=0.5, foot=1, start=0.74)
        for x in range(w):                                                          # the lip perished: nicks in it
            if vn(x, 0, seed + 3, 5) > 0.72:
                for y in range(13, 16):
                    bar.set(x, y, (22, 20, 20))
    out.px[(h - 16) * w:] = [list(p) for p in bar.px]
    return out


def underside():
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            c = RUBBER if 3 <= x % 8 < 6 else (118, 122, 126)
            im.set(x, y, shade(c, (0.7, 1.05, 0.9, 1.3, 1.05, 0.8, 0.9, 0.75)[x % 8] * (0.94 + 0.1 * h32(x, y, 3500))))
    return im


BOX = (-13, 41, 13, 87)                 # the switch box on its wall: y1, z1, y2, z2
PIVOT = 64                              # its arm's


def handle_wall(im, z0, up):
    """The wall behind the switch box, `im` (its row 0 at the height z0, its middle the box's): the shadow the box and
    its arm throw on it, to the lower right."""
    y1, z1, y2, z2 = BOX
    cx = im.w // 2
    for z in range(z1 - 5, z2 - 2):
        for y in range(y1 + 3, y2 + 5):
            d = min(y2 + 5 - y, z - (z1 - 6))
            blend(im, cx + y, z0 - 1 - z, (0, 0, 0), min(0.34, 0.12 * d))
    z = PIVOT + (12 if up else -20)
    for k in range(3):                                                              # the knob's, beside the box's
        im_r = 3 - k
        for j in range(-im_r, im_r + 1):
            blend(im, cx + y2 + 5 + k, z0 - 1 - (z + j), (0, 0, 0), 0.12)
    return im


# --- the models -----------------------------------------------------------------------------------------------------------
PLATE = (0, 300, 216, 60)               # the plate STORE in the new skin: 36 x 10 units, 6 dots a unit
DOOR_AT, DOOR_W, DOOR_H = 220, 60, 200  # a locker's door in the old skin, five side by side; 3 dots a unit
SIDE = (306, 220, 57, 204)              # a locker's side; a shelf's top from above:
SHELF = (370, 220, 45, 292)


def picture(m, pts, rect, n):
    """The part `rect` of the skin on a face: its corners from the top left on, clockwise as one looks at it."""
    x, y, w, h = rect
    m.quad(list(pts), [(a / B.SKIN, 1 - b / B.SKIN) for a, b in
                       ((x + 0.5, y + 0.5), (x + w - 0.5, y + 0.5), (x + w - 0.5, y + h - 0.5), (x + 0.5, y + h - 0.5))], n)


def lockers_two():
    """MAP22's lockers with other things on them: a folded groundsheet, two tins."""
    m = C.lockers(top=False)
    z = 73.4
    m.box(4, -26, z, 16, -8, z + 2.6, "oil")
    m.box(4.4, -25.6, z + 2.6, 15.8, -8.4, z + 5, "oil")
    m.box(9, -26.2, z, 10.4, -7.8, z + 5.3, "beech")                                # its strap
    for y, mat, h in ((8, "red", 9), (16.5, "steel", 7.4)):
        m.rod((9, y, z), (9, y, z + h), 3.6, mat, 12)
        m.rod((9, y, z + h), (9, y, z + h + 0.7), 3.8, "dark", 12)
    return m


def rack_old():
    """MAP22's rack (gfx_crew22.rack) after forty years: the shelves bare but for what nobody wanted; one has come off its
    upright at one end and hangs."""
    m = B.Bay()
    W, D, H = 64, 15, 88
    for y in (-W, -1, W - 2):
        for x in (0.5, D - 2):
            m.box(x, y, 0, x + 1.5, y + 2, H, "paint")
        for z in (24, 60):
            m.box(2, y + 0.6, z, D - 2, y + 1.4, z + 1.6, "paint")
    a, b, c, d = 6, 28, 50, 72

    def shelf(z, y1, y2, drop=0.0):
        """A shelf from y1 to y2, its far end `drop` lower: the sheet, its rolled front edge."""
        p = lambda x, y, up: (x, y, z + up - drop * (y - y1) / (y2 - y1))
        x1, x2 = 0.8, D - 0.4
        x, y, w, h = SHELF
        u = lambda v: y + (v + W) / (2 * W) * h                                     # (the same dust for one place, whole or not)
        picture(m, [p(x1, y1, 0), p(x2, y1, 0), p(x2, y2, 0), p(x1, y2, 0)], (x, u(y1), w, u(y2) - u(y1)), (0, 0, 1))
        m.face([p(x1, y1, -1.4), p(x2, y1, -1.4), p(x2, y2, -1.4), p(x1, y2, -1.4)], "steel", (0, 0, -1))
        m.beam(p(D - 0.6, y1, -2.6), (0, y2 - y1, -drop), (0.6, 0, 0), (0, 0, 3), "paint")
        for e in (y1, y2):
            m.face([p(x1, e, 0), p(x2, e, 0), p(x2, e, -1.4), p(x1, e, -1.4)], "steel", (0, 1 if e == y2 else -1, 0))
        return p

    shelf(a, -W + 0.3, W - 0.3)
    shelf(b, -W + 0.3, W - 0.3)
    shelf(c, -W + 0.3, 0)
    shelf(c, 1, W - 2.4, 15)
    shelf(d, -W + 0.3, W - 0.3)
    # on the lowest: a box with its lid gone, the lid leaning on it; what slid off the hanging shelf
    y1, y2, z = -57, -35, a
    m.box(2, y1, z, 13, y2, z + 1, "deal")
    for x in (2, 12):
        m.box(x, y1, z + 1, x + 1, y2, z + 14, "deal")
    for y in (y1, y2 - 1):
        m.box(3, y, z + 1, 12, y + 1, z + 14, "deal")
    for y in (y1 + 1.2, y2 - 2.8):
        m.box(13, y, z, 13.5, y + 1.6, z + 14, "beech")
    m.beam((4, -33.6, z), (0, 5.6, 13), (9, 0, 0), (0, -0.9, 0.4), "deal")
    m.rod((5, 40, a + 3.4), (12.4, 46, a + 3.4), 3.4, "oil", 12)                    # a tin on its side
    C.coil(m, 7.5, 20, a, 5, "black", 2)
    m.box(3, -14, b, 11, -11.6, b + 11, "oil")                                      # a book of issue, one fallen flat
    m.box(3, -10, b, 13, -1.4, b + 2, "black")
    m.rod((7, 34, b), (7, 34, b + 1), 5.4, "brass", 12)                             # a helmet
    m.rod((7, 34, b + 1), (7, 34, b + 5.4), 4.6, "brass", 12, r2=2.4)
    m.rod((7.5, -50, c), (7.5, -50, c + 9), 3.4, "steel", 10)                       # a tin
    C.crate(m, 2, -30, 13, -8, d, 10)                                               # on the top: a box, still shut
    return m


def lockers_old(open_door=None):
    """MAP22's three lockers after forty years; `open_door` (0 to 2): that one's door has swung back on its hinges and dropped."""
    m = B.Bay()
    W, D, H = 32, 19, 72
    m.box(1, -W + 1, 0, D - 1, W - 1, 4, "dark")
    m.box(0.3, -W - 0.4, H, D + 0.6, W + 0.4, H + 1.4, "paint")
    m.box(0.5, -W, 4, D, W, 5, "paint")
    m.box(0.5, -W + 0.8, 5, 1.2, W - 0.8, H, "paint")                                # the back
    w = 2 * W / 3
    for k in range(4):
        y = min(W - 0.8, max(-W, -W + k * w - 0.4))
        m.box(1.2, y, 5, D, y + 0.8, H, "dark")
    for y, n in ((-W - 0.02, -1), (W + 0.02, 1)):                                   # the sides, their rust a picture
        a, b = (0.5, D) if n < 0 else (D, 0.5)
        picture(m, [(a, y, H), (b, y, H), (b, y, 4), (a, y, 4)], SIDE, (0, n, 0))
    for k in range(3):
        y1, y2 = -W + k * w + 0.8, -W + (k + 1) * w - 0.8
        rect = (DOOR_W * ((k + (3 if open_door is not None else 0)) % 5), DOOR_AT, DOOR_W, DOOR_H)
        for z in (14, 54):
            m.box(D + 0.2, y1 - 0.5, z, D + 1.3, y1 + 0.6, z + 6, "steel")
        if k != open_door:
            m.box(D, y1, 5.4, D + 1, y2, H - 1.4, "paint")
            picture(m, [(D + 1.02, y1, H - 1.4), (D + 1.02, y2, H - 1.4), (D + 1.02, y2, 5.4), (D + 1.02, y1, 5.4)], rect, (1, 0, 0))
            m.box(D + 1, (y1 + y2) / 2 - 3.4, 49, D + 1.4, (y1 + y2) / 2 + 3.4, 53, "brass")
            m.box(D + 1, y2 - 4, 34, D + 1.6, y2 - 1.6, 41, "steel")
            m.box(D + 1.6, y2 - 3.6, 37, D + 3, y2 - 2, 38.6, "steel")
            continue
        t, tall = math.radians(146), 65.2                                           # the leaf, swung out and dropped
        out, tip = (math.sin(t), math.cos(t)), -0.07
        a = (out[0] * (y2 - y1), out[1] * (y2 - y1), tip * (y2 - y1))
        down = (-tip * out[0] * -tall, -tip * out[1] * -tall, -tall)
        n = (math.cos(t), -math.sin(t), 0)
        top = (D + 0.8, y1 + 0.4, H - 1.8)
        m.beam(top, a, down, n, "paint", top=(rect[0] + 0.5, rect[1] + 0.5, rect[0] + rect[2] - 0.5, rect[1] + rect[3] - 0.5))
        at = lambda u, v, q: tuple(top[i] + a[i] * u + down[i] * v + n[i] * q for i in range(3))
        for u, v, u2, v2, q, mat in ((0.8, 0.42, 0.92, 0.53, 0.6, "steel"), (0.33, 0.24, 0.67, 0.3, 0.4, "brass")):
            p = at(u, v, 1)
            m.beam(p, tuple(c * (u2 - u) for c in a), tuple(c * (v2 - v) for c in down), tuple(c * q for c in n), mat)
        m.box(1.2, y1 - 0.4, 57, D - 0.6, y2 + 0.4, 58, "paint")                    # inside: the hat shelf, a hook, a tin
        m.rod((1.2, (y1 + y2) / 2, 50), (4, (y1 + y2) / 2, 50.6), 0.6, "steel", 6)
        m.rod((9, y1 + 6, 5), (9, y1 + 6, 13), 3.4, "oil", 10)
    m.rod((9, -17, H + 1.4), (9, -17, H + 2.4), 5.6, "brass", 12)                   # a helmet left on the one, a box on the other
    if open_door is None:
        m.rod((9, -17, H + 2.4), (9, -17, H + 7), 4.8, "brass", 12, r2=2.4)
    else:
        C.crate(m, 3, 2, 15, 22, H + 1.4, 11)
    return m


def handle(up):
    """The switch box of the store's shutter: a steel box on the wall, its lid on four screws, a slot down its middle and
    the arm out of it, `up` or down; the plate STORE on two feet over it; the conduit up to the ceiling. (It stands 1 off
    its wall: `back`.)"""
    m = B.Bay()
    y1, z1, y2, z2 = BOX
    back = -0.9
    m.box(back, y1, z1, 6, y2, z2, "paint")
    m.box(6, y1 + 0.6, z1 + 0.6, 6.4, y2 - 0.6, z2 - 0.6, "dark")                   # the lid's gasket
    m.box(6.4, y1 + 0.2, z1 + 0.2, 7.6, y2 - 0.2, z2 - 0.2, "paint")
    for y in (y1 + 2.6, y2 - 2.6):
        for z in (z1 + 2.6, z2 - 2.6):
            m.rod((7.6, y, z), (8.3, y, z), 1.1, "steel", 8)
    for y in (y1 - 2.4, y2):                                                        # its lugs on the wall
        for z in (z1 + 5, z2 - 8):
            m.box(back, y, z, 1, y + 2.4, z + 3, "steel")
    m.box(7.6, -4, PIVOT - 14, 8, 4, PIVOT + 14, "steel")                           # the slot in its steel surround
    m.box(8, -1.7, PIVOT - 12, 8.1, 1.7, PIVOT + 12, "black")
    s = 1 if up else -1
    m.rod((8, -3.4, PIVOT), (8, 3.4, PIVOT), 2.6, "steel", 12)                       # the boss
    a, b = (8, 0, PIVOT), (19, 0, PIVOT + 13 * s)
    m.rod(a, b, 1.25, "steel", 10, r2=1.0)
    m.rod((b[0] - 1.2, 0, b[2] - 1.7 * s), (b[0] + 1.9, 0, b[2] + 2.6 * s), 2.3, "red", 12)       # the grip
    m.rod((b[0] + 1.9, 0, b[2] + 2.6 * s), (b[0] + 2.7, 0, b[2] + 3.7 * s), 2.3, "red", 12, r2=1.1)
    for z, word in ((PIVOT + 17, "up"), (PIVOT - 17, "down")):                  # an arrow over and under the slot
        d = 1 if word == "up" else -1
        m.face([(7.7, -2.2, z - 0.6 * d), (7.7, 2.2, z - 0.6 * d), (7.7, 0, z + 2.6 * d)], "enamel", (1, 0, 0))
    m.rod((2.4, 0, z2), (2.4, 0, z2 + 2.4), 2.2, "steel", 10)                       # the gland, the conduit
    m.rod((2.4, 0, z2 + 2.4), (2.4, 0, 255.5), 1.3, "steel", 8)
    for z in (134, 176, 218):
        m.box(back, -3.2, z, 1.2, 3.2, z + 2.4, "dark")
        m.box(1.2, -1.9, z, 4.1, 1.9, z + 2.4, "dark")
    z = 101                                                                         # the plate, clear of the arm as one looks up at it
    for y in (-14, 14):
        m.rod((back, y, z + 5), (5, y, z + 5), 0.9, "steel", 6)
    m.box(4.6, -18, z, 5.4, 18, z + 10, "black")
    picture(m, [(5.44, -18, z + 10), (5.44, 18, z + 10), (5.44, 18, z), (5.44, -18, z)], PLATE, (1, 0, 0))
    return m


def plate():
    x, y, w, h = PLATE
    im = Img(w, h, (34, 34, 38))
    yellow = (232, 200, 60)
    for j in range(4, h - 4):
        for i in range(4, w - 4):
            im.set(i, j, shade(yellow, 1.05 - 0.12 * j / h + 0.02 * h32(i, j, 3600)))
    rim(im, 4, 4, w - 4, h - 4, f=0.2, t=2)
    k = 6
    for i, j in stencil_mask("STORE", k, "w", bridged=False):
        im.set((w - width("STORE", k, "w")) // 2 + i, (h - 5 * k) // 2 + j, (30, 30, 32))
    for i in (14, w - 15):
        bolt(im, i, h // 2, STEEL, 2.4)
    return im


def locker_door(k):
    """A door 20 x 66.6 units, three dots a unit, as new; then forty years."""
    im = Img(DOOR_W, DOOR_H)
    c = B.IRON["paint"]
    sheet(im, 0, 0, DOOR_W, DOOR_H, shade(c, 1.05), 3700 + k)
    rim(im, 0, 0, DOOR_W, DOOR_H, t=2)
    for y in (16, 25, 34, 166, 175):                                                # louvres
        im.rect(12, y, DOOR_W - 12, y + 3, (22, 24, 28))
        lift(im, 12, y + 3, DOOR_W - 12, y + 5, 1.4)
        lift(im, 11, y - 1, DOOR_W - 11, y, 0.75)
    im = age(im, 3710 + 7 * k, dust=0.22, foot=30, start=0.7)
    for q in range(3 + k % 3):                                                      # scrapes, and a dent
        x, y, n = 8 + int(40 * h32(q, k, 3720)), 45 + int(100 * h32(q, k, 3721)), 6 + int(18 * h32(q, k, 3722))
        for t in range(n):
            blend(im, x + t, y + t // 4, (150, 150, 146), 0.6)
            blend(im, x + t, y + t // 4 + 1, (30, 30, 32), 0.4)
    return im


def put(sk, im, x0, y0):
    for y in range(im.h):
        sk.px[(y0 + y) * sk.w + x0:(y0 + y) * sk.w + x0 + im.w] = [list(p) for p in im.px[y * im.w:(y + 1) * im.w]]


def skin_new():
    sk = B.skin(False)
    put(sk, plate(), *PLATE[:2])
    return sk


def skin_old():
    """gfx_bay22's old skin with its iron done again, for a shut room: the paint chalky, rust in patches, dust on the faces
    that look up (the lightest shades); the lockers' doors and sides, the shelves."""
    sk, new = B.skin(True), B.skin(False)
    for row, mat in enumerate(B.ROWS):
        for y in range(row * B.CELL_H, (row + 1) * B.CELL_H):
            for x in range(B.SHADES * B.CELL_W):
                c, col = px(sk, x, y), x // B.CELL_W
                if mat not in ("brass", "enamel"):
                    c = px(new, x, y)
                    g = sum(c) / 3
                    c = shade(mix(c, (g * 1.02, g * 0.98, g * 0.9), 0.42), 0.8)
                    f = vn(x, y, 3800 + row, 9)
                    if f > 0.62 and mat != "black":                                 # (black: rubber, cable)
                        c = mix(c, shade(RUST[1 + int(2 * vn(x, y, 3810, 4)) % 2], 0.4 + 0.9 * col / 15), min(0.45 if mat == "dark" else 0.6, (f - 0.62) * 5))
                if col >= 13:
                    c = mix(c, DUST, 0.42 + 0.2 * vn(x, y, 3811, 7))
                sk.set(x, y, c)
    for k in range(5):
        put(sk, locker_door(k), DOOR_W * k, DOOR_AT)
    im = Img(SIDE[2], SIDE[3])
    sheet(im, 0, 0, im.w, im.h, shade(B.IRON["paint"], 0.8), 3820)
    rim(im, 0, 0, im.w, im.h)
    put(sk, age(im, 3821, dust=0.18, foot=30, start=0.68), *SIDE[:2])
    im = Img(SHELF[2], SHELF[3])
    sheet(im, 0, 0, im.w, im.h, B.IRON["steel"], 3830, 0)
    im = age(im, 3831, dust=0.0)
    for y in range(im.h):                                                           # dust, and where things stood in it
        for x in range(im.w):
            f = 0.5 + 0.3 * vn(x, y, 3832, 15)
            for cx, cy, r in ((22, 40, 11), (20, 118, 9), (24, 196, 11), (22, 224, 9), (21, 262, 12)):
                d = math.hypot(x - cx, y - cy)
                if d < r:
                    f *= 0.35
                elif d < r + 1.5:
                    f = min(0.9, f * 1.2)
            im.set(x, y, mix(px(im, x, y), DUST, f))
    put(sk, im, *SHELF[:2])
    return sk


MODELS = {"C": ("ajstorec", lockers_two), "D": ("ajstored", rack_old), "E": ("ajstoree", lockers_old),
          "F": ("ajstoref", lambda: lockers_old(2)), "G": ("ajstoreg", lambda: handle(True)),
          "H": ("ajstoreh", lambda: handle(False))}


def pictures():
    """{name: (picture at twice its size, is it a flat)}: the bodies'."""
    out = {}
    for now, n in ((False, ""), (True, "N")):
        out["AJSFBF" + n] = bench_front(now), False
        out["AJSFBE" + n] = bench_end(now), False
        out["AJSFBT" + n] = bench_top(now), True
        out["AJSFCA" + n] = crate_side("ARMOUR", now, 3400), False
        out["AJSFCB" + n] = crate_side("AMMO", now, 3440), False
        out["AJSFLA" + n] = crate_lid(now, 3480), True
        out["AJSFLB" + n] = crate_lid(now, 3520), True
    return out


def make(out, shutters):
    """`shutters` {name: (its slats at their own size, is it NOW's)}: the store's (gfx_theatre25.store)."""
    ims = pictures()
    for name, (im, now) in shutters.items():
        ims[name] = shutter(im, now, 3540 + now), False
    entries = []
    for name, (im, flat) in ims.items():
        out[f"patches/{name}H.png"] = im.png()
        entries.append(f'{"Flat" if flat else "WallTexture"} "{name}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                       f'\tWorldPanning\n\tPatch "{name}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// PINK's store, its furniture and its shutter (tools/gfx_storefit.py), twice the size\n"
                                 + "".join(entries)).encode()
    out["flats/AJSFU.png"] = underside().png()
    out["models/ajstore.png"], out["models/ajstoren.png"] = skin_new().png(), skin_old().png()
    for name, build in MODELS.values():
        out[f"models/{name}.obj"] = build().obj()
    for f in "ABCDEFGH":
        out[f"sprites/AJSG{f}0.png"] = Img(4, 4, B.IRON["steel"]).png()              # (the models' sprites: never seen)
