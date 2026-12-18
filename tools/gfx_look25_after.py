"""MAP25's AFTER, the base's art (tools/look25_after.py places it; PLAN.md, "Look: MAP25's AFTER, the board"). Only a
build with AFTER's look draws any of it (gfx.make_all: lv.AFTERSPEC). Everything here is derived from Ajar's own
pictures (already in `out`) or drawn here; nothing of the IWAD's.

  AJ0SKY3            1024 x 256  sky 3: an overcast evening (as gfx_dayreturn.sky_image draws THEN's day)
  the machine dead   AJ0MC, AJ0B4, AJ0DS, AJ0DT (flat), AJ0DU (flat), AJ0HK, AJ0X<face>: its own textures, eighty
                     years on (dead): dark, rust over the paint, every lamp and dial out, the glass broken
  the doors' third age (eighty years, beside gfx_olddoor's ten and fifty):
    (the leaf: eighty_years() below draws one, most of the paint gone, the wood grey and split, the colour left in
     traces in the panels and round the glyph, the hinges rusted through, the knob gone; NOT put in the package:
     the eighty-year leaves are tools/gfx_olddoor.py's AJE1..AJE6, the task map25-machine-after's: BLUE's marker
     shows AJE2, after25look.zs DoorSprite)
    AJ0TR<c>, AJ0TF<c>         a far side's surround (c 1..6): paint nearly gone, rust from the top
    AJ0TRIM, AJ0TRIF           a frame's recess and a fire door's jambs (from AJTRIM): rust, the paint gone
    AJ0BOLT                    a fire door's leaf AFTER (from AJBOLT)
    AJ0B0096 ...               ... and of each wider leaf (from AJBO0096 ...: ajarmap.BOLT_WIDTHS)
    AJ0XA2, AJ0XF2             the brass frame's trim: tarnished, verdigris
    AJ0FRAME                   an empty frame's face (from AJFRAME)
    AJ0CKTR, AJ0CKTF           the machine's frame AFTER (210), its trim (from AJCKTR, AJCKTF; 2026-12-05): rust, the
                               paint gone (a far side's shut face AFTER is gfx_olddoor's AJDEn: look25_after.OLD_FACE)
  the pictures that survive  sprites AJ0P, AJ0Q, ... (frame = number % 26): each spec of lv.AFTERSPEC["pictures"],
                     drawn on a transparent canvas of look25_after.canvas(spec), its top at the canvas's top (the
                     wall sprite's foot is placed at the canvas's foot), eighty years old (age80)
A look's own art: tools/gfx_look25_after_<n>.py, make(out, S) (called here, after the base's).
"""
import importlib
import math
import random

from gfx import Img, unpng
from gfx_power import Wall, mix, shade
from gfx_olddoor import HINGES, bare, grey, peel, surround, toward
import ajarmap
import look25_after as LA

RUST = (118, 58, 28)
RUST_DARK = (74, 40, 24)
STAIN = (96, 80, 56)
VERDIGRIS = (72, 124, 104)


