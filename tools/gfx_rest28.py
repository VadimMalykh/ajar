"""The sawhorses under the door rests' rails (tools/dress28.py, rest(): MAP28's wing on the 13th and the 15th and its yard
THEN, MAP22's corner THEN; PLAN.md, "MAP28: the sawhorses, ..."): Wavefront models of the trial bay's kit
(tools/gfx_bay22.py; the class AjarBayPart, frames I and J; src/modeldef.txt), with a skin of their own in the rail's deal
(gfx_return_dress.WOOD, the pictures AJ28ART and AJ28ARF), so that the rail and what it lies on read as one piece.
A sawhorse: a beam square to the rail, its top at the rail's underside; near each end of it two legs let into its sides and
splayed along the rail (he sees the A from the front), a brace nailed across each A at a third of its height, a stretcher on
the two braces. Coordinates at angle 0: x out of the wall behind (BACK short of it: the thing stands that far off the wall),
y along the rail, z up from the floor. The As are the same whatever the beam's length (dress28.REST_BEAMS)."""
import random

from dress28 import REST_BACK, REST_BEAMS, REST_RAIL
from gfx import Img, shade
from gfx_bay22 import Bay, grain
from gfx_bench import cross, sub
from gfx_return_dress import WOOD

SKIN = 256
TONES, PLANK_W, PLANK_H, GRAIN = 8, 128, 24, 1.5                # the wood by the way a face looks: a plank's picture each
END_Y, END = 8 * 14, 16                                         # the sawn ends: a cell each tone, END square, 2 dots a unit
NAIL_Y = END_Y + END                                            # the nails' heads
PLANK_Y = NAIL_Y + 8                                            # (the planks under them, two across)

TOP = REST_RAIL[0]                                              # the beam's top: the rail lies on it
BEAM = (4.5, 5)                                                 # across, high
LEG = (4.4, 4)                                                  # a leg: across (level, as its foot is cut), deep
SPLAY = (0.8, 8)                                                # its inner edge from the A's middle: at its top, at the floor
LEG_TOP = TOP - 0.6
BRACE = (15, 19.5, 1.6)                                         # from, to, thick
IN = 2                                                          # the legs this far in from the beam's ends


