"""MAP24 "Left Hanging": its pictures of its own (tools/map_lefthanging.py).
The notice THEN over the first frame 121, where the old GREEN hangs: ON TEST.
DO NOT REMOVE., on a card pinned to the test room's wall (look 2, LA), as
MAP21's notice (gfx_longrun.notice) is. It is the wall over the frame (an
upper, laid from the ceiling at 256: the frame's head is at 96, so rows 0 to
160 show), the card at rows 98 to 152, 158 to 104 over the floor: just over
the frame's head.

The second version (PLAN.md, "MAP24 "Left Hanging": the second version, as decided"): a second card in the same
manner THEN on the rig in bay C, on the wall east of the ten-year door's frame 122 (x 880..944, look 2, LA, a wall
laid from the ceiling at 256 as the first): FRAMES OFF TEST ARE TO BE KEPT HUNG. AN EMPTY FRAME DOES NOT STAY EMPTY.
(taller: rows 40 to 166, 216 to 90 over the floor). And the builders' string BEFORE (a flat: a strip 4 wide shows
it on the ground of yard A while that line is the one strung; map24.zs swaps it)."""
import gfx_institute as GI
from gfx import BRASS, digit, levers, text
from gfx_then import dead_lever

# The two histories (PLAN.md, "MAP24: the first door is found NOW and left BEFORE", 2026-12-04): the notices above are
# the second history's (the door found); the first's are the bare wall over frame 121 and the clock department's card
# in bay C (map_lefthanging puts both names on the sides, user_h1.. and user_h2..; map24.zs swaps them). And BEFORE
# the plot's gate: a rail gate as the dig's railings (AJRAIL), its two lock plates (keys 1 and 2) on both faces; open
# while its leaf is up (map24.zs shows the open picture then); its posts.
NOTICE_FIRST = "AJLHB0"                             # the wall over 121 with no card (the first history)
NOTICE2_FIRST = "AJLHC1"                            # the clock department's card, bay C THEN (the first history)
LINES2_FIRST = [("CLOCKS", "r"), ("ON TEST", "r"), ("ARE TO BE", "r"), ("KEPT", "r"), ("WOUND.", "r"), ("-", "r"),
                ("A STOPPED", "b"), ("CLOCK IS", "b"), ("A LOST", "b"), ("RUN.", "b")]
GATE_SHUT, GATE_OPEN, GATE_POST = "AJLHGS", "AJLHGO", "AJLHGP"
GATE_H = 40

NOTICE = "AJLHN0"                                   # the texture's name (map_lefthanging hangs it)
LOOK, PART, SHIFT = 2, "LA", 32                     # THEN's look, the test room's wall, where 288..352, 912 starts
LINES = [("ON TEST.", "r"), ("-", "r"), ("DO NOT", "b"), ("REMOVE.", "b")]
NOTICE2 = "AJLHN1"                                  # the second card, bay C THEN
SHIFT2 = 48                                         # where 880..944, 576 starts in its 64 (880 % 64)
LINES2 = [("FRAMES", "r"), ("OFF TEST", "r"), ("ARE TO BE", "r"), ("KEPT", "r"), ("HUNG.", "r"), ("-", "r"),
          ("AN EMPTY", "b"), ("FRAME", "b"), ("DOES NOT", "b"), ("STAY", "b"), ("EMPTY.", "b")]
STRING = "AJLHSTR"                                  # BEFORE: the builders' string on the ground (a flat)
BELT_TEX = ("AJ24DV", "AJ24LV")                   # the belt's lever: NOW (dead), THEN (a switch, and AJ24LVN)


def words(im, s, x, y, c):
    """text() at its smallest, with the full stops the font has not got."""
    text(im, s.replace(".", " "), x, y, c, 1)
    for n, ch in enumerate(s):
        if ch == ".":
            im.rect(x + n * 6, y + 4, x + n * 6 + 1, y + 5, c)


