"""The quarter lab's pictures (tools/map_quarter.py, map QUARTER; PLAN.md, "The quarter lab"): what makes the rig's two
days plain, in the Institute's manner (MAP11's walls of look 2, Thaw, under them: gfx_institute.on_wall; the tear-off
calendar of MAP21 and MAP25, gfx_longrun.calendar, drawn larger; the plate's white enamel and ink, gfx_institute.plate;
the kiosk's paper of MAP22, gfx_look22_1.p_paper, small: its masthead as bars, its date). The rig's room has a
ceiling of 160 and its walls are hung from it (a wall's row r stands 160 - r over the floor).

Each name ends in the day it shows: 5 the 15th (the rig wired, its housing shut, a lamp lit), 3 the 13th (the housing
open, its cables coiled, no lamp).
  AJ28PLn 64x64   over the rig's frame (the mouth's upper, z 96..160): the housing's top, its plate (the same on both
                  days; 36 since MAP28's outline: 2026-12-07). Since 2026-12-20 THE CLOCK DEPARTMENT / RIG 2 / BENCH
                  MACHINE, QUARTER SCALE / REACH AS SET: 36 HOURS BACK, drawn at twice the size (patch AJ28PLnH,
                  make_plates); until then RIG 2. / REACH: / 36 HOURS.
  AJ28HNn, AJ28HSn 32x256  the housing's sides, north and south of the frame, z 0..124
  AJ28TRn 64x256  the rig's two trays, IN over OUT, each with its label: the 15th the IN tray holds that morning's
                  paper (dated 15TH), the OUT tray is empty; the 13th the IN tray is empty and the OUT tray holds a
                  paper dated 15TH
  AJ28CAn 64x256  the tear-off calendar beside the rig (east wall): the day big, 15 or 13
  AJ28CBn 32x256  the second calendar, on the west wall by the doorway (seen through the leaf from the doorway)
  AJ28SGN 64x48   CALIBRATION, over the room's doorway on the corridor's side (the doorway's head at 112)
"""
import math

import gfx_institute as GI
from gfx import Img, shade, digit, text
from gfx_lefthanging import words
from gfx_look22 import NARROW

CEIL = 160
INK, BLUE_INK, RED = (30, 30, 34), (40, 70, 130), (196, 36, 30)
ENAMEL, ALU, CREAM, PAPER = (168, 186, 200), (204, 208, 212), (232, 226, 204), (238, 234, 220)
TRAYS, SIDE_N, SIDE_S, CAL_A, CAL_B, PLATE, SIGN = "AJ28TR", "AJ28HN", "AJ28HS", "AJ28CA", "AJ28CB", "AJ28PL", "AJ28SGN"


def row(z):
    return CEIL - z


def narrow(im, s, x, y, c, k=1):
    """s in the narrow face (gfx_look22's, 3 by 5, 4 apart), its top left at x, y."""
    for n, ch in enumerate(s):
        g = NARROW.get(ch)
        if not g:
            continue
        for j in range(5):
            for i in range(3):
                if g[j * 3 + i] == "1":
                    im.rect(x + (n * 4 + i) * k, y + j * k, x + (n * 4 + i + 1) * k, y + (j + 1) * k, c)


def narrow_width(s, k=1):
    return len(s) * 4 * k - k


def wall(part, w, shift=0):
    return GI.on_wall(2, part, w, shift)


def housing_side(day, north):
    """32 wide: the rig's housing beside its frame, a quarter of the machine's: blue-grey enamel edged in aluminium,
    louvres, a lamp (lit on the 15th). The 13th: its panel off, the cavity dark, its cables coiled in it."""
    im = wall("LA", 32, 0 if north else 32)
    top = row(124)
    im.rect(0, top, 32, CEIL, ENAMEL)
    im.rect(0, top, 32, top + 3, ALU)
    im.rect(30 if north else 0, top, 32 if north else 2, CEIL, shade(ENAMEL, 0.7))     # the edge next to the frame
    im.rect(0, CEIL - 6, 32, CEIL, shade(ENAMEL, 0.55))                                  # its plinth
    if day == 5:
        for y in range(top + 14, top + 44, 4):                                         # louvres
            im.rect(6, y, 26, y + 2, shade(ENAMEL, 0.62))
        im.disc(16, top + 58, 4, (60, 40, 20))
        im.disc(16, top + 58, 3, (255, 184, 60))                                       # the lamp, lit
        im.disc(15, top + 57, 1, (255, 236, 190))
        im.frame(4, top + 70, 28, top + 110, shade(ENAMEL, 0.8), 1)                    # the panel's seam and screws
        for x, y in ((6, top + 72), (25, top + 72), (6, top + 107), (25, top + 107)):
            im.set(x, y, (90, 96, 104))
    else:
        im.rect(4, top + 10, 28, CEIL - 8, (22, 24, 28))                               # the panel off: the cavity
        for k, (cy, r, c) in enumerate(((top + 40, 9, (190, 110, 60)), (top + 66, 8, (40, 40, 44)),
                                        (top + 92, 9, (170, 40, 30)), (top + 108, 7, (190, 110, 60)))):
            for a in range(3):                                                         # cables, coiled
                rr = r - 2 * a
                for t in range(0, 360, 6):
                    x = 16 + rr * math.cos(math.radians(t)) * (1.1 if k % 2 else 0.9)
                    y = cy + rr * 0.45 * math.sin(math.radians(t))
                    im.set(int(x), int(y), shade(c, 0.8 + 0.1 * a))
        im.rect(2, top + 4, 30, top + 6, ALU)                                          # the frame of the opening
    im.noise(2, 2801 + day * 2 + north)
    return im


