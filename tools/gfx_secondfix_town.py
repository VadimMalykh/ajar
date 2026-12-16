"""MAP29 "Second Fix", the third version, stage 1: the pictures of the four new places (tools/map_secondfix_town.py).
Fronts under the sky are laid from its edge at 512 down (a one-sided wall: row r at 512 - r); walls named in
map_secondfix_town.ALIGNED are laid by their place in the world (64 wide, the same each 64).

The back lane
  textures/AJ29LB   the houses' backs, 64 by 512: sooty brick, a sash window upstairs and one down, their stone sills,
                    the house's downpipe beside them (laid one bay in three: map_secondfix_town backs())
  textures/AJ29LC   the same, plain brick
  textures/AJ29GL   a leaf of the dock's gate folded back, 64 by 144 (a body 8 thick): iron bars on a frame, the dark
                    of the lane through them, spikes along its head
The arcade (a glazed roof at 200 over a floor of 8: its walls 192 high, laid from the roof down)
  textures/AJ29R1   a shop's window with its blind down, 64 by 192: a painted fascia (no name: shut), the window's
                    frame and sill, the blind behind the glass, a stall riser of tiles
  textures/AJ29R2   a shop's door, shut: the same fascia, a panelled door with its glass blinded, a letter plate
  textures/AJ29R3   a pier between them: cream stucco, a capital under the roof's beam
  textures/AJ29RA   the arch at its mouth and at its west end, 128 by 64, masked: stucco spandrels, a keystone
  textures/AJ29RN   its name over the mouth in the street's front, 128 by 312 (200..512): stucco, a glazed lunette,
                    THE ARCADE on a fascia over the arch
  flats/AJ29GF      the glazed roofs (the arcade's and the market's), from under them: pale panes, iron bars
  flats/AJ29RF      its floor: black and white tiles laid diagonally, a border
The picture house (MAP31's look 1, Palace, gfx_cinema: what that hall was forty years before)
  textures/AJ29CF   its front, 64 by 512: cream faience in courses, a red and gilt band at the top, black granite
                    at the foot
  textures/AJ29CN   the middle of the front over the canopy, 256 by 512: three tall stair windows between fins,
                    THE PALACE in red on the faience over the canopy, and under it either side of the doorway a
                    pair of shut glazed doors
  textures/AJ29CC   the canopy's edge, 64 by 32: gilt rules, a red band, its bulbs (lit)
  textures/AJ29EX   the back exit's doors, 64 by 128 (both sides): two steel leaves painted maroon, push bars
  textures/AJ29PJ   the projector, 64 by 56 (a body 48 across): its lamphouse, the gate and lens, two spool arms
  textures/AJ29NB   the notice board in the foyer, 64 by 160 (the foyer's wall over its dado, AJYF1): a framed board
                    of programme bills pinned on green baize
  textures/AJ29BL, AJYSD<n>, AJYSE<n>  the foyer's stair to the box as one piece of joinery (2026-12-16): its side
                    along the foyer, the landing's 64 with the bill of TOMORROW (AJ29BL) and the three steps' 96
                    (AJYSD), and the landing's end, 80 (AJYSE), each 160 high hung from the foyer's ceiling: rails
                    level at every step's height, a panel in each bay, a board on a plinth under the lowest, each
                    step's nosing at its own top (stair_joinery). <n> the cinema's look: 1 the Palace, 3 MAP31's
                    (MAP30 NOW and AFTER)
The covered market
  textures/AJ29MF   its front, 672 by 512, one picture: red brick and stone, a pedimented gable with the clock's
                    oculus and MARKET HALL in its frieze, two round-headed gateways with their fanlights, three tall
                    windows, a plinth
  textures/AJ29MW   the hall's walls, 64 by 256: glazed white tiles to 104 with a green band, brick above, an iron
                    bracket under the roof
  textures/AJ29MG   a leaf of a gateway's gates folded back, 64 by 192: iron scrolls on bars, dark behind
  textures/AJ29IC   an iron column, 16 by 256: green paint, round (lit from the left), base and capital
  textures/AJ29MA   the first-aid post's niche: the hall's wall over it (rows 0..136 of AJ29MW) with the FIRST AID
                    plate on the shutter's box
  textures/AJ29TS, AJ29TT, flats/AJ29TP, AJ29TQ   the stalls under their tarpaulins for the night, green and red
                    stripes: the sides 64 by 40 (the sheet hanging, its ropes), the tops
  textures/AJ29CB   the cold store's outside in the hall, 64 by 256: the hall's wall over a box of white insulated panels
  textures/AJ29CD   the same with its door: a steel door, its big lever, COLD STORE stencilled
  textures/AJ29CI, AJ29CE   inside it, 64 by 128: white tiles to the ceiling, rimed; its door from inside, frost
                    thick on it (stage 2)
  flats/AJ29K1, AJ29K2   its floor: wet quarry tiles; the same with the drain in the middle (stage 2)
  textures/AJ29KI, flats/AJ29KJ   blocks of ice 32 square: their sides (four to the picture) and their top
  textures/AJ29KC   crates 32 square (four to the picture); AJ29KH the rail's hangers and hooks, 64 by 48, masked
The viaduct (blue engineering brick, the street's width)
  textures/AJ29VD   its face, 64 by 384 (laid from the parapet's top at 384): coping, the parapet, a stone string
                    course, brick down to the street with a pier's batter
  textures/AJ29VA   the arch's slab, 192 by 128 (256..384, a 3D floor's side): the same courses over a ring of
                    voussoirs at its foot
  textures/AJ29VB   the vault inside, 64 by 384: the same brick in soot, damp streaks
  textures/AJ29VG   the gates under the arch, 192 by 256, masked: the arch's ring and spandrels round iron bars,
                    their rails and spikes; the vault's dark through them
  sprites AJ2Q A0, B0   the signal on the deck: a post with its lamp, lit red (A) and out (B)
"""
import random

import gfx
from gfx import Img, shade, text
from gfx_station import arch
import gfx_yard as gy

BRICK = (92, 60, 50)
SOOT = (58, 46, 42)
STONE = (186, 176, 156)
MORTAR = (64, 54, 50)
CREAM = (226, 212, 176)
FAIENCE = (232, 220, 190)
RED = (150, 32, 34)
GILT = (214, 178, 84)
GRANITE = (40, 38, 42)
IRON = (34, 40, 36)
IRON_GREEN = (46, 74, 58)
GLASS = (26, 30, 40)
LINEN = (214, 198, 160)
TILE = (226, 228, 222)
BLUE_BRICK = (62, 64, 78)


def brick(w, h, c, joint, seed, course=8, var=(0.86, 0.95, 1.0, 1.06)):
    """Stretchers 16 long, half-bond, each its own shade."""
    im = Img(w, h, c)
    rnd = random.Random(seed)
    for j, y in enumerate(range(0, h, course)):
        for x in range(-16, w, 16):
            x0 = x + (8 if j % 2 else 0)
            col = shade(c, rnd.choice(var))
            im.rect(max(0, x0), y, min(w, x0 + 16), y + course, col)
            if 0 <= x0 < w:
                im.rect(x0, y, x0 + 1, y + course, joint)
        im.rect(0, y, w, y + 1, joint)
    return im


def soot(im, y1, y2, f1, f2):
    """Darkens rows y1..y2 from f1 to f2."""
    for y in range(y1, min(y2, im.h)):
        f = f1 + (f2 - f1) * (y - y1) / max(1, y2 - y1)
        for x in range(im.w):
            p = im.px[y * im.w + x]
            im.px[y * im.w + x] = list(shade(p[:3], f)) + [p[3]]


def paste(dst, src, x0, y0, keep_alpha=False):
    for y in range(src.h):
        for x in range(src.w):
            p = src.px[y * src.w + x]
            if p[3] or keep_alpha:
                dst.set(x0 + x, y0 + y, p)


def copy(im, y0=0, y1=None):
    y1 = im.h if y1 is None else y1
    out = Img(im.w, y1 - y0)
    out.px = [list(p) for p in im.px[y0 * im.w:y1 * im.w]]
    return out


