"""MAP27's gate of three leaves: its looks and its two ages (task map27-gate-look, 2026-12-21; a look board).

The gate (hinge doors 8, 9, 10: the left, middle and right leaf; PLAN.md "The gate lab (built 2026-12-07)") is one
picture of 384 by 128 cut in three leaves of 128 by 128, so that the leaves side by side in order read as one door and
each alone still says which third it is (the gate lab: a shuffled gate must be told from a whole one).

Nothing of id's is drawn here. A look is a list of pieces of id's textures and patches by name (cut out of the
player's IWAD when the game loads: TEXTURES, a WallTexture of the piece's size with id's picture laid at minus its
corner), laid on the 384 by 128 of the gate, and Ajar's own drawing over them (a transparent picture, Style Overlay:
its colours laid by their alpha, the leaf staying opaque; CopyAlpha copies the alpha too, and the first shots showed
the leaf see-through wherever the rust was: white runs on a leaning leaf, black blotches in the row). The old age (ten years on, rusted to its frames) is the same door with a second picture of Ajar's over it: rust run from
the rivets and the seams, the paint or polish gone in patches, the foot stained; and id's pieces dulled (Blend).

The switches (unset: the gate as it was built, file for file):
  AJAR_GATE27      0 as it is (id's BIGDOOR5 three times, Ajar's iron arch and straps over the three)
                   1 UAC steel: Doom's silver base door, the UAC band and emblem across the three (BIGDOOR2, BIGDOOR1's)
                   2 brown tech: Doom's brown door (BIGDOOR4) wide, its hazard foot and a light strip across the three
                   3 Doom's hell: the Icon of Sin's face (ZZZFACE4) over the three, green marble, dark iron bands
  AJAR_GATE27_AGE  new (unset) or old

What it makes (gfx_hinge.make_gate puts it in textures.txt; the names as before, so hinge.zs is not touched):
  AJGO1..3   patch: Ajar's drawing's thirds          AJGU1..3   patch: the old age's thirds (rust, stains)
  AJGXnnn    texture: a piece of id's, cut out       AJGL1..3   texture: leaf k, 128 by 128 (its pieces, the drawing)
  AJGA, AJGB, AJGC A0, AJGH1..3, AJGS1..3, AJGF1..3: as gfx_hinge.make_gate's, each the leaf AJGLk
"""
import math
import os
import random

from gfx import Img, shade

W, H = 384, 128

# ----------------------------------------------------------------------------------------------------------------
# A piece: (id's name, x, y, w, h of the cut in it, x, y on the gate, options). Options: flipx, blend (r, g, b, a: id's
# piece tinted toward the colour by a, TEXTURES' Blend), old_blend (the same, only in the old age).


def P(src, sx, sy, w, h, dx, dy, **o):
    return dict(src=src, sx=sx, sy=sy, w=w, h=h, dx=dx, dy=dy, **o)


def tile(src, sx, sy, w, h, x0, x1, dy, **o):
    """id's cut (sx, sy, w, h) laid again and again from x0 to x1 (the last one cut short)."""
    out, x = [], x0
    while x < x1:
        ww = min(w, x1 - x)
        out.append(P(src, sx, sy, ww, h, x, dy, **o))
        x += ww
    return out


# --- look 0: as it is ---------------------------------------------------------------------------------------------
def look0():
    pieces = [P("BIGDOOR5", 0, 0, 128, 128, 128 * k, 0) for k in range(3)]
    rivets = [(x, y) for y0 in (10, 106) for x in range(30, 370, 32) for y in (y0 + 4,)]
    rivets += [(round(192 + 171.5 * math.cos(math.radians(90 + t * 1.45))), round(134 - 103.5 * math.sin(math.radians(90 + t * 1.45))))
               for t in range(-60, 61, 12)]
    rivets += [(x + 128 * k, y) for k in range(3) for x in (8, 60, 116) for y in range(8, 124, 12)]
    seams = [(10, 14, 370), (19, 14, 370), (106, 14, 370), (115, 14, 370)]
    return dict(pieces=pieces, drawing=drawing0, rivets=rivets, seams=seams, metal=(126, 72, 42),
                stain=(58, 40, 26), dull=(92, 70, 52, 0.22), loss=None)


def drawing0():
    import gfx_hinge
    return gfx_hinge.gate_drawing()


