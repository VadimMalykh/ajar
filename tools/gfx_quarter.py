"""The quarter lab's pictures (tools/map_quarter.py, map QUARTER; PLAN.md, "The quarter lab"): what makes the check
frame's two days plain, in the Institute's manner (MAP11's walls of look 2, Thaw, under them: gfx_institute.on_wall; the tear-off
calendar of MAP21 and MAP25, gfx_longrun.calendar, drawn larger; the plate's white enamel and ink, gfx_institute.plate;
the kiosk's paper of MAP22, gfx_look22_1.p_paper, small: its masthead as bars, its date). The rig's room has a
ceiling of 160 and its walls are hung from it (a wall's row r stands 160 - r over the floor).

Each name ends in the day it shows: 5 the 15th, 3 the 13th.
  AJ28CAn 56x256  the tear-off calendar north of the check frame (east wall): the day big, 15 or 13; its block near the
                  room's corner, past the frame's north post as seen from the room's door
  AJ28CBn 32x256  the second calendar, on the west wall by the doorway (seen through the leaf from the doorway)
  AJ28SGN 64x48   CALIBRATION, over the room's doorway on the corridor's side (the doorway's head at 112)
The plate, the housing's sides and the trays were wall pictures here (AJ28PL, HN, HS, TR) until 2026-12-23: now bodies,
the check frame and rig 2 (tools/check_frame.py, tools/gfx_rig_body.py, tools/gfx_bench.py).
"""
import gfx_institute as GI
from gfx import Img, shade, digit, text
from gfx_lefthanging import words
from gfx_look22 import NARROW

CEIL = 160
INK, BLUE_INK, RED = (30, 30, 34), (40, 70, 130), (196, 36, 30)
ENAMEL, ALU, CREAM, PAPER = (168, 186, 200), (204, 208, 212), (232, 226, 204), (238, 234, 220)
CAL_A, CAL_B, SIGN = "AJ28CA", "AJ28CB", "AJ28SGN"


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


def calendar(day, w, block, k, mid=None):
    """A tear-off calendar's page, one bold day (gfx_longrun.calendar's, larger): w wide, the block `block` wide, its
    digits k dots a dot; its middle `mid` from the left (default: the picture's)."""
    im = wall("LA", w, 0)
    y1, y2 = row(106), row(50)
    mid = w // 2 if mid is None else mid
    x1 = mid - block // 2
    x2 = x1 + block
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (50, 46, 40))
    im.rect(x1, y1, x2, y1 + 9, RED)                                                   # the head, the month
    im.rect(x1 + 2, y1 + 3, x2 - 2, y1 + 5, shade(RED, 1.25))
    im.rect(x1, y1 + 9, x2, y2, (248, 248, 242))
    s = f"{day}"
    dw = len(s) * 3 * k + (len(s) - 1) * k
    for n, ch in enumerate(s):
        digit(im, ch, mid - dw // 2 + n * 4 * k, y1 + 14, INK, k)
    for x in range(x1 + 3, x2 - 3, 3):                                                 # its weekday, small print
        im.rect(x, y2 - 10, x + 2, y2 - 9, RED)
    im.rect(x1, y2 - 3, x2, y2, shade((248, 248, 242), 0.8))                           # the pages under it
    for x in range(x1, x2):
        if x % 3:
            im.set(x, y1 + 9, (210, 210, 204))
    im.disc(mid, y1 - 2, 1.5, (80, 80, 84))                                         # its nail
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
        out[f"textures/{CAL_A}{day}.png"] = calendar(10 + day, 56, 40, 4, 24).png()
        out[f"textures/{CAL_B}{day}.png"] = calendar(10 + day, 32, 28, 3).png()
    out[f"textures/{SIGN}.png"] = sign().png()


if __name__ == "__main__":
    o = {}
    make(o)
    print(sorted(o))
