"""MAP24's look 4, "The Institute" (as MAP21): THEN and NOW only, art only (tools/gfx_look24.py's contract; read its
docstring first). Vadim chose it for THEN and NOW on 2026-11-28 (PLAN.md, "Look: MAP24, the endurance wing").

The wing THEN and NOW is the Institute of the maps before it: its walls, floors and ceilings are not repainted at
all (WALLS and FLATS are empty: a group in look 4 keeps the plain level's MAP11 walls, "Thaw" THEN and "Post Box"
NOW, and Doom's flats). What look 4 adds is MAP21's apparatus look 1, "Lamps and Reels" (tools/gfx_longrun.py): a
computing centre of the 1960s, pale grey-blue and cream enamel edged in aluminium, small round lamps, tape reels,
white keys, green scopes, orange accents, black legend plates. Its painters are reused wherever one fits, so that it
is the same hand:

  letter, name, sign, valve, hoist   black legend plates, white capitals (NOW still there, dulled; a letter's plate
                                     with a corner chipped)
  notice                             the level's own card (tools/gfx_lefthanging.py), a small A in its corner; NOW
                                     yellowed and curled at a corner, still there
  record                             an instrument cabinet front from the floor up, 160 high: the count in a counter
                                     window, tape reels, lamps, white keys; NOW its ghost (gfx_longrun.ghost)
  plan                               the wing's plan drawn as MAP21's schematic is; NOW its ghost
  pump                               MAP21's gauge board (gfx_longrun.gauge_board, look 1), KEEP DRY; NOW its ghost
  chart 1, 2                         a wall newspaper (gfx_longrun.newspaper, look 1), NOW its ghost; a tear-off
                                     calendar at the 14th (gfx_longrun.calendar), NOW the same page yellowed
  watcher                            THEN MAP21's tall piece (AJUB, a tape drive), NOW its wreck
  barrow                             THEN MAP21's trolley (AJUA, a scope on a trolley); NOW nothing
  heap                               THEN a stack of instrument cases and tape boxes; NOW nothing

Every picture is drawn over the wall of its own place, whatever that wall is (gfx_look24.picture gives the painter a
Wall already painted with it, and `w.canvas` for MAP21's painters, which paint on a 256 high wall whose foot is the
floor). Where a MAP21 painter leaves the wall (within KEEP of it, its noise) the wall's own pixels stay, so that the
picture meets its neighbours without a seam.
"""
import math
import random

import gfx_longrun as LR
from gfx import Img, text
from gfx_bus import blend
from gfx_look24 import FRAME_WORD, NOW, THEN, draw_plan, mix, shade, text_width
from gfx_longrun import (ALU, AMBER, AMBER_OFF, CREAM, GB, GREEN, INK, KEY, LRED, ORANGE, RUST, bevel, cyl_v,
                         glass_glint, lamp, louvres, reel)
import gfx_lefthanging as LH

KEEP = 3                                    # a painter's pixel within this of the wall's is the wall's
WHITE = (236, 236, 228)                     # a legend plate's capitals
PLATE_N, WHITE_N, ALU_N = (66, 64, 62), (178, 174, 162), (140, 138, 130)      # NOW: dulled
BLUEPRINT = (46, 72, 110)                   # MAP21's blueprint (40, 86, 156) dulled: BLUE must stand out
GHOST_SAT = 1.3                             # the saturation MAP21's ghost adds, mostly taken back (see ghost)


# === the wall under a picture ======================================================================================
def via_canvas(w, F, paint):
    """Run a MAP21 painter over this place's wall: it draws on a 256 high canvas whose foot is the floor F (its
    wall from gfx_longrun.on_wall, here the place's own wall at those heights); the result is copied into w by
    height, and where it left the wall the wall stays. paint(canvas) -> Img."""
    base = w.canvas(F + 256, 256)

    def own_wall(look, part, wd, shift=0):
        assert wd == base.w, (wd, base.w)
        im = Img(base.w, base.h)
        im.px = [list(p) for p in base.px]
        return im
    keep = LR.on_wall
    LR.on_wall = own_wall
    try:
        im = paint(base)
    finally:
        LR.on_wall = keep
    put(w, im, base, F + 256)


