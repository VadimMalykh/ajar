"""MAP21's test frame and the night keys' box (Vadim, 2026-12-23; PLAN.md, "MAP21: the forty-year door in a test
frame, a rough version"; tools/map_longrun.py stand(), tools/post21.py key_box()). A rough version: the last look is
the second stage's.

The test frame, THEN new pine, NOW (the name + N) the same forty years on, grey and dusty, the paper tag gone:
  AJ21TW   64x64    plain timber (a wall and a flat): the feet, every top
  AJ21TP   16x144   a post's face (twice the size)
  AJ21TS   64x128   the boards that close its sides, laid from their top
  AJ21TF   64x160   over the mouth, z 96 to the ceiling (three times the size): the lintel with the plate TEST FRAME and
                    the paper tag, FOUND HUNG ON A TOWN BUS. NOT OURS., in the depot fitters' look
                    (gfx_dayreturn.fitters_tag_on), over it the props and their brace up to the ceiling
  AJ21TC   64x160   the same height on its sides and its back: boards between two props
  AJ21TB   96x144   its back (twice the size): boards, two battens, TEST FRAME stencilled
The night keys' box THEN:
  AJ21KB0, AJ21KB1  64x64 (four times the size): the plate DUTY ROOM / NIGHT KEYS 1 AND 2 over two locks; the locks
                    empty, both keys turned
  AJ21KS   64x64    its sides; AJ21KT its top (a flat)
"""
import random

from gfx import Img, shade, text
from gfx_longrun import ALU, GB, INK, bevel, lamp, screw

PINE, GREY = (208, 172, 116), (124, 110, 92)
PLATE, PLATE_OLD = (240, 238, 228), (164, 156, 136)
CARD, PENCIL = (226, 204, 150), (52, 48, 60)


