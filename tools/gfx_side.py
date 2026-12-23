"""MAP22's rooms on their side (tools/side22.py): the lamp on the table by room 106's bed, as a body, and the turned
copies' baked faces (tools/onside.py, bake: textures/AJSM0000, AJSV0000 on), one per face of a turned place.

  textures/AJSDLS flats/AJSDLB        the lamp: its sides, 16 x 24, and its underside
  textures/AJSMSKT, N, E, S, W        the sky box of the turned lobby's outside (side22.SKY_ROOM): THEN's sky on its side

(The side labs' own pictures, AJSD.. and AJSLA0, went with the labs on 2026-12-22: PLAN.md, "The side labs taken out".)"""
import math

import gfx
from gfx import Img
import onside


def dome(im):
    """GZDoom's sky (4.12: hw_skydome.cpp SkyVertexDoom, SetupMatrices for a picture over 240 high, a sky transfer's
    mirroring; the top cap's colour the average of its first 30 rows, the bottom's of its last 30) as a function: the colour
    seen in the direction (x, y, z) of the map, heights as the map measures them."""
    w, h, px = im.w, im.h, [tuple(p[:3]) for p in im.px]
    assert h > 240

    def average(rows):
        got = [px[y * w + x] for y in rows for x in range(w)]
        return tuple(sum(p[i] for p in got) / len(got) for i in range(3))
    caps = average(range(30)), average(range(h - 30, h))

    def ring(r, low):
        a = math.radians(60 * (4 - r) / 4)
        z = (-1 if low else 1) * 10000 * math.sin(a) + (300 if r != 4 else 0) - 1
        return 10000 * math.cos(a), 1.2 * 1.17 * z - 40 * 57, (1 + (4 - r) / 4) if low else r / 4
    upper, lower = [ring(r, False) for r in range(5)], [ring(r, True) for r in range(5)]
    level = upper[4][1] / upper[4][0]                                   # the slope of the seam between the two halves

    def look(x, y, z):
        flat = math.hypot(x, y)
        slope = z / max(flat, 1e-9)
        rings, cap = (upper, caps[0]) if slope >= level else (lower, caps[1])
        if abs(slope) >= abs(rings[0][1] / rings[0][0]) and (slope > 0) == (rings is upper):
            return tuple(int(round(v)) for v in cap)
        for r in range(4):                                              # between the rings r and r + 1: the ray cuts the
            (ra, za, va), (rb, zb, vb) = rings[r], rings[r + 1]         # straight piece between them
            fa, fb = za - slope * ra, zb - slope * rb
            if fa == 0 or fa * fb <= 0:
                t = fa / (fa - fb)
                break
        else:
            raise AssertionError((x, y, z))
        v = (va + (vb - va) * t) * 240
        u = -math.atan2(y, x) / (2 * math.pi) * w
        p = px[int(v) % h * w + int(math.floor(u)) % w]
        if r == 0:                                                      # (the last piece fades into the cap)
            p = tuple(int(round(cap[i] + (p[i] - cap[i]) * t)) for i in range(3))
        return p
    return look


def sky_box(out):
    """The pictures of T's sky (tools/side22.py SKY_ROOM): each texel's direction from the room's middle, turned back
    from T to U (T's turn: U's (x, y, height) lies along T's (x, height, -y), heights as drawn), is looked up in the
    engine's dome of THEN's sky."""
    import side22
    if not side22.SKY_BOX:
        return
    K = 1.2
    n = side22.SKY_SIDE
    c = n / 2
    rows = int(round((side22.SKY_UP + side22.SKY_DOWN) * K))
    look = dome(gfx.unpng(out[f"textures/{side22.SKY_BOX['sky']}.png"]))

    def seen(x, y, z):                      # (a direction in T, its height as drawn)
        return list(look(x, -z, y / K)) + [255]
    faces = dict(top=lambda i, j: (i - c, c - j, c), n=lambda i, j: (i - c, c, c - j), e=lambda i, j: (c, c - i, c - j),
                 s=lambda i, j: (c - i, -c, c - j), w=lambda i, j: (-c, i - c, c - j))
    for k, at in faces.items():
        h = n if k == "top" else rows
        im = Img(n, h)
        im.px[:] = [seen(*at(i + 0.5, j + 0.5)) for j in range(h) for i in range(n)]
        out[f"textures/{side22.SKY_PICS[k]}.png"] = im.png()


def make(out):
    ls = Img(16, 24, (255, 240, 170))
    ls.frame(0, 0, 16, 24, (120, 100, 50), 2)
    ls.rect(6, 4, 10, 20, (255, 255, 235))
    out["textures/AJSDLS.png"] = ls.png()
    lb = Img(16, 16, (255, 250, 210))
    lb.frame(0, 0, 16, 16, (120, 100, 50), 2)
    out["flats/AJSDLB.png"] = lb.png()
    onside.bake(out)
    sky_box(out)