def put(w, im, base, ztop):
    for r in range(w.H):
        y = ztop - (w.z0 - r)
        if not 0 <= y < im.h:
            continue
        for c in range(min(w.w, im.w)):
            p, b = im.px[y * im.w + c], base.px[y * base.w + c]
            if max(abs(p[0] - b[0]), abs(p[1] - b[1]), abs(p[2] - b[2])) > KEEP:
                w.im.px[r * w.w + c] = [p[0], p[1], p[2], 255]


def ghost(w, F, rect, seed, stubs=1):
    """NOW: where it hung or stood THEN (rect: x1, y1, x2, y2 on the canvas, y 0 at F + 256, 256 the floor), by
    MAP21's rule (gfx_longrun.ghost): the paint as it was inside, a hard edge and soot round it, bolt holes with
    rust runs, a cut cable."""
    base = w.canvas(F + 256, 256)
    clean = w.canvas(F + 256, 256, clean=True)
    for p in clean.px:                       # MAP21's ghost brightens and saturates the paint as it was (1.4): taken
        g = (p[0] + p[1] + p[2]) / 3         # back to about the wall's own colour here, so that a ghost on NOW's green
        for i in range(3):                   # or blue dado is no large field of saturated green or blue
            p[i] = int(g + (p[i] - g) / GHOST_SAT)
    im = LR.ghost(None, w.w, [rect], 0, seed, base=base, clean=clean, stubs=[stubs])
    for p in im.px:                          # a cut cable's red insulation, on pale paint, reads as blood: grey here
        if abs(p[0] - 150) <= 2 and abs(p[1] - 40) <= 2 and abs(p[2] - 30) <= 2:
            p[0], p[1], p[2] = 74, 70, 66
    put(w, im, base, F + 256)


