"""MAP34's look 3, "the recording room" (PLAN.md, "Look: MAP34 (started 2026-12-27)"): the wing as the Institute's recording
staff wired it, in the manner of MAP21's apparatus "Lamps and Reels" (tools/gfx_longrun.py, look 1): every test is recorded.
Pale grey-blue enamel edged in aluminium, tape reels, boards of small round lamps, meters with a needle, black legend plates,
film cameras on brackets, and cable in trunking from everything that is watched to what records it. NOW the reels are rusted,
the tape lies in loops on the floor, most lamps are dead.

What a look's module holds is said at gfx_look34_1.py's head. No body here is a clock (every dial is a square meter with a scale
over a needle), no lamp has a letter, nothing lies on a floor anybody walks from post to post."""
import math

from gfx import Img
from gfx_look28 import mix, mul, rnd, soft, vn
from gfx_look34 import BLACK, BRASS, CREAM, DUST, IRON, RUST, RUST_D, STEEL, Mesh, aged, board, lens, metal, plain, unit, wood

NAME = "the recording room"
MODELS = {}
ENAMEL, ALU, SLATE = (150, 170, 186), (196, 200, 204), (40, 44, 52)
TAPE, TAPE_L = (58, 36, 26), (138, 98, 72)
AMBER, MILK = (255, 186, 70), (255, 244, 214)
LEGEND, LETTER = (34, 36, 42), (238, 234, 218)


def body(name, how=""):
    def f(fn):
        MODELS[name] = (fn, how)
        return fn
    return f


def both(name, fn, *a):
    """The body NOW (name) and THEN (nameT)."""
    MODELS[name] = (lambda: fn(True, *a), "")
    MODELS[name + "T"] = (lambda: fn(False, *a), "")


# =====================================================================================================================
# materials and parts
# =====================================================================================================================
def enamel(now, c=ENAMEL, rust=0.5):
    return metal(c, now, rust, 0.05, 0.4)


def alu(now):
    return metal(mix(ALU, (150, 144, 128), 0.35) if now else ALU, now, 0.3, 0.1)


def louvres(now, step=3.2):
    m = enamel(now)

    def f(u, v, w, h, s):
        c = m(u, v, w, h, s)
        if 2 < u < w - 2 and 1.5 < v < h - 1.5:
            q = (v - 1.5) % step
            c = mul(c, 0.42 if q < 0.9 else 1.22 if q < 1.5 else 1.0)
        return c
    return f


def grille(now, step=1.5):
    """A microphone's or a speaker's face: rows of holes."""
    m = alu(now)

    def f(u, v, w, h, s):
        a, b = u % step - step / 2, v % step - step / 2
        return mul(m(u, v, w, h, s), 0.3 if math.hypot(a, b) < step * 0.32 else 1.0)
    return f


def flange(now, pack):
    """A reel's side: three round windows in the flange, the tape's pack seen in them as far as it goes."""
    base = mix(ALU, RUST, 0.45) if now else ALU

    def f(u, v, w, h, s):
        a, b = 2 * u / w - 1, 1 - 2 * v / h
        d, t = math.hypot(a, b), math.atan2(b, a)
        c = mul(base, 0.9 + 0.16 * math.cos(2 * t + 1.1) + 0.05 * rnd(int(d * w * 2), 1, s))
        for i in range(3):
            q = 2 * math.pi * i / 3 + 0.5
            e = math.hypot(a - 0.6 * math.cos(q), b - 0.6 * math.sin(q))
            if e < 0.27:
                c = mix(TAPE, TAPE_L, 0.35 * (int(d * w * 1.5) % 2)) if d < pack else (26, 28, 32)
                if e > 0.23:
                    c = mul(base, 0.55)
        if d < 0.2:
            c = mul(base, 1.18 if d > 0.09 else 0.3)
        if d > 0.94:
            c = mul(base, 1.2)
        return aged(c, u, v, s, 0.75, 0.35) if now else c
    return f


def reel(m, x, y, z, r, now, pack=0.75):
    """A tape reel on a panel's face x: two flanges, the pack between them, the spindle's cap."""
    a = alu(now)
    m.tube((x, y, z), (x + 0.4, y, z), r, a, n=20)
    if pack:
        m.tube((x + 0.4, y, z), (x + 1.8, y, z), r * pack, plain(TAPE, 0.3), n=18, caps=False)
    m.tube((x + 1.8, y, z), (x + 2.2, y, z), r, a, n=20, caps=False)
    m.disc((x + 2.25, y, z), (1, 0, 0), r, flange(now, pack), n=20, k=5)
    m.tube((x + 2.2, y, z), (x + 3.6, y, z), r * 0.13, metal(BLACK), n=8)


def meter(m, x, y, z, w, h, now, hand=70):
    """A square meter: a black case, a cream card with a scale over a short needle, a red end to it. `hand` 130 left (at rest)
    .. 50 right. (Never a clock's face: no ring, one needle from the card's foot, a scale over the top alone.)"""
    card = mix(CREAM, (150, 128, 88), 0.5) if now else (240, 234, 214)

    def f(u, v, W, H, s):
        a, b = u - W / 2, H * 0.92 - v
        d, t = math.hypot(a, b), math.degrees(math.atan2(b, a))
        R = H * 0.70
        c = card
        if 48 < t < 132:
            if abs(d - R) < 0.28:
                c = (170, 40, 30) if t < 66 else (40, 38, 36)
            elif R < d < R + 1.5 and (t + 2) % 14 < 3.4:
                c = (170, 40, 30) if t < 66 else (40, 38, 36)
        th = math.radians(hand)
        p, o = a * math.cos(th) + b * math.sin(th), -a * math.sin(th) + b * math.cos(th)
        if 0 < p < R * 0.97 and abs(o) < 0.26:
            c = (24, 22, 22)
        if v > H * 0.84:
            c = (44, 44, 48)
        return aged(c, u, v, s, 0.12, 0.4) if now else c
    m.box(x, y - w / 2, z - h / 2, x + 1.4, y + w / 2, z + h / 2, metal((36, 38, 42), now, 0.35))
    m.quad([(x + 1.5, y - w / 2 + 1, z + h / 2 - 1), (x + 1.5, y + w / 2 - 1, z + h / 2 - 1), (x + 1.5, y + w / 2 - 1, z - h / 2 + 1),
            (x + 1.5, y - w / 2 + 1, z - h / 2 + 1)], w - 2, h - 2, f, edge=False, k=6)


def lamps(cols, rows, now, r=1.5):
    """A panel of small round lamps, none lit (the lit ones are bodies of their own)."""
    ground = metal(SLATE, now, 0.25)

    def f(u, v, w, h, s):
        cw, ch = w / cols, h / rows
        i, j = int(u / cw), int(v / ch)
        a, b = u - (i + 0.5) * cw, v - (j + 0.5) * ch
        d = math.hypot(a, b)
        c = ground(u, v, w, h, s)
        if d < r:
            c = mix((116, 84, 48), (70, 48, 30), d / r)
            if math.hypot(a + r * 0.35, b + r * 0.35) < r * 0.3:
                c = (206, 190, 160)
            if now and rnd(i, j, s + 5) < 0.2:                       # broken: the socket's black
                c = (20, 18, 18)
        elif d < r + 0.5:
            c = mul(ALU, 1.0 if a + b < 0 else 0.6)
        elif d < r + 0.9:
            c = mul(c, 0.6)
        return mix(c, DUST, 0.22 * vn(u, v, 4, 3, s)) if now else c
    return f


def keys(m, x, y1, y2, z, n, now, orange=(3,)):
    w = (y2 - y1) / n
    white, red = metal((226, 222, 208), now, 0.1), metal((206, 112, 48), now, 0.1)
    for i in range(n):
        m.box(x, y1 + i * w + 0.5, z, x + 1.3, y1 + (i + 1) * w - 0.5, z + 4, red if i in orange else white)


