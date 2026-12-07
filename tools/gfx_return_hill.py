"""MAP28, stage 2 (the hill; tools/map_return_hill.py names them): the pictures part 2 needs that MAP07's look
(tools/gfx_observatory.py) and the night lab (tools/gfx_night.py) do not already have. Called from gfx_return.make.
  AJNG<f>, AJNS<f>, AJNO<f>  the stop's clock at the hours the night lab has no face for, frames after its fourteen
                             (FACES_MORE; night.zs AjarNight.FACES lists the same hours in the same order): O 23.45, P 22.00
  AJNPG0, AJNQG0             the porters' hour plate (night.zs PLATES[6]): PORTERS, FIRST 22.00, LAST 5.00; THEN, NOW
  AJ28HLV, AJ28HLVN          the bridge's lever, 32 wide, on the stump's porch wall (MAP07's AJ7A3, 128 high): the
                             plain lever of gfx.lever cut to its plate (a switch: ANIMDEFS, added here)
  AJ28HGA                    the bridge's gate THEN, 112 by 96, a mid texture: steel bars, a cross rail, the lock box
"""
import gfx
import gfx_night as GN
import map_night
from gfx import Img, unpng, shade

FACES_MORE = [23 * 60 + 45, 22 * 60]            # 23.45 (every clock THEN starts there), 22.00 (PORTERS' first)
PORTERS = ("PORTERS", "22.00", "5.00")           # night.zs PLATES[6]
PLATE = 6


def lever(out, on):
    wall = unpng(out["textures/AJ7A3.png"])
    big = gfx.lever(wall, on, 128)
    im = Img(32, 128)
    for y in range(128):
        for x in range(32):
            im.px[y * 32 + x] = list(big.px[y * 64 + x + 16])
    return im


def gate():
    """The steel gate across the deck's knoll end, as a mid texture (see-through between its bars)."""
    w, h = 112, 96
    im = Img(w, h, (0, 0, 0, 0))
    steel, dark, rust = (96, 102, 110), (50, 54, 60), (120, 80, 50)
    for x in range(2, w - 2, 10):                                 # the bars
        im.rect(x, 4, x + 3, h, steel)
        im.rect(x + 2, 4, x + 3, h, dark)
        im.disc(x + 1, 3, 2, steel)                               # their spear heads
    for y in (14, 58):                                            # two rails across
        im.rect(0, y, w, y + 6, steel)
        im.rect(0, y + 5, w, y + 6, dark)
    im.rect(0, 4, 3, h, dark)                                     # the posts at either end
    im.rect(w - 3, 4, w, h, dark)
    im.rect(w // 2 - 7, 44, w // 2 + 7, 64, (70, 72, 78))         # the lock box, its keyhole
    im.frame(w // 2 - 7, 44, w // 2 + 7, 64, dark, 1)
    im.rect(w // 2 - 1, 50, w // 2 + 1, 57, (20, 20, 22))
    im.rect(w // 2 - 12, 66, w // 2 + 12, 70, rust)               # the chain under it
    return im


def make(out):
    assert map_night.HOURS == [20, 40, 270, 290, 300, 330, 360, 400, 705, 1170, 1200, 1390, 1410, 1430], \
        "night.zs AjarNight.FACES: the night lab's fourteen hours, then FACES_MORE"
    for k, v in enumerate(FACES_MORE):
        L = chr(65 + len(map_night.HOURS) + k)
        out[f"sprites/AJNG{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = GN.clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = GN.clock(v, "now").png(grab=(20, 40))
    GN.FONT.setdefault("P", "110101110100100")                    # (the night lab's letters had no P)
    L = chr(65 + PLATE)
    out[f"sprites/AJNP{L}0.png"] = GN.plate(*PORTERS, False).png(grab=(30, 24))
    out[f"sprites/AJNQ{L}0.png"] = GN.plate(*PORTERS, True).png(grab=(30, 24))
    out["textures/AJ28HLV.png"] = lever(out, False).png()
    out["textures/AJ28HLVN.png"] = lever(out, True).png()
    out["animdefs.txt"] = out["animdefs.txt"] + b"switch AJ28HLV on pic AJ28HLVN tics 0\n"
    out["textures/AJ28HGA.png"] = gate().png()
