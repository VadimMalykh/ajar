"""The control booth trial's pictures (map BOOTH, tools/map_booth.py; src/zscript/booth.zs).

  textures/AJBOLV, AJBOLVN   the lever HALL LIVE on the machine's face in the booth: a steel panel 64 by 128 (the
                             booth's height; laid on 44 of wall, so its letters stand a little narrow), a brass plate
                             with the words at eye height, the lever (gfx_uturn's) at hand height; N pulled
  textures/AJBORL, AJBORLN   the lever RELEASE, the same
Each pair is a switch (animdefs.txt, appended): the lever moves and clacks when it is used.

MAP11's control booth (tools/map_institute1.py; PLAN.md, "MAP11: the control booth (built 2026-12-10)"), drawn in
each of the institute's looks n (gfx_institute.py), AJBX<part><n>:
  LV, LVN, RL, RLN  the levers HALL LIVE and RELEASE, 64 by 128 as the trial's, the panel in the look's steel
  BS                the booth's steel band, 64 by 32: over its glass, round the slit, beside the levers
  CB                the same, 96 by 32, with the plate CONTROL BOOTH: over the booth's east glass
  TW                TEST WALL, 144 by 160: over the pair, laid on the trim over each frame (the mouths' uppers, hung
                    from the ceiling) and on the pier between them (the hall's wall, EV)
  SQ                the machine's face (MC, its top 160) with a board TEST SEQUENCE / 1 HALL LIVE / 2 HALL CLEAR: /
                    NIGHT ROOM OPENS, 128 by 160: the machine's west face by the booth's door
  GT                the steel gate to the night room on the hall's wall (EV), 64 by 160, with NIGHT ROOM over it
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


def panel(words, on, lamp, steel=STEEL, rim=RIM):
    """64 by 128: a steel panel, a brass plate with `words` (lines) round eye height (41 over the floor: row 87 from
    the top), the lever at hand height (its middle 36 over the floor). `lamp`: the colour of the lamp on the lever's
    plate when it is pulled."""
    im = Img(64, 128, steel)
    im.noise(5, 6401)
    im.frame(0, 0, 64, 128, rim, 2)
    for x in (5, 58):
        for y in (5, 122):
            im.disc(x, y, 1, shade(steel, 1.4))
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
    make11(out)


# === MAP11's control booth, in the institute's looks ============================================================
def make11(out):
    import gfx_institute as I
    from gfx import DIGITS, unpng
    from gfx_cinema import paste
    DIGITS.setdefault("Q", ("01110", "10001", "10101", "10010", "01101"))
    DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))
    trim = unpng(out["textures/AJTRIM.png"])
    switches = []
    for n in I.LOOKS:
        steel = {1: (40, 40, 44), 2: (128, 150, 172), 3: I.KHAKI}[n]      # the machine's (gfx_institute.machine)
        rim = shade(steel, 0.55)
        for name, (words, lamp) in (("LV", (("HALL", "LIVE"), (220, 60, 50))), ("RL", (("RELEASE",), (60, 200, 90)))):
            out[f"textures/AJBX{name}{n}.png"] = panel(words, False, lamp, steel, rim).png()
            out[f"textures/AJBX{name}{n}N.png"] = panel(words, True, lamp, steel, rim).png()
            switches.append(f"AJBX{name}{n}")
        out[f"textures/AJBXBS{n}.png"] = band(n, steel, 64).png()
        cb = band(n, steel, 96)
        I.plate(cb, "CONTROL BOOTH", 48, 11, n)
        out[f"textures/AJBXCB{n}.png"] = cb.png()
        out[f"textures/AJBXTW{n}.png"] = test_wall(n, trim).png()
        out[f"textures/AJBXSQ{n}.png"] = sequence(n).png()
        out[f"textures/AJBXGT{n}.png"] = gate(n, paste).png()
    out["animdefs.txt+"] = out["animdefs.txt+"] + "".join(f"switch {n} on pic {n}N tics 0\n" for n in switches).encode()


def band(n, steel, w):
    """The booth's steel, w by 32: a plate of the machine's metal with a rim and rivets."""
    im = Img(w, 32, steel)
    im.noise(4, 6410 + n)
    im.frame(0, 0, w, 32, shade(steel, 0.55), 2)
    im.rect(2, 2, w - 2, 3, shade(steel, 1.3))
    for x in range(8, w, 16):
        for y in (6, 26):
            im.disc(x, y, 1, shade(steel, 1.45))
    return im


def test_wall(n, trim):
    """144 by 160, x 328..472 of the test wall: over each frame's mouth (x 0..64 and 80..144, the top 64 rows, hung
    from the ceiling) the trim the frames have, over the pier (x 64..80, all 160) the hall's wall (EV); across the
    three, a plate TEST WALL."""
    import gfx_institute as I
    im = I.on_wall(n, "EV", 144, 328 % 64)
    for x0 in (0, 80):
        for y in range(64):
            for x in range(64):
                im.px[y * 144 + x0 + x] = list(trim.px[y * 64 + x])
    I.plate(im, "TEST WALL", 72, 22, n)
    return im


def sequence(n):
    """128 by 160, the machine's west face by the booth's door (its top 160: the face is hung from the ceiling) with a
    board screwed on it: the test's sequence."""
    import gfx_institute as I
    from gfx import text
    mc = I.machine(n)
    im = Img(128, 160)
    im.px = [list(p) for p in mc.px[:128 * 160]]
    ground, ink = I.PLATE[n]
    x0, y0, x1, y1 = 10, 34, 118, 92
    im.rect(x0, y0, x1, y1, ground)
    im.frame(x0, y0, x1, y1, shade(ink, 0.7) if n != 3 else (90, 84, 70), 2)
    for x, y in ((x0 + 4, y0 + 4), (x1 - 5, y0 + 4), (x0 + 4, y1 - 5), (x1 - 5, y1 - 5)):
        im.disc(x, y, 1, (120, 116, 104))
    for k, s in enumerate(("TEST SEQUENCE", "1 HALL LIVE", "2 HALL CLEAR:", "NIGHT ROOM OPENS")):
        text(im, s, 64 - (len(s) * 6 - 1) // 2, y0 + 7 + k * 12 + (2 if k else 0), ink, 1)
    im.rect(x0 + 8, y0 + 18, x1 - 8, y0 + 19, shade(ink, 0.8))      # (a rule under the heading)
    return im


def gate(n, paste):
    """64 by 160: the steel gate to the night room, 124 high, at the foot of the hall's wall (EV), NIGHT ROOM over it.
    Hung from the hall's ceiling (the upper not pegged to the gate): open, the 36 over the opening show the plate."""
    import gfx_institute as I
    im = I.on_wall(n, "EV", 64, 2160 % 64)
    steel = (132, 138, 148)
    g = Img(64, 124, steel)
    g.noise(5, 6420 + n)
    g.frame(0, 0, 64, 124, shade(steel, 0.5), 3)
    for y in (14, 52, 90):
        g.rect(3, y, 61, y + 3, shade(steel, 0.7))
        for x in (8, 32, 56):
            g.disc(x, y + 1, 2, (200, 204, 210))
    paste(im, g, 0, 36)
    # (the plate's own: plate() pads 3 a side, and NIGHT ROOM is 59 wide: 2 here, so that it is whole in 64)
    ground, ink = I.PLATE[n]
    im.rect(0, 20, 64, 31, ground)
    im.frame(0, 20, 64, 31, shade(ink, 0.8) if n != 3 else (90, 84, 70), 1)
    I.text(im, "NIGHT ROOM", 3, 23, ink, 1)
    return im


if __name__ == "__main__":
    import sys
    d = {}
    make(d)
    for k, v in d.items():
        if k.endswith(".png"):
            with open(f"{sys.argv[1]}/{k.split('/')[-1]}", "wb") as f:
                f.write(v)
