"""MAP27's eve, the study (PLAN.md, "MAP27: the study, Doom's own things (Vadim, 2026-12-07; a board, nothing
merged)"): The Chasm's door leans in the console room, and Doom's own things that the Institute brought back through
it stand there (tools/eve27.py study27 places them; src/zscript/study27.zs shows them).

On the floor the big things, each on a plinth of the Institute's make with a numbered tag (4 to 10 and 12; 1 to 3 are
the keepers' things of MAP23's specimen room, gfx_spec23): id's own actors,
spawned on their plinths as Doom draws them (THINGS; nothing of theirs is drawn here), and two fragments of Doom's
walls on pallets: a switch (SW1COMP, Vadim's pick) sawn out with its computer wall round it, and a marble block
with its face (MARBFACE). On the last board's trestle table the small things behind their cards (13,
14 and 11, FINDS, FIND_NO27): the POISON sign (BRNPOIS) and a computer screen (COMPSTA1) sawn out, each on an easel, and the lost soul's
skull (SKULA1) under a glass bell. Everything of id's is composed in TEXTURES of id's own patches and textures by
name (SLAB: sprite AJYB), so nothing of id's art is copied into the package. Drawn here (PARTS: sprite AJYA; PATCHES):
the plinths, the pallet, the tags, the trestle table, the easel, the bell, the sawn edges and the log page.

A flat part is drawn as seen from above, its row 0 at the back, and laid by gfx_eve27.laid (as the eve's bodies are).
"""
import math
import random

from gfx import Img, digit, shade
from gfx_eve27 import grain, laid, spr
from gfx_look17_4 import INK, KHAKI, PAPER, RED, WOOD, WOOD_D

SPRS = ("AJYA", "AJYB")             # AJYA: PARTS' order; AJYB: SLAB's (TEXTURES)
EDNUMS = {"thing": 20330, "free": 20331, "wall": 20332, "flat": 20333, "switch": 20334, "log": 20335}   # src/mapinfo.txt

# Doom's things set out (src/zscript/study27.zs AjarStudy27: args[0] is the index here). key: (id's class, its
# editor number, what it is in Doom, its sprite (the board), its height, where it comes from)
THINGS = [
    ("lamp", "TechLamp", 85, "the tall techno floor lamp", "TLMPA0", 80, "Doom II's lamp: it lights the door"),
    ("barrel", "AjarStudy27Barrel", 2035, "an explosive barrel (a copy that takes shots and does not explode)",
     "BAR1A0", 32, "Refueling Base's and The Chasm's kind"),
    ("skullcol", "SkullColumn", 37, "the short red pillar with the skull", "COL6A0", 49, "Doom's"),
    ("greentorch", "GreenTorch", 45, "the tall green firestick", "TGRNA0", 96, "The Chasm's own (two in MAP24)"),
    ("greencol", "TallGreenColumn", 30, "the tall green pillar", "COL1A0", 53, "Refueling Base's own (four in MAP10)"),
    ("bluetorch", "ShortBlueTorch", 55, "the short blue firestick", "SMBTA0", 73, "The Chasm's own (one in MAP24)"),
]
THING_OF = {k: i for i, (k, *_r) in enumerate(THINGS)}
SWITCH = ("switch", "a switch, sawn out of its wall: SW1COMP in its computer wall (USE: SW2COMP and back, Doom's "
          "switch sound)", "Doom's computer panel switch (one in MAP24)")
MARBLE = ("marble", "a block sawn out of a marble wall with its face (id's MARBFACE; back, ends and top MARBLE1)",
          "Doom II's hell's own")