# --- look 1: UAC steel ----------------------------------------------------------------------------------------------
# id's BIGDOOR2 (Doom's silver door) gives the gate its top band (rows 0..16), its hazard foot (rows 112..128) and its
# two outer edges; BIGDOOR1's brushed plate (W13_1) and its UAC band (DOOR2_1: the brown band, the emblem, the slots)
# fill the 368 between, the band across the three leaves, the emblem on the middle leaf's middle.
def look1():
    p = []
    # the body, rows 16..112: brushed steel, then DOOR2_1's slot row (its rows 0..22), its foot row (64..96)
    p += tile("W13_1", 0, 0, 64, 72, 8, 376, 16)
    p += tile("W13_1", 0, 0, 64, 24, 8, 376, 88)
    p += tile("DOOR2_1", 16, 0, 64, 22, 8, 376, 16)
    p += tile("DOOR2_1", 16, 64, 64, 32, 8, 376, 80)
    # the UAC band (DOOR2_1 rows 24..64): its plain brown across, the emblem on the middle, the tabs at both ends
    p += tile("DOOR2_1", 10, 24, 10, 40, 24, 360, 40)
    p += [P("DOOR2_1", 20, 24, 56, 40, 164, 40)]
    p += [P("DOOR2_1", 78, 20, 18, 48, 358, 36), P("DOOR2_1", 78, 20, 18, 48, 8, 36, flipx=True)]
    # BIGDOOR2's outer edges, top band and foot
    p += [P("BIGDOOR2", 0, 16, 8, 96, 0, 16), P("BIGDOOR2", 120, 16, 8, 96, 376, 16)]
    p += [P("BIGDOOR2", 0, 0, 64, 16, 0, 0)] + tile("BIGDOOR2", 64, 0, 40, 16, 64, 320, 0) + [P("BIGDOOR2", 64, 0, 64, 16, 320, 0)]
    p += [P("BIGDOOR2", 0, 112, 64, 16, 0, 112)] + tile("BIGDOOR2", 16, 112, 32, 16, 64, 320, 112) + [P("BIGDOOR2", 64, 112, 64, 16, 320, 112)]
    rivets = [(x, y) for x in (3, 380) for y in range(20, 110, 8)] + [(x, 30) for x in range(24, 370, 16)]
    seams = [(16, 0, 384), (40, 24, 360), (80, 8, 376), (112, 0, 384)]
    return dict(pieces=p, drawing=None, rivets=rivets, seams=seams, metal=(150, 150, 150),
                stain=(70, 52, 38), dull=(110, 84, 60, 0.24), loss=(88, 74, 62))


# --- look 2: brown tech ---------------------------------------------------------------------------------------------
# id's BIGDOOR4 (Doom's brown door with its red light strips) made wide and mirrored about the gate's middle: its left
# part at the left end, its middle twice toward the centre, and the same turned over (FlipX) on the right, so that the
# middle leaf holds the axis (the hazard foot's stripes meet there in a chevron), the left and right leaves the ends.
def look2():
    p = []
    p += [P("BIGDOOR4", 0, 0, 64, 128, 0, 0)] + tile("BIGDOOR4", 32, 0, 64, 128, 64, 192, 0)
    p += [P("BIGDOOR4", 32, 0, 64, 128, 192, 0, flipx=True), P("BIGDOOR4", 32, 0, 64, 128, 256, 0, flipx=True),
          P("BIGDOOR4", 0, 0, 64, 128, 320, 0, flipx=True)]
    rivets = [(x, y) for x in (3, 380) for y in range(20, 110, 8)]
    seams = [(16, 0, 384), (112, 0, 384)]
    return dict(pieces=p, drawing=None, rivets=rivets, seams=seams, metal=(140, 110, 80),
                stain=(62, 44, 30), dull=(96, 66, 44, 0.24), loss=(80, 58, 40))


# --- look 3: Doom's hell --------------------------------------------------------------------------------------------
# The Icon of Sin's face (id's ZZZFACE4: the brows, the eyes and the fangs, 256 wide) on the gate's middle, so that
# the left leaf holds its left eye, the middle its nose and fangs, the right its right eye; green marble (MARBLE1)
# beside it; a band of id's dark iron (METAL) along the top and the foot, across the three.
def look3():
    p = []
    p += tile("MARBLE1", 0, 0, 64, 128, 0, 64, 0) + tile("MARBLE1", 0, 0, 64, 128, 320, 384, 0)
    p += [P("ZZZFACE4", 8, 0, 240, 128, 72, 0)]
    p += [P("METAL", 0, 0, 8, 128, 64, 0), P("METAL", 56, 0, 8, 128, 312, 0)]
    p += tile("METAL", 0, 0, 64, 8, 0, 384, 0) + tile("METAL", 0, 120, 64, 8, 0, 384, 120)
    rivets = [(x, y) for x in range(4, 384, 8) for y in (4, 124)] + [(x, y) for x in (68, 316) for y in range(12, 120, 8)]
    seams = [(8, 0, 384), (120, 0, 384)]
    return dict(pieces=p, drawing=None, rivets=rivets, seams=seams, metal=(70, 60, 50),
                stain=(40, 46, 30), dull=(60, 70, 50, 0.22), loss=(48, 58, 40))


