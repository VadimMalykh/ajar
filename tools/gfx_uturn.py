"""The return wall lab's pictures (map UTURN, tools/map_uturn.py; src/zscript/uturn.zs).

  textures/AJUTL1, AJUTL1N   the lever THE COMPANY (east wall): a steel panel 128 by 160 (the hall's height), a brass
                             plate with the words at eye height, the lever (gfx.lever's) at hand height; N pulled
  textures/AJUTL2, AJUTL2N   the lever A SHOT THROUGH A DOOR IS NOBODY'S: ON / OFF (west wall), the same
Both pairs are switches (animdefs.txt, appended): the lever moves and clacks when it is used.
"""
from gfx import Img, shade
from gfx_rig import FONT

FONT = dict(FONT, **{
    "H": "101101111101101", "M": "101111111101101", "N": "110101101101101", "Y": "101101010010010",
    "'": "010010000000000", "/": "001001010100100", "L": "100100100100111", "K": "101110100110101",
    # the rig's own letters went proportional on 2026-12-09 (its ":" , "." and W are no longer three dots wide):
    # the three-wide forms these panels were drawn with, kept here
    ":": "000010000010000", ".": "000000000000010", "W": "101101101111101",
})
assert all(len(g) == 15 for g in FONT.values()), "three dots by five each: text() and width() count on it"
STEEL, RIM, BRASS, INK = (86, 92, 100), (52, 56, 62), (196, 168, 92), (40, 32, 20)


def text(im, s, x, y, c, sc=2):
    for n, ch in enumerate(s):
        g = FONT[ch]
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    im.rect(x + (n * 4 + i) * sc, y + j * sc, x + (n * 4 + i + 1) * sc, y + (j + 1) * sc, c)


def width(s, sc=2):
    return (len(s) * 4 - 1) * sc


def panel(words, on):
    """128 by 160: a riveted steel panel, a brass plate with `words` (lines) from row 14, the lever at hand height
    (its middle 52 over the foot, as gfx.lever's)."""
    im = Img(128, 160, STEEL)
    im.noise(5, 6001)
    im.frame(0, 0, 128, 160, RIM, 3)
    for x in (8, 119):
        for y in (8, 80, 151):
            im.disc(x, y, 1, shade(STEEL, 1.4))
    h = 14 * len(words) + 8
    im.rect(6, 14, 122, 14 + h, BRASS)
    im.frame(6, 14, 122, 14 + h, shade(BRASS, 0.6), 2)
    for i, s in enumerate(words):
        text(im, s, 64 - width(s) // 2, 19 + 14 * i, INK)
    cy = 160 - 52
    iron, rim, dark = (52, 54, 58), (176, 140, 66), (22, 22, 24)
    im.rect(49, cy - 25, 79, cy + 25, (30, 26, 20))
    im.rect(50, cy - 26, 78, cy + 24, rim)
    im.rect(52, cy - 24, 76, cy + 22, iron)
    im.disc(64, cy - 18, 3, (60, 200, 90) if on else (210, 60, 50))
    im.disc(64, cy - 18, 1, (200, 255, 210) if on else (255, 190, 170))
    im.rect(62, cy - 10, 66, cy + 16, dark)
    im.disc(64, cy + 3, 3, (120, 122, 128))
    y1, y2 = (cy + 3, cy + 15) if on else (cy - 9, cy + 3)
    im.rect(63, y1, 65, y2, (190, 190, 196))
    gy = cy + 15 if on else cy - 9
    im.rect(59, gy - 3, 69, gy + 3, (200, 50, 40))
    im.rect(59, gy - 3, 69, gy - 2, (240, 120, 100))
    return im


LEVERS = {"AJUTL1": ("THE", "COMPANY"), "AJUTL2": ("A SHOT", "THROUGH A DOOR", "IS NOBODY'S:", "ON / OFF")}


def make(out):
    for name, words in LEVERS.items():
        out[f"textures/{name}.png"] = panel(words, False).png()
        out[f"textures/{name}N.png"] = panel(words, True).png()
    out["animdefs.txt+"] = "".join(f"switch {n} on pic {n}N tics 0\n" for n in LEVERS).encode()


if __name__ == "__main__":
    import sys
    d = {}
    make(d)
    for k, v in d.items():
        if k.endswith(".png"):
            with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
                f.write(v)
