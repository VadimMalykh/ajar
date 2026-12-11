"""MAP29 "Second Fix"'s pictures (tools/map_secondfix.py): the safe deposit's front, its doors, its clock, the gangway, and
two signs in the lettering of MAP22's shop signs (gfx_square.fascia: 5 by 5 capitals on a painted board).

  textures/AJ29SF   the safe deposit's front: rusticated stone, 64 by 640 laid from the top (a one-sided line under the
                    sky at 512: row r stands at 512 - r), a cornice at the top, a tall narrow barred window in each 64,
                    a granite plinth at the foot. Laid by its place in the world (map_secondfix: m.align).
  textures/AJ29S1   SAFE DEPOSIT, 128 by 16: gilt capitals on black, hung under the porch's edge.
  textures/AJ29S2   TELEPHONE / EXCHANGE, 64 by 16 in two lines: ivory on the exchange's brown, hung under its porch.
  textures/AJ29GO   the great doors from the street, 128 by 128 (top at the porch's ceiling): two oak leaves, iron
                    studs and straps, a stone lintel; shut for good (a later stage gives them no handle either).
  textures/AJ29GI   the same doors from the hall, 128 by 336: MAP01's hall wall (gfx.hall_walls, number 2) with the two
                    leaves in its lowest 192.
  textures/AJ29CK   the clock over the strongroom door, 128 by 208 (an upper laid from the lobby's ceiling at 336 down
                    to the door's reveal at 128): the hall's wall with a round enamel dial, its twelve marks and no hands
                    (a later stage draws them), over a stone lintel.
  textures/AJ29GW   the gangway raised on end, 128 by 256 (its face 128 long): chequer plate between two side stringers
                    with their folded handrail posts, the hinge along its foot, the hoist's eye at its head.

The morning (stage 1: src/zscript/map29.zs):
  sprites AJ2A, AJ2B  a street clock's face, the night lab's (gfx_night.clock "going": the dial lit from inside, its
                    glow on the wall), one frame for each minute of STEPS: AJ2A A..Z the first 26, AJ2B A.. the rest
  sprites AJ2C, AJ2D  the same faces without the glow, a brass rim: the lobby's clock, laid over the painted dial of AJ29CK
  sprites AJ2EA0    a bar of the gate, fallen (a flat sprite on the ground)
  textures/AJ29TL   the plates beside the strongroom door, 128 by 336 (MAP01's hall wall, as AJ29CK): two brass plates,
                    TIME LOCK / OPENS 11.45 A.M. (the morning's time: the clocks stand at 23.50, ten to midnight) at 104..76
                    over the floor, and under it PLEASE WAIT / ON THE PORCH at 56..28 (2026-12-10)
  sprites AJ2GA0    the board over the porch's bench, VAULT OPENS / 11.45 A.M. in the sign's gilt on black (as AJ29S1),
                    a wall sprite (map29.zs Map29Board) drawn 256 by 112 and scaled to 128 by 56
  textures/AJ29W1   the department store's show window (MAP08's front, look 3, as AJ8YB3: its upper windows as there)
                    with its holland blind down for the night: buff linen, a wooden lath and a ring pull at its foot
  textures/AJ29W2   the same, its blind stopped short of the sill: the display's floor and the feet of what stands on
                    it in the dark slot under the lath. Both laid by their place in the world (m.align): 64 wide and
                    the same mirrored, so nothing slants and nothing is lettered (shop_window)
  textures/AJ29BO   a door of bus 10 with its blind up, 64 by 96 (an upper, from the lintel down): the dark bus inside
  textures/AJ29FA   the first-aid post on the forecourt's west wall, 64 by 640 (MAP08's houses, AJ8XS, laid from the sky's
                    edge at 512): a brick pier instead of the shop's shutter, the FIRST AID plate on the shutter's box over
                    the niche (its mouth 40..120 over the ground)
  textures/AJ29SP   the dock's opened crate, its face 64 by 48: planks (as AJWOOD), SPORTING / DEPT stencilled
  flats/AJ29CO      the same crate opened, from above: straw and paper in it, the lid gone

The night's work (stage 2: the door puzzle, tools/map_secondfix.py THE NIGHT'S WORK; the lab's drawings, gfx_fitter):
  textures/AJ29P<c><w>  a pattern's tag (gfx_fitter.tag_on: a paper tag, the colour daubed on it, or a chip of bare
                    wood) on a strip 32 wide of this level's own wall <w>: S the fitting shop's (MAP08's showroom wall,
                    over the end of the bench at the pattern: 128 high, the tag 44..92 over the shop's floor), H the
                    hall's (MAP01's, 336) and G the gallery's (176), the tag on the dado at 16..60 over the floor
  textures/AJ29B<c><w>  a bay's plate (gfx_fitter.bay_on: brass, a little door on it in the colour, or bare wood) on
                    the same strips: G the gallery, H the hall, L the lobby (the hall's wall), on the dado at 8..64
  textures/AJ29PR   the two piers on the safe deposit's front (behind the hall's pattern and the gallery's bay): AJ29SF
                    without its windows
  textures/AJ29RK   the fitters' rack in the lobby, a stand's front between two posts, 64 by 72: a padded rail on two
                    brackets and a kick rail at the foot (a mid texture; ajarmap.stand's rail, as AJNSTR is the lab's)
  sprites/AJ2VA0    the fitters' works order, typed, pinned over the fitters' bench in the fitting shop: a wall sprite
                    (map29.zs Map29Sheet) drawn at three times its size and scaled to 64 by 43
  sprites AJ2OA0, AJ2OB0  the fitters' notice at each drop, DOORS / DOWN ONLY on a cream board, and its plain back
                    (map29.zs Map29Notice: 128 by 64 drawn, 80 by 40 on the wall; notice): as it hangs under the
                    lantern's lintel
  sprites AJ2OC0, AJ2OD0  the same board and back on two posts 40 high, as it stands before a rail (on_posts)
  sprites AJ2J, AJ2N  the stop's post in the square with its clock (gfx_look22_1.s_stand, look 1's, as MAP28's AJJSE0)
                    at each minute of STEPS: AJ2J A..Z the first 26, AJ2N A.. the rest (map29.zs Map29Stop)

The second version (2026-12-11: the building site's way in, the light well, NOW's kiosk open):
  textures/AJ29PT   the site frame's pier, 64 by 128 laid from the ground: ashlar in the lab's stone (gfx_fitter.STONE),
                    courses 32 high, the joints broken course by course
  textures/AJ29PL   the same stone, 64 by 160, with the lab's plate ROOM 14 / NOT BUILT on it (gfx_fitter.site_plate's)
  textures/AJ29HA, AJ29HB  the two panels of the hoarding (MAP22's fence, look 1, AJJ1QF0, 64 by 144) either side of
                    the gap where a panel is gone: the edge toward the gap knocked off in chunks, the site's dark behind
                    it, the iron in it bent out (HA: the gap at its right as seen from the street; HB at its left, and a
                    scaffold board leaning on it askew, its foot by the gap)
  textures/AJ29DP   the light well's downpipe, 64 by 128 (a body 12 across: its faces show the first 12 columns): cast
                    iron painted black-green, round, a bracket ring every 64
  flats/AJ29DG      the drain at the downpipe's foot: an iron gully grating over dark water
  textures/AJ29KS   NOW's kiosk's roller shutter, rusted and half fallen out of its box, 64 by 40 (masked: hung from the
                    doorway's lintel, down to 36 at the west end and 20 at the east; under it the doorway, open)

The houses over the square (2026-12-11, Vadim's note "still not fixed - sky overlaps the buildings"; map_secondfix THE
SKY OVER THE SQUARE): uppers laid from the sky's edge at 512 down to the square's walls at 144, by their place in the
world (m.align: 64 wide, the same mirrored).
  textures/AJ29QW   the south side's houses: MAP08's (AJ8XS), 64 by 368, its two storeys; brick where AJ8XS has the
                    shops' fascia (houses_upper)
  textures/AJ29QM   the museum's upper storeys on the west side, 64 by 368: its terracotta brick, a buff cornice, two
                    windows one over the other (museum_upper)
"""
import random