LOOKS = {0: look0, 1: look1, 2: look2, 3: look3}


def choice():
    """(look, old) by the switches, or None when both are unset (the gate as it was built)."""
    lv, av = os.environ.get("AJAR_GATE27"), os.environ.get("AJAR_GATE27_AGE")
    if lv is None and av is None:
        return None
    look = int(lv) if lv not in (None, "") else 0
    if look not in LOOKS:
        raise ValueError(f"AJAR_GATE27={lv}: 0 (as it is), 1 (UAC steel), 2 (brown tech), 3 (Doom's hell)")
    if (av or "new") not in ("new", "old"):
        raise ValueError(f"AJAR_GATE27_AGE={av}: new or old")
    return look, (av or "new") == "old"


# ----------------------------------------------------------------------------------------------------------------
# The old age: Ajar's drawing of ten years over the door (transparent but for what time did).
RUST = ((150, 66, 24), (122, 54, 22), (172, 92, 40), (98, 46, 22))


def _noise1(n, seed, smooth=3):
    rnd = random.Random(seed)
    a = [rnd.random() for _ in range(n)]
    for _ in range(smooth):
        a = [(a[max(i - 1, 0)] + 2 * a[i] + a[min(i + 1, n - 1)]) / 4 for i in range(n)]
    return a


def _blend(im, x, y, c, a):
    """lay colour c at alpha a (0..1) over what the drawing holds at (x, y), as Style Overlay will lay it on the door."""
    if not (0 <= x < im.w and 0 <= y < im.h) or a <= 0:
        return
    p = im.px[y * im.w + x]
    a0 = p[3] / 255
    na = a + a0 * (1 - a)
    if na <= 0:
        return
    for i in range(3):
        p[i] = round((c[i] * a + p[i] * a0 * (1 - a)) / na)
    p[3] = min(255, round(na * 255))