def ribbon(m, pts, mat, wide=1.1, up=(0, 0, 1)):
    """A length of tape through pts, on its edge (its width along `up`)."""
    reg = m.painted(8, wide, mat, edge=False, shade=1.0)
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        U = [tuple(c + wide * k for c, k in zip(a, up)) for a in (p, q)]
        a, b = (i % 8) / 8, (i % 8 + 1) / 8
        m.face([U[0], U[1], q, p], [m.uv(reg, a, 0), m.uv(reg, b, 0), m.uv(reg, b, 1), m.uv(reg, a, 1)])


def tape_mat(u, v, w, h, s):
    """Brown tape: a sheen here and there."""
    return mix(TAPE, TAPE_L, soft(math.sin(u * 1.57) * 1.5 - 0.2) * 0.9)


def coils(m, x, y, n, r, seed, z=0.4):
    """Tape fallen in loops round (x, y): n turns, each its own size and lean."""
    pts = []
    for i in range(n * 14):
        t = 2 * math.pi * i / 14
        k = i // 14
        a, b = r * (0.45 + 0.75 * rnd(k, 1, seed)), r * (0.4 + 0.6 * rnd(k, 2, seed))
        cx, cy = x + r * 0.9 * (rnd(k, 3, seed) - 0.5), y + r * 1.3 * (rnd(k, 4, seed) - 0.5)
        k2 = min(n - 1, k + 1)
        nx, ny = x + r * 0.9 * (rnd(k2, 3, seed) - 0.5), y + r * 1.3 * (rnd(k2, 4, seed) - 0.5)
        f = (i % 14) / 14
        lift = max(0.0, math.sin(t + 3 * rnd(k, 5, seed))) * 3.2 * rnd(k, 6, seed)
        pts.append((cx + (nx - cx) * f + a * math.cos(t), cy + (ny - cy) * f + b * math.sin(t), z + lift))
    ribbon(m, pts, tape_mat, 1.2)
    return pts


def fall(m, a, b, sag=0.0, wide=1.2):
    """Tape hanging from a to b."""
    n = 14
    pts = [tuple(p + (q - p) * i / n for p, q in zip(a, b)) for i in range(n + 1)]
    pts = [(x + sag * math.sin(math.pi * i / n), y + 1.2 * math.sin(i * 0.9), z) for i, (x, y, z) in enumerate(pts)]
    ribbon(m, pts, tape_mat, wide, up=(0, 1, 0))


def screwed(m, x, y1, z1, y2, z2, now):
    for y in (y1 + 1.6, y2 - 1.6):
        for z in (z1 + 1.6, z2 - 1.6):
            m.tube((x, y, z), (x + 0.5, y, z), 0.7, metal(STEEL, now, 0.5), n=6)


def words(lines, now, base=LEGEND, ink=LETTER, worn=0.06):
    return board(lines, base, ink, mul(ALU, 0.8), now, 1.4, worn)


# =====================================================================================================================
# plates: black legend plates with cream letters in an aluminium frame, in the recording staff's words
# =====================================================================================================================
def plate(name, w, h, lines, now=True, k=4):
    def f():
        m = Mesh(min(k, 500 / w), now)
        m.box(0, -w / 2, 0, 1.4, w / 2, h, {"f": words(lines, now), "*": alu(now)}, faces="flrtd", edge=False)
        return m
    MODELS[name] = (f, "")


plate("p_cell", 92, 30, (("ON RECORD", 8.5), ("DAY AND NIGHT", 6)))
plate("p_shut", 92, 14, (("BLAST SHUTTER", 6.5),))
plate("p_feed", 44, 26, (("FEED", 7), ("KEEP OPEN", 4.6)))
plate("p_feedT", 44, 26, (("FEED", 7), ("KEEP OPEN", 4.6)), now=False)
plate("p_cage", 96, 28, (("KEEP CLEAR", 7.5), ("CAMERA RUNNING", 5.6)))
plate("p_rig", 128, 34, (("TEST RIG >", 13), ("NO TALKING ON A TAKE", 5.4)))
plate("p_slow", 146, 34, (("SLOW HALL >", 13), ("NO TALKING ON A TAKE", 5.4)))
plate("p_out", 118, 26, (("< WAY OUT", 14),))
plate("p_hatch", 164, 28, (("LEAVE YOUR ARMS HERE", 8), ("SHOTS SPOIL THE RECORDING", 5.2)))
plate("p_rack", 156, 26, (("COLLECT YOUR ARMS", 8.4), ("THE RECORDING IS OVER", 5)))


