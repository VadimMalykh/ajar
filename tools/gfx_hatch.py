"""The hatch door's pictures (the hatch door lab, tools/map_hatch.py; src/zscript/hatch.zs).

A stout plain door of dark stained oak, vertical planks, iron straps top and bottom, and across its middle a hatch as
wide as the leaf, shut by a shutter of horizontal boards in an iron frame (a bolt at its top, two hinges at its foot).
The hatch is the band SILL..TOP over the floor (rows 96 - TOP .. 96 - SILL of a 64 by 96 leaf): hung, the leaf is
fastened in its frame and that band is open (hatch.zs raises the floor of both recesses to SILL and lowers their
ceiling to TOP), and the two strips above and below it are drawn on the faces of the frame's mouth.

  sprites/AJHXA0        the leaf, leaning and in the hand (as AJD<c>A0); AJHZA0 the same nailed (made, not used)
  textures/AJHXHAND     the same leaf as a texture: the picture in the hand (the status bar)
  textures/AJDR16       its back, the shut face on its far side's line (as AJDR<c>; 16 is the hatch door's args[1]):
                        the same planks from behind, a ledge-and-brace, the shutter's back with its bolt
  textures/AJTR16       the surround of its far side (as AJTR<c>), flats/AJTF16 the same as a flat
  textures/AJHXLOW      hung: the leaf's lower strip (rows 96 - SILL .. 96), on the frame's mouth below the sill
  textures/AJHCLOW      the same of its back, on the far side's mouth
  textures/AJHX<t>      hung: the mouth's face above the hatch, for a frame whose trim is AJ<t> (AJTRIM, AJXA, AJXA1..6,
                        AJXA9): the leaf's upper strip (rows 0 .. 96 - TOP) at the foot, and that trim tiled above it as
                        it was (the upper texture is laid from its foot, at the recess's ceiling: 64 rows of trim end
                        where the old ceiling, 96, was)
  textures/AJHCTR16     the same of its back, above the hatch on the far side's mouth (its trim AJTR16)
"""
import random

from gfx import Img, shade, unpng

SILL, TOP = 28, 76              # hatch.zs AjarHatch.SILL, TOP: the open band, over the floor
OAK = (92, 62, 40)              # dark stained oak
IRON = (52, 52, 58)
RIVET = (120, 120, 128)
TRIM_ROWS = 256                 # trim over the upper strip: up to 96 + 256 over the floor before it tiles again
FRONT_TRIMS = ("AJTRIM", "AJXA", "AJXA1", "AJXA2", "AJXA3", "AJXA4", "AJXA5", "AJXA6", "AJXA9")
HATCH_TRIM = (110, 84, 60)      # the far side's surround: the oak, lighter


def planks(im, rnd, x0=0, x1=64, step=16, base=OAK):
    for x in range(x0, x1):
        if rnd.random() < 0.2:                            # grain
            c = shade(base, 0.86 + rnd.random() * 0.08)
            for y in range(im.h):
                im.set(x, y, c)
    for x in range(x0 + step, x1, step):                  # the joints
        im.rect(x - 1, 0, x, im.h, shade(base, 0.5))


def front():
    rnd = random.Random(1601)
    im = Img(64, 96, OAK)
    planks(im, rnd)
    im.noise(6, 1602)
    a, b = 96 - TOP, 96 - SILL                            # the hatch's rows (20 .. 68)
    for y0 in (6, 84):                                    # iron straps, riveted
        im.rect(0, y0, 64, y0 + 5, IRON)
        for x in range(6, 64, 13):
            im.disc(x, y0 + 2, 1, RIVET)
    # the hatch: an iron frame round the band, the shutter of horizontal boards inside
    im.rect(0, a - 2, 64, a + 1, IRON)
    im.rect(0, b - 1, 64, b + 2, IRON)
    sh = shade(OAK, 1.18)
    im.rect(3, a + 1, 61, b - 1, sh)
    for y in range(a + 1, b - 1, 8):
        im.rect(3, y, 61, y + 1, shade(OAK, 0.6))
    for x in (3, 60):
        im.rect(x, a + 1, x + 1, b - 1, shade(OAK, 0.55))
    for x in (12, 46):                                    # two hinges at its foot: it drops open
        im.rect(x, b - 6, x + 7, b - 1, IRON)
        im.disc(x + 3, b - 4, 1, RIVET)
    im.rect(28, a + 2, 37, a + 6, IRON)                   # the bolt at its top
    im.rect(36, a + 3, 40, a + 5, RIVET)
    im.rect(29, a + 10, 36, a + 12, shade(IRON, 1.6))     # a pull
    im.frame(0, 0, 64, 96, shade(OAK, 0.45), 3)
    im.disc(53, 77, 3, (196, 176, 120))                   # the knob, under the hatch
    return im