def centred(im, s, y, c, scale=1, x0=0, w=None):
    w = im.w if w is None else w
    n = len(s) * 6 * scale - scale
    text(im, s, x0 + (w - n) // 2, y, c, scale)


def sash(im, x1, y1, x2, y2, frame=(190, 184, 170), seed=0):
    """A sash window, dark: its frame, the meeting rail, glazing bars, a stone sill and a lintel."""
    im.rect(x1 - 3, y1 - 6, x2 + 3, y1, shade(STONE, 0.9))                    # the lintel
    im.rect(x1 - 3, y1 - 1, x2 + 3, y1, shade(STONE, 0.6))
    im.rect(x1, y1, x2, y2, frame)
    im.rect(x1 + 2, y1 + 2, x2 - 2, y2 - 2, GLASS)
    rnd = random.Random(seed)
    for y in range(y1 + 2, y2 - 2):                                           # a reflection, faint
        f = 1.0 + 0.25 * (1 - (y - y1) / (y2 - y1))
        for x in range(x1 + 2, x2 - 2):
            if (x - y) % 23 < 3:
                im.set(x, y, shade(GLASS, f + 0.3))
    mid = (y1 + y2) // 2
    im.rect(x1, mid - 1, x2, mid + 2, frame)                                  # the meeting rail
    cx = (x1 + x2) // 2
    im.rect(cx, y1, cx + 1, y2, frame)
    im.rect(x1 - 4, y2, x2 + 4, y2 + 5, shade(STONE, 1.0))                    # the sill
    im.rect(x1 - 4, y2 + 5, x2 + 4, y2 + 6, shade(STONE, 0.45))
    if rnd.random() < 0.5:                                                    # a curtain drawn in one
        im.rect(x1 + 2, y1 + 2, cx - 1, mid - 1, (70, 40, 38))


# --- the back lane ------------------------------------------------------------------------------------------------
def backs(windows):
    im = brick(64, 512, BRICK, MORTAR, 2960 + windows)
    im.noise(5, 2961)
    im.rect(0, 0, 64, 6, shade(STONE, 0.7))                                   # the parapet's coping
    im.rect(0, 6, 64, 8, shade(STONE, 0.4))
    soot(im, 8, 120, 0.7, 1.0)
    soot(im, 380, 512, 1.0, 0.62)
    if windows:
        sash(im, 22, 150, 50, 230, seed=1)
        sash(im, 22, 330, 50, 400, seed=2)
        for x in range(10):                                                   # the downpipe, round, painted black
            f = 0.5 + 0.9 * max(0.0, 1 - abs(x - 4) / 6)
            im.rect(x + 2, 8, x + 3, 512, shade((40, 44, 42), f))
        im.rect(0, 8, 14, 22, (36, 38, 38))                                   # its hopper head
        im.rect(0, 8, 14, 9, (80, 82, 80))
        for y0 in (90, 210, 330, 450):                                        # its brackets
            im.rect(1, y0, 13, y0 + 4, (26, 28, 28))
        im.rect(0, 500, 16, 512, (30, 32, 32))                                # its shoe
    return im


def gate_leaf(w, h, seed, scrolls=False):
    """An iron gate's leaf folded back against a wall: bars on a frame, spikes at its head, dark between."""
    im = Img(w, h, (20, 22, 22))
    rnd = random.Random(seed)
    for x in range(1, w, 6):                                                  # the bars, round
        for d in range(3):
            im.rect(x + d, 10, x + d + 1, h, shade(IRON_GREEN, (0.8, 1.3, 0.6)[d]))
        im.tri(x + 1, 5, 5, shade(IRON_GREEN, 1.2))                           # the spikes
    for y in (14, h // 2, h - 10):                                            # the rails
        im.rect(0, y, w, y + 4, IRON_GREEN)
        im.rect(0, y, w, y + 1, shade(IRON_GREEN, 1.5))
        im.rect(0, y + 3, w, y + 4, shade(IRON_GREEN, 0.5))
    im.rect(0, 10, 3, h, shade(IRON_GREEN, 0.9))                              # the stiles
    im.rect(w - 3, 10, w, h, shade(IRON_GREEN, 0.7))
    if scrolls:                                                               # a band of scrolls between the rails
        ys = 14 + 4, h // 2
        for cx in range(8, w, 16):
            for cy, r in ((ys[0] + 10, 7), (ys[1] - 10, 7)):
                for a in range(0, 360, 6):
                    import math
                    rr = r * (0.5 + 0.5 * a / 360)
                    im.set(int(cx + rr * math.cos(math.radians(a))), int(cy + rr * math.sin(math.radians(a))),
                           shade(IRON_GREEN, 1.3))
    im.noise(3, seed)
    return im


# --- the arcade ---------------------------------------------------------------------------------------------------
ARC_PAINT = (36, 70, 58)                # the shopfronts' paint: deep green
STUCCO = (222, 212, 186)


def arcade_bay(kind):
    """A bay of the arcade, 64 by 192: the beam under the roof (rows 0..12), the fascia (12..36), then the bay."""
    im = Img(64, 192, STUCCO)
    im.noise(4, 2970)
    im.rect(0, 0, 64, 10, shade(STUCCO, 0.8))                                 # the roof's beam, its moulding
    im.rect(0, 10, 64, 12, shade(STUCCO, 0.5))
    if kind == "pier":
        im.rect(14, 12, 50, 26, shade(STUCCO, 1.05))                          # the capital
        im.rect(12, 24, 52, 28, shade(STUCCO, 0.75))
        im.rect(18, 28, 46, 176, shade(STUCCO, 1.02))                         # the pilaster, fluted
        for x in (23, 29, 35, 41):
            im.rect(x, 32, x + 2, 172, shade(STUCCO, 0.82))
        im.rect(14, 176, 50, 192, shade(STUCCO, 0.8))                         # its base
        im.rect(14, 176, 50, 177, shade(STUCCO, 1.1))
        return im
    im.rect(0, 12, 64, 36, ARC_PAINT)                                         # the fascia, its gilt rules
    im.rect(2, 15, 62, 16, GILT)
    im.rect(2, 32, 62, 33, GILT)
    im.rect(0, 36, 64, 40, shade(ARC_PAINT, 0.5))
    im.rect(0, 40, 64, 192, ARC_PAINT)
    im.rect(0, 40, 3, 192, shade(ARC_PAINT, 0.7))
    im.rect(61, 40, 64, 192, shade(ARC_PAINT, 0.7))
    if kind == "window":
        im.rect(6, 44, 58, 146, shade(ARC_PAINT, 1.3))                        # the frame
        im.rect(8, 46, 56, 144, (30, 28, 26))
        im.rect(8, 46, 56, 50, (90, 84, 76))                                  # the blind's roller
        im.rect(9, 50, 55, 136, LINEN)                                        # the blind, down
        for y in range(56, 136, 14):
            im.rect(9, y, 55, y + 1, shade(LINEN, 0.88))
        im.rect(9, 134, 55, 137, (128, 90, 54))                               # its lath and ring
        im.disc(32, 140, 2, (164, 136, 72))
        im.rect(8, 50, 9, 144, shade(GLASS, 1.6))                             # the glass's edge catching the light
        im.rect(4, 146, 60, 150, shade(STONE, 1.0))                           # the sill
        im.rect(4, 150, 60, 151, shade(STONE, 0.45))
        im.rect(6, 151, 58, 188, (180, 186, 176))                             # the stall riser, tiled
        for y in range(151, 188, 6):
            im.rect(6, y, 58, y + 1, (130, 136, 128))
        for x in range(6, 58, 8):
            im.rect(x, 151, x + 1, 188, (130, 136, 128))
    else:
        im.rect(12, 44, 52, 190, shade(ARC_PAINT, 1.2))                       # the door, its frame
        im.rect(15, 47, 49, 190, ARC_PAINT)
        im.rect(18, 50, 46, 110, (30, 28, 26))                                # its glass, blinded
        im.rect(19, 51, 45, 106, LINEN)
        im.rect(19, 104, 45, 106, (128, 90, 54))
        im.frame(18, 116, 46, 150, shade(ARC_PAINT, 0.65), 2)                 # its panels
        im.frame(18, 154, 46, 186, shade(ARC_PAINT, 0.65), 2)
        im.rect(24, 132, 40, 135, (180, 150, 80))                             # the letter plate, the knob
        im.disc(44, 128, 2, (190, 160, 90))
        im.rect(12, 40, 52, 44, shade(ARC_PAINT, 1.4))                        # the fanlight's transom
    im.noise(3, 2971 if kind == "window" else 2972)
    return im


def arcade_arch():
    """The arch at the arcade's ends, 128 by 64: stucco spandrels round a half circle, its moulding, a keystone."""
    im = Img(128, 64, STUCCO)
    im.noise(4, 2973)
    im.rect(0, 0, 128, 6, shade(STUCCO, 0.8))
    im.rect(0, 6, 128, 8, shade(STUCCO, 0.55))
    hole = Img(128, 64, (0, 0, 0, 0))
    for y in range(64):                                                       # radius 60, its crown at row 10
        d = 70 - y
        half = int((60 * 60 - d * d) ** 0.5) if d < 60 else 0
        if d <= 0:
            half = 60
        for x in range(64 - half, 64 + half):
            im.set(x, y, (0, 0, 0, 0))
        r2 = (64 - half - 4, 64 - half)                                       # the moulding round the opening
        if half:
            im.rect(max(0, r2[0]), y, r2[1], y + 1, shade(STUCCO, 0.72))
            im.rect(64 + half, y, min(128, 64 + half + 4), y + 1, shade(STUCCO, 0.72))
    im.rect(58, 6, 70, 16, shade(STUCCO, 1.08))                               # the keystone
    im.rect(58, 15, 70, 16, shade(STUCCO, 0.6))
    im.rect(0, 58, 4, 64, shade(STUCCO, 0.72))
    im.rect(124, 58, 128, 64, shade(STUCCO, 0.72))
    return im


def arcade_name():
    """Over the arcade's mouth in the street's front, 128 by 312 (rows from 512 down to 200): stucco to match the
    arch, a cornice at the top, a glazed lunette, THE ARCADE on a dark fascia just over the arch."""
    im = Img(128, 312, STUCCO)
    im.noise(4, 2974)
    im.rect(0, 0, 128, 12, shade(STUCCO, 1.05))                               # the cornice
    im.rect(0, 12, 128, 16, shade(STUCCO, 0.55))
    for x in range(4, 128, 10):                                               # its dentils
        im.rect(x, 16, x + 5, 22, shade(STUCCO, 0.85))
    for x in (6, 112):                                                        # the two pilasters
        im.rect(x, 24, x + 10, 312, shade(STUCCO, 1.06))
        im.rect(x + 9, 24, x + 10, 312, shade(STUCCO, 0.7))
    # the lunette: a half circle of glass in iron glazing bars, its stone ring
    arch(im, 64, 90, 46, 200, shade(STUCCO, 0.7))
    arch(im, 64, 96, 40, 196, GLASS)
    for k in range(-3, 4):                                                    # the fan's bars
        for t in range(0, 100):
            x = 64 + int(k * 12 * t / 100)
            y = 196 - t
            if (x - 64) ** 2 + (y - 136) ** 2 <= 40 * 40 or y >= 136:
                im.set(x, y, (60, 62, 58))
    im.rect(24, 196, 104, 200, shade(STONE, 0.9))
    im.rect(0, 236, 128, 262, (30, 34, 40))                                   # the fascia, its name
    im.rect(0, 236, 128, 238, GILT)
    im.rect(0, 260, 128, 262, GILT)
    centred(im, "THE ARCADE", 244, GILT, 2)
    im.rect(0, 300, 128, 312, shade(STUCCO, 0.8))                             # the arch's impost band
    im.rect(0, 310, 128, 312, shade(STUCCO, 0.5))
    return im


def tiles_flat():
    im = Img(64, 64, (210, 206, 196))
    for y in range(64):
        for x in range(64):
            u, v = (x + y) % 32, (x - y) % 32
            if (u < 16) != (v < 16):
                im.set(x, y, (36, 34, 36))
    im.noise(5, 2975)
    return im


# --- the picture house --------------------------------------------------------------------------------------------
def faience(w, h, seed):
    """Cream glazed blocks in courses of 32, joints fine, a glaze that catches the light at each block's head."""
    im = Img(w, h, FAIENCE)
    rnd = random.Random(seed)
    for j, y in enumerate(range(0, h, 32)):
        for x in range(0, w, 32):
            x0 = x + (16 if j % 2 else 0)
            c = shade(FAIENCE, rnd.choice((0.95, 0.98, 1.0, 1.02)))
            for xx in range(x0, x0 + 32):
                im.rect(xx % w, y, xx % w + 1, y + 32, c)
            im.rect(x0 % w, y, x0 % w + 1, y + 32, shade(FAIENCE, 0.7))
            im.rect(x0 % w, y + 1, (x0 % w) + 30, y + 2, shade(FAIENCE, 1.06))
        im.rect(0, y, w, y + 1, shade(FAIENCE, 0.7))
    im.noise(3, seed)
    return im


def ph_front():
    im = faience(64, 512, 2976)
    band(im, 64)
    for x in (0, 32):                                                         # the fins between the bays
        im.rect(x + 14, 40, x + 18, 344, shade(FAIENCE, 1.08))
        im.rect(x + 18, 40, x + 19, 344, shade(FAIENCE, 0.7))
    plinth(im, 64)
    return gy.mirror(im)


def band(im, w):
    im.rect(0, 0, w, 18, RED)                                                 # the red and gilt band at the top
    im.rect(0, 0, w, 2, GILT)
    im.rect(0, 16, w, 18, GILT)
    for x in range(4, w, 12):
        im.diamond(x + 2, 9, 3, GILT)
    im.rect(0, 18, w, 22, shade(FAIENCE, 0.6))


def plinth(im, w):
    im.rect(0, 440, w, 512, GRANITE)                                          # black granite at the foot
    im.rect(0, 440, w, 442, shade(GRANITE, 2.2))
    rnd = random.Random(2977 + w)
    for _ in range(w // 4):
        x, y = rnd.randrange(w), rnd.randrange(444, 510)
        im.rect(x, y, x + rnd.randint(1, 5), y + 1, shade(GRANITE, 1.8))


def glazed_doors(im, x0, y0, w, h):
    """A pair of shut glazed doors (look 1's street doors, AJYST1: dark wood, gilt fans in the glass), w by h."""
    wood = (70, 40, 26)
    im.rect(x0, y0, x0 + w, y0 + h, shade(wood, 0.6))
    for k in range(2):
        lx = x0 + 2 + k * (w // 2)
        lw = w // 2 - 3
        im.rect(lx, y0 + 2, lx + lw, y0 + h, wood)
        im.rect(lx + 3, y0 + 6, lx + lw - 3, y0 + h * 6 // 10, (18, 22, 44))  # the glass, the night inside
        cx = lx + lw // 2
        for t in range(0, 7):                                                 # the gilt fan
            for s in range(-3, 4):
                im.set(cx + s * t // 3, y0 + h * 6 // 10 - 2 - t * 3, GILT)
        im.frame(lx + 3, y0 + h * 6 // 10 + 4, lx + lw - 3, y0 + h - 4, shade(wood, 0.6), 1)
        im.rect(cx - 1 + (lw // 2 - 3) * (1 if k == 0 else -1), y0 + h // 2, cx + 1 + (lw // 2 - 3) * (1 if k == 0 else -1),
                y0 + h // 2 + 10, GILT)                                       # the handles


def ph_name():
    """256 by 512: the middle of the front. Rows 344..376 are behind the canopy (136..168 over the ground)."""
    im = faience(256, 512, 2978)
    band(im, 256)
    im.rect(40, 30, 216, 334, shade(FAIENCE, 1.04))                           # the raised centre, its edges
    im.rect(40, 30, 42, 334, shade(FAIENCE, 0.7))
    im.rect(214, 30, 216, 334, shade(FAIENCE, 0.6))
    for k, x in enumerate((70, 116, 162)):                                    # the stair's three tall windows
        im.rect(x - 2, 56, x + 26, 236, shade(FAIENCE, 0.65))
        im.rect(x, 58, x + 24, 234, (24, 26, 38))
        for y in range(62, 234, 16):
            im.rect(x, y, x + 24, y + 1, (60, 58, 50))
        im.rect(x + 11, 58, x + 13, 234, (60, 58, 50))
        im.rect(x - 4, 236, x + 28, 240, shade(FAIENCE, 0.8))
    for x in (60, 106, 152, 198):                                             # the fins between them, to the top
        im.rect(x, 24, x + 4, 334, shade(FAIENCE, 1.1))
        im.rect(x + 4, 24, x + 5, 334, shade(FAIENCE, 0.65))
    # the name: THE over PALACE, red with a gilt shadow, on the faience over the canopy
    im.rect(44, 252, 212, 330, shade(FAIENCE, 0.96))
    for dx, dy, c in ((2, 2, shade(GILT, 0.8)), (0, 0, RED)):
        centred(im, "THE", 258 + dy, c, 2, x0=dx)
        centred(im, "PALACE", 278 + dy, c, 6, x0=dx)
    im.rect(0, 334, 256, 344, shade(FAIENCE, 0.55))                           # the canopy's shadow
    plinth(im, 256)
    glazed_doors(im, 2, 382, 60, 122)
    glazed_doors(im, 194, 382, 60, 122)
    im.rect(64, 376, 192, 512, (40, 30, 24))                                  # (the doorway: open, never seen)
    return im


def canopy_edge():
    im = Img(64, 32, RED)
    im.rect(0, 0, 64, 3, GILT)
    im.rect(0, 29, 64, 32, GILT)
    im.rect(0, 3, 64, 4, shade(GILT, 0.5))
    for x in range(4, 64, 8):                                                 # the bulbs, lit
        im.disc(x + 0.5, 16, 2.5, (255, 236, 170))
        im.set(x, 15, (255, 255, 230))
    im.noise(3, 2979)
    return im


def exit_doors():
    paint = (96, 30, 32)
    im = Img(64, 128, shade(paint, 0.5))
    for lx in (2, 33):
        im.rect(lx, 2, lx + 29, 128, paint)
        im.frame(lx + 3, 8, lx + 26, 58, shade(paint, 0.7), 1)
        im.frame(lx + 3, 76, lx + 26, 124, shade(paint, 0.7), 1)
        im.rect(lx + 1, 64, lx + 28, 68, (170, 170, 168))                     # the push bar
        im.rect(lx + 1, 64, lx + 28, 65, (220, 220, 216))
    im.rect(31, 2, 33, 128, (30, 14, 14))
    im.noise(3, 2980)
    return im


IVORY = (232, 224, 200)


# --- the market ---------------------------------------------------------------------------------------------------
M_BRICK = (130, 58, 44)
M_STONE = (198, 186, 160)


def market_front():
    """672 by 512, the gateways' middles 208 and 464 (144..272 and 400..528 from the left), their tops at row 312."""
    W = 672
    im = brick(W, 512, M_BRICK, (80, 44, 36), 2983)
    im.noise(5, 2984)
    soot(im, 0, 60, 0.75, 1.0)
    # the parapet's coping, and the pediment: a stone gable over the middle, its frieze with the name
    im.rect(0, 0, W, 8, M_STONE)
    im.rect(0, 8, W, 10, shade(M_STONE, 0.5))
    apex, base_y, x1, x2 = 26, 168, 96, W - 96
    for y in range(apex, base_y):
        t = (y - apex) / (base_y - apex)
        half = int((x2 - x1) / 2 * t)
        cx = W // 2
        im.rect(cx - half, y, cx + half, y + 1, shade(M_STONE, 0.96))                 # the tympanum
        for x in (cx - half, cx + half - 10):                                         # the raking cornices
            im.rect(max(0, x), y, x + 10, y + 1, shade(M_STONE, 1.08))
        im.rect(cx - half, y, cx - half + 2, y + 1, shade(M_STONE, 0.6))
    im.rect(x1 - 8, base_y, x2 + 8, base_y + 10, shade(M_STONE, 1.06))               # the horizontal cornice
    im.rect(x1 - 8, base_y + 10, x2 + 8, base_y + 12, shade(M_STONE, 0.5))
    im.disc(W // 2, 112, 26, shade(M_STONE, 0.75))                                   # the oculus: a round window
    im.disc(W // 2, 112, 21, GLASS)
    im.rect(W // 2 - 21, 111, W // 2 + 21, 113, (70, 72, 70))                         # its glazing bars, a ring
    im.rect(W // 2 - 1, 91, W // 2 + 1, 133, (70, 72, 70))
    for k in range(0, 360, 4):
        import math
        a = math.radians(k)
        im.set(int(W // 2 + 10 * math.cos(a)), int(112 + 10 * math.sin(a)), (70, 72, 70))
    im.rect(x1 + 40, base_y + 14, x2 - 40, base_y + 40, M_STONE)                     # the frieze, the name
    im.rect(x1 + 40, base_y + 38, x2 - 40, base_y + 40, shade(M_STONE, 0.5))
    centred(im, "MARKET HALL", base_y + 17, (70, 40, 30), 3)
    # the pilasters: at the ends and between the bays
    for x in (0, 112, 284, 372, 544, W - 16):
        top = 168 if x in (0, W - 16) else 212
        im.rect(x, top, x + 16, 504, shade(M_STONE, 0.92))
        im.rect(x + 14, top, x + 16, 504, shade(M_STONE, 0.6))
        for y in range(top + 16, 504, 24):
            im.rect(x, y, x + 16, y + 1, shade(M_STONE, 0.7))
    # the gateways: their arches over the openings (rows 312..504 open), a fanlight in each, keystone, voussoirs
    for cx in (208, 464):
        arch(im, cx, 236, 76, 312, shade(M_STONE, 1.0))                              # the ring of voussoirs
        arch(im, cx, 248, 64, 312, (26, 28, 30))                                      # the fanlight's dark
        for k in range(-4, 5):
            for t in range(0, 64):
                x = cx + int(k * 15 * t / 64)
                y = 312 - t
                if (x - cx) ** 2 + (y - 312) ** 2 <= 62 * 62:
                    im.set(x, y, (70, 76, 72))
        for a in range(0, 181, 15):                                                   # the voussoirs' joints
            import math
            r = math.radians(a)
            for d in range(64, 77):
                im.set(int(cx + d * math.cos(r)), int(312 - d * math.sin(r)), shade(M_STONE, 0.6))
        im.rect(cx - 7, 232, cx + 7, 252, shade(M_STONE, 1.12))                      # the keystone
        im.rect(cx - 64, 308, cx + 64, 312, shade(M_STONE, 0.7))                     # the transom over the opening
    # the windows: one each side, one in the middle, tall and round-headed, iron glazing bars
    for cx in (56, 336, 616):
        arch(im, cx, 222, 30, 432, shade(M_STONE, 1.0))
        arch(im, cx, 228, 24, 426, GLASS)
        for y in range(250, 426, 18):
            im.rect(cx - 24, y, cx + 24, y + 1, (70, 72, 70))
        for x in (cx - 8, cx + 8):
            im.rect(x, 234, x + 1, 426, (70, 72, 70))
        im.rect(cx - 30, 426, cx + 30, 434, M_STONE)                                 # the sill
        im.rect(cx - 30, 434, cx + 30, 436, shade(M_STONE, 0.45))
    im.rect(0, 464, W, 512, shade(M_STONE, 0.8))                                     # the plinth
    im.rect(0, 464, W, 467, shade(M_STONE, 1.05))
    for x in range(0, W, 48):
        im.rect(x, 467, x + 1, 512, shade(M_STONE, 0.6))
    return im


def market_wall():
    """64 by 256 (laid from the glass at 264 down to the floor at 8)."""
    im = brick(64, 256, (150, 74, 56), (96, 62, 52), 2985)
    im.noise(4, 2986)
    im.rect(0, 0, 64, 10, (52, 70, 60))                                       # the wall plate under the roof
    im.rect(0, 10, 64, 12, (30, 40, 36))
    im.rect(26, 12, 38, 40, (46, 74, 58))                                     # the roof truss's bracket
    for k in range(16):
        im.rect(26 - k, 12 + k, 27 - k, 13 + k, (46, 74, 58))
        im.rect(37 + k, 12 + k, 38 + k, 13 + k, (46, 74, 58))
    im.rect(0, 146, 64, 152, (40, 92, 70))                                    # the green band
    im.rect(0, 146, 64, 147, (90, 150, 120))
    im.rect(0, 152, 64, 256, TILE)                                            # glazed white tiles to 104
    for y in range(152, 256, 8):
        im.rect(0, y, 64, y + 1, (186, 190, 184))
        for x in range(0 if (y // 8) % 2 else 8, 64, 16):
            im.rect(x, y, x + 1, y + 8, (186, 190, 184))
    im.rect(0, 246, 64, 256, (40, 92, 70))                                    # the skirting
    soot(im, 220, 246, 1.0, 0.86)
    return im


def column():
    im = Img(16, 256, IRON_GREEN)
    for x in range(16):
        f = 0.55 + 0.95 * max(0.0, 1 - abs(x - 5) / 9)
        im.rect(x, 0, x + 1, 256, shade(IRON_GREEN, f))
    for y0, h in ((0, 16), (236, 20)):                                        # the capital, the base
        im.rect(0, y0, 16, y0 + h, shade(IRON_GREEN, 0.85))
        for y in (y0 + 3, y0 + h - 4):
            im.rect(0, y, 16, y + 2, shade(IRON_GREEN, 1.4))
    for y in (96, 160):                                                       # the shaft's rings
        im.rect(0, y, 16, y + 3, shade(IRON_GREEN, 1.2))
    im.noise(3, 2987)
    return im


def aid_plate(wall):
    im = copy(wall, 0, 136)
    im.rect(0, 120, 64, 136, (96, 98, 104))                                   # the roll shutter's box
    im.rect(0, 120, 64, 121, (140, 142, 150))
    im.rect(0, 135, 64, 136, (50, 52, 56))
    im.rect(4, 96, 60, 118, (236, 232, 222))                                  # the plate
    im.frame(4, 96, 60, 118, (176, 30, 26))
    im.rect(8, 105, 20, 109, (176, 30, 26))                                   # a red cross
    im.rect(12, 101, 16, 113, (176, 30, 26))
    text(im, "FIRST", 26, 100, (176, 30, 26), 1)
    text(im, "AID", 32, 108, (176, 30, 26), 1)
    return im


def tarp(c, seed, top):
    """A stall's tarpaulin: stripes of c and buff, folds; the side (64 by 40) hangs with a rope at its foot."""
    buff = (196, 184, 150)
    if top:
        im = Img(64, 64, buff)
        for x in range(0, 64, 16):
            im.rect(x, 0, x + 8, 64, c)
        for y in (0, 32):                                                     # the sags between its bearers
            soot(im, y, y + 8, 0.78, 1.0)
            soot(im, y + 24, y + 32, 1.0, 0.9)
        im.noise(5, seed)
        return im
    im = Img(64, 40, buff)
    for x in range(0, 64, 16):
        im.rect(x, 0, x + 8, 40, c)
    for x in range(0, 64, 21):                                                # its folds
        im.rect(x, 0, x + 2, 40, shade(c, 0.6))
    im.rect(0, 0, 64, 4, shade(c, 0.7))                                       # the edge over the stall's board
    im.rect(0, 32, 64, 34, (150, 130, 90))                                    # the rope
    for x in range(6, 64, 20):
        im.rect(x, 34, x + 2, 40, (120, 104, 70))
    soot(im, 20, 40, 1.0, 0.7)
    im.noise(5, seed + 1)
    return im


PANEL = (218, 222, 220)


def panels(w, h, seed, frost=False):
    im = Img(w, h, PANEL)
    for x in range(0, w, 32):
        im.rect(x, 0, x + 1, h, shade(PANEL, 0.7))
        im.rect(x + 1, 0, x + 2, h, shade(PANEL, 1.08))
    for y in range(4, h, 40):
        for x in range(6, w, 16):
            im.set(x, y, (150, 152, 150))
    if frost:
        rnd = random.Random(seed)
        for _ in range(w * h // 30):
            im.set(rnd.randrange(w), rnd.randrange(h), (240, 246, 250))
    im.noise(3, seed)
    return im


def cold_outside(wall, door):
    """The hall's wall (rows 0..120: AJ29MW) over the cold store's box (rows 120..256, 136 high)."""
    im = copy(wall)
    box = panels(64, 136, 2988)
    paste(im, box, 0, 120)
    im.rect(0, 118, 64, 124, (170, 174, 172))                                 # its top's cover strip
    im.rect(0, 123, 64, 124, (110, 112, 110))
    if door:
        steel = (150, 156, 160)
        im.rect(2, 148, 62, 256, shade(steel, 0.6))
        im.rect(4, 150, 60, 256, steel)                                       # the door, its gasket and hinges
        for y in (160, 236):
            im.rect(54, y, 62, y + 10, (90, 94, 96))
        im.rect(8, 196, 26, 202, (60, 62, 64))                                # the lever, down
        im.rect(8, 196, 10, 214, (60, 62, 64))
        im.disc(24, 199, 4, (70, 72, 74))
        for y in range(152, 256, 12):
            im.rect(4, y, 60, y + 1, shade(steel, 0.92))
        im.rect(4, 128, 60, 142, (236, 238, 236))                             # the stencil over it
        centred(im, "COLD", 130, (40, 80, 150), 1)
        centred(im, "STORE", 136, (40, 80, 150), 1)
    return im


# --- the cold store (stage 2: the second stray place) ---------------------------------------------------------------
ICE = (196, 222, 232)


def frost(im, seed, n, x1=0, y1=0, x2=None, y2=None, heavy=False):
    """Rime: pale specks, thicker toward the edges of the box x1..x2, y1..y2 (heavy: a crust)."""
    x2 = im.w if x2 is None else x2
    y2 = im.h if y2 is None else y2
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(x1, x2), rnd.randrange(y1, y2)
        edge = min(x - x1, x2 - 1 - x, y - y1, y2 - 1 - y)
        if rnd.random() < (0.9 if edge < 4 else 0.55 if edge < 10 else 0.25 if heavy else 0.1):
            im.set(x, y, (236, 244, 250) if rnd.random() < 0.7 else (250, 252, 255))


def cold_tiles():
    """Its walls inside, 64 by 128: white glazed tiles 16 square to the ceiling, grey joints, rime along the joints
    and thick at the foot."""
    im = Img(64, 128, TILE)
    rnd = random.Random(2990)
    for y in range(0, 128, 16):
        for x in range(0, 64, 16):
            im.rect(x + 1, y + 1, x + 16, y + 16, shade(TILE, rnd.choice((0.97, 1.0, 1.02))))
            im.rect(x + 2, y + 2, x + 6, y + 3, (246, 248, 246))                 # the glaze's highlight
        im.rect(0, y, 64, y + 1, (150, 154, 152))
    for x in range(0, 64, 16):
        im.rect(x, 0, x + 1, 128, (150, 154, 152))
    im.rect(0, 120, 64, 128, (168, 172, 170))                                     # a grey cove tile at the floor
    frost(im, 2991, 900)
    frost(im, 2992, 500, 0, 104, 64, 128, heavy=True)
    im.noise(3, 2993)
    return im


def cold_door_inside():
    """The steel door from inside, 64 by 128 (its face 4..60 by 22..128): rimed thick at its edges and its foot, the
    gasket white with frost, the inside release (a red mushroom knob)."""
    im = cold_tiles()
    steel = (150, 156, 160)
    im.rect(2, 20, 62, 128, shade(steel, 0.6))
    im.rect(4, 22, 60, 128, steel)
    for y in range(26, 128, 12):
        im.rect(4, y, 60, y + 1, shade(steel, 0.9))
    im.rect(40, 70, 56, 76, (60, 62, 64))
    im.disc(48, 73, 5, (190, 40, 30))
    im.disc(47, 72, 2, (230, 90, 80))
    frost(im, 2994, 1600, 2, 20, 62, 128, heavy=True)
    frost(im, 2995, 600, 2, 100, 62, 128, heavy=True)
    im.rect(4, 22, 60, 24, (232, 240, 246))                                       # the gasket's rime along its head
    return im


def cold_floor(drain):
    """Its floor, 64 by 64: grey quarry tiles 16 square, wet; with `drain`, a round iron grate in the middle and the
    floor falling to it (darker toward it)."""
    import math
    base = (150, 150, 146)
    im = Img(64, 64, base)
    rnd = random.Random(2996 + drain)
    for y in range(0, 64, 16):
        for x in range(0, 64, 16):
            im.rect(x + 1, y + 1, x + 16, y + 16, shade(base, rnd.choice((0.92, 0.97, 1.0, 1.04))))
    for k in range(0, 64, 16):
        im.rect(0, k, 64, k + 1, (96, 96, 94))
        im.rect(k, 0, k + 1, 64, (96, 96, 94))
    if drain:
        for y in range(64):
            for x in range(64):
                r = math.hypot(x - 31.5, y - 31.5)
                if r < 30:
                    p = im.px[y * 64 + x]
                    im.px[y * 64 + x] = list(shade(p[:3], 0.72 + 0.28 * r / 30)) + [p[3]]
        im.disc(32, 32, 10, (52, 54, 54))
        im.disc(32, 32, 8, (30, 30, 30))
        for x in range(24, 41, 3):
            im.rect(x, 24, x + 1, 41, (78, 80, 80))
    im.noise(4, 2998 + drain)
    return im


def ice(top):
    """Blocks of ice 32 square (a side 64 by 64: four blocks, its seams; `top`: the flat, cloudy in the middle)."""
    import math
    im = Img(64, 64, ICE)
    rnd = random.Random(3000 + top)
    for by in (0, 32):
        for bx in (0, 32):
            for y in range(32):
                for x in range(32):
                    r = math.hypot(x - 15.5, y - 15.5) / 16
                    c = shade(ICE, 1.08 - 0.16 * max(0, 1 - r))                 # cloudy, white at the core
                    if r < 0.5:
                        c = tuple(min(255, v + 18) for v in c)
                    im.set(bx + x, by + y, c)
            for _ in range(5):                                                    # cracks
                x, y = rnd.randrange(4, 28), rnd.randrange(4, 28)
                for i in range(rnd.randrange(4, 10)):
                    im.set(bx + x + i, by + y + i // 2, (232, 244, 250))
            im.rect(bx, by, bx + 32, by + 1, (150, 178, 192))
            im.rect(bx, by, bx + 1, by + 32, (150, 178, 192))
            im.rect(bx + 1, by + 1, bx + 32, by + 2, (240, 248, 252))
    im.noise(3, 3002 + top)
    return im


def crate():
    """Slatted crates 32 square (64 by 64: four of them): pale deal boards, a frame, a stencilled mark."""
    deal = (176, 140, 92)
    im = Img(64, 64, deal)
    rnd = random.Random(3004)
    for by in (0, 32):
        for bx in (0, 32):
            for y in range(by + 3, by + 29, 6):
                im.rect(bx + 3, y, bx + 29, y + 5, shade(deal, rnd.choice((0.9, 0.96, 1.02))))
                im.rect(bx + 3, y + 5, bx + 29, y + 6, (70, 52, 34))
            im.frame(bx, by, bx + 32, by + 32, shade(deal, 0.7), 3)
            im.rect(bx + 9, by + 12, bx + 23, by + 14, (40, 40, 44))              # a stencilled bar
    im.noise(5, 3005)
    return im


def hooks():
    """The rail's hangers and hooks, 64 by 48, masked (a middle texture laid from the ceiling): a rod from the ceiling
    to the rail every 64 (the rail itself is a 3D floor at 18..24 down), and under the rail two S-hooks on their
    trolleys."""
    steel = (126, 132, 136)
    im = Img(64, 48, (0, 0, 0, 0))
    im.rect(31, 0, 33, 18, shade(steel, 0.8))
    im.rect(28, 0, 36, 2, shade(steel, 0.7))                                     # its plate on the ceiling
    for x in (14, 48):
        im.rect(x - 3, 24, x + 4, 28, shade(steel, 0.7))                         # the trolley under the rail
        im.rect(x, 28, x + 1, 34, steel)
        for y in range(34, 46):                                                  # the hook: down, round, up
            im.set(x + (0 if y < 40 else 1 if y < 43 else 3), y, steel)
        im.rect(x + 1, 44, x + 4, 46, steel)
        im.rect(x + 4, 39, x + 5, 45, steel)
        im.set(x + 5, 38, shade(steel, 1.2))
    return im


# --- the viaduct ---------------------------------------------------------------------------------------------------
def viaduct_courses(im, w):
    """Coping (rows 0..8), the parapet (8..32), a stone string course (32..42): the same on the face and the slab."""
    im.rect(0, 0, w, 7, shade(M_STONE, 0.86))
    im.rect(0, 7, w, 9, shade(M_STONE, 0.45))
    im.rect(0, 32, w, 40, shade(M_STONE, 0.82))
    im.rect(0, 32, w, 33, shade(M_STONE, 1.05))
    im.rect(0, 40, w, 42, shade(M_STONE, 0.4))


def viaduct_face():
    im = brick(64, 384, BLUE_BRICK, (36, 36, 44), 2989, var=(0.8, 0.92, 1.0, 1.1))
    im.noise(5, 2990)
    viaduct_courses(im, 64)
    rnd = random.Random(2999)
    for y in range(42, 384, 8):                                               # a little red among the blue
        if rnd.random() < 0.25:
            x = rnd.randrange(0, 4) * 16 + (8 if (y // 8) % 2 else 0)
            im.rect(x % 64 + 1, y + 1, x % 64 + 16, y + 8, shade((110, 60, 52), rnd.uniform(0.7, 0.95)))
    soot(im, 300, 384, 1.0, 0.7)
    return im


def viaduct_slab():
    im = brick(192, 128, BLUE_BRICK, (36, 36, 44), 2991, var=(0.8, 0.92, 1.0, 1.1))
    im.noise(5, 2992)
    viaduct_courses(im, 192)
    im.rect(0, 104, 192, 128, shade(M_STONE, 0.7))                            # the arch's ring: voussoirs at its foot
    for x in range(0, 192, 12):
        im.rect(x, 104, x + 1, 128, shade(M_STONE, 0.4))
    im.rect(90, 98, 102, 128, shade(M_STONE, 0.95))                           # the keystone
    im.rect(0, 104, 192, 105, shade(M_STONE, 1.0))
    return im


def vault_wall():
    im = brick(64, 384, BLUE_BRICK, (30, 30, 36), 2993, var=(0.7, 0.8, 0.9))
    soot(im, 0, 384, 0.55, 0.8)
    rnd = random.Random(2994)
    for _ in range(4):                                                        # damp streaks
        x = rnd.randrange(64)
        for y in range(rnd.randrange(100, 250), 384):
            im.set(x, y, (40, 50, 46))
            im.set(x + 1, y, (34, 42, 40))
    im.noise(3, 2995)
    return im


def viaduct_gates():
    """192 by 256 (from the slab's foot at 256 down to the street): the arch springs at row 96 from the sides; over
    the curve brick and the voussoirs' ring; under it iron bars, rails and spikes; the rest clear."""
    im = Img(192, 256, (0, 0, 0, 0))
    brickwork = brick(192, 256, BLUE_BRICK, (36, 36, 44), 2996, var=(0.8, 0.92, 1.0, 1.1))
    import math
    r, cy = 96, 96                                                            # the arch: radius 96, centre at row 96
    for y in range(256):
        for x in range(192):
            d = math.hypot(x + 0.5 - 96, y + 0.5 - cy) if y < cy else abs(x + 0.5 - 96)
            if d >= r:                                                        # the spandrels
                im.set(x, y, brickwork.px[y * 192 + x])
            elif d >= r - 12 and y < cy + 4:                                  # the ring of voussoirs
                a = math.degrees(math.atan2(cy - y, x + 0.5 - 96))
                c = shade(M_STONE, 0.72 if int(a) % 15 < 2 else 0.86)
                im.set(x, y, c)
    for x in range(4, 192, 10):                                               # the bars, round, with spikes
        top = cy - int((r - 12) ** 2 - (x + 1 - 96) ** 2 > 0 and ((r - 12) ** 2 - (x + 1 - 96) ** 2) ** 0.5) + 6
        top = max(top, 4)
        for d in range(3):
            im.rect(x + d, top, x + d + 1, 256, shade(IRON, (1.1, 1.8, 0.8)[d]))
        im.tri(x + 1, top - 3, 3, shade(IRON, 1.6))
    for y in (112, 200, 246):                                                 # the rails, the lock's box
        im.rect(8, y, 184, y + 5, IRON)
        im.rect(8, y, 184, y + 1, shade(IRON, 2.0))
    im.rect(94, 150, 98, 256, shade(IRON, 0.6))                               # the meeting of the two gates
    im.rect(84, 156, 108, 176, shade(IRON, 1.3))
    im.rect(84, 156, 108, 157, shade(IRON, 2.2))
    im.disc(96, 166, 3, (20, 20, 20))
    return im


def signal(lit):
    """A signal lamp on a post: 24 by 128, standing on the deck (grab at its foot)."""
    im = Img(24, 128, (0, 0, 0, 0))
    for x in range(10, 14):                                                   # the post, iron, a ladder's rungs
        im.rect(x, 30, x + 1, 128, shade(IRON, (1.2, 2.2, 1.6, 0.9)[x - 10]))
    for y in range(40, 124, 8):
        im.rect(14, y, 18, y + 1, shade(IRON, 1.8))
    im.rect(16, 36, 18, 124, shade(IRON, 1.4))
    im.rect(4, 4, 20, 30, (22, 22, 24))                                       # the lamp's case, its hood
    im.rect(3, 2, 21, 5, (40, 40, 44))
    im.rect(8, 0, 16, 3, (40, 40, 44))
    lens = (255, 40, 30) if lit else (70, 30, 30)
    im.disc(12, 17, 5.5, (60, 60, 64))
    im.disc(12, 17, 4.5, lens)
    if lit:
        im.disc(12, 17, 2, (255, 200, 180))
    im.rect(6, 30, 18, 33, (40, 40, 44))                                      # its bracket
    return im


def glass_roof():
    """The glazed roof seen from under it, 64 by 64: pale panes of rough glass between iron glazing bars, a purlin."""
    im = Img(64, 64, (176, 188, 196))
    for y in range(64):
        for x in range(64):
            if (x + 2 * y) % 29 < 3:
                im.set(x, y, (196, 206, 212))
    for x in (0, 16, 32, 48):
        im.rect(x, 0, x + 2, 64, (44, 56, 50))
    im.rect(0, 0, 64, 4, (40, 52, 46))
    im.rect(0, 4, 64, 5, (80, 92, 86))
    im.noise(4, 2969)
    return im


# =====================================================================================================================
# Stage 2
# =====================================================================================================================
gfx.DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))
gfx.DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
gfx.DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))
gfx.DIGITS.setdefault(".", ("00000", "00000", "00000", "00000", "00100"))
FILM = "TOMORROW"
BUS_RED, BUS_CREAM = (128, 36, 30), (214, 200, 160)


def notice_board2(foyer):
    """The foyer's notice board, 80 by 160 (its north wall west of the pay box, x 1808..1888, from 208 to 48): a framed
    board on the wall's dado, TONIGHT / TOMORROW / CONTINUOUS PERFORMANCE on its bill in red and black, two small bills
    under it."""
    im = Img(80, 160)
    for y in range(160):
        for x in range(80):
            im.px[y * 80 + x] = list(foyer.px[y * foyer.w + x % foyer.w])
    im.rect(4, 14, 76, 118, (110, 76, 40))                                    # the frame
    im.rect(6, 16, 74, 116, (40, 72, 46))                                     # the baize
    im.rect(8, 19, 72, 80, IVORY)                                             # the bill
    im.frame(8, 19, 72, 80, shade(IVORY, 0.7), 1)
    centred(im, "TONIGHT", 23, (30, 28, 30), 1, x0=8, w=64)
    im.rect(14, 31, 66, 32, (150, 30, 30))
    centred(im, FILM, 36, RED, 1, x0=8, w=64)
    centred(im, FILM, 37, shade(RED, 0.7), 1, x0=8, w=64)                     # (a heavier face for the title)
    im.rect(14, 46, 66, 47, (150, 30, 30))
    centred(im, "CONTINUOUS", 52, (30, 28, 30), 1, x0=8, w=64)
    centred(im, "PERFORMANCE", 60, (30, 28, 30), 1, x0=8, w=64)
    for x in range(20, 60, 3):                                                # a line of small print
        im.rect(x, 70, x + 2, 71, (110, 104, 96))
    im.set(40, 20, (200, 30, 30))                                             # its pins
    im.set(10, 21, (200, 30, 30))
    im.set(70, 21, (200, 30, 30))
    rnd = random.Random(3010)
    for x, y, w, h, c in ((10, 84, 28, 28, (230, 200, 120)), (42, 84, 28, 28, (200, 210, 220))):
        im.rect(x, y, x + w, y + h, c)
        for ly in range(y + 5, y + h - 2, 3):
            im.rect(x + 2, ly, x + 2 + rnd.randint(w // 2, w - 4), ly + 1, shade(c, 0.45))
        im.rect(x + 2, y + 2, x + w - 2, y + 4, shade(c, 0.5))
        im.set(x + w // 2, y + 1, (200, 30, 30))
    return im


def film_bill():
    """The bill of TOMORROW, 48 by 72: the title in red over a picture of a bus stop at night, the old bus side on, its
    door lit and figures before it (dark, with eyes: brown ones, two grey ones with guns), a line of small print."""
    im = Img(48, 72, IVORY)
    im.frame(0, 0, 48, 72, shade(IVORY, 0.72), 1)
    centred(im, FILM, 3, RED, 1, w=48)
    centred(im, FILM, 4, shade(RED, 0.72), 1, w=48)
    pic = (3, 12, 45, 58)                                                     # the picture: the square at night
    im.rect(pic[0], pic[1], pic[2], pic[3], (16, 18, 34))
    im.rect(pic[0], 44, pic[2], pic[3], (44, 42, 46))                         # the ground
    im.rect(5, 22, 43, 44, BUS_RED)                                           # the bus side on
    im.rect(5, 22, 43, 24, shade(BUS_RED, 1.3))
    im.rect(5, 32, 43, 34, BUS_CREAM)
    for x in range(7, 41, 6):                                                 # its windows, dark
        im.rect(x, 25, x + 4, 31, (30, 30, 44))
    im.rect(23, 34, 29, 44, (255, 230, 150))                                  # door 4, lit
    im.rect(24, 35, 28, 44, (255, 246, 200))
    for k, (x, c) in enumerate(((9, (120, 72, 48)), (15, (120, 72, 48)), (33, (110, 112, 100)), (39, (120, 72, 48)),
                                (20, (110, 112, 100)), (31, (120, 72, 48)))):
        y = 46 + (k % 2) * 4                                                  # the company before the door, dark
        im.rect(x, y - 6, x + 3, y + 1, shade(c, 0.6))
        im.rect(x, y - 7, x + 3, y - 5, shade(c, 0.8))
        im.set(x, y - 6, (255, 90, 40))                                       # their eyes
        im.set(x + 2, y - 6, (255, 90, 40))
    im.frame(pic[0], pic[1], pic[2], pic[3], (30, 28, 30), 1)
    for x in range(6, 42, 3):                                                 # small print, two lines
        im.rect(x, 61, x + 2, 62, (100, 94, 86))
        if x < 34:
            im.rect(x + 4, 65, x + 6, 66, (100, 94, 86))
    im.noise(3, 3011)
    return im


# The foyer's stair to the box (tools/map_secondfix_town.py STAIR; MAP29, MAP30 at every time): its side and the
# landing's end as one piece of joinery (2026-12-16, Vadim: "this side of stairs doesn't look good": until then each
# step's side wore the counter's side AJYCS<n>, 40 high, hung from the step's own top, so its bands and panels stood at
# another height on every step). The pictures hang from the foyer's ceiling (208: the lines are lower-unpegged for the
# rail, and a lower given lays from there), so each row is one height in the world on every step: row r is 208 - r.
# Seen: rows 64..160 (the landing's 144 down to the foyer's floor 48). Bands level through all the steps: a rail at
# every step's height (144, 120, 96, 72), a panel between two rails in each bay (32 along the side: each step one bay,
# the landing two; 40 across the landing's end: two), under 72 a plain board on a marble plinth (the low step's whole
# side). Each step's nosing only at its own top, over its own bay. The bill of TOMORROW pinned on the landing's side.
STAIR_TOPS = ((0, 64, 144), (64, 96, 120), (96, 128, 96), (128, 160, 72))     # (columns, its top) along the side
STAIR_LEVELS = (144, 120, 96, 72)
STAIR_HUNG, STAIR_FLOOR = 208, 48


def stair_joinery(n, w, bays, tops):
    """A face of the stair, w by 160, in the cinema's look n (1 MAP29's Palace, 3 MAP31's: MAP30 NOW and AFTER): bays
    [(x0, x1)] across, tops [(x0, x1, z)] its top over each stretch (a nosing there)."""
    import gfx_cinema as C
    c = {1: C.WALNUT, 3: (112, 76, 48)}[n]
    nose = {1: C.BRASS, 3: shade(c, 0.5)}[n]
    row = lambda z: STAIR_HUNG - z
    im = Img(w, 160, c)
    im.noise(5, 3020 + n)
    for z in STAIR_LEVELS:                                          # the rails, level through every bay
        r = row(z)
        im.rect(0, r, w, r + 5, shade(c, 1.14))
        im.rect(0, r + 5, w, r + 6, shade(c, 0.62))
    for x0, x1 in bays:                                             # the stiles, and a panel in each bay over 72
        for x in (x0, x1 - 3):
            im.rect(x, row(144), x + 3, row(72), shade(c, 1.06))
        for z in STAIR_LEVELS[:-1]:
            y0, y1 = row(z) + 8, row(z - 24) - 3
            im.frame(x0 + 6, y0, x1 - 6, y1, shade(c, 0.6), 2)
            im.rect(x0 + 8, y0 + 2, x1 - 8, y0 + 3, shade(c, 1.18))  # the field's upper edge catches the light
    im.rect(0, row(72) + 6, w, row(STAIR_FLOOR) - 6, shade(c, 0.96))  # the board under the lowest rail
    im.rect(0, row(STAIR_FLOOR) - 6, w, row(STAIR_FLOOR) - 5, shade(c, 0.6))
    im.rect(0, row(STAIR_FLOOR) - 5, w, 160, shade(C.MARBLE, 1.0))    # the plinth
    im.noise(3, 3024 + n)
    for x0, x1, z in tops:                                          # each step's nosing, at its own top only
        r = row(z)
        im.rect(x0, r, x1, r + 3, nose)
        im.rect(x0, r + 3, x1, r + 4, shade(c, 0.55))
    for x0, x1, z in tops:                                          # nothing over the top: the wood above it unseen
        im.rect(x0, 0, x1, row(z), c)
    return im


def stair_side(n):
    """The stair's whole side along the foyer, 160 by 160 (the landing's 64, the three steps' 32 each, south to north
    as seen from the foyer): columns 0..64 the landing's (AJ29BL, with the bill), 64..160 the steps' (AJYSD<n>)."""
    return stair_joinery(n, 160, [(x, x + 32) for x in range(0, 160, 32)], STAIR_TOPS)


def stair_end(n):
    """AJYSE<n>: the landing's end, 80 by 160, facing the foyer's south part (two bays of 40), its nosing at 144."""
    return stair_joinery(n, 80, [(0, 40), (40, 80)], [(0, 80, 144)])


def crop(im, x0, x1):
    out = Img(x1 - x0, im.h)
    for y in range(im.h):
        for x in range(x0, x1):
            out.px[y * out.w + x - x0] = list(im.px[y * im.w + x])
    return out


def stair_bill():
    """The stair's landing seen from the street door (AJ29BL): its side, the first 64 of stair_side(1), with the bill of
    TOMORROW pinned on it, whole on that one face (rows 74..146: 134 down to 62 over the floor)."""
    im = crop(stair_side(1), 0, 64)
    paste(im, film_bill(), 8, 74)
    for x, y in ((9, 75), (54, 75)):
        im.set(x, y, (200, 30, 30))
    return im


def glare(flat):
    """The beam's glare seen in a port from the auditorium (64 by 64; the flat the same): a warm white, brightest in
    the middle, a lens's faint rings."""
    import math
    im = Img(64, 64, (255, 240, 200))
    for y in range(64):
        for x in range(64):
            r = math.hypot(x - 31.5, y - 31.5) / 45
            c = tuple(int(255 - (255 - v) * min(1, r)) for v in (236, 206, 150))
            if not flat and 0.42 < r < 0.46:
                c = shade(c, 0.94)
            im.set(x, y, c)
    return im


def projector_mech():
    """The projector's mechanism, a side 64 by 56 (its body 32 across; the lens's side): dark green-grey enamel, the
    gate's door with its rivets, the drive's housing, a step at its foot where it stands on the pedestal."""
    body = (54, 62, 58)
    im = Img(64, 56, body)
    im.rect(0, 0, 64, 2, shade(body, 1.5))
    im.rect(4, 8, 28, 36, shade(body, 1.15))                                  # the gate's door
    im.frame(4, 8, 28, 36, shade(body, 0.6), 1)
    for x, y in ((6, 10), (25, 10), (6, 33), (25, 33)):
        im.set(x, y, (180, 180, 170))
    im.rect(14, 18, 18, 26, (30, 32, 30))                                     # its latch
    im.disc(46, 20, 8, shade(body, 0.8))                                      # the drive's housing
    im.disc(46, 20, 6, shade(body, 1.2))
    im.disc(46, 20, 2, (150, 150, 140))
    im.rect(0, 40, 64, 56, (36, 36, 38))                                      # the pedestal under it
    im.rect(0, 40, 64, 41, (80, 80, 82))
    im.rect(0, 52, 64, 56, (26, 26, 28))
    im.noise(3, 3012)
    return im


def projector_lamp():
    """The lamp house, a side 64 by 80 (its body 24 across, 80 high): black iron, louvres, the arc's little red window,
    the chimney's foot at the top, the same pedestal."""
    iron = (40, 42, 44)
    im = Img(64, 80, iron)
    im.rect(0, 0, 64, 6, shade(iron, 0.7))                                    # the chimney's collar
    for y in range(10, 40, 4):                                                # the louvres
        im.rect(6, y, 58, y + 2, shade(iron, 1.5))
        im.rect(6, y + 2, 58, y + 3, shade(iron, 0.6))
    im.rect(24, 44, 40, 54, (30, 20, 18))                                     # the arc's peep window
    im.rect(26, 46, 38, 52, (200, 60, 30))
    im.rect(0, 64, 64, 80, (36, 36, 38))                                      # the pedestal
    im.rect(0, 64, 64, 65, (80, 80, 82))
    im.noise(3, 3013)
    return im


def projector_plain():
    """The far side, 64 by 56: plain enamel with the mechanism's inspection door and its handle, the pedestal."""
    body = (54, 62, 58)
    im = Img(64, 56, body)
    im.rect(0, 0, 64, 2, shade(body, 1.5))
    im.rect(10, 8, 54, 36, shade(body, 0.92))
    im.frame(10, 8, 54, 36, shade(body, 0.55), 1)
    im.rect(46, 18, 50, 26, (150, 150, 140))                                  # its handle
    im.rect(0, 40, 64, 56, (36, 36, 38))
    im.rect(0, 40, 64, 41, (80, 80, 82))
    im.rect(0, 52, 64, 56, (26, 26, 28))
    im.noise(3, 3014)
    return im


def lens_barrel():
    """The lens barrel's side (a 3D floor's side, 64 by 12): black tube, a brass ring at its mouth."""
    im = Img(64, 12, (26, 26, 28))
    im.rect(0, 0, 64, 2, (60, 60, 64))
    im.rect(0, 10, 64, 12, (14, 14, 16))
    for x in range(0, 64, 16):
        im.rect(x, 0, x + 3, 12, (170, 136, 60))                              # (its ring, wherever its end falls)
    return im


def spool_case():
    """A spool case seen face on (a wall sprite 48 across): a round black box, its hub, the film's slot."""
    import math
    im = Img(48, 48, (0, 0, 0, 0))
    for y in range(48):
        for x in range(48):
            r = math.hypot(x - 23.5, y - 23.5)
            if r <= 23:
                im.set(x, y, shade((44, 46, 48), 1.25 - 0.35 * (y / 48) - (0.3 if r > 21 else 0)))
    im.disc(24, 24, 5, (120, 120, 112))
    im.disc(24, 24, 2, (40, 40, 40))
    for a in range(0, 360, 60):                                               # its screws
        im.set(24 + int(16 * math.cos(math.radians(a))), 24 + int(16 * math.sin(math.radians(a))), (150, 150, 140))
    return im


def canopy_soffit(lit):
    """The canopy's underside, 64 by 64: cream panels, a lamp in each (lit by night, out by day)."""
    im = Img(64, 64, shade(FAIENCE, 0.95))
    for k in (0, 32):
        im.rect(k, 0, k + 1, 64, shade(GILT, 0.7))
        im.rect(0, k, 64, k + 1, shade(GILT, 0.7))
    for cx in (16, 48):
        for cy in (16, 48):
            im.disc(cx, cy, 6, GILT)
            if lit:
                im.disc(cx, cy, 5, (255, 244, 200))
                im.disc(cx, cy, 2, (255, 255, 240))
            else:
                im.disc(cx, cy, 5, (176, 170, 150))
    im.noise(2, 3015 + lit)
    return im


def canopy_edge_dark():
    """The fascia by day: the bulbs out."""
    im = Img(64, 32, RED)
    im.rect(0, 0, 64, 3, GILT)
    im.rect(0, 29, 64, 32, GILT)
    im.rect(0, 3, 64, 4, shade(GILT, 0.5))
    for x in range(4, 64, 8):
        im.disc(x + 0.5, 16, 2.5, (150, 140, 120))
    im.noise(3, 2979)
    return im


# --- the back lane's dress ------------------------------------------------------------------------------------------
def lane_door(base, kind):
    """A bay of the houses' backs (64 by 512, the foot at row 512) with a back door (kind "door": a ledged door, its
    step) or a yard gate (kind "gate": boarded, taller, a latch)."""
    im = copy(base)
    paint = (52, 70, 56) if kind == "door" else (94, 70, 46)
    if kind == "door":
        x1, x2, top = 16, 48, 512 - 104
        im.rect(x1 - 3, top - 6, x2 + 3, top, shade(STONE, 0.85))            # the lintel
        im.rect(x1, top, x2, 504, paint)
        for x in range(x1 + 2, x2, 7):
            im.rect(x, top, x + 1, 504, shade(paint, 0.7))
        for y in (top + 14, top + 52, top + 88):
            im.rect(x1, y, x2, y + 4, shade(paint, 1.15))
        im.rect(x2 - 8, top + 50, x2 - 4, top + 54, (150, 140, 110))          # the knob
        im.rect(x1 - 4, 504, x2 + 4, 512, shade(STONE, 0.8))                  # the step
    else:
        x1, x2, top = 4, 60, 512 - 132
        im.rect(x1, top, x2, 512, paint)
        for x in range(x1, x2, 8):
            im.rect(x, top + (3 if (x // 8) % 2 else 0), x + 1, 512, shade(paint, 0.62))
        im.rect(x1, top, x2, top + 2, shade(paint, 0.75))
        for y in (top + 20, top + 100):
            im.rect(x1, y, x2, y + 6, shade(paint, 1.1))
        im.rect(x2 - 14, top + 60, x2 - 4, top + 62, (40, 40, 40))           # the latch
        im.disc(x2 - 6, top + 61, 2, (40, 40, 40))
        soot(im, top, 512, 1.0, 0.75)
    im.noise(3, 3016 + len(kind))
    return im


def whitewash(base, gate):
    """A stretch of yard walls (64 by 512): the houses' backs behind and above them, the yard wall in front to 152
    over the lane, whitewashed (worn to the brick in places), its coping; `gate`: a yard gate in it."""
    im = copy(base)
    soot(im, 0, 360, 0.82, 0.82)                                              # (the backs further off)
    lime = (222, 220, 206)
    top = 512 - 152
    rnd = random.Random(3018 + gate)
    im.rect(0, top, 64, 512, lime)
    for y in range(top + 6, 512, 8):
        for x in range(-8 if (y // 8) % 2 else 0, 64, 16):
            im.rect(max(0, x), y, min(64, x + 1), y + 8, shade(lime, 0.9))
        im.rect(0, y, 64, y + 1, shade(lime, 0.92))
    for _ in range(6):                                                        # worn to the brick
        x, y = rnd.randrange(0, 56), rnd.randrange(top + 20, 500)
        for k in range(rnd.randint(6, 14)):
            im.rect(x + rnd.randint(-2, 2), y + k, x + rnd.randint(4, 9), y + k + 1, shade(BRICK, rnd.uniform(0.8, 1.0)))
    im.rect(0, top - 6, 64, top, shade(STONE, 0.75))                         # the coping
    im.rect(0, top - 6, 64, top - 5, shade(STONE, 1.05))
    soot(im, 470, 512, 1.0, 0.78)                                             # splash at its foot
    if gate:
        paint = (60, 84, 112)
        im.rect(8, top + 14, 56, 512, paint)
        for x in range(8, 56, 8):
            im.rect(x, top + 14, x + 1, 512, shade(paint, 0.6))
        for y in (top + 30, top + 110):
            im.rect(8, y, 56, y + 5, shade(paint, 1.15))
        im.disc(48, top + 72, 2, (40, 40, 40))
    im.noise(3, 3019 + gate)
    return im


def handcart(top):
    """A costermonger's handcart (a body 64 by 28, 28 high): its side, the bed's boards over a big spoked wheel, the
    shafts' ends; `top` the bed from above."""
    wood = (130, 96, 60)
    if top:
        im = Img(64, 64, wood)
        for y in range(0, 64, 8):
            im.rect(0, y, 64, y + 1, shade(wood, 0.6))
        im.noise(5, 3020)
        return im
    im = Img(64, 28, (26, 24, 22))                                             # (the dark under its bed)
    im.rect(0, 0, 64, 6, wood)                                                # the bed's side board
    im.rect(0, 5, 64, 6, shade(wood, 0.6))
    import math
    for y in range(28):
        for x in range(64):
            r = math.hypot(x - 32, y - 16)
            if 10 <= r <= 12:
                im.set(x, y, (40, 34, 28))                                    # the wheel's iron tyre
            elif r < 10 and (abs(x - 32) < 1.2 or abs(y - 16) < 1.2 or abs(abs(x - 32) - abs(y - 16)) < 1.2):
                im.set(x, y, shade(wood, 0.8))                                # its spokes
    im.disc(32, 16, 2, (60, 50, 40))
    for x in (2, 60):                                                         # the legs at its ends
        im.rect(x, 6, x + 2, 28, shade(wood, 0.7))
    return im


# --- the market's stalls ------------------------------------------------------------------------------------------
def bare_stall():
    """A stall stripped for the night, its side 64 by 40: the board's edge, the trestle's legs, empty crates stacked
    under it (the dark between them)."""
    board = (150, 116, 76)
    im = Img(64, 40, (20, 18, 16))
    im.rect(0, 0, 64, 5, board)
    im.rect(0, 4, 64, 5, shade(board, 0.55))
    for x in (3, 57):
        im.rect(x, 5, x + 4, 40, shade(board, 0.8))
    deal = (176, 140, 92)
    for x0, y0 in ((10, 18), (30, 22), (44, 14)):                             # the empty crates under it
        im.rect(x0, y0, x0 + 14 + (x0 == 30) * 2, 40, shade(deal, 0.7))
        for y in range(y0 + 2, 40, 4):
            im.rect(x0 + 1, y, x0 + 13 + (x0 == 30) * 2, y + 1, shade(deal, 0.45))
    im.noise(4, 3021)
    return im


def scales(top):
    """A grocer's scales on the stall (a body 24 by 16, 20 high over the board): brass pan and weights; `top`."""
    brass = (190, 150, 70)
    if top:
        im = Img(64, 64, shade(brass, 0.8))
        import math
        for y in range(64):
            for x in range(64):
                if math.hypot(x % 32 - 15.5, y % 32 - 15.5) < 12:
                    im.set(x, y, shade(brass, 1.1 - 0.02 * math.hypot(x % 32 - 15.5, y % 32 - 15.5)))
        return im
    im = Img(64, 20, (40, 36, 30))
    im.rect(0, 0, 64, 4, brass)                                               # the pan's rim
    im.rect(0, 3, 64, 4, shade(brass, 0.6))
    for x in range(4, 64, 16):                                                # the weights, a dial
        im.rect(x, 8, x + 6, 20, shade(brass, 0.9))
        im.rect(x + 1, 6, x + 5, 8, shade(brass, 0.9))
    im.disc(56, 12, 5, (230, 226, 210))
    im.rect(56, 8, 57, 12, (30, 30, 30))
    return im


def baskets(top):
    """A stack of wicker baskets (a body 24 square, 32 high over the board): woven ribs, their rims; `top`: the top
    basket's inside, empty."""
    wicker = (176, 138, 82)
    im = Img(64, 64 if top else 32, wicker)
    for y in range(im.h):
        for x in range(64):
            if (x + (y // 3) * 2) % 6 < 2:
                im.set(x, y, shade(wicker, 0.75))
    if not top:
        for y in (0, 10, 20):
            im.rect(0, y, 64, y + 2, shade(wicker, 1.15))
            im.rect(0, y + 2, 64, y + 3, shade(wicker, 0.5))
    else:
        im.rect(0, 0, 64, 64, shade(wicker, 0.7))
        for y in range(0, 64, 4):
            im.rect(0, y, 64, y + 1, shade(wicker, 0.55))
    im.noise(4, 3022 + top)
    return im


def viaduct_plate(slab):
    """The arch's slab (192 by 128) with the line's number plate over the arch: a cast-iron plate, white figures."""
    im = copy(slab)
    im.rect(78, 58, 114, 82, (28, 30, 34))
    im.frame(78, 58, 114, 82, (70, 72, 78), 2)
    centred(im, "27", 64, (230, 228, 220), 2, x0=78, w=36)
    for x, y in ((81, 61), (110, 61), (81, 78), (110, 78)):
        im.set(x, y, (120, 120, 126))
    return im


def viaduct_pier():
    """A pier's face, 64 by 384 (the deck's 352 to the street): stone quoins at its edges over the blue brick, a
    stone base course, the string course and coping as the face's."""
    im = brick(64, 384, BLUE_BRICK, (36, 36, 44), 3023, var=(0.8, 0.92, 1.0, 1.1))
    im.noise(5, 3024)
    viaduct_courses(im, 64)
    for k, y in enumerate(range(48, 360, 24)):                                # quoins, long and short in turn
        w = 20 if k % 2 else 12
        for x0, x1 in ((0, w), (64 - w, 64)):
            im.rect(x0, y + 1, x1, y + 23, shade(M_STONE, 0.84 + 0.04 * (k % 3)))
            im.rect(x0, y, x1, y + 1, shade(M_STONE, 0.45))
    im.rect(0, 352, 64, 384, shade(M_STONE, 0.7))                             # its base course
    im.rect(0, 352, 64, 353, shade(M_STONE, 1.0))
    soot(im, 300, 384, 1.0, 0.75)
    return im


# --- the fire point (stage 2, the day's supplies): a red cabinet on the foyer's south wall, 48 wide; its inside 72 high
FIRE_RED = (150, 28, 24)


def fire_body(flat):
    """The cabinet's red body (64 by 64, its top and base faces and, as a flat, its top and the inside's floor): enamel
    with a darker seam and a brass screw head now and then."""
    im = Img(64, 64, FIRE_RED)
    im.noise(4, 3101 if flat else 3100)
    if not flat:
        im.rect(0, 0, 64, 2, shade(FIRE_RED, 1.25))
        im.rect(0, 62, 64, 64, shade(FIRE_RED, 0.6))
        for x in (6, 58):
            im.rect(x, 30, x + 2, 32, (200, 170, 80))
    else:
        im.frame(0, 0, 64, 64, shade(FIRE_RED, 0.7), 2)
    return im


def fire_side():
    """A side of the cabinet, 28 by 72: red sheet with a rolled edge front and back."""
    im = Img(28, 72, shade(FIRE_RED, 0.85))
    im.rect(0, 0, 3, 72, shade(FIRE_RED, 1.15))
    im.rect(25, 0, 28, 72, shade(FIRE_RED, 0.6))
    im.noise(4, 3102)
    return im


def fire_back():
    """The cabinet's back seen through its glass, 48 by 72: the red back board, a fire axe on two brackets (a red head,
    a pale haft), a red bucket on its hook, and the white strip FIRE / POINT at the top (two lines: 48 is too narrow
    for one)."""
    im = Img(48, 72, shade(FIRE_RED, 0.75))
    im.noise(4, 3103)
    im.rect(0, 0, 48, 15, (232, 228, 216))
    centred(im, "FIRE", 1, (150, 28, 24), 1)
    centred(im, "POINT", 8, (150, 28, 24), 1)
    # the axe, haft up the left side, head at the top
    haft = (196, 160, 104)
    im.rect(10, 18, 13, 66, haft)
    im.rect(13, 18, 14, 66, shade(haft, 0.7))
    im.rect(6, 18, 18, 26, (200, 36, 30))                                       # its head
    im.rect(4, 19, 7, 25, (210, 210, 214))                                      # its edge
    im.rect(16, 20, 20, 24, (60, 60, 64))                                       # its pick
    for y in (30, 56):
        im.rect(8, y, 16, y + 2, (40, 40, 44))                                  # the brackets
    # the bucket on its hook, right of the axe
    im.rect(30, 30, 32, 36, (40, 40, 44))
    for y in range(38, 62):
        w = 8 + (y - 38) // 6
        im.rect(32 - w + 4, y, 32 + w + 4, y + 1, (206, 34, 28) if y > 39 else (90, 20, 18))
    im.rect(26, 38, 42, 40, shade((206, 34, 28), 0.6))                          # its rim
    return im


def fire_glass(broken):
    """The glass front, 48 by 72, masked: a thin red frame, the pane clear but for two pale streaks of reflection; broken
    (by day): the frame and jagged shards left in its corners."""
    im = Img(48, 72, (0, 0, 0, 0))
    im.frame(0, 0, 48, 72, shade(FIRE_RED, 1.1), 2)
    glint = (210, 224, 230)
    if not broken:
        for k in range(18):
            im.set(8 + k, 60 - 2 * k, glint)
            im.set(9 + k, 60 - 2 * k, glint)
        for k in range(10):
            im.set(30 + k, 30 - 2 * k, glint)
        centred(im, "BREAK GLASS", 64, (236, 232, 224), 1)
    else:
        shard = (180, 200, 206)
        for (x0, y0, sx, sy, n) in ((2, 2, 1, 1, 12), (45, 2, -1, 1, 9), (2, 69, 1, -1, 7), (45, 69, -1, -1, 14)):
            for k in range(n):
                for j in range(n - k - (k % 3)):
                    im.set(x0 + sx * j, y0 + sy * k, shard if (j + k) % 4 else (236, 244, 248))
    return im

def make(out):
    out["flats/AJ29GF.png"] = glass_roof().png()
    out["textures/AJ29LB.png"] = backs(True).png()
    out["textures/AJ29LC.png"] = backs(False).png()
    out["textures/AJ29GL.png"] = gate_leaf(64, 144, 2962).png()
    out["textures/AJ29R1.png"] = arcade_bay("window").png()
    out["textures/AJ29R2.png"] = arcade_bay("door").png()
    out["textures/AJ29R3.png"] = arcade_bay("pier").png()
    out["textures/AJ29RA.png"] = arcade_arch().png()
    out["textures/AJ29RN.png"] = arcade_name().png()
    out["flats/AJ29RF.png"] = tiles_flat().png()
    out["textures/AJ29CF.png"] = ph_front().png()
    out["textures/AJ29CN.png"] = ph_name().png()
    out["textures/AJ29CC.png"] = canopy_edge().png()
    out["textures/AJ29EX.png"] = exit_doors().png()
    import gfx_cinema
    out["textures/AJ29MF.png"] = market_front().png()
    wall = market_wall()
    out["textures/AJ29MW.png"] = wall.png()
    out["textures/AJ29MG.png"] = gate_leaf(64, 192, 2963, scrolls=True).png()
    out["textures/AJ29IC.png"] = column().png()
    out["textures/AJ29MA.png"] = aid_plate(wall).png()
    for k, (top, side, c) in enumerate((("AJ29TP", "AJ29TS", (52, 104, 66)), ("AJ29TQ", "AJ29TT", (150, 46, 40)))):
        out[f"flats/{top}.png"] = tarp(c, 2964 + 2 * k, True).png()
        out[f"textures/{side}.png"] = tarp(c, 2965 + 2 * k, False).png()
    out["textures/AJ29CB.png"] = cold_outside(wall, False).png()
    out["textures/AJ29CD.png"] = cold_outside(wall, True).png()
    out["textures/AJ29CI.png"] = cold_tiles().png()
    out["textures/AJ29CE.png"] = cold_door_inside().png()
    out["flats/AJ29K1.png"] = cold_floor(False).png()
    out["flats/AJ29K2.png"] = cold_floor(True).png()
    out["textures/AJ29KI.png"] = ice(False).png()
    out["flats/AJ29KJ.png"] = ice(True).png()
    out["textures/AJ29KC.png"] = crate().png()
    out["textures/AJ29KH.png"] = hooks().png()
    out["textures/AJ29VD.png"] = viaduct_face().png()
    out["textures/AJ29VB.png"] = vault_wall().png()
    out["textures/AJ29VG.png"] = viaduct_gates().png()
    out["sprites/AJ2QA0.png"] = signal(True).png(grab=(12, 128))
    out["sprites/AJ2QB0.png"] = signal(False).png(grab=(12, 128))
    # stage 2
    out["textures/AJ29NB.png"] = notice_board2(gfx_cinema.wall(1, "F")).png()
    out["textures/AJ29BL.png"] = stair_bill().png()
    for n in (1, 3):                                                  # the stair's side and end (2026-12-16)
        out[f"textures/AJYSD{n}.png"] = crop(stair_side(n), 64, 160).png()
        out[f"textures/AJYSE{n}.png"] = stair_end(n).png()
    out["textures/AJ29GZ.png"] = glare(False).png()
    out["flats/AJ29GY.png"] = glare(True).png()
    out["textures/AJ29PJ.png"] = projector_mech().png()
    out["textures/AJ29PK.png"] = projector_lamp().png()
    out["textures/AJ29PN.png"] = projector_plain().png()
    out["textures/AJ29PQ.png"] = lens_barrel().png()
    out["sprites/AJ2SA0.png"] = spool_case().png(grab=(24, 48))
    out["flats/AJ29SL.png"] = canopy_soffit(True).png()
    out["flats/AJ29SM.png"] = canopy_soffit(False).png()
    out["textures/AJ29CQ.png"] = canopy_edge_dark().png()
    plain = backs(False)
    out["textures/AJ29LD.png"] = lane_door(plain, "door").png()
    out["textures/AJ29LY.png"] = lane_door(plain, "gate").png()
    out["textures/AJ29LW.png"] = whitewash(plain, False).png()
    out["textures/AJ29LX.png"] = whitewash(plain, True).png()
    out["textures/AJ29HC.png"] = handcart(False).png()
    out["flats/AJ29HD.png"] = handcart(True).png()
    out["textures/AJ29TB.png"] = bare_stall().png()
    out["textures/AJ29WS.png"] = scales(False).png()
    out["flats/AJ29WT.png"] = scales(True).png()
    out["textures/AJ29BK.png"] = baskets(False).png()
    out["flats/AJ29BJ.png"] = baskets(True).png()
    out["textures/AJ29VA.png"] = viaduct_plate(viaduct_slab()).png()
    out["textures/AJ29VP.png"] = viaduct_pier().png()
    # the fire point (the day's supplies)
    out["textures/AJ29FT.png"] = fire_body(False).png()
    out["flats/AJ29FU.png"] = fire_body(True).png()
    out["textures/AJ29FS.png"] = fire_side().png()
    out["textures/AJ29FB.png"] = fire_back().png()
    out["textures/AJ29FG.png"] = fire_glass(False).png()
    out["textures/AJ29FH.png"] = fire_glass(True).png()
    # the screen: what the camera on NOW's square sees (map29town.zs Map29Town: AJ29FM)
    out["animdefs.txt"] = out.get("animdefs.txt", b"") + b"cameratexture AJ29FM 512 256 fit 256 128\n"