def plate(day):
    """128 by 128, the patch AJ28PL<day>H, put together at half (64 by 64 over the frame, z 96..160; make_plates):
    the wall, the housing's top (z 96..126), and on it and the wall over it the rig's plate, drawn at twice the size
    (2026-12-20, PLAN.md "The story's experiment ...": the story's rig 2, the Institute's bench machine): THE CLOCK
    / DEPARTMENT / RIG 2 / BENCH MACHINE, / QUARTER SCALE / REACH AS SET: / 36 HOURS / BACK, the 36 ten high as it was
    (in the small face it reads badly from the doorway), RIG 2, HOURS and BACK five high, the rest half that. The
    13th: a cable's end hangs from under the plate."""
    import gfx_longrun as GL
    im = Img(64, 64, (0, 0, 0))
    base = wall("LA", 64)
    for y in range(64):                                                                # the wall's rows 0..63
        for x in range(64):
            im.px[y * 64 + x] = list(base.px[y * 64 + x])
    top = 64 - 36
    im.rect(0, top, 64, 64, ENAMEL)
    im.rect(0, top, 64, top + 2, ALU)
    im.rect(0, 62, 64, 64, shade(ENAMEL, 0.6))                                         # over the opening
    im.noise(1, 2810 + day)
    im = GL.double(im)
    p1, p2 = 6, 122                                                                    # the plate's rows (z 157..99)
    im.rect(8, p1 + 2, 124, p2 + 2, (60, 60, 64))                                      # its shadow
    im.rect(6, p1, 122, p2, (244, 244, 238))                                           # white enamel
    im.frame(6, p1, 122, p2, BLUE_INK, 2)
    for x, y in ((10, p1 + 4), (116, p1 + 4), (10, p2 - 6), (116, p2 - 6)):           # its four screws
        im.disc(x + 1, y + 1, 2, (150, 154, 160))
        im.rect(x, y + 1, x + 3, y + 2, (90, 94, 100))

    def line(t, y, c, k=1):
        GL.card_words(im, t, 64 - GL.card_width(t, k) // 2, y, c, k)
    line("THE CLOCK", p1 + 6, BLUE_INK)
    line("DEPARTMENT", p1 + 14, BLUE_INK)
    line("RIG 2", p1 + 24, BLUE_INK, 2)
    line("BENCH MACHINE,", p1 + 38, INK)
    line("QUARTER SCALE", p1 + 47, INK)
    im.rect(34, p1 + 56, 94, p1 + 57, BLUE_INK)                                        # a rule
    line("REACH AS SET:", p1 + 61, INK)
    # the number set close, as one number (digit()'s face of 3, four dots of 4), HOURS on its foot, BACK under it
    w = 12 + 4 + 12 + 8 + GL.card_width("HOURS", 2)
    x0 = 64 - w // 2
    digit(im, "3", x0, p1 + 70, RED, 4)
    digit(im, "6", x0 + 16, p1 + 70, RED, 4)
    GL.card_words(im, "HOURS", x0 + 36, p1 + 80, INK, 2)
    line("BACK", p1 + 96, INK, 2)
    if day == 3:
        for y in range(p2 + 2, 128):
            im.rect(92, y, 94, y + 1, (170, 40, 30))
            im.rect(94, y, 96, y + 1, (130, 30, 24))
    im.noise(1, 2830 + day)
    return im


def make_plates(out):
    """AJ28PL<day>: the patches AJ28PL<day>H put together at half in textures.txt (after gfx.py has written that
    file: make_all calls this late, as gfx_longrun.make_run_card)."""
    entries = []
    for day in (5, 3):
        im = plate(day)
        out[f"patches/{PLATE}{day}H.png"] = im.png()
        entries.append(f'WallTexture "{PLATE}{day}", {im.w}, {im.h}\n{{\n\tXScale 2.0\n\tYScale 2.0\n\tWorldPanning\n'
                       f'\tPatch "{PLATE}{day}H", 0, 0\n}}\n')
    old = out.get("textures.txt", b"")
    old = old if isinstance(old, bytes) else old.encode()
    out["textures.txt"] = old + ("\n// MAP28 and QUARTER: the rig's plate, twice the size (tools/gfx_quarter.make_plates)\n"
                                 + "".join(entries)).encode()


def paper(im, x1, y1, x2, y2, date):
    """A folded morning paper standing in a tray, its front page's top: the masthead as bars, a rule, the date."""
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2, (60, 58, 54))
    im.rect(x1, y1, x2, y2, PAPER)
    for a, b in ((x1 + 3, x1 + 10), (x1 + 12, x1 + 22), (x1 + 24, x1 + 31), (x1 + 33, x2 - 3)):
        im.rect(a, y1 + 2, b, y1 + 6, INK)                                             # the masthead
    im.rect(x1 + 2, y1 + 8, x2 - 2, y1 + 9, INK)
    narrow(im, date, (x1 + x2) // 2 - narrow_width(date, 2) // 2, y1 + 11, INK, 2)     # 15TH, large
    for y in range(y1 + 23, y2 - 1, 3):                                                # small print under it
        im.rect(x1 + 3, y, x2 - 3 - (6 if y % 9 == 0 else 0), y + 1, (140, 138, 130))


def trays(day):
    """64 wide on the east wall south of the housing: two wire trays, IN over OUT, on a bracket."""
    im = wall("LA", 64, 0)
    for label, z, full in (("IN", 104, day == 5), ("OUT", 70, day == 3)):
        y = row(z)
        im.rect(8, y - 9, 8 + narrow_width(label) + 6, y - 1, (244, 244, 238))       # its label
        im.frame(8, y - 9, 8 + narrow_width(label) + 6, y - 1, BLUE_INK, 1)
        narrow(im, label, 11, y - 7, BLUE_INK)
        im.rect(6, y, 58, y + 28, (70, 74, 80))                                       # the tray's back
        if full:
            paper(im, 10, y + 2, 54, y + 28, "15TH")
        for wy in (y + 18, y + 24, y + 27):                                            # its wire front
            im.rect(5, wy, 59, wy + 1, ALU)
        for wx in (5, 58):
            im.rect(wx, y, wx + 1, y + 28, ALU)
        im.rect(30, y + 28, 34, y + 33, (90, 94, 100))                                 # the bracket
    im.noise(1, 2820 + day)
    return im


def calendar(day, w, block, k):
    """A tear-off calendar's page, one bold day (gfx_longrun.calendar's, larger): w wide, the block `block` wide, its
    digits k dots a dot."""
    im = wall("LA", w, 0)
    y1, y2 = row(106), row(50)
    x1 = w // 2 - block // 2
    x2 = x1 + block
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (50, 46, 40))
    im.rect(x1, y1, x2, y1 + 9, RED)                                                   # the head, the month
    im.rect(x1 + 2, y1 + 3, x2 - 2, y1 + 5, shade(RED, 1.25))
    im.rect(x1, y1 + 9, x2, y2, (248, 248, 242))
    s = f"{day}"
    dw = len(s) * 3 * k + (len(s) - 1) * k
    for n, ch in enumerate(s):
        digit(im, ch, w // 2 - dw // 2 + n * 4 * k, y1 + 14, INK, k)
    for x in range(x1 + 3, x2 - 3, 3):                                                 # its weekday, small print
        im.rect(x, y2 - 10, x + 2, y2 - 9, RED)
    im.rect(x1, y2 - 3, x2, y2, shade((248, 248, 242), 0.8))                           # the pages under it
    for x in range(x1, x2):
        if x % 3:
            im.set(x, y1 + 9, (210, 210, 204))
    im.disc(w // 2, y1 - 2, 1.5, (80, 80, 84))                                         # its nail
    im.noise(1, 2830 + day + w)
    return im


def sign():
    """64 by 48: the corridor's wall over the doorway, CALIBRATION on the Institute's plate."""
    base = wall("CO", 64)
    im = Img(64, 48)
    for y in range(48):                              # the corridor's wall rows 0..47, standing at z 160..112
        for x in range(64):
            im.px[y * 64 + x] = list(base.px[y * 64 + x])
    s = "CALIBRATION"
    w = narrow_width(s)
    x0 = 32 - w // 2
    im.rect(x0 - 4, 33, x0 + w + 4, 45, (244, 244, 238))
    im.frame(x0 - 4, 33, x0 + w + 4, 45, BLUE_INK, 1)
    narrow(im, s, x0, 37, BLUE_INK)
    return im


def make(out):
    for day in (5, 3):
        out[f"textures/{SIDE_N}{day}.png"] = housing_side(day, True).png()
        out[f"textures/{SIDE_S}{day}.png"] = housing_side(day, False).png()
        out[f"textures/{TRAYS}{day}.png"] = trays(day).png()
        out[f"textures/{CAL_A}{day}.png"] = calendar(10 + day, 64, 40, 4).png()
        out[f"textures/{CAL_B}{day}.png"] = calendar(10 + day, 32, 28, 3).png()
    out[f"textures/{SIGN}.png"] = sign().png()


if __name__ == "__main__":
    o = {}
    make(o)
    print(sorted(o))