import gfx
from gfx import Img, shade, text, DIGITS

DIGITS.setdefault("X", ("10001", "01010", "00100", "01010", "10001"))     # as gfx_cinema's
DIGITS.setdefault("K", ("10001", "10010", "11100", "10010", "10001"))
DIGITS.setdefault(".", ("000", "000", "000", "000", "010"))
DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
DIGITS.setdefault(",", ("000", "000", "000", "010", "100"))

# The minutes a clock of the morning shows, in order (src/zscript/map29.zs Map29.MinuteOf): 23.50, the night's, then
# from 0.00 to 11.45 every quarter of an hour, the wait on the bench
STEPS = [23 * 60 + 50] + [15 * k for k in range(48)]

TIME_LOCK_PLATE = ("TIME LOCK", "OPENS 11.45 A.M.")
PORCH_PLATE = ("PLEASE WAIT", "ON THE PORCH")          # the second plate under it (Vadim's second play, 2026-12-10)
PORCH_BOARD = ("VAULT OPENS", "11.45 A.M.")            # the board over the porch's bench (sprite AJ2GA0)

STONE = (176, 168, 152)
GRANITE = (104, 102, 104)
GILT = (222, 186, 92)
BLACK = (22, 22, 24)
OAK = (92, 62, 36)
IRON = (40, 40, 44)
BROWN = (86, 56, 34)
IVORY = (232, 224, 200)


def front(windows=True):
    im = Img(64, 640, STONE)
    im.noise(6, 2901)
    rnd = random.Random(2902)
    for row, y in enumerate(range(24, 470, 32)):                       # courses 32 high, joints offset by half
        im.rect(0, y, 64, y + 2, shade(STONE, 0.62))
        x = 0 if row % 2 else 32
        im.rect(x, y, x + 2, y + 32, shade(STONE, 0.62))
        for _ in range(3):                                             # weathering in the faces
            x0, y0 = rnd.randrange(64), y + 4 + rnd.randrange(24)
            im.rect(x0, y0, x0 + rnd.randint(2, 8), y0 + 1, shade(STONE, 0.86))
    im.rect(0, 0, 64, 18, shade(STONE, 1.08))                          # the cornice and its shadow
    im.rect(0, 14, 64, 18, shade(STONE, 0.78))
    im.rect(0, 18, 64, 24, shade(STONE, 0.5))
    # a tall narrow window in each 64: dark glass, iron bars, a stone surround and sill (182..290 over the pavement)
    if not windows:
        return plinth(im)
    im.rect(18, 214, 46, 334, shade(STONE, 1.1))
    im.rect(22, 220, 42, 326, (26, 30, 38))
    for y in range(220, 326):
        f = (y - 220) / 106
        im.rect(22, y, 42, y + 1, tuple(int(c * (1.2 - 0.5 * f)) for c in (30, 36, 48)))
    for x in (26, 31, 36):
        im.rect(x, 220, x + 2, 326, IRON)
    for y in (250, 296):
        im.rect(22, y, 42, y + 2, IRON)
    im.rect(14, 334, 50, 342, shade(STONE, 1.15))
    im.rect(14, 342, 50, 344, shade(STONE, 0.55))
    return plinth(im)


def plinth(im):
    im.rect(0, 470, 64, 640, GRANITE)                                  # the plinth
    im.noise(5, 2903)
    im.rect(0, 470, 64, 474, shade(GRANITE, 1.3))
    return im