def back():
    rnd = random.Random(1611)
    im = Img(64, 96, shade(OAK, 0.92))
    planks(im, rnd, base=shade(OAK, 0.92))
    im.noise(6, 1612)
    a, b = 96 - TOP, 96 - SILL
    led = shade(OAK, 0.72)
    for y0 in (8, 80):                                    # two ledges and a brace between them
        im.rect(3, y0, 61, y0 + 8, led)
        im.rect(3, y0 + 7, 61, y0 + 8, shade(OAK, 0.45))
    for i in range(70):
        y = 16 + i * 64 // 70
        x = 6 + i * 52 // 70
        if not (a - 2 <= y <= b + 1):
            im.rect(x, y, x + 6, y + 2, led)
    im.rect(0, a - 2, 64, a + 1, IRON)
    im.rect(0, b - 1, 64, b + 2, IRON)
    im.rect(3, a + 1, 61, b - 1, shade(OAK, 1.05))        # the shutter's back: two battens
    for x in (14, 44):
        im.rect(x, a + 1, x + 6, b - 1, shade(OAK, 0.78))
    im.rect(26, a + 2, 38, a + 7, IRON)                   # the bolt, from this side its staple
    im.rect(30, a + 7, 34, a + 10, RIVET)
    im.frame(0, 0, 64, 96, shade(OAK, 0.4), 3)
    im.disc(11, 77, 3, (176, 158, 108))                   # the knob's other end
    return im


def nailed(im):
    """Two planks across the leaf, as gfx.py nails a colour door (AJN<c>)."""
    for y0 in (22, 62):
        for i in range(64):
            y = y0 + i // 6
            im.rect(i, y, i + 1, y + 7, (150, 110, 70))
            im.set(i, y, (90, 64, 40))
            im.set(i, y + 6, (90, 64, 40))
        for x in (5, 58):
            im.disc(x, y0 + x // 6 + 3, 1, (220, 220, 225))
    return im


def trim():
    t = Img(64, 64, shade(HATCH_TRIM, 0.7))
    t.noise(5, 36)
    for y in range(0, 64, 16):
        t.rect(0, y, 64, y + 1, shade(HATCH_TRIM, 0.4))
    for y in (6, 38):                                     # an iron band round a place a hatch door opens onto
        t.rect(0, y, 64, y + 3, IRON)
    return t


def crop(im, y1, y2):
    out = Img(im.w, y2 - y1)
    out.px = [list(p) for p in im.px[y1 * im.w:y2 * im.w]]
    return out


def upper(leaf, tr):
    """The face above the hatch: the leaf's top (96 - TOP rows) at the foot, TRIM_ROWS of trim tiled above."""
    strip = 96 - TOP
    im = Img(64, TRIM_ROWS + strip)
    for y in range(TRIM_ROWS):
        im.px[y * 64:(y + 1) * 64] = [list(p) for p in tr.px[(y % tr.h) * tr.w:(y % tr.h) * tr.w + 64]]
    im.px[TRIM_ROWS * 64:] = [list(p) for p in leaf.px[:strip * 64]]
    return im


def make(out):
    f, b = front(), back()
    out["sprites/AJHXA0.png"] = f.png(grab=(32, 96))
    out["textures/AJHXHAND.png"] = f.png()
    out["sprites/AJHZA0.png"] = nailed(front()).png(grab=(32, 96))
    out["textures/AJDR16.png"] = b.png()
    t = trim()
    out["textures/AJTR16.png"] = t.png()
    out["flats/AJTF16.png"] = t.png()
    out["textures/AJHXLOW.png"] = crop(f, 96 - SILL, 96).png()
    out["textures/AJHCLOW.png"] = crop(b, 96 - SILL, 96).png()
    for name in FRONT_TRIMS:
        out[f"textures/AJHX{name[2:]}.png"] = upper(f, unpng(out[f"textures/{name}.png"])).png()
    out["textures/AJHCTR16.png"] = upper(b, t).png()
