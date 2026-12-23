"""The builders' board BEFORE in MAP24's yard A (PLAN.md, "MAP24 and the story: one history", item 5; "MAP24: one history,
as built"; placed by tools/map_lefthanging.py, SITE_BOARD; the class AjarSiteBoard, src/zscript/hanging.zs;
src/modeldef.txt): what the endurance wing is built for, ten years before THEN: clocks. STORY.md, point 1.

A body, not a picture: six boards nailed to two square posts, a weather board over them, two ledges and two raking struts
behind, trodden clay round the feet; one Wavefront model (models/ajsite.obj) and its skin (models/ajsite.png), DOTS dots a
unit. Coordinates are the game's at angle 0: x the way the board faces, y to the right as one looks at it, z up from the
ground. The front is a signwriter's: the site board's colours on the old building (gfx_look24_2.p_plan BEFORE: oxblood,
cream and gilt), the letters drawn by gfx_title's pen (strokes, smooth edges), over planed boards whose grain and joints
show through the paint. The weather of a site: the paint worn off along the joints and at the ends, a little rust under
each nail, clay splashed up from the ground. Light is painted: from above, the front and the left."""
import math

import gfx_title as T
from gfx import Img
from gfx_dogs3 import vn
from gfx_fire27 import Mesh
from gfx_power import h32, mix, shade

DOTS = 4
W, FOOT, HIGH, THICK = 128, 34, 72, 2.5     # the board: its width, the height of its foot, its own height, its thickness
PLANK = 12                                  # a board's height: six of them
POST_Y, POST = 56, 5                        # the posts' middles either side of the board's, and their side
POST_TOP = 104                              # (under the weather board)
CAP_W, CAP_D, CAP_H = 134, 8, 2             # the weather board
SKIN_W, SKIN_H = 1024, 512
OXB, OXB_D = (112, 47, 39), (66, 26, 22)
CREAM, GILT, GILT_D = (240, 230, 200), (232, 192, 98), (92, 58, 22)
DEAL = (186, 148, 98)                       # raw deal: the back, the posts
NAIL = (70, 68, 70)
CLAY = (150, 122, 82)

TITLE = "ENDURANCE WING"
WORDS = [                                   # (the line, its capitals' height, its top under the board's top, gilt)
    ("THE INSTITUTE", 5.0, 6.0, True),
    (TITLE, 9.4, 14.5, False),
    ("FOR THE CLOCK DEPARTMENT", 5.6, 28.5, True),
    ("ROOMS FOR CLOCKS TO RUN", 5.4, 41.5, False),
    ("FOR YEARS UNDER WATCH,", 5.4, 50.0, False),
    ("EACH IN A ROOM OF ITS OWN", 5.4, 58.5, False),
]
RULE = 37.2                                 # the gilt rule's height under the board's top


class Sign(T.Pen):
    """A signwriter's block letter: flat ends, no edge of its own."""
    cap, small, weight, butt, edge, track = 10, 8, 1.7, True, 0, 0.55


PEN = Sign()


def wide(s, cap):
    return sum(PEN.glyph(ch, cap, res=1)[1] for ch in s)


def letters(im, s, cx, y, cap, ink, a=0.96):
    """s centred on cx (units), its capitals from y down: brushed, so a little thin where the brush ran dry."""
    x = cx - wide(s, cap) / 2
    for n, ch in enumerate(s):
        g, adv = PEN.glyph(ch, cap, res=DOTS, ink=(ink, ink))
        if g is not None:
            ox, oy = round(x * DOTS), round((y - 0.5) * DOTS + (h32(n, len(s), 71) - 0.5))
            for gy in range(g.h):
                for gx in range(g.w):
                    c = g.px[gy * g.w + gx]
                    X, Y = ox + gx, oy + gy
                    if c[3] and 0 <= X < im.w and 0 <= Y < im.h:
                        k = c[3] / 255 * a * (0.9 + 0.1 * vn(X, Y * 3, 73, 9))
                        q = im.px[Y * im.w + X]
                        im.px[Y * im.w + X] = [round(q[i] + (c[i] - q[i]) * k) for i in range(3)] + [255]
        x += adv


