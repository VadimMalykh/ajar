"""MAP25's theatre THEN and its key (tools/map_opendoor_theatre.py): what it draws of its own. Notices, as the game's
are: a picture on a piece of wall, the wall as the level lays it there. Words are the second clue, never the only one
(Vadim, 2026-11-30: "not every user reads those messages"): every step of the trip has a picture, and the pictures
share one key, the HUD's own (MAP03's key 3, graphics/AJKI3), drawn big.
  AJ6TB   192x256  the lodge's THEN wall (LA, look 2): the porter's loans book open, the words on the left page; on the
                   right the key, an arrow, the theatre's masks, and YELLOW's leaf with its diamond
  AJ6TP    64x256  the lodge's THEN wall: the porter's door's plate (the masks, THEATRE. DELIVERIES., no door past here)
  AJ6TY    64x256  the lobby's wall (the lodge's): YELLOW's plate (the masks, the diamond, THE THEATRE DOOR. OPENS ON
                   THE GALLERY.)
  AJ6TF    64x176  MAP03's foyer wall (AJ3F1): INSTITUTE. PORTER'S LODGE., an arrow to the door
  AJ6TN    64x256  the lodge's NOW wall (LA, look 3): the service door boarded up
  AJ6TR    64x56   the turnstile's brass rail (a see-through middle texture)
  AJ6TS    64x64   its pedestals' steel
  AJ6TW1..7        the way-signs, each on the wall it hangs on: an enamel plate, the key and an arrow (AJ6TW3, on the
                   stage's north masking leg, 128 x 384 and big; AJ6TW7 over the pass door behind it, with its lintel)
  AJ6TA    64x128  the theatre's dark timber (texture and flat): the porter's doorway's surround in the foyer, the
                   pass door's jambs and head
  AJ6TU    64x176  the foyer's wall (AJ3F1) with a wooden architrave 16 high over a 96-high opening, as MAP03's
                   front-of-house doors have (the wall over the porter's doorway, laid from the foyer's ceiling)
  AJ6TC    64x384  the stage's curtain (AJ3K1) with the pass door's casing below 208 (its jambs, 16 wide each)
  AJ6TK0, AJ6TK1   64x112  the booth's wall (AJ3XB): the key board, empty (the key's outline under its hook), and with
                   the key on it
  AJ6TM    64x112  the booth's wall: frame 145's mark, YELLOW's diamond on a plate (THEN's fresh paint)
  AJ6TL0..3 32x128 the passage's THEN wall (CO, look 2): the signal panel, a lamp over the key and one over the clocked
                   door; bit 0 the key's lamp green (paid), bit 1 the clocked door's
"""
import random

import gfx
import gfx_institute as GI
from gfx import Img, shade, unpng
from gfx_lefthanging import words
import map_opendoor_theatre as T

gfx.DIGITS.setdefault(",", ("00000", "00000", "00000", "00100", "01000"))
gfx.DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))
gfx.DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
gfx.DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))
gfx.DIGITS.setdefault("'", ("00100", "00100", "00000", "00000", "00000"))

INK, RED, PAPER = (40, 52, 96), (170, 40, 32), (240, 236, 220)
ENAMEL, ENAMEL_INK = (232, 236, 238), (28, 52, 112)
YELLOW = gfx.DOOR_COLOURS[4]
LAMP_RED, LAMP_GREEN = (236, 52, 36), (70, 236, 90)


def lines_on(im, lines, cx, y, pitch=10):
    for s, c in lines:
        if s == "-":
            im.rect(cx - 30, y + 1, cx + 30, y + 2, RED)
            y += 6
            continue
        words(im, s, cx - (len(s) * 6 - 1) // 2, y, c)
        y += pitch
    return y


def card(im, x1, y1, x2, y2, paper=PAPER, edge=None):
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (40, 38, 36))       # its shadow on the wall
    im.rect(x1, y1, x2, y2, paper)
    im.frame(x1, y1, x2, y2, edge or shade(paper, 0.7), 1)


