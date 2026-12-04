"""MAP25's looks, the art (the map's side, what hangs where and what each region wears taken: tools/look25.py; read
its docstring first).

Half I, "The Institute" (looks 1 to 3 alike): the plain level's walls are not repainted. Pictures are painted over
the plain wall of their own place (gfx_look24.picture: `w` a Wall already painted with MAP11's wall there, "Thaw"
THEN and "Post Box" NOW, w.canvas for MAP21's painters), in MAP21's look 1 "Lamps and Reels" (tools/gfx_longrun.py,
tools/gfx_look24_4.py): cream and pale grey-blue enamel, aluminium, black legend plates with white capitals, one
orange accent; no large field of saturated green, blue, red or yellow. NOW (MAP21's rule): what hung or stood THEN
(boards, cabinets, shelves) leaves its ghost (gfx_look24_4.ghost); plates, built-in hatches, pipes and paper stay,
dulled, rusted or yellowed. PICTURES: kind -> painter(w, spec, time); spec["F"] is the floor of the place, spec["C"]
its ceiling, spec["w"] the width, and the place's parameters (look25.places). SPRITES: the Institute's things, frame
by frame of AJ5Z (look25.SPRITES): painter() -> (Img, grab). Names: pictures AJ5Q<nnn><T|N> (a clock THEN also
AJ5Q<nnn>Q, its twin at a quarter to: p_clock), the pieces' aliases
AJ5U<part><role><shift> (copies of MAP11's AJI<part>3, shifted), sprites AJ5Z<frame>0. The duct's pipe runs (real
sectors, map_opendoor.Level.duct): their faces AJDUM<T|N> (the main's, 24 high) and AJDUB<T|N> (the small bore's, 16)
and their flats AJDUFM<T|N>, AJDUFB<T|N> (pipe_face, pipe_flat): THEN painted (GB), NOW rusted; the pictures on them
(the valve on the bore, two branches from the main: p_valve, p_pipes) start or end at the pipe.

Half II, Doom's looks: data only, one module a look (tools/gfx_look25_<n>.py; gfx_look25_1.py is the model and says
how to write another). module(n) gives look n (0: the plain level's own Doom look, map_opendoor.DOOMLOOK; a module
not written yet: look 1's under its number, said in the build). Doom's things are Ajar's own actor AjarDecorDoom
showing the IWAD's sprites by name (src/zscript/decor25.zs KINDS; doom_kinds() reads them from there).
"""
import importlib
import math
import os
import random
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from gfx import Img, text                                                  # noqa: E402
from gfx_look24 import NOW, THEN, mix, shade, text_width, picture          # noqa: E402
import gfx_longrun as LR                                                    # noqa: E402
import gfx_look24_4 as G4                                                  # noqa: E402
from gfx_longrun import ALU, AMBER, CREAM, GB, INK, KEY, ORANGE, RUST, bevel, cyl_v, cyl_h, glass_glint, lamp  # noqa

WHITE, PLATE_N, WHITE_N, ALU_N = G4.WHITE, G4.PLATE_N, G4.WHITE_N, G4.ALU_N
ORANGE_N = (150, 104, 70)
DUST = (120, 112, 96)
YELLOWED = (222, 204, 150)


# =============================================================================================================
# THE DOOM LOOKS
# =============================================================================================================
ROLES = ("wall", "trim", "jamb", "panel", "step", "floor", "ceil", "lamp", "notice", "pic64", "pic128", "pipe",
         "pipeflat")


class DoomLook:
    """A Doom look's data (gfx_look25_<n>.REGIONS and DEFAULT) as look25.py asks for it."""

    def __init__(self, n, mod):
        self.n, self.mod = n, mod

    def region(self, name):
        d = dict(getattr(self.mod, "DEFAULT", {}))
        d.update(self.mod.REGIONS.get(name, {}))
        assert "wall" in d, f"look {self.n}: the region {name} has no wall"
        d.setdefault("trim", d["wall"])
        d.setdefault("jamb", d["trim"])
        d.setdefault("panel", d["wall"])
        d.setdefault("step", d["wall"])
        d.setdefault("lamp", d["ceil"])
        d.setdefault("notice", d["jamb"])
        d.setdefault("pic64", d["panel"])
        d.setdefault("pic128", d["wall"])
        d.setdefault("pipe", d["trim"])
        d.setdefault("pipeflat", d["ceil"])
        d.setdefault("pics", {})
        d.setdefault("things", ())
        return d

    def picture(self, name, kind, w):
        d = self.region(name)
        if kind in d["pics"]:
            return d["pics"][kind]
        return d.get(f"pic{w}", d["wall"])


class PlainLook:
    """Look 0: the plain level's own Doom look (map_opendoor.DOOMLOOK), every piece and picture the region's wall."""

    def region(self, name):
        import map_opendoor as M
        import look25
        r = {v: k for k, v in look25.NAME.items()}[name]
        d = M.DOOMLOOK[r]
        wall = next(v for k, v in d.items() if str(k) in look25.WALL_PARTS)
        floor = next(v for k, v in d.items() if str(k)[:1] == "F")
        ceil = next(v for k, v in d.items() if str(k)[:1] == "K")
        return dict(wall=wall, trim=wall, jamb=wall, panel=wall, step=wall, floor=floor, ceil=ceil, lamp=ceil,
                    notice=wall, pic64=wall, pic128=wall, pipe=wall, pipeflat=ceil, pics={}, things=())

    def picture(self, name, kind, w):
        return self.region(name)["wall"]


def module(n):
    if n == 0:
        return PlainLook()
    try:
        mod = importlib.import_module(f"gfx_look25_{n}")
    except ImportError:
        print(f"MAP25's Doom look {n} is not written yet: look 1's under its number")
        mod = importlib.import_module("gfx_look25_1")
    return DoomLook(n, mod)


def doom_kinds():
    """decor25.zs's KINDS: AjarDecorDoom's args[0] is an index into it."""
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "zscript", "decor25.zs")
    with open(p) as f:
        s = f.read()
    block = s[s.index("KINDS[] = {"):]
    block = block[:block.index("};")]
    return re.findall(r"'([A-Z0-9]{4})'", block)


# =============================================================================================================
# HELPERS
# =============================================================================================================
def now(time):
    return time == NOW


def hang(w, lines, scales, time, cx, ztop, seed=0, minw=0, pad=(5, 4), gap=3, rule=False, chip=False):
    im = G4.plate_img(lines, scales, time, pad=pad, gap=gap, minw=minw, seed=seed, chip=chip and now(time), rule=rule)
    G4.hang_plate(w, im, cx, ztop)
    return im


def lr(w, spec, time, paint, rect, seed, down=0, stubs=1):
    """A MAP21 painter THEN (on its 256 canvas, its foot `down` under the floor), its ghost NOW."""
    F = spec["F"] - down
    if now(time):
        G4.ghost(w, F, rect, seed, stubs=stubs)
    else:
        G4.via_canvas(w, F, paint)


def gi(paint):
    """A MAP11 painter (gfx_institute: it draws on GI.on_wall) on this place's wall: paint() -> Img."""
    import gfx_institute as GI

    def run(base):
        keep = GI.on_wall

        def own(n, part, wd, shift=0):
            im = Img(base.w, base.h)
            im.px = [list(p) for p in base.px]
            return im
        GI.on_wall = own
        try:
            return paint()
        finally:
            GI.on_wall = keep
    return run


def box(w, c1, ztop, c2, zbot, body, edge=ALU, seed=0):
    """An enamelled body edged in aluminium, lit from above."""
    r = random.Random(seed)
    for z in range(int(zbot) + 1, int(ztop) + 1):
        f = 1.0 + 0.06 * (z - zbot) / max(1, ztop - zbot) - 0.03
        for c in range(int(c1), int(c2)):
            w.at(c, z, shade(body, f + r.uniform(-0.015, 0.015)))
    w.rect(c1, ztop, c2, ztop - 2, edge)
    w.rect(c1, zbot + 2, c2, zbot, shade(edge, 0.6))
    w.rect(c1, ztop, c1 + 1, zbot, shade(edge, 1.1))
    w.rect(c2 - 1, ztop, c2, zbot, shade(edge, 0.6))


def contact(w, c1, ztop, c2, zbot, a=0.4):
    """The shadow of a thing standing out from the wall: right and below."""
    w.rect(c2, ztop - 2, c2 + 2, zbot - 2, (24, 22, 20), a)
    w.rect(c1 + 2, zbot, c2 + 2, zbot - 2, (24, 22, 20), a)


