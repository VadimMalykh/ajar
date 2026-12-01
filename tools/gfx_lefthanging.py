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
from gfx import text

NOTICE = "AJLHN0"                                   # the texture's name (map_lefthanging hangs it)
LOOK, PART, SHIFT = 2, "LA", 32                     # THEN's look, the test room's wall, where 288..352, 912 starts
LINES = [("ON TEST.", "r"), ("-", "r"), ("DO NOT", "b"), ("REMOVE.", "b")]
NOTICE2 = "AJLHN1"                                  # the second card, bay C THEN
SHIFT2 = 48                                         # where 880..944, 576 starts in its 64 (880 % 64)
LINES2 = [("FRAMES", "r"), ("OFF TEST", "r"), ("ARE TO BE", "r"), ("KEPT", "r"), ("HUNG.", "r"), ("-", "r"),
          ("AN EMPTY", "b"), ("FRAME", "b"), ("DOES NOT", "b"), ("STAY", "b"), ("EMPTY.", "b")]
STRING = "AJLHSTR"                                  # BEFORE: the builders' string on the ground (a flat)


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


def make(out):
    out[f"textures/{NOTICE}.png"] = notice().png()
    out[f"textures/{NOTICE2}.png"] = notice(SHIFT2, LINES2, (3, 40, 61, 166)).png()
    out[f"textures/{STRING}.png"] = string().png()
