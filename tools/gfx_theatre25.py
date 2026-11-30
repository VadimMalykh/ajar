"""MAP25's theatre THEN (tools/map_opendoor_theatre.py): what it draws of its own. No notices, no signs (Vadim,
2026-11-30: "We need something simple that rather forces the player to do that, not explaining that he should do
that"; PLAN.md "MAP25: the theatre without notices").
  AJ6TN    64x256  the lodge's NOW wall (LA, look 3): the porter's door boarded up
  AJ6TR    64x56   the turnstile's brass rail (a see-through middle texture)
  AJ6TS    64x64   its pedestals' steel
  AJKHA0, AJKIH    the machine hall's key (src/zscript/theatre25.zs AjarHallKey): its sprite and its HUD icon, a steel
                   key on an Institute-blue tag with a clock face (MAP03's room keys are brass on a white tag)
"""
import random

import gfx
import gfx_institute as GI
from gfx import Img, shade
import map_opendoor_theatre as T

# (letters the later art of the build may use: these were added here first, and stay, so that nothing drawn after
# this module changes)
gfx.DIGITS.setdefault(",", ("00000", "00000", "00000", "00100", "01000"))
gfx.DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))
gfx.DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
gfx.DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))
gfx.DIGITS.setdefault("'", ("00100", "00100", "00000", "00000", "00000"))

STEEL, TAG, FACE = (178, 186, 194), (38, 66, 132), (240, 240, 230)
YELLOW = gfx.DOOR_COLOURS[4]


def blit(im, src, x, y, w, h):
    """src scaled to w x h (nearest) at x, y; its see-through pixels left out."""
    for j in range(h):
        for i in range(w):
            p = src.px[(j * src.h // h) * src.w + i * src.w // w]
            if p[3] > 128:
                im.set(x + i, y + j, p[:3])


def boarded_door():
    """The lodge's service door NOW (64 x 256 of the lodge's wall, 160 show from its ceiling): a leaf of 128 from the
    floor, gone dark, three boards nailed across it."""
    im = GI.on_wall(3, "LA", 64, 0)
    wood = (88, 62, 42)
    top = 160 - 128
    im.rect(0, top - 6, 64, top, (70, 66, 60))                  # the lintel
    im.rect(0, top, 64, 160, wood)
    for x in range(5, 64, 9):
        im.rect(x, top, x + 1, 160, shade(wood, 0.86))
    im.frame(0, top, 64, 160, shade(wood, 0.5), 3)
    im.frame(12, top + 12, 52, top + 58, shade(wood, 0.6), 2)   # the panels
    im.frame(12, top + 70, 52, top + 118, shade(wood, 0.6), 2)
    im.disc(54, top + 66, 3, (150, 126, 70))                    # the handle
    rnd = random.Random(41)
    for n, y in enumerate((top + 24, top + 60, top + 98)):
        tilt = (-3, 3, -2)[n]
        board = shade((150, 118, 78), rnd.uniform(0.82, 1.0))
        for x in range(64):
            yy = y + round(tilt * (x - 32) / 32)
            im.rect(x, yy, x + 1, yy + 12, board)
            im.set(x, yy, shade(board, 0.6))
            im.set(x, yy + 11, shade(board, 0.6))
        for nx in (6, 58):
            ny = y + round(tilt * (nx - 32) / 32) + 6
            im.disc(nx, ny - 3, 1, (58, 56, 60))
            im.disc(nx, ny + 3, 1, (58, 56, 60))
    im.noise(4, 77)
    return im


def rail():
    """The turnstile's rails, 56 high from the floor (lower unpegged): brass, see-through between."""
    im = Img(64, 56, (0, 0, 0, 0))
    brass, dark = (206, 170, 84), (120, 92, 40)
    im.rect(0, 4, 64, 9, brass)
    im.rect(0, 9, 64, 10, dark)
    im.rect(0, 30, 64, 33, shade(brass, 0.85))
    for x in (2, 34):
        im.rect(x, 4, x + 4, 56, brass)
        im.rect(x + 3, 4, x + 4, 56, dark)
    im.rect(0, 52, 64, 56, (70, 70, 74))                          # the foot plate
    return im


def post():
    """The turnstile's pedestals: brushed steel, a black and yellow band at hand height."""
    im = Img(64, 64, (150, 156, 162))
    for y in range(0, 64, 3):
        im.rect(0, y, 64, y + 1, (164, 170, 176))
    im.rect(0, 10, 64, 18, YELLOW)
    for x in range(-8, 72, 8):
        for y in range(10, 18):
            im.rect(x + y - 10, y, x + y - 6, y + 1, (24, 24, 24))
    im.rect(0, 0, 64, 3, (90, 94, 100))
    im.noise(3, 4011)
    return im


def hall_key():
    """The machine hall's key, 28 x 20 as MAP03's room keys are (gfx.py): a steel key, its tag the Institute's blue
    with a white clock face at ten past ten (the clocked door's)."""
    k = Img(28, 20, (0, 0, 0, 0))
    k.disc(6, 8, 5, STEEL)                                       # bow
    k.disc(6, 8, 2, (0, 0, 0, 0))
    k.rect(10, 7, 22, 10, STEEL)                                 # stem
    k.rect(18, 10, 20, 14, STEEL)                                # bits
    k.rect(21, 10, 23, 13, STEEL)
    k.rect(13, 3, 27, 19, TAG)                                   # tag
    k.frame(13, 3, 27, 19, shade(TAG, 0.55), 1)
    k.disc(20, 11, 5, FACE)                                      # the clock face
    for x, y in ((20, 10), (20, 9), (20, 8), (21, 10), (22, 10), (23, 9)):
        k.set(x, y, (30, 30, 36))                                # its hands
    return k


def make(out):
    out[f"textures/{T.NOW_DOOR}.png"] = boarded_door().png()
    out[f"textures/{T.TEX['rail']}.png"] = rail().png()
    out[f"textures/{T.TEX['post']}.png"] = post().png()
    key = hall_key()
    out["sprites/AJKHA0.png"] = key.png(grab=(14, 20))
    out["graphics/AJKIH.png"] = key.png()