def dull(w, a=0.35, seed=0, rust=0.0, c1=0, ztop=None, c2=None, zbot=None):
    """NOW over what is painted: dust, a little rust."""
    r = random.Random(seed)
    ztop = w.z0 if ztop is None else ztop
    zbot = w.bot if zbot is None else zbot
    c2 = w.w if c2 is None else c2
    for z in range(int(zbot) + 1, int(ztop) + 1):
        for c in range(int(c1), int(c2)):
            p = w.get(c, z)
            if p is None:
                continue
            q = mix(p, DUST, a * r.uniform(0.7, 1.1))
            if rust and r.random() < rust:
                q = mix(q, RUST, r.uniform(0.3, 0.7))
            w.at(c, z, q)


def arrow(w, cx, z, d, col, size=6):
    """An arrow pointing d ("N" up, "S" down, "W" left, "E" right) with its middle at cx, z."""
    if d in ("N", "S"):
        s = 1 if d == "N" else -1
        w.rect(cx - 1, z + size - 2 if s > 0 else z + size, cx + 2, z - size if s > 0 else z - size + 2, col)
        for i in range(size // 2 + 2):
            w.rect(cx - i, z + s * (size - i), cx + i + 1, z + s * (size - i) - 1, col)
    else:
        s = 1 if d == "E" else -1
        w.rect(cx - size + (0 if s > 0 else 2), z + 1, cx + size - (2 if s > 0 else 0), z - 2, col)
        for i in range(size // 2 + 2):
            w.rect(cx + s * (size - i), z + i, cx + s * (size - i) + 1, z - i - 1, col)


def clock_face(w, cx, cz, r, time, hm):
    """A wall clock: aluminium rim, cream face, black hands at hm (hours, minutes)."""
    w.disc(cx, cz - 2, r + 1, (24, 22, 20), 0.4)
    w.disc(cx, cz, r + 2, ALU if not now(time) else ALU_N)
    w.disc(cx, cz, r, (240, 236, 222) if not now(time) else YELLOWED)
    ink = (30, 30, 34) if not now(time) else (70, 62, 50)
    for k in range(12):
        t = k * math.pi / 6
        ln = 3 if k % 3 == 0 else 1
        for j in range(ln):
            w.at(int(cx + (r - 2 - j) * math.sin(t)), int(cz + (r - 2 - j) * math.cos(t)), ink)
    h, mi = hm
    for ang, ln, th in ((((h % 12) + mi / 60) * math.pi / 6, r * 0.55, 2), (mi * math.pi / 30, r * 0.85, 1)):
        w.line(cx, cz, cx + ln * math.sin(ang), cz + ln * math.cos(ang), ink, th)
    w.disc(cx, cz, 1.5, ORANGE if not now(time) else ORANGE_N)
    if now(time):                                                     # the glass cracked
        r0 = random.Random(int(cx * 7 + cz))
        a = r0.uniform(0, 6.28)
        for k in range(3):
            b = a + k * 2.1 + r0.uniform(-0.3, 0.3)
            w.line(cx + 3 * math.cos(b), cz + 3 * math.sin(b), cx + r * math.cos(b), cz + r * math.sin(b),
                   (190, 186, 170), 1)


def stopped(s):
    """"10 TO 4" -> (3, 50); "20 PAST 2" -> (2, 20)."""
    a, how, b = s.split()
    a, b = int(a), int(b)
    return (b - 1, 60 - a) if how == "TO" else (b, a)


def shutter(w, c1, ztop, c2, zbot, up, time, seed):
    """A roller shutter in an opening: slats of pale grey-blue `up` of the way rolled up (0 down)."""
    zs = ztop - (ztop - zbot) * (1 - up)
    w.rect(c1, ztop, c2, zbot, (30, 30, 34))                          # the dark behind
    body = GB if not now(time) else mix(GB, DUST, 0.5)
    r = random.Random(seed)
    for z in range(int(zs) + 1, int(ztop) + 1):
        k = (ztop - z) % 5
        f = (1.08, 1.0, 0.95, 0.88, 0.7)[k]
        for c in range(int(c1), int(c2)):
            col = shade(body, f)
            if now(time) and r.random() < 0.05:
                col = mix(col, RUST, 0.6)
            w.at(c, z, col)
    w.rect(c1, int(zs) + 2, c2, int(zs) - 1, ALU if not now(time) else ALU_N)     # its bottom rail
    w.rect(c1 - 4, ztop + 6, c2 + 4, ztop, shade(GB, 0.8) if not now(time) else mix(GB, DUST, 0.6))   # the box


def opening(w, c1, ztop, c2, zbot, time, ledge=True):
    """An opening's frame (aluminium) and its counter ledge."""
    edge = ALU if not now(time) else ALU_N
    w.frame(c1 - 3, ztop + 3, c2 + 3, zbot - 3, edge, 3)
    if ledge:
        w.rect(c1 - 8, zbot, c2 + 8, zbot - 5, shade(edge, 0.9))
        w.rect(c1 - 8, zbot - 5, c2 + 8, zbot - 7, (30, 28, 26), 0.5)


# =============================================================================================================
# THE PICTURES
# =============================================================================================================
def p_letter(w, spec, time):
    F, C = spec["F"], spec["C"]
    letter = spec["letter"]
    im = hang(w, (letter, "CORRIDOR"), (6, 1), time, w.w // 2, min(C - 12, F + 168), seed=ord(letter),
              pad=(12, 6), gap=6, chip=True)
    if not now(time):
        G4.LRlamp(w, w.w // 2 + im.w // 2 - 7, min(C - 12, F + 168) - 6, AMBER)


def p_direction(w, spec, time):
    F = spec["F"]
    label, side = spec["label"], spec["side"]
    sc = 1
    im = G4.plate_img((label,), (sc,), time, pad=(max(2, (w.w - 4 - text_width(label)) // 2), 4), seed=len(label))
    ztop = F + 150
    G4.hang_plate(w, im, w.w // 2, ztop)
    zb = ztop - im.h - 4
    pl = Img(30, 12, ALU + (255,)) if not now(time) else Img(30, 12, ALU_N + (255,))
    pl.rect(1, 1, 29, 11, INK if not now(time) else PLATE_N)
    G4.hang_plate(w, pl, w.w // 2, zb)
    arrow(w, w.w // 2, zb - 6, "E" if side < 0 else "W", ORANGE if not now(time) else ORANGE_N, 7)


def p_newspaper(w, spec, time):
    lr(w, spec, time, lambda base: LR.newspaper(1, 0, "CO"), LR.RECT["WN"], 2500 + spec["idx"])


def p_schematic(w, spec, time):
    down = max(0, spec["F"] + 210 - spec["C"])
    lr(w, spec, time, lambda base: LR.schematic(1, 0, "EX"), LR.RECT["SC"], 2510 + spec["idx"], down=down)


def p_passboard(w, spec, time):
    down = max(0, spec["F"] + 190 - spec["C"])
    lr(w, spec, time, lambda base: LR.passboard(1, 0, "AR"), LR.RECT["PB"], 2520, down=down, stubs=0)


def p_trunk(w, spec, time):
    """THEN: the machine's cables in a trunk over head height (z F + 100 .. 120); `door`: they leave it at the end
    by the door ("R" or "L"), down into it; `plate` under it."""
    F = spec["F"]
    zt, zb = F + 120, F + 100
    body = shade(GB, 0.62)                                            # dark: a trunk, not a window
    w.rect(0, zt + 2, w.w, zb - 2, (24, 22, 20), 0.3)
    for z in range(zb + 1, zt + 1):
        f = 0.75 + 0.45 * math.sin(math.pi * (z - zb) / (zt - zb))
        w.rect(0, z, w.w, z - 1, shade(body, f))
    w.rect(0, zt, w.w, zt - 1, ALU)
    w.rect(0, zb + 1, w.w, zb, shade(ALU, 0.6))
    for c in range(8, w.w, 32):                                      # clamps
        w.rect(c, zt + 2, c + 4, zb - 2, ALU)
        w.rect(c + 3, zt + 2, c + 4, zb - 2, shade(ALU, 0.6))
    door = spec.get("door")
    if door:
        c0 = w.w - 26 if door is True or door == "R" else 6
        if door == "L":
            c0 = 6
        for k, col in enumerate(((36, 34, 34), (52, 46, 40), (40, 40, 44))):
            c = c0 + 6 * k
            w.rect(c, zb, c + 4, F, col)
            w.rect(c + 3, zb, c + 4, F, shade(col, 0.6))
        w.rect(c0 - 3, zb + 1, c0 + 21, zb - 4, ALU)
    if spec.get("plate"):
        hang(w, spec["plate"], (1,) * len(spec["plate"]), time, w.w // 2 - (8 if door != "L" else -8), zb - 10,
             seed=77, pad=(3, 3), rule=True)


def p_directory(w, spec, time):
    F = spec["F"]
    rows = ("W1 DISPENSARY", "E1 SPECIMENS", "E2 RECORDS", "W3 STAIRS", "E3 READING", "W4 LABS", "E4 CANTEEN",
            "STORES", "FIRST FLOOR")
    ztop, zbot = F + 206, F + 70
    c1, c2 = 6, w.w - 6
    edge = ALU if not now(time) else ALU_N
    contact(w, c1, ztop, c2, zbot)
    w.rect(c1, ztop, c2, zbot, edge)
    w.rect(c1 + 2, ztop - 2, c2 - 2, zbot + 2, INK if not now(time) else PLATE_N)
    w.rect(c1 + 2, ztop - 2, c2 - 2, ztop - 16, CREAM if not now(time) else mix(CREAM, DUST, 0.5))
    w.centre("THE INSTITUTE", w.w // 2, ztop - 6, INK, 1)
    w.rect(c1 + 6, ztop - 18, c2 - 6, ztop - 19, ORANGE if not now(time) else ORANGE_N)
    ink = WHITE if not now(time) else WHITE_N
    r = random.Random(31)
    for k, s in enumerate(rows):
        z = ztop - 25 - k * 12
        shown = s
        if now(time):                                                 # letters fallen off
            shown = "".join(ch if r.random() > 0.18 else " " for ch in s)
        w.text(shown, c1 + 8, z, ink, 1)
        arrow(w, c2 - 10, z - 2, "N", ink, 4)
    if now(time):
        dull(w, 0.15, 33, 0.0, c1, ztop, c2, zbot)


def p_clock(w, spec, time):
    """THEN the clock goes, at twenty to twelve (gfx_clock.GOING); its twin AJ5Q<nnn>Q (spec "struck", make()) is the
    same face at a quarter to, given it THEN at the machine's first start (ledger25.zs); NOW it is stopped at
    spec["stopped"] (every one "15 TO 12": PLAN.md, "Every stopped clock at 11:45")."""
    import gfx_clock
    F, C = spec["F"], spec["C"]
    cz = min(C - 34, F + 172)
    hm = stopped(spec["stopped"]) if now(time) else gfx_clock.STOPPED if spec.get("struck") else gfx_clock.GOING
    clock_face(w, w.w // 2, cz, 16, time, hm)


def p_plate(w, spec, time):
    F, C = spec["F"], spec["C"]
    lines = spec["lines"]
    big = spec.get("big")
    sc = 2 if big and text_width(lines[0], 2) + 12 <= w.w else 1
    scales = (sc,) + (1,) * (len(lines) - 1)
    hang(w, lines, scales, time, w.w // 2, min(C - 16, F + 160), seed=len(lines[0]), pad=(6, 5), gap=5,
         rule=len(lines) > 1, chip=True)


def p_medicine(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 8, w.w - 8, F + 176, F + 56
    if now(time):
        G4.ghost(w, F, (c1, 256 - (zt - F), c2, 256 - (zb - F)), 2530, stubs=0)
        return
    contact(w, c1, zt, c2, zb)
    box(w, c1, zt, c2, zb, CREAM, seed=2531)
    r = random.Random(2532)
    for k in range(2):                                               # two glazed doors
        d1, d2 = c1 + 4 + k * ((c2 - c1 - 8) // 2), c1 + 4 + (k + 1) * ((c2 - c1 - 8) // 2) - 2
        w.rect(d1, zt - 6, d2, zb + 18, (52, 58, 62))
        for sz in (zt - 34, zt - 62, zt - 90):                       # shelves and what is on them
            w.rect(d1, sz, d2, sz - 2, ALU)
            c = d1 + 2
            while c < d2 - 5:
                bw, bh = r.choice(((4, 10), (5, 14), (6, 9), (4, 16)))
                col = r.choice(((150, 96, 40), (226, 226, 218), (120, 130, 140), (90, 70, 50), (200, 196, 176)))
                w.rect(c, sz + bh, c + bw, sz, col)
                w.rect(c, sz + bh, c + bw, sz + bh - 2, (230, 230, 226) if col[0] < 200 else (60, 60, 60))
                c += bw + 2
        for t in range(0, d2 - d1, 7):
            w.line(d1 + t, zt - 8, d1 + t - 10, zt - 30, (220, 232, 240), 1)
        w.frame(d1, zt - 6, d2, zb + 18, ALU, 1)
        w.rect(d2 - 4 if k == 0 else d1 + 2, zt - 50, d2 - 2 if k == 0 else d1 + 4, zt - 62, ALU)
    w.rect(c1 + 4, zb + 14, c2 - 4, zb + 4, shade(CREAM, 0.9))     # the drawer under them
    w.rect(w.w // 2 - 8, zb + 10, w.w // 2 + 8, zb + 8, ALU)
    cr = Img(16, 16, INK + (255,))                                    # the cross on its top
    cr.rect(6, 2, 10, 14, WHITE)
    cr.rect(2, 6, 14, 10, WHITE)
    G4.hang_plate(w, cr, w.w // 2, zt + 18)


def p_hatch(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 16, w.w - 16, F + 150, F + 92
    w.rect(c1, zt, c2, zb, (40, 40, 42))
    for sz in (zt - 18, zt - 36):                                    # the dispensary's shelves behind it
        w.rect(c1, sz, c2, sz - 2, (90, 92, 96))
        r = random.Random(sz)
        for c in range(c1 + 2, c2 - 4, 6):
            w.rect(c, sz + r.randrange(6, 13), c + 4, sz, r.choice(((120, 90, 60), (160, 160, 150), (90, 96, 104))))
    shutter(w, c1, zt, c2, zb, 0.7 if not now(time) else 0.0, time, 2540)
    opening(w, c1, zt, c2, zb, time)
    hang(w, ("DISPENSARY",), (1,), time, w.w // 2, zt + 22, seed=41)
    if not now(time):                                                 # the bell on the ledge
        w.disc(c2 - 4, zb + 3, 4, (206, 170, 80))
        w.rect(c2 - 5, zb + 9, c2 - 3, zb + 6, (206, 170, 80))
        w.at(c2 - 6, zb + 5, (250, 230, 170))
        im = G4.plate_img(("RING",), (1,), time, pad=(3, 2), seed=42)
        G4.hang_plate(w, im, c2 - 4, zb - 10)
    else:
        dull(w, 0.25, 2541, 0.04, c1 - 8, zt + 8, c2 + 8, zb - 8)


def p_cross(w, spec, time):
    F = spec["F"]
    im = Img(40, 40, (INK if not now(time) else PLATE_N) + (255,))
    ink = WHITE if not now(time) else WHITE_N
    im.rect(15, 5, 25, 35, ink)
    im.rect(5, 15, 35, 25, ink)
    im.frame(0, 0, 40, 40, ALU if not now(time) else ALU_N, 1)
    G4.hang_plate(w, im, w.w // 2, F + 160)


def shelves(w, c1, c2, zt, zb, n, item, seed, time):
    r = random.Random(seed)
    for k in range(n):
        sz = zb + (zt - zb) * k // n
        w.rect(c1, sz + 2, c2, sz, ALU)
        w.rect(c1, sz, c2, sz - 2, (30, 28, 26), 0.4)
        item(w, c1 + 2, c2 - 2, sz + 2, (zt - zb) // n - 6, r)
    for c in (c1, c2 - 2):                                           # the uprights
        w.rect(c, zt, c + 2, zb, shade(ALU, 0.8))


def jar(w, c1, c2, z, h, r):
    c = c1
    while c < c2 - 10:
        wd = r.choice((8, 10, 12))
        ht = min(h, r.choice((14, 18, 22, 26)))
        liq = r.choice(((176, 184, 160), (196, 190, 160), (160, 176, 170), (200, 196, 180)))
        w.rect(c, z + ht, c + wd, z, mix(liq, (230, 236, 236), 0.3))
        w.rect(c + 1, z + ht - 5, c + wd - 1, z + 1, liq)
        w.rect(c + 2, z + ht - 6, c + 3, z + 2, (240, 244, 244))     # a glint
        r0 = r.random()
        if r0 < 0.6:                                                  # something pale inside
            w.disc(c + wd / 2, z + ht / 2 - 2, wd / 4, (214, 200, 176))
        w.rect(c - 1, z + ht + 3, c + wd + 1, z + ht, CREAM)          # its lid
        w.rect(c + 2, z + 8, c + wd - 2, z + 4, (246, 244, 236))      # its label
        c += wd + r.choice((2, 3, 4))


def p_jars(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 4, w.w - 4, F + 168, F + 24
    if now(time):
        G4.ghost(w, F, (c1, 256 - (zt - F), c2, 256 - (zb - F)), 2550 + spec["idx"], stubs=0)
        return
    contact(w, c1, zt, c2, zb, 0.3)
    shelves(w, c1, c2, zt, zb, 4, jar, 2551 + spec["idx"], time)


def p_drawers(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 6, w.w - 6, F + 112, F
    if now(time):
        G4.ghost(w, F, (c1, 256 - (zt - F), c2, 256), 2560, stubs=0)
        return
    contact(w, c1, zt, c2, zb + 2)
    box(w, c1, zt, c2, zb + 6, GB, seed=2561)
    w.rect(c1, zb + 6, c2, zb, (40, 42, 46))
    for z in range(zt - 6, zb + 14, -16):
        for c in range(c1 + 4, c2 - 18, 20):
            w.rect(c, z, c + 18, z - 14, shade(GB, 1.04))
            w.frame(c, z, c + 18, z - 14, shade(GB, 0.75), 1)
            w.rect(c + 5, z - 3, c + 13, z - 7, (246, 244, 236))
            w.rect(c + 7, z - 9, c + 11, z - 11, ALU)
    hang(w, ("SPECIMENS", "INDEX"), (1, 1), time, w.w // 2, zt + 26, seed=56, rule=True)


def p_cardindex(w, spec, time):
    import gfx_institute as GI
    F = spec["F"]
    if now(time):
        G4.ghost(w, F, (2, 96, 126, 250), 2570 + spec["idx"], stubs=0)
        return
    G4.via_canvas(w, F, gi(lambda: GI.card_index(2)))


def p_strongroom(w, spec, time):
    F = spec["F"]
    hang(w, ("STRONGROOM", "NO ADMITTANCE"), (2, 1), time, w.w // 2, F + 156, seed=88, pad=(3, 6), gap=6, rule=True)


def p_floorplate(w, spec, time):
    F, C = spec["F"], spec["C"]
    lines = list(spec["lines"])
    sc = 2 if text_width(lines[0], 2) + 14 <= w.w else 1
    if spec.get("up"):
        lines.append("UP TO " + spec["up"])
    scales = (sc,) + (1,) * (len(lines) - 1)
    ztop = min(C - 14, F + 150)
    im = hang(w, lines, scales, time, w.w // 2, ztop, seed=sum(map(ord, lines[0])), pad=(5, 5), gap=5, rule=True)
    pl = Img(22, 22, (ALU if not now(time) else ALU_N) + (255,))
    pl.rect(1, 1, 21, 21, INK if not now(time) else PLATE_N)
    zb = ztop - im.h - 6
    G4.hang_plate(w, pl, w.w // 2, zb)
    arrow(w, w.w // 2, zb - 11, spec["arrow"], WHITE if not now(time) else WHITE_N, 7)


def book(w, c1, c2, z, h, r):
    c = c1
    while c < c2 - 3:
        bw = r.choice((3, 4, 4, 5, 6))
        bh = min(h, r.choice((18, 20, 22, 24, 26)))
        col = r.choice(((120, 50, 40), (50, 70, 60), (40, 50, 80), (170, 140, 80), (200, 192, 170), (90, 80, 70),
                        (110, 110, 116)))
        if r.random() < 0.08:                                         # a book lying, a gap
            c += bw + 4
            continue
        w.rect(c, z + bh, c + bw, z, col)
        w.rect(c, z + bh - 3, c + bw, z + bh - 4, shade(col, 1.4))
        w.rect(c + bw - 1, z + bh, c + bw, z, shade(col, 0.6))
        c += bw


def p_bookcase(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 2, w.w - 2, F + 180, F
    if now(time):
        G4.ghost(w, F, (c1, 256 - (zt - F), c2, 256), 2580 + spec["idx"], stubs=0)
        return
    contact(w, c1, zt, c2, zb)
    w.rect(c1, zt, c2, zb, (54, 56, 60))
    shelves(w, c1, c2, zt, zb + 8, 5, book, 2581 + spec["idx"], time)
    w.rect(c1, zb + 8, c2, zb, shade(GB, 0.7))
    w.rect(c1, zt, c2, zt - 3, GB)


def p_periodicals(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 6, w.w - 6, F + 150, F
    if now(time):
        G4.ghost(w, F, (c1, 256 - (zt - F), c2, 256), 2590, stubs=0)
        return
    contact(w, c1, zt, c2, zb)
    box(w, c1, zt, c2, zb + 4, GB, seed=2591)
    r = random.Random(2592)
    for z in range(zt - 8, zb + 30, -36):                            # sloping shelves, a journal on each
        for c in range(c1 + 5, c2 - 24, 28):
            w.rect(c, z, c + 24, z - 32, (238, 234, 222))
            band = r.choice(((140, 60, 46), (60, 80, 70), (70, 80, 110), (180, 150, 90), (90, 90, 96)))
            w.rect(c, z - 2, c + 24, z - 9, band)
            for k in range(3):
                w.rect(c + 3, z - 14 - 5 * k, c + 3 + r.randrange(10, 20), z - 15 - 5 * k, (120, 120, 120))
            w.rect(c - 1, z - 32, c + 25, z - 34, ALU)
    hang(w, ("PERIODICALS",), (1,), time, w.w // 2, zt + 18, seed=59)


def p_labcab(w, spec, time):
    F = spec["F"]
    n = spec.get("n", 1)
    if now(time):
        G4.ghost(w, F, (1, 256 - G4.REC_H, w.w - 1, 256), 2600 + n, stubs=2)
        return
    im = G4.cabinet_front(w.w - 2, (f"ANALYSER {n}", "SAMPLE NO", ("0417", "1268")[n % 2]), 2600 + n)
    for c in (0, w.w - 1):
        for z in range(F + 1, F + G4.REC_H + 1):
            w.at(c, z, (30, 28, 26), 0.45)
    w.paste(im, 1, F + G4.REC_H)


def p_console(w, spec, time):
    lr(w, spec, time, lambda base: LR.gauge_board(1, 0, "LA"), LR.RECT["GB"], 2610, down=30, stubs=2)


def p_fume(w, spec, time):
    F, C = spec["F"], spec["C"]
    c1, c2, zt, zb = 8, w.w - 8, F + 170, F
    if now(time):
        G4.ghost(w, F, (c1, 256 - (zt - F), c2, 256), 2620, stubs=1)
        cyl_duct(w, w.w // 2, zt + 26, C, time)                      # the duct stays, its foot torn
        return
    contact(w, c1, zt, c2, zb)
    box(w, c1, zt, c2, zb + 4, CREAM, seed=2621)
    w.rect(c1, zb + 4, c2, zb, (40, 42, 46))
    w.rect(c1 + 6, zt - 18, c2 - 6, zt - 96, (40, 46, 50))           # the work space behind the sash
    w.rect(c1 + 6, zt - 90, c2 - 6, zt - 96, (200, 200, 196))        # the bench in it
    w.rect(46, zt - 62, 50, zt - 90, ALU)                            # a retort stand, a flask
    w.disc(60, zt - 82, 7, (190, 200, 190))
    w.rect(58, zt - 66, 62, zt - 76, (190, 200, 190))
    sash = zt - 46                                                    # the sash half up
    w.rect(c1 + 6, sash, c2 - 6, zt - 96, (150, 170, 176), 0.35)
    w.frame(c1 + 6, sash, c2 - 6, zt - 96, ALU, 2)
    w.frame(c1 + 6, zt - 18, c2 - 6, zt - 96, shade(CREAM, 0.7), 1)
    G4.LRlamp(w, c2 - 14, zt - 8, AMBER)
    w.text("FUME", c1 + 8, zt - 6, INK, 1)
    w.rect(c1 + 6, zb + 60, c2 - 6, zb + 58, ORANGE)
    cyl_duct(w, w.w // 2, zt + 26, C, time)


def cyl_duct(w, cx, zfrom, C, time):
    col = ALU if not now(time) else mix(ALU, DUST, 0.5)
    for c in range(cx - 10, cx + 10):
        f = 0.6 + 0.6 * math.sin(math.pi * (c - cx + 10) / 20)
        w.rect(c, C, c + 1, zfrom - 26, shade(col, f))
    w.rect(cx - 14, zfrom - 20, cx + 14, zfrom - 26, shade(col, 0.8))


def p_serving(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 8, w.w - 8, F + 150, F + 84
    w.rect(c1, zt, c2, zb, (46, 44, 42))
    if not now(time):                                                 # the kitchen behind: urns, steam
        for k, cx in enumerate((30, 64, 98)):
            w.rect(cx - 9, zb + 34, cx + 9, zb, ALU if k != 1 else shade(ALU, 0.9))
            w.rect(cx - 9, zb + 34, cx + 9, zb + 32, shade(ALU, 1.2))
            for s in range(4):
                w.at(cx + (s % 2), zb + 38 + 3 * s, (220, 220, 220), 0.4)
    shutter(w, c1, zt, c2, zb, 0.85 if not now(time) else 0.0, time, 2630)
    opening(w, c1, zt, c2, zb, time)
    w.rect(c1 - 10, zb, c2 + 10, zb - 10, CREAM if not now(time) else mix(CREAM, DUST, 0.5))   # the counter
    w.rect(c1 - 10, zb, c2 + 10, zb - 2, ALU if not now(time) else ALU_N)
    if now(time):
        dull(w, 0.25, 2631, 0.05, c1 - 10, zt + 8, c2 + 10, zb - 10)


def p_menu(w, spec, time):
    F = spec["F"]
    c1, c2, zt, zb = 14, w.w - 14, F + 168, F + 92
    board = (44, 52, 48)
    contact(w, c1, zt, c2, zb)
    w.rect(c1, zt, c2, zb, ALU if not now(time) else ALU_N)
    w.rect(c1 + 2, zt - 2, c2 - 2, zb + 2, board if not now(time) else mix(board, DUST, 0.25))
    chalk = (228, 228, 216)
    if not now(time):
        w.centre("MENU", w.w // 2, zt - 6, chalk, 2)
        for k, s in enumerate(("SOUP", "CUTLETS", "BUCKWHEAT", "COMPOTE", "TEA")):
            w.text(s, c1 + 8, zt - 22 - 9 * k, chalk, 1)
            w.text(("12", "35", "8", "6", "3")[k], c2 - 18, zt - 22 - 9 * k, chalk, 1)
    else:                                                             # wiped: a ghost of the word, smears
        w.centre("MENU", w.w // 2, zt - 6, mix(board, chalk, 0.3), 2)
        r = random.Random(2640)
        for _ in range(9):
            c, z = r.randrange(c1 + 4, c2 - 24), r.randrange(zb + 6, zt - 22)
            w.rect(c, z, c + r.randrange(8, 22), z - 2, mix(board, chalk, 0.25))
        w.text("TEA", c1 + 8, zt - 58, mix(board, chalk, 0.6), 1)


def p_rack(w, spec, time):
    F, C = spec["F"], spec["C"]
    if now(time):
        G4.ghost(w, F, (2, 256 - 192, w.w - 2, 256), 2650 + spec["bay"], stubs=0)
    else:
        for z in (F + 96, F + 192):
            w.paste(LR.rack(1, w.w - 4), 2, z)
        w.rect(2, F + 4, w.w - 2, F, (30, 30, 32), 0.5)
    sten = (34, 32, 30) if not now(time) else (80, 74, 64)            # the bay's number, stencilled
    w.centre(f"BAY {spec['bay']}", w.w // 2, F + 200 if C >= F + 200 else C - 2, sten, 1)


def p_office(w, spec, time):
    F = spec["F"]
    c1, c2, zt = 6, w.w - 6, F + 132
    body = shade(GB, 0.96) if not now(time) else mix(GB, DUST, 0.45)
    w.rect(c1 - 3, zt + 3, c2 + 3, F, ALU if not now(time) else ALU_N)   # the frame
    box(w, c1, zt, c2, F, body, seed=2660 + len(spec["name"][0]))
    gz1, gz2 = zt - 10, zt - 62                                       # the frosted glass
    if not now(time):
        r = random.Random(2661)
        for z in range(gz2, gz1):
            for c in range(c1 + 6, c2 - 6):
                w.at(c, z, shade((214, 222, 222), r.uniform(0.95, 1.03)))
    else:                                                             # broken: dark, a few shards
        w.rect(c1 + 6, gz1, c2 - 6, gz2, (28, 30, 32))
        for c, z, k in ((c1 + 6, gz1, 1), (c2 - 7, gz1, -1), (c1 + 6, gz2 + 8, 1)):
            for i in range(7):
                w.rect(c + (0 if k > 0 else -i), z - i, c + (i if k > 0 else 1), z - i - 1, (170, 178, 180))
    w.frame(c1 + 5, gz1 + 1, c2 - 5, gz2 - 1, ALU if not now(time) else ALU_N, 1)
    im = G4.plate_img(spec["name"], (1,) * len(spec["name"]), time, pad=(2, 3), gap=3, seed=len(spec["name"][0]))
    G4.hang_plate(w, im, w.w // 2, gz1 - 12)
    w.rect(c2 - 12, F + 70, c2 - 4, F + 66, ALU if not now(time) else ALU_N)      # the handle
    w.rect(c1, F + 6, c2, F, (40, 40, 42))                           # the kick plate


def p_noticeboard(w, spec, time):
    F, C = spec["F"], spec["C"]
    c1, c2, zt, zb = 6, w.w - 6, min(C - 14, F + 140), F + 60
    contact(w, c1, zt, c2, zb)
    w.rect(c1, zt, c2, zb, ALU if not now(time) else ALU_N)
    felt = (150, 156, 150) if not now(time) else (120, 118, 108)
    w.rect(c1 + 2, zt - 2, c2 - 2, zb + 2, felt)
    w.centre("NOTICES", w.w // 2, zt - 4, INK, 1)
    r = random.Random(2670)
    for k in range(7):
        if now(time) and k in (1, 4, 5):
            continue                                                  # gone: their pins left
        cx, cz = c1 + 14 + (k % 4) * 27, zt - 14 - (k // 4) * 32
        pw, ph = r.randrange(16, 24), r.randrange(18, 26)
        paper = (246, 244, 236) if not now(time) else YELLOWED
        if k == 2:
            paper = (236, 150, 90) if not now(time) else (180, 130, 90)   # the orange one
        w.rect(cx, cz, cx + pw, cz - ph, paper)
        for j in range(ph // 4 - 1):
            w.rect(cx + 2, cz - 4 - 4 * j, cx + 2 + r.randrange(6, pw - 3), cz - 5 - 4 * j, (90, 88, 84))
        w.disc(cx + pw // 2, cz - 1, 1.2, (200, 40, 30) if not now(time) else (120, 70, 60))


def p_stencil(w, spec, time):
    F = spec["F"]
    lines = spec["lines"]
    col = (30, 30, 30) if not now(time) else (78, 72, 62)
    w.centre(lines[0], w.w // 2, F + 92, col, 3)
    w.centre(lines[1], w.w // 2, F + 66, col, 2)
    arrow(w, w.w // 2, F + 44, "E", ORANGE if not now(time) else ORANGE_N, 9)
    if now(time):
        dull(w, 0.15, 2680, 0.02, 0, F + 100, w.w, F + 30)


def pipe_col(time):
    """The duct's pipes: THEN painted (GB, as the valve's pipe was), NOW gone to rust."""
    return GB if not now(time) else mix(GB, RUST, 0.45)


def round_(t):
    """A cylinder's shading across it, t 0..1 from its lit edge (the valve's pipe's)."""
    return 0.55 + 0.75 * math.sin(math.pi * min(1.0, max(0.0, t)))


def vcyl(w, c1, c2, ztop, zbot, col):
    """An upright cylinder on a Wall: columns c1..c2, ztop down to zbot, shaded across."""
    for c in range(int(c1), int(c2)):
        w.rect(c, ztop, c + 1, zbot, shade(col, round_((c - c1 + 0.5) / (c2 - c1))))


def p_pipes(w, spec, time):
    """On the duct's east wall under the main (the picture's top is the main's underside, C): a branch dropping from
    it down the wall, out of a tee. n 1: straight to the floor, a bracket half way, a foot; n 2: a gauge on a stub,
    a stopcock, an elbow into the wall. NOW rusted, the stopcock's handle bare."""
    F, C = spec["F"], spec["C"]
    n = spec["n"]
    col = pipe_col(time)
    cx, d = (22, 6) if n == 1 else (30, 6)
    dark = shade(ALU if not now(time) else ALU_N, 0.5)
    contact(w, cx - d, C - 6, cx + d, F + 6 if n == 1 else C - 64, 0.35)
    if n == 1:
        vcyl(w, cx - d, cx + d, C - 6, F + 6, col)
        w.rect(cx - d - 8, C - 40, cx + d + 8, C - 45, dark)          # the bracket: a strap, its arms bolted
        w.rect(cx - d - 1, C - 40, cx + d + 1, C - 45, shade(dark, 1.3))
        for c in (cx - d - 6, cx + d + 5):
            w.disc(c, C - 42.5, 1.5, shade(dark, 1.8))
        vcyl(w, cx - d - 3, cx + d + 3, F + 6, F, shade(col, 0.95))    # its foot on the floor
        w.rect(cx - d - 3, F + 6, cx + d + 3, F + 5, shade(col, 0.5))
    else:
        vcyl(w, cx - d, cx + d, C - 6, C - 28, col)
        w.rect(cx + d, C - 13, cx + d + 6, C - 16, shade(col, 0.8))   # a gauge on a stub
        w.disc(cx + d + 12, C - 14, 7, dark)
        w.disc(cx + d + 12, C - 14, 5.5, (236, 232, 218) if not now(time) else YELLOWED)
        w.line(cx + d + 12, C - 14, cx + d + 15, C - 11, (30, 30, 34), 1)
        w.at(cx + d + 9, C - 17, ORANGE if not now(time) else ORANGE_N)
        vcyl(w, cx - d - 2, cx + d + 2, C - 28, C - 38, shade(col, 0.95))   # the stopcock, its handle across
        w.rect(cx - d - 18, C - 32, cx - d - 2, C - 35, (200, 52, 36) if not now(time) else (110, 80, 66))
        w.rect(cx - d - 3, C - 31, cx - d - 1, C - 36, dark)
        zc = C - 62                                                   # the elbow, turning into the wall
        w.disc(cx, zc - 1, d + 2.5, shade(dark, 0.8))                 # the wall's collar behind it
        vcyl(w, cx - d, cx + d, C - 38, zc, col)
        for c in range(cx - d, cx + d):                               # the bend: round, darker as it turns away
            u = (c - cx + 0.5) / d
            deep = int(round(d * math.sqrt(max(0.0, 1 - u * u))))
            for k in range(deep):
                w.at(c, zc - k, shade(col, round_((c - cx + d + 0.5) / (2 * d)) * (1 - 0.45 * k / max(1, deep))))
    w.text(f"P{n}", 42 if n == 1 else 46, F + 60 if n == 1 else C - 34, ORANGE if not now(time) else ORANGE_N, 1)
    w.rect(cx - d - 3, C, cx + d + 3, C - 6, shade(col, 1.05))      # the tee where it leaves the main
    w.rect(cx - d - 3, C - 6, cx + d + 3, C - 7, shade(col, 0.5))
    if now(time):
        dull(w, 0.2, 2690 + n, 0.12, cx - d - 20, C, cx + d + 20, F)
        r = random.Random(2692 + n)
        for _ in range(3):                                            # rust run down the wall
            c = cx + r.randrange(-d, d)
            for z in range(C - 10, C - r.randrange(30, 70), -1):
                w.at(c, z, RUST, 0.35)


def p_valve(w, spec, time):
    """On the small bore (the picture's foot is its top, F): a valve, its body on the pipe in a collar, the bonnet,
    the stem up to the hand wheel; NOW rusted, the wheel's paint gone."""
    F = spec["F"]
    cx = w.w // 2
    col = pipe_col(time)
    contact(w, cx - 10, F + 30, cx + 10, F, 0.3)
    vcyl(w, cx - 12, cx + 12, F + 5, F, shade(col, 0.95))             # the collar on the pipe
    w.rect(cx - 12, F + 5, cx + 12, F + 4, shade(col, 0.5))
    vcyl(w, cx - 9, cx + 9, F + 20, F + 5, col)                       # the body
    w.rect(cx - 11, F + 14, cx + 11, F + 11, shade(col, 0.75))       # its flange, bolted
    for c in (cx - 9, cx - 3, cx + 3, cx + 8):
        w.at(c, F + 13, shade(col, 1.4))
    vcyl(w, cx - 5, cx + 5, F + 28, F + 20, shade(col, 0.9))         # the bonnet
    vcyl(w, cx - 2, cx + 2, F + 52, F + 28, ALU if not now(time) else ALU_N)     # the stem
    zc = F + 50
    wheel = ORANGE if not now(time) else (120, 76, 52)
    w.ring(cx, zc, 10, 13, wheel)
    for a in range(0, 360, 90):
        t = math.radians(a + 45)
        w.line(cx, zc, cx + 11 * math.cos(t), zc + 11 * math.sin(t), wheel, 2)
    w.disc(cx, zc, 2.5, ALU if not now(time) else ALU_N)
    w.text("V7", 4, F + 76, ORANGE if not now(time) else ORANGE_N, 1)
    if now(time):
        dull(w, 0.15, 2695, 0.12, cx - 16, F + 66, cx + 16, F)


# =============================================================================================================
# THE DUCT'S PIPES: real pipe runs (map_opendoor.Level.duct's sectors), their faces and flats (look25.PIPE_FACE,
# PIPE_FLAT; THEN painted, NOW rusted). All laid by world position: a flange where y is 0 in its 64, at 32 the main's
# bracket to the ceiling, the small bore's saddle; symmetric about both, as a texture laid by udmf's align must be.
# =============================================================================================================
PIPE_H = {"main": 24, "bore": 16}                 # the faces' heights
PIPE_COLS = {"main": (40, 64), "bore": (0, 16)}   # the flats' columns the pipe shows in (world x 1128..1152, 1024..1040)
FLANGE, RIMS, STRAP = (61, 62, 63, 0, 1, 2, 3), (60, 4), (31, 32, 33)


def pipe_now(im, seed, top=True):
    """NOW over a pipe's Img: rust in patches and runs, dust on its top."""
    r = random.Random(seed)
    for _ in range(14):
        cx, cy, rr = r.randrange(im.w), r.randrange(im.h), r.uniform(1.5, 4.5)
        for y in range(int(cy - rr), int(cy + rr) + 1):
            for x in range(int(cx - rr), int(cx + rr) + 1):
                if 0 <= y < im.h and (x - cx) ** 2 + (y - cy) ** 2 <= rr * rr:
                    p = im.px[y * im.w + x % im.w]
                    p[:3] = mix(p[:3], RUST, r.uniform(0.3, 0.6))
    if top:
        for y in range(min(3, im.h)):
            for x in range(im.w):
                p = im.px[y * im.w + x]
                p[:3] = mix(p[:3], DUST, 0.35 - 0.1 * y)


def pipe_face(kind, time):
    """A pipe's side to the walk: 64 wide, PIPE_H[kind] high (the main's an upper face, the bore's a lower one),
    shaded round, lit from above; the flange at x 0 (a collar, dark rims, a bolt), at 32 the main's bracket (a strap
    up to the ceiling) or the bore's saddle (a strap, a block under it)."""
    h = PIPE_H[kind]
    col = pipe_col(time)
    im = Img(64, h)
    r = random.Random(2710 + h)
    for y in range(h):
        for x in range(64):
            f = round_((y + 0.5) / h) * (1.12 if x in FLANGE else 1.0)
            im.set(x, y, shade(col, f * r.uniform(0.97, 1.03)))
    for x in RIMS:
        for y in range(h):
            im.set(x, y, shade(col, 0.45))
    for y in (h // 3, 2 * h // 3):
        im.set(0, y, shade(ALU, 0.45))
    strap = shade(ALU if not now(time) else ALU_N, 0.55)
    for x in STRAP:
        for y in range(h):
            im.set(x, y, shade(strap, round_((y + 0.5) / h)))
    if kind == "bore":
        im.rect(28, h - 4, 37, h, shade(strap, 0.7))
    if now(time):
        pipe_now(im, 2720 + h)
    return im


def pipe_flat(kind, time):
    """A pipe seen from above (the bore's top) or below (the main's underside, darker): a flat, the pipe in the
    columns PIPE_COLS[kind] shaded across, the flange in rows about 0, the bracket or saddle's strap at 32."""
    c0, c1 = PIPE_COLS[kind]
    col = pipe_col(time)
    dim = 0.85 if kind == "main" else 1.0
    im = Img(64, 64)
    r = random.Random(2730 + c0)
    for x in range(64):
        t = (x - c0 + 0.5) / (c1 - c0) if c0 <= x < c1 else 0.5
        for y in range(64):
            f = round_(t) * dim * (1.12 if y in FLANGE else 1.0)
            im.set(x, y, shade(col, f * r.uniform(0.97, 1.03)))
    strap = shade(ALU if not now(time) else ALU_N, 0.55)
    for x in range(64):
        t = (x - c0 + 0.5) / (c1 - c0) if c0 <= x < c1 else 0.5
        for y in RIMS:
            im.set(x, y, shade(col, 0.45))
        for y in STRAP:
            im.set(x, y, shade(strap, round_(t)))
    for x in (c0 + (c1 - c0) // 3, c0 + 2 * (c1 - c0) // 3):
        im.set(x, 0, shade(ALU, 0.45))
    if now(time):
        pipe_now(im, 2740 + c0, top=False)
    return im


def p_notice(w, spec, time):
    F = spec["F"]
    G4.via_canvas(w, F, lambda base: LR.notice("LB", 2, 0, words=LR.TODAY))     # MAP25 THEN: the morning of it


def p_calendar(w, spec, time):
    F = spec["F"]
    G4.via_canvas(w, F, lambda base: LR.calendar("LB", 2 if not now(time) else 3, 0, w=w.w, day="15"))


def p_mdoors(w, spec, time):
    """THEN: the machine hall's double doors, shut, MACHINE HALL over them, an amber lamp: IN USE."""
    F = spec["F"]
    c1, c2, zt = 8, w.w - 8, F + 128
    w.rect(c1 - 4, zt + 4, c2 + 4, F, ALU)
    for k in range(2):
        a, b = c1 + k * (c2 - c1) // 2, c1 + (k + 1) * (c2 - c1) // 2
        box(w, a, zt, b, F, shade(GB, 0.95), seed=2700 + k)
        w.rect(a + 12, zt - 14, b - 12, zt - 44, (52, 60, 66))         # a small window each
        w.frame(a + 12, zt - 14, b - 12, zt - 44, ALU, 1)
        w.rect(a + 10 if k else b - 16, F + 70, a + 16 if k else b - 10, F + 44, ALU)    # push plates
    w.rect(w.w // 2 - 1, zt, w.w // 2 + 1, F, (30, 30, 32))
    hang(w, ("MACHINE HALL",), (1,), time, w.w // 2, zt + 22, seed=91, rule=True)
    G4.LRlamp(w, w.w // 2, zt + 34, AMBER)
    im = G4.plate_img(("IN USE",), (1,), time, pad=(3, 2), seed=92)
    G4.hang_plate(w, im, w.w // 2 + 30, zt + 36)


PICTURES = {"letter": p_letter, "direction": p_direction, "newspaper": p_newspaper, "schematic": p_schematic,
            "trunk": p_trunk, "directory": p_directory, "clock": p_clock, "plate": p_plate,
            "passboard": p_passboard, "medicine": p_medicine, "hatch": p_hatch, "cross": p_cross, "jars": p_jars,
            "drawers": p_drawers, "cardindex": p_cardindex, "strongroom": p_strongroom,
            "floorplate": p_floorplate, "bookcase": p_bookcase, "periodicals": p_periodicals, "labcab": p_labcab,
            "console": p_console, "fume": p_fume, "serving": p_serving, "menu": p_menu, "rack": p_rack,
            "office": p_office, "noticeboard": p_noticeboard, "stencil": p_stencil, "pipes": p_pipes,
            "valve": p_valve, "notice": p_notice, "calendar": p_calendar, "mdoors": p_mdoors}


class _Painters:
    PICTURES = PICTURES


# =============================================================================================================
# THE THINGS (sprites, AJ5Z: frames in look25.SPRITES' order)
# =============================================================================================================
def spr(wd, ht):
    return Img(wd, ht, (0, 0, 0, 0))


def legs(im, xs, y1, y2, c=ALU):
    for x in xs:
        im.rect(x, y1, x + 2, y2, c)
        im.rect(x + 1, y1, x + 2, y2, shade(c, 0.6))


def s_bench():
    im = spr(64, 26)
    for k in range(3):                                                # slats
        y = 4 + k * 5
        im.rect(1, y, 63, y + 4, shade(GB, 1.05 - 0.07 * k))
        im.rect(1, y + 3, 63, y + 4, shade(GB, 0.6))
    im.rect(1, 14, 63, 18, shade(GB, 0.9))                            # the seat
    im.rect(1, 17, 63, 18, shade(GB, 0.55))
    legs(im, (4, 30, 58), 18, 26)
    return im


def s_screen():
    im = spr(54, 66)
    for k in range(3):
        x = 2 + k * 17
        im.rect(x, 2, x + 16, 58, ALU)
        im.rect(x + 2, 4, x + 14, 56, shade((236, 232, 218), 1.0 - 0.05 * k))
        for y in range(6, 56, 6):
            im.rect(x + 2, y, x + 14, y + 1, (214, 210, 196))
    LR.wheels(im, (6, 27, 48), 62)
    return im


def s_jarstand():
    im = spr(34, 64)
    legs(im, (2, 30), 2, 62)
    r = random.Random(2801)
    for k, y in enumerate((14, 30, 46)):
        im.rect(2, y, 32, y + 2, ALU)
        x = 4
        while x < 28:
            wd = r.choice((5, 6, 7))
            ht = r.choice((7, 9, 11))
            im.rect(x, y - ht, x + wd, y, mix((180, 190, 170), (230, 236, 236), 0.3))
            im.rect(x - 1, y - ht - 2, x + wd + 1, y - ht, CREAM)
            x += wd + 2
    im.rect(2, 60, 32, 62, shade(ALU, 0.7))
    return im


def s_libtrolley():
    im = spr(50, 44)
    im.rect(2, 4, 48, 6, GB)
    im.rect(2, 20, 48, 22, GB)
    im.rect(2, 36, 48, 38, GB)
    legs(im, (2, 46), 4, 40, shade(GB, 0.8))
    r = random.Random(2802)
    for y in (20, 36):
        x = 4
        while x < 45:
            wd, ht = r.choice((3, 4, 5)), r.choice((10, 12, 13))
            col = r.choice(((120, 50, 40), (50, 70, 60), (40, 50, 80), (170, 140, 80), (200, 192, 170)))
            im.rect(x, y - ht, x + wd, y, col)
            x += wd
    LR.wheels(im, (6, 44), 40)
    return im


def s_files():
    im = spr(42, 40)
    r = random.Random(2803)
    y = 40
    for k in range(4):
        h = r.choice((8, 9, 10))
        x0 = 2 + r.randrange(0, 4)
        col = (CREAM, (206, 200, 184), GB, CREAM)[k]
        im.rect(x0, y - h, x0 + 36, y, col)
        im.rect(x0, y - 1, x0 + 36, y, shade(col, 0.6))
        im.rect(x0 + 14, y - h + 2, x0 + 22, y - 2, (246, 244, 236))
        im.rect(x0 + 16, y - h + 3, x0 + 20, y - h + 4, INK)
        y -= h
    return im


def s_readtable():
    im = spr(66, 52)
    im.rect(1, 26, 65, 30, shade(GB, 0.9))                            # the top
    im.rect(1, 29, 65, 30, shade(GB, 0.55))
    legs(im, (4, 60), 30, 52)
    im.rect(46, 14, 48, 26, ALU)                                      # the lamp: its stem, its shade lit
    im.rect(40, 8, 54, 14, CREAM)
    im.rect(40, 13, 54, 14, (255, 236, 170))
    im.rect(44, 24, 52, 26, ALU)
    im.rect(10, 22, 30, 26, (238, 234, 222))                          # a book open
    im.rect(20, 22, 21, 26, (160, 150, 130))
    return im


def s_chair():
    im = spr(24, 44)
    im.rect(4, 2, 20, 20, shade(GB, 0.95))                            # the back
    im.rect(4, 19, 20, 20, shade(GB, 0.6))
    im.rect(2, 22, 22, 26, GB)                                        # the seat
    legs(im, (3, 19), 2, 44)
    return im


def s_stool():
    im = spr(22, 34)
    im.disc(11, 4, 9, shade(GB, 1.0))
    im.rect(2, 4, 21, 7, shade(GB, 0.7))
    legs(im, (3, 10, 17), 7, 34)
    im.rect(4, 22, 19, 23, ALU)
    return im


def s_cylinders():
    im = spr(34, 68)
    for x, col in ((3, (70, 72, 76)), (17, (200, 196, 184))):
        cyl_v(im, x, 8, x + 13, 60, col, 1.3, 0.6)
        im.rect(x + 4, 2, x + 9, 8, ALU)
        im.rect(x + 2, 1, x + 11, 3, shade(ALU, 0.8))
    im.rect(3, 26, 31, 29, ORANGE)                                    # the strap
    im.rect(1, 60, 33, 64, shade(GB, 0.7))
    LR.wheels(im, (6, 28), 64)
    return im


def table(im, x0, round_=False):
    top = (234, 230, 214)
    if round_:
        im.rect(x0 + 4, 16, x0 + 44, 21, top)
        im.rect(x0 + 6, 20, x0 + 42, 21, shade(top, 0.6))
        im.rect(x0 + 22, 21, x0 + 26, 34, ALU)
        im.rect(x0 + 14, 33, x0 + 34, 35, shade(ALU, 0.7))
    else:
        im.rect(x0 + 2, 16, x0 + 46, 20, top)
        im.rect(x0 + 2, 19, x0 + 46, 20, shade(top, 0.6))
        legs(im, (x0 + 4, x0 + 42), 20, 35)


def s_table(round_):
    im = spr(60, 36)
    for x in (0, 48):                                                 # a chair each side
        im.rect(x + 2, 4, x + 4, 24, ALU)
        im.rect(x, 20, x + 12, 23, GB)
        legs(im, (x + 1, x + 9), 23, 36)
    table(im, 6, round_)
    if not round_:
        im.rect(18, 12, 26, 16, (246, 244, 236))                      # a glass of tea, a plate
        im.rect(32, 14, 42, 16, (226, 226, 220))
    return im


def s_cases():
    im, grab = G4.s_heap(THEN)
    return im


def s_sacktruck():
    im = spr(30, 58)
    im.rect(4, 2, 6, 52, ALU)
    im.rect(24, 2, 26, 52, ALU)
    for y in (12, 26, 40):
        im.rect(4, y, 26, y + 2, shade(ALU, 0.8))
    im.rect(2, 50, 28, 53, shade(ALU, 0.7))                           # its toe
    im.rect(6, 22, 24, 48, (196, 178, 140))                           # a crate on it
    im.frame(6, 22, 24, 48, (140, 120, 90), 1)
    LR.wheels(im, (6, 24), 54)
    return im


def s_coatstand():
    im = spr(26, 76)
    im.rect(12, 4, 14, 72, ALU)
    for x in (6, 18):
        im.rect(x, 4, x + 2, 8, ALU)
    im.rect(4, 71, 22, 74, shade(ALU, 0.7))
    im.rect(14, 8, 22, 40, (80, 84, 90))                              # a coat on a hook
    im.rect(14, 8, 22, 10, (60, 62, 66))
    im.rect(4, 6, 10, 12, (90, 70, 50))                               # a hat
    return im


def s_drum():
    im = spr(44, 44)
    im.disc(22, 22, 20, (120, 100, 70))
    im.disc(22, 22, 17, (36, 34, 34))                                 # the cable wound on it
    for r_ in range(6, 17, 3):
        for a in range(0, 360, 6):
            t = math.radians(a)
            im.set(int(22 + r_ * math.cos(t)), int(22 + r_ * math.sin(t)), (60, 58, 56))
    im.disc(22, 22, 5, (120, 100, 70))
    im.disc(22, 22, 2, (40, 36, 30))
    im.rect(4, 40, 40, 44, (90, 76, 56))
    return im


def wreck(im, seed):
    r = random.Random(seed)
    for p in im.px:
        if p[3]:
            q = mix(p[:3], (116, 108, 90), 0.45)
            if r.random() < 0.08:
                q = mix(q, RUST, 0.6)
            p[0], p[1], p[2] = q
    return im


def s_trolley_down():
    """MAP21's trolley on its side, wheels to the wall."""
    up = LR.trolley(1)
    im = spr(up.h, up.w)
    for y in range(up.h):
        for x in range(up.w):
            im.px[(up.w - 1 - x) * im.w + y] = list(up.px[y * up.w + x])
    return wreck(im, 2810)


def s_coat_down():
    up = s_coatstand()
    im = spr(up.h, up.w)
    for y in range(up.h):
        for x in range(up.w):
            im.px[x * im.w + (up.h - 1 - y)] = list(up.px[y * up.w + x])
    im2 = spr(im.w, im.h)
    im2.px = [p for p in im.px]
    return wreck(im2, 2811)


def s_table_down():
    up = s_table(False)
    im = spr(up.w, up.h)
    for y in range(up.h):                                             # tipped over: upside down, sunk
        for x in range(up.w):
            im.px[(up.h - 1 - y) * up.w + x] = list(up.px[y * up.w + x])
    return wreck(im, 2812)


def s_tree(bare=False):
    """The court's tree: THEN a young lime in leaf; NOW (bare) its dead crown, a broken limb."""
    rnd = random.Random(2514 + bare)
    im = spr(112, 184)
    bark = (88, 70, 52) if not bare else (92, 86, 78)
    def limb(x, y, ang, ln, wd):
        for k in range(int(ln)):
            px, py = x + math.cos(ang) * k, y - math.sin(ang) * k
            for d in range(-int(wd // 2), int(wd // 2) + 1):
                im.set(int(px + d), int(py), shade(bark, 0.8 + 0.3 * rnd.random()))
        return x + math.cos(ang) * ln, y - math.sin(ang) * ln
    top = limb(56, 183, math.pi / 2, 90, 7)
    tips = []
    for ang, ln in ((1.0, 52), (1.9, 50), (1.45, 64), (0.6, 40), (2.5, 38)):
        if bare and ang == 0.6:
            ln = 14                                                   # the broken limb
        e = limb(top[0], top[1], ang, ln, 3)
        tips.append(e)
        for k in range(3):
            tips.append(limb(e[0], e[1], ang + rnd.uniform(-0.7, 0.7), ln * 0.4, 1))
    if not bare:                                                      # the crown in leaf
        for tx, ty in tips:
            for _ in range(9):
                im.disc(tx + rnd.uniform(-14, 14), ty + rnd.uniform(-12, 10), rnd.uniform(6, 11),
                        shade((76, 120, 56), rnd.uniform(0.75, 1.15)))
    im.rect(44, 180, 68, 184, (70, 64, 56))                           # its grating at the foot
    return im


def s_lamppost(old=False):
    """A lamp post of the court: THEN a green iron post and a lantern alight; NOW rusted, the pane broken, dark."""
    im = spr(28, 160)
    iron = (52, 74, 60) if not old else (98, 70, 50)
    im.rect(12, 30, 16, 156, iron)
    im.rect(15, 30, 16, 156, shade(iron, 0.6))
    im.rect(8, 150, 20, 160, shade(iron, 0.8))                       # the foot
    im.rect(6, 28, 22, 31, iron)                                      # the lantern: its cap, frame, glass
    im.tri(14, 6, 6, iron)
    im.rect(7, 12, 21, 28, iron)
    glass = (250, 226, 150) if not old else (40, 42, 44)
    im.rect(9, 14, 19, 27, glass)
    if not old:
        im.rect(11, 16, 17, 25, (255, 246, 210))
    else:
        for k in range(6):                                            # the broken pane
            im.set(10 + k, 15 + 2 * k % 11, (150, 150, 150))
        im.rect(9, 20, 13, 27, (0, 0, 0, 0))
    return im


SPRITES = {"bench": s_bench, "trolley": lambda: LR.trolley(1), "screen": s_screen, "jarstand": s_jarstand,
           "libtrolley": s_libtrolley, "files": s_files, "readtable": s_readtable, "chair": s_chair,
           "stool": s_stool, "cylinders": s_cylinders, "table1": lambda: s_table(False),
           "table2": lambda: s_table(True), "cases": s_cases, "sacktruck": s_sacktruck, "coatstand": s_coatstand,
           "drum": s_drum, "trolley_down": s_trolley_down, "coat_down": s_coat_down, "table_down": s_table_down,
           "tree": s_tree, "tree_bare": lambda: s_tree(True), "lamppost": s_lamppost,
           "lamppost_old": lambda: s_lamppost(True)}


# =============================================================================================================
# MAKE
# =============================================================================================================
def alias_image(part, shift):
    """MAP11's Post Box wall `part`, its columns shifted by `shift` (column c is the wall's c + shift)."""
    import gfx_institute as GI
    base = GI.wall(3, part)
    im = Img(base.w, base.h)
    im.px = [list(base.px[y * base.w + (x + shift) % base.w]) for y in range(base.h) for x in range(base.w)]
    return im


def make(out, L):
    """The textures and sprites MAP25's look asks for (tools/look25.py: lv.LOOKSPEC)."""
    import gfx_institute as GI
    import look25

    def put(kind, nm, data):
        key = f"{kind}/{nm}.png"
        assert key not in out, key
        out[key] = data
    for nm, spec in sorted(L.pics.items()):
        sp = dict(spec, **spec["params"])
        put("textures", nm, picture(_Painters, sp, None).im.png())
        if sp["pic"] == "clock" and sp["time"] == "T":         # its twin at a quarter to (ledger25.zs: the first start)
            put("textures", nm[:-1] + "Q", picture(_Painters, dict(sp, struck=True), None).im.png())
    for nm in sorted(L.aliases):
        part, role, sh = nm[4:6], nm[6], look25.SHIFTS.index(nm[7]) * 4
        src = out.get(f"textures/AJI{part}3.png")
        if sh == 0 and src is not None:
            assert src == GI.wall(3, part).png(), f"AJI{part}3 is not gfx_institute.wall(3, {part})"
            put("textures", nm, src)
        else:
            put("textures", nm, alias_image(part, sh).png())
    for fr in sorted(L.sprites):
        im = SPRITES[look25.SPRITES[fr]]()
        put("sprites", f"AJ5Z{chr(65 + fr)}0", im.png(grab=(im.w // 2, im.h)))
    for nm in sorted(L.pipes):
        time = nm[-1]
        for kind in ("main", "bore"):
            if nm[:-1] == look25.PIPE_FACE[kind]:
                put("textures", nm, pipe_face(kind, time).png())
            elif nm[:-1] == look25.PIPE_FLAT[kind]:
                put("flats", nm, pipe_flat(kind, time).png())
    print(f"MAP25's look: {len(L.pics)} pictures, {len(L.aliases)} aliases, {len(L.sprites)} sprites, "
          f"{len(L.pipes)} pipe faces and flats drawn")
