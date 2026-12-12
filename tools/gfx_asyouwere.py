"""MAP30 "As You Were" (tools/map_asyouwere.py): the plates over the bus's doors at the stop, each saying where its
door goes (PLAN.md, "MAP30 "As You Were": the level as designed for its first version", the bus's line: "THE SAME
STOP / FORTY YEARS ON", "... FORTY YEARS BACK", "... TEN YEARS BACK", "... TEN YEARS ON").

  AJ30P<livery><k>   the piece over a door of the bus (its upper, 64 by 48 on the wall) with a plate screwed over the
                     place the route's plate had, drawn at twice the size (patch AJ30P<livery><k>H, textures.txt);
                     <livery> the bus's (B the old bus NOW and AFTER, E bus 10 THEN and BEFORE: their own piece over a
                     door with no number, AJ?N0, under it), <k> 1 FORTY YEARS ON, 2 FORTY YEARS BACK, 3 TEN YEARS
                     BACK, 4 TEN YEARS ON.
Every name begins AJ30P.
"""
import random

from gfx import Img, unpng, DIGITS, shade
from gfx_bus import blend, RUST

WORDS = {1: "FORTY YEARS ON", 2: "FORTY YEARS BACK", 3: "TEN YEARS BACK", 4: "TEN YEARS ON"}
PLATES = {"B": (1, 2), "E": (1, 3, 4)}      # which each bus carries (map_asyouwere.PLATE)
GLYPHS = dict(DIGITS, K=("10001", "10010", "11100", "10010", "10001"))
ENAMEL, INK, RULE = (236, 232, 218), (26, 24, 26), (160, 34, 28)


def write(im, s, x, y, c):
    for n, ch in enumerate(s):
        for j, row in enumerate(GLYPHS[ch]):
            for i, on in enumerate(row):
                if on == "1":
                    im.set(x + n * 6 + i, y + j, c)


def centred(im, s, y, c):
    write(im, s, (im.w - (len(s) * 6 - 1)) // 2, y, c)


def doubled(src):
    im = Img(src.w * 2, src.h * 2)
    for y in range(im.h):
        row = src.px[(y // 2) * src.w:(y // 2 + 1) * src.w]
        im.px[y * im.w:(y + 1) * im.w] = [list(row[x // 2]) for x in range(im.w)]
    return im


def plate(base, k, old):
    im = doubled(base)                                   # 128 by 96: the stripe at the top is 22 high at this size
    x1, y1, x2, y2 = 8, 30, 120, 88
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, shade(im.px[(y2 + 4) * im.w + 64][:3], 0.6))   # its shadow on the body
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, INK, 2)
    im.rect(x1 + 3, y1 + 3, x2 - 3, y1 + 4, (255, 255, 250))                              # the light on its edge
    for cx in (x1 + 5, x2 - 6):                                                           # its two screws
        im.rect(cx - 1, y1 + 5, cx + 1, y1 + 7, (120, 118, 112))
    centred(im, "THE SAME STOP", y1 + 11, INK)
    im.rect(x1 + 12, y1 + 25, x2 - 12, y1 + 27, RULE)
    centred(im, WORDS[k], y1 + 35, RULE if k in (2, 3) else INK)
    if old:                                              # the old bus's: forty years on it, the rust from its screws
        rnd = random.Random(3000 + k)
        for cx in (x1 + 5, x2 - 6):
            for j in range(1, 14):
                blend(im, cx, y1 + 7 + j, RUST, 0.5 - j * 0.03)
        for _ in range(60):
            blend(im, rnd.randrange(x1 + 2, x2 - 2), rnd.randrange(y1 + 2, y2 - 2), (150, 130, 96), 0.35)
    return im


def make(out):
    entries = []
    for L, ks in PLATES.items():
        base = unpng(out[f"textures/AJ{L}N0.png"])
        for k in ks:
            im = plate(base, k, L == "B")
            out[f"patches/AJ30P{L}{k}H.png"] = im.png()
            entries.append(f'WallTexture "AJ30P{L}{k}", {base.w}, {base.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n'
                           f'\tPatch "AJ30P{L}{k}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP30's plates over the bus's doors (tools/gfx_asyouwere.py), twice the size\n"
                                 + "".join(entries)).encode()
