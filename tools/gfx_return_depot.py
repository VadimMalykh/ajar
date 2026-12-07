"""MAP28's pictures for stage 3, the depot (tools/map_return_depot.py names them; PLAN.md, "MAP28, stage 3: the depot,
as built"). gfx_return.make calls make(out). Everything here is drawn as the night lab's (tools/gfx_night.py) and MAP22's
depot are: nothing new in kind.
  sprites AJNG / AJNS / AJNO <f>  the halt's clock at the hours night.zs AjarNight.FACES has after the night lab's
                 fourteen and stage 2's two (O 23.45 and P 22.00, drawn by tools/gfx_return_hill.py): Q 18.00
                 (FITTERS' last; FACES_MORE below): going, stopped, NOW.
  sprites AJNP / AJNQ H  FITTERS 5.00-18.00, the bay's hour plate (night.zs PLATES[7]): THEN, NOW. LINE 4 and LINE N4
                 are the night lab's own plates (A and B: the same names and hours).
  AJ28DSV  64 by 96   the night shelter's shelves THEN: three boards on uprights, the night crew's supplies on them
  AJ28DSW  64 by 96   the same NOW: bare, a tin or two, dust, a board down
  AJ28DRK  64 by 112  the fitters' rack: steel uprights, hinges, handles, a leaf's fittings in boxes
"""
import random

import gfx_night as GN
from gfx import Img, shade
import map_night
from map_return_depot import HOURS, LINES, hm

# night.zs AjarNight.FACES after the lab's fourteen: stage 2's two (gfx_return_hill.FACES_MORE, drawn there), then stage 3's
from gfx_return_hill import FACES_MORE as FACES_HILL       # noqa: E402
FACES_MORE = [18 * 60]                          # 18.00, FITTERS' last
PLATE = 7                                       # night.zs PLATES[7], "FITTERS"

WOOD = (112, 84, 56)
STEEL = (88, 92, 96)


def shelves(now):
    im = Img(64, 96, (30, 26, 22))
    rnd = random.Random(2851 if not now else 2852)
    back = (46, 40, 34) if not now else (40, 38, 36)
    im.rect(0, 0, 64, 96, back)
    for x in (0, 60):
        im.rect(x, 0, x + 4, 96, shade(WOOD, 0.8 if not now else 0.55))      # the uprights
    boards = (4, 36, 68)
    for k, y in enumerate(boards):
        if now and k == 1:
            for i in range(30):                                              # NOW: the middle board down, aslant
                im.rect(4 + i * 2, y + 10 + i // 3, 6 + i * 2, y + 14 + i // 3, shade(WOOD, 0.45))
            continue
        im.rect(4, y + 24, 60, y + 28, shade(WOOD, 0.95 if not now else 0.6))
        x = 6
        while x < 56:                                                        # what stands on it
            w = rnd.randint(6, 12)
            h = rnd.randint(8, 20)
            if now and rnd.random() < 0.7:
                x += w + 2
                continue
            c = rnd.choice(((150, 40, 36), (60, 96, 140), (176, 160, 120), (90, 120, 70), (200, 200, 190)))
            c = shade(c, 0.85) if not now else shade(c, 0.45)
            top = y + 24 - h
            im.rect(x, top, min(x + w, 58), y + 24, c)
            im.rect(x, top, min(x + w, 58), top + 2, shade(c, 1.25))         # a lid, a label's edge
            if w > 8 and h > 12:
                im.rect(x + 2, top + 5, min(x + w, 58) - 2, top + 9, shade(c, 0.6))
            x += w + rnd.randint(1, 3)
    if now:                                                                  # forty years of dust
        for _ in range(140):
            im.set(rnd.randint(0, 63), rnd.randint(0, 95), (96, 92, 84))
    im.noise(4, 2853 if now else 2854)
    return im


def rack():
    im = Img(64, 112, (34, 34, 36))
    rnd = random.Random(2855)
    for x in (0, 30, 60):
        im.rect(x, 0, x + 4, 112, STEEL)                                     # the uprights
        for y in range(4, 112, 8):
            im.set(x + 1, y, (40, 40, 44))                                   # their holes
            im.set(x + 2, y, (40, 40, 44))
    for y in (6, 40, 76, 108):
        im.rect(0, y, 64, y + 3, shade(STEEL, 1.1))                          # the shelves' edges
    for y in (6, 40, 76):
        for x0 in (4, 34):
            x = x0 + 1
            while x < x0 + 25:
                kind = rnd.randint(0, 2)
                if kind == 0:                                                # a box of fittings
                    w = rnd.randint(8, 12)
                    im.rect(x, y + 34 - 16, x + w, y + 34, (128, 100, 64))
                    im.rect(x + 2, y + 34 - 12, x + w - 2, y + 34 - 9, (200, 196, 180))
                elif kind == 1:                                              # a hinge, hung
                    w = 6
                    im.rect(x, y + 4, x + w, y + 22, (150, 140, 110))
                    im.rect(x + 2, y + 6, x + 4, y + 20, (90, 84, 64))
                else:                                                        # a handle
                    w = 7
                    im.rect(x, y + 10, x + 2, y + 24, (190, 170, 90))
                    im.rect(x, y + 10, x + w, y + 12, (190, 170, 90))
                x += w + 2
    im.noise(5, 2856)
    return im


def make(out):
    faces = map_night.HOURS + FACES_HILL + FACES_MORE
    assert map_night.HOURS == [20, 40, 270, 290, 300, 330, 360, 400, 705, 1170, 1200, 1390, 1410, 1430], \
        "night.zs AjarNight.FACES: the night lab's fourteen hours, then stage 2's, then FACES_MORE"
    assert all(v in faces for v in HOURS), "every hour the halt's clock can show has its face"
    first = len(map_night.HOURS) + len(FACES_HILL)           # O and P are gfx_return_hill's
    for f, v in enumerate(faces[first:], first):
        L = chr(65 + f)
        out[f"sprites/AJNG{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/AJNS{L}0.png"] = GN.clock(v, "stopped").png(grab=(20, 40))
        out[f"sprites/AJNO{L}0.png"] = GN.clock(v, "now").png(grab=(20, 40))
    for label, first, last, plate, _ in LINES:
        if plate == PLATE:
            out[f"sprites/AJNP{chr(65 + PLATE)}0.png"] = GN.plate(label, hm(first), hm(last), False).png(grab=(30, 24))
            out[f"sprites/AJNQ{chr(65 + PLATE)}0.png"] = GN.plate(label, hm(first), hm(last), True).png(grab=(30, 24))
    out["textures/AJ28DSV.png"] = shelves(False).png()
    out["textures/AJ28DSW.png"] = shelves(True).png()
    out["textures/AJ28DRK.png"] = rack().png()


if __name__ == "__main__":
    o = {}
    make(o)
    print(sorted(o))