# Vadim's second word (2026-12-07: "I liked Lost Soul and some doom signs from the last version though. We can leave
# them. So they're on the table, and some bigger ones (like pillars, or fragments of walls) nearby in the study
# room."): the last board's trestle table, and on it the small things, each behind its card. key: (its card in MAP23 (MAP27's: FIND_NO27), what it is, its scale in hundredths)
FT_W, FT_D, FT_H = 132, 32, 30          # the finds' trestle table: along the wall, deep, high
FT_STEP = 42                            # the finds (and their cards) 42 apart along it
FINDS = [
    ("poison", 9, "the POISON sign sawn out of The Chasm's wall (id's BRNPOIS, eleven in MAP24), on an easel", 60),
    ("screen", 10, "a computer screen sawn out of its panel (id's COMPSTA1), on an easel", 60),
    ("lostsoul", 11, "the lost soul's horned skull, burnt out, under a glass bell (id's SKULA1)", 62),
]
FIND_OF = {k: i for i, (k, *_r) in enumerate(FINDS)}
# The numbers above are MAP23's (its table stands bare but for the skull, 11). On MAP27's eve the keepers' three things
# are 1 to 3 (tools/gfx_spec23.py), so the site's ten finds are 4 to 10 and 12 to 14: the table's three cards there
FIND_NO27 = (13, 14, 11)

PLINTH_W, PLINTH_H = 40, 12         # a plinth: 40 square, 12 high
PALLET_W, PALLET_D, PALLET_H = 80, 32, 10       # the switch's pallet
SLAB_W, SLAB_D, SLAB_H = 64, 20, 128            # the switch's slab: a piece of The Chasm's wall
TAG_W, TAG_H = 16, 15             # a tag: a card 16 by 13 on a foot, its figure 6 by 10
PAGE_W, PAGE_H = 20, 26             # the log page, lying on the console room's desk
PLINTH = shade(KHAKI, 0.9)          # the Institute's steel (its cabinets' and switchboard's khaki)
FELT = (70, 74, 62)                 # a plinth's top: dark baize


def plinth_top():
    im = spr(PLINTH_W, PLINTH_W)
    im.rect(0, 0, PLINTH_W, PLINTH_W, shade(PLINTH, 1.12))
    im.rect(2, 2, PLINTH_W - 2, PLINTH_W - 2, FELT)
    grain(im, 2, 2, PLINTH_W - 2, PLINTH_W - 2, 3, 7101)
    return im


def plinth_side():
    im = spr(PLINTH_W, PLINTH_H)
    im.rect(0, 0, PLINTH_W, PLINTH_H, PLINTH)
    im.rect(0, 0, PLINTH_W, 1, shade(PLINTH, 1.3))          # the top's edge, lit
    im.rect(0, PLINTH_H - 2, PLINTH_W, PLINTH_H, shade(PLINTH, 0.6))     # its foot
    im.rect(0, 1, 1, PLINTH_H - 2, shade(PLINTH, 0.8))
    im.rect(PLINTH_W - 1, 1, PLINTH_W, PLINTH_H - 2, shade(PLINTH, 0.8))
    grain(im, 0, 0, PLINTH_W, PLINTH_H, 3, 7102)
    return im


