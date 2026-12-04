"""MAP18's own art in MAP11's institute (gfx_institute.py): the sign of a
one-sided doorway. AJIY<look><nn>, 64 wide, is the room's wall (laid as the
wall beside it lies: `shift`; `reps` times over, for a wall higher than its
texture) with a plate 32 x 32 on it, its top `top` rows under the top; on it, in the institute's sign colours, a doorway that
an arrow goes into straight and comes out of turned, to somewhere else: this
doorway does not lead back the way you came. No words. The map asks for
each one it hangs (map_clockdept.SIGNPLATES, map_clockdept.sign).

And the clock tower's dial over each of its four doorways (AJCLKD<look>, map_clockdept.TOWER_DIAL): the tower's wall
with a dial at a quarter to twelve (tower_dial; dial() is any round clock of the Institute's).
"""
import math
import random

from gfx import Img, shade
from gfx_institute import KHAKI, PLATE, drips, on_wall

# the pictogram, 28 x 28 inside the plate's rim: # ink, + the doorway's dark inside
PICTO = [
    "....................##......",
    "...................####.....",
    "..................######....",
    ".................########...",
    "................##########..",
    "....................##......",
    "....................##......",
    "....................##......",
    "..........########..##......",
    "..........########..##......",
    "..........##++++##..##......",
    "..........##++++##..##......",
    "..........##++++##..##......",
    ".....#....##++++##..##......",
    ".....##...##++++##..##......",
    ".....###..##++++##..##......",
    ".....####.##++++##..##......",
    "############++++######......",
    "############++++######......",
    ".....####.##++++##..........",
    ".....###..##++++##..........",
    ".....##...##++++##..........",
    ".....#....##++++##..........",
    "..........##++++##..........",
    "..........##++++##..........",
    "..........##++++##..........",
    "..........##++++##..........",
    "............................",
]


def plate_sign(n, part, shift, top, reps=1):
    one = on_wall(n, part, 64, shift)
    im = Img(64, one.h * reps)
    im.px = [list(p) for _ in range(reps) for p in one.px]
    ground, ink = PLATE[n]
    rim = shade(ink, 0.8) if n != 3 else (90, 84, 70)
    dark = shade(ground, 0.55) if n != 1 else (14, 12, 14)
    x0, y0 = 16, top
    im.rect(x0 + 1, y0 + 1, x0 + 33, y0 + 33, shade((40, 38, 36), 1))             # its shadow on the wall
    im.rect(x0, y0, x0 + 32, y0 + 32, ground)
    im.frame(x0, y0, x0 + 32, y0 + 32, rim, 1)
    for y, row in enumerate(PICTO):
        for x, ch in enumerate(row):
            if ch == "#":
                im.set(x0 + 2 + x, y0 + 2 + y, ink)
            elif ch == "+":
                im.set(x0 + 2 + x, y0 + 2 + y, dark)
    for sx, sy in ((x0 + 2, y0 + 2), (x0 + 29, y0 + 2), (x0 + 2, y0 + 29), (x0 + 29, y0 + 29)):    # four screws
        im.set(sx, sy, rim)
    im.noise(2, 1977 + n)
    return im


def dial(im, cx, cy, r, rim=KHAKI, face=(206, 198, 168), ink=(30, 30, 30)):
    """A round clock face in the Institute's manner (MAP11's NB clock, bigger): a khaki steel rim, a yellowed face,
    the hours marked, the hands stopped at a quarter to twelve, as every clock of the Institute is."""
    im.disc(cx, cy, r + 3, shade(rim, 0.8))
    im.disc(cx, cy, r + 2, rim)
    im.disc(cx, cy, r, shade(ink, 1.4))
    im.disc(cx, cy, r - 1, face)
    for k in range(12):
        a = k * math.pi / 6
        ln = (5 if k % 3 == 0 else 3) if r > 12 else 2
        for d in range(r - 1 - ln, r - 1):
            x, y = cx + d * math.sin(a), cy - d * math.cos(a)
            im.set(int(round(x)), int(round(y)), ink)
            if k % 3 == 0 and r > 12:
                im.set(int(round(x + math.cos(a))), int(round(y + math.sin(a))), ink)
    for d in range(int(r * 0.8)):                                # the minute hand at nine: a quarter to
        im.rect(int(cx - d), int(cy), int(cx - d) + 1, int(cy) + (2 if r > 12 else 1), ink)
    a = -math.pi / 24                                            # the hour hand three quarters of the way to twelve
    for d in range(int(r * 0.52)):
        x, y = cx + d * math.sin(a), cy - d * math.cos(a)
        im.rect(int(x), int(y), int(x) + (2 if r > 12 else 1), int(y) + 1, ink)
    im.disc(cx + 0.5, cy + 0.5, max(1.0, r / 11), ink)


def tower_dial(n, part, h):
    """The clock tower's face over a doorway, as seen from the court: the wall `part` (the tower's, MAP11's LB) laid
    from the court's ceiling down as the wall beside it is, h high (the court's ceiling to the doorway's head: the
    upper is pegged to the doorway's head), 64 wide (the doorway's mouth, on the 64s); on it, over the doorway in the
    lower storey's whitewash, a dial at a quarter to twelve on a khaki bracket, rust run down from it."""
    one = on_wall(n, part, 64, 0)
    im = Img(64, h)
    im.px = [list(one.px[(y % one.h) * 64 + x]) for y in range(h) for x in range(64)]
    cx, cy, r = 31.5, h - 102, 25                              # its middle 102 over the doorway's head
    rnd = random.Random(1990 + n)
    drips(im, rnd, 3, (110, 76, 44), cy + 12, 60)
    im.rect(int(cx) - 6, int(cy) - r - 6, int(cx) + 8, int(cy) + r + 6, shade(KHAKI, 0.55))    # its bracket's plate
    dial(im, cx, cy, r)
    im.noise(2, 1985 + n)
    return im


def make(out, plates, dials={}):
    """`plates`: {(look, wall, shift, top, reps): name} (map_clockdept.SIGNPLATES); `dials`: {(look, wall, height):
    name} (map_clockdept.TOWER_DIAL)."""
    for (n, part, shift, top, reps), nm in plates.items():
        key = f"textures/{nm}.png"
        assert key not in out, key
        out[key] = plate_sign(n, part, shift, top, reps).png()
    for (n, part, h), nm in dials.items():
        key = f"textures/{nm}.png"
        assert key not in out, key
        out[key] = tower_dial(n, part, h).png()


if __name__ == "__main__":
    # swatches: python3 tools/gfx_clockdept.py <dir>  (every look, on the three walls MAP18 hangs it on)
    import os
    import sys
    os.makedirs(sys.argv[1], exist_ok=True)
    for n in (1, 2, 3):
        for part, shift, top, reps in (("CO", 0, 124, 1), ("PU", 32, 316, 2), ("CK", 0, 92, 1)):
            with open(os.path.join(sys.argv[1], f"sign{n}{part}.png"), "wb") as f:
                f.write(plate_sign(n, part, shift, top, reps).png())
