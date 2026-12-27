"""What the field-trial crew's issue room over the depot (gfx_crew22: MAP22 THEN) has left NOW, forty years on, in MAP22 and
in MAP10 (the bodies and their places: pinkyard22.crew_left; PLAN.md, "The room over the depot NOW").

Each picture is THEN's own, laid as THEN lays it (the flats by world position), doubled and aged there: NAME + H in patches,
put together at half the size in textures.txt.
  AJDPCT   144 x 40   the counter's front and back (AJ22CT0): the paint chalky, flaked off to the grey wood where hands and
                      boots were, dust on every ledge; one panel split
  AJDPCE    24 x 40   its end (AJ22CE0)
  AJDPCB   144 x 24   (flat) its top (AJJ1BW), under dust
  AJDPKA, AJDPKB   48 and 32 x 24   the crates' sides (AJWOOD)          AJDPLA, AJDPLB  (flats) their lids
The rack and the lockers are gfx_storefit's old ones (AJSG D and E, its skin ajstoren.png); the lamp over the counter is a
model of its own in the same skin, AJSG I: gfx_crew22.lamp, its bulb dead, its shade hanging askew."""
import gfx_bay22 as B
import gfx_crew22 as C
from gfx import Img, shade, unpng
from gfx_dogs3 import vn
from gfx_power import h32, mix
from gfx_storefit import DUST, RUST, dusty, px, web
from pinkyard22 import COUNTER, CRATE_H, CRATES, STEP

BARE = (124, 110, 92)                   # wood that was under paint, dried grey


def rosy(im):
    """The colours for the room's light NOW (ajarmap.ROSE, which takes a quarter of the green): without it the bare wood
    looks pink there. The pictures by themselves look greener than what is seen."""
    for i, p in enumerate(im.px):
        im.px[i] = [int(p[0] * 0.88), int(min(255, p[1] * 1.13)), int(p[2] * 0.96), 255]
    return im