def boards(im, x1, y1, x2, y2, c, wide, seed, across=False, seam=1):
    """Boards `wide` pixels wide in the box (upright; `across`: lying), each its own shade, with grain and a seam."""
    rnd = random.Random(seed)
    n = (y2 - y1 if across else x2 - x1)
    tone = [0.93 + 0.14 * rnd.random() for _ in range(n // wide + 2)]
    grain = [0.96 + 0.08 * rnd.random() for _ in range(n)]
    for y in range(y1, y2):
        for x in range(x1, x2):
            u, v = (y - y1, x) if across else (x - x1, y)
            k = tone[u // wide] * grain[u] * (0.98 + 0.03 * ((v // 7 + u * 5) % 3 == 0))
            if u % wide < seam:
                k *= 0.6
            im.set(x, y, shade(c, k))
    return im


def beam(im, x1, y1, x2, y2, c, seed, across=False):
    """One sawn timber: its grain, a light and a dark edge."""
    boards(im, x1, y1, x2, y2, c, 10 ** 4, seed, across, 0)
    im.rect(x1, y1, x2, y1 + 2, shade(c, 1.15)) if across else im.rect(x1, y1, x1 + 2, y2, shade(c, 1.15))
    im.rect(x1, y2 - 2, x2, y2, shade(c, 0.6)) if across else im.rect(x2 - 2, y1, x2, y2, shade(c, 0.6))


def batten(im, x1, y1, x2, y2, half, c):
    """A brace from (x1, y1) to (x2, y2), `half` its half width, with its shadow under it."""
    L = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    for y in range(min(y1, y2), max(y1, y2)):
        for x in range(min(x1, x2) - half * 2, max(x1, x2) + half * 2):
            d = ((x - x1) * (y2 - y1) - (y - y1) * (x2 - x1)) / L
            if abs(d) <= half:
                im.set(x, y, shade(c, 1.1 if d > half - 2 else 0.7 if d < 2 - half else 1.0))


def bolt(im, x, y, r, old):
    im.disc(x + 1, y + 1, r, (50, 44, 38))
    im.disc(x, y, r, (124, 78, 48) if old else (176, 180, 186))
    im.set(x - 1, y - 1, (170, 120, 84) if old else (232, 234, 238))


def age(im, seed):
    """Forty years: dust lying lighter, dark runs, cracks along the grain."""
    rnd = random.Random(seed)
    for _ in range(im.w * im.h // 500):
        x, y, n = rnd.randrange(im.w), rnd.randrange(im.h), rnd.randrange(6, 30)
        k = rnd.choice((0.72, 0.82, 1.14))
        for d in range(n):
            if y + d < im.h:
                im.set(x, y + d, shade(im.px[(y + d) * im.w + x][:3], k))
    im.noise(5, seed + 1)


def finish(im, old, seed):
    age(im, seed) if old else im.noise(3, seed)
    return im


def words(im, s, cx, y, c, scale):
    """`s` in the 5x5 face, its middle at cx; a word's space narrower than a letter's place."""
    step = [3 * scale if ch == " " else 6 * scale for ch in s]
    x = cx - (sum(step) - scale) // 2
    for ch, d in zip(s, step):
        if ch != " ":
            text(im, ch, x, y, c, scale)
        x += d


def plate(im, x1, y1, x2, y2, s, scale, old):
    c = PLATE_OLD if old else PLATE
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (60, 48, 36))
    im.rect(x1, y1, x2, y2, c)
    im.frame(x1, y1, x2, y2, (84, 66, 58) if old else (30, 44, 92), 2)
    words(im, s, (x1 + x2) // 2, (y1 + y2 - 5 * scale) // 2, (70, 58, 54) if old else (24, 36, 84), scale)


def front(old):
    k = 3
    w, h = 64 * k, 160 * k
    c = GREY if old else PINE
    im = Img(w, h)
    boards(im, 0, 0, w, h, shade(c, 0.86), 32, 11)                            # a sheet of boards behind
    batten(im, 24, 24, w - 24, 330, 9, c)                                     # its brace
    batten(im, w - 24, 24, 24, 330, 9, shade(c, 1.05))
    for x in (0, w - 24):                                                     # the props, to the ceiling
        beam(im, x, 0, x + 24, 336, c, 12 + x)
        for y in (40, 180, 310):
            bolt(im, x + 12, y, 4, old)
    beam(im, 0, 0, w, 24, shade(c, 0.95), 14, across=True)                    # the head plate
    beam(im, 0, 336, w, h, shade(c, 1.04), 15, across=True)                   # the lintel, z 96 to 144
    for x in (6, w - 7):
        bolt(im, x, 470, 4, old)
    finish(im, old, 21)
    plate(im, 4, 342, w - 6, 372, "TEST FRAME", 3, old)
    nail = (96, 380)
    if old:                                                                   # the tag gone: its nail, a torn corner
        for i in range(9):
            im.rect(88 + i % 2, 382 + i, 88 + 16 - i - i % 3, 383 + i, (176, 160, 122))
    else:
        im.rect(12, 387, 182, 448, (96, 76, 48))                              # its shadow on the wood
        im.rect(10, 385, 180, 446, CARD)
        im.frame(10, 385, 180, 446, shade(CARD, 0.72), 1)
        for y, s in ((393, "FOUND HUNG"), (410, "ON A TOWN BUS."), (427, "NOT OURS.")):
            words(im, s, 95, y, PENCIL, 2)
    im.disc(*nail, 3, (110, 72, 48) if old else (70, 70, 76))
    return im


def column(old):
    c = GREY if old else PINE
    im = boards(Img(64, 160), 0, 0, 64, 160, shade(c, 0.86), 16, 31)
    beam(im, 0, 0, 64, 8, c, 33, across=True)
    beam(im, 0, 76, 64, 84, c, 34, across=True)
    return finish(im, old, 35)


def back(old):
    c = GREY if old else PINE
    im = boards(Img(192, 288), 0, 0, 192, 288, shade(c, 0.9), 24, 41)
    batten(im, 14, 280, 178, 150, 8, c)
    for y in (0, 122, 268):
        beam(im, 0, y, 192, y + (44 if y == 122 else 20), c, 42 + y, across=True)
        for x in (8, 183):
            bolt(im, x, y + 10, 3, old)
    finish(im, old, 45)
    words(im, "TEST FRAME", 96, 136, (74, 62, 54) if old else (44, 40, 44), 3)
    return im


def post(old):
    c = GREY if old else PINE
    im = Img(32, 288)
    beam(im, 0, 0, 32, 288, c, 51)
    for y in (12, 100, 200, 276):
        bolt(im, 16, y, 3, old)
    return finish(im, old, 53)


def box_front(turned):
    k = 4
    im = Img(64 * k, 64 * k, GB)
    bevel(im, 0, 0, im.w, im.h, GB, 4, True)
    im.noise(3, 61)
    x1, y1, x2, y2 = 10, 12, 246, 84                                          # the plate
    im.rect(x1 + 3, y1 + 3, x2 + 3, y2 + 3, shade(GB, 0.5))
    im.rect(x1, y1, x2, y2, PLATE)
    im.frame(x1, y1, x2, y2, (30, 44, 92), 3)
    words(im, "DUTY ROOM", 128, 24, (24, 36, 84), 4)
    words(im, "NIGHT KEYS 1 AND 2", 128, 62, INK, 2)
    for n, cx in ((1, 76), (2, 180)):                                         # the two locks
        im.disc(cx + 3, 165, 34, shade(GB, 0.5))
        im.disc(cx, 162, 34, shade(ALU, 0.72))
        im.disc(cx, 162, 31, ALU)
        text(im, str(n), cx - 7, 100, INK, 4)
        im.disc(cx, 162, 13, (150, 118, 52))
        im.disc(cx, 162, 11, (214, 176, 86))
        if turned:                                                            # the key in it, turned: its bow lying across
            im.rect(cx - 12, 157, cx + 13, 167, (120, 92, 36))
            im.disc(cx + 26, 162, 13, (120, 92, 36))
            im.disc(cx + 26, 162, 11, (226, 190, 98))
            im.disc(cx + 26, 162, 5, ALU)
            im.rect(cx - 11, 158, cx + 14, 165, (226, 190, 98))
        else:                                                                 # the slot, upright
            im.rect(cx - 2, 153, cx + 3, 172, (20, 18, 16))
            im.disc(cx, 157, 4, (20, 18, 16))
    lamp(im, 128, 224, 9, (110, 240, 130) if turned else (240, 72, 52), True)
    for x in (14, 238):
        for y in (98, 238):
            screw(im, x, y, GB)
    return im


def box_side():
    im = Img(64, 64, GB)
    bevel(im, 0, 0, 64, 64, GB, 1, True)
    im.noise(3, 71)
    return im


def make(out):
    """Called late, once textures.txt is made (gfx.py): the pictures drawn larger are put together there."""
    entries = []

    def big(name, im, k):
        key = f"patches/{name}H.png"
        assert key not in out, key
        out[key] = im.png()
        entries.append(f'WallTexture "{name}", {im.w}, {im.h}\n{{\n\tXScale {k}.0\n\tYScale {k}.0\n\tWorldPanning\n'
                       f'\tPatch "{name}H", 0, 0\n}}\n')

    for old, s in ((False, ""), (True, "N")):
        c = GREY if old else PINE
        wood = finish(boards(Img(64, 64), 0, 0, 64, 64, c, 32, 1), old, 3)
        out[f"textures/AJ21TW{s}.png"] = out[f"flats/AJ21TW{s}.png"] = wood.png()
        out[f"textures/AJ21TS{s}.png"] = finish(boards(Img(64, 128), 0, 0, 64, 128, shade(c, 0.9), 16, 5), old, 7).png()
        out[f"textures/AJ21TC{s}.png"] = column(old).png()
        big("AJ21TF" + s, front(old), 3)
        big("AJ21TB" + s, back(old), 2)
        big("AJ21TP" + s, post(old), 2)
    big("AJ21KB0", box_front(False), 4)
    big("AJ21KB1", box_front(True), 4)
    out["textures/AJ21KS.png"] = out["flats/AJ21KT.png"] = box_side().png()
    was = out.get("textures.txt", b"")
    was = was if isinstance(was, bytes) else was.encode()
    out["textures.txt"] = was + ("\n// MAP21's test frame and night keys' box (tools/gfx_testframe21.py), drawn larger\n"
                                 + "".join(entries)).encode()


if __name__ == "__main__":                      # python3 tools/gfx_testframe21.py <folder>: the pictures, to look at
    import os
    import sys
    pics = {}
    make(pics)
    for name, data in pics.items():
        if name.endswith(".png"):
            with open(os.path.join(sys.argv[1], name.replace("/", "_")), "wb") as f:
                f.write(data)
