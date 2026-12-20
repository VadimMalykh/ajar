"""The side lab's own pictures (tools/map_side.py, map SIDE; PLAN.md, "The side lab, step 1: the box").

Every face of the box B has a picture of its own, as large as the face, so that a face out of place, turned the wrong
way or mirrored shows at a glance: a ground of its own colour, a grid every 32 (a darker line every 64), a dark stripe
along the left edge, an arrow pointing to the face's up (a wall: the ceiling; the floor and the ceiling: north) and
the face's name in large letters. The halls beyond the two frames have tiles of their own (64 wide) with the same kind
of mark, and the hall's far end a picture of its own.

  textures/AJSDS AJSDN    the south and north walls, 256 x 128
  textures/AJSDE AJSDW    the east and west walls, 384 x 128
  flats/AJSDFL AJSDCE     the floor and the ceiling, 256 x 384 (laid by world position: the box stands on the grid)
  textures/AJSDRS         the step's riser, 384 x 16;  flats/AJSDST its top, 64 x 64
  textures/AJSDH1 AJSDH2  the halls' walls (the hall the player comes from, the hall beyond the north frame), 64 x 128
  textures/AJSDX1 AJSDX2  the halls' far end walls, 256 x 128
  flats/AJSDF1 AJSDF2 AJSDC1 AJSDC2   the halls' floors and ceilings, 64 x 64
  textures/AJSDLS flats/AJSDLB        the lamp as a body (the second box): its sides, 16 x 24, and its underside
  sprites/AJSLA0          the lamp as a thing: a shade on a short stem, hung from the ceiling

Then the turned copies' baked faces (tools/onside.py, bake): textures/AJSD0000 ... one per face of a turned place."""
from gfx import Img, shade
import onside

GLYPHS = {"W": ("10001", "10001", "10101", "11011", "10001"), "K": ("10010", "10100", "11000", "10100", "10010")}


def write(im, s, x, y, c, k):
    import gfx
    for n, ch in enumerate(s):
        rows = GLYPHS.get(ch) or gfx.DIGITS[ch]
        for j, row in enumerate(rows):
            for i, on in enumerate(row):
                if on == "1":
                    im.rect(x + n * 6 * k + i * k, y + j * k, x + n * 6 * k + i * k + k, y + j * k + k, c)


def arrow(im, cx, top, length, c, k=4):
    """An arrow pointing up (to the picture's top), its tip at (cx, top)."""
    for i in range(4 * k):
        im.rect(cx - i, top + i, cx + i + 1, top + i + 1, c)
    im.rect(cx - k, top + 4 * k, cx + k, top + length, c)
    im.rect(cx - 3 * k, top + length - k, cx, top + length, c)      # a foot to the left: up and left told apart


def face(w, h, ground, label, seed, *, grid=32, k=4):
    im = Img(w, h, ground)
    im.noise(7, seed)
    dark, darker = shade(ground, 0.8), shade(ground, 0.6)
    for x in range(0, w, grid):
        im.rect(x, 0, x + 1, h, darker if x % 64 == 0 else dark)
    for y in range(0, h, grid):
        im.rect(0, y, w, y + 1, darker if y % 64 == 0 else dark)
    im.frame(0, 0, w, h, shade(ground, 0.45), 2)
    im.rect(2, 2, 10, h - 2, (40, 36, 34))                        # the left edge
    ink = (250, 246, 236) if sum(ground) < 360 else (30, 26, 24)
    arrow(im, 28, 8, min(h - 20, 64), ink, 3 if h < 100 else 4)
    write(im, label, 48, 12, ink, k)
    write(im, label, w - 6 * k * len(label) - 12, h - 5 * k - 10, shade(ink, 0.8) if sum(ink) > 300 else (90, 30, 30), 2)
    return im


def tile(w, h, ground, label, seed):
    im = Img(w, h, ground)
    im.noise(6, seed)
    im.frame(0, 0, w, h, shade(ground, 0.6), 1)
    im.rect(2, 0, 5, h, shade(ground, 0.4))
    ink = (250, 246, 236) if sum(ground) < 360 else (30, 26, 24)
    arrow(im, w // 2, 6, min(h - 16, 40), ink, 2)
    write(im, label, w // 2 + 6, 8, ink, 2)
    return im


def lamp_sprite():
    """The lamp hung from the ceiling: a stem, a dark shade, a lit bulb under it. 24 x 40, hung from its top."""
    im = Img(24, 40, (0, 0, 0, 0))
    im.rect(11, 0, 13, 18, (60, 56, 50))
    for y in range(18, 30):
        half = 4 + (y - 18)
        im.rect(12 - half, y, 12 + half, y + 1, (40, 90, 60) if y < 29 else (20, 50, 30))
    im.disc(12, 33, 5, (255, 246, 190))
    im.disc(12, 33, 3, (255, 255, 240))
    return im


def make(out):
    out["textures/AJSDS.png"] = face(256, 128, (150, 60, 50), "SOUTH", 801).png()
    out["textures/AJSDN.png"] = face(256, 128, (60, 110, 150), "NORTH", 802).png()
    out["textures/AJSDE.png"] = face(384, 128, (190, 160, 70), "EAST", 803).png()
    out["textures/AJSDW.png"] = face(384, 128, (90, 140, 80), "WEST", 804).png()
    out["flats/AJSDFL.png"] = face(256, 384, (130, 110, 100), "FLOOR", 805, k=6).png()
    out["flats/AJSDCE.png"] = face(256, 384, (200, 200, 205), "CEIL", 806, k=6).png()
    rs = Img(384, 16, (110, 60, 120))
    rs.noise(6, 807)
    for x in range(0, 384, 32):
        rs.rect(x, 0, x + 2, 16, (60, 30, 70))
    write(rs, "STEP", 40, 3, (240, 230, 250), 2)
    rs.rect(2, 2, 8, 14, (240, 230, 250))
    out["textures/AJSDRS.png"] = rs.png()
    st = tile(64, 64, (150, 90, 160), "T", 808)
    out["flats/AJSDST.png"] = st.png()
    for n, ground, far in ((1, (170, 120, 70), (200, 90, 40)), (2, (70, 120, 120), (40, 90, 170))):
        out[f"textures/AJSDH{n}.png"] = tile(64, 128, ground, str(n), 810 + n).png()
        out[f"textures/AJSDX{n}.png"] = face(256, 128, far, f"END{n}", 820 + n).png()
        out[f"flats/AJSDF{n}.png"] = tile(64, 64, shade(ground, 0.7), "F", 830 + n).png()
        out[f"flats/AJSDC{n}.png"] = tile(64, 64, shade(ground, 1.3), "C", 840 + n).png()
    ls = Img(16, 24, (255, 240, 170))
    ls.frame(0, 0, 16, 24, (120, 100, 50), 2)
    ls.rect(6, 4, 10, 20, (255, 255, 235))
    out["textures/AJSDLS.png"] = ls.png()
    lb = Img(16, 16, (255, 250, 210))
    lb.frame(0, 0, 16, 16, (120, 100, 50), 2)
    out["flats/AJSDLB.png"] = lb.png()
    out["sprites/AJSLA0.png"] = lamp_sprite().png(grab=(12, 40))
    onside.bake(out)