def blit(im, src, x, y, w, h):
    """src scaled to w x h (nearest) at x, y; its see-through pixels left out."""
    for j in range(h):
        for i in range(w):
            p = src.px[(j * src.h // h) * src.w + i * src.w // w]
            if p[3] > 128:
                im.set(x + i, y + j, p[:3])


def tiled(src, w, h, shift=0, row=0):
    """w x h of the texture src, as a wall laid by world position shows it `shift` into its width, from its row `row`."""
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.px[y * w + x] = list(src.px[((y + row) % src.h) * src.w + (x + shift) % src.w])
    return im


_KEY = None


def key(im, x, y, s):
    """THE key: the HUD's own (graphics/AJKI3, MAP03's key 3: a brass key on a tag), s/2 times its 28 x 20."""
    blit(im, _KEY, x, y, 28 * s // 2, 20 * s // 2)


def masks(im, cx, cy):
    """The theatre's two masks, about 24 x 22: comedy (gold, a smile) and tragedy (white, a frown) overlapping."""
    for dx, dy, face, ink, smile in ((-5, -2, (232, 196, 80), (90, 60, 20), True),
                                     (5, 3, (236, 236, 230), (40, 40, 60), False)):
        x0, y0 = cx + dx, cy + dy
        for j in range(-8, 9):
            half = int(6 * (1 - (j / 8.6) ** 2) ** 0.5)
            im.rect(x0 - half, y0 + j, x0 + half + 1, y0 + j + 1, face)
        for ex in (-4, 2):                                       # the eyes
            im.rect(x0 + ex, y0 - 3, x0 + ex + 2, y0 - 1, ink)
        for i in range(-3, 4):                                   # the mouth
            yy = (y0 + 3 + (1 if abs(i) < 2 else 0)) if smile else (y0 + 4 - (1 if abs(i) < 2 else 0))
            im.set(x0 + i, yy, ink)


def arrow(im, cx, cy, way, r, c):
    """A thick arrow, r from its middle to its point: 'up' (ahead), 'down', 'left', 'right'."""
    for t in range(-r, r + 1):
        for u in range(-r, r + 1):
            # (t along the arrow, its point at t = r; u across it)
            head = t >= 0 and abs(u) <= (r - t)
            shaft = t < 0 and abs(u) <= max(1, r // 3)
            if not (head or shaft):
                continue
            x, y = {"up": (u, -t), "down": (u, t), "left": (-t, u), "right": (t, u)}[way]
            im.set(cx + x, cy + y, c)


def yellow_leaf(im, x, y, w, h):
    """YELLOW's leaf, small: its colour, its panels, its diamond."""
    im.rect(x, y, x + w, y + h, YELLOW)
    im.frame(x, y, x + w, y + h, shade(YELLOW, 0.45), 1)
    im.frame(x + 3, y + 3, x + w - 3, y + h // 2 - 1, shade(YELLOW, 0.65), 1)
    im.frame(x + 3, y + h // 2 + 2, x + w - 3, y + h - 3, shade(YELLOW, 0.65), 1)
    im.diamond(x + w // 2, y + h // 4 + 1, max(2, w // 5), (245, 245, 235))
    im.set(x + w - 4, y + h // 2, (235, 215, 140))


def no_door(im, cx, cy):
    """A door struck through in red: none goes past here."""
    im.rect(cx - 6, cy - 9, cx + 6, cy + 9, (150, 120, 80))
    im.frame(cx - 6, cy - 9, cx + 6, cy + 9, (70, 50, 30), 1)
    for a in range(0, 360, 2):
        import math
        for rr in (9, 10):
            im.set(cx + round(rr * math.cos(math.radians(a))), cy + round(rr * math.sin(math.radians(a))), RED)
    for k in range(-7, 8):
        im.rect(cx + k - 1, cy - k - 1, cx + k + 1, cy - k + 1, RED)


def enamel(im, x1, y1, x2, y2):
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (30, 30, 30))
    im.rect(x1, y1, x2, y2, ENAMEL)
    im.frame(x1, y1, x2, y2, ENAMEL_INK, 1)
    im.frame(x1 + 2, y1 + 2, x2 - 2, y2 - 2, ENAMEL_INK, 1)
    for cx, cy in ((x1 + 3, y1 + 3), (x2 - 4, y1 + 3), (x1 + 3, y2 - 4), (x2 - 4, y2 - 4)):
        im.set(cx, cy, (120, 120, 124))


def book():
    """The loans book open on the lodge's wall THEN (160 high, laid from its ceiling: rows 0..160 show), at x
    -352..-160 (its line starts 32 into the wall's 64): its lines on the left page, the pictures on the right."""
    im = GI.on_wall(2, "LA", 192, 32)
    x1, y1, x2, y2 = 6, 10, 186, 150
    card(im, x1, y1, x2, y2, (244, 240, 226))
    im.rect(95, y1 + 1, 97, y2 - 1, shade((244, 240, 226), 0.8))          # the spine
    for y in range(y1 + 22, y2 - 4, 9):                        # the left page's blue rules
        im.rect(x1 + 3, y + 6, 93, y + 7, (176, 190, 214))
    im.rect(x1 + 6, y1 + 2, x1 + 7, y2 - 2, (214, 150, 150))   # its red margin
    lines_on(im, [("LOANS.", RED), ("-", None)], 51, y1 + 5)
    lines_on(im, [("ONE KEY:", INK), ("THE THEATRE,", INK), ("LIGHTING BOOTH.", INK), ("TAKEN.", INK),
                  ("TO BE LEFT", INK), ("WHERE IT WAS", INK), ("FOUND, BEHIND", INK), ("A DOOR.", INK),
                  ("THE YELLOW DOOR", INK), ("GOES WITH", INK), ("THE BEARER.", INK), ("BY THE PORTER'S", RED),
                  ("DOOR.", RED)], 51, y1 + 21, pitch=9)
    # the right page, drawn: the key, an arrow, the masks; under them YELLOW's leaf, the way it goes
    key(im, 104, 30, 3)                                        # 42 x 30
    arrow(im, 156, 45, "right", 6, RED)
    masks(im, 174, 44)
    yellow_leaf(im, 126, 82, 30, 46)
    arrow(im, 141, 72, "up", 5, INK)
    im.rect(150, y2 - 10, 178, y2 - 9, INK)                    # the porter's initials
    im.disc(96, y1 - 1.5, 1.5, (80, 80, 84))                   # the pin
    return im


def door_plate():
    """The porter's door's plate on the lodge's wall THEN, beside the door: the masks, THEATRE. DELIVERIES., and a
    door struck through (the turnstile behind the door takes none)."""
    im = GI.on_wall(2, "LA", 64, 0)
    x1, y1, x2, y2 = 6, 34, 58, 128
    enamel(im, x1, y1, x2, y2)
    masks(im, 32, y1 + 18)
    lines_on(im, [("THEATRE.", ENAMEL_INK), ("DELIVERIES.", ENAMEL_INK)], 32, y1 + 34, pitch=9)
    no_door(im, 32, y1 + 72)
    return im


def yellow_plate():
    """YELLOW's plate on the lobby's wall over it: the masks, the yellow diamond, its words."""
    im = GI.on_wall(2, "LA", 64, 0)
    x1, y1, x2, y2 = 4, 30, 60, 112
    enamel(im, x1, y1, x2, y2)
    masks(im, 20, y1 + 16)
    im.diamond(44, y1 + 16, 10, shade(YELLOW, 0.55))
    im.diamond(44, y1 + 16, 8, YELLOW)
    lines_on(im, [("THE", ENAMEL_INK), ("THEATRE", ENAMEL_INK), ("DOOR.", ENAMEL_INK), ("OPENS ON", INK),
                  ("THE", INK), ("GALLERY.", INK)], 32, y1 + 31, pitch=8)
    return im


def foyer_plate(out):
    """On MAP03's foyer wall (176 high, from its ceiling) beside the porter's door: INSTITUTE. PORTER'S LODGE., an
    arrow to the door (west of it)."""
    im = unpng(out["textures/AJ3F1.png"])
    assert (im.w, im.h) == (64, 176), (im.w, im.h)
    x1, y1, x2, y2 = 4, 70, 60, 128
    enamel(im, x1, y1, x2, y2)
    lines_on(im, [("INSTITUTE.", ENAMEL_INK), ("PORTER'S", ENAMEL_INK), ("LODGE.", ENAMEL_INK)], 32, y1 + 7, pitch=9)
    arrow(im, 32, y1 + 44, "left", 7, RED)
    return im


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


def sign(bg, w, h, shift, row, plate, way, s=2, rmax=8):
    """A way-sign on its wall: bg's w x h from `row`, the enamel plate (x1, y1, x2, y2), the key (s/2 times the
    HUD's) and an arrow."""
    im = tiled(bg, w, h, shift, row)
    x1, y1, x2, y2 = plate
    enamel(im, x1, y1, x2, y2)
    ph = y2 - y1
    kw, kh = 28 * s // 2, 20 * s // 2
    if way in ("up", "down"):
        key(im, (x1 + x2) // 2 - kw // 2, y1 + 4, s)
        r = min(rmax, (ph - 10 - kh) // 2)
        arrow(im, (x1 + x2) // 2, y2 - 5 - r, way, r, RED)
    else:
        key(im, x1 + 6, y1 + (ph - kh) // 2, s)
        r = min(rmax, (x2 - x1 - 14 - kw) // 2, (ph - 8) // 2)
        arrow(im, x2 - 6 - r, (y1 + y2) // 2, way, r, RED)
    return im


WOOD = (104, 72, 44)                     # MAP03's front-of-house architraves (gfx_theatre.door)
GILT = (196, 160, 84)


def timber(w=64, h=128):
    """The theatre's dark timber: grain, a gilt bead along each edge of a 16-wide jamb."""
    im = Img(w, h, WOOD)
    rnd = random.Random(611)
    for x in range(w):
        c = shade(WOOD, rnd.choice((0.86, 0.94, 1.0, 1.0, 1.07)))
        im.rect(x, 0, x + 1, h, c)
    im.noise(5, 612)
    for x in range(0, w, 16):
        im.rect(x, 0, x + 1, h, GILT)
        im.rect(x + 15, 0, x + 16, h, shade(WOOD, 0.55))
    return im


def band(im, y1, y2):
    """A wooden architrave across im, rows y1..y2: a lit top edge, a gilt bead, a shadowed foot."""
    im.rect(0, y1, im.w, y2, WOOD)
    im.rect(0, y1, im.w, y1 + 1, shade(WOOD, 1.35))
    im.rect(0, y1 + 3, im.w, y1 + 4, GILT)
    im.rect(0, y2 - 2, im.w, y2, shade(WOOD, 0.55))


def foyer_lintel(out):
    """AJ6TU: the foyer's wall over the porter's doorway, laid from the foyer's ceiling (176): the wall, then a
    16-high architrave just over the 96-high opening (rows 64..80)."""
    im = tiled(unpng(out["textures/AJ3F1.png"]), 64, 176, 0, 0)
    band(im, 64, 80)
    return im


def casing(out):
    """AJ6TC: the stage's curtain (AJ3K1, 384 from the stage's ceiling at 448) with the pass door's casing below
    208 (rows 240..384): the jambs either side of the opening, 16 wide each."""
    im = tiled(unpng(out["textures/AJ3K1.png"]), 64, 384, 0, 0)
    band(im, 240, 248)
    jamb = timber(64, 136)
    blit(im, jamb, 0, 248, 64, 136)
    return im


def pass_sign(out):
    """AJ6TW7: over the pass door behind the north leg (the upper from the opening's head at 192 up to 448, laid
    from its foot; the line starts 32 into the curtain's 64): the lintel (rows 240..256), a small sign over it."""
    im = sign(unpng(out["textures/AJ3K1.png"]), 64, 256, 32, 0, (12, 176, 52, 234), "up")
    band(im, 240, 256)
    return im


def signs(out):
    """The seven way-signs (map_opendoor_theatre.SIGNS). Each wall's x shift (where its line starts in the wall's 64)
    and its rows are worked out from the line and how the engine lays that part: an upper from its foot (from its
    top with dontpegtop), a lower from its top, a wall from its ceiling."""
    tex = lambda n: unpng(out[f"textures/{n}.png"])
    foyer, curtain, stair, booth, wood = tex("AJ3F1"), tex("AJ3K1"), tex("AJ3XP"), tex("AJ3XB"), tex("AJWOOD")
    made = {
        "AJ6TW1": sign(foyer, 128, 64, 0, 0, (40, 4, 88, 46), "up"),          # over the way into the stalls (48 show)
        "AJ6TW2": sign(wood, 64, 112, 0, 0, (8, 6, 56, 44), "right"),        # the stage's front, from its top
        "AJ6TW3": sign(curtain, 128, 384, 48, 0, (6, 286, 122, 374), "right", s=4, rmax=18),   # the north leg's face
        "AJ6TW4": sign(stair, 64, 160, 48, 0, (8, 96, 56, 134), "right"),    # the stair's head, eye high
        "AJ6TW5": sign(stair, 64, 112, 0, 0, (8, 52, 56, 90), "right"),      # the catwalk's end, eye high
        "AJ6TW6": sign(booth, 64, 64, 16, 0, (8, 4, 56, 60), "down"),        # over the drop into the booth
        "AJ6TW7": pass_sign(out),                                            # over the pass door behind the leg
    }
    assert set(made) == {s[2] for s in T.SIGNS}
    for name, im in made.items():
        out[f"textures/{name}.png"] = im.png()


def key_board(out, with_key):
    """The booth's key board (its wall, 112 high from its ceiling 336: eye height at row 71): a dark panel, one brass
    hook, the key's outline painted under it; with_key, the key on the hook over its outline."""
    im = tiled(unpng(out["textures/AJ3XB.png"]), 64, 112, 0, 0)
    x1, y1, x2, y2 = 6, 34, 58, 100
    im.rect(x1 + 2, y1 + 2, x2 + 2, y2 + 2, (16, 14, 12))
    im.rect(x1, y1, x2, y2, (46, 40, 36))
    im.frame(x1, y1, x2, y2, (150, 120, 60), 2)
    kx, ky = 32 - 21, 58                                           # the key, 42 x 30, hangs from the hook by its bow
    outline = Img(42, 30, (0, 0, 0, 0))
    blit(outline, _KEY, 0, 0, 42, 30)
    for j in range(30):
        for i in range(42):
            if outline.px[j * 42 + i][3] < 128:
                continue
            edge = any(not (0 <= i + di < 42 and 0 <= j + dj < 30) or outline.px[(j + dj) * 42 + i + di][3] < 128
                       for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if edge:
                im.set(kx + i, ky + j, (232, 228, 214))           # painted: where the key goes
    im.rect(kx + 7, 46, kx + 10, 58, (206, 180, 96))               # the hook
    im.rect(kx + 7, 46, kx + 14, 48, (206, 180, 96))
    im.disc(kx + 8, 44, 2, (150, 126, 60))
    if with_key:
        key(im, kx, ky, 3)
    return im


def mark(out):
    """Frame 145's mark on the booth's wall south of it (the frame is at the texture's right end, the line starting
    32 into the wall's 64): YELLOW's diamond on a plate, fresh paint (MAP03 shows it forty years on)."""
    im = tiled(unpng(out["textures/AJ3XB.png"]), 64, 112, 32, 0)
    x1, y1, x2, y2 = 30, 40, 60, 92
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (20, 18, 16))
    im.rect(x1, y1, x2, y2, (40, 38, 44))
    im.frame(x1, y1, x2, y2, (150, 140, 120), 1)
    im.diamond((x1 + x2) // 2, y1 + 22, 12, (245, 245, 235))
    im.diamond((x1 + x2) // 2, y1 + 22, 10, YELLOW)
    arrow(im, (x1 + x2) // 2 + 2, y2 - 7, "right", 4, (245, 245, 235))
    return im


def panel(bits):
    """The signal panel by the machine hall's doors THEN (32 x 128 of the passage's wall, from its ceiling): two
    lamps, the key's over the key, the clocked door's over the clocked door; red owed, green paid."""
    im = GI.on_wall(2, "CO", 32, 0)
    x1, y1, x2, y2 = 1, 16, 31, 120
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (20, 20, 20))
    im.rect(x1, y1, x2, y2, (58, 60, 64))
    im.frame(x1, y1, x2, y2, (150, 150, 156), 1)
    clock = gfx.clocked_door()
    for k, (y, paid) in enumerate(((y1 + 4, bits & 1), (y1 + 52, bits & 2))):
        lit = LAMP_GREEN if paid else LAMP_RED
        im.disc(16, y + 7, 7.5, (24, 24, 24))
        im.disc(16, y + 7, 6.5, lit)
        im.disc(14, y + 5, 1.5, (255, 255, 230))
        if k == 0:
            key(im, 2, y + 20, 2)                                   # 28 x 20
        else:
            blit(im, clock, 7, y + 18, 18, 27)
    return im


def make(out):
    global _KEY
    _KEY = unpng(out["graphics/AJKI3.png"])
    out[f"textures/{T.TEX['book']}.png"] = book().png()
    out[f"textures/{T.TEX['door_plate']}.png"] = door_plate().png()
    out[f"textures/{T.TEX['yellow_plate']}.png"] = yellow_plate().png()
    out[f"textures/{T.TEX['foyer_plate']}.png"] = foyer_plate(out).png()
    out[f"textures/{T.NOW_DOOR}.png"] = boarded_door().png()
    out[f"textures/{T.TEX['rail']}.png"] = rail().png()
    out[f"textures/{T.TEX['post']}.png"] = post().png()
    signs(out)
    t = timber()
    out["textures/AJ6TA.png"] = out["flats/AJ6TA.png"] = t.png()
    out["textures/AJ6TU.png"] = foyer_lintel(out).png()
    out["textures/AJ6TC.png"] = casing(out).png()
    for k, name in enumerate(T.TEX["board"]):
        out[f"textures/{name}.png"] = key_board(out, k).png()
    out[f"textures/{T.TEX['mark']}.png"] = mark(out).png()
    for bits, name in enumerate(T.TEX["panel"]):
        out[f"textures/{name}.png"] = panel(bits).png()