def grain(x, y, seed):
    """The grain along x: a factor round 1, long and fine, with a knot here and there."""
    warp = 5 * vn(x, y, seed, 70)
    k = 1 + 0.12 * (vn(x // 9, int(y * 1.0 + warp), seed + 1, 1.6) - 0.5) + 0.06 * (h32(x // 5, y, seed + 2) - 0.5)
    kx, ky = 60 + int(h32(x // 260, 0, seed + 3) * 140), 6 + int(h32(x // 260, 1, seed + 3) * 30)
    d = math.hypot((x % 260 - kx) / 2.2, y % 48 - ky)
    if d < 7:
        k *= 0.72 + 0.04 * d + 0.06 * math.sin(d * 2.4)
    return k


def timber(w, h, seed, base=DEAL, k=1.0):
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            im.set(x, y, tuple(int(max(0, min(255, v * k * grain(x, y, seed)))) for v in base))
    return im


def nail(im, x, y, rust=0):
    for dy in range(-2, 3):
        for dx in range(-2, 3):
            d = math.hypot(dx, dy)
            if d < 2.3:
                im.set(x + dx, y + dy, shade(NAIL, 1.5 if dx + dy < -1 else 0.7 if dx + dy > 1 else 1.0))
    for j in range(rust):                                       # its rust, run down the paint
        for dx in (-1, 0, 1):
            X, Y = x + dx, y + 3 + j
            if 0 <= Y < im.h:
                p = im.px[Y * im.w + X]
                f = 0.5 * (1 - j / rust) * (1.0 if dx == 0 else 0.5)
                im.set(X, Y, mix(tuple(p[:3]), (134, 78, 42), f))


def joints(im, dark):
    """The joints between the boards: the gap, the lower board's lit edge, the upper one's shadow."""
    pl = PLANK * DOTS
    for k in range(1, HIGH // PLANK):
        for x in range(im.w):
            y = k * pl
            for dy, f in ((-2, 0.86), (-1, dark), (0, dark * 0.8), (1, 1.14)):
                p = im.px[(y + dy) * im.w + x]
                im.set(x, y + dy, tuple(int(min(255, v * f)) for v in p[:3]))


def front():
    w, h = W * DOTS, HIGH * DOTS
    pl = PLANK * DOTS
    raw = timber(w, h, 811, (178, 142, 98))
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            p = y // pl
            g = grain(x + 97 * p, y, 811 + p)
            tone = 1.06 - 0.12 * y / h + 0.05 * (h32(p, 3, 77) - 0.5) + 0.05 * (vn(x, y, 79, 60) - 0.5)
            im.set(x, y, tuple(int(max(0, min(255, v * tone * (1 + (g - 1) * 0.55)))) for v in OXB))
    # the painted border: a gilt line, a fine one inside it
    for a, t, c in ((9, 3, GILT), (15, 1, shade(GILT, 0.8))):
        im.frame(a, a, w - a, h - a, c, t)
    for x in range(w // 2 - 52 * DOTS, w // 2 + 52 * DOTS):     # the rule, thinning out to its ends, a lozenge in it
        f = 1 - abs(x - w / 2) / (52 * DOTS)
        for y in range(int(RULE * DOTS), int(RULE * DOTS) + (3 if f > 0.25 else 2 if f > 0.1 else 1)):
            im.set(x, y, GILT)
    for dy in range(-6, 7):
        for dx in range(-(8 - abs(dy) * 8 // 6), 9 - abs(dy) * 8 // 6):
            im.set(w // 2 + dx, int(RULE * DOTS) + 1 + dy, GILT if dy < 1 else shade(GILT, 0.8))
    for s, cap, y, gilt in WORDS:
        assert wide(s, cap) <= W - 12, (s, wide(s, cap))
        if s == TITLE:                                          # its block shade, down and to the right
            for k in range(5, 0, -1):
                letters(im, s, W / 2 + k / DOTS, y + k / DOTS, cap, OXB_D, 1.0)
        elif gilt:
            letters(im, s, W / 2 + 1.5 / DOTS, y + 1.5 / DOTS, cap, OXB_D, 0.9)
        letters(im, s, W / 2, y, cap, GILT if gilt else CREAM)
    joints(im, 0.5)
    # worn: the paint off along the joints, at the ends and the foot, in small ragged pieces: the wood under it
    for y in range(h):
        j = min(y % pl, pl - 1 - y % pl)
        for x in range(w):
            e = min(x, w - 1 - x)
            near = max(0.0, 1 - j / 5) * 0.30 + max(0.0, 1 - e / 12) * 0.32 + max(0.0, 1 - (h - 1 - y) / 12) * 0.26
            if near and vn(x, y * 2, 83, 11) * 0.8 + h32(x // 2, y // 2, 84) * 0.2 < near * 0.95:
                im.set(x, y, tuple(raw.px[y * w + x][:3]))
    for x in range(w):                                          # the weather board's shadow on the top board
        for y in range(0, 14):
            p = im.px[y * w + x]
            im.set(x, y, shade(tuple(p[:3]), 0.62 + 0.38 * y / 14))
    for k in range(HIGH // PLANK):                              # two nails to a board at each post
        for sx in (-1, 1):
            for dy in (0.27, 0.73):
                x = int((W / 2 + sx * POST_Y) * DOTS + (h32(k, sx, 85) - 0.5) * 5)
                nail(im, x, int((k + dy) * pl), 6 + int(h32(k * 2 + int(dy * 4), sx, 86) * 16))
    for _ in range(420):                                        # clay splashed up from the ground, thinner higher up
        a, b, c = h32(_, 1, 87), h32(_, 2, 87), h32(_, 3, 87)
        x, y, r = int(a * w), int(h - 1 - b * b * 62), 0.6 + 1.7 * c * c
        for yy in range(int(y - r), int(y + r) + 1):
            for xx in range(int(x - r), int(x + r) + 1):
                if 0 <= xx < w and 0 <= yy < h and math.hypot(xx - x, yy - y) <= r:
                    im.set(xx, yy, mix(tuple(im.px[yy * w + xx][:3]), CLAY, 0.7))
    return im


def back():
    """The boards from behind: raw deal in shade, a wash of the priming run through at the joints, the nails clenched."""
    w, h = W * DOTS, HIGH * DOTS
    pl = PLANK * DOTS
    im = Img(w, h)
    for y in range(h):
        for x in range(w):
            p = y // pl
            k = 0.70 * (1 + 0.08 * (h32(p, 5, 91) - 0.5)) * grain(x + 61 * p, y, 821 + p)
            im.set(x, y, tuple(int(max(0, min(255, v * k))) for v in DEAL))
    joints(im, 0.42)
    for x in range(w):
        for y in range(0, 12):
            im.set(x, y, shade(tuple(im.px[y * w + x][:3]), 0.7 + 0.3 * y / 12))
    return im


# the skin: name -> (x, y, picture)
def sheet():
    P = {"front": (0, 0, front()), "back": (512, 0, back())}
    n = 448
    for k, (nm, tone) in enumerate((("up", 1.08), ("fore", 0.96), ("left", 0.84), ("right", 0.62), ("rear", 0.70), ("under", 0.42))):
        im = timber(n, 24, 831 + k, DEAL, tone)                 # a stick's faces, by the way they look (cut to length)
        for x in range(n):
            im.set(x, 0, shade(tuple(im.px[x][:3]), 1.12))
            im.set(x, 23, shade(tuple(im.px[23 * n + x][:3]), 0.8))
        P[nm] = (0, 292 + 26 * k, im)
    cap = timber(CAP_W * DOTS, 32, 841, OXB, 1.12)              # the weather board: painted, worn at its edge
    for x in range(cap.w):
        for y in range(32):
            if vn(x, y * 2, 843, 9) < 0.2 + (0.22 if y > 27 else 0):
                cap.set(x, y, tuple(int(v * 0.95 * grain(x, y, 844)) for v in DEAL))
    P["cap"] = (452, 292, cap)
    end = Img(16, HIGH * DOTS)                                  # the boards' sawn ends
    for y in range(end.h):
        for x in range(16):
            r = math.hypot(x - 6, (y % 48) - 60) % 5
            j = min(y % 48, 47 - y % 48)
            end.set(x, y, tuple(int(v * (0.78 + 0.05 * r) * (0.45 if j < 1 else 1)) for v in DEAL))
    turned = Img(end.h, 16)
    for y in range(end.h):
        for x in range(16):
            turned.px[x * end.h + y] = list(end.px[y * 16 + x])
    P["ends"] = (452, 328, turned)
    clay = Img(64, 64)
    for y in range(64):
        for x in range(64):
            clay.set(x, y, tuple(int(v * (0.86 + 0.22 * vn(x, y, 851, 7) + 0.1 * h32(x, y, 852))) for v in CLAY))
    P["clay"] = (452, 350, clay)
    return P


def skin(P):
    im = Img(SKIN_W, SKIN_H, (120, 96, 66))
    for x0, y0, p in P.values():
        assert x0 + p.w <= SKIN_W and y0 + p.h <= SKIN_H
        for y in range(p.h):
            im.px[(y0 + y) * SKIN_W + x0:(y0 + y) * SKIN_W + x0 + p.w] = [list(q) for q in p.px[y * p.w:(y + 1) * p.w]]
    return im


def model(P):
    m = Mesh()

    def quad(pts, name, box=None, turn=False):
        """A face: its corners top left, top right, foot right, foot left as one looks at it, and the piece of the picture
        `name` (box, in its dots; the whole without)."""
        x0, y0, p = P[name]
        a, b, c, d = box or (0, 0, p.w, p.h)
        uv = [(a, b), (c, b), (c, d), (a, d)]
        if turn:
            uv = [(a, d), (a, b), (c, b), (c, d)]
        m.quad([tuple(q) for q in pts], [((x0 + u) / SKIN_W, 1 - (y0 + v) / SKIN_H) for u, v in uv])

    def upright(x1, x2, y1, y2, z1, z2):
        """A post's four sides, the grain up it."""
        L, t = (z2 - z1) * DOTS, POST * DOTS
        for nm, (xa, ya), (xb, yb) in (("fore", (x2, y1), (x2, y2)), ("right", (x2, y2), (x1, y2)),
                                       ("rear", (x1, y2), (x1, y1)), ("left", (x1, y1), (x2, y1))):
            quad([(xa, ya, z2), (xb, yb, z2), (xb, yb, z1), (xa, ya, z1)], nm, (0, 0, min(448, L), t), turn=True)

    def beam(x1, x2, y1, y2, z1, z2):
        """A ledge across the back."""
        L = min(448, (y2 - y1) * DOTS)
        t, d = int((z2 - z1) * DOTS), int((x2 - x1) * DOTS)
        quad([(x1, y2, z2), (x1, y1, z2), (x1, y1, z1), (x1, y2, z1)], "fore", (0, 0, L, t))
        quad([(x1, y2, z2), (x2, y2, z2), (x2, y1, z2), (x1, y1, z2)], "up", (0, 0, L, d), turn=True)
        quad([(x1, y2, z1), (x2, y2, z1), (x2, y1, z1), (x1, y1, z1)], "under", (0, 0, L, d), turn=True)

    # the board (its back at x 0, its face at THICK)
    y1, y2, z1, z2 = -W / 2, W / 2, FOOT, FOOT + HIGH
    quad([(THICK, y1, z2), (THICK, y2, z2), (THICK, y2, z1), (THICK, y1, z1)], "front")
    quad([(0, y2, z2), (0, y1, z2), (0, y1, z1), (0, y2, z1)], "back")
    for y in (y1, y2):
        quad([(0, y, z2), (THICK, y, z2), (THICK, y, z1), (0, y, z1)], "ends", (0, 0, HIGH * DOTS, 10), turn=True)
    quad([(0, y1, z1), (0, y2, z1), (THICK, y2, z1), (THICK, y1, z1)], "under", (0, 0, 448, 10))
    # the weather board, sloping to the front
    c1, c2, xa, xb = -CAP_W / 2, CAP_W / 2, -POST - 0.5, THICK + 2.5
    za, zb = z2 + CAP_H + 1.4, z2 + CAP_H
    n = CAP_W * DOTS
    quad([(xa, c1, za), (xa, c2, za), (xb, c2, zb), (xb, c1, zb)], "cap", (0, 0, n, 32))
    quad([(xb, c1, zb), (xb, c2, zb), (xb, c2, zb - CAP_H), (xb, c1, zb - CAP_H)], "cap", (0, 22, n, 30))
    quad([(xa, c2, za), (xa, c1, za), (xa, c1, za - CAP_H), (xa, c2, za - CAP_H)], "under", (0, 0, 448, 8))
    quad([(xa, c1, za - CAP_H), (xa, c2, za - CAP_H), (xb, c2, zb - CAP_H), (xb, c1, zb - CAP_H)], "under", (0, 0, 448, 20))
    for y in (c1, c2):
        quad([(xa, y, za), (xb, y, zb), (xb, y, zb - CAP_H), (xa, y, za - CAP_H)], "left", (0, 0, 32, 8))
    # the posts, the ledges between them, the raking struts, the clay trodden round their feet
    for s in (-1, 1):
        yy = s * POST_Y
        upright(-POST, 0, yy - POST / 2, yy + POST / 2, 0, POST_TOP + 0.6)
        a, b = yy - 1.5 + s * 4, yy + 1.5 + s * 4                # (nailed to the post's outer side)
        top, foot, t = (-2.5, 78), (-30, 0), 3.6
        dx, dz = foot[0] - top[0], foot[1] - top[1]
        ln = math.hypot(dx, dz)
        nx, nz = -dz / ln * t / 2, dx / ln * t / 2
        q = [(top[0] + nx, top[1] + nz), (top[0] - nx, top[1] - nz), (foot[0] - nx, foot[1] - nz), (foot[0] + nx, foot[1] + nz)]
        L = min(448, int(ln * DOTS))
        for y, nm in ((a, "left"), (b, "right")):
            quad([(q[0][0], y, q[0][1]), (q[1][0], y, q[1][1]), (q[2][0], y, q[2][1]), (q[3][0], y, q[3][1])], nm,
                 (0, 0, L, 14), turn=True)
        for (i, j), nm in (((0, 3), "under"), ((1, 2), "up"), ((0, 1), "up")):
            quad([(q[i][0], a, q[i][1]), (q[i][0], b, q[i][1]), (q[j][0], b, q[j][1]), (q[j][0], a, q[j][1])], nm,
                 (0, 0, L if j != 1 else 14, 12), turn=True)
        for cx, cy, r, hh in ((-POST / 2, yy, 9, 4), (foot[0], yy + s * 4, 6, 3)):
            ring = [(cx + r * math.cos(k * math.pi / 4) * (0.85 + 0.3 * h32(k, s + 5, 861)),
                     cy + r * math.sin(k * math.pi / 4) * (0.85 + 0.3 * h32(k, s + 7, 861)), 0.05) for k in range(8)]
            tip = [(cx + 0.42 * (x - cx), cy + 0.42 * (y - cy), hh) for x, y, _ in ring]
            for k in range(8):
                j = (k + 1) % 8
                quad([tip[k], tip[j], ring[j], ring[k]], "clay", (6 * k, 0, 6 * k + 12, 24))
            quad([tip[0], tip[2], tip[4], tip[6]], "clay", (20, 30, 44, 54))
            quad([tip[1], tip[3], tip[5], tip[7]], "clay", (20, 30, 44, 54))
    for z in (FOOT + 14, FOOT + 54):
        beam(-3, 0, -POST_Y + POST / 2, POST_Y - POST / 2, z, z + 5)
    return m


def make(out):
    P = sheet()
    out["models/ajsite.png"] = skin(P).png()
    out["models/ajsite.obj"] = model(P).obj()
    out["sprites/AJ4SA0.png"] = Img(4, 4, DEAL).png()           # (the model's sprite: never seen)


if __name__ == "__main__":                                      # python3 gfx_siteboard.py <folder>: the pictures, to look at
    import sys
    P = sheet()
    for nm in ("front", "back"):
        open(f"{sys.argv[1]}/site_{nm}.png", "wb").write(P[nm][2].png())
    open(f"{sys.argv[1]}/site_skin.png", "wb").write(skin(P).png())
    open(f"{sys.argv[1]}/site.obj", "wb").write(model(P).obj())