def laid(tile, w, h, x=0, y=0):
    """`tile` repeated over w x h, its column x and row y first, each dot four."""
    im = Img(2 * w, 2 * h)
    for r in range(2 * h):
        for c in range(2 * w):
            im.set(c, r, px(tile, (x + c // 2) % tile.w, (y + r // 2) % tile.h))
    return im


def flat_of(tile, box):
    """A flat as it lies over `box` by world position."""
    a, b, c, d = box
    return laid(tile, c - a, d - b, a % 64, -d % 64)


def counter(im, seed, split=None):
    """The counter's face (at twice its size) forty years on. `split`: the column a panel has cracked along."""
    w, h = im.w, im.h
    lum = [sum(p[:3]) / 3 for p in im.px]
    out = Img(w, h)
    for y in range(h):
        for x in range(w):
            i = y * w + x
            c = im.px[i][:3]
            g = sum(c) / 3
            grain = 0.86 + 0.2 * vn(x * 3, y // 6, seed + 7, 5) + 0.08 * h32(x, y // 9, seed + 8)
            if y < 8:                                                                   # the top's edge: worn round, dust on it
                c = mix(shade(mix(c, (g, g * 0.93, g * 0.82), 0.55), 0.86), DUST, (0.5, 0.42, 0.3, 0.2, 0.14, 0.1, 0.06, 0)[y])
            elif y >= h - 10:                                                          # the kick board: scuffed, its foot in dust
                f = vn(x, y, seed + 3, 6)
                c = mix(shade(c, 1.15), BARE, 0.55 if f > 0.66 else 0.12)
                c = mix(c, DUST, 0.1 + 0.1 * max(0, y - h + 6))
            else:
                jump = max(abs(lum[i] - lum[i - 2]) if x > 1 else 0, abs(lum[i] - lum[i + 2]) if x < w - 2 else 0,
                           abs(lum[i] - lum[i + 2 * w]) if y < h - 12 else 0)
                f = 0.56 * vn(x, y, seed, 15) + 0.3 * vn(x, y, seed + 1, 5) + 0.14 * h32(x, y, seed + 2)
                f += 0.07 * (jump > 12) + 0.1 * max(0.0, (y - h + 34) / 24) + 0.08 * max(0.0, (20 - y) / 12)
                if f > 0.655:                                                            # flaked to the wood
                    c = shade(mix(BARE, (g, g, g), 0.35), grain * (0.72 if jump > 12 else 0.95))
                else:
                    c = shade(mix(c, (g * 1.02, g * 1.02, g * 0.94), 0.36), 0.9)
                    if f > 0.63:                                                         # the paint's lifted edge
                        c = shade(c, 1.24)
                    elif vn(x * 2, y // 3, seed + 4, 9) > 0.68:                             # dirt run down it
                        c = shade(c, 0.86)
                if lum[i] - lum[i - 2 * w] > 12:                                          # a ledge
                    c = mix(c, DUST, 0.5)
                c = mix(c, DUST, 0.06 + 0.12 * vn(x, y, seed + 5, 14))
            out.set(x, y, c)
    if split:
        x = split
        for y in range(20, h - 20):                                                     # the panel split along its grain
            x += (h32(y // 5, 1, seed + 6) > 0.72) - (h32(y // 5, 2, seed + 6) > 0.72) if y % 5 == 0 else 0
            out.set(x, y, (20, 18, 16))
            out.set(x + 1, y, shade(px(out, x + 1, y), 1.3))
    return out


def planks(im, seed, top=False):
    """AJWOOD (at twice its size: upright boards of 18, a dark joint between two) dried grey, each board its own way, the
    joints opened, checks along the grain, nails at the boards' ends rusted; dust: a film, thick on a `top`."""
    w, h = im.w, im.h
    out = Img(w, h)
    for y in range(h):
        for x in range(w):
            c, n = px(im, x, y), (x + 9) // 18
            g = sum(c) / 3
            c = shade(mix(c, (g * 1.04, g * 0.95, g * 0.82), 0.5), (1.02 if top else 1.12) * (0.86 + 0.28 * h32(n, 1, seed)))
            c = shade(c, 0.86 + 0.28 * vn(x * 4, y // 5, seed + n, 6))                       # the grain
            if (x + 9) % 18 in (0, 1):
                c = shade(c, 0.5)
            if top:
                f = (0.36 + 0.34 * vn(x, y, seed + 40, 19) + 0.08 * h32(x, y, seed + 41)) * min(1.0, 0.55 + min(x, y, w - 1 - x, h - 1 - y) / 12)
            else:
                f = 0.08 + 0.16 * vn(x, y, seed + 40, 12) + max(0.0, 0.5 - 0.09 * y - 0.2 * h32(x, 0, seed + 42))
            out.set(x, y, mix(c, DUST, f))
    for k in range(w * h // 420):                                                       # checks
        x, y, n = int(h32(k, 1, seed + 3) * w), int(h32(k, 2, seed + 3) * h), 5 + int(14 * h32(k, 3, seed + 3))
        for i in range(n if (x + 9) % 18 > 3 else 0):
            if y + i < h:
                out.set(x, y + i, shade(px(out, x, y + i), 0.66))
    for x in range(18, w, 18):
        for y in (8, h - 9):
            if h32(x, y, seed + 5) < 0.12:                                                 # (one is out: its hole)
                out.set(x, y, (24, 20, 16))
                continue
            for k in range(1, 6):
                if y + k < h:
                    out.set(x, y + k, mix(px(out, x, y + k), RUST[1], 0.45 - 0.08 * k))
            for a, b in ((0, 0), (1, 0), (0, 1), (1, 1)):
                if x + a < w:
                    out.set(x + a, y + b, RUST[0] if a + b else RUST[2])
    return out


def lids(tile, box, seed):
    im = planks(flat_of(tile, box), seed, top=True)
    if seed % 2:
        web(im, 0, 0, 1, 1, 14)
    return im


def pictures(out):
    """{name: (picture at twice its size, is it a flat)}."""
    src = lambda path: unpng(out[path])
    top, wood, lid = src("flats/AJJ1BW.png"), src("textures/AJWOOD.png"), src("flats/AJWOOD.png")
    ims = {"AJDPCT": (counter(laid(src("textures/AJ22CT0.png"), COUNTER[2] - COUNTER[0], STEP), 4100, split=164), False),
           "AJDPCE": (counter(laid(src("textures/AJ22CE0.png"), COUNTER[3] - COUNTER[1], STEP), 4105), False),
           "AJDPCB": (dusty(flat_of(top, COUNTER), 4110, top=True), True)}
    for k, n, seed in zip(CRATES, "AB", (4121, 4140)):
        ims["AJDPK" + n] = planks(laid(wood, k[2] - k[0], CRATE_H), seed), False
        ims["AJDPL" + n] = lids(lid, k, seed + 2), True
    return {name: (rosy(im), flat) for name, (im, flat) in ims.items()}


def lamp_old():
    """gfx_crew22.room_lamp forty years on: dead, a tilt on its shade, the flex a little off the plumb."""
    m = B.Bay()
    top = C.ROOM_CEIL - C.FLOOR - 40
    z = top - 56
    m.rod((0, 0, top - 1.5), (0, 0, top), 3, "dark", 8)
    m.rod((0.4, 0.8, z + 8), (0, 0, top - 1.5), 0.5, "black", 5)
    ax = lambda d: (0.4 + 0.13 * (8 - d), 0.8 + 0.2 * (8 - d), z + d)                       # along the shade's leaning axis
    m.rod(ax(5), ax(9), 1.8, "steel", 8)
    m.rod(ax(0), ax(5), 9, "oil", 14, caps=False, r2=2)
    m.rod(ax(-0.8), ax(0), 9.3, "oil", 14, caps=False)
    m.rod(ax(0.4), ax(0.6), 8.4, "steel", 14)
    m.rod(ax(-2.6), ax(0.4), 1.6, "dark", 8, r2=2.4)
    return m


def make(out):
    entries = []
    for name, (im, flat) in pictures(out).items():
        out[f"patches/{name}H.png"] = im.png()
        entries.append(f'{"Flat" if flat else "WallTexture"} "{name}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                       f'\tWorldPanning\n\tPatch "{name}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// The room over MAP22's and MAP10's depot NOW: what the crew left (tools/gfx_depotroom.py), twice the size\n"
                                 + "".join(entries)).encode()
    out["models/ajstorei.obj"] = lamp_old().obj()
    out["sprites/AJSGI0.png"] = Img(4, 4, B.IRON["steel"]).png()                       # (the model's sprite: never seen)
