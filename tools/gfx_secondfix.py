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
  textures/AJ29WJ   the well stair's sides and risers, 64 by 24: AJSTEEL's plate (gfx.py) with a joint every 24, the
                    stair's rise (one row of plate, so every step's piece stands in the same phase), so that the joints run level through all the steps and one is at each step's top
                    (2026-12-16; AJSTEEL's every 32 stood at another height on every step).

The morning (stage 1: src/zscript/map29.zs):
  sprites AJ2A, AJ2B  a street clock's face, the night lab's (gfx_night.clock "going": the dial lit from inside, its
                    glow on the wall), one frame for each minute of STEPS: AJ2A A..Z the first 26, AJ2B A.. the rest
  sprites AJ2C, AJ2D  the same faces without the glow, a brass rim: the lobby's clock, laid over the painted dial of AJ29CK
  sprites AJ2EA0    a bar of the gate, fallen (a flat sprite on the ground)
  sprites AJ3N, AJ3Y  the market hall's clock (MAP29, MAP30 NOW), the same hours, four times as fine (market_face)
  textures/AJ29TL   the plates beside the strongroom door, 128 by 336 (MAP01's hall wall, as AJ29CK): two brass plates,
                    TIME LOCK / OPENS 11.45 A.M. (the morning's time: the clocks stand at 23.50, ten to midnight) at 104..76
                    over the floor (the plate under it, from 2026-12-10, went with the benches' waits)
  sprites AJ2GA0    the board on the porch's pier, VAULT OPENS / 11.45 A.M. in the sign's gilt on black (as AJ29S1),
                    a wall sprite (map29.zs Map29Board) drawn 256 by 112 and scaled to 128 by 56
  textures/AJ29W1   the department store's show window (MAP08's front, look 3, as AJ8YB3: its upper windows as there)
                    with its holland blind down for the night: buff linen, a wooden lath and a ring pull at its foot
  textures/AJ29W2   the same, its blind stopped short of the sill: the display's floor and the feet of what stands on
                    it in the dark slot under the lath. Both laid by their place in the world (m.align): 64 wide and
                    the same mirrored, so nothing slants and nothing is lettered (shop_window)
  textures/AJ29BO   a door of bus 10 with its blind up, 64 by 96 (an upper, from the lintel down): the bus's folding door
                    shut, two leaves in its red with a pane each, the blind rolled up under the lintel (2026-12-11)
  textures/AJ29FA   the first-aid post on the forecourt's west wall, 64 by 640 (MAP08's houses, AJ8XS, laid from the sky's
                    edge at 512): a brick pier instead of the shop's shutter, the FIRST AID plate on the shutter's box over
                    the niche (its mouth 40..120 over the ground)
  textures/AJ29SP   the dock's opened crate, its face 64 by 48: planks (as AJWOOD), SPORTING / DEPT stencilled
  flats/AJ29CO      the same crate opened, from above: straw and paper in it, the lid gone

The night's work (stage 2: the door puzzle, tools/map_secondfix.py THE NIGHT'S WORK; the lab's drawings, gfx_fitter):
  textures/AJ29P1H  RED's pattern's tag (gfx_fitter.tag_on: a paper tag, the colour daubed on it) on a strip 32 wide
                    of the hall's wall (MAP01's, 336), on the dado at 14..62 over the floor (the fourth version: at 201)
  textures/AJ29P4X  YELLOW's pattern's tag on the night room's wall (AJXW2), in X2 (the fourth version)
  textures/AJ29B4P  frame b's brass plate (gfx_fitter.bay_on, YELLOW) on the auditorium's wall (AJYG1)
  textures/AJ29NM   the staff passage's end wall, STAFF / TO THE MARKET / LOCKED IN MARKET HOURS in the safe deposit's
                    lettering
  textures/AJ29NR   the roof stair's plate (stage 3, 2026-12-16): 160 of the lobby's north wall with a board STAFF / TO
                    THE ROOF in the same lettering at twice its size, 86..118 over the floor (roof_sign)
  textures/AJ29SR   the staff door from the passage, 96 by 96: a service door (wood, panels, push plate, lever)
                    (until 2026-12-14 also the shop's and the gallery's tags and the bays' plates, AJ29<P|B><c><w>)
  textures/AJ29PR   the two piers on the safe deposit's front (behind the hall's pattern and the gallery's bay): AJ29SF
                    without its windows
  sprites/AJ2VA0    the fitters' works order, typed, pinned over the fitters' bench in the fitting shop: a wall sprite
                    (map29.zs Map29Sheet) drawn at three times its size (288 by 156) and scaled to 96 by 52: since
                    2026-12-11 a job table, each door with the pattern it is cut at and the bay it is hung in, the way in
                    by the roof lantern, the time lock (order_sheet)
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
                    it, the iron in it bent out (HA: the gap at its right as seen from the street; HB at its left; the
                    scaffold board painted leaning on HB until 2026-12-11 is a body now, AJ29SB)
  textures/AJ29DP   the light well's downpipe, 64 by 128 (a body 12 across: its faces show the first 12 columns): cast
                    iron painted black-green, round, a bracket ring every 64
  flats/AJ29DG      the drain at the downpipe's foot: an iron gully grating over dark water
  textures/AJ29KS   NOW's kiosk's roller shutter, rusted and half fallen out of its box, 64 by 40 (masked: hung from the
                    doorway's lintel, down to 36 at the west end and 20 at the east; under it the doorway, open)

The way in told by things, small mends (2026-12-11):
  sprites AJ29A0, AJ29B0  the fitters' trail board, DOORS / BY THE ROOF and an arrow pointing left, on two posts, and
                    its back (map29.zs Map29Notice args[0] 4, 5): drawn 256 by 100 and the posts 100, shown at 0.4
                    (trail_board)
  flats/AJ29WN, AJ29WE  the plank walk on the roof: two scaffold boards side by side, running north-south and
                    east-west, drawn for the walk's own place on the grid (duckboards)
  textures/AJ29SB, AJ29SE  the scaffold board stood against the hoarding: its face and its edge, 16 by 128 (scaffold_board)
  sprites AJ29C0, AJ29D0  the light well's bulkhead lamp, lit and out (map29.zs Map29Bulkhead), drawn 60 by 42 at three
                    times; AJ29E0 its top (a flat sprite), AJ29F0 its ends (bulkhead, bulkhead_top, bulkhead_end)
  sprites AJ29G0    its light's pool on the well's floor, 128 across, added to the floor (map29.zs Map29Pool; light_pool)
  sprites AJ29K0, AJ29L0, AJ29M0  the same fitting of brass, its top, its ends (map29town.zs Map29CageLamp, args[0] 1)
  flats AJ29ZF, AJ29ZG, textures AJ29ZR, AJ29ZM  the stair up to NOW's night room: the treads and the risers of its
                    runner and of the stone beside it (night_stair)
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
DIGITS.setdefault("'", ("010", "010", "000", "000", "000"))         # (FITTERS' YARD, the stage 2 board)
DIGITS.setdefault("W", ("10001", "10001", "10101", "11011", "10001"))
DIGITS.setdefault(",", ("000", "000", "000", "010", "100"))

# The minutes a clock of the morning shows, in order (src/zscript/map29.zs Map29.MinuteOf): 23.50, the night's, then
# from 0.00 to 11.45 every quarter of an hour, the wait on the bench
STEPS = [23 * 60 + 50] + [15 * k for k in range(48)]

TIME_LOCK_PLATE = ("TIME LOCK", "OPENS 11.45 A.M.")
# (PLEASE WAIT / ON THE PORCH, a second plate under it from 2026-12-10, went with the benches' waits: the fourth version)
PORCH_BOARD = ("VAULT OPENS", "11.45 A.M.")            # the board on the porch's pier (sprite AJ2GA0)
STAFF_SIGN = ("STAFF", "TO THE MARKET", "LOCKED IN", "MARKET HOURS")                 # the staff passage's sign (the fourth version), as SAFE DEPOSIT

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


MARKET_PX = 4           # the market hall's clock: its picture this many times the lobby's face (40), its actor's scale so less


def _market_dial(cache=[]):
    """The market clock without its hands, 160 by 160: 3 by 3 samples a point (so that the rim is round and smooth at
    the size it hangs), as lists [r, g, b, a]. From outside in: its shadow on the wall below it, the brass rim (round
    in section, lit from above), a dark bezel, the dial with the rim's shade along its top, the minutes' ticks, the
    hours' bars, the quarters' longer and wider."""
    import math
    if cache:
        return cache[0]
    N = 40 * MARKET_PX
    c0 = N / 2 - 0.5
    brass, ink = (168, 130, 54), (30, 28, 26)

    def at(x, y):
        dx, dy = x - c0, y - c0
        d = math.hypot(dx, dy)
        if d > 72:
            s = math.hypot(dx - 2, dy - 5)
            return (18, 14, 12, 0.5 * min(1.0, (75 - s) / 4)) if s < 75 else (18, 14, 12, 0.0)
        a = math.atan2(dx, -dy)
        if d > 63:                                                  # the rim
            n = (d - 67.5) / 4.5                                    # -1 its inner edge, 1 its outer
            lit = 0.95 + 0.5 * n * math.cos(a + 0.5) + 0.22 * (1 - n * n)
            return shade(brass, max(0.45, min(1.5, lit))) + (1.0,)
        if d > 61:
            return (46, 36, 22, 1.0)
        k = round(a / (math.pi / 30)) % 60                          # the marks, by the nearest minute
        b = k * math.pi / 30
        along, across = dx * math.sin(b) - dy * math.cos(b), abs(dx * math.cos(b) + dy * math.sin(b))
        long, half = (40, 2.8) if k % 15 == 0 else (46, 1.8) if k % 5 == 0 else (54, 0.6)
        if long <= along <= 58 and across <= half:
            return ink + (1.0,)
        return shade((240, 236, 222), 1.0 - 0.22 * max(0.0, (math.hypot(dx - 1, dy - 5) - 55) / 11)) + (1.0,)

    px = [_mean([at(x + (i - 1) / 3, y + (j - 1) / 3) for i in range(3) for j in range(3)]) for y in range(N) for x in range(N)]
    cache.append(px)
    return px


def _mean(s):
    """The samples' colour, weighed by how solid each is, and their mean alpha."""
    a = sum(v[3] for v in s)
    if a <= 0:
        return [18, 14, 12, 0]
    return [int(sum(v[i] * v[3] for v in s) / a) for i in range(3)] + [int(round(255 * a / len(s)))]


def market_face(v):
    """The market hall's clock at minute v (Vadim, 2026-12-25, MAP30: "problem with the clock"; until then indoor_face,
    40 pixels blown up three times): the lobby clock's face drawn at MARKET_PX times its size."""
    import math
    import gfx_clock
    N = 40 * MARKET_PX
    c0 = N / 2 - 0.5
    im = Img(N, N, (0, 0, 0, 0))
    im.px = [list(p) for p in _market_dial()]
    ah, am = gfx_clock.angles((v // 60, v % 60))
    hands = ((ah, 35, 3.4, 2.6), (am, 53, 2.4, 1.5))                # angle, length, half its width at the boss, at the tip

    near = [(math.sin(a), math.cos(a), n) for a, n, _, _ in hands]

    def on(x, y):
        for a, n, w0, w1 in hands:
            along, across = x * math.sin(a) - y * math.cos(a), abs(x * math.cos(a) + y * math.sin(a))
            if -9 <= along <= n and across <= w0 + (w1 - w0) * max(0.0, along) / n:
                return True
        return False

    for y in range(N):
        for x in range(N):
            dx, dy = x - c0, y - c0
            if not any(-13 <= dx * sa - dy * ca <= n + 4 and abs(dx * ca + dy * sa) <= 8 for sa, ca, n in near):
                continue                                            # (clear of both hands, their shadows and the boss)
            p = im.px[y * N + x]
            S = [((i - 1) / 3, (j - 1) / 3) for i in range(3) for j in range(3)]
            dark = sum(on(dx + i - 1.5, dy + j - 2.5) for i, j in S) / 9            # the hands' shadow on the dial
            hand = sum(on(dx + i, dy + j) for i, j in S) / 9
            red = sum(math.hypot(dx + i, dy + j) <= 4.5 for i, j in S) / 9
            for i in range(3):
                q = p[i] * (1 - 0.22 * dark)
                q += ((30, 28, 26)[i] - q) * hand
                p[i] = int(q + ((190, 44, 34)[i] - q) * red)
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


BUS_RED = (204, 36, 30)         # bus 10 THEN, livery E: gfx_dayreturn.FRESH
BUS_RUBBER = (26, 26, 28)       # gfx_bus.RUBBER
BUS_STEEL = (176, 178, 182)     # the bumpers' steel (gfx_dayreturn.bus)
BLIND_SLAT = (150, 142, 120)    # the blind's slats, rolled up (AJNSHT's buff)


def blind_up():
    """A door of bus 10 with its blind up (Vadim's fourth play, 2026-12-11, of the dark panel with two brown squares:
    "what are those pictures on the doors"): the bus's own folding door, shut, as one sees it by day from the stop. 64
    by 96, an upper laid from the lintel down to the ground (map29.zs swaps the blind's slats AJNSHT for it in the
    morning). Rows 0..6 the blind rolled up under the lintel; the dark steel frame round the door; two leaves in the
    bus's red meeting at a black rubber seal, each with one tall pane in its upper two thirds drawn as the bus's side
    windows are (gfx_dayreturn.clean_window: the day sky in the glass, its glint, a rubber gasket with rounded
    corners), a vertical grab handle beside the seal on its own bracket, a pressed panel under the pane, a steel kick
    plate at the foot and the rubber sweep under it. Each part a body: lit along its top and left edge, shaded along
    its bottom and right, as the bus's panels are."""
    rnd = random.Random(2953)
    W, H = 64, 96
    frame_c = (58, 60, 66)
    im = Img(W, H, frame_c)
    # the blind, rolled up under the lintel: a drum of slats, lit on top, in shadow under
    for y, f in enumerate((0.55, 0.85, 1.0, 0.95, 0.8, 0.62, 0.42)):
        for x in range(W):
            im.set(x, y, shade(BLIND_SLAT, f * (0.93 if x % 8 == 0 else 1)))
    # the door's frame: dark steel, its inner edge lit on the left and top, shaded on the right
    im.rect(0, 7, W, 9, frame_c)
    im.rect(0, 9, W, 10, shade(frame_c, 0.6))                         # the lintel's shadow on the leaves' heads
    for x, f in ((0, 0.8), (1, 1.25), (62, 1.15), (63, 0.7)):
        im.rect(x, 7, x + 1, H, shade(frame_c, f))
    # the two leaves, x 2..30 and 33..61, the seal between them
    for x1, x2, hinge_left in ((2, 31, True), (33, 62, False)):
        im.rect(x1, 10, x2, H - 2, BUS_RED)
        for y in range(10, H - 2):                                     # a faint fall of light down the leaf
            for x in range(x1, x2):
                p = im.px[y * W + x]
                im.set(x, y, shade(p[:3], 1.04 - 0.08 * (y - 10) / (H - 12)))
        im.rect(x1, 10, x2, 11, shade(BUS_RED, 1.25))                  # the leaf's head, lit
        im.rect(x1, 10, x1 + 1, H - 2, shade(BUS_RED, 1.18))           # its left edge, lit
        im.rect(x2 - 1, 10, x2, H - 2, shade(BUS_RED, 0.62))           # its right edge, in shadow
        if hinge_left:                                                 # the hinge posts at the frame
            for y in (16, 50, 80):
                im.rect(x1, y, x1 + 2, y + 5, (96, 98, 104))
                im.set(x1, y, (150, 152, 158))
        else:
            for y in (16, 50, 80):
                im.rect(x2 - 2, y, x2, y + 5, (96, 98, 104))
                im.set(x2 - 1, y + 4, (40, 40, 44))
        # the pane: away from the seal by the handle's room, the gasket round it, the day's sky in the glass
        px1, px2 = (x1 + 4, x2 - 7) if hinge_left else (x1 + 7, x2 - 4)
        py1, py2 = 15, 60
        im.rect(px1 - 2, py1 - 2, px2 + 2, py2 + 2, BUS_RUBBER)
        for cx, cy in ((px1 - 2, py1 - 2), (px2 + 1, py1 - 2), (px1 - 2, py2 + 1), (px2 + 1, py2 + 1)):
            im.set(cx, cy, BUS_RED)                                    # its rounded corners
        im.rect(px1 - 2, py2 + 2, px2 + 2, py2 + 3, shade(BUS_RED, 1.15))   # the sill's light under the gasket
        for y in range(py1, py2):
            f = (y - py1) / (py2 - py1)
            for x in range(px1, px2):
                c = tuple(int(a + (b - a) * min(1, f * 1.4)) for a, b in zip((150, 190, 222), (60, 80, 98)))
                im.set(x, y, c)
        for k in range(px2 - px1 - 3):                                 # the glint, as the side windows'
            im.set(px1 + 2 + k, py1 + 3 + k // 2, (226, 236, 244))
            im.set(px1 + 2 + k, py1 + 4 + k // 2, (190, 210, 228))
        # the pressed panel under the pane: a sunk rectangle, its upper and left edge in shadow, lower and right lit
        qx1, qx2, qy1, qy2 = px1 - 1, px2 + 1, 66, 82
        im.rect(qx1, qy1, qx2, qy1 + 1, shade(BUS_RED, 0.7))
        im.rect(qx1, qy1, qx1 + 1, qy2, shade(BUS_RED, 0.72))
        im.rect(qx1, qy2 - 1, qx2, qy2, shade(BUS_RED, 1.2))
        im.rect(qx2 - 1, qy1, qx2, qy2, shade(BUS_RED, 1.15))
        # the kick plate: brushed steel, lit at its top edge, its screws, a scuff or two
        im.rect(x1, 84, x2, H - 2, BUS_STEEL)
        im.rect(x1, 84, x2, 85, (222, 224, 228))
        im.rect(x1, H - 3, x2, H - 2, shade(BUS_STEEL, 0.7))
        for y in range(86, H - 3, 2):
            for x in range(x1, x2):
                if rnd.random() < 0.35:
                    im.set(x, y, shade(BUS_STEEL, 0.92))
        for sx in (x1 + 2, x2 - 3):
            for sy in (86, H - 5):
                im.set(sx, sy, (110, 112, 116))
        for _ in range(3):
            sx, sy = rnd.randrange(x1 + 3, x2 - 6), rnd.randrange(87, H - 4)
            for k in range(rnd.randrange(3, 7)):
                im.set(sx + k, sy, (140, 142, 146))
        # the grab handle beside the seal: a chrome bar on two brackets, lit on its left, a shadow on the leaf right of it
        hx = x2 - 5 if hinge_left else x1 + 3
        im.rect(hx, 24, hx + 2, 74, (196, 200, 206))
        im.rect(hx, 24, hx + 1, 74, (238, 240, 244))
        im.rect(hx + 2, 26, hx + 3, 76, shade(BUS_RED, 0.55))
        for by in (22, 74):
            im.rect(hx - 1, by, hx + 3, by + 3, (120, 122, 128))
            im.rect(hx - 1, by, hx + 3, by + 1, (180, 182, 188))
    # the seal: two lips of black rubber where the leaves meet
    im.rect(31, 10, 33, H - 2, BUS_RUBBER)
    im.rect(31, 10, 32, H - 2, (44, 44, 48))
    # the rubber sweep under the leaves, the step's edge
    im.rect(2, H - 2, 62, H, (20, 20, 22))
    # a faint even grain, as the new bus's panels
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


def on_posts(board, posts, behind, at=POSTS_AT, w=8):
    """A notice's board (128 by 64) on two posts `posts` long under it, down to the floor: a board that stands, not one
    that hangs in the air over a rail. `behind`: the posts' whole length is seen (the battens run down as the posts);
    from the front they show under the board only. `at`, `w`: the posts' left edges and width (a bigger drawing)."""
    W, H = board.w, board.h
    im = Img(W, H + posts, (0, 0, 0, 0))
    for y in range(H):
        for x in range(W):
            im.px[y * W + x] = list(board.px[y * W + x])
    e = max(1, w // 8)
    for x in at:
        y0 = 2 if behind else H
        im.rect(x, y0, x + w, H + posts, POST)
        for k in range(1, w - 1, max(2, w // 4)):                      # the grain down the post
            im.rect(x + k, y0, x + k + 1, H + posts, shade(POST, 0.9))
        im.rect(x, y0, x + e, H + posts, shade(POST, 0.78))           # its shaded edge
        im.rect(x + w - e, y0, x + w, H + posts, shade(POST, 1.15))
        im.rect(x, H + posts - 3 * e, x + w, H + posts, shade(POST, 0.6))     # its foot on the floor
        if not behind:
            im.rect(x, H, x + w, H + 2 * e, shade(POST, 0.55))         # the board's shadow on it
    return im


# The fitters' trail (2026-12-11): the same board, DOORS / BY THE ROOF with a painted arrow, on two posts, at the safe
# deposit's porch, the archway to the houses' yard and the foot of the stair to the roofs (map_secondfix.TRAIL; map29.zs
# Map29Notice args[0] 4, its back 5). Drawn at 2.5 times its size (256 by 100, the posts 100 more) and shown at 0.4:
# a board 102 by 40 on posts 40 high, its letters 6 high as the notice's. The arrow points to the drawing's left: each
# board stands so that the way on is on the left of whoever reads it.
TRAIL_K = 2.5                           # drawn at this many times its size on the wall
TRAIL_W, TRAIL_H, TRAIL_POSTS = 256, 100, 100
TRAIL_POSTS_AT = (34, 202)              # the posts' left edges, 20 wide (8 on the wall)
TRAIL_WORDS = ("DOORS", "BY THE ROOF")


def trail_board(back=False):
    """DOORS / BY THE ROOF and an arrow pointing left, stencilled in the notice's dark red on its cream paint (notice),
    the board's wooden edge showing, four screws; on two posts. `back`: bare horizontal planks on two battens that run
    down as the posts, nothing written."""
    W, H, k = TRAIL_W, TRAIL_H, TRAIL_K
    if back:
        im = Img(W, H, (122, 86, 54))
        rnd = random.Random(2931)
        for y0 in range(0, H, 20):                                     # planks 8 high on the wall
            for y in range(y0, min(H, y0 + 20)):
                for x in range(W):
                    im.set(x, y, shade((122, 86, 54), rnd.uniform(0.94, 1.04) * (0.9 if (x + 3 * y0) % 37 < 2 else 1.0)))
            im.rect(0, y0, W, y0 + 1, (92, 62, 38))
            im.rect(0, y0 + 1, W, y0 + 2, (140, 102, 66))
        im.frame(0, 0, W, H, (70, 48, 30), 4)
        im = on_posts(im, TRAIL_POSTS, True, TRAIL_POSTS_AT, 20)      # the battens run down as the posts
        for x in TRAIL_POSTS_AT:
            for y in (12, H - 14):                                     # bolts through batten and board
                im.disc(x + 10, y, 2, (70, 66, 60))
                im.set(x + 9, y - 1, (120, 116, 108))
        return im
    im = Img(W, H, CREAM)
    im.noise(5, 2932)
    rnd = random.Random(2933)
    for _ in range(46):                                                # the paint worn here and there
        x, y = rnd.randrange(8, W - 16), rnd.randrange(8, H - 6)
        im.rect(x, y, x + rnd.randint(3, 14), y + rnd.randint(1, 2), shade(CREAM, rnd.uniform(0.86, 0.93)))
    for y in range(8, H - 8, 20):                                      # the planks' joints under the paint
        im.rect(8, y + 19, W - 8, y + 20, shade(CREAM, 0.88))
    im.frame(0, 0, W, H, (96, 70, 44), 7)                              # the board's edge, the wood showing
    im.frame(7, 7, W - 7, H - 7, shade(CREAM, 0.8), 2)
    for x, y in ((15, 15), (W - 16, 15), (15, H - 16), (W - 16, H - 16)):     # screws
        im.disc(x, y, 3, (90, 86, 80))
        im.rect(x - 2, y, x + 3, y + 1, (60, 56, 52))
    ink = Img(W, H, (0, 0, 0, 0))                                      # the stencil: words, then the arrow
    for n, line in enumerate(TRAIL_WORDS):
        text(ink, line, (W - (len(line) * 6 - 1) * 3) // 2, 14 + 22 * n, STENCIL, 3)
    tip, base, cy = 46, 84, 74                                         # the arrow, pointing left
    for x in range(tip, base):
        h = (x - tip) * 15 // (base - tip)
        ink.rect(x, cy - h, x + 1, cy + h + 1, STENCIL)
    ink.rect(base, cy - 5, 212, cy + 6, STENCIL)
    for x, y in ((base - 1, cy - 5), (base - 1, cy + 5)):              # the stencil's bridges at the head's root
        ink.set(x, y, (0, 0, 0, 0))
    for y in range(H):                                                 # sprayed: a little uneven, the board's grain through it
        for x in range(W):
            p = ink.px[y * W + x]
            if p[3]:
                im.set(x, y, shade(STENCIL, rnd.uniform(0.88, 1.06) * (0.93 if im.px[y * W + x][0] < CREAM[0] - 12 else 1.0)))
    return on_posts(im, TRAIL_POSTS, False, TRAIL_POSTS_AT, 20)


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


def well_stair_side():
    """AJ29WJ: the well stair's side (map_secondfix.safe_deposit), 64 by 24: one plate's height, the steps' rise. The
    steps rise 24 each and their sides and risers are lower textures hung from each step's top, so its joint at row 0
    stands at the same heights in the world on every step (at each step's top: its nosing's edge) and on the landing's side; laid by place along
    the stair (m.align). AJSTEEL's plate and its joint's colour (gfx.py), the plate's edge under each joint lit."""
    im = Img(64, 24, (176, 182, 190))
    im.noise(4, 60)
    im.rect(0, 0, 64, 1, (120, 126, 134))
    im.rect(0, 1, 64, 2, (190, 196, 204))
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
    out["textures/AJ29WJ.png"] = well_stair_side().png()

    # --- the morning (stage 1) -------------------------------------------------------------------------------------
    import gfx_night as GN
    for k, v in enumerate(STEPS):
        a, b = ("AJ2A", "AJ2C") if k < 26 else ("AJ2B", "AJ2D")
        L = chr(65 + k % 26)
        out[f"sprites/{a}{L}0.png"] = GN.clock(v, "going").png(grab=(20, 40))
        out[f"sprites/{b}{L}0.png"] = indoor_face(v).png(grab=(20, 40))
        out[f"sprites/{'AJ3N' if k < 26 else 'AJ3Y'}{L}0.png"] = market_face(v).png(grab=(20 * MARKET_PX, 40 * MARKET_PX))

    im = hall(336)                                                     # a brass plate: TIME LOCK / OPENS 11.45 A.M. at 104..76
    plate = (182, 150, 78)                                             # over the floor (over the rail; 108 wide, as when a second
    for y0, lines in ((232, TIME_LOCK_PLATE),):                        # plate hung under it, 2026-12-10..13)
        im.rect(9, y0 - 1, 119, y0 + 29, (60, 46, 30))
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


MUSEUM_WINDOWS = ((58, 158), (214, 324))        # museum_upper's two windows: their glass's top and bottom rows


def museum_upper_now(boarded=(), broken=(), seed=2990):
    """The museum's upper storeys forty years on (task square-now, 2026-12-13: MAP22's and MAP10's square NOW, the
    table THEN -> NOW in tools/square22.py), derived from museum_upper() as the town's other NOW fronts are from
    theirs (gfx_square's aged walls, gfx_depot's NOW bays): the same storeys, then grime (soot under the cornice, rain
    streaks from the coping and the sills, damp at the foot, the brick darker in soft patches), the windows dead (no
    sky in the glass: dark, a dull glint at most; the blinds gone grey and torn; the sashes' paint gone grey, flaking),
    `boarded` ((window, ...): 0 the upper, 1 the lower) boarded over with weathered planks nailed across, `broken`
    (window, ...) a pane broken through to the dark room. Laid by its place, as AJ29QM (m.align): 64 wide."""
    import gfx_depot
    import gfx_square
    from gfx_bus import blend, mix
    rnd = random.Random(seed)
    im = museum_upper()
    w, h = im.w, im.h
    brick = gfx_square.TERRA
    stone = shade(gfx_square.BUFF, 0.82)
    for y in range(h):                                                 # the brick and stone darker, in soft patches
        for x in range(w):
            p = im.px[y * w + x]
            f = 0.74 + 0.1 * gfx_depot.smooth(x, y, 24, 30, seed, w)
            c = mix((p[0] * f, p[1] * f, p[2] * f), (58, 52, 46), 0.14)     # forty years of the town's smoke
            im.px[y * w + x] = [int(c[0]), int(c[1]), int(c[2]), 255]
    for y in range(25, 70):                                            # soot under the cornice
        for x in range(w):
            blend(im, x, y, (34, 30, 28), 0.35 * (1 - (y - 25) / 45))
    grey, sash = (104, 100, 92), (132, 128, 118)
    for n, (top, bottom) in enumerate(MUSEUM_WINDOWS):
        hgt = bottom - top
        for y in range(top, bottom):                                   # the glass: dark, the room behind it unlit
            for x in range(18, 46):
                f = (y - top) / hgt
                c = mix((34, 38, 46), (14, 15, 19), min(1, f * 1.2))
                if (x + y) % 23 == 0 and y < top + hgt // 3:
                    c = shade(c, 1.5)                                  # a dull glint of the street lamps
                im.set(x, y, shade(c, rnd.uniform(0.94, 1.06)))
        drop = top + hgt * 2 // 5                                      # the blind: grey, torn along its foot
        end = drop
        for x in range(18, 46):
            end = max(drop - 16, min(drop + 4, end + rnd.choice((-3, -1, 0, 0, 1, 2))))
            for y in range(top, max(top, end)):
                im.set(x, y, shade(grey, 0.85 if (y - top) % 4 == 3 else rnd.uniform(0.92, 1.0)))
        for x, y1, y2 in ((31, top, bottom), (32, top, bottom)):      # the sashes, their paint grey and flaking
            for y in range(y1, y2):
                im.set(x, y, shade(sash, rnd.uniform(0.8, 1.05)))
        for y in (top + hgt // 2 - 1, top + hgt // 2):
            for x in range(18, 46):
                im.set(x, y, shade(sash, rnd.uniform(0.8, 1.05)))
        for x in range(18, 46):
            im.set(x, top, shade(sash, 0.9))
            im.set(x, bottom - 1, shade(sash, 0.85))
        for y in range(top, bottom):
            im.set(18, y, shade(sash, 0.9))
            im.set(45, y, shade(sash, 0.8))
        if n in broken:                                                # a pane broken through: a jagged hole
            cx, cy = 39, top + hgt * 3 // 4
            for y in range(cy - 12, cy + 12):
                for x in range(34, 45):
                    d = abs(x - cx) * 1.6 + abs(y - cy) + rnd.randrange(0, 5)
                    if d < 12:
                        im.set(x, y, (6, 6, 8))
                    elif d < 14:
                        im.set(x, y, (92, 100, 112))                       # the shards' edges catch the light
        if n in boarded:                                               # boarded over: planks across, nailed
            y = top - 2
            k = 0
            while y < bottom + 2:
                ph = rnd.randrange(9, 13)
                wood = shade(BOARD_WOOD, rnd.uniform(0.62, 0.78))
                for yy in range(y, min(bottom + 2, y + ph - 1)):
                    for x in range(16, 48):
                        im.set(x, yy, shade(wood, (0.9 if yy == y else 1.0) * rnd.uniform(0.93, 1.05)))
                for x in range(16, 48):
                    im.set(x, min(bottom + 1, y + ph - 1), (22, 20, 18))   # the gap under the plank
                for x in (18, 45):
                    im.set(x, y + ph // 2 - 1, (58, 48, 40))               # its nails, rusted
                y += ph
                k += 1
        for _ in range(3):                                             # dirt run down from the sill
            x, n_ = rnd.randrange(14, 50), rnd.randrange(16, 44)
            for k in range(n_):
                blend(im, x, bottom + 10 + k, (40, 36, 30), 0.4 * (1 - k / n_))
    for _ in range(7):                                                 # rain streaks from the coping
        x, n_ = rnd.randrange(w), rnd.randrange(30, 120)
        for k in range(n_):
            blend(im, x, 6 + k, (38, 34, 30), 0.3 * (1 - k / n_))
    for y in range(h - 40, h):                                         # damp at the foot, over the museum's cornice
        f = ((y - (h - 40)) / 40) ** 2
        for x in range(w):
            blend(im, x, y, (40, 38, 32), 0.4 * f)
    del brick, stone
    return im


MUSEUM_NOW = {"AJ29QMN": dict(seed=2990),                           # the windows dead
              "AJ29QMB": dict(boarded=(1,), broken=(0,), seed=2991),   # the lower boarded, a pane of the upper broken
              "AJ29QMC": dict(boarded=(0,), seed=2992)}                # the upper boarded


def museum_now():
    """{name: Img}: the museum's upper storeys NOW, three bays (tools/square22.py lays them by place)."""
    return {name: museum_upper_now(**kw) for name, kw in MUSEUM_NOW.items()}


# --- the square's benches as bodies, each face its own picture (task square-now, 2026-12-13) ----------------------
# The body (tools/square22.py BENCH_SEAT_H, BENCH_END_H, BENCH_BACK_H: seat 16, armrests 24, back 32; the back 8 deep,
# the ends 8 wide, the bench 128 long): a park bench of green planks on cast-iron end frames and a
# middle upright. Each picture is laid exactly (square22.lay_bench: one picture per face, no tiling); a step's lower
# texture hangs from the higher floor, so a face whose columns stand at two heights (the front line: the armrests at
# 24, the seat's edge at 16; an end: the armrest at 24, the back at 32) is drawn with each column from its own top.
# THEN fresh park green (look 1's GREEN) on black iron; NOW the paint peeled to grey wood, a plank cracked, one bare,
# rust on the iron and running from the bolts (the table: square22.TABLE).
B_SEAT, B_END, B_BACK, B_DEEP, B_ENDW = 16, 24, 32, 8, 8
B_PLANKS = ((14, 19), (20, 25), (26, 32))             # the back's planks, [from, to) in height; the gaps between
B_LENGTHS = {128: "B"}                                 # the square's and the lane's (112, "C": the forecourt's, gone
                                                       # 2026-12-16)
B_THEN_GREEN = (62, 128, 70)                           # gfx_look22_1.GREEN, the park's green
B_SEED = 3010


def b_smooth(u, v, s, seed):
    import gfx_depot
    return gfx_depot.smooth(u, v, s, s, seed, 4096)


def b_shadow(h):
    """Under the seat: deep shadow, the ground's grey at its foot."""
    return (46, 46, 48) if h == 0 else (28, 28, 30) if h == 1 else (13, 13, 14)


def b_iron(u, h, now, lit=False, seed=B_SEED, flat=False):
    """Cast iron, black-painted THEN; NOW the paint dull and the rust come through, running down a face in streaks
    (on a flat in patches)."""
    from gfx_power import h32, mix
    c = (92, 98, 102) if lit else (36, 39, 42)
    c = shade(c, 0.94 + 0.08 * h32(u, h, seed))
    if now:
        c = mix(shade(c, 1.15), (50, 44, 40), 0.5)
        r = b_smooth(u, h, 6, seed + 1) if flat else b_smooth(4 * u, h, 8, seed + 1)
        if r > 0.56:
            c = mix(c, (126, 68, 36) if h32(u, h, seed + 2) > 0.3 else (98, 52, 30), min(1.0, (r - 0.56) * 5))
    return c


def b_wood(u, rr, n, k, now, seed, bare=False, crack=None):
    """Plank k's colour at column u, its row rr from the top of n: the top edge lit, the bottom in its own shadow."""
    from gfx_power import h32, mix
    edge = 1.16 if rr == 0 else 0.8 if rr == n - 1 else 1.0
    grain = 0.95 + 0.07 * h32(u // 6 + 11 * k, rr, seed + 7)
    if not now:
        c = shade(B_THEN_GREEN, edge * grain * (0.96 + 0.06 * h32(k, 0, seed)))
    else:
        wood = shade((126, 118, 106), edge * grain * (0.94 + 0.08 * h32(k, 1, seed)))
        if (u * 7 + rr * 3 + k) % 23 == 0:
            wood = shade(wood, 0.82)                             # a dark line in the grain
        paint = b_smooth(u, 9 * k + rr, 3, seed + 3) + 0.12 * h32(u, rr + 5 * k, seed + 4)
        c = wood if bare or paint < 0.7 else shade(mix((70, 98, 66), wood, 0.25), edge)    # flakes of the green left
        if crack and crack[0] <= u < crack[1] and rr == 1 + int(2 * h32(u // 9, k, seed + 5)) % max(1, n - 2):
            c = (38, 34, 30)
    return c


def b_plank_at(h):
    """(plank index, row from its top, its rows) at height h, or None in a gap."""
    for k, (a, b) in enumerate(B_PLANKS):
        if a <= h < b:
            return k, b - 1 - h, b - a
    return None


def b_bolt(im, x, y, now):
    im.set(x, y, (150, 148, 140) if not now else (112, 72, 46))
    im.set(x, y + 1, (20, 20, 20))
    if now:
        for d in (2, 3):
            im.set(x, y + d, mix_px(im, x, y + d, (120, 66, 36), 0.6 - 0.15 * d))


def mix_px(im, x, y, c, t):
    if not (0 <= x < im.w and 0 <= y < im.h):
        return c
    p = im.px[y * im.w + x]
    return tuple(int(p[i] + (c[i] - p[i]) * t) for i in range(3))


def b_columns(w, top, h_max, paint):
    """A picture w wide and h_max high whose column u stands from height top(u) down: paint(u, h) for each pixel seen,
    the rows below the face's foot filled with the shadow."""
    im = Img(w, h_max, (13, 13, 14))
    for u in range(w):
        t = top(u)
        for r in range(h_max):
            h = t - 1 - r
            im.set(u, r, paint(u, h) if h >= 0 else b_shadow(0))
    return im


def b_back_planks(u, h, L, now, seed, face):
    """The back's planks across the bench (8 <= u < L - 8) at height h >= 14, the middle upright in their gaps."""
    mid = L // 2
    p = b_plank_at(h)
    if p is None:
        return b_iron(u, h, now) if mid - 4 <= u < mid + 4 else (20, 22, 20)
    k, rr, n = p
    bare = now and face == "rear" and k == 0
    crack = (18, 70) if now and face == "rear" and k == 2 else (40, 90) if now and face == "front" and k == 1 else None
    c = b_wood(u, rr, n, k, now, seed, bare=bare, crack=crack)
    return shade(c, 1.04) if face == "front" else c


def b_under(u, h, L, now):
    """Below the seat's level, seen from the front or the rear: the iron legs at the ends and the middle on the ground,
    deep shadow between them."""
    mid = L // 2
    for a, b in ((1, 6), (mid - 3, mid + 3), (L - 6, L - 1)):
        if a - (1 if h <= 1 else 0) <= u < b + (1 if h <= 1 else 0):
            return b_iron(u, h, now, lit=(u == a))
    return b_shadow(h)


def bench_rear(L, now):
    """The back's rear face, seen from behind (B_BACK high, the whole length in one picture): the planks from 14 up on
    the end frames' posts and the middle upright, bolted where they cross; below 14 the rail and the legs in shadow."""
    seed = B_SEED + L + (100 if now else 0)
    mid = L // 2

    def paint(u, h):
        if h < B_PLANKS[0][0]:
            return b_iron(u, h, now, lit=(h == 13)) if h == 13 else b_under(u, h, L, now)
        if u < B_ENDW or u >= L - B_ENDW:
            return b_iron(u, h, now, lit=(u in (0, L - B_ENDW) or h == B_BACK - 1))
        return b_back_planks(u, h, L, now, seed, "rear")
    im = b_columns(L, lambda u: B_BACK, B_BACK, paint)
    for a, b in B_PLANKS:
        y = B_BACK - 1 - (a + b) // 2
        for x in (B_ENDW + 1, mid - 2, mid + 1, L - B_ENDW - 2):
            b_bolt(im, x, y, now)
    im.noise(3, seed)
    return im


def bench_back_front(L, now):
    """The back's front face, from the seat's side: over the seat (16..32) the planks from the front, bolted to the
    middle upright and the end posts; over the armrests (24..32) the end frames' posts."""
    seed = B_SEED + L + 1 + (100 if now else 0)
    mid = L // 2

    def paint(u, h):
        if u < B_ENDW or u >= L - B_ENDW:
            return b_iron(u, h, now, lit=(u in (1, L - B_ENDW + 1) or h == B_BACK - 1))
        c = b_back_planks(u, h, L, now, seed, "front")
        return shade(c, 0.62) if h == B_SEAT else c
    im = b_columns(L, lambda u: B_BACK, B_BACK - B_SEAT, paint)
    for a, b in B_PLANKS:
        y = B_BACK - 1 - (a + b) // 2
        if y < im.h - 1:
            for x in (B_ENDW + 1, mid - 2, mid + 1, L - B_ENDW - 2):
                b_bolt(im, x, y, now)
    im.noise(3, seed)
    return im


def b_end_front(e, h, now):
    """An end frame seen from the front (its 8 wide face, 0..24): the leg, the armrest's rounded end over it."""
    if h >= B_END - 5:
        if (h == B_END - 1 and e in (1, 6)) or (h == B_END - 5 and e in (1, 6)) or e in (0, 7):
            return b_shadow(5)
        return b_iron(e, h, now, lit=(h >= B_END - 2))
    if 2 <= e < 6 or (h <= 1 and 1 <= e < 7):
        return b_iron(e, h, now, lit=(e == 2))
    return b_shadow(h)


def bench_edge(L, now):
    """The front line: the armrests' ends (columns 0..8 and L-8..L, 24 high) and the seat's front plank between them
    (16 high): the plank's edge, the rail under it, the middle leg in the shadow."""
    seed = B_SEED + L + 2 + (100 if now else 0)
    mid = L // 2

    def paint(u, h):
        if u < B_ENDW:
            return b_end_front(u, h, now)
        if u >= L - B_ENDW:
            return b_end_front(L - 1 - u, h, now)
        if h >= 12:
            return b_wood(u, B_SEAT - 1 - h, 4, 3, now, seed, crack=(44, 60) if now else None)
        if h == 11:
            return b_iron(u, h, now)
        return b_under(u, h, L, now) if not (mid - 3 <= u < mid + 3) else b_iron(u, h, now, lit=(u == mid - 3))
    im = b_columns(L, lambda u: B_END if u < B_ENDW or u >= L - B_ENDW else B_SEAT, B_END, paint)
    im.noise(3, seed)
    return im


def bench_end(now):
    """An end of the bench seen from the side, the back on the right (B_DEEP + 24 wide: columns 0..24 the armrest's
    end piece, 24 high; 24..32 the back's end, 32 high): the cast-iron end frame (the front leg, the armrest over the
    seat curving down into it, the rail, the back's post), the seat's three planks' ends on the rail, the back's
    planks' ends on the post, the shadow under the seat through the frame."""
    seed = B_SEED + 5 + (100 if now else 0)
    D = 24

    def paint(u, h):
        if u >= D:                                            # the back's end: its planks' ends, the post behind
            if u < D + 2:
                p = b_plank_at(h)
                if p:
                    k, rr, n = p
                    return shade(b_wood(u, rr, n, k, now, seed), 0.78)
                return b_shadow(5) if h >= 14 else b_iron(u, h, now)
            if u < D + 7:
                return b_iron(u, h, now, lit=(u == D + 2 or h == B_BACK - 1))
            return b_shadow(5)
        if h >= 20:                                           # the armrest, its front end curling down
            if u < 3 and h == 23:
                return b_shadow(5)
            return b_iron(u, h, now, lit=(h == 23 or (u == 0 and h < 23)))
        if u <= 4 and (u >= 1 or h >= 14) and h >= 14 + (4 - u):  # the curl from the arm into the leg
            return b_iron(u, h, now)
        if 1 <= u < 5 or (h <= 1 and 0 <= u < 6):             # the front leg
            return b_iron(u, h, now, lit=(u == 1))
        if 12 <= h < 16 and 1 <= u < 24:                      # the seat's planks' ends, on the rail
            k, j = divmod(u - 1, 8)
            if j == 7:
                return b_shadow(5)
            return shade(b_wood(u, 15 - h, 4, k, now, seed), 0.8)
        if 10 <= h < 12:
            return b_iron(u, h, now, lit=(h == 11))
        if h <= 1 and 18 <= u:
            return b_iron(u, h, now)
        return b_shadow(h)
    im = b_columns(D + B_DEEP, lambda u: B_END if u < D else B_BACK, B_BACK, paint)
    im.noise(3, seed)
    return im


def bench_arm(now):
    """The armrest's inner side, seen from the seat (24 long, 16..24): the arm's iron bar, the frame's curl under it."""
    seed = B_SEED + 6 + (100 if now else 0)

    def paint(u, h):
        if h >= 20:
            return b_iron(u, h, now, lit=(h == 23))
        if (u < 3) or (u >= 21) or abs((u - 3) - 2 * (19 - h)) <= 0:
            return b_iron(u, h, now)
        return b_shadow(6)
    im = b_columns(24, lambda u: B_END, B_END - B_SEAT, paint)
    im.noise(3, seed)
    return im


def bench_planks_flat(now):
    """The seat's top: planks along the bench (period 8: 7 of plank, 1 of gap), world-aligned to the seat's 8s."""
    seed = B_SEED + 7 + (100 if now else 0)
    im = Img(64, 64, (20, 22, 20))
    for y in range(64):
        k, r = divmod(y, 8)
        if r == 7:
            continue
        for x in range(64):
            crack = (10, 40) if now and k == 5 else None
            im.set(x, y, b_wood(x, r, 7, k, now, seed, bare=now and k == 2, crack=crack))
    for x in (4, 60):                                          # the screws into the frames
        for k in range(8):
            im.set(x, 8 * k + 3, (150, 148, 140) if not now else (110, 70, 44))
    im.noise(3, seed)
    return im


def bench_iron_flat(now):
    """The armrests' tops: the cast iron, worn bright along the middle where hands go."""
    seed = B_SEED + 8 + (100 if now else 0)
    im = Img(64, 64)
    for y in range(64):
        for x in range(64):
            im.set(x, y, shade(b_iron(x, y, now, flat=True), 1.25 if x % 8 in (3, 4) and not now else 1.0))
    im.noise(3, seed)
    return im


def bench_faces(now):
    """{path in the package: Img}: the bench's pictures at a time (False THEN, True NOW), named as square22.BENCH_PICS
    names them."""
    n = "N" if now else ""
    out = {}
    for L, c in B_LENGTHS.items():
        out[f"textures/AJ22{c}R{n}.png"] = bench_rear(L, now)
        out[f"textures/AJ22{c}F{n}.png"] = bench_back_front(L, now)
        out[f"textures/AJ22{c}S{n}.png"] = bench_edge(L, now)
    end = bench_end(now)
    mirror = Img(end.w, end.h)
    for y in range(end.h):
        for x in range(end.w):
            mirror.px[y * end.w + x] = list(end.px[y * end.w + end.w - 1 - x])
    out[f"textures/AJ22BE{n}.png"] = end
    out[f"textures/AJ22BL{n}.png"] = mirror
    out[f"textures/AJ22BI{n}.png"] = bench_arm(now)
    out[f"flats/AJ22BT{n}.png"] = bench_planks_flat(now)
    out[f"flats/AJ22BK{n}.png"] = bench_iron_flat(now)
    return out


# --- the way in told by things, and small mends (2026-12-11) ------------------------------------------------------
BOARD_WOOD = (154, 128, 92)             # scaffold boards, weathered: grey-brown deal


def deal(w, h, along_y, seed, base=BOARD_WOOD):
    """Weathered deal, w by h, its grain running down the picture (`along_y`) or across it: streaks of darker and
    paler wood, a knot or two."""
    rnd = random.Random(seed)
    im = Img(w, h, base)
    n = w if along_y else h
    tone = [rnd.uniform(0.9, 1.06) for _ in range(n)]
    for i in range(1, n):
        tone[i] = 0.6 * tone[i] + 0.4 * tone[i - 1]
    for y in range(h):
        for x in range(w):
            t = tone[x if along_y else y]
            im.set(x, y, shade(base, t * rnd.uniform(0.97, 1.03)))
    for _ in range(max(1, w * h // 1800)):                             # knots
        kx, ky = rnd.randrange(2, w - 2), rnd.randrange(2, h - 2)
        im.disc(kx, ky, 1, shade(base, 0.62))
    return im


def duckboards(along_y):
    """The plank walk on the roof (map_secondfix.WALK), a flat: two scaffold boards side by side, each 24 wide, a dark
    gap between them and at their sides, a butt joint in each every 64 (staggered) with its hoop irons. Drawn for the
    walk's own place on the world's grid (a flat is laid from it): the legs that run north-south lie on x 8..56 of the
    flat (x 2824..2872, 3016..3064: 8 past a multiple of 64), the leg that runs east-west on y -1688..-1640 (rows 40..63
    and 0..23 either way the rows are counted from y)."""
    im = Img(64, 64, (34, 34, 36))                                    # (the roof between the planks, unseen)
    planks = ((8, 32), (32, 56)) if along_y else ((40, 64), (0, 24))
    for n, (a, b) in enumerate(planks):
        wood = deal(64, b - a, False, 2941 + n) if along_y else deal(b - a, 64, True, 2943 + n)
        for i in range(b - a):
            for j in range(64):
                x, y = (a + i, j) if along_y else (j, a + i)
                src = wood.px[(i * 64 + j) if along_y else (j * (b - a) + i)]
                im.set(x, y, src[:3])
        for e in (a, b - 1):                                           # the boards' arrises, worn dark
            for j in range(64):
                x, y = (e, j) if along_y else (j, e)
                im.set(x, y, (46, 42, 38))
        joint = 14 if n == 0 else 46                                   # a butt joint, a hoop iron either side of it
        for d, c in ((0, (30, 28, 28)), (-3, (96, 96, 100)), (3, (96, 96, 100)), (-2, (70, 70, 74)), (2, (70, 70, 74))):
            for i in range(a + 1, b - 1):
                x, y = (i, joint + d) if along_y else (joint + d, i)
                im.set(x, y, c)
    im.noise(3, 2945)
    return im


def scaffold_board(edge):
    """The scaffold board stood against the hoarding's north panel (map_secondfix.SITE_PLANK), 16 by 128 from its top
    down: deal (deal), the grain along it, a hoop iron round each end; `edge`: its edge, darker and the grain closer."""
    im = deal(16, 128, True, 2951 if edge else 2952, shade(BOARD_WOOD, 0.8 if edge else 1.0))
    im.rect(0, 0, 16, 1, shade(BOARD_WOOD, 0.5))                       # the sawn end at the top
    for y0 in (3, 121):                                                # the hoop irons
        im.rect(0, y0, 16, y0 + 3, (92, 92, 98))
        im.rect(0, y0, 16, y0 + 1, (130, 130, 136))
        im.rect(0, y0 + 2, 16, y0 + 3, (58, 58, 62))
    if not edge:
        im.rect(0, 0, 1, 128, shade(BOARD_WOOD, 0.62))                 # its arrises
        im.rect(15, 0, 16, 128, shade(BOARD_WOOD, 0.62))
        for y in (4, 122):                                             # the irons' nails
            im.set(7, y, (40, 40, 44))
    for y in range(110, 128):                                          # the foot, muddy from the site
        for x in range(16):
            p = im.px[y * 16 + x]
            im.set(x, y, shade(p[:3], 0.92 - 0.012 * (y - 110)))
    return im


IRON_GREEN = (44, 52, 46)               # the bulkhead's cast iron, painted


LAMP_BRASS = (150, 116, 52)              # ... and the same fitting of brass (the night room's stair NOW)


def bulkhead(lit, iron=IRON_GREEN):
    """The light well's bulkhead lamp over its gate (map29.zs Map29Bulkhead), from the front: drawn 60 by 42 at three
    times its size (20 by 14 on the wall). An oval of cast iron on four lugs, the frosted glass in it, two bars of its
    cage across the glass; `lit` the glass glowing, warm at its middle, else grey. `iron`: the body's metal (LAMP_BRASS: the lamps of the stair up to
    NOW's night room)."""
    import math
    W, H = 60, 42
    im = Img(W, H, (0, 0, 0, 0))
    cx, cy = (W - 1) / 2, (H - 1) / 2
    for y in range(H):
        for x in range(W):
            dx, dy = (x - cx) / 29.5, (y - cy) / 17.5
            r = math.hypot(dx, dy)
            if r > 1:
                continue
            if r > 0.78:                                               # the iron body, lit from above
                f = 1.25 - 0.5 * (y / H) - (0.25 if r > 0.95 else 0)
                im.set(x, y, shade(iron, f))
            elif r > 0.72:
                im.set(x, y, shade(iron, 0.5))                   # the glass's seat
            else:                                                      # the glass
                g = r / 0.72
                if lit:
                    c = tuple(int(a + (b - a) * g) for a, b in zip((255, 246, 214), (232, 186, 112)))
                else:
                    c = shade((176, 180, 176), 1.05 - 0.3 * g - 0.15 * (y / H))
                im.set(x, y, c)
    for x0, y0 in ((2, 5), (W - 8, 5), (2, H - 11), (W - 8, H - 11)):  # the lugs, screwed to the wall
        im.rect(x0, y0, x0 + 6, y0 + 6, shade(iron, 0.9))
        im.disc(x0 + 3, y0 + 3, 1, (24, 26, 24))
    for y0 in (14, 26):                                                # the cage's two bars across the glass
        im.rect(8, y0, W - 8, y0 + 2, shade(iron, 0.7))
        im.rect(8, y0, W - 8, y0 + 1, shade(iron, 1.3))
    im.rect(int(cx) - 1, 4, int(cx) + 1, H - 4, shade(iron, 0.75))   # ... and one down its middle
    return im


def bulkhead_top(iron=IRON_GREEN):
    """Its top seen from above (a flat sprite 20 by 6): the iron's rounded back, its rib and the conduit's boss."""
    im = Img(60, 18, shade(iron, 0.95))
    for y in range(18):
        im.rect(0, y, 60, y + 1, shade(iron, 0.75 + 0.5 * (1 - abs(y - 8) / 9)))
    im.rect(0, 8, 60, 9, shade(iron, 1.35))
    im.disc(30, 3, 3, shade(iron, 0.7))                          # the conduit's boss at the wall
    for x in (0, 59):
        im.rect(x, 0, x + 1, 18, shade(iron, 0.5))
    return im


def bulkhead_end(iron=IRON_GREEN):
    """Its ends (wall sprites 6 by 14): the iron's rounded side."""
    im = Img(18, 42, (0, 0, 0, 0))
    for y in range(3, 39):
        for x in range(18):
            im.set(x, y, shade(iron, 0.7 + 0.5 * (1 - y / 42) - 0.15 * (x / 18)))
    im.rect(0, 3, 18, 4, shade(iron, 1.3))
    return im


def night_stair():
    """The stair up to the night room NOW (map_secondfix.now_night_room), 2026-12-24: for the gold runner and for the
    dark stone beside it a tread (a flat: four steps of 16 to its 64, their front edges at the rows 8, 24, 40, 56, where
    the steps' lie in the world) and a riser (64 by 16). A tread is lit, with its rounded front edge brightest and the
    next riser's shadow at its back; a riser is dark, darkest under the edge over it, with a brass rod at its foot on
    the runner; the stone's front edges are brass strips. The runner has a dark border down each side (it lies at the
    flat's columns 32..63, 0..31)."""
    INK, BRASSY, GOLD, STONE = (20, 22, 36), (204, 170, 92), (176, 140, 66), (30, 30, 40)
    out = {}
    for k, (base, tread, riser) in enumerate(((GOLD, "AJ29ZF", "AJ29ZR"), (STONE, "AJ29ZG", "AJ29ZM"))):
        t = Img(64, 64, base)
        t.noise(5 if k == 0 else 4, 2990 + k)
        r = Img(64, 16, shade(base, 0.52 if k == 0 else 0.6))
        r.noise(4, 2992 + k)
        if k == 0:
            for y in range(64):                                    # the border: 2 of dark, 4 in from the edge
                for x in (36, 37, 26, 27):
                    t.set(x, y, INK)
            for y in range(16):
                for x in (4, 5, 58, 59):
                    r.set(x, y, INK)
        for y in range(64):                                        # d: from the step's front edge, 0..15
            d = (y - 8) % 16
            f = 1.25 if d < 2 else 1.0 if d < 12 else 0.9 - 0.1 * (d - 12)
            for x in range(64):
                p = t.px[y * 64 + x]
                t.set(x, y, shade(BRASSY if k == 1 and d < 2 else p[:3], f))
        for y in range(16):
            f = 1.0 if k == 0 and y == 0 else 0.6 + 0.1 * y if y < 4 else 1.0
            for x in range(64):
                p = r.px[y * 64 + x]
                r.set(x, y, shade(p[:3], f))
        if k == 0:
            r.rect(0, 0, 64, 1, shade(GOLD, 1.2))                  # the edge, rounded over
            r.rect(0, 13, 64, 14, shade(BRASSY, 1.2))              # the rod, and its shadow
            r.rect(0, 14, 64, 15, shade(BRASSY, 0.8))
            r.rect(0, 15, 64, 16, shade(GOLD, 0.35))
        else:
            r.rect(0, 0, 64, 1, shade(BRASSY, 1.1))
            r.rect(0, 1, 64, 2, shade(BRASSY, 0.7))
        out[f"flats/{tread}.png"], out[f"textures/{riser}.png"] = t, r
    return out


def light_pool():
    """The bulkhead's light on the well's floor (a flat sprite, added to the floor: map29.zs Map29Pool), 128 by 128:
    warm, brightest under the lamp and falling off softly."""
    import math
    im = Img(128, 128, (0, 0, 0, 0))
    for y in range(128):
        for x in range(128):
            r = math.hypot((x - 63.5) / 63.5, (y - 63.5) / 63.5)
            if r >= 1:
                continue
            f = (1 - r) ** 1.6
            im.set(x, y, (int(255 * f), int(222 * f), int(160 * f), 255))
    return im


def make_second(out):
    out["textures/AJ29QW.png"] = houses_upper().png()                 # the houses over the square (2026-12-11)
    out["textures/AJ29QM.png"] = museum_upper().png()
    for name, im in museum_now().items():                             # NOW (task square-now, 2026-12-13)
        out[f"textures/{name}.png"] = im.png()
    for now in (False, True):                                         # the benches' faces (task square-now)
        for path, im in bench_faces(now).items():
            out[path] = im.png()
    out["textures/AJ29PT.png"] = pier(128).png()
    out["textures/AJ29PL.png"] = pier_plate().png()
    out["textures/AJ29HA.png"] = hoarding(True, 2925).png()
    out["textures/AJ29HB.png"] = hoarding(False, 2926).png()           # (its scaffold board is a body now: AJ29SB)
    out["sprites/AJ29A0.png"] = trail_board().png(grab=(TRAIL_W // 2, TRAIL_H + TRAIL_POSTS))
    out["sprites/AJ29B0.png"] = trail_board(back=True).png(grab=(TRAIL_W // 2, TRAIL_H + TRAIL_POSTS))
    out["flats/AJ29WN.png"] = duckboards(True).png()
    out["flats/AJ29WE.png"] = duckboards(False).png()
    out["textures/AJ29SB.png"] = scaffold_board(False).png()
    out["textures/AJ29SE.png"] = scaffold_board(True).png()
    out["sprites/AJ29C0.png"] = bulkhead(True).png(grab=(30, 42))
    out["sprites/AJ29D0.png"] = bulkhead(False).png(grab=(30, 42))
    out["sprites/AJ29E0.png"] = bulkhead_top().png(grab=(30, 9))
    out["sprites/AJ29F0.png"] = bulkhead_end().png(grab=(9, 42))
    out["sprites/AJ29G0.png"] = light_pool().png(grab=(64, 64))
    out["sprites/AJ29K0.png"] = bulkhead(True, LAMP_BRASS).png(grab=(30, 42))
    out["sprites/AJ29L0.png"] = bulkhead_top(LAMP_BRASS).png(grab=(30, 9))
    out["sprites/AJ29M0.png"] = bulkhead_end(LAMP_BRASS).png(grab=(9, 42))
    for path, im in night_stair().items():
        out[path] = im.png()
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
    # (the fourth version, 2026-12-14: RED's tag at 201 alone of the third version's; the shop's and the gallery's tags,
    # AJ29P0S and AJ29P2G, the bays' plates AJ29B0G, AJ29B2H, AJ29B1L and the stands' rail AJ29RK went with them)
    out["textures/AJ29P1H.png"] = GF.tag_on(strip(hall, range(336)), 1, 336 - 62, 336 - 14).png()
    # the fourth version (2026-12-14): YELLOW's pattern's tag in X2 (the night room's wall, AJXW2: 160, laid from the
    # floor, the strip its columns 0..31), frame b's brass plate on the auditorium's wall (AJYG1: 288, laid from the
    # floor, the strip its columns 48..79 as the wall's world-aligned columns at x 1136..1168), STAFF / TO THE MARKET
    import gfx_opendoor
    import gfx_cinema
    out["textures/AJ29P4X.png"] = GF.tag_on(strip(gfx_opendoor.night_wall(), range(160)), 4, 160 - 62, 160 - 14).png()
    aud = gfx_cinema.wall(1, "G")
    rolled = Img(64, 288)
    rolled.px = [list(aud.px[y * 64 + (x + 48) % 64]) for y in range(288) for x in range(64)]
    out["textures/AJ29B4P.png"] = GF.bay_on(strip(rolled, range(288)), 4, 288 - 64, 288 - 8).png()
    out["textures/AJ29NM.png"] = staff_sign().png()
    out["textures/AJ29NR.png"] = roof_sign(hall).png()
    out["textures/AJ29SR.png"] = staff_door().png()
    make_hours(out)


def staff_sign():
    """The staff passage's end wall, 96 by 128 (its ceiling at 128): AJTRIM's bands, the sign STAFF / TO THE MARKET /
    LOCKED IN MARKET HOURS (the third line in two rows: 22 letters do not go into 88) in the safe deposit's lettering
    (gilt on black, as AJ29S1) at 50..80 over the floor."""
    im = Img(96, 128, (70, 74, 82))
    im.noise(5, 15)
    for y in range(0, 128, 16):
        im.rect(0, y, 96, y + 1, (40, 42, 48))
        im.rect(0, y + 1, 96, y + 2, (104, 108, 118))
    rows = STAFF_SIGN
    w, h = 96 - 8, 3 + 7 * len(rows)
    board = Img(w, h, BLACK)
    board.rect(0, 0, w, 1, shade(BLACK, 1.6))
    board.rect(0, h - 1, w, h, shade(BLACK, 0.5))
    for i, row in enumerate(rows):
        n = len(row) * 6 - 1
        text(board, row, (w - n) // 2, 2 + 7 * i, GILT if i < 2 else shade(GILT, 0.8), 1)
    board.rect(10, 2 + 7 * 2 - 2, w - 10, 2 + 7 * 2 - 1, shade(GILT, 0.45))    # a rule under TO THE MARKET
    board.noise(4, 2913)
    top = 128 - 80                                      # its top 80 over the floor
    im.rect(3, top - 1, 93, top + h + 1, shade(BLACK, 0.6))
    for y in range(h):
        for x in range(w):
            im.set(4 + x, top + y, board.px[y * w + x])
    for x in (8, 87):
        im.disc(x, top + h // 2, 1, shade(GILT, 0.6))
    return im


ROOF_SIGN = ("STAFF", "TO THE ROOF")


def roof_sign(hall):
    """The roof stair's plate (stage 3, 2026-12-16; map_secondfix.ROOF_SIGN_AT): 160 of the lobby's north wall (the
    hall's wall, AJHW2, 336 high, hung from the ceiling as the wall is) beside the stair's squeeze, and on it a board
    STAFF / TO THE ROOF in the safe deposit's lettering (gilt on black, as the staff passage's sign) at twice its size,
    so that it reads across the lobby: its foot 86 over the floor, over the rack's west post (72); an arrow to the
    squeeze beside it."""
    im = Img(160, 336)
    im.px = [list(hall.px[y * 64 + x % 64]) for y in range(336) for x in range(160)]
    rows = ROOF_SIGN
    w, h = 148, 4 + 12 * len(rows) + 4
    board = Img(w, h, BLACK)
    board.rect(0, 0, w, 1, shade(BLACK, 1.6))
    board.rect(0, h - 1, w, h, shade(BLACK, 0.5))
    for i, row in enumerate(rows):
        n = len(row) * 12 - 2
        text(board, row, (w - n) // 2, 4 + 14 * i, GILT if i == 0 else shade(GILT, 0.9), 2)
    board.rect(16, 4 + 11, w - 16, 4 + 12, shade(GILT, 0.45))         # a rule under STAFF
    for i in range(5):                                                # an arrow beside STAFF to the squeeze, west of
        board.rect(12 + i, 8 - i, 13 + i, 9 + i, GILT)                # the board (it hangs over the rack's posts)
    board.rect(17, 7, 34, 10, GILT)
    board.noise(4, 2915)
    top = 336 - 86 - h                                  # its foot 86 over the floor
    x0 = (160 - w) // 2
    im.rect(x0 - 1, top - 1, x0 + w + 1, top + h + 1, shade(BLACK, 0.6))
    for y in range(h):
        for x in range(w):
            im.set(x0 + x, top + y, board.px[y * w + x])
    for x in (x0 + 5, x0 + w - 6):
        im.disc(x, top + h // 2, 1, shade(GILT, 0.6))
    return im


def staff_door():
    """The staff door from the passage's side, 96 by 96 (map_secondfix_v4.night_door: the leaf's upper, pegged at its
    foot, so that it rises as a door): the game's room door (gfx.py AJHDOR: stained wood, framed panels, a brass plate
    and knob) made 96 wide, a service door: two framed panels, a brass push plate, a lever handle on its rose, a kick
    plate along its foot, a brass plate STAFF on the top rail, the stiles and rails darker than the panels."""
    wood = (122, 86, 54)
    im = Img(96, 96, wood)
    for x in range(3, 96, 7):
        im.rect(x, 0, x + 1, 96, shade(wood, 0.86))                     # grain
    im.frame(0, 0, 96, 96, shade(wood, 0.5), 3)                          # the frame round the leaf
    for x1, x2 in ((12, 44), (52, 84)):                                  # two panels side by side, each in two
        for y1, y2 in ((12, 46), (52, 80)):
            im.frame(x1, y1, x2, y2, shade(wood, 0.62), 2)
            im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 3, shade(wood, 1.12))   # the panel's lit edge
    brass, dark = (206, 180, 96), (120, 96, 40)
    im.rect(74, 30, 82, 44, brass)                                       # the push plate
    im.frame(74, 30, 82, 44, dark, 1)
    im.disc(80, 54, 3, brass)                                            # the handle's rose
    im.disc(80, 54, 1, dark)
    im.rect(68, 53, 81, 56, brass)                                       # the lever, pointing to the leaf's middle
    im.rect(68, 56, 81, 57, dark)
    im.rect(31, 2, 65, 11, brass)                                        # its plate on the top rail: STAFF
    im.frame(31, 2, 65, 11, dark, 1)
    text(im, "STAFF", 34, 4, dark, 1)
    im.rect(3, 84, 93, 93, (150, 150, 146))                              # the kick plate
    im.rect(3, 84, 93, 85, (196, 196, 190))
    im.rect(3, 92, 93, 93, (90, 90, 88))
    im.noise(5, 2914)
    return im


# The works order as a job table (2026-12-11; until then each line by its two places, "GALLERY TO SHOP  PLAIN", and
# where a blank is cut and where hung left to the plates' colours): the heading, then each door with the pattern it is
# cut at and the bay it is hung in, as the PUZZLE has them (map_secondfix: patterns 150 the shop's plain, 152 the
# gallery's BLUE, 151 the hall's RED; bays 104 the gallery's plain, 102 the hall's BLUE, 105 the lobby's RED), then the
# way in and the time lock.
# The fourth version (2026-12-14): two lines, RED cut at the hall's pattern 201 and hung in the night room's brass frame
# 190, YELLOW cut in X2 (204, the back rooms) and hung in frame b (106) in the Palace.
ORDER_HEAD = ["THE INSTITUTE", "WORKS ORDER", "SAFE DEPOSIT, HIGH STREET", "TWO LINES, BEFORE THE 14TH"]
ORDER_COLS = ("DOOR", "CUT AT PATTERN", "HANG IN BAY")
ORDER_ROWS = [("RED", "HALL", "NIGHT ROOM"), ("YELLOW", "BACK ROOMS", "PALACE")]
ORDER_FOOT = ["DOORS GO IN BY THE ROOF LANTERN. DOWN ONLY.", "VAULT TIME LOCK OPENS 11.45 A.M.",
              "SPARES IV AND V: AT THE SITE."]     # (MAP29's third version: BLANK IV and V on the site's trestle)
gfx.DIGITS.setdefault(":", ("00000", "00100", "00000", "00100", "00000"))     # (the spares' line)
SWATCH = {"PLAIN": (158, 116, 70), "BLUE": (60, 100, 200), "RED": (190, 54, 44), "YELLOW": (214, 180, 40)}     # (plain: a chip of bare wood,
                                                                                       # as the plain pattern's tag)
SHEET_SCALE = 1 / 3                     # (map29.zs Map29Sheet): 288 by 156 drawn, 96 by 52 on the wall
SHEET_W, SHEET_H = 288, 156             # (204 by 152 until 2026-12-11; 192 by 130 until 2026-12-10)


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
    """The fitters' works order: a typed sheet, two drawing pins, the Institute's round stamp in violet. Its heading, a
    job table (DOOR, CUT AT PATTERN, HANG IN BAY; a daub of each door's colour before its name; rules typed in dashes,
    the columns parted by colons), the way in and the time lock (ORDER_HEAD, ORDER_ROWS, ORDER_FOOT)."""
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

    def rule(x1, x2, y):                                               # a rule typed in dashes, close set
        for x in range(x1, x2, 3):
            im.rect(x, y, x + 2, y + 1, shade(TYPE, 1.15 + 0.25 * ((x * 7) % 5 == 0)))

    y = 9
    centred(ORDER_HEAD[0], y, 1)
    y += 9
    centred(ORDER_HEAD[1], y, 2, 2)
    y += 14
    im.rect(24, y, W - 27, y + 1, TYPE)                                # a typed rule under the title
    y += 5
    for k, line in enumerate(ORDER_HEAD[2:]):
        centred(line, y, 10 + k)
        y += 9
    # the table: three columns (x of each column's text), a rule over and under the heads and under the last row,
    # bars between the columns typed as colons
    cols = (16, 82, 196)
    left, right = 10, W - 13
    y += 4
    rule(left, right, y)
    y += 4
    for c, head in zip(cols, ORDER_COLS):
        typed(im, head, c, y, 30 + c)
    y += 8
    rule(left, right, y)
    y += 4
    for r, row in enumerate(ORDER_ROWS):
        sw = SWATCH[row[0]]                                            # a daub of the door's colour before its name
        rnd = random.Random(40 + r)
        for yy in range(y - 1, y + 6):
            for xx in range(cols[0], cols[0] + 9):
                if (xx in (cols[0], cols[0] + 8) or yy in (y - 1, y + 5)) and rnd.random() < 0.35:
                    continue
                im.set(xx, yy, shade(sw, rnd.uniform(0.9, 1.05)))
        typed(im, row[0], cols[0] + 13, y, 50 + r)
        typed(im, row[1], cols[1], y, 60 + r)
        typed(im, row[2], cols[2], y, 70 + r)
        y += 10
    rule(left, right, y - 3)
    for c in cols[1:]:                                                 # the bars between the columns
        for yy in range(y - 47, y - 3, 3):
            im.rect(c - 7, yy, c - 6, yy + 2, shade(TYPE, 1.2))
    y += 4
    for k, line in enumerate(ORDER_FOOT):
        centred(line, y, 80 + k)
        y += 10
    # signed for the fitters: the foreman's name typed under the rule
    y += 3
    typed(im, "FOREMAN  W. BARTLETT", 14, y, 200)
    import math
    sx, sy = W - 30, H - 17                                            # the stamp, struck askew (under the last line)
    violet = (86, 66, 150)
    def stamp(xx, yy):
        p = im.px[yy * W + xx]
        if len(p) == 4 and p[3] > 200:
            im.set(xx, yy, tuple(int(a * 0.45 + b * 0.55) for a, b in zip(p[:3], violet)))
    for yy in range(sy - 15, sy + 16):
        for xx in range(sx - 15, sx + 16):
            d = math.hypot(xx + 0.5 - sx, yy + 0.5 - sy)
            if 12 <= d <= 14 or 8.5 <= d <= 9.5:
                stamp(xx, yy)
    for k in range(16):                                                # the ring's lettering: dots of print round it
        a = k * math.pi / 8 + 0.2
        if k % 4 != 3:
            stamp(int(sx + 10.8 * math.cos(a)), int(sy + 10.8 * math.sin(a)))
    for yy in range(sy - 5, sy + 6):                                   # in its middle the Institute's mark: a door ajar
        stamp(sx - 3, yy)
        if yy in (sy - 5, sy + 5):
            for xx in range(sx - 3, sx + 3):
                stamp(xx, yy)
    for k in range(10):
        stamp(sx - 2 + k // 3, sy - 4 + k)                             # its leaf, swung open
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
    out["sprites/AJ2VA0.png"] = order_sheet().png(grab=(SHEET_W // 2, SHEET_H))
    stop_faces(out)


# --- The ways by the hour (the fourth version, stage 2, 2026-12-14; map29.zs Map29.Hours, Map29Hours) ------------------
# Boards, each in its place's own lettering, drawn at twice their size on the wall (Map29Hours, scale 0.5), on the wall
# beside the way they tell of: the Palace's (its faience, red letters with a gilt shadow as THE PALACE over its canopy,
# a gilt rule), the fitters' yard's (the fitters' cream paint and dark red stencil, as their notices), the market's
# (its stone and the brown of MARKET HALL on its frieze, a moulded edge). And the ways' own faces: the Palace's doors
# shut (two pairs of its glazed doors), a gateway's gates shut (two of its leaves, seen through), the wicket bolted.
PALACE_BOARD = ["PALACE", "DOORS OPEN 2 P.M.", "LAST HOUSE", "ENDS MIDNIGHT"]
YARD_BOARD = ["FITTERS' YARD", "NIGHT SHIFT", "LOCKED 6 A.M.", "TO 6 P.M."]
MARKET_BOARD = ["MARKET", "OPEN 8 A.M.", "TO 6 P.M."]


def lines_on(im, rows, y0, ink, scales, gap=6, shadow=None):
    """rows centred on im from y0 down, each at its scale (5 rows of the face times it), gap between."""
    y = y0
    for row, k in zip(rows, scales):
        n = len(row) * 6 * k - k
        x = (im.w - n) // 2
        if shadow:
            text(im, row, x + max(1, k // 2), y + max(1, k // 2), shadow, k)
        text(im, row, x, y, ink, k)
        y += 5 * k + gap
    return y


def palace_board():
    """224 by 156 (112 by 78 on the wall north of the canopy, its whole width): the faience, a gilt rule, PALACE in red
    with its gilt shadow, a red rule, the hours in red."""
    import gfx_secondfix_town as T
    W, H = 224, 156
    im = Img(W, H, T.FAIENCE)
    im.noise(4, 2915)
    im.frame(0, 0, W, H, shade(T.FAIENCE, 0.62), 3)                     # its moulded edge
    im.frame(3, 3, W, H, shade(T.FAIENCE, 1.08), 1)
    im.frame(6, 6, W - 6, H - 6, T.GILT, 2)                             # the gilt rule
    y = lines_on(im, PALACE_BOARD[:1], 20, T.RED, (5,), shadow=shade(T.GILT, 0.8))
    im.rect(40, y + 2, W - 40, y + 4, T.RED)
    lines_on(im, PALACE_BOARD[1:], y + 14, T.RED, (2, 2, 2), gap=8)
    return im


def yard_board():
    """176 by 124 (88 by 62 on the front south of the archway): the fitters' board, cream paint on planks, the words
    stencilled dark red, the wood at its edge, four screws."""
    W, H = 176, 124
    im = Img(W, H, CREAM)
    im.noise(5, 2916)
    rnd = random.Random(2917)
    for _ in range(30):                                                # the paint worn here and there
        x, y = rnd.randrange(8, W - 12), rnd.randrange(8, H - 6)
        im.rect(x, y, x + rnd.randint(2, 10), y + rnd.randint(1, 2), shade(CREAM, rnd.uniform(0.86, 0.93)))
    for y in range(8, H - 8, 20):                                      # the planks' joints under the paint
        im.rect(6, y + 19, W - 6, y + 20, shade(CREAM, 0.88))
    im.frame(0, 0, W, H, (96, 70, 44), 6)                              # the board's edge, the wood showing
    im.frame(6, 6, W - 6, H - 6, shade(CREAM, 0.8), 1)
    for x, y in ((11, 11), (W - 12, 11), (11, H - 12), (W - 12, H - 12)):
        im.disc(x, y, 2, (90, 86, 80))
    y = lines_on(im, YARD_BOARD[:2], 16, STENCIL, (2, 2), gap=8)
    im.rect(24, y, W - 24, y + 2, STENCIL)
    lines_on(im, YARD_BOARD[2:], y + 10, STENCIL, (2, 2), gap=8)
    return im


def market_board():
    """160 by 104 (80 by 52 on the front beside a gateway): a stone plate with a moulded edge, MARKET and its hours in
    the brown of MARKET HALL on the frieze."""
    import gfx_secondfix_town as T
    W, H = 160, 104
    ink = (70, 40, 30)
    im = Img(W, H, T.M_STONE)
    im.noise(4, 2918)
    im.frame(0, 0, W, H, shade(T.M_STONE, 0.55), 3)
    im.frame(3, 3, W - 3, H - 3, shade(T.M_STONE, 1.1), 2)
    im.frame(9, 9, W - 9, H - 9, shade(T.M_STONE, 0.8), 1)
    y = lines_on(im, MARKET_BOARD[:1], 18, ink, (3,))
    im.rect(30, y, W - 30, y + 2, ink)
    lines_on(im, MARKET_BOARD[1:], y + 10, ink, (2, 2), gap=8)
    for x, y in ((14, 14), (W - 15, 14), (14, H - 15), (W - 15, H - 15)):
        im.disc(x, y, 2, shade(T.M_STONE, 0.5))
    return im


def palace_doors():
    """The Palace's doorway shut by day, 128 by 128 (map_secondfix_town: its door, an upper pegged at its foot): two
    pairs of its glazed doors (gfx_secondfix_town.glazed_doors, as either side of the doorway), in a dark frame."""
    import gfx_secondfix_town as T
    im = Img(128, 128, (40, 24, 16))
    T.glazed_doors(im, 2, 4, 60, 124)
    T.glazed_doors(im, 66, 4, 60, 124)
    im.rect(0, 0, 128, 4, shade(T.FAIENCE, 0.7))                        # the transom's rail
    im.rect(63, 4, 65, 128, (28, 16, 10))
    im.noise(3, 2919)
    return im


def market_gate_shut():
    """A gateway's gates shut at night, 128 by 192, a masked middle texture: two of its leaves (gfx_secondfix_town.
    gate_leaf, the scrolls) meeting, a lock box where they meet, the hall seen between the bars."""
    import gfx_secondfix_town as T
    im = Img(128, 192, (0, 0, 0, 0))
    for k in range(2):
        leaf = T.gate_leaf(64, 192, 2963 + k, scrolls=True)
        for y in range(192):
            for x in range(64):
                c = leaf.px[y * 64 + (x if k == 0 else 63 - x)]
                dark = all(abs(c[i] - (20, 22, 22)[i]) <= 4 for i in range(3)) and y >= 10
                if y < 10 and sum(c[:3]) < 90:
                    dark = True                                       # (between the spikes: the sky)
                if not dark:
                    im.set(64 * k + x, y, tuple(c[:3]) + (255,))
    im.rect(58, 100, 70, 116, shade(T.IRON_GREEN, 0.8))                 # the lock box where the leaves meet
    im.frame(58, 100, 70, 116, shade(T.IRON_GREEN, 0.5), 1)
    im.disc(64, 108, 1, (20, 20, 18))
    return im


def wicket_door():
    """The wicket bolted by day, 48 by 64 (a middle texture at the squeeze's hall end): an oak door in planks, two iron
    straps, the bolt shot across."""
    im = Img(48, 64, OAK)
    rnd = random.Random(2920)
    for x in range(0, 48, 8):
        im.rect(x, 0, x + 1, 64, shade(OAK, 0.7))
        for _ in range(3):
            y = rnd.randrange(64)
            im.rect(x + 2, y, x + 7, y + rnd.randint(2, 5), shade(OAK, 0.9))
    for y in (10, 48):
        im.rect(0, y, 48, y + 4, (52, 50, 48))
        im.rect(0, y, 48, y + 1, (96, 92, 86))
        for x in (6, 20, 34):
            im.disc(x, y + 2, 1, (120, 116, 108))
    im.rect(30, 30, 46, 34, (70, 68, 64))                               # the bolt, shot
    im.rect(30, 30, 46, 31, (130, 126, 118))
    im.rect(36, 26, 38, 30, (70, 68, 64))                               # its knob
    im.frame(0, 0, 48, 64, shade(OAK, 0.5), 2)
    im.noise(4, 2921)
    return im


def make_hours(out):
    out["sprites/AJ29H0.png"] = palace_board().png(grab=(112, 156))
    out["sprites/AJ29I0.png"] = yard_board().png(grab=(88, 124))
    out["sprites/AJ29J0.png"] = market_board().png(grab=(80, 104))
    out["textures/AJ29PD.png"] = palace_doors().png()
    out["textures/AJ29MN.png"] = market_gate_shut().png()
    out["textures/AJ29WK.png"] = wicket_door().png()
