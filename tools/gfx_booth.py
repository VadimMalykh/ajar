"""The control booth trial's pictures (map BOOTH, tools/map_booth.py; src/zscript/booth.zs).

  textures/AJBOLV, AJBOLVN   the lever HALL LIVE on the machine's face in the booth: a steel panel 64 by 128 (the
                             booth's height; laid on 44 of wall, so its letters stand a little narrow), a brass plate
                             with the words at eye height, the lever (gfx_uturn's) at hand height; N pulled
  textures/AJBORL, AJBORLN   the lever RELEASE, the same
Each pair is a switch (animdefs.txt, appended): the lever moves and clacks when it is used.
"""
from gfx import Img, shade
import gfx_uturn

FONT = dict(gfx_uturn.FONT, V="101101101101010")
assert all(len(g) == 15 for g in FONT.values())
STEEL, RIM, BRASS, INK = gfx_uturn.STEEL, gfx_uturn.RIM, gfx_uturn.BRASS, gfx_uturn.INK


def text(im, s, x, y, c, sc=2):
    for n, ch in enumerate(s):
        g = FONT[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    im.rect(x + (n * 4 + i) * sc, y + j * sc, x + (n * 4 + i + 1) * sc, y + (j + 1) * sc, c)


def panel(words, on, lamp):
    """64 by 128: a steel panel, a brass plate with `words` (lines) round eye height (41 over the floor: row 87 from
    the top), the lever at hand height (its middle 36 over the floor). `lamp`: the colour of the lamp on the lever's
    plate when it is pulled."""
    im = Img(64, 128, STEEL)
    im.noise(5, 6401)
    im.frame(0, 0, 64, 128, RIM, 2)
    for x in (5, 58):
        for y in (5, 122):
            im.disc(x, y, 1, shade(STEEL, 1.4))
    h = 14 * len(words) + 6
    top = 40
    im.rect(3, top, 61, top + h, BRASS)
    im.frame(3, top, 61, top + h, shade(BRASS, 0.6), 2)
    for i, s in enumerate(words):
        text(im, s, 32 - gfx_uturn.width(s) // 2, top + 5 + 14 * i, INK)
    cy = 128 - 36
    iron, rim, dark = (52, 54, 58), (176, 140, 66), (22, 22, 24)
    im.rect(17, cy - 4, 47, cy + 30, (30, 26, 20))
    im.rect(18, cy - 5, 46, cy + 29, rim)
    im.rect(20, cy - 3, 44, cy + 27, iron)
    im.disc(32, cy + 2, 3, lamp if on else (70, 60, 50))
    im.rect(30, cy + 8, 34, cy + 26, dark)
    im.disc(32, cy + 17, 3, (120, 122, 128))
    y1, y2 = (cy + 17, cy + 25) if on else (cy + 9, cy + 17)
    im.rect(31, y1, 33, y2, (190, 190, 196))
    gy = cy + 25 if on else cy + 9
    im.rect(27, gy - 3, 37, gy + 3, (200, 50, 40))
    im.rect(27, gy - 3, 37, gy - 2, (240, 120, 100))
    return im


LEVERS = {"AJBOLV": (("HALL", "LIVE"), (220, 60, 50)), "AJBORL": (("RELEASE",), (60, 200, 90))}


def make(out):
    for name, (words, lamp) in LEVERS.items():
        out[f"textures/{name}.png"] = panel(words, False, lamp).png()
        out[f"textures/{name}N.png"] = panel(words, True, lamp).png()
    out["animdefs.txt+"] = out.get("animdefs.txt+", b"") + "".join(f"switch {n} on pic {n}N tics 0\n" for n in LEVERS).encode()


if __name__ == "__main__":
    import sys
    d = {}
    make(d)
    for k, v in d.items():
        if k.endswith(".png"):
            with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
                f.write(v)