# === legend plates =================================================================================================
def plate_img(lines, scales, time, pad=(5, 4), gap=3, minw=0, seed=0, chip=False, rule=False):
    """A black legend plate with white capitals, an aluminium edge and four screws (RGBA). NOW dulled and dusty;
    `chip`: a corner knocked off (the wall shows there)."""
    now = time == NOW
    tw = max(text_width(s, sc) for s, sc in zip(lines, scales))
    th = sum(5 * sc for sc in scales) + gap * (len(lines) - 1)
    wd, ht = max(minw, tw + 2 * pad[0]) + 2, th + 2 * pad[1] + 2
    ground, edge, ink = (INK, ALU, WHITE) if not now else (PLATE_N, ALU_N, WHITE_N)
    im = Img(wd, ht, edge + (255,))
    im.rect(1, 1, wd - 1, ht - 1, ground)
    im.rect(0, 0, wd, 1, shade(edge, 1.2))
    im.rect(0, ht - 1, wd, ht, shade(edge, 0.6))
    y = 1 + pad[1]
    for k, (s, sc) in enumerate(zip(lines, scales)):
        text(im, s, (wd - text_width(s, sc)) // 2, y, ink, sc)
        y += 5 * sc + gap
        if rule and k == 0:
            im.rect(pad[0], y - gap // 2 - 1, wd - pad[0], y - gap // 2, ORANGE if not now else (150, 104, 70))
    for sx, sy in ((2, 2), (wd - 4, 2), (2, ht - 3), (wd - 4, ht - 3)):
        LR.screw(im, sx, sy, edge)
    if now:
        r = random.Random(700 + seed)
        for _ in range(wd * ht // 14):                           # dust and scratches
            x, yy = r.randrange(1, wd - 1), r.randrange(1, ht - 1)
            blend(im, x, yy, (120, 112, 96), r.uniform(0.15, 0.4))
        for x in range(wd):                                      # dust on its top edge
            blend(im, x, 1, (150, 140, 120), 0.5)
        if chip:
            k = 7
            for yy in range(k):
                for x in range(k - yy):
                    im.px[(ht - 1 - yy) * wd + (wd - 1 - x)] = [0, 0, 0, 0]
            for i in range(k + 1):                               # the broken edge, paler
                x, yy = wd - 1 - (k - i), ht - 1 - i
                if 0 <= x < wd and 0 <= yy < ht:
                    im.set(x, yy, (150, 146, 136))
    return im


def shadow(w, c1, ztop, c2, zbot, a=0.35):
    w.rect(c1 + 1, ztop - 1, c2 + 1, zbot - 1, (20, 18, 16), a)


def hang_plate(w, im, cx, ztop, a=0.35):
    c1 = cx - im.w // 2
    shadow(w, c1, ztop, c1 + im.w, ztop - im.h, a)
    w.paste(im, c1, ztop)


def p_letter(w, spec, time):
    letter, z = spec["letter"], spec.get("z", 96)
    im = plate_img((letter, FRAME_WORD), (5, 1), time, pad=(8, 5), gap=6, seed=ord(letter), chip=True)
    hang_plate(w, im, w.w // 2, z + 58)
    if time == THEN:                                             # a small lamp on it: the frame is on test
        LRlamp(w, w.w // 2 + im.w // 2 - 6, z + 52, AMBER)


def LRlamp(w, c, z, col):
    """MAP21's small round lamp on a wall (gfx_longrun.lamp), drawn by height."""
    im = Img(9, 9, (0, 0, 0, 0))
    lamp(im, 4, 4, 1.6, col, True, (40, 40, 44))
    w.paste(im, c - 4, z + 4)


def p_name(w, spec, time):
    im = plate_img(spec["lines"], (1, 1), time, pad=(8, 6), gap=7, minw=min(w.w - 20, 104), seed=11, rule=True)
    hang_plate(w, im, w.w // 2, 176, 0.4)


def p_sign(w, spec, time):
    s = spec["lines"][0]
    sc = 2 if text_width(s, 2) + 10 <= w.w else 1                # (STRONGROOM fits 128 at 2, its plate wall to wall)
    z = spec.get("z", 0)
    px = max(3, min(6, (w.w - text_width(s, sc) - 6) // 2))
    im = plate_img((s,), (sc,), time, pad=(px, 4), seed=len(s))
    ztop = z + (78 if z > 100 else 170)
    if z >= 150:                                                 # on an upper over a way: low on it
        ztop = z + 6 + im.h + 30
    hang_plate(w, im, w.w // 2, ztop)


def p_valve(w, spec, time):
    F = spec.get("z", 128)
    zt = F + 92
    im = plate_img(spec["lines"], (1, 1), time, pad=(5, 4), gap=4, seed=21)
    hang_plate(w, im, w.w // 2, zt)
    col = ORANGE if time == THEN else (150, 104, 70)             # an arrow to the lever, on the viewer's left
    zm = zt - im.h - 8
    c0 = w.w // 2 - 14
    for i in range(5):
        w.rect(c0 + i, zm + 4 - i, c0 + i + 1, zm - 4 + i, col)
    w.rect(c0 + 4, zm + 1, c0 + 26, zm - 1, col)


def p_hoist(w, spec, time):
    F = spec.get("z", 80)
    im = plate_img(spec["lines"], (2, 1), time, pad=(6, 5), gap=5, minw=min(w.w - 12, 84), seed=31, rule=True)
    hang_plate(w, im, w.w // 2, F + 98, 0.4)


# === the notice ====================================================================================================
def notice_card(time, second=False, lines=None, letter="A"):
    """gfx_lefthanging's card (the level's own notice, MAP21's manner), RGBA, 64 x 60: its rows 96.. of the wall
    over the frame; a small A in a ring in its corner (the frame's letter: since 2026-12-05 the card hangs at C, D
    and E too, each with its own). NOW yellowed, the ink faded, foxed, its corner curled.
    `second`: the rig's second card (THEN in bay C, the second version), 64 x 130, its own lines, a small C."""
    now = time == NOW
    im = Img(64, 130 if second else 60, (0, 0, 0, 0))
    red, blue, card = (196, 36, 30), (36, 64, 140), (248, 248, 244)
    if now:
        red, blue, card = (150, 72, 52), (74, 80, 108), (222, 204, 150)
    x1, y1, x2, y2 = (3, 2, 61, 128) if second else (5, 2, 59, 56)      # (gfx_lefthanging's 98..152, less 96)
    im.rect(x1 + 1, y1 + 1, x2 + 1, y2 + 1, (40, 40, 40))
    im.rect(x1, y1, x2, y2, card)
    im.frame(x1, y1, x2, y2, red, 1)
    im.rect(x1 + 2, y1 + 2, x2 - 2, y1 + 4, blue)
    y = y1 + 9
    for s, c in (lines or (LH.LINES2 if second else LH.LINES)):
        if s == "-":
            im.rect(14, y + 1, 50, y + 2, red)
            y += 7
            continue
        wd = len(s) * 6 - 1
        LH.words(im, s, 32 - wd // 2, y, red if c == "r" else blue)
        y += 10
    im.rect(x1 + 2, y2 - 4, x2 - 2, y2 - 2, blue)
    ax, ay = (55, y2 - 10) if second else (53, 46)
    im.disc(ax, ay, 4.2, blue)                                   # the small A (C), bottom right
    im.disc(ax, ay, 3.2, card)
    text(im, "C" if second else letter, ax - 2, ay - 2, blue, 1)
    im.disc(32, y1 - 0.5, 1.5, (80, 80, 84))                     # the pin
    if now:
        r = random.Random(741)
        for _ in range(40):                                      # foxing
            blend(im, r.randrange(x1 + 1, x2 - 1), r.randrange(y1 + 1, y2 - 1), (150, 110, 60), r.uniform(0.2, 0.45))
        for x in range(x1, x2):                                  # browner at its edges
            for yy in (y1 + 1, y2 - 2):
                blend(im, x, yy, (170, 130, 80), 0.4)
        k = 11                                                   # the bottom left corner curled up and over
        for yy in range(y2 - k, y2 + 2):
            for x in range(x1, x1 + k + 2):
                if (x - x1) + (y2 - 1 - yy) < k:
                    im.px[yy * im.w + x] = [0, 0, 0, 0]
        for i in range(k):                                       # the card's back, folded over
            for j in range(k - i):
                x, yy = x1 + i, y2 - k + j
                if (x - x1) + (y2 - 1 - yy) >= k - 1 and (x - x1) + (y2 - 1 - yy) < k + 6:
                    im.set(x + 3, yy - 3 + i // 2, (200, 184, 136))
        for i in range(k):
            im.set(x1 + i, y2 - k + i, (120, 100, 70))
    return im


def p_notice(w, spec, time):
    z = spec.get("z", 96)
    if spec.get("card") == 2:                                    # (clock: the first history's card, 2026-12-04)
        w.paste(notice_card(time, True, LH.LINES2_FIRST if spec.get("clock") else None), 0 + (w.w - 64) // 2, z + 130)
        return
    w.paste(notice_card(time, letter=spec.get("letter", "A")), 0 + (w.w - 64) // 2, z + 64)


# === the record: an instrument cabinet front ==========================================================================
REC_H = 160


def cabinet_front(wd, lines, seed):
    """A counting cabinet in Lamps and Reels, wd x 160 (RGBA): an aluminium cap, a cream band with its legend plate,
    the count in a counter window (white figures on black drums), DAYS ON TEST, two tape reels behind glass, a row
    of lamps, white keys with one orange, a louvred foot, the black plinth."""
    rnd = random.Random(seed)
    im = Img(wd, REC_H, GB + (255,))
    LR.fill(im, 0, 0, wd, REC_H, GB, 0.015, seed)
    LR.fill(im, 0, 2, wd, 14, CREAM, 0.01, seed + 1)
    im.rect(0, 0, wd, 2, ALU)
    im.rect(0, 14, wd, 15, shade(GB, 0.6))
    for x in (1, wd - 3):
        cyl_v(im, x, 0, x + 2, REC_H - 8, ALU, 1.2, 0.7)
    im.rect(0, 0, 1, REC_H, shade(GB, 0.4))
    im.rect(wd - 1, 0, wd, REC_H, shade(GB, 0.4))
    cx = wd // 2
    LR.legend(im, lines[0], cx, 3)                               # FRAME A
    # the counter window: figures on drums, the middle of each drum lit
    count = lines[2]
    cw = len(count) * 12 - 2
    x0 = cx - cw // 2
    im.rect(x0 - 5, 19, x0 + cw + 5, 39, shade(ALU, 0.8))
    im.rect(x0 - 4, 20, x0 + cw + 4, 38, (20, 20, 24))
    for k, ch in enumerate(count):
        if ch == " ":
            continue
        dx = x0 + k * 12
        for yy in range(21, 37):
            f = 0.55 + 0.45 * math.sin(math.pi * (yy - 21) / 16)
            im.rect(dx - 2, yy, dx + 12, yy + 1, shade((44, 44, 48), f))
        text(im, ch, dx, 24, (240, 240, 232), 2)
    glass_glint(im, x0 - 4, 20, x0 + cw + 4, 38, 0.12)
    LR.legend(im, lines[1], cx, 42)                              # DAYS ON TEST
    # two reels behind glass
    im.rect(6, 56, wd - 6, 98, shade(ALU, 0.8))
    im.rect(7, 57, wd - 7, 97, (40, 46, 54))
    r = min(15, (wd - 20) // 4)
    reel(im, cx - r - 3, 77, r, ALU, fullness=0.7)
    reel(im, cx + r + 3, 77, r, ALU, fullness=0.35)
    im.rect(cx - r - 3, 92, cx + r + 4, 93, (90, 70, 50))        # the tape between them
    glass_glint(im, 7, 57, wd - 7, 97, 0.14)
    n = max(4, (wd - 16) // 10)                                  # the lamps
    for i in range(n):
        x = 10 + i * (wd - 20) / (n - 1)
        c = (GREEN, AMBER, AMBER, LRED)[i % 4]
        lamp(im, x, 106, 2.2, c, rnd.random() < 0.75, (40, 40, 44))
    nk = (wd - 12) // 8                                          # the keys, one orange
    for i in range(nk):
        x = 6 + i * 8
        c = ORANGE if i == nk - 2 else KEY
        im.rect(x, 114, x + 6, 124, shade(c, 0.7))
        im.rect(x, 114, x + 6, 122, c)
    louvres(im, 8, 130, wd - 8, 150, GB)
    foot = (40, 42, 46)
    im.rect(0, REC_H - 8, wd, REC_H, foot)
    im.rect(0, REC_H - 8, wd, REC_H - 7, shade(foot, 0.5))
    bevel(im, 0, 15, wd, REC_H - 8, GB)
    im.noise(2, seed + 9)
    return im


def p_record(w, spec, time):
    F = 0
    if time == NOW:                                              # gone: its ghost, from the floor up
        ghost(w, F, (1, 256 - REC_H, w.w - 1, 256), 610 + ord(spec.get("letter", "A")), stubs=2)
        return
    im = cabinet_front(w.w - 2, spec["lines"], 600 + ord(spec.get("letter", "A")))
    for c in (0, w.w - 1):                                       # its contact with the wall, each side
        for z in range(F + 1, F + REC_H + 1):
            w.at(c, z, (30, 28, 26), 0.45)
    w.paste(im, 1, F + REC_H)


# === the plan: drawn as MAP21's schematic is ===========================================================================
SC = (10, 70, 118, 196)                    # gfx_longrun.schematic's drawing, x and y on its 256 high wall
SC_GHOST = LR.RECT["SC"]


def p_plan(w, spec, time):
    F = 0
    if time == NOW:
        ghost(w, F, SC_GHOST, 620)
        return
    x1, y1, x2, y2 = SC
    zt, zb = F + 256 - y1, F + 256 - y2
    ink, frame = (226, 238, 250), ALU
    w.rect(x1 - 3, zt + 3, x2 + 3, zb - 3, frame)
    w.rect(x1 - 3, zt + 3, x2 + 3, zt + 2, shade(frame, 1.25))
    w.rect(x1 - 3, zb - 2, x2 + 3, zb - 3, shade(frame, 0.5))
    r = random.Random(4901)
    for z in range(zb + 1, zt + 1):
        for c in range(x1, x2):
            w.at(c, z, shade(BLUEPRINT, 1 + r.uniform(-0.02, 0.02)))
    for c in range(x1, x2, 8):                                   # the grid
        for z in range(zb + 1, zt + 1):
            w.at(c, z, ink, 0.12)
    for z in range(zt, zb, -8):
        for c in range(x1, x2):
            w.at(c, z, ink, 0.12)
    cx = (x1 + x2) // 2
    title = spec["title"]
    w.centre(title[0], cx, zt - 5, ink, 1)
    w.rect(cx - 44, zt - 13, cx + 44, zt - 14, ink)
    draw_plan(w, spec["plan"], x1 + 5, zt - 18, x2 - 5, zb + 18, ink, faint=mix(ink, BLUEPRINT, 0.45),
              letters=BLUEPRINT)
    w.rect(x2 - 30, zb + 13, x2 - 4, zb + 4, ink)                 # the title block, as the schematic's
    w.rect(x2 - 29, zb + 12, x2 - 5, zb + 5, BLUEPRINT)
    w.rect(x2 - 26, zb + 10, x2 - 10, zb + 9, ink)


# === the pump: MAP21's gauge board =====================================================================================
PUMP_DOWN = 64                              # MAP21's gauge board stands from the floor here (its close camera is low)


def p_pump(w, spec, time):
    F = spec.get("z", -120) - PUMP_DOWN
    if time == NOW:
        ghost(w, F, LR.RECT["GB"], 630, stubs=2)
        return

    def paint(base):
        im = LR.gauge_board(1, 0, "LA")
        LR.legend(im, spec["lines"][0], 64, 76 + 5)              # KEEP DRY over its VALVE 3 (wider: it covers it)
        return im
    via_canvas(w, F, paint)


# === the charts: a wall newspaper; a tear-off calendar ===================================================================
def p_chart(w, spec, time):
    F = 0
    if spec.get("n", 1) == 1:
        if time == NOW:
            ghost(w, F, LR.RECT["WN"], 640)
            return
        via_canvas(w, F, lambda base: LR.newspaper(1, 0, "CO"))
        return
    via_canvas(w, F, lambda base: LR.calendar("CO", 2 if time == THEN else 3, 0, w=w.w, day="14"))


PICTURES = {"letter": p_letter, "notice": p_notice, "record": p_record, "plan": p_plan, "name": p_name,
            "sign": p_sign, "pump": p_pump, "valve": p_valve, "hoist": p_hoist, "chart": p_chart}
WALLS = {}                                  # not repainted: the plain level's (MAP11's) walls stay
FLATS = {}


# === the things ======================================================================================================
def s_watcher(time):
    """THEN MAP21's tall piece in look 1 (a tape drive, 40 x 96); NOW its wreck, in the manner of MAP21's emitter
    wreck: glass gone, reels gone, lamps dead, keys missing, the louvres off and the guts out, dull and rusty."""
    im = LR.tall(1)
    if time == THEN:
        return im, (20, 96)
    rnd = random.Random(6400)
    im.rect(5, 10, 35, 56, (26, 28, 32))                         # the window's glass gone
    for x0, y0, sx, sy in ((5, 10, 1, 1), (34, 10, -1, 1), (5, 55, 1, -1)):
        for i in range(rnd.randrange(4, 8)):                     # shards left in the frame
            for j in range(rnd.randrange(2, 6) - i // 2):
                im.set(x0 + sx * j, y0 + sy * i, (150, 160, 166))
    for cy in (21, 44):                                          # the reels gone: their hubs
        im.disc(20, cy, 3.2, (110, 112, 112))
        im.disc(20, cy, 1.3, (20, 20, 22))
    for r in range(2):                                           # the lamps dead
        for col in range(5):
            lamp(im, 8 + col * 6, 62 + r * 6, 1.6, (70, 60, 48), False)
    for col in (1, 3):                                           # two keys gone
        im.rect(6 + col * 6, 74, 10 + col * 6, 80, (22, 22, 24))
    im.rect(6, 84, 34, 94, (24, 22, 22))                         # the louvres off, the guts out
    for k in range(5):
        c = rnd.choice(((150, 40, 30), (40, 60, 120), (200, 190, 60), (60, 60, 66)))
        x = 9 + k * 5
        for y in range(85, 94):
            im.set(x + (y // 3) % 2, y, c)
    for y in range(96):                                          # dull, towards the ruin's khaki
        for x in range(40):
            p = im.px[y * 40 + x]
            if p[3]:
                im.px[y * 40 + x] = list(mix(p[:3], (120, 112, 92), 0.35)) + [255]
    for x in range(30, 40):                                      # a dent and a corner gone at the top
        for y in range(0, max(0, 6 - (x - 30) // 2)):
            im.px[y * 40 + x] = [0, 0, 0, 0]
    for _ in range(140):                                         # rust, as the emitter's wreck
        x, y = rnd.randrange(40), rnd.randrange(96)
        p = im.px[y * 40 + x]
        if p[3]:
            im.set(x, y, shade(mix(p[:3], RUST, 0.6), rnd.uniform(0.6, 1.0)))
    return im, (20, 96)


def s_barrow(time):
    """THEN MAP21's trolley in look 1 (a scope on a trolley, 40 x 56); NOW nothing (MAP21: sprites leave nothing)."""
    assert time == THEN, time
    return LR.trolley(1), (20, 56)


def case(im, x1, y1, x2, y2, body, seed):
    """An instrument case seen from the front: enamel body, aluminium edges and corners, latches, a handle."""
    LR.fill(im, x1, y1, x2, y2, body, 0.02, seed)
    bevel(im, x1, y1, x2, y2, body)
    im.frame(x1, y1, x2, y2, shade(ALU, 0.85), 1)
    for x, y in ((x1, y1), (x2 - 3, y1), (x1, y2 - 3), (x2 - 3, y2 - 3)):
        im.rect(x, y, x + 3, y + 3, ALU)
    mid = (y1 + y2) // 2
    im.rect(x1 + 1, mid, x2 - 1, mid + 1, shade(body, 0.6))     # the lid's seam
    for x in (x1 + 5, x2 - 8):                                  # latches
        im.rect(x, mid - 1, x + 3, mid + 2, ALU)
    hx = (x1 + x2) // 2
    im.rect(hx - 5, y1 - 2, hx + 5, y1, (40, 40, 44))            # the handle on top
    im.rect(hx - 5, y1 - 2, hx - 4, y1 + 1, (40, 40, 44))
    im.rect(hx + 4, y1 - 2, hx + 5, y1 + 1, (40, 40, 44))


def s_heap(time):
    """THEN a stack of instrument cases and tape boxes, 48 x 40; NOW nothing (MAP21: sprites leave nothing)."""
    assert time == THEN, time
    im = Img(48, 40, (0, 0, 0, 0))
    case(im, 1, 24, 47, 40, GB, 6501)                            # a long case on the floor
    LR.legend(im, "07", 12, 27)
    for k in range(4):                                           # tape boxes, flat, on its left
        y = 21 - k * 4
        c = (CREAM, GB, CREAM, (214, 206, 184))[k]
        x1 = 3 + (k % 2)
        im.rect(x1, y, x1 + 22, y + 4, c)
        im.rect(x1, y + 3, x1 + 22, y + 4, shade(c, 0.6))
        im.rect(x1 + 8, y + 1, x1 + 14, y + 3, ORANGE if k == 1 else (240, 238, 226))   # its label
    case(im, 27, 10, 45, 24, CREAM, 6502)                        # a small cream case on its right
    im.rect(32, 13, 40, 16, ORANGE)
    return im, (24, 40)


SPRITES = {"watcher": s_watcher, "heap": s_heap, "barrow": s_barrow}
