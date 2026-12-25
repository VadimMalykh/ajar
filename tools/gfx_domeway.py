"""The steel door on the way round the dome's door (tools/domeway.py; MAP10, MAP22): AJ22V + T THEN / N NOW + L towards the
library, S towards the passage with its bolt shot, D with it drawn. 64 by 256 as every door's face (gfx_museum.face): the
leaf its lowest 96 rows, over it the architrave and the observatory's low wall (its porches' and the passage's). THEN
the leaf is painted, in the grey-green of works; NOW the paint is forty years older, rust at its foot, its edges and
round its rivets. The bolt stands at the leaf's foot, so that it is seen under the head of the opening once the leaf
hangs open (the lowest 32 rows): a plate, two keeps, the bar with its knob; shot it goes down past the leaf's foot into
the floor, drawn it stands DRAW higher and the lower keep is empty."""
import random

from gfx import Img, shade
import gfx_observatory as go
import gfx_museum as mu
import map_hinges7 as seven

H = 256
FOOT = H                                # the row under the leaf's last
DRAW = 15
PAINT = {True: (118, 134, 122), False: (104, 112, 102)}
RUST = ((112, 62, 34), (92, 48, 28), (134, 78, 42))
IRON = {True: (66, 70, 76), False: (62, 54, 48)}
BAR = {True: (188, 194, 202), False: (150, 128, 108)}


def steel(then):
    im = Img(64, H)
    c = PAINT[then]
    im.rect(0, H - 96, 64, H, c)
    im.frame(0, H - 96, 64, H, shade(c, 0.5), 3)
    im.rect(3, H - 93, 61, H - 92, shade(c, 1.25))
    im.rect(3, H - 92, 4, H - 3, shade(c, 1.15))
    for y in (H - 84, H - 50, H - 12):                       # its bands, a rivet every 11
        im.rect(3, y, 61, y + 4, shade(c, 0.82))
        im.rect(3, y, 61, y + 1, shade(c, 1.15))
        im.rect(3, y + 4, 61, y + 5, shade(c, 0.6))
        for x in range(9, 60, 11 if y != H - 50 else 23):
            im.disc(x, y + 2, 1, shade(c, 1.4))
    im.noise(5, 2201)
    if not then:
        r = random.Random(2202)
        def blot(x, y, col):
            if 0 <= x < 64 and H - 96 <= y < H:
                p = im.px[y * 64 + x]
                p[:3] = [int(v * 0.35 + w * 0.65) for v, w in zip(p[:3], col)]
        for x in range(64):                                  # the foot, eaten from the floor up
            for y in range(H - r.choice((3, 4, 5, 6, 8, 11)), H):
                blot(x, y, r.choice(RUST))
        for y0 in (H - 84, H - 50, H - 12):                  # ... runs from the bands
            for _ in range(9):
                x, n = r.randrange(3, 61), r.randrange(4, 20)
                for y in range(y0 + 4, y0 + 4 + n):
                    if r.random() < 0.8:
                        blot(x, y, RUST[1])
        for _ in range(16):                                  # ... and blisters
            x, y = r.randrange(4, 60), r.randrange(H - 92, H - 8)
            for _ in range(r.randrange(4, 14)):
                blot(x + r.randrange(-2, 3), y + r.randrange(-2, 3), r.choice(RUST))
    return im


def bolt(im, then, drawn):
    iron, bar = IRON[then], BAR[then]
    up = DRAW if drawn else 0
    x0, x1 = 21, 43                                          # the plate, screwed on at its corners
    top = FOOT - 54
    im.rect(x0 + 1, top + 1, x1 + 2, FOOT - 1, shade(PAINT[then], 0.45))        # (its shadow on the leaf)
    im.rect(x0, top, x1, FOOT - 2, iron)
    im.rect(x0, top, x1, top + 1, shade(iron, 1.6))
    im.rect(x0, top, x0 + 1, FOOT - 2, shade(iron, 1.4))
    im.rect(x0, FOOT - 3, x1, FOOT - 2, shade(iron, 0.5))
    for x in (x0 + 3, x1 - 4):
        for y in (top + 4, FOOT - 7):
            im.rect(x, y, x + 2, y + 2, shade(iron, 1.7))
            im.set(x + 1, y + 1, shade(iron, 0.4))
    im.rect(28, top + 3, 37, FOOT - 2, shade(iron, 0.45))                       # the slot it runs in
    lo, hi = FOOT - up, FOOT - 36 - up                                          # the bar, round: light down its middle
    for x, k in zip(range(29, 36), (0.55, 0.8, 1.05, 1.25, 1.05, 0.75, 0.5)):
        im.rect(x, hi, x + 1, lo, tuple(min(255, v) for v in shade(bar, k)))
    im.rect(29, hi, 36, hi + 1, shade(bar, 1.2))
    if drawn:
        im.rect(29, lo - 1, 36, lo, shade(bar, 0.4))
    ky = hi + 8                                                                 # its knob, on a stem to the right
    im.rect(34, ky - 1, 46, ky + 2, shade(bar, 0.85))
    im.rect(34, ky + 2, 46, ky + 3, shade(bar, 0.4))
    im.disc(48, ky, 3, shade(bar, 0.6))
    im.disc(48, ky, 2, bar)
    im.set(47, ky - 1, (236, 238, 240) if then else (196, 176, 150))
    for y in (FOOT - 11, FOOT - 47):                                            # the two keeps over it
        im.rect(25, y, 40, y + 6, shade(iron, 1.25))
        im.rect(25, y, 40, y + 1, shade(iron, 2.0))
        im.rect(25, y + 5, 40, y + 6, shade(iron, 0.4))
        im.rect(39, y, 40, y + 6, shade(iron, 0.6))
        for x in (26, 38):
            im.set(x, y + 3, shade(iron, 0.4))


def make(out):
    n = seven.LOOK
    if not n:
        return
    wall = mu.wall(go.LOOKS[n]["low"], 128, seed=int(n))     # the walls it stands in, in line with their pattern
    import domeway
    lo = domeway.A[1]
    for then in (True, False):
        for what, s in (("L", lo % 64), ("S", -lo % 64), ("D", -lo % 64)):
            im = steel(then)
            if what != "L":
                bolt(im, then, what == "D")
            out[f"textures/{domeway.tex(then, what)}.png"] = mu.face(wall, s, im, (70, 74, 82)).png()