class Rest(Bay):
    def face(self, pts, mat, n=None, bright=False):
        n = n or cross(sub(pts[1], pts[0]), sub(pts[2], pts[0]))
        pts = list(pts) + [pts[-1]] * (4 - len(pts))
        k = min(TONES - 1, int(self.lit(n) * TONES))
        if mat == "nail":
            x, y = k * 8, NAIL_Y
            uv = ((x + 2, y + 2), (x + 6, y + 2), (x + 6, y + 6), (x + 2, y + 6))
            return self.quad(pts, [(p / SKIN, 1 - q / SKIN) for p, q in uv], n)
        size = lambda i, j: sum((p - q) ** 2 for p, q in zip(pts[i], pts[j])) ** 0.5       # noqa: E731
        a, b = size(0, 1), size(1, 2)
        if max(a, b) < 6:                                       # a sawn end: its rings
            x, y = k * END, END_Y
            u, v = min(a * 2, END - 2), min(b * 2, END - 2)
            x, y = x + (END - u) / 2, y + (END - v) / 2
            uv = ((x, y), (x + u, y), (x + u, y + v), (x, y + v))
        else:
            x, y = (k % 2) * PLANK_W, PLANK_Y + (k // 2) * (PLANK_H + 2)
            long, wide = min(max(a, b) * GRAIN, PLANK_W - 2), min(min(a, b) * GRAIN, PLANK_H - 2)
            u, v = x + 1 + self.rnd.uniform(0, PLANK_W - 2 - long), y + 1 + self.rnd.uniform(0, PLANK_H - 2 - wide)
            uv = ((u, v), (u + long, v), (u + long, v + wide), (u, v + wide))
            if a < b:                                           # (the grain runs along the face's longer side)
                uv = (uv[0], uv[3], uv[2], uv[1])
        self.quad(pts, [(p / SKIN, 1 - q / SKIN) for p, q in uv], n)


def sawhorse(long):
    m = Rest()
    x0, x1 = 0.3 - REST_BACK, long - REST_BACK - 0.3            # (clear of the wall; the rail's face a hair before it)
    w, h = BEAM
    m.box(x0, -w / 2, TOP - h, x1, w / 2, TOP, "deal")
    across, deep = LEG
    a, b = SPLAY
    z1, z2, thick = BRACE
    edge = lambda z: b + (a - b) * z / LEG_TOP + across         # noqa: E731  (a leg's outer edge at z)
    for x, out in ((x0 + IN, -1), (x1 - IN - deep, 1)):         # the two As, the brace on the outer face of each
        for s in (-1, 1):
            m.beam((x, s * b, 0), (0, s * across, 0), (0, s * (a - b), LEG_TOP), (deep, 0, 0), "deal")
        f = x + deep if out > 0 else x - thick
        lo, hi = edge(z1) - 0.5, edge(z2) - 0.5                 # its ends cut along the legs
        p = lambda i, y, z: (f + i * thick, y, z)               # noqa: E731
        for i, n in ((0, -1), (1, 1)):
            m.face([p(i, -lo, z1), p(i, lo, z1), p(i, hi, z2), p(i, -hi, z2)], "deal", (n, 0, 0))
        m.face([p(0, -hi, z2), p(0, hi, z2), p(1, hi, z2), p(1, -hi, z2)], "deal", (0, 0, 1))
        m.face([p(0, -lo, z1), p(0, lo, z1), p(1, lo, z1), p(1, -lo, z1)], "deal", (0, 0, -1))
        for s in (-1, 1):
            m.face([p(0, s * lo, z1), p(1, s * lo, z1), p(1, s * hi, z2), p(0, s * hi, z2)], "deal", (0, s, 0.2))
            y = s * (edge((z1 + z2) / 2) - across / 2)          # two nails at each leg
            g = f + thick if out > 0 else f
            for d, z in ((-0.9, z1 + 1.2), (0.9, z2 - 1.2)):
                m.rod((g, y + d, z), (g + 0.25 * out, y + d, z), 0.42, "nail", 6)
    m.box(x0 + IN - thick + 0.2, -1.9, z2, x1 - IN + thick - 0.2, 1.9, z2 + 3.6, "deal")       # the stretcher
    return m


def skin():
    im = Img(SKIN, SKIN, WOOD)
    r = random.Random(2871)
    for k in range(TONES):
        f = 0.42 + 0.72 * k / (TONES - 1)
        cx, cy = 5 + r.uniform(-2, 2), 19                       # the heart of the tree, under the piece
        for y in range(END):
            for x in range(END):
                ring = ((x - cx) ** 2 + (y - cy) ** 2) ** 0.5
                im.set(k * END + x, END_Y + y, shade(WOOD, f * 1.04 * (0.80 if ring % 3 < 1 else 1.0) * r.uniform(0.94, 1.05)))
        im.rect(k * 8, NAIL_Y, k * 8 + 8, NAIL_Y + 8, shade((112, 112, 118), f))
        g = grain(PLANK_W, PLANK_H, shade(WOOD, f), 2880 + k, False)
        x0, y0 = (k % 2) * PLANK_W, PLANK_Y + (k // 2) * (PLANK_H + 2)
        for y in range(PLANK_H):
            im.px[(y0 + y) * SKIN + x0:(y0 + y) * SKIN + x0 + PLANK_W] = [list(q) for q in g.px[y * PLANK_W:(y + 1) * PLANK_W]]
    return im


def make(out):
    out["models/ajrest28.png"] = skin().png()
    for long, (frame, name) in REST_BEAMS.items():
        out[f"models/{name}.obj"] = sawhorse(long).obj()
        out[f"sprites/AJ8B{'ABCDEFGHIJ'[frame]}0.png"] = Img(4, 4, WOOD).png()      # (the models' sprites: never seen)