def make(out, S):
    out["textures/AJ0SKY3.png"] = sky_evening().png()
    for old, new in S["dead"].items():
        derive(out, old, new, lambda im, s=old: dead(im, sum(map(ord, s))))
    for c in range(1, 7):
        im = surround_eighty(c)
        out[f"textures/AJ0TR{c}.png"] = im.png()
        out[f"flats/AJ0TF{c}.png"] = im.png()
    derive(out, "AJTRIM", "AJ0TRIM", lambda im: rusted(im, 3301))
    derive(out, "AJTRIMF", "AJ0TRIF", lambda im: rusted(im, 3301), kind="flats")
    derive(out, "AJBOLT", "AJ0BOLT", lambda im: rusted(im, 3302, paint=0.7))
    for w in ajarmap.BOLT_WIDTHS:                                    # the fire doors' leaves wider than 64
        if w != 64:
            derive(out, ajarmap.bolt_face(w), LA.aged_bolt(w), lambda im: rusted(im, 3302, paint=0.7))
    derive(out, "AJFRAME", "AJ0FRAME", lambda im: rusted(im, 3303, paint=0.5))
    derive(out, "AJCKTR", "AJ0CKTR", lambda im: rusted(im, 3305, paint=0.6))
    derive(out, "AJCKTF", "AJ0CKTF", lambda im: rusted(im, 3305, paint=0.6))
    derive(out, "AJXA2", "AJ0XA2", lambda im: tarnished(im, 3304))
    derive(out, "AJXF2", "AJ0XF2", lambda im: tarnished(im, 3304), kind="flats")
    for k, spec in enumerate(S["pictures"]):
        im = picture(spec, k)
        w, h = LA.canvas(spec)
        assert (im.w, im.h) == (w, h), (spec, im.w, im.h, w, h)
        out[f"sprites/{LA.PIC_SPRITES[k // 26]}{chr(65 + k % 26)}0.png"] = im.png(grab=(w // 2, h))
    for n in S["looks"]:
        try:
            mod = importlib.import_module(f"gfx_look25_after_{n}")
        except ImportError:
            continue
        mod.make(out, S)


def derive(out, old, new, fn, kind=None):
    """out[kind/new] = fn(out[kind/old]): textures or flats, as the old one is."""
    kinds = [kind] if kind else ["textures", "flats"]
    for k in kinds:
        src = out.get(f"{k}/{old}.png")
        if src is not None:
            out[f"{k}/{new}.png"] = fn(unpng(src)).png()
            return
    raise AssertionError(f"gfx_look25_after: no {old} to age into {new}")


def field(w, h, seed, cell=8):
    """Smooth value noise over w x h in [0, 1)."""
    rnd = random.Random(seed)
    gw, gh = w // cell + 2, h // cell + 2
    g = [[rnd.random() for _ in range(gw)] for _ in range(gh)]

    def at(x, y):
        fx, fy = x / cell, y / cell
        ix, iy = int(fx), int(fy)
        tx, ty = fx - ix, fy - iy
        return (g[iy][ix] * (1 - tx) * (1 - ty) + g[iy][ix + 1] * tx * (1 - ty)
                + g[iy + 1][ix] * (1 - tx) * ty + g[iy + 1][ix + 1] * tx * ty)
    return at


def runs(im, seed, n, length, col=RUST, a=0.75, top=0):
    """Rust run down from the top (or from row `top`) in n thin streaks."""
    rnd = random.Random(seed)
    for _ in range(n):
        x0 = rnd.randrange(im.w)
        ln = rnd.randint(length // 2, length)
        for x in range(x0, min(im.w, x0 + rnd.randint(1, 3))):
            for y in range(top, min(im.h, top + ln)):
                p = im.px[y * im.w + x]
                if p[3]:
                    p[:3] = toward(p, col, a * (1 - (y - top) / ln))


# =============================================================================================================
# THE SKY
# =============================================================================================================
def sky_evening():
    """Sky 3: low cloud over everything, a dull slate above going to a warm grey at the horizon, a last light low in
    the west under the cloud, once round (1024 x 256)."""
    w, h = 1024, 256
    top, low = (58, 64, 80), (168, 150, 142)
    im = Img(w, h)
    f1, f2 = field(w + 64, int(h * 2.2) + 2, 2301, 48), field(w + 64, int(h * 1.6) + 2, 2302, 16)
    for y in range(h):
        base = mix(top, low, (y / (h - 1)) ** 1.4)
        for x in range(w):
            # the cloud wraps round: blend the noise across the seam
            t = x / w
            n = 0.65 * f1(x, y * 2.2) + 0.35 * f2(x, y * 1.6)
            c = shade(base, 0.82 + 0.34 * n)
            if n > 0.58:                                                # the cloud's darker underside
                c = mix(c, (44, 46, 56), min(0.5, (n - 0.58) * 2.2) * (y / h) ** 0.5)
            # the last light: a pale band low in the west (u 0.70..0.95), under the cloud
            d = min(abs(t - 0.82), 1 - abs(t - 0.82))
            glow = max(0.0, 1 - d / 0.16) * max(0.0, (y - 150) / 106)
            c = mix(c, (214, 156, 120), 0.55 * glow * (1 - max(0.0, n - 0.5)))
            im.px[y * w + x] = list(c) + [255]
    # seam: the last 32 columns blend into the first
    for y in range(h):
        for k in range(32):
            a = (k + 1) / 33
            p, q = im.px[y * w + w - 32 + k], im.px[y * w + k]
            p[:3] = mix(p[:3], q[:3], a)
    return im


# =============================================================================================================
# THE MACHINE DEAD
# =============================================================================================================
def dead(im, seed):
    """Eighty years on: every lamp and dial out (the bright and the coloured go dark), the glass broken, the paint
    dull and greyed, rust come through in patches and run down."""
    rnd = random.Random(seed)
    rust = field(im.w, im.h, seed + 1, 10)
    for i, p in enumerate(im.px):
        if not p[3]:
            continue
        x, y = i % im.w, i // im.w
        r, g, b = p[:3]
        hi, lo = max(r, g, b), min(r, g, b)
        sat = (hi - lo) / hi if hi else 0
        if hi > 150 and sat > 0.35 or hi > 225:                       # a lamp, a dial, a lit glass: out
            q = shade(toward(p, (40, 42, 40), 0.75), 0.9 + 0.1 * rnd.random())
        else:
            q = shade(toward(p, grey(p), 0.55), 0.62 + 0.06 * rnd.random())
        n = rust(x, y)
        if n > 0.55:
            q = toward(q, RUST if n < 0.75 else RUST_DARK, min(0.8, (n - 0.55) * 3))
        p[:3] = q
    runs(im, seed + 2, max(4, im.w // 12), max(16, im.h // 2), a=0.55)
    # cracked glass: a few pale lines over the darkened lamps and screens
    cr = random.Random(seed + 3)
    for _ in range(max(2, im.w * im.h // 3000)):
        x, y = cr.randrange(im.w), cr.randrange(im.h)
        a = cr.uniform(0, math.tau)
        for k in range(cr.randint(4, 12)):
            xx, yy = int(x + k * math.cos(a)), int(y + k * math.sin(a))
            if 0 <= xx < im.w and 0 <= yy < im.h and im.px[yy * im.w + xx][3]:
                q = im.px[yy * im.w + xx]
                if max(q[:3]) < 70:
                    q[:3] = (120, 122, 118)
            a += cr.uniform(-0.4, 0.4)
    return im


def rusted(im, seed, paint=0.6):
    """Painted steel eighty years on: the paint greyed and off in patches (rust under it), rust run from the top."""
    rnd = random.Random(seed)
    f = field(im.w, im.h, seed + 1, 8)
    for i, p in enumerate(im.px):
        if not p[3]:
            continue
        x, y = i % im.w, i // im.w
        q = shade(toward(p, grey(p), paint), 0.66 + 0.06 * rnd.random())
        n = f(x, y) + 0.2 * (1 - y / im.h)
        if n > 0.62:
            q = toward(q, RUST if n < 0.8 else RUST_DARK, min(0.85, (n - 0.62) * 3.5))
        p[:3] = q
    runs(im, seed + 2, max(3, im.w // 10), max(12, im.h * 2 // 3), a=0.7)
    return im


def tarnished(im, seed):
    """Brass eighty years on: dull brown, verdigris in the hollows and in patches."""
    f = field(im.w, im.h, seed, 6)
    for i, p in enumerate(im.px):
        if not p[3]:
            continue
        x, y = i % im.w, i // im.w
        q = shade(toward(p, (110, 92, 60), 0.5), 0.72)
        n = f(x, y)
        if n > 0.5 or sum(p[:3]) < 240:
            q = toward(q, VERDIGRIS, min(0.7, 0.25 + (n - 0.5) * 2) if n > 0.5 else 0.3)
        p[:3] = q
    return im


# =============================================================================================================
# THE DOORS, EIGHTY YEARS
# =============================================================================================================
def eighty_years(c):
    """The leaf eighty years on (gfx_olddoor.fifty_years, further): most of the paint gone to grey, split wood, the
    colour still in the panels' hollows and round the glyph (enough to tell the colour), the hinges rusted through,
    the knob gone."""
    from gfx import door
    im = door(c)
    rnd = random.Random(1700 + c)
    keep = []                                             # where the colour holds: round the glyph, the panels' edges
    for i, p in enumerate(im.px):
        x, y = i % im.w, i // im.w
        glyph = p[0] > 230 and p[1] > 230 and p[2] > 220
        q = toward(p, grey(p), 0.45)
        q = shade(q, 0.6 + 0.06 * rnd.random() - 0.08 * (y / 95))
        if glyph:
            q = toward(q, (138, 126, 98), 0.7)
        im.px[i] = list(q) + [255]
        keep.append(glyph)

    def bias(x, y):
        b = 0.24 + 0.3 * (y / 95) ** 2 + (0.2 if min(x, 63 - x) < 6 else 0)
        if 17 <= x <= 47 and 9 <= y <= 43:                # round the glyph: the colour holds
            b -= 0.42
        if x in (10, 11, 52, 53) or y in (52, 53, 84, 85):   # the panels' hollows
            b -= 0.3
        return b
    off = peel(im.w, im.h, 1720 + c, bias)
    off = {(x, y) for x, y in off if not keep[y * im.w + x]}
    bare(im, off, 1740 + c)
    # the wood split: dark grain lines down the bare wood
    for x in random.Random(1760 + c).sample(range(2, 62), 7):
        y0 = rnd.randrange(30, 90)
        for y in range(y0, min(96, y0 + rnd.randint(10, 40))):
            if (x, y) in off:
                im.set(x, y, (38, 34, 30))
    # hinges rusted through, the rust run long
    for hy in HINGES:
        for x in range(0, 14):
            run = round(46 * (1 - x / 14) * rnd.uniform(0.6, 1.0))
            for y in range(hy - 4, hy + run):
                if 0 <= y < im.h:
                    k = (y - hy) / max(run, 1)
                    f = 0.9 if y < hy + 4 else max(0.2, 0.8 * (1 - k))
                    im.set(x, y, toward(im.px[y * im.w + x], RUST, f))
        im.rect(0, hy - 4, 4, hy + 5, RUST_DARK)
        im.set(1, hy, (20, 16, 14))
        im.set(2, hy + 2, (20, 16, 14))
    im.disc(53, 49, 3, (30, 26, 22))                      # the knob gone: its hole
    im.disc(53, 49, 1.5, (12, 10, 10))
    return im


def surround_eighty(c):
    """A far side's surround eighty years on (gfx_olddoor.surround_fifty, further)."""
    t = surround(c)
    rnd = random.Random(1900 + c)
    for i, p in enumerate(t.px):
        t.px[i] = list(shade(toward(p, grey(p), 0.55), 0.52 + 0.08 * rnd.random())) + [255]
    off = peel(64, 64, 1920 + c, lambda x, y: 0.2)
    bare(t, off, 1940 + c)
    for i, (x, y) in enumerate(sorted(off)):
        if (x * 7 + y * 3) % 11 == 0:
            t.set(x, y, toward(t.px[y * 64 + x], RUST, 0.5))
    runs(t, 1960 + c, 6, 44, a=0.8)
    return t


# =============================================================================================================
# THE PICTURES THAT SURVIVE
# =============================================================================================================
def blank(w, h):
    return Img(w, h, (0, 0, 0, 0))


def on_wall(w, h):
    """A transparent Wall (gfx_power's, painted by height: its top row at z h)."""
    wl = Wall(w, h, h)
    wl.im = blank(w, h)
    return wl


def picture(spec, k):
    kind = spec[0]
    w, h = LA.canvas(spec)
    im = blank(w, h)
    if kind == "letter":
        p = plate_letter(spec[1])
        im = paste_top(im, p)
        age80(im, 2400 + k, corner="tl")
    elif kind == "direction":
        wl = on_wall(w, h)
        import gfx_look24_4 as G4
        import gfx_look25 as G5
        label, side = spec[1], spec[2]
        p = G4.plate_img((label,), (1,), G5.NOW, pad=(6, 4), seed=len(label))
        wl.paste(p, (w - p.w) // 2, h)
        zb = h - p.h - 4
        pl = Img(30, 12, G5.ALU_N + (255,))
        pl.rect(1, 1, 29, 11, G5.PLATE_N)
        wl.paste(pl, w // 2 - 15, zb)
        G5.arrow(wl, w // 2, zb - 6, "E" if side < 0 else "W", G5.ORANGE_N, 7)
        im = wl.im
        age80(im, 2500 + k, corner="br")
    elif kind == "clock":
        import gfx_look25 as G5
        wl = on_wall(w, h)
        G5.clock_face(wl, w // 2, h - 21, 16, G5.NOW, G5.stopped(spec[1]))
        im = wl.im
        age80(im, 2600 + k, corner=None)
    elif kind == "notice":
        im = notice_card(spec[1], spec[2], spec[3])
        age80(im, 2700 + k, corner="bl", nail=True)
    else:
        raise AssertionError(spec)
    return im


def plate_letter(letter):
    import gfx_look24_4 as G4
    import gfx_look25 as G5
    return G4.plate_img((letter, "CORRIDOR"), (6, 1), G5.NOW, pad=(12, 6), gap=6, seed=ord(letter), chip=True)


def paste_top(im, p):
    x0 = (im.w - p.w) // 2
    for y in range(min(p.h, im.h)):
        for x in range(p.w):
            q = p.px[y * p.w + x]
            if q[3] and 0 <= x0 + x < im.w:
                im.px[y * im.w + x0 + x] = list(q)
    return im


def notice_card(label, h, lamp):
    """The fire door's card (gfx_opendoor.notice: FIRE DOOR / KEEP SHUT, the place's name over it), alone: rows
    look25_after.notice_crop of the texture, the wall round it transparent. (Its release button is not drawn AFTER:
    there is none to push.)"""
    from gfx_lefthanging import words
    r0, r1 = LA.notice_crop(label, h, lamp)
    y1, y2, by = LA.notice_rows(label, h, lamp)
    w = 64
    im = blank(w, r1 - r0)
    red, ink, card = (186, 40, 32), (40, 52, 96), (222, 218, 200)
    lines = ([(label, ink), ("-", red)] if label else []) + [("FIRE DOOR", red), ("KEEP SHUT", red)]
    x1, x2 = 3, 61
    Y1, Y2 = y1 - r0, y2 - r0
    im.rect(x1 + 1, Y1 + 1, x2 + 1, Y2 + 1, (40, 40, 40))
    im.rect(x1, Y1, x2, Y2, card)
    im.frame(x1, Y1, x2, Y2, red, 1)
    y = Y1 + 5
    for s, c in lines:
        if s == "-":
            im.rect(12, y - 2, 52, y - 1, red)
            y += 3
            continue
        words(im, s, 32 - (len(s) * 6 - 1) // 2, y, c)
        y += 10
    im.disc(32, Y1 - 0.5, 1.5, (80, 80, 84))
    return im


def age80(im, seed, corner=None, nail=False):
    """A picture eighty years on: greyed and darkened, stained in patches (never so much that it cannot be read),
    rust run from its screws or its nail, a corner gone."""
    rnd = random.Random(seed)
    f = field(im.w, im.h, seed + 1, 7)
    for i, p in enumerate(im.px):
        if not p[3]:
            continue
        x, y = i % im.w, i // im.w
        q = shade(toward(p, grey(p), 0.3), 0.8 + 0.05 * rnd.random())
        q = toward(q, (150, 128, 84), 0.18)                          # yellowed
        n = f(x, y)
        if n > 0.55:
            q = toward(q, STAIN, min(0.4, (n - 0.55) * 1.6))
        p[:3] = q
    if nail:
        runs_at(im, [(32, 0)], seed + 2, im.h * 2 // 3)
    else:
        runs_at(im, [(3, 3), (im.w - 4, 3)], seed + 2, im.h // 2)
    k = max(5, min(im.w, im.h) // 5)
    if corner:
        for yy in range(k):
            for xx in range(k - yy):
                x = xx if corner in ("tl", "bl") else im.w - 1 - xx
                y = yy if corner in ("tl", "tr") else im.h - 1 - yy
                if corner == "bl":
                    y = im.h - 1 - yy
                im.px[y * im.w + x] = [0, 0, 0, 0]


def runs_at(im, spots, seed, length):
    rnd = random.Random(seed)
    for sx, sy in spots:
        for x in range(sx - 1, sx + 2):
            if not 0 <= x < im.w:
                continue
            ln = rnd.randint(length // 2, max(length // 2 + 1, length))
            for y in range(sy, min(im.h, sy + ln)):
                p = im.px[y * im.w + x]
                if p[3]:
                    p[:3] = toward(p, RUST, 0.6 * (1 - (y - sy) / ln))