# =====================================================================================================================
# trunking: square sheet-metal ducts, a lid pressed on, a clip every 32; boxes where they meet
# =====================================================================================================================
def trunk(now, long, upright=False):
    m = Mesh(2, now, 0.3 if now else 0)
    e, lid, cl = enamel(now), enamel(now, mul(ENAMEL, 1.12)), alu(now)
    L = long / 2

    def bx(x1, a1, b1, x2, a2, b2, mat):
        if upright:
            m.box(x1, b1, a1, x2, b2, a2, mat)
        else:
            m.box(x1, a1, b1, x2, a2, b2, mat)
    bx(0, -L, -4, 3.2, L, 4, e)
    bx(3.2, -L, -2.8, 4.0, L, 2.8, lid)
    for i in range(max(1, long // 32)):
        c = -L + 16 + 32 * i if long >= 32 else 0
        bx(0, c - 1.4, -4.9, 4.7, c + 1.4, 4.9, cl)
    return m


for _n, _long, _up in (("t128", 128, False), ("t64", 64, False), ("t32", 32, False), ("v64", 64, True), ("v32", 32, True)):
    both(_n, trunk, _long, _up)
MODELS["t16"] = (lambda: trunk(True, 16), "")


def jbox(now):
    """A junction box, 18 square, 7 deep: its lid with four screws, a cable's gland under it."""
    m = Mesh(3, now, 0.3 if now else 0)
    m.box(0, -9, -9, 5.6, 9, 9, enamel(now))
    m.box(5.6, -8, -8, 7, 8, 8, alu(now))
    screwed(m, 7, -8, -8, 8, 8, now)
    m.box(7, -4.6, -2.2, 7.4, 4.6, 2.2, plain(LEGEND), k=4)
    return m


both("jbox", jbox)


def pick(now):
    """A post's pick-up: a small box with a microphone's grille, 10 wide and 18 high, a dead lamp under it."""
    m = Mesh(4, now, 0.3 if now else 0)
    m.box(0, -4.6, -9, 5, 4.6, 9, enamel(now))
    m.box(5, -3.6, -2.4, 5.8, 3.6, 7.8, grille(now))
    m.tube((5, 0, -5.4), (6.2, 0, -5.4), 1.5, metal(BLACK, now), n=9, capmat=plain((120, 88, 50)))
    return m


both("pick", pick)


# =====================================================================================================================
# lamp boards
# =====================================================================================================================
def spots(w, h, z0, cols, rows, chance, seed):
    """(y, z, which) of the lit lamps of a panel w by h whose foot is at z0."""
    out = []
    for i in range(cols):
        for j in range(rows):
            q = rnd(i * 3 + 1, j * 5 + 2, seed)
            if q < chance:
                out.append((-w / 2 + (i + 0.5) * w / cols, z0 + h - (j + 0.5) * h / rows, q < chance * 0.3))
    return out


@body("lboard")
def lboard():
    """A lamp board, 60 by 46, 6 deep: ten by five lamps in a slate panel, a row of keys under them."""
    m = Mesh(3, True, 0.3)
    m.box(0, -30, 0, 5, 30, 46, enamel(True))
    a = alu(True)
    for y1, y2, z1, z2 in ((-28, 28, 42.5, 44), (-28, 28, 11.5, 13), (-28, -26.5, 13, 42.5), (26.5, 28, 13, 42.5)):
        m.box(5, y1, z1, 6.4, y2, z2, a)
    m.box(5, -26.5, 13, 5.4, 26.5, 42.5, lamps(10, 5, True, 1.8), faces="f", edge=False, k=5)
    keys(m, 5, -26, 26, 4, 10, True, (2, 7))
    return m


@body("lboardlit", "bright")
def lboardlit():
    m = Mesh(4)
    A, W = lens(AMBER), lens(MILK)
    for y, z, white in spots(53, 29.5, 13, 10, 5, 0.34, 11):
        m.tube((5.4, y, z), (6.8, y, z), 1.75, W if white else A, n=10, shade=1.05)
    return m


@body("lsmall")
def lsmall():
    """A small lamp board, 34 by 22: five by three."""
    m = Mesh(4, True, 0.3)
    m.box(0, -17, -11, 4, 17, 11, enamel(True))
    m.box(4, -15.5, -9.5, 4.8, 15.5, 9.5, {"f": lamps(5, 3, True, 1.9), "*": alu(True)}, edge=False, k=5)
    return m


@body("lsmalllit", "bright")
def lsmalllit():
    m = Mesh(4)
    A, W = lens(AMBER), lens(MILK)
    for y, z, white in spots(31, 19, -9.5, 5, 3, 0.45, 4):
        m.tube((4.8, y, z), (6.2, y, z), 1.85, W if white else A, n=10, shade=1.05)
    return m


# =====================================================================================================================
# recorders
# =====================================================================================================================
def cabinet(spilt):
    """A reel cabinet, 48 wide, 20 deep, 88 high: two reels in a framed bay over the heads, meters and keys, a louvred door.
    `spilt`: its right reel run empty, the tape hanging out of the bay and in loops on the floor."""
    def f():
        m = Mesh(3, True, 0.5)
        e, a = enamel(True), alu(True)
        m.box(0, -23, 0, 18, 23, 4, metal(BLACK, True, 0.5), faces="flr")
        m.box(0, -24, 4, 19, 24, 88, {"f": metal((46, 50, 58), True, 0.3), "*": e})
        for y1, y2, z1, z2 in ((-24, 24, 84, 88), (-24, 24, 40, 43), (-24, -21.5, 43, 84), (21.5, 24, 43, 84)):       # the bay's frame
            m.box(19, y1, z1, 21, y2, z2, a)
        reel(m, 19, -10.6, 70, 10, True, 0.8)
        reel(m, 19, 10.6, 70, 10, True, 0 if spilt else 0.5)
        m.box(19, -7, 46, 22, 7, 55, a)                                                                             # the heads
        m.box(22, -4, 48, 22.6, 4, 53, plain(BLACK))
        for y in (-13, 13):
            m.tube((19, y, 52), (22.4, y, 52), 1.7, metal(STEEL, True, 0.4), n=9)
        if not spilt:                                                                                               # the tape on its way
            for p, q in (((21, -18.4, 67), (21, -14.6, 52)), ((21, -11.6, 50.6), (21, -7, 50)), ((21, 7, 50), (21, 11.6, 50.6)), ((21, 14.6, 52), (21, 15.6, 68))):
                ribbon(m, [p, q], tape_mat, 1.2, up=(1, 0, 0))
        m.box(19, -24, 28, 20, 24, 40, e, faces="flrtd")
        meter(m, 20, -15, 34, 13, 9, True, 126)
        meter(m, 20, 0, 34, 13, 9, True, 129)
        keys(m, 20, 8, 22, 32, 4, True, (0,))
        m.box(19, -22, 6, 20.2, 22, 27, louvres(True))
        m.box(20.2, 16, 14, 21.8, 18, 20, a)
        if spilt:
            fall(m, (22.5, 9, 62), (25, 6, 1), 4)
            fall(m, (22, -13, 50), (27, -4, 1), 5)
            coils(m, 30, 3, 7, 11, 5)
        return m
    return f


MODELS["cab"] = (cabinet(False), "")
MODELS["cabx"] = (cabinet(True), "")


@body("shelf")
def shelf():
    """The reels' store, 48 wide, 20 deep, 88 high: four shelves of tape boxes on their edges, some leaning, some gone."""
    m = Mesh(3, True, 0.5)
    e, a = enamel(True), alu(True)
    m.box(0, -24, 0, 1, 24, 88, metal((66, 74, 84), True, 0.4), faces="f")
    for y in (-24, 22.4):
        m.box(0, y, 0, 19, y + 1.6, 88, e)
    cols = [(118, 60, 44), (62, 82, 98), (168, 156, 124), (86, 96, 74), (150, 118, 62)]

    def spine(c):
        def f(u, v, w, h, s):
            q = mul(c, 0.9 + 0.15 * vn(u, v, 1, 6, s))
            if 3 < v < 9 and 0.35 < u < w - 0.35:                       # its label, a line of writing down it
                q = (206, 196, 164) if not (abs(u - w / 2) < 0.3 and int(v * 1.6) % 3) else (70, 60, 56)
            return mix(q, DUST, 0.25 + 0.2 * vn(u, v, 2, 5, s))
        return f
    mats = [spine(c) for c in cols]
    side = [plain(mix(mul(c, 0.8), DUST, 0.3)) for c in cols]
    for n, z in enumerate((3, 24.5, 46, 67.5)):
        m.box(0, -22.4, z - 1.6, 19, 22.4, z, {"f": a, "*": e})
        y, i = -21.8, 0
        while y < 19.6:
            i += 1
            q = rnd(i, n, 7)
            if q < 0.13:
                y += 2.7
                continue
            c = int(rnd(i, n, 9) * 5)
            y0 = y
            lean = 2.6 if rnd(i - 1, n, 7) < 0.13 and i > 1 else 0      # (it leans over the gap before it)
            m.box(2 + 2 * rnd(i, n, 3), y0, z, 17.4 - 1.5 * rnd(i, n, 4), y0 + 2.4, z + 16, {"f": mats[c], "*": side[c]}, faces="ftlr", k=4,
                  turn=(lambda p, z=z, lean=lean: (p[0], p[1] - lean * (p[2] - z) / 16, p[2])))
            y += 2.6
    m.box(0, -24, 86.4, 19, 24, 88, e)
    m.box(19, -11, 81.5, 19.6, 11, 86.8, {"f": words((("REELS", 3.2),), True), "*": a}, faces="f", edge=False, k=6)
    return m


@body("wallreel")
def wallreel():
    """The booth's recorder, hung on its wall: 48 wide, 72 high, 9 deep: two reels, meters, a row of keys."""
    m = Mesh(3, True, 0.3)
    e, a = enamel(True), alu(True)
    m.box(0, -24, 0, 7, 24, 72, {"f": metal((46, 50, 58), True, 0.3), "*": e})
    for y1, y2, z1, z2 in ((-24, 24, 69, 72), (-24, 24, 28, 31), (-24, -21.5, 31, 69), (21.5, 24, 31, 69)):
        m.box(7, y1, z1, 9, y2, z2, a)
    reel(m, 7, -10.6, 56, 10, True, 0.7)
    reel(m, 7, 10.6, 56, 10, True, 0.6)
    m.box(7, -7, 33, 9.6, 7, 42, a)
    m.box(9.6, -4, 35, 10.2, 4, 40, plain(BLACK))
    for p, q in (((9, -17.6, 52), (9, -7, 37)), ((9, 7, 37), (9, 16.6, 53))):
        ribbon(m, [p, q], tape_mat, 1.2, up=(1, 0, 0))
    m.box(7, -24, 0, 8, 24, 28, e, faces="flrtd")
    meter(m, 8, -12, 19.5, 18, 12, True, 128)
    meter(m, 8, 12, 19.5, 18, 12, True, 124)
    keys(m, 8, -20, 20, 4, 9, True, (4,))
    return m


def recorder(now):
    """K's recorder beside the tank, 44 wide, 18 deep, 82 high: two reels on its front, meters, lamps, a louvred door; the
    tank's cable goes in at its top. NOW one reel has run off, its tape on the floor."""
    m = Mesh(3, now, 0.5 if now else 0)
    e, a = enamel(now), alu(now)
    m.box(0, -21, 0, 16, 21, 4, metal(BLACK, now, 0.5), faces="flr")
    m.box(0, -22, 4, 17, 22, 82, {"f": metal((52, 58, 68), now, 0.3), "*": e})
    for y1, y2, z1, z2 in ((-22, 22, 79, 82), (-22, 22, 41, 44), (-22, -19.8, 44, 79), (19.8, 22, 44, 79)):
        m.box(17, y1, z1, 19, y2, z2, a)
    reel(m, 17, -9.8, 66.5, 9.2, now, 0.8)
    reel(m, 17, 9.8, 66.5, 9.2, now, 0 if now else 0.45)
    m.box(17, -6, 46, 20, 6, 54, a)
    m.box(20, -3.4, 48, 20.6, 3.4, 52.4, plain(BLACK))
    if not now:
        for p, q in (((19, -17, 63), (19, -6, 50)), ((19, 6, 50), (19, 14, 63))):
            ribbon(m, [p, q], tape_mat, 1.2, up=(1, 0, 0))
    m.box(17, -22, 26, 18, 22, 41, e, faces="flrtd")
    m.box(18, -19, 33.5, 18.6, 19, 39.5, {"f": lamps(9, 1, now, 1.5), "*": a}, edge=False, k=5)
    keys(m, 18, -19, 19, 27.6, 9, now, (8,))
    m.box(17, -20, 6, 18.2, 20, 25, louvres(now))
    m.tube((9, 0, 82), (9, 0, 85), 3.4, metal(IRON, now, 0.5), n=10)
    if now:
        fall(m, (20.6, 9, 58), (24, 4, 1), 4)
        coils(m, 27, 2, 6, 9, 9)
    return m


both("rec", recorder)


def gauges(now):
    """The tank's gauge board, 46 wide, 58 high: a wide meter over two small ones, three knobs, its plate."""
    m = Mesh(3, now, 0.3 if now else 0)
    e, a = enamel(now), alu(now)
    m.box(0, -23, 0, 4, 23, 58, a)
    m.box(4, -21.5, 1.5, 4.8, 21.5, 56.5, e)
    meter(m, 4.8, 0, 43, 36, 20, now, 128 if now else 82)
    meter(m, 4.8, -10, 24, 17, 12, now, 130 if now else 96)
    meter(m, 4.8, 10, 24, 17, 12, now, 126 if now else 70)
    for y in (-13, 0, 13):
        m.tube((4.8, y, 12.6), (7.6, y, 12.6), 2.6, metal((40, 42, 46), now, 0.3), n=12)
        m.box(7.6, y - 0.4, 12.6, 8, y + 0.4, 15, plain(LETTER))
    m.box(4.8, -15, 2.4, 5.4, 15, 8.4, {"f": words((("TANK", 3.6),), now), "*": a}, faces="f", edge=False, k=6)
    m.tube((2, 0, 58), (2, 0, 76), 1.4, alu(now), n=7)
    return m


both("gauges", gauges)


def hang(a, b, sag, n=9):
    return [tuple(p + (q - p) * i / n - (sag * math.sin(math.pi * i / n) if k == 2 else 0) for k, (p, q) in enumerate(zip(a, b))) for i in range(n + 1)]


def cable(m, pts, r, mat):
    for p, q in zip(pts, pts[1:]):
        m.tube(p, q, r, mat, n=7, caps=False)
    for p in pts[1:-1]:
        m.ball(p, r, mat, n=6, m=4)


def tankcable(now):
    """From the recorder's top up its wall, over by a hook in the ceiling (160) to a gland in the tank's cap. The thing at the
    recorder's: x north out of the wall, y to the west; the tank's middle is 127 north and 56 east. NOW it hangs torn."""
    m = Mesh(2, now, 0.0)
    rub = metal((44, 42, 44), now, 0.05, dirt=0.5)
    ir = metal(IRON, now, 0.6)
    m.box(0, -3, 118, 4, 3, 122, ir)
    cable(m, [(9, 0, 84), (8, 0, 92), (3.4, 0, 100), (3, 0, 120), (3, 0, 146)], 1.5, rub)
    m.box(0, -3, 142, 5, 3, 147, ir)
    hook = (62, -26, 155)
    m.tube((62, -26, 152), (62, -26, 160), 0.8, ir, n=6)
    m.tube((62, -26, 158.6), (62, -26, 160), 4, ir, n=9)
    cable(m, hang((3, 0, 146), hook, 12), 1.5, rub)
    if not now:
        cable(m, hang(hook, (110, -46, 124), 6) + [(112, -47, 121)], 1.5, rub)
        m.tube((112, -47, 119), (112, -47, 124), 3.2, metal(BRASS), n=10)
    else:
        end = (66, -29, 104)
        cable(m, [hook, (65, -28, 146), (66.5, -29, 126), end], 1.5, rub)
        for i in range(5):                                              # its wires, bare
            t = 1.26 * i
            m.tube(end, (end[0] + 3 * math.cos(t), end[1] + 3 * math.sin(t), end[2] - 6 - i % 2), 0.35, metal((190, 112, 62), True, 0.1), n=5)
    return m


both("tankcable", tankcable)


def desk(now):
    """The rig's recorder desk, 148 wide, 28 deep, its panel 86 high: two pedestals of drawers, a linoleum top, the upright
    with two pairs of reels, four meters and a lamp field between them; on the top a microphone, the log, headphones."""
    m = Mesh(3, now, 0.45 if now else 0)
    e, a = enamel(now), alu(now)
    W = 74
    for y1, y2 in ((-W + 2, -34), (34, W - 2)):
        m.box(2, y1, 3, 25, y2, 28, e, faces="flr")
        m.box(4, y1 + 2, 0, 23, y2 - 2, 3, metal(BLACK, now, 0.4), faces="flr")
        for i in range(3):
            m.box(25, y1 + 1.5, 4 + 8 * i, 26, y2 - 1.5, 11 + 8 * i, e)
            m.box(26, (y1 + y2) / 2 - 5, 7 + 8 * i, 27.2, (y1 + y2) / 2 + 5, 8.4 + 8 * i, a)
    m.box(1, -34, 2, 3, 34, 28, metal((70, 78, 88), now, 0.4), faces="f")

    def lino(u, v, w, h, s):
        c = mul((82, 96, 92), 0.9 + 0.2 * vn(u, v, 3, 2, s))
        return mix(c, DUST, 0.3 * vn(u, v, 13, 7, s)) if now else c
    m.box(0, -W, 28, 28, W, 30.5, {"t": lino, "*": a})
    # the upright
    m.box(0, -W, 30.5, 9, W, 86, {"f": metal((52, 58, 68), now, 0.25), "*": e})
    for y1, y2, z1, z2 in ((-W, W, 83.5, 86), (-W, W, 30.5, 32.5), (-W, -W + 2.5, 32.5, 83.5), (W - 2.5, W, 32.5, 83.5), (-26, -23.6, 32.5, 83.5), (23.6, 26, 32.5, 83.5)):
        m.box(9, y1, z1, 10.6, y2, z2, a)
    for side in (-1, 1):
        for i, q in enumerate((-1, 1)):
            y = side * 49 + q * 11.6
            reel(m, 9, y, 67, 11, now, 0 if now and (side, q) == (1, 1) else (0.8, 0.45)[i])
        m.box(9, side * 49 - 8, 37, 12, side * 49 + 8, 48, a)
        m.box(12, side * 49 - 5, 39.5, 12.6, side * 49 + 5, 45.5, plain(BLACK))
        if not (now and side == 1):
            for p, q in (((11, side * 49 - 19.8, 60), (11, side * 49 - 8, 42)), ((11, side * 49 + 8, 42), (11, side * 49 + 17, 61))):
                ribbon(m, [p, q], tape_mat, 1.3, up=(1, 0, 0))
    for y, h in ((-12, 78), (12, 104)):
        meter(m, 9, y, 71, 21, 15, now, 128 if now else h)
    m.box(9, -21, 47, 9.8, 21, 61, {"f": lamps(11, 3, now, 1.4), "*": a}, edge=False, k=5)
    keys(m, 9, -21, 21, 40, 12, now, (5, 11))
    m.box(9, -17, 33.6, 9.8, 17, 38.6, {"f": words((("RIG RECORDER", 2.8),), now), "*": a}, faces="f", edge=False, k=6)
    m.box(0, -4, 86, 4, 4, 96, e, faces="flr")                       # its cables, up under the gallery
    # on the top: the microphone, the log, the headphones
    m.tube((18, -26, 30.5), (18, -26, 32), 3.4, metal((46, 48, 52), now, 0.3), n=12)
    m.path([(18, -26, 32), (18, -26, 38), (20, -25.4, 42)], 0.5, alu(now), n=6)
    m.tube((20, -25.4, 42), (22.4, -24.6, 45.4), 1.7, grille(now, 1.0), n=9, capmat=alu(now))

    def page(u, v, w, h, s):
        c = (204, 192, 158) if now else (238, 234, 220)
        if 1.2 < u % (w / 2) < w / 2 - 1.2 and 1.6 < v < h - 1.2 and v % 1.4 < 0.45 and vn(u, v, 0.9, 1.4, 5) > 0.35:
            c = (84, 78, 78)
        if abs(u - w / 2) < 0.35:
            c = mul(c, 0.6)
        return mix(c, DUST, 0.3 * vn(u, v, 5, 5, 8)) if now else c
    m.box(14, 6, 30.5, 25, 23, 31.7, {"t": page, "*": plain((52, 66, 82))}, k=5, edge=False)
    ear = metal((40, 42, 46), now, 0.1)
    for y in (-44, -37):
        m.tube((19, y, 30.6), (19, y, 33), 2.7, ear, n=11, capmat=plain((66, 60, 58)))
    m.path([(19, -44, 32), (15, -43, 33.5), (13, -40.5, 34), (15, -38, 33.5), (19, -37, 32)], 0.55, alu(now), n=6)
    if now:                                                          # the run-off reel's tape, over the edge to the floor
        fall(m, (12.4, 56, 58), (17, 54, 31.4), 2)
        coils(m, 19, 52, 3, 5, 3, 30.9)
        fall(m, (28.4, 54, 30), (30, 52, 1), 1.5)
        coils(m, 31, 50, 7, 10, 13)
    return m


both("desk", desk)


# =====================================================================================================================
# cameras: a film camera with a two-lobed magazine
# =====================================================================================================================
def camera(m, now, at=(0, 0, 0), down=0.0):
    """A film camera about `at` looking to +x: its body, the magazine's two lobes on it, the lens in its hood, the finder at
    its side. `down`: how many degrees it looks down."""
    first = len(m.v)
    crk, a = metal((58, 64, 72), now, 0.55), alu(now)
    m.box(-11, -4.5, -6, 9, 4.5, 6, crk)
    m.box(-9, 4.5, -4.5, 7, 5.1, 4.5, enamel(now), faces="fbrtd")                                   # the loading door
    m.box(9, -3.8, -4.6, 10.4, 3.8, 4.6, a)
    m.tube((10.4, 0, 0), (15, 0, 0), 2.9, metal((38, 40, 44), now, 0.2), n=12)
    m.tube((15, 0, 0), (18.6, 0, 0), 3.0, metal((38, 40, 44), now, 0.2), r2=4.7, n=12, caps=False)    # the hood
    m.disc((15.3, 0, 0), (1, 0, 0), 2.6, lens_glass(now), n=12, k=6)
    for x in (-6.4, 5.4):                                                                          # the magazine
        m.tube((x, -3, 12.6), (x, 3, 12.6), 6.8, crk, n=18, capmat=magazine(now))
        m.tube((x, 3, 12.6), (x, 4, 12.6), 1.4, a, n=8)
    m.box(-5, -2.6, 6, 4, 2.6, 9.6, crk, faces="fblr")
    m.tube((-9, -6.6, 2.6), (6, -6.6, 2.6), 1.5, metal((38, 40, 44), now, 0.3), n=8)                  # the finder
    m.box(-2, -5.6, 1.6, 0, -4.5, 3.6, a)
    m.tube((-11, 2, -2), (-13, 2, -2), 1.6, metal(BLACK, now), n=8)                                  # its cable's plug
    c, s = math.cos(math.radians(down)), math.sin(math.radians(down))
    for i in range(first, len(m.v)):
        x, y, z = m.v[i]
        m.v[i] = (at[0] + x * c + z * s, at[1] + y, at[2] - x * s + z * c)


def lens_glass(now):
    def f(u, v, w, h, s):
        a, b = 2 * u / w - 1, 1 - 2 * v / h
        d = math.hypot(a, b)
        c = mix((92, 116, 150), (14, 18, 30), min(1, d * 1.2))
        if math.hypot(a + 0.32, b - 0.36) < 0.24:
            c = (226, 238, 250)
        return mix(c, DUST, 0.45) if now else c
    return f


def magazine(now):
    m = metal((74, 82, 92), now, 0.5)

    def f(u, v, w, h, s):
        d = math.hypot(2 * u / w - 1, 1 - 2 * v / h)
        return mul(m(u, v, w, h, s), 1.25 if d > 0.9 else 0.7 if d > 0.82 else 1.15 if 0.42 < d < 0.48 else 1)
    return f


def cam(now):
    m = Mesh(3, now, 0.3 if now else 0)
    camera(m, now, (0, 0, 0), 22)
    return m


both("cam", cam)


def bracket(now):
    """What a camera hangs on: a plate on the wall, an arm 22 out with a stay under it, the head under the camera; its cable up
    the wall in a tube to the trunking."""
    m = Mesh(3, now, 0.3 if now else 0)
    ir, a = metal(IRON, now, 0.55), alu(now)
    m.box(0, -5, -20, 1.4, 5, -4, ir)
    screwed(m, 1.4, -5, -20, 5, -4, now)
    m.box(1.4, -1.6, -11, 24, 1.6, -8.4, ir)
    m.tube((1.4, 0, -18.5), (17, 0, -10.6), 0.9, ir, n=7)
    m.tube((22, 0, -11.4), (22, 0, -5.2), 2.6, a, n=11)
    m.tube((1.6, 0, -4), (1.6, 0, 40), 1.2, a, n=7)
    return m


both("brk", bracket)


@body("tripod")
def tripod():
    """A film camera on a tripod, looking to +x, its lens 57 over the floor; a cable down a leg."""
    m = Mesh(3, True, 0.4)
    w, a = wood((128, 96, 58), True, 30, "v"), alu(True)
    m.tube((0, 0, 43), (0, 0, 48), 3.6, a, n=12)
    m.tube((0, 0, 48), (0, 0, 51), 5, metal(IRON, True, 0.5), n=12)
    for i in range(3):
        t = math.radians(60 + 120 * i)
        c, s = math.cos(t), math.sin(t)
        for k in (-1.1, 1.1):                                          # (each leg two staves, then one)
            m.tube((2.6 * c - k * s, 2.6 * s + k * c, 44.5), (9.6 * c - k * s, 9.6 * s + k * c, 21), 0.75, w, n=6)
        m.tube((9 * c, 9 * s, 23), (15 * c, 15 * s, 1.2), 1.0, w, n=7)
        m.tube((8.6 * c, 8.6 * s, 24.2), (9.6 * c, 9.6 * s, 20.8), 2.0, a, n=8)
        m.tube((15 * c, 15 * s, 2), (15.4 * c, 15.4 * s, 0), 0.8, metal(IRON, True, 0.7), r2=0.3, n=6)
        m.tube((0, 0, 21), (9.6 * c, 9.6 * s, 22), 0.5, a, n=5)
    camera(m, True, (0, 0, 57), 0)
    cable(m, [(-13, 2, 55), (-16, 3, 46), (-14, 3, 24), (-17, 2, 1), (-30, 0, 0.9)], 0.8, metal((44, 42, 44), True, 0.05, dirt=0.5))
    return m


# =====================================================================================================================
# the signal lamp: the lit box of a studio's door
# =====================================================================================================================
def rec_face(lit):
    return board((("RECORDING", 6.2),), (255, 232, 176) if lit else (112, 104, 88), (64, 30, 12) if lit else (46, 40, 36), (150, 92, 40) if lit else (70, 64, 54), not lit, 1.2, 0.04)


@body("signal")
def signal():
    """The box over a door where recording goes on, 58 wide, 20 high, 9 deep: a hood, a glass with RECORDING on it (here out)."""
    m = Mesh(4, True, 0.3)
    e, a = enamel(True), alu(True)
    m.box(0, -29, 0, 8, 29, 20, e)
    for y1, y2, z1, z2 in ((-29, 29, 17.6, 20), (-29, 29, 0, 2.4), (-29, -26.6, 2.4, 17.6), (26.6, 29, 2.4, 17.6)):
        m.box(8, y1, z1, 9.4, y2, z2, a)
    m.box(8, -26.6, 2.4, 8.3, 26.6, 17.6, rec_face(False), faces="f", edge=False)
    m.box(0, -30, 20, 13, 30, 21, a)
    m.tube((3, 0, 21), (3, 0, 26), 1.6, a, n=8)
    return m


@body("signallit", "bright")
def signallit():
    m = Mesh(4)
    m.box(8.3, -26.6, 2.4, 8.7, 26.6, 17.6, rec_face(True), faces="f", edge=False, n=(0.42, -0.36, 0.83))
    return m


# =====================================================================================================================
# the end's sign of slowness: a broken lamp fitting, its sparks, what they have burnt
# =====================================================================================================================
SPARK_Z = 194


@body("fitting")
def fitting():
    """A tube lamp's fitting, 100 long, come off one of its two chains under the ceiling (256): its far end (+x, north) still
    hangs, its near end is down at 200 with the wires torn out, over (0, 0)."""
    m = Mesh(3, True, 0.3)
    c, ir = metal((206, 204, 188), True, 0.7), metal(IRON, True, 0.7)
    a, b = (4.0, 200.0), (98.0, 238.0)                                 # (x, z) of its ends
    d = unit((b[0] - a[0], 0, b[1] - a[1]))
    L = math.hypot(b[0] - a[0], b[1] - a[1])

    def T(p):                                                          # along it, across, up from its foot -> the room's
        return (a[0] + p[0] * d[0] - p[2] * d[2], p[1], a[1] + p[0] * d[2] + p[2] * d[0])
    m.box(0, -4, 2, L, 4, 7, c, turn=T)                                 # the channel
    for y in (-1, 1):                                                   # its reflector's two wings
        m.quad([T((0, y * 4, 4)), T((L, y * 4, 4)), T((L, y * 11, -1.6)), T((0, y * 11, -1.6))], L, 9, c)
    for x in (1.5, L - 1.5):
        for y in (-5, 5):
            m.box(x - 1.5, y - 1.3, -2, x + 1.5, y + 1.3, 2.4, metal(BLACK, True, 0.3), turn=T)
    glass = metal((176, 182, 178), True, 0.05)
    m.tube(T((L - 3, -5, -0.6)), T((L * 0.42, -5, -0.6)), 1.5, glass, n=9)                          # one tube in it still, one broken off
    m.tube(T((L - 3, 5, -0.6)), T((L * 0.8, 5, -0.6)), 1.5, glass, n=9)
    m.tube(T((3, 5, -0.6)), T((13, 5, -0.6)), 1.5, glass, n=9)
    for i in range(6):                                                  # the far chain
        z = b[1] + 6 + 2.4 * i
        m.tube((b[0] - 6, -0.5 if i % 2 else 0.5, z), (b[0] - 6, 0.5 if i % 2 else -0.5, z + 2.6), 0.6, ir, n=5)
    m.tube((b[0] - 6, 0, 254.6), (b[0] - 6, 0, 256), 4, ir, n=9)
    m.tube((12, 0, 254.6), (12, 0, 256), 4, ir, n=9)                      # the near one, broken
    for i in range(5):
        m.tube((12 + 0.4 * i, 0.5 if i % 2 else -0.5, 254.6 - 2.6 * i), (12 + 0.4 * i, -0.5 if i % 2 else 0.5, 252 - 2.6 * i), 0.6, ir, n=5)
    rub = metal((44, 42, 44), True, 0.05)
    m.tube((26, 0, 254), (26, 0, 256), 5, metal(BLACK, True, 0.4), n=10)
    cable(m, [(26, 0, 255), (22, 1, 244), (12, 2, 231), (5, 2, 219), (0, 1, 207), (-1, 0.4, SPARK_Z + 5)], 1.0, rub)       # its cable, pulled out
    for i in range(4):
        t = 1.57 * i + 0.4
        m.tube((-1, 0.4, SPARK_Z + 5), (-1 + 2.4 * math.cos(t), 0.4 + 2.4 * math.sin(t), SPARK_Z + (1 if i % 2 else 2)), 0.35, metal((206, 122, 66), True, 0.1), n=5)
    return m


@body("arc", "bright")
def arc():
    """The spark standing between the bare wires."""
    m = Mesh(6)
    for i in range(6):
        t = 1.05 * i
        m.tube((-1, 0.4, SPARK_Z + 1.6), (-1 + 3.4 * math.cos(t), 0.4 + 3.4 * math.sin(t), SPARK_Z + 1.6 + 2.2 * math.sin(2.3 * i)), 0.5,
               plain((206, 226, 255), 0.02), r2=0.1, n=5, shade=1.1)
    m.ball((-1, 0.4, SPARK_Z + 1.6), 1.6, plain((255, 255, 255), 0.0), n=8, m=6, shade=1.1)
    return m


@body("scorch", "clear")
def scorch():
    """The floor under it, burnt: black in the middle, brown to its ragged edge, small pits, ash."""
    m = Mesh(2.5)

    def f(u, v, w, h, s):
        a, b = u / w * 2 - 1, v / h * 2 - 1
        t = math.atan2(b, a)
        d = math.hypot(a, b) / (0.72 + 0.12 * math.sin(3 * t + 0.6) + 0.08 * math.sin(7 * t) + 0.1 * vn(u, v, 6, 6, 3))
        if d > 1:
            return (0, 0, 0, 0)
        c = mix((14, 12, 12), (66, 44, 30), soft((d - 0.35) * 1.7))
        n = vn(u, v, 1.6, 1.6, 12)
        if n > 0.86:
            c = (150, 142, 132) if rnd(int(u), int(v), 4) > 0.5 else (4, 4, 4)
        return (*c, int(236 * (1 - soft((d - 0.45) * 1.8) * 0.85)))
    m.quad([(-34, -36, 0.45), (-34, 36, 0.45), (34, 36, 0.45), (34, -36, 0.45)], 72, 68, f, edge=False, n=(0, 0, 1), shade=1.0)
    return m


def spark(frame):
    """J4SP (map34look.zs: Map34Spark), at half scale: A a spark as it falls, its tail over it; B, C it bursts on the floor."""
    def f(out):
        if frame == "A":
            im = Img(14, 30, (0, 0, 0, 0))
            for y in range(30):
                for x in range(14):
                    dx, dy = x - 6.5, y - 23
                    r = math.hypot(dx, dy) / 4.4 if dy > 0 else math.hypot(dx / max(0.25, 4.4 * (1 + dy / 24)), 0) if dy > -23 else 9
                    if r < 1:
                        k = soft(1 - r)
                        c = mix((255, 128, 24), (255, 250, 214), min(1, k * 1.7) * (1 if dy > -8 else 0.45))
                        im.px[y * 14 + x] = tuple(int(q) for q in c) + (int(255 * min(1, 0.25 + 1.6 * k) * (1 if dy > -6 else max(0.0, 1 + (dy + 6) / 18))),)
            return im.png(grab=(7, 23))
        im = Img(40, 26, (0, 0, 0, 0))
        n = "BC".index(frame)
        for a in range(7):
            t = math.pi * (a + 0.5) / 7
            r1, r2 = (3, 11) if n == 0 else (9, 17)
            for q in range(24):
                r = r1 + (r2 - r1) * q / 23
                x, y = 20 + r * math.cos(t), 22 - r * math.sin(t) * (0.55 + 0.45 * rnd(a, 2, 5))
                for dx in (0, 1):
                    i, j = int(x + dx), int(y)
                    if 0 <= i < 40 and 0 <= j < 26:
                        im.px[j * 40 + i] = (255, 236, 170, 255) if n == 0 else (255, 160, 60, 220 - 5 * q)
        return im.png(grab=(20, 23))
    return f


PICS = {f"sprites/J4SP{_f}0.png": spark(_f) for _f in "ABC"}


# =====================================================================================================================
# the four groups
# =====================================================================================================================
def old(then):
    return "T" if then else ""


def put(d, name, x, y, z, ang, then=False, reach=0):
    """Placed; on a line between two sectors, half a unit along the wall."""
    try:
        d.put(name, x, y, z, ang, then, reach=reach)
    except AssertionError:
        ax = (0.5, 0) if ang in (90, 270) else (0, 0.5)
        d.put(name, x + ax[0], y + ax[1], z, ang, then, reach=reach)


def run(d, x1, y1, x2, y2, ang, z, then=False):
    """Trunking along a wall from (x1, y1) to (x2, y2), its front to `ang`, its middle z over the part's floor."""
    n = abs(x2 - x1) + abs(y2 - y1)
    assert n % 16 == 0 and (x1 == x2 or y1 == y2), (x1, y1, x2, y2)
    ux, uy, at = (x2 - x1) / n, (y2 - y1) / n, 0
    while at < n:
        w = next(w for w in (128, 64, 32, 16) if w <= n - at)
        put(d, f"t{w}" + old(then), x1 + ux * (at + w / 2), y1 + uy * (at + w / 2), z, ang, then, reach=70 if w == 128 else 0)
        at += w


def drop(d, x, y, ang, top, foot, then=False):
    """Trunking down a wall from `top` to `foot` or up to 31 over it (what is put at the foot covers that)."""
    z = top
    while z - foot >= 32:
        w = 64 if z - foot >= 64 else 32
        put(d, f"v{w}" + old(then), x, y, z - w / 2, ang, then)
        z -= w
    return z


def solid(d, x, y, r, high, then=False):
    d.place(20302, x, y, 0, 0, then, args=(-1, 0, r, high))


def lampboard(d, x, y, z, ang, small=False, lit=True, radius=96):
    n = "lsmall" if small else "lboard"
    d.put(n, x, y, z, ang)
    if lit:
        d.put(n + "lit", x, y, z, ang)
        if radius:
            a = math.radians(ang)
            d.light(x + 16 * math.cos(a), y + 16 * math.sin(a), z + (0 if small else 26), radius, (190, 150, 90))


def watch(d, x, y, z, wall, to, then=False):
    """A camera on a bracket on the wall at (x, y), whose front is to `wall`, looking at the place `to`."""
    a = math.radians(wall)
    px, py = x + 22 * math.cos(a), y + 22 * math.sin(a)
    d.put("brk" + old(then), x, y, z, wall, then)
    d.put("cam" + old(then), px, py, z, round(math.degrees(math.atan2(to[1] - py, to[0] - px))) % 360, then)


def spec(d):
    TR = 124
    # H, by the cell: its lamp board (dead) and plate, the reel cabinets in the corner beyond, where nobody walks
    d.put("p_cell", 560, 895, 64, 270)
    lampboard(d, 474, 895, 58, 270, lit=False)
    drop(d, 474, 895, 270, TR - 4, 104)
    for x, name in ((640, "cabx"), (690, "cab")):
        d.put(name, x, 895.5, 0, 270)
        for k in (-13, 13):
            solid(d, x + k, 885, 10, 88)
        drop(d, x, 895, 270, TR - 4, 88)
    run(d, 448, 895, 768, 895, 270, TR)
    d.put("jbox", 767, 886, TR, 180)
    run(d, 767, 896, 767, 0, 180, TR)
    # ... the south wall: the camera on its tripod, square before the cell, its recorder and the reels' store beside it
    run(d, 768, 1, 368, 1, 90, TR)
    d.put("jbox", 376, 1, TR, 90)
    d.put("jbox", 767, 10, TR, 180)
    d.put("tripod", 384, 38, 0, 90)
    solid(d, 384, 38, 14, 60)
    for x, name in ((470, "cabx"), (520, "shelf")):
        d.put(name, x, 0.5, 0, 90)
        for k in (-13, 13):
            solid(d, x + k, 11, 10, 88)
        if name != "shelf":
            drop(d, x, 1, 90, TR - 4, 88)
    d.put("signal", 384, 1, 92, 90)                                     # ... over it the signal lamp, still lit: the one light here
    d.put("signallit", 384, 1, 92, 90)
    d.light(384, 26, 100, 160, (190, 150, 90))
    d.put("p_shut", 767, 288, 101, 180)
    # F: a lamp board by the cell's other mouth, a camera on the cell, a cabinet in the far corner
    lampboard(d, 474, 993, 58, 90, lit=False)
    drop(d, 474, 993, 90, TR - 4, 104)
    run(d, 448, 993, 640, 993, 90, TR)
    d.put("jbox", 639, 1002, TR, 180)
    run(d, 639, 992, 639, 1632, 180, TR)
    watch(d, 639, 1190, 94, 180, (384, 1000))
    d.put("jbox", 639, 1622, TR, 180)
    run(d, 640, 1631, 176, 1631, 270, TR)
    d.put("cab", 216, 1631.5, 0, 270)
    for k in (-13, 13):
        solid(d, 216 + k, 1621, 10, 88)
    drop(d, 216, 1631, 270, TR - 4, 88)
    d.put("p_shut", 384, 1631, 101, 270)
    # K, at both times: the recorder beside the tank, its cable to the tank's cap, the gauge board, the plate at the wheel
    for then in (True, False):
        t = old(then)
        d.put("rec" + t, 852, 160.5, 0, 90, then)
        for k in (-13, 13):
            solid(d, 852 + k, 169, 9, 82, then)
        d.put("tankcable" + t, 852, 161, 0, 90, then, reach=150)
        d.put("gauges" + t, 906, 161, 40, 90, then)
        d.put("p_feed" + t, 1017, 161, 44, 90, then)


def rig(d):
    TR, G = 262, 96
    # the ring of trunking under the hall's ceiling: the north wall, the west wall with the way in's neck, the south wall, the
    # east wall as far as F (where the far board hangs)
    run(d, 1408, 1599, 0, 1599, 270, TR)
    run(d, 1, 1600, 1, 1088, 0, TR)
    run(d, 0, 1087, -32, 1087, 270, TR)
    run(d, -31, 1088, -31, 960, 0, TR)
    run(d, -32, 961, 0, 961, 90, TR)
    run(d, 1, 960, 1, 0, 0, TR)
    run(d, 0, 1, 1408, 1, 90, TR)
    run(d, 1407, 0, 1407, 896, 180, TR)
    # a pick-up at each post, down from the ring
    for x, y, ang, foot in ((1, 1092.5, 0, 58), (1407, 1580, 180, G + 58), (366, 1, 90, G + 58), (1407, 888, 180, G + 58)):
        d.put("jbox", x, y + (4 if y == 1092.5 else 0), TR, ang)
        z = drop(d, x, y, ang, TR - 4, foot)
        d.put("pick", x, y, z - 6, ang)
    d.put("pick", 912, 657, -32 + 41, 90)                               # (the booth's goes into its floor)
    put(d, "v32", 912, 657, -32 + 16, 90)
    # a camera on each post
    watch(d, 1, 1290, 226, 0, (40, 1120))
    watch(d, 1180, 1599, G + 122, 270, (1376, 1536))
    watch(d, 506, 1, G + 122, 90, (320, 40))
    watch(d, 1407, 620, G + 122, 180, (1344, 856))
    watch(d, 1086, 879, 66, 270, (912, 704))
    watch(d, 1, 650, G + 122, 0, (384, 800), then=True)
    # the recorder desk against the north gallery's face, its trunk down through the gallery's floor
    for then in (False, True):
        drop(d, 1, 1486, 0, TR - 4, G + 4, then)
        d.put("jbox" + old(then), 1, 1486, G + 8, 0, then)
        d.put("desk" + old(then), 300, 1471.5, 0, 270, then, reach=80)
    for i in range(5):
        solid(d, 244 + 28 * i, 1458, 14, 86)
    d.put("lboard", 420, 1471, 34, 270)
    d.put("lboardlit", 420, 1471, 34, 270)
    d.light(420, 1452, 60, 96, (190, 150, 90))
    # the booth: two recorders on its west wall, a lamp board between its two ways out
    for y in (796, 848):
        d.put("wallreel", 881, y, -32 + 22, 0)
        put(d, "v32", 881, y, -32 + 94 + 16, 0)
    lampboard(d, 992, 879, -32 + 46, 270, radius=80)
    # THEN: SPAN's pick-up up the pillar, the cross-walk's trunk
    z = drop(d, 415, 845, 180, 320, G + 58, True)
    d.put("pickT", 415, 845, z - 6, 180, True)
    run(d, 1, 1600, 1, 0, 0, TR, True)


def end(d):
    TR = 188
    run(d, 0, 511, 1088, 511, 270, TR)
    run(d, 1, 512, 1, 320, 0, TR)
    d.put("jbox", 1, 500, TR, 0)
    # the cabinets along the north wall, in neither cage's sight
    for i, name in enumerate(("shelf", "cab", "cabx", "cab")):
        x = 140 + 50 * i
        d.put(name, x, 511.5, 0, 270)
        for k in (-13, 13):
            solid(d, x + k, 501, 10, 88)
        if name != "shelf":
            drop(d, x, 511, 270, TR - 4, 88)
    lampboard(d, 420, 511, 56, 270, radius=112)
    drop(d, 420, 511, 270, TR - 4, 102)
    # a camera at each cage, a plate over each
    watch(d, 1, 326, 150, 0, (-60, 240))
    watch(d, 722, 511, 150, 270, (640, 580))
    d.put("p_cage", 1, 240, 133, 0)
    d.put("p_cage", 640, 511, 133, 270)
    # 5: the broken fitting, what falls from it, the floor under it
    d.put("fitting", 400, 297, 0, 90, reach=130)
    d.put("arc", 400, 297, 0, 90, reach=130)
    d.put("scorch", 400, 297, 0, 90)
    d.leak(400, 296, SPARK_Z, 3)
    d.light(400, 290, SPARK_Z - 4, 120, (150, 170, 220))
    d.light(400, 290, 24, 72, (180, 110, 50))


def joins(d):
    import map_borrowed as B
    x1, y1, x2, y2 = B.PASS45
    d.z = B.Z4
    n = (x2 - x1) // 16 * 16
    run(d, x1, y2 - 1, x1 + n, y2 - 1, 270, 134)
    for x in (x1 + 128, x1 + 512, x1 + 896):
        d.put("jbox", x + 0.5, y2 - 1, 134, 270)
        drop(d, x + 0.5, y2 - 1, 270, 130, 98)
        lampboard(d, x + 0.5, y2 - 1, 88, 270, small=True, radius=112)
    d.put("p_rig", x1 + 288, y2 - 1, 60, 270)
    # behind W, south, east
    d.z, TR = B.Z5, 112
    ax1, ay1, ax2, ay2 = B.PASS_A
    run(d, ax2, ay2 - 1, ax2 - 128, ay2 - 1, 270, TR)
    d.put("jbox", ax2 - 1, ay2 - 12, TR, 180)
    cx1, cy1, cx2, cy2 = B.PASS_C
    run(d, ax2 - 1, ay2, ax2 - 1, cy2, 180, TR)
    lampboard(d, ax2 - 1, ay2 - 32, 80, 180, small=True, radius=112)
    lampboard(d, ax2 - 1, (ay2 + cy2) / 2 + 0.5, 80, 180, small=True, radius=112)
    d.put("jbox", cx1 + 10, cy2 - 1, TR, 270)
    run(d, cx1, cy2 - 1, cx2, cy2 - 1, 270, TR)
    for i in range(3):
        lampboard(d, cx1 + 100 + 272 * i, cy2 - 1, 80, 270, small=True, radius=112)
    d.put("p_slow", cx1 + 236, cy2 - 1, 54, 270)
    sx1, sy1, sx2, sy2 = B.START_E
    run(d, sx1 + 1, cy2, sx1 + 1, sy2, 0, TR)
    run(d, sx1, sy2 - 1, sx1 + 224, sy2 - 1, 270, TR)
    d.put("jbox", sx1 + 10, sy2 - 1, TR, 270)
    d.put("p_slow", sx1 + 130, sy2 - 1, 54, 270)
    lampboard(d, sx1 + 34, sy2 - 1, 80, 270, small=True, radius=112)
    # the hatch: the signal lamp, lit, and what the recording staff ask
    d.z = 0
    d.put("p_hatch", 256, 5, 5, 90)
    d.put("signal", 436, 1, 96, 90)
    d.put("signallit", 436, 1, 96, 90)
    d.light(436, 22, 104, 96, (190, 150, 90))
    put(d, "v64", 436, 1, 154, 90)
    # the way out: the same lamp, out; the rack
    d.z = B.ZE
    wx1, wy1, wx2, wy2 = B.WAY_OUT
    run(d, wx1 + 1, wy2, wx1 + 1, wy1, 0, TR)
    d.put("p_out", wx1 + 1, wy2 - 120, 60, 0)
    lampboard(d, wx1 + 1, wy2 - 40, 80, 0, small=True, radius=112)
    lampboard(d, wx1 + 1, wy1 + 70, 80, 0, small=True, radius=112)
    d.put("p_rack", wx2 - 1, (B.RACK[1] + B.RACK[3]) / 2, 7, 180)
    d.put("signal", wx2 - 1, wy2 - 30, 76, 180)