def pallet_top():
    im = spr(PALLET_W, PALLET_D)
    for y in range(0, PALLET_D, 8):
        im.rect(0, y, PALLET_W, min(PALLET_D, y + 7), shade(WOOD, 1.0 + 0.04 * ((y // 8) % 2)))
        im.rect(0, min(PALLET_D, y + 7), PALLET_W, min(PALLET_D, y + 8), shade(WOOD_D, 0.8))
    grain(im, 0, 0, PALLET_W, PALLET_D, 4, 7103)
    return im


def pallet_side(w=PALLET_W):
    im = spr(w, PALLET_H)
    im.rect(0, 0, w, 3, shade(WOOD, 0.95))                 # the deck's edge
    for x in (0, w // 2 - 4, w - 8):                         # its three blocks
        im.rect(x, 3, x + 8, PALLET_H, shade(WOOD, 0.78))
    im.rect(0, PALLET_H - 2, w, PALLET_H, shade(WOOD_D, 0.85))     # the bottom boards
    grain(im, 0, 0, w, PALLET_H, 4, 7104 + w)
    return im


def tag(n):
    """The numbered tag before a plinth: a white card in a thin black frame, the figure on it, leaning on a foot (two
    figures: a card as much wider)."""
    w = TAG_W + 8 * (len(str(n)) - 1)
    im = spr(w, TAG_H)
    im.rect(0, 0, w, TAG_H - 2, (236, 234, 224))
    im.frame(0, 0, w, TAG_H - 2, INK)
    for k, ch in enumerate(str(n)):
        digit(im, ch, TAG_W // 2 - 3 + 8 * k, 2, INK, 2)
    im.rect(2, TAG_H - 2, w - 2, TAG_H, shade(INK, 1.6))       # the foot
    return im


def page():
    """The Institute's log page lying on the desk: a ruled sheet, a heading bar, lines of handwriting too small to
    read (its words are USE's: study27.zs AjarStudy27Log). No drawing on it."""
    im = spr(PAGE_W, PAGE_H)
    im.rect(0, 0, PAGE_W, PAGE_H, (226, 218, 192))
    grain(im, 0, 0, PAGE_W, PAGE_H, 3, 7105)
    im.rect(2, 2, PAGE_W - 2, 4, shade(RED, 0.85))
    rnd = random.Random(7106)
    for y in range(6, PAGE_H - 1, 2):
        im.rect(1, y + 1, PAGE_W - 1, y + 2, (196, 200, 214))
        x, end = 2, rnd.randrange(PAGE_W - 7, PAGE_W - 1)
        while x < end:
            k = rnd.randrange(1, 4)
            im.rect(x, y, min(end, x + k), y + 1, (60, 62, 86))
            x += k + 1
    return im


CARD = (240, 238, 230)
GLASS = (200, 216, 210)


def figures(im, s, cx, y, c, sc=1):
    """Figures (gfx.digit's 3 by 5) centred at cx, set close (a gap of one dot), its top at y."""
    w = len(s) * 4 * sc - sc
    for k, ch in enumerate(s):
        digit(im, ch, round(cx - w / 2) + k * 4 * sc, y, c, sc)


def ft_top(nos=tuple(f[1] for f in FINDS)):
    """The trestle table's top, from above, its row 0 at the wall (FT_W by FT_D): three boards along it, and by its
    front edge before each find its white card lying flat, its number (nos) read from the front."""
    w, d = FT_W, FT_D
    im = spr(w, d)
    pl = [0, 11, 22, d]
    for k in range(3):
        im.rect(0, pl[k], w, pl[k + 1], shade(WOOD, (1.16, 1.06, 1.2)[k]))
        im.rect(0, pl[k + 1] - 1, w, pl[k + 1], shade(WOOD, 0.68))
    grain(im, 0, 0, w, d, 5, 3131)
    for i, n in enumerate(nos):
        cx = w / 2 + (i - (len(FINDS) - 1) / 2) * FT_STEP
        x0, y0 = round(cx - 8), d - 15
        im.rect(x0 + 1, y0 + 1, x0 + 17, y0 + 15, shade(WOOD, 0.62))     # its shadow
        im.rect(x0, y0, x0 + 16, y0 + 14, CARD)
        im.rect(x0, y0 + 13, x0 + 16, y0 + 14, shade(CARD, 0.8))
        figures(im, str(n), x0 + 8, y0 + 2, INK, 2)
    return im


def _board_edge(im, w):
    im.rect(0, 0, w, 4, shade(WOOD, 1.12))
    im.rect(0, 0, w, 1, shade(WOOD, 1.35))
    im.rect(0, 3, w, 4, WOOD_D)


def ft_front():
    """Its front (FT_W by FT_H): the board's thick edge, and near each end a trestle: its beam under the board, two
    legs splayed out, a brace; clear between them."""
    w, h = FT_W, FT_H
    im = spr(w, h)
    _board_edge(im, w)
    for x0 in (10, w - 26):
        im.rect(x0 - 2, 4, x0 + 18, 7, shade(WOOD, 0.75))
        for k in range(h - 7):
            y = 7 + k
            xl = x0 + 4 - k * 5 // (h - 7)
            xr = x0 + 11 + k * 5 // (h - 7)
            im.rect(xl, y, xl + 3, y + 1, shade(WOOD, 0.88))
            im.set(xl, y, shade(WOOD, 1.05))
            im.rect(xr, y, xr + 3, y + 1, shade(WOOD, 0.72))
        im.rect(x0 + 2, h - 10, x0 + 15, h - 8, shade(WOOD, 0.7))
    grain(im, 0, 0, w, h, 3, 3132)
    return im


def ft_back():
    """Its back (FT_W by FT_H), at the wall: the trestles' far legs in the board's shade."""
    w, h = FT_W, FT_H
    im = spr(w, h)
    im.rect(0, 0, w, 4, shade(WOOD, 0.7))
    for x0 in (10, w - 26):
        for k in range(h - 4):
            y = 4 + k
            im.rect(x0 + 3 - k * 4 // (h - 4), y, x0 + 6 - k * 4 // (h - 4), y + 1, shade(WOOD, 0.6))
            im.rect(x0 + 11 + k * 4 // (h - 4), y, x0 + 14 + k * 4 // (h - 4), y + 1, shade(WOOD, 0.6))
    return im


def ft_end():
    """Its end (FT_D by FT_H): the board's end grain, and the trestle's A: two legs splayed, a crossbar."""
    w, h = FT_D, FT_H
    im = spr(w, h)
    im.rect(0, 0, w, 4, shade(WOOD, 0.98))
    im.rect(0, 0, w, 1, shade(WOOD, 1.25))
    for x in range(1, w, 6):
        im.rect(x, 1, x + 1, 4, shade(WOOD, 0.62))
    im.rect(4, 4, w - 4, 7, shade(WOOD, 0.75))
    for k in range(h - 7):
        y = 7 + k
        xl = 10 - k * 9 // (h - 7)
        xr = w - 13 + k * 9 // (h - 7)
        im.rect(xl, y, xl + 3, y + 1, shade(WOOD, 0.9))
        im.set(xl, y, shade(WOOD, 1.1))
        im.rect(xr, y, xr + 3, y + 1, shade(WOOD, 0.74))
    im.rect(5, h - 11, w - 5, h - 9, shade(WOOD, 0.7))
    return im


# the finds that are id's pictures (TEXTURES: id's picture cut by a Graphic, between a back and a front drawn here)
EASEL_W, EASEL_H = 68, 66
POISON = (64, 44, 0, 56)                # the sign cut from BRNPOIS: w, h; where in the texture: x, y
POISON_AT = (2, 4)                      # ... where it stands on the easel
SCREEN = (50, 42, 4, 3)                 # the screen cut from COMPSTA1 (its blue screen, top left)
SCREEN_AT = (9, 6)
SKULL = (44, 34, 13)                    # SKULA1 from row 13 (the fire over it cut off): 44 by 34
SKULL_AT = (7, 12)
SKULL_W = 58


def easel():
    """An easel, from the front (EASEL_W by EASEL_H): its two front legs splayed, its back leg (behind the panel)."""
    w, h = EASEL_W, EASEL_H
    im = spr(w, h)
    for x0, x1, c in ((34, 6, WOOD), (34, 60, shade(WOOD, 0.85)), (34, 38, shade(WOOD, 0.6))):
        for k in range(h - 2):
            x = round(x0 + (x1 - x0) * k / (h - 3))
            im.rect(x, 1 + k, x + 3, 2 + k, c)
    return im


def sawn(cut, at, seed):
    """... its front: the sawn edges round the piece (raw grey steel, the saw's teeth marks), the easel's ledge."""
    w, h = EASEL_W, EASEL_H
    im = spr(w, h)
    px, py = at
    pw, ph = cut[:2]
    rnd = random.Random(seed)
    raw = (150, 150, 140)
    for x in range(px, px + pw):
        for y in (py, py + ph - 1):
            im.set(x, y, shade(raw, rnd.uniform(0.8, 1.15)))
        if x % 3 == 0:
            im.set(x, py + 1, shade(raw, 0.7))
    for y in range(py, py + ph):
        for x in (px, px + pw - 1):
            im.set(x, y, shade(raw, rnd.uniform(0.8, 1.15)))
    im.rect(px - 2, py + ph, px + pw + 2, py + ph + 4, WOOD)
    im.rect(px - 2, py + ph, px + pw + 2, py + ph + 1, shade(WOOD, 1.3))
    return im


def bell_back():
    """The lost soul's bell, behind (SKULL_W square): its wooden base, the bell's far rim."""
    w = h = SKULL_W
    im = spr(w, h)
    im.rect(2, h - 8, 56, h, WOOD_D)
    im.rect(2, h - 8, 56, h - 7, shade(WOOD_D, 1.4))
    im.rect(5, h - 10, 53, h - 8, shade(GLASS, 0.55))
    return im


def bell_front():
    """... before it: the glass bell (its outline, the gleams), its near rim, its knob."""
    w = h = SKULL_W
    im = spr(w, h)
    cx, r, base = 29, 25, h - 9
    for y in range(4, base):
        if y < 4 + r:
            dy = (4 + r) - y
            dx = math.sqrt(max(0, r * r - dy * dy))
        else:
            dx = r
        for x in (round(cx - dx), round(cx + dx)):
            im.set(x, y, shade(GLASS, 1.05))
    for k in range(40):
        a = math.radians(200 + k * 1.3)
        im.set(round(cx + (r - 4) * math.cos(a)), round(4 + r + (r - 4) * math.sin(a)), (246, 252, 252))
    for y in range(28, 44):
        im.set(cx - r + 4, y, (236, 244, 244))
    for y in range(10, 18):
        im.set(cx + 14 + (y - 10) // 3, y, (236, 244, 244))
    im.rect(cx - r, base, cx + r + 1, base + 2, shade(GLASS, 0.8))
    im.rect(cx - 3, 1, cx + 4, 4, shade(GLASS, 0.9))
    return im


# drawn patches for TEXTURES (patches/<name>.png)
PATCHES = {"AJYPE": easel, "AJYPP": lambda: sawn(POISON, POISON_AT, 3141), "AJYPS": lambda: sawn(SCREEN, SCREEN_AT, 3142),
           "AJYSB": bell_back, "AJYSF": bell_front}


PARTS = [
    ("plinth_top", plinth_top, "flat"),
    ("plinth_side", plinth_side, "wall"),
    ("pallet_top", pallet_top, "flat"),
    ("pallet_side", pallet_side, "wall"),
    ("pallet_end", lambda: pallet_side(PALLET_D), "wall"),
    ("page", page, "flat"),
    ("ft_top", ft_top, "flat"),
    ("ft_front", ft_front, "wall"),
    ("ft_back", ft_back, "wall"),
    ("ft_end", ft_end, "wall"),
] + [(f"tag{n}", (lambda n: lambda: tag(n))(n), "wall") for n in range(1, 9)] + [
    (f"tag{n}", (lambda n: lambda: tag(n))(n), "wall") for n in (9, 10, 12)] + [    # (since 2026-12-23: MAP27's alone,
    ("ft_top27", lambda: ft_top(FIND_NO27), "flat")]                                # after MAP23's, whose args stay)
PART_OF = {k: i for i, (k, _, _) in enumerate(PARTS)}
KIND_OF = {k: kind for k, _, kind in PARTS}
assert len(PARTS) <= 26

# sprite AJYB, composed in TEXTURES of id's pictures. The switch's slab: id's patches as id composes SW1COMP and SW2COMP
# (TEXTURE1: COMP04_5 over two COMP03_4, the switch SW2S0, SW2S1), Vadim's pick of 2026-12-07; its back the same wall
# without the switch, its ends COMPSPAN's (COMP03_4 twice), its top cut from COMP04_5. The marble block: id's MARBFACE and MARBLE1 by
# name, shown at half size (64 by 64, 20 deep). The finds on the table: the cut (a Graphic of id's picture) between the
# back and the front drawn here (PATCHES). key: (frame, width, height, patches, kind, scale in hundredths)
_WALL = (("COMP04_5", 0, 0), ("COMP03_4", 0, 64), ("COMP03_4", 32, 64))
_SPAN = (("COMP03_4", 0, 0), ("COMP03_4", 0, 64))
MARBLE_S = 50
SLAB = {
    "slab_sw1": (0, SLAB_W, SLAB_H, _WALL + (("SW2S0", 16, 72),), "wall", 0),     # the switch's face as it is
    "slab_sw2": (1, SLAB_W, SLAB_H, _WALL + (("SW2S1", 16, 72),), "wall", 0),     # ... thrown
    "slab_back": (2, SLAB_W, SLAB_H, _WALL, "wall", 0),
    "slab_end": (3, SLAB_D, SLAB_H, _SPAN, "wall", 0),
    "slab_top": (4, SLAB_W, SLAB_D, (("COMP04_5", 0, 0),), "flat", 0),
    "marble_face": (5, 128, 128, (("MARBFACE", 0, 0),), "wall", MARBLE_S),
    "marble_back": (6, 128, 128, (("MARBLE1", 0, 0),), "wall", MARBLE_S),
    "marble_end": (7, 40, 128, (("MARBLE1", 0, 0),), "wall", MARBLE_S),
    "marble_top": (8, 128, 40, (("MARBLE1", 0, 0),), "flat", MARBLE_S),
    "poison": (9, EASEL_W, EASEL_H, (("AJYPE", 0, 0), ("AJYGP",) + POISON_AT, ("AJYPP", 0, 0)), "free", 60),
    "screen": (10, EASEL_W, EASEL_H, (("AJYPE", 0, 0), ("AJYGS",) + SCREEN_AT, ("AJYPS", 0, 0)), "free", 60),
    "lostsoul": (11, SKULL_W, SKULL_W, (("AJYSB", 0, 0), ("AJYGK",) + SKULL_AT, ("AJYSF", 0, 0)), "free", 62),
}
MARBLE_W, MARBLE_D, MARBLE_H = 64, 20, 64


def index(key):
    """A part's args[0] for study27.zs (sprite SPRS[i // 26], frame i % 26)."""
    if key in SLAB:
        return 26 + SLAB[key][0]
    return PART_OF[key]


def scale(key):
    """Its args[1] (0: as drawn)."""
    return SLAB[key][5] if key in SLAB else 0


def height(key):
    """Its height in the level."""
    if key in SLAB:
        return 1 if SLAB[key][4] == "flat" else SLAB[key][2] * (SLAB[key][5] or 100) / 100
    return 1 if KIND_OF[key] == "flat" else _draw(key).h


_CACHE = {}


def _draw(key):
    if key not in _CACHE:
        _CACHE[key] = dict((k, f) for k, f, _ in PARTS)[key]()
    return _CACHE[key]


def textures():
    """The slab's sprites, composed of id's patches."""
    out = ["\n// MAP27's eve, the study (tools/gfx_study27.py): a switch sawn out of its wall (SW1COMP), of id's own patches;"
           "\n// a marble block, id's MARBFACE; the finds on the table, id's BRNPOIS, COMPSTA1, SKULA1 cut\n"]
    pw, ph, sx, sy = POISON
    out.append(f'Graphic AJYGP, {pw}, {ph}\n{{\n\tPatch "BRNPOIS", {-sx}, {-sy}\n}}\n')
    pw, ph, sx, sy = SCREEN
    out.append(f'Graphic AJYGS, {pw}, {ph}\n{{\n\tPatch "COMPSTA1", {-sx}, {-sy}\n}}\n')
    kw, kh, ky = SKULL
    out.append(f'Graphic AJYGK, {kw}, {kh}\n{{\n\tPatch "SKULA1", 0, {-ky}\n\t{{\n\t\tBlend 36, 30, 26, 0.66\n\t}}\n}}\n')
    for key, (f, w, h, patches, kind, _s) in SLAB.items():
        ox, oy = (w // 2, h // 2) if kind == "flat" else (w // 2, h)
        out.append(f"Sprite {SPRS[1]}{chr(65 + f)}0, {w}, {h}\n{{\n\tOffset {ox}, {oy}\n"
                   + "".join(f"\tPatch {p}, {x}, {y}\n" for p, x, y in patches) + "}\n")
    return "".join(out)


def make(out):
    """The drawn parts' sprites and the composed sprites' TEXTURES."""
    for i, (key, _, kind) in enumerate(PARTS):
        im = laid(_draw(key)) if kind == "flat" else _draw(key)
        out[f"sprites/{SPRS[0]}{chr(65 + i)}0.png"] = im.png(grab=(im.w // 2, im.h // 2 if kind == "flat" else im.h))
    for name, f in PATCHES.items():
        out[f"patches/{name}.png"] = f().png()
    out["textures.txt"] = out["textures.txt"] + textures().encode()


def board_art(d):
    """The board's pictures of the drawn parts (as seen: the flats as drawn, from above), 1 to 1: <d>/<key>.png."""
    import os
    os.makedirs(d, exist_ok=True)
    for key, _, _ in PARTS:
        with open(os.path.join(d, f"{key}.png"), "wb") as f:
            f.write(_draw(key).png())
    for name, fn in PATCHES.items():
        with open(os.path.join(d, f"{name}.png"), "wb") as f:
            f.write(fn().png())