def sign(lines, w, paint, ink, seed):
    im = Img(w, 16, paint)
    im.rect(0, 0, w, 1, shade(paint, 1.6))
    im.rect(0, 15, w, 16, shade(paint, 0.5))
    if len(lines) == 1:
        n = len(lines[0]) * 6 - 1
        text(im, lines[0], (w - n) // 2, 5, ink, 1)
    else:
        for i, s in enumerate(lines):
            n = len(s) * 6 - 1
            text(im, s, (w - n) // 2, 2 + 7 * i, ink, 1)
    im.noise(4, seed)
    return im


def leaves(im, x0, y0, w, h, seed):
    """Two oak leaves side by side in the box (x0, y0, w, h): planks, two iron straps, studs, a ring on each."""
    rnd = random.Random(seed)
    im.rect(x0, y0, x0 + w, y0 + h, OAK)
    for x in range(x0, x0 + w, 8):
        im.rect(x, y0, x + 1, y0 + h, shade(OAK, 0.7))
        for _ in range(4):
            y = y0 + rnd.randrange(h)
            im.rect(x + 2, y, x + 7, y + rnd.randint(2, 6), shade(OAK, 0.9))
    half = w // 2
    im.rect(x0 + half - 1, y0, x0 + half + 1, y0 + h, shade(OAK, 0.4))    # the meeting of the leaves
    for f in (0.22, 0.78):
        y = y0 + int(h * f)
        im.rect(x0, y, x0 + w, y + 5, IRON)
        for x in range(x0 + 6, x0 + w, 12):
            im.disc(x, y + 2, 1, (120, 118, 112))
    for x in (x0 + half - 10, x0 + half + 10):
        im.disc(x, y0 + h // 2, 5, IRON)
        im.disc(x, y0 + h // 2, 3, OAK)
    im.frame(x0, y0, x0 + w, y0 + h, shade(OAK, 0.45), 2)


def wood(w, h, seed):
    """Planks as AJWOOD (gfx.furniture), w by h."""
    im = Img(w, h, (122, 86, 54))
    for x in range(4, w, 9):
        im.rect(x, 0, x + 1, h, (104, 72, 44))
    im.noise(5, seed)
    return im


def indoor_face(v):
    """The lobby's clock at minute v: the night lab's face without its glow, a brass rim."""
    import gfx_clock
    im = Img(40, 40, (0, 0, 0, 0))
    gfx_clock.face(im, 19.5, 19.5, 16, (150, 118, 50), (240, 236, 222), (30, 28, 26), hm=(v // 60, v % 60), rim_w=2,
                   marks="bars", boss=(200, 40, 30))
    return im


BOARD_W, BOARD_H = 256, 112             # the porch's board, drawn at twice its size (map29.zs Map29Board: Scale 0.5)


def porch_board():
    """VAULT OPENS / 11.45 A.M.: the safe deposit's board over its porch's bench, in its sign's gilt on black (AJ29S1),
    a gilt rule round it, large enough to read from across the street (letters 7.5 high on the wall)."""
    W, H = BOARD_W, BOARD_H
    im = Img(W, H, (0, 0, 0, 0))
    im.rect(0, 0, W, H, (70, 58, 34))                                  # its moulding
    im.rect(4, 4, W - 4, H - 4, BLACK)
    im.rect(9, 9, W - 9, 11, GILT)                                     # the gilt rule
    im.rect(9, H - 11, W - 9, H - 9, GILT)
    im.rect(9, 9, 11, H - 9, GILT)
    im.rect(W - 11, 9, W - 9, H - 9, GILT)
    for k, line in enumerate(PORCH_BOARD):
        n = len(line) * 18 - 3
        text(im, line, (W - n) // 2, 22 + 40 * k, GILT, 3)
    im.rect(0, 0, W, 1, shade((70, 58, 34), 1.5))
    im.noise(4, 2914)
    return im


def blind_up():
    """A door of bus 10 with its blind up: the dark inside of the bus, seat backs against the far windows."""
    im = Img(64, 96, (16, 16, 20))
    im.rect(0, 0, 64, 4, (54, 56, 60))                                 # the blind rolled up under the lintel
    im.rect(0, 4, 64, 6, (30, 30, 34))
    im.rect(4, 14, 60, 46, (28, 32, 42))                               # the far windows, dark sky
    for x in (4, 31, 58):
        im.rect(x, 14, x + 2, 46, (14, 14, 18))
    for x in (8, 36):                                                  # seat backs
        im.rect(x, 40, x + 20, 62, (40, 30, 28))
        im.rect(x, 40, x + 20, 42, (58, 44, 40))
    im.rect(0, 84, 64, 96, (24, 24, 28))                               # the floor
    im.noise(3, 2953)
    return im


def first_aid():
    """MAP08's houses (AJ8XS) with a brick pier where the shop's fascia and shutter are, the FIRST AID plate on the
    roll shutter's box over the niche (rows 392..472, 120..40 over the ground: map_secondfix.AID)."""
    import gfx_store
    im = gfx_store.street(False)
    c = (74, 62, 62)
    brick = gfx_store.th.brick(64, 640, c, shade(c, 0.6), 2961)
    brick.noise(5, 2962)
    for y in range(352, 512):
        for x in range(64):
            im.px[y * 64 + x] = list(brick.px[y * 64 + x])
    im.rect(0, 376, 64, 392, (96, 98, 104))                            # the roll shutter's box
    im.rect(0, 376, 64, 377, (140, 142, 150))
    im.rect(0, 391, 64, 392, (50, 52, 56))
    im.rect(4, 378, 60, 390, (236, 232, 222))                          # the plate
    im.frame(4, 378, 60, 390, (176, 30, 26))
    text(im, "FIRST AID", 32 - (9 * 6 - 1) // 2, 381, (176, 30, 26), 1)
    im.rect(0, 392, 2, 472, shade(c, 0.5))                             # the niche's reveal
    im.rect(62, 392, 64, 472, shade(c, 0.5))
    return im


LINEN = (214, 198, 160)                 # a holland blind in daylight colours (the sector's light makes the night)
LATH = (128, 90, 54)
RING = (164, 136, 72)


def shop_window(slot):
    """The store's show window shut for the night (AJ29W1, AJ29W2): MAP08's front bay of look 3 as AJ8YB3 has it, the
    show window (rows 388..494, x 2..62: gfx_store.display) repainted with its holland blind down behind the glass:
    the roller under the frame's head, the linen, the hem lath with a ring pull, and under it a thin dark gap over the
    sill, or (`slot`) a slot 14 high where the display's floor shows with the feet of what stands there, dim.
    Painted on the left half and mirrored (gfx_yard.mirror), as every aligned wall: so nothing slants, nothing lettered."""
    import gfx_store
    import gfx_yard as gy
    im = gfx_store.front("3", 2)                                       # (a copy: AJ8YB3 as gfx_store makes it)
    frame = (190, 194, 200)                                            # look 3's steel frame (gfx_store.display)
    x0, y0, y1 = 2, 388, 494
    im.rect(x0, y0, 64 - x0, y1, frame)
    im.rect(x0, y0, 64 - x0, y0 + 1, shade(frame, 1.15))               # the frame's head catches the lamps
    im.rect(x0, y1 - 1, 64 - x0, y1, shade(frame, 0.55))               # the sill's front edge in shadow
    gx0, gy0, gx1, gy1 = x0 + 2, y0 + 2, 62 - x0, y1 - 2               # the glass: x 4..59, rows 390..491
    sill = gy1 - 2                                                     # the inner sill, rows 490..491
    im.rect(gx0, gy0, gx1, gy1, (30, 28, 30))                          # behind the glass, dark
    im.rect(gx0, sill, gx1, gy1, shade(frame, 0.8))
    im.rect(gx0, sill, gx1, sill + 1, shade(frame, 0.95))
    im.rect(gx0, gy0, gx1, gy0 + 5, shade(LINEN, 0.55))                # the roller in its box under the head
    im.rect(gx0, gy0 + 1, gx1, gy0 + 2, shade(LINEN, 0.75))
    im.rect(gx0, gy0 + 4, gx1, gy0 + 5, shade(LINEN, 0.4))
    lath = sill - (14 if slot else 3) - 5                              # the lath 5 high; under it the slot or the gap
    bx0, bx1 = gx0 + 2, gx1 - 2                                        # the linen a little narrower than the glass
    rnd = random.Random(2991 + slot)
    for y in range(gy0 + 5, lath):
        f = (y - gy0 - 5) / max(1, lath - gy0 - 6)
        base = shade(LINEN, 1.02 - 0.08 * f)                           # a touch darker towards its foot
        if y % 2:
            base = shade(base, 0.985)                                  # the weave: a faint line every other row
        for x in range(bx0, 33):
            im.set(x, y, shade(base, rnd.uniform(0.975, 1.025)))
    for yf in (gy0 + 30, gy0 + 56) + (() if slot else (gy0 + 78,)):   # two or three soft folds
        im.rect(bx0, yf, bx1, yf + 1, shade(LINEN, 0.94))
        im.rect(bx0, yf + 1, bx1, yf + 2, shade(LINEN, 1.04))
    for x in (bx0, bx1 - 1):                                           # its edges, turned and stitched
        im.rect(x, gy0 + 5, x + 1, lath, shade(LINEN, 0.86))
    im.rect(bx0 - 1, lath, bx1 + 1, lath + 5, LATH)                    # the hem lath
    im.rect(bx0 - 1, lath, bx1 + 1, lath + 1, shade(LATH, 1.3))
    im.rect(bx0 - 1, lath + 4, bx1 + 1, lath + 5, shade(LATH, 0.6))
    under = lath + 5
    if slot:                                                           # the slot: the display's floor, dim
        for y in range(under, sill):
            f = (y - under) / max(1, sill - under - 1)
            im.rect(gx0, y, gx1, y + 1, tuple(int(a + (b - a) * f) for a, b in zip((20, 18, 20), (58, 54, 50))))
        im.rect(gx0, sill - 5, gx1, sill - 4, (40, 37, 36))           # where the floor meets the back
        stand = (50, 42, 34)
        im.rect(31, under + 2, 34, sill - 2, stand)                    # the dummy's stand and its foot
        im.rect(26, sill - 2, 39, sill, stand)
        im.rect(26, sill - 2, 39, sill - 1, shade(stand, 1.35))
        dress = (70, 58, 44)                                           # the hem of its skirt just under the lath
        im.rect(24, under, 41, under + 2, dress)
        im.rect(25, under + 2, 40, under + 3, shade(dress, 0.7))
        im.rect(15, under, 17, sill - 2, stand)                        # a hat stand's foot (and its mirror at 47)
        im.rect(12, sill - 2, 20, sill, stand)
        im.rect(12, sill - 2, 20, sill - 1, shade(stand, 1.35))
    else:                                                              # the thin dark gap over the sill
        im.rect(gx0, under, gx1, sill, (24, 22, 24))
    im.rect(31, under, 34, under + 1, shade(RING, 0.8))                # the ring pull at the lath's middle
    im.rect(30, under + 1, 35, under + 3, RING)
    im.rect(31, under + 1, 34, under + 2, (30, 26, 22))
    for y in range(gy0 + 5, gy0 + 11):                                 # the glass: a soft lighter band under the frame
        for x in range(gx0, 33):
            p = im.px[y * 64 + x]
            p[:3] = shade(p[:3], 1.08 - 0.012 * (y - gy0 - 5))
    return gy.mirror(im, y0, y1)


NOTICE_POSTS = 64                       # a notice's posts, drawn: 40 on the floor at its scale of 0.625 (its foot over the rail)
CREAM = (226, 214, 180)                 # the fitters' workshop paint
STENCIL = (150, 34, 28)


POST = (100, 70, 42)                    # the notice's posts: the battens of its back, down to the floor
POSTS_AT = (14, 106)                    # (their left edges, 8 wide: the same from the front and from behind)


def on_posts(board, posts, behind):
    """A notice's board (128 by 64) on two posts `posts` long under it, down to the floor: a board that stands, not one
    that hangs in the air over a rail. `behind`: the posts' whole length is seen (the battens run down as the posts);
    from the front they show under the board only."""
    W, H = board.w, board.h
    im = Img(W, H + posts, (0, 0, 0, 0))
    for y in range(H):
        for x in range(W):
            im.px[y * W + x] = list(board.px[y * W + x])
    for x in POSTS_AT:
        y0 = 2 if behind else H
        im.rect(x, y0, x + 8, H + posts, POST)
        im.rect(x, y0, x + 1, H + posts, shade(POST, 0.78))           # its shaded edge
        im.rect(x + 7, y0, x + 8, H + posts, shade(POST, 1.15))
        im.rect(x, H + posts - 3, x + 8, H + posts, shade(POST, 0.6))  # its foot on the floor
        if not behind:
            im.rect(x, H, x + 8, H + 2, shade(POST, 0.55))             # the board's shadow on it
    return im


def notice(back=False, posts=0):
    """The fitters' notice at a drop (map29.zs Map29Notice), 128 by 64 drawn and 80 by 40 on the wall: a cream painted
    board, DOORS / DOWN ONLY stencilled in dark red (the 5 by 5 face at twice its size: letters 6 high on the wall), an
    arrow pointing down under the words, two screws. `back`: its back, bare planks on two battens, nothing written.
    `posts`: on two posts that long (on_posts), as it stands before a rail; without, as it hangs under a lintel."""
    W, H = 128, 64
    if posts:
        return on_posts(notice(back), posts, back)
    if back:
        im = wood(W, H, 2995)
        for x in POSTS_AT:
            im.rect(x, 0, x + 8, H, POST)
            im.rect(x, 0, x + 1, H, (78, 54, 32))
        im.frame(0, 0, W, H, (70, 48, 30), 2)
        return im
    im = Img(W, H, CREAM)
    im.noise(5, 2996)
    rnd = random.Random(2997)
    for _ in range(18):                                                # the paint worn here and there
        x, y = rnd.randrange(4, W - 8), rnd.randrange(4, H - 4)
        im.rect(x, y, x + rnd.randint(2, 6), y + 1, shade(CREAM, 0.9))
    im.frame(0, 0, W, H, (96, 70, 44), 3)                              # the board's edge, the wood showing
    im.frame(3, 3, W - 3, H - 3, shade(CREAM, 0.82), 1)
    for x, y in ((7, 7), (W - 8, 7), (7, H - 8), (W - 8, H - 8)):     # screws
        im.disc(x, y, 1, (90, 86, 80))
    for k, line in enumerate(("DOORS", "DOWN ONLY")):
        text(im, line, (W - (len(line) * 6 - 1) * 2) // 2, 8 + 15 * k, STENCIL, 2)
    cx = W // 2                                                        # the arrow, down
    im.rect(cx - 3, 39, cx + 3, 48, STENCIL)
    for i in range(10):
        im.rect(cx - 10 + i, 48 + i, cx + 10 - i, 49 + i, STENCIL)
    return im


def make(out):
    out["sprites/AJ2OA0.png"] = notice().png(grab=(64, 64))            # the fitters' notice at a drop, and its back
    out["sprites/AJ2OB0.png"] = notice(back=True).png(grab=(64, 64))
    out["sprites/AJ2OC0.png"] = notice(posts=NOTICE_POSTS).png(grab=(64, 64 + NOTICE_POSTS))     # the same on its posts
    out["sprites/AJ2OD0.png"] = notice(back=True, posts=NOTICE_POSTS).png(grab=(64, 64 + NOTICE_POSTS))
    out["textures/AJ29SF.png"] = front().png()
    out["textures/AJ29PR.png"] = front(windows=False).png()            # the piers (stage 2), the same stone, no window
    out["textures/AJ29S1.png"] = sign(["SAFE DEPOSIT"], 128, BLACK, GILT, 2911).png()
    out["textures/AJ29S2.png"] = sign(["TELEPHONE", "EXCHANGE"], 64, BROWN, IVORY, 2912).png()

    im = Img(128, 128, shade(STONE, 1.05))                             # from the street
    im.noise(5, 2921)
    im.rect(0, 10, 128, 12, shade(STONE, 0.6))
    leaves(im, 8, 12, 112, 116, 2922)
    out["textures/AJ29GO.png"] = im.png()

    wall = gfx.hall_walls({})[2][0]                                     # MAP01's hall wall (AJHW2), 64 by 336
    def hall(h):
        im = Img(128, h)
        for y in range(h):
            for x in range(128):
                im.px[y * 128 + x] = list(wall.px[y * 64 + x % 64])
        return im
    im = hall(336)                                                     # from the hall
    im.rect(0, 136, 128, 144, (120, 96, 72))
    leaves(im, 4, 144, 120, 192, 2931)
    out["textures/AJ29GI.png"] = im.png()

    im = hall(208)                                                     # the clock over the strongroom door
    cx, cy = 64, 96
    im.disc(cx, cy, 46, (150, 118, 50))
    im.disc(cx, cy, 42, (196, 160, 74))
    im.disc(cx, cy, 39, (240, 236, 222))
    import math
    for k in range(12):
        a = k * math.pi / 6
        for r in range(31, 37 if k % 3 else 38):
            x, y = cx + round(r * math.sin(a)), cy - round(r * math.cos(a))
            im.rect(x - (1 if k % 3 == 0 else 0), y, x + 1, y + 1, BLACK)
    im.disc(cx, cy, 2, BLACK)
    im.rect(0, 192, 128, 208, shade(STONE, 0.95))                      # the lintel over the reveal
    im.rect(0, 192, 128, 194, shade(STONE, 1.2))
    im.rect(0, 206, 128, 208, shade(STONE, 0.5))
    out["textures/AJ29CK.png"] = im.png()

    steel = (120, 124, 130)
    im = Img(128, 256, steel)
    for y in range(0, 256, 8):                                         # chequer plate
        for x in range(12 + (y // 8 % 2) * 8, 116, 16):
            im.rect(x, y + 2, x + 6, y + 4, shade(steel, 1.25))
            im.rect(x, y + 4, x + 6, y + 5, shade(steel, 0.7))
    for x0 in (0, 116):                                                # the stringers, the handrail posts folded on them
        im.rect(x0, 0, x0 + 12, 256, shade(steel, 0.72))
        im.rect(x0 + 4, 0, x0 + 8, 256, shade(steel, 0.9))
        for y in range(24, 256, 56):
            im.rect(x0 + 2, y, x0 + 10, y + 6, (176, 140, 60))
    im.rect(0, 244, 128, 256, (60, 62, 66))                            # the hinge along its foot
    for x in range(8, 128, 24):
        im.rect(x, 242, x + 12, 256, (90, 92, 98))
    im.disc(64, 10, 6, (60, 62, 66))                                   # the hoist's eye at its head
    im.disc(64, 10, 3, steel)
    im.noise(5, 2941)
    out["textures/AJ29GW.png"] = im.png()

    # --- the morning (stage 1) -------------------------------------------------------------------------------------
    import gfx_night as GN
    for k, v in enumerate(STEPS):
        a, b = ("AJ2A", "AJ2C") if k < 26 else ("AJ2B", "AJ2D")
        L = chr(65 + k % 26)
        out[f"sprites/{a}{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/{b}{L}0.png"] = indoor_face(v).png(grab=(20, 40))

    im = hall(336)                                                     # two brass plates, one over the other: TIME LOCK /
    plate = (182, 150, 78)                                             # OPENS 11.45 A.M. at 104..76 over the floor (over the
    for y0, lines in ((232, TIME_LOCK_PLATE), (280, PORCH_PLATE)):     # rail), PLEASE WAIT / ON THE PORCH at 56..28 (108 wide: the
        im.rect(9, y0 - 1, 119, y0 + 29, (60, 46, 30))                 # longer line keeps its margin)
        im.rect(10, y0, 118, y0 + 28, plate)
        im.rect(10, y0, 118, y0 + 1, shade(plate, 1.25))
        im.rect(10, y0 + 27, 118, y0 + 28, shade(plate, 0.6))
        for x, y in ((13, y0 + 3), (114, y0 + 3), (13, y0 + 24), (114, y0 + 24)):
            im.disc(x, y, 1, shade(plate, 0.55))
        for k, line in enumerate(lines):
            text(im, line, 64 - (len(line) * 6 - 1) // 2, y0 + 5 + 12 * k, (40, 30, 20), 1)
    out["textures/AJ29TL.png"] = im.png()
    out["sprites/AJ2GA0.png"] = porch_board().png(grab=(BOARD_W // 2, BOARD_H))
    out["textures/AJ29BO.png"] = blind_up().png()
    out["textures/AJ29FA.png"] = first_aid().png()
    out["textures/AJ29W1.png"] = shop_window(False).png()              # the store's show windows, blinds down
    out["textures/AJ29W2.png"] = shop_window(True).png()

    im = wood(64, 48, 2971)                                            # the consignment's crate
    im.rect(0, 0, 64, 3, (84, 58, 34))
    im.rect(0, 45, 64, 48, (84, 58, 34))
    for x in (0, 61):
        im.rect(x, 0, x + 3, 48, (96, 66, 40))
    ink = (34, 28, 24)
    text(im, "SPORTING", 32 - (8 * 6 - 1) // 2, 14, ink, 1)
    text(im, "DEPT", 32 - (4 * 6 - 1) // 2, 24, ink, 1)
    out["textures/AJ29SP.png"] = im.png()
    im = Img(64, 64, (176, 150, 92))                                   # opened: straw, a sheet of paper, the planks' edges
    rnd = random.Random(2972)
    for _ in range(260):
        x, y = rnd.randrange(64), rnd.randrange(64)
        im.rect(x, y, x + rnd.randint(2, 6), y + 1, shade((176, 150, 92), rnd.uniform(0.6, 1.25)))
    im.rect(10, 34, 30, 50, (226, 222, 206))
    im.rect(0, 0, 64, 3, (122, 86, 54))
    im.rect(0, 0, 3, 64, (122, 86, 54))
    out["flats/AJ29CO.png"] = im.png()

    im = Img(64, 8, (0, 0, 0, 0))                                      # a bar of the gate, fallen
    im.rect(0, 2, 64, 6, (40, 40, 44))
    im.rect(0, 2, 64, 3, (84, 84, 90))
    for x in (6, 30, 56):
        im.rect(x, 1, x + 3, 7, (60, 44, 34))
    out["sprites/AJ2EA0.png"] = im.png(grab=(32, 4))
    make_night(out)
    make_second(out)


# --- the second version (2026-12-11): the building site's gap, the light well, the kiosk NOW ----------------------
def hoarding(gap_right, seed):
    """A panel of the hoarding (MAP22's fence, look 1: AJJ1QF0) beside the gap where one is gone: its edge toward the
    gap knocked off in chunks (the broken concrete grey and rough, deeper toward the middle), the dark of the site
    behind the gap, and the iron in it bent out; `gap_right`: the gap is at its right as seen from the street."""
    import gfx_look22_1
    im = gfx.Img(64, 144)
    im.px = [list(p) for p in gfx_look22_1.fence_img().px]
    rnd = random.Random(seed)
    conc = (176, 172, 160)
    depth, y = [], 0
    while y < 124:                                                            # the edge: chunks 6 to 20 high
        n, d = rnd.randrange(6, 20), rnd.randrange(5, 15) + (5 if 30 < y < 90 else 0)
        depth += [d] * n
        y += n
    for y in range(124):
        d = depth[y]
        for k in range(d + 4):
            x = 63 - k if gap_right else k
            if k < d - 3:                                                     # the gap: the site's dark behind
                im.set(x, y, shade((34, 32, 30), 0.8 + 0.4 * (k / max(1, d))))
            elif k < d:                                                       # the broken face of the panel
                im.set(x, y, shade(conc, rnd.uniform(0.6, 0.85)))
            else:                                                             # a crack and grime by the break
                im.set(x, y, shade(im.px[y * 64 + x][:3], 0.85 + 0.05 * (k - d)))
    for y0 in (14, 54, 96):                                                   # the iron, bent out into the gap
        d = depth[y0]
        for t in range(d + 4):
            x = (63 - d + 2 - t) if gap_right else (d - 2 + t)
            if 0 <= x < 64:
                yy = y0 + max(0, t - d + 3)
                im.set(x, yy, (110, 70, 42))
                im.set(x, yy + 1, (58, 38, 26))
    return im


def leaning_plank(im, seed):
    """A scaffold board leaning on the panel, its foot on the pavement at the left (the gap's side), askew."""
    rnd = random.Random(seed)
    wood = (150, 116, 72)
    for y in range(4, 144):
        cx = 8 + (y - 4) * 30 // 140                                           # from the top right of its foot
        for k in range(16):
            x = 54 - (y - 4) * 40 // 140 + k - 8
            if 0 <= x < 64:
                f = 0.62 if k in (0, 15) else (0.9 if (k + y // 7) % 9 == 0 else 1.0)
                im.set(x, y, shade(wood, f * rnd.uniform(0.94, 1.04)))
    for y in (30, 100):                                                       # its band irons
        x = 54 - (y - 4) * 40 // 140 - 8
        im.rect(max(0, x), y, min(64, x + 16), y + 3, (60, 60, 64))
    return im


def downpipe():
    """The well's downpipe, 64 by 128 (a body 12 across: the face shows its first 12 columns): cast iron painted
    black-green, round (lit from the left), a bracket ring every 64."""
    im = Img(64, 128, (30, 36, 32))
    for x in range(12):
        f = 0.55 + 0.9 * max(0.0, 1 - abs(x - 4) / 7)
        im.rect(x, 0, x + 1, 128, shade((46, 58, 50), f))
    for y0 in (24, 88):
        im.rect(0, y0, 12, y0 + 5, (24, 26, 26))
        im.rect(0, y0, 12, y0 + 1, (70, 74, 72))
    im.noise(3, 2921)
    return im


def drain():
    """The drain at the downpipe's foot, a flat: an iron gully grating, its bars across, dark water under."""
    im = Img(64, 64, (20, 22, 22))
    for y in range(64):
        for x in range(64):
            if x % 4 in (0, 1):
                im.set(x, y, shade((70, 66, 62), 1.1 if x % 4 == 0 else 0.85))
            elif y % 16 in (0, 1):
                im.set(x, y, (60, 56, 52))
    im.noise(4, 2922)
    return im


def kiosk_shutter():
    """The kiosk's roller shutter NOW, rusted and half fallen out of its box: 64 by 40, hung from the doorway's lintel
    (a mid texture on the open doorway: nothing blocks). Torn out of its east guide, it hangs down at the west end to
    36 under the lintel and only to 10 at the east, the slats askew with it and plain to see (a dark joint and a lit
    rib every 6), its bottom rail bent; at the east end the bare guide's gap. Rust as MAP22's NOW shutters (AJ22FSN),
    in patches and runs. Under it the doorway, open."""
    import gfx_dayreturn
    im = Img(64, 40, (0, 0, 0, 0))
    paint = (138, 132, 124)
    rnd = random.Random(2923)
    def low(x):
        return 36 - (x * 26) // 60 if x < 60 else None                   # (columns 60..63: the guide's gap)
    for x in range(60):
        lo = low(x)
        for y in range(3, lo):
            k = (lo - 1 - y) % 6                                         # slats laid from the (slanting) foot
            c = shade(paint, (0.5, 1.3, 1.08, 1.0, 0.94, 0.86)[k])
            if y >= lo - 4:
                c = shade(paint, 0.62 if y == lo - 1 else 0.8)           # the bottom rail
            im.set(x, y, c)
    for _ in range(14):                                                  # rust: patches, and runs down from them
        x0, y0 = rnd.randrange(0, 56), rnd.randrange(4, 30)
        w, n = rnd.randrange(3, 9), rnd.randrange(3, 10)
        for x in range(x0, min(60, x0 + w)):
            for y in range(y0, min(low(x), y0 + n)):
                p = im.px[y * 64 + x]
                if p[3]:
                    im.set(x, y, gfx_dayreturn.mix(p[:3], gfx_dayreturn.RUST if rnd.random() < 0.75 else gfx_dayreturn.RUST_DARK, 0.65))
    im.rect(0, 0, 64, 3, (56, 54, 54))                                   # its box's lip
    im.rect(0, 3, 64, 4, (30, 30, 30))
    im.rect(61, 0, 64, 40, (70, 68, 66))                                 # the east guide, bare
    im.rect(61, 0, 62, 40, (40, 40, 40))
    return im


def gfx_dayreturn_slats(w, h):
    import gfx_dayreturn
    return gfx_dayreturn.slats(w, h, (150, 140, 128), now=True, seed=2924)


def pier(h, seed=2928):
    """The site frame's pier: ashlar in the lab's stone (gfx_fitter.STONE, as its plate's strip), courses 32 high laid
    from the ground (the last row), the joints broken by half a block course by course; 64 wide, `h` high."""
    import gfx_fitter
    im = Img(64, h, gfx_fitter.STONE)
    im.noise(9, 371)
    rnd = random.Random(seed)
    for k in range(h // 32):
        y = h - 1 - 32 * k
        im.rect(0, y, 64, y + 1, shade(gfx_fitter.STONE, 0.62))                 # the bed joint
        im.rect(0, y - 31, 64, y - 30, shade(gfx_fitter.STONE, 1.1))             # the arris lit from above
        x = 0 if k % 2 == 0 else 32
        im.rect(x, y - 31, x + 1, y, shade(gfx_fitter.STONE, 0.66))             # the head joint
        for _ in range(6):                                                      # a little tooling on each block
            tx, ty = rnd.randrange(2, 62), y - rnd.randrange(4, 28)
            im.rect(tx, ty, tx + rnd.randrange(2, 6), ty + 1, shade(gfx_fitter.STONE, 0.9))
    return im


def pier_plate():
    """The pier's stone with the lab's plate (gfx_fitter.site_plate: ROOM 14 / NOT BUILT, 64 to 100 over the ground)
    on it, 64 by 160 laid from the ground."""
    import gfx_fitter
    im, plate = pier(160), gfx_fitter.site_plate()
    for y in range(160 - 100, 160 - 64 + 2):
        for x in range(3, 63):
            im.px[y * 64 + x] = list(plate.px[y * 64 + x])
    return im


def houses_upper():
    """The houses over the square's south side (map_secondfix THE SKY OVER THE SQUARE, HOUSES): MAP08's houses (AJ8XS)
    from the sky's edge at 512 down to the square's walls at 144, 64 by 368: its two storeys of rooms, and in its last
    16 rows, where AJ8XS has the shops' fascia, brick as the rows over it (the bond's 16 rows), so that no shop hangs
    over the square's wall."""
    import gfx_store
    st = gfx_store.street(False)
    im = Img(64, 368)
    im.px = [list(p) for p in st.px[:352 * 64]] + [list(p) for p in st.px[336 * 64:352 * 64]]
    return im


def museum_upper():
    """The museum's upper storeys over the square's west side (map_secondfix HOUSES), 64 by 368 laid from the sky's
    edge at 512 down to the museum's wall at 144 (its cornice there): MAP22's terracotta brick (gfx_square.museum's,
    clean, as look 1's AJJ1MS0), a buff cornice with dentils at the top, two tall windows one over the other in each 64
    (stone surrounds and sills, white sashes, a blind half down, the sky in the glass: AJJ1MW0's window without its
    glint), a buff string course between the storeys and a buff band at the foot. The same mirrored (m.align)."""
    import gfx_square
    from gfx_bus import mix
    stone = gfx_square.BUFF
    im = gfx_square.bricks(64, 368, gfx_square.TERRA, 2981)
    im.rect(0, 0, 64, 6, shade(stone, 1.08))                           # the cornice: its lip, its face, the dentils
    im.rect(0, 6, 64, 16, stone)
    im.rect(0, 15, 64, 16, shade(stone, 0.75))
    for x in range(2, 64, 8):
        im.rect(x, 16, x + 4, 22, shade(stone, 0.8))
    im.rect(0, 22, 64, 25, shade(gfx_square.TERRA, 0.55))              # its shadow on the brick
    im.rect(0, 178, 64, 186, shade(stone, 0.95))                       # the string course between the storeys
    im.rect(0, 178, 64, 179, shade(stone, 1.1))
    im.rect(0, 185, 64, 186, shade(stone, 0.7))
    im.rect(0, 186, 64, 188, shade(gfx_square.TERRA, 0.6))
    im.rect(0, 356, 64, 368, shade(stone, 0.9))                        # the foot band, over the museum's cornice
    im.rect(0, 356, 64, 357, shade(stone, 1.1))
    im.rect(0, 366, 64, 368, shade(stone, 0.65))
    blind = (230, 220, 188)
    white = (238, 234, 222)
    for top, bottom in ((58, 158), (214, 324)):                        # the upper window, the lower (taller)
        im.rect(14, top - 4, 50, bottom + 4, shade(stone, 0.95))       # the stone surround and its head
        im.rect(12, top - 8, 52, top - 4, shade(stone, 1.05))
        im.rect(12, top - 5, 52, top - 4, shade(stone, 0.75))
        h = bottom - top
        for y in range(top, bottom):                                   # the glass: the sky in it, darker down
            f = (y - top) / h
            for x in range(18, 46):
                im.set(x, y, mix((168, 196, 222), (70, 92, 112), min(1, f * 1.3)))
        for y in range(top, top + h * 2 // 5):                         # the blind, half down
            for x in range(18, 46):
                im.set(x, y, shade(blind, 0.9 if (y - top) % 4 == 3 else 1.0))
        im.rect(18, top + h * 2 // 5 - 1, 46, top + h * 2 // 5 + 1, shade(blind, 0.7))
        im.rect(31, top, 33, bottom, white)                            # the sashes: white paint
        im.rect(18, top + h // 2 - 1, 46, top + h // 2 + 1, white)
        im.frame(18, top, 46, bottom, white, 1)
        im.rect(12, bottom + 4, 52, bottom + 8, shade(stone, 1.05))    # the sill
        im.rect(12, bottom + 7, 52, bottom + 8, shade(stone, 0.75))
        im.rect(14, bottom + 8, 50, bottom + 10, shade(gfx_square.TERRA, 0.6))
    return im


def make_second(out):
    out["textures/AJ29QW.png"] = houses_upper().png()                 # the houses over the square (2026-12-11)
    out["textures/AJ29QM.png"] = museum_upper().png()
    out["textures/AJ29PT.png"] = pier(128).png()
    out["textures/AJ29PL.png"] = pier_plate().png()
    out["textures/AJ29HA.png"] = hoarding(True, 2925).png()
    out["textures/AJ29HB.png"] = leaning_plank(hoarding(False, 2926), 2927).png()
    out["textures/AJ29DP.png"] = downpipe().png()
    out["flats/AJ29DG.png"] = drain().png()
    out["textures/AJ29KS.png"] = kiosk_shutter().png()


# --- the night's work (stage 2) -----------------------------------------------------------------------------------
TYPE = (34, 34, 50)                     # a typewriter's ribbon (as gfx_look22_3.TYPE)
SHEET = (240, 236, 222)


def strip(wall, rows):
    """A strip 32 wide of a wall picture 64 wide (`wall`: an Img), its rows `rows` (a range)."""
    im = Img(32, len(rows))
    im.px = [list(wall.px[y * 64 + x]) for y in rows for x in range(32)]
    return im


def walls():
    """This level's walls where its plates hang: the hall's (AJHW2, 336), the gallery's (AJHS2, 176: its top 76 rows
    over its bottom 100, as gfx.hall_walls makes it) and the fitting shop's (MAP08's showroom, AJ8SH<look>)."""
    import os
    import gfx_store
    hall = gfx.hall_walls({})[2][0]
    gallery = Img(64, 176)
    gallery.px = [list(p) for p in hall.px[:76 * 64]] + [list(p) for p in hall.px[(336 - 100) * 64:]]
    shop = gfx_store.showroom((os.environ.get("AJAR_STORE") or "3").replace("0", ""))
    return hall, gallery, shop


def plates(out):
    import gfx_fitter as GF
    hall, gallery, shop = walls()
    # the patterns' tags: the shop's (plain) over the bench's end, 44..92 over the floor (12..60 over the bench at 32)
    out["textures/AJ29P0S.png"] = GF.tag_on(strip(shop, range(128)), 0, 128 - 60, 128 - 12).png()
    out["textures/AJ29P1H.png"] = GF.tag_on(strip(hall, range(336)), 1, 336 - 62, 336 - 14).png()
    out["textures/AJ29P2G.png"] = GF.tag_on(strip(gallery, range(176)), 2, 176 - 62, 176 - 14).png()
    # the bays' plates, on the dado
    out["textures/AJ29B0G.png"] = GF.bay_on(strip(gallery, range(176)), 0, 176 - 64, 176 - 8).png()
    out["textures/AJ29B2H.png"] = GF.bay_on(strip(hall, range(336)), 2, 336 - 64, 336 - 8).png()
    out["textures/AJ29B1L.png"] = GF.bay_on(strip(hall, range(336)), 1, 336 - 64, 336 - 8).png()


def rack_front():
    """A stand of the fitters' rack between two posts, 64 by 72 (row 0 at 72 over the floor): a padded rail on two
    brackets from the posts, at 56..64 (as AJNSTR's), and a kick rail at the foot, where a door's foot stands."""
    import gfx_night as GN
    im = Img(64, 72, (0, 0, 0, 0))
    wood = GN.WOOD
    im.rect(0, 8, 64, 14, shade(wood, 1.1))                            # the rail
    im.rect(0, 6, 64, 9, GN.PAD)                                       # its felt pad
    im.rect(0, 14, 64, 15, shade(wood, 0.6))
    for x0 in (0, 58):                                                 # the brackets on the posts
        im.rect(x0, 8, x0 + 6, 26, shade(wood, 0.8))
        im.rect(x0 + (0 if x0 else 5), 8, x0 + (1 if x0 else 6), 26, shade(wood, 0.55))
    im.rect(0, 62, 64, 72, shade(wood, 0.95))                          # the kick rail
    im.rect(0, 62, 64, 63, shade(wood, 1.2))
    im.rect(0, 71, 64, 72, shade(wood, 0.6))
    return im


ORDER = ["THE INSTITUTE", "WORKS ORDER", "SAFE DEPOSIT, HIGH STREET", "THREE LINES, BEFORE THE 14TH",
         ("GALLERY TO SHOP", "PLAIN"), ("HALL TO GALLERY", "BLUE"), ("LOBBY TO HALL", "RED"),
         "A BLANK IS CUT AT ITS PATTERN", "AND HUNG IN ITS BAY", "VAULT TIME LOCK OPENS 11.45 A.M."]
SHEET_SCALE = 1 / 3                     # (map29.zs Map29Sheet): 204 by 152 drawn, 68 by 51 on the wall
SHEET_W, SHEET_H = 204, 152             # (192 by 130 until 2026-12-10: the time lock's line, 191 wide, did not fit)


def typed(im, s, x, y, seed, scale=1):
    """s typed at (x, y): every letter struck a little harder or softer."""
    rnd = random.Random(seed)
    for n, ch in enumerate(s):
        if ch == " ":
            continue
        f = rnd.uniform(0.0, 0.35)
        c = tuple(int(a + (b - a) * f) for a, b in zip(TYPE, SHEET))
        gfx.digit(im, ch, x + n * 6 * scale, y + rnd.choice((0, 0, 0, 1)) * (scale == 1), c, scale)


def order_sheet():
    """The fitters' works order: a typed sheet, two drawing pins, the Institute's round stamp in violet."""
    W, H = SHEET_W, SHEET_H
    im = Img(W, H, (0, 0, 0, 0))
    im.rect(0, 0, W - 3, H - 3, SHEET)
    im.noise(3, 2981)
    for x in range(0, W - 3):                                          # the paper's edge, a little grey
        im.set(x, 0, shade(SHEET, 0.86))
        im.set(x, H - 4, shade(SHEET, 0.8))
    for y in range(0, H - 3):
        im.set(0, y, shade(SHEET, 0.86))
        im.set(W - 4, y, shade(SHEET, 0.8))
    for x, y in ((8, 6), (W - 12, 6)):                                 # drawing pins
        im.disc(x, y, 3, (196, 160, 64))
        im.set(x - 1, y - 1, (240, 220, 150))

    def centred(s, y, seed, scale=1):
        typed(im, s, (W - 3 - (len(s) * 6 - 1) * scale) // 2, y, seed, scale)

    y = 9
    centred(ORDER[0], y, 1)
    y += 9
    centred(ORDER[1], y, 2, 2)
    y += 14
    im.rect(20, y, W - 23, y + 1, TYPE)                                # a typed rule
    y += 5
    for k, line in enumerate(ORDER[2:]):
        if isinstance(line, tuple):
            typed(im, line[0], 12, y, 10 + k)
            typed(im, line[1], W - 3 - 12 - (len(line[1]) * 6 - 1), y, 20 + k)
            for x in range(12 + len(line[0]) * 6 + 2, W - 3 - 14 - len(line[1]) * 6, 4):   # a dotted leader
                im.set(x, y + 4, shade(TYPE, 1.6))
        else:
            centred(line, y, 10 + k)
        y += 9 if k not in (1, 4, 6) else 13
    sx, sy = W - 30, H - 19                                            # the stamp, struck askew (under the last line)
    violet = (86, 66, 150)
    import math
    for yy in range(sy - 15, sy + 16):
        for xx in range(sx - 15, sx + 16):
            d = math.hypot(xx + 0.5 - sx, yy + 0.5 - sy)
            if 12 <= d <= 14 or 8.5 <= d <= 9.5:
                p = im.px[yy * W + xx]
                if len(p) == 4 and p[3] > 200:
                    im.set(xx, yy, tuple(int(a * 0.45 + b * 0.55) for a, b in zip(p[:3], violet)))
    return im


def stop_faces(out):
    """The stop's post in the square (look 1's, as MAP28 draws it THEN: AJJSE0) at each minute of STEPS."""
    import gfx_look22
    look1 = gfx_look22.module(1)
    for k, v in enumerate(STEPS):
        name = "AJ2J" if k < 26 else "AJ2N"
        im, grab = look1.s_stand(hm=(v // 60, v % 60))
        out[f"sprites/{name}{chr(65 + k % 26)}0.png"] = im.png(grab=grab)


def make_night(out):
    plates(out)
    out["textures/AJ29RK.png"] = rack_front().png()
    out["sprites/AJ2VA0.png"] = order_sheet().png(grab=(SHEET_W // 2, SHEET_H))
    stop_faces(out)