def notice(shift=SHIFT, lines=LINES, box=(5, 98, 59, 152)):
    im = GI.on_wall(LOOK, PART, 64, shift)
    red, blue, card = (196, 36, 30), (36, 64, 140), (248, 248, 244)
    x1, y1, x2, y2 = box
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (40, 40, 40))       # its shadow on the wall
    im.rect(x1, y1, x2, y2, card)
    im.frame(x1, y1, x2, y2, red, 1)
    im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 4, blue)
    y = y1 + 9
    for s, c in lines:
        if s == "-":
            im.rect(14, y + 1, 50, y + 2, red)
            y += 7
            continue
        w = len(s) * 6 - 1
        words(im, s, 32 - w // 2, y, red if c == "r" else blue)
        y += 10
    im.rect(x1 + 2, y2 - 4, x2 - 2, y2 - 2, blue)
    im.disc(32, y1 - 0.5, 1.5, (80, 80, 84))                     # the pin
    return im


def string():
    """A twisted cord, pale hemp, its twist a diagonal every 4 (the strip it lies on is 4 wide)."""
    im = GI.Img(64, 64)
    for y in range(64):
        for x in range(64):
            k = (x + y) % 4
            v = (236, 228, 200) if k < 2 else (206, 196, 164) if k == 2 else (178, 166, 132)
            im.set(x, y, v)
    return im


def gate(shut=True):
    """The plot's rail gate, 128 x 40 (RGBA, laid from the floor): the railing's brass-yellow tubes (AJRAIL's), a
    frame with bars and a brace, two lock plates in the middle numbered 1 and 2. Open: the leaves folded back against
    the posts, seen edge on."""
    im = GI.Img(128, GATE_H, (0, 0, 0, 0))
    top, bar, dark = (176, 140, 60), (150, 118, 48), (110, 84, 30)
    if not shut:
        for x in (0, 122):
            im.rect(x, 0, x + 6, GATE_H, bar)
            im.rect(x, 0, x + 6, 3, top)
            im.rect(x + (4 if x else 0), 0, x + (6 if x else 2), GATE_H, dark)
        return im
    im.rect(0, 0, 128, 4, top)
    im.rect(0, GATE_H - 4, 128, GATE_H, dark)
    im.rect(0, 0, 4, GATE_H, bar)
    im.rect(124, 0, 128, GATE_H, bar)
    im.rect(62, 0, 66, GATE_H, dark)                             # where the two leaves meet
    for x in list(range(14, 58, 12)) + list(range(72, 120, 12)):
        im.rect(x, 4, x + 3, GATE_H - 4, bar)
    for k in range(56):                                          # a brace in each leaf
        for x0, d in ((6, 1), (122, -1)):
            x = x0 + d * k
            y = 5 + int(k * (GATE_H - 10) / 56)
            im.rect(x, y, x + 2, y + 2, bar)
    for n, ch in enumerate("12"):                                # the lock plates, as on a room door with keys
        x = 64 - 18 + 18 * n + 1
        im.rect(x, 10, x + 16, 30, BRASS)
        im.frame(x, 10, x + 16, 30, (110, 88, 36), 1)
        digit(im, ch, x + 5, 13, (60, 40, 16))
        im.rect(x + 7, 25, x + 9, 28, (30, 22, 10))
    return im


def post():
    """A gate post, 16 x 48 (the gate's 16 deep side), steel painted as the railing."""
    im = GI.Img(16, 48, (0, 0, 0, 0))
    im.rect(4, 0, 12, 48, (150, 118, 48))
    im.rect(4, 0, 12, 3, (176, 140, 60))
    im.rect(10, 0, 12, 48, (110, 84, 30))
    return im


def make(out):
    out[f"textures/{NOTICE}.png"] = notice().png()
    out[f"textures/{NOTICE2}.png"] = notice(SHIFT2, LINES2, (3, 40, 61, 166)).png()
    out[f"textures/{STRING}.png"] = string().png()
    out[f"textures/{NOTICE_FIRST}.png"] = GI.on_wall(LOOK, PART, 64, SHIFT).png()
    out[f"textures/{NOTICE2_FIRST}.png"] = notice(SHIFT2, LINES2_FIRST, (3, 40, 61, 166)).png()
    out[f"textures/{GATE_SHUT}.png"] = gate(True).png()
    out[f"textures/{GATE_OPEN}.png"] = gate(False).png()
    out[f"textures/{GATE_POST}.png"] = post().png()
    # the belt's lever on the pump bay's west wall (map_lefthanging.BELT_LEVER: x 1664, y 608..672, the wet bay's
    # bottom, 280 high, starting 32 into its wall's 64), live THEN and where it was NOW, on the bay's own wall (CO, THEN
    # look 2, NOW look 3) and as high as it (until 2026-12-09 MAP11's lab wall, LA, 256 high: begun again at the top)
    levers(out, BELT_TEX[1], GI.on_wall(2, "CO", 64, 32), 280)
    out[f"textures/{BELT_TEX[0]}.png"] = dead_lever(GI.on_wall(3, "CO", 64, 32), 280).png()