def _streak(im, rnd, x, y, length, width, col, a0):
    """a run of rust down from (x, y): strongest at its source, thinning and fading, wandering a little."""
    xs = x + 0.0
    for i in range(length):
        t = i / max(1, length - 1)
        a = a0 * (1 - t) ** 1.3 * (0.75 + 0.25 * rnd.random())
        w = max(1, round(width * (1 - 0.6 * t)))
        for k in range(w):
            _blend(im, round(xs) + k - w // 2, y + i, shade(col, 0.9 + 0.2 * rnd.random()), a)
        if rnd.random() < 0.12:
            xs += rnd.choice((-1, 1)) * 0.5


def _blotch(im, rnd, cx, cy, r, col, a0):
    """a patch where the paint or polish has gone: an irregular round of col, soft at its edge."""
    ang = _noise1(36, rnd.randint(0, 99999), 2)
    for y in range(int(cy - r * 1.4), int(cy + r * 1.4) + 1):
        for x in range(int(cx - r * 1.4), int(cx + r * 1.4) + 1):
            d = math.hypot(x - cx, (y - cy) * 1.3)
            k = int((math.atan2(y - cy, x - cx) + math.pi) / (2 * math.pi) * 36) % 36
            rr = r * (0.7 + 0.6 * ang[k])
            if d < rr:
                e = min(1.0, (rr - d) / 2.5)
                _blend(im, x, y, shade(col, 0.85 + 0.3 * rnd.random()), a0 * e * (0.8 + 0.2 * rnd.random()))


def aged(spec, seed=2710):
    rnd = random.Random(seed)
    im = Img(W, H, (0, 0, 0, 0))
    stain, loss = spec["stain"], spec["loss"]
    # the paint or polish gone in patches (bare, dull metal or grime), more toward the foot, rust at their hearts
    if loss:
        for _ in range(44):
            x, y = rnd.uniform(4, W - 4), H - 1 - abs(rnd.gauss(0, 50))
            r = rnd.uniform(3, 10)
            _blotch(im, rnd, x, y, r, loss, rnd.uniform(0.45, 0.7))
            if r > 5:
                _blotch(im, rnd, x + rnd.uniform(-2, 2), y + rnd.uniform(-2, 2), r * 0.45, RUST[3], 0.5)
                _streak(im, rnd, round(x), round(y + r * 0.5), rnd.randint(6, 18), 2, RUST[1], 0.5)
    # the foot: the floor's wet and dirt for ten years, up to an uneven line
    top = _noise1(W, rnd.randint(0, 9999), 4)
    for x in range(W):
        h = 10 + round(18 * top[x])
        for y in range(H - h, H):
            t = (y - (H - h)) / h
            _blend(im, x, y, shade(stain, 0.85 + 0.3 * rnd.random()), 0.12 + 0.55 * t * t)
    # each leaf's edges, where it meets its frame and its neighbour: rust eaten in, broken along its length
    for k in range(3):
        for side in (0, 1):
            nz = _noise1(H, rnd.randint(0, 9999), 3)
            for y in range(H):
                for d in range(4):
                    x = 128 * k + (d if side == 0 else 127 - d)
                    a = (0.7 - 0.15 * d) * max(0.0, nz[y] * 1.7 - 0.3)
                    _blend(im, x, y, shade(RUST[3], 0.8 + 0.3 * rnd.random()), a)
            for _ in range(3):
                x = 128 * k + (rnd.randint(1, 4) if side == 0 else 126 - rnd.randint(0, 3))
                _streak(im, rnd, x, rnd.randint(0, H - 40), rnd.randint(10, 34), 1, rnd.choice(RUST), 0.5)
    # rust from the seams of the bands: runs down from them, thin, as id's own runs on its doors
    for y, x0, x1 in spec["seams"]:
        nz = _noise1(x1 - x0, rnd.randint(0, 9999), 2)
        for x in range(x0, x1):
            _blend(im, x, y, rnd.choice(RUST), max(0.0, nz[x - x0] * 1.4 - 0.4))
        for _ in range((x1 - x0) // 12):
            _streak(im, rnd, rnd.randint(x0, x1 - 1), y, rnd.randint(5, 40), rnd.choice((1, 1, 2)), rnd.choice(RUST), rnd.uniform(0.45, 0.8))
    # rust from the rivets: a ring round the head and a run below it
    for x, y in spec["rivets"]:
        if rnd.random() < 0.6:
            for dx in (-1, 0, 1):
                _blend(im, x + dx, y + 2, rnd.choice(RUST), 0.55)
            _streak(im, rnd, x, y + 2, rnd.randint(4, 20), rnd.choice((1, 2)), rnd.choice(RUST), rnd.uniform(0.45, 0.8))
    return im


# ----------------------------------------------------------------------------------------------------------------
def thirds(im):
    out = []
    for k in range(3):
        t = Img(128, H, (0, 0, 0, 0))
        for y in range(H):
            t.px[y * 128:(y + 1) * 128] = [list(p) for p in im.px[y * W + 128 * k:y * W + 128 * (k + 1)]]
        out.append(t)
    return out


def leaves(out, look, old):
    """The three leaves AJGL1..3 (and the cut pieces, the drawing and the old age's patches): TEXTURES text."""
    spec = LOOKS[look]()
    tex = [f"\n// MAP27's gate, look {look}, {'old' if old else 'new'} (tools/gfx_gate27.py, AJAR_GATE27, AJAR_GATE27_AGE): "
           "id's pieces by name, Ajar's drawing over them\n"]
    cut = {}
    for pc in spec["pieces"]:
        key = (pc["src"], pc["sx"], pc["sy"], pc["w"], pc["h"])
        if key not in cut:
            nm = f"AJGX{len(cut):03d}"
            cut[key] = nm
            tex.append(f'WallTexture {nm}, {pc["w"]}, {pc["h"]}\n{{\n\tPatch "{pc["src"]}", {-pc["sx"]}, {-pc["sy"]}\n}}\n')
    over = []
    if spec["drawing"]:
        for k, t in enumerate(thirds(spec["drawing"]()), 1):
            out[f"patches/AJGO{k}.png"] = t.png()
        over.append("AJGO")
    if old:
        for k, t in enumerate(thirds(aged(spec)), 1):
            out[f"patches/AJGU{k}.png"] = t.png()
        over.append("AJGU")
    for k in range(1, 4):
        body = []
        for pc in spec["pieces"]:
            x = pc["dx"] - 128 * (k - 1)
            if x >= 128 or x + (pc["h"] if pc.get("rot") else pc["w"]) <= 0:
                continue
            opts = []
            if pc.get("flipx"):
                opts.append("\t\tFlipX\n")
            if pc.get("rot"):
                opts.append("\t\tRotate 90\n")
            bl = pc.get("blend") or (spec["dull"] if old else None)
            if bl:
                opts.append(f"\t\tBlend {bl[0]}, {bl[1]}, {bl[2]}, {bl[3]}\n")
            body.append(f'\tPatch "{cut[(pc["src"], pc["sx"], pc["sy"], pc["w"], pc["h"])]}", {x}, {pc["dy"]}\n'
                        + (f"\t{{\n{''.join(opts)}\t}}\n" if opts else ""))
        for o in over:
            body.append(f'\tPatch "{o}{k}", 0, 0\n\t{{\n\t\tStyle Overlay\n\t}}\n')
        tex.append(f"WallTexture AJGL{k}, 128, 128\n{{\n{''.join(body)}}}\n")
    return "".join(tex)
