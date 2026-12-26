"""PARTS, the parts lab (PLAN.md, "MAP27's parts in the maps 11 to 20"): five parts of MAP27's eve, each taken out of
the eve whole as it is dressed, set off a plain Institute corridor. Built by tools/classic.py (levels(): PARTS) into
build/ajar-classic.pk3 only, from the player's own doom2.wad, as MAP27 is: nothing of id's is in this file, only indices
of Refueling Base (the IWAD's MAP10), offsets and the names of textures. MAP=PARTS ./run.sh; its tests
src/zscript/partstest.zs (MAP=PARTS MODE=n tools/smoke.sh).

The tool: part(wadf, xl, name, dx, dy, number) is one part of the eve as a classic Piece, MAP10's (x, y) at (x + dx,
y + dy). The eve's house is made once by MAP27's own code (map_vacant.house(eve=True): id's map, the eve's rules, the
hinge doorways, its look27 look, eve27's dressing and memorable rows, the cuts and seams), so that a part is dressed
exactly as on the eve; then a copy is trimmed to the part's sectors (classic.Piece.trim: its other mouths walls, laid on
as the room's wall), MAP27's own puzzle taken off what is kept (the hinge doorway's portals, frame, notes and ids, the
gate's row and the burst wall, every line id, line special, thing id and sector tag; listed in the build's notes),
moved by multiples of 64 (the flats stay on the grid; a wall shows as it did, its offsets go with it), and its mouth a
seam into the caller's own map (Piece.seam: an edge of the own map between the same two points). An early map calls

    import map_parts
    gallery = map_parts.part(wadf, xl, "GALLERY", 512, 384, number=4)    # MAP10's gallery and canteen, + (512, 384)
    ... its own map with an edge from (992, 256) to (1120, 256) (the mouth's b to a: map_parts.mouth("GALLERY", 512, 384))
    return [gallery, ...], own                                            # classic.textmap sews the seam

The lab: one plain corridor of the Institute (MAP11's corridor, look 3: wall CO, floor FC, ceiling KC, 256 high),
the player at its west end facing east; five doorways with a plate over each (the words of WORDS), each through a
16 deep opening (MAP11's) and a neck of ours to the part's mouth: the cistern, the trials hall (south), the gallery,
the store north, the waiting hall at the corridor's east end. A find in four of the parts at id's hiding places
(FINDS). No monsters, no doors to carry, no frames, no keys, no way out.

The early maps (WINGS, level13): MAP13 in the classic package is the plain MAP13 with a doorway in the optics hall's
east wall, a corridor of ours and the trials hall (tools/classic.py levels(): MAP13; src/zscript/map13test.zs MODE 4).
MAP11 (level11) is the plain MAP11 with a doorway in the lobby's east wall, a corridor of ours and the waiting hall with
the museum's way, the level begun in the hall (levels(): MAP11; src/zscript/map11wing.zs MODE 12).
MAP14 (level14) is the plain MAP14 with a squeeze in the canteen's west wall, a corridor of ours and the fitters' store
(STORE) south of the canteen: the FLIP door met there first, a lever in closet 12 that opens a cage behind bay 7, key 3
in it, the safe room's door locked 2 and 3 (levels(): MAP14; its proofs CLASSIC_PUZZLES; src/zscript/map14store.zs).

id's other mouths of a part (where MAP27 has more of the house) show a way that is shut: MOUTHS, part()'s _shut, the
pictures tools/gfx_parts.py.
"""
import copy
import math

import ajarmap
import gfx_institute
from udmf import Map, rect

LOOK = 3                         # the Institute's look the eve wears (look27.LOOK)


def T(part):
    return f"AJI{part}{LOOK}"


# === the parts of the eve (MAP10's sector numbers) ===================================================================
# mouth: the line the way in is sewn to, and its ends as trim() leaves it (its first vertex, its second; MAP10's own
# coordinates), the kept sector in front. solid: kept sectors nobody walks into (filled posts, the block's top).
PARTS = {
    # the waiting hall (the octagon 158, its lit squares 157 and 163, doorway 3's 160, 162, 161, the steps 164, 165 and
    # door 166) and the museum's way behind it (the hall 58, the lobby 60 and its closet 61, room 70 and its closet 71
    # behind door 72), one piece; in by doorway 3 from the west (161's west wall, id's line 698 to 145)
    "WAITING": dict(secs=(158, 157, 163, 160, 161, 162, 164, 165, 166, 58, 60, 61, 70, 71, 72),
                    mouth=(698, (-1280, -1184), (-1280, -1056)), solid=()),
    # the trials hall 62, its light 73, its north rooms 84, booths A and B (88, 86; their doors 89, 87), the steps 90 to
    # 92, door 94 and closet 93; in by the hall's north-west corridor from the north (id's line 200 to vestibule 63)
    "TRIALS": dict(secs=(62, 73, 84, 86, 87, 88, 89, 90, 91, 92, 93, 94),
                   mouth=(200, (480, -192), (608, -192)), solid=()),
    # the store 0, every bay of it, the alcove 31, the closets 5, 12, 34, 49 and their doors 6, 15, 37, 52 (the fitters'
    # shop as the eve has it: eve27.STORE); in by doorway 1's store side from the south (id's line 212 to vestibule 43)
    "STORE": dict(secs=(0, 1, 2, 3, 4, 7, 8, 9, 10, 11, 13, 14, 16, 17, 18, 19, 20, 21, 22, 23, 31, 32, 33, 35, 36, 38,
                        39, 45, 50, 51, 53, 77, 82, 83, 5, 6, 12, 15, 34, 37, 49, 52),
                  mouth=(212, (608, 1472), (480, 1472)), solid=()),
    # the gallery (the yard 40, 41, 103 to 105, roofed on the eve; its posts 48, 102, 106 filled) and the canteen 24 with
    # the block 25, joined by the mouth 46; in at the gallery's south end (id's line 199, the yard's south wall on the eve)
    "GALLERY": dict(secs=(40, 41, 103, 104, 105, 48, 102, 106, 24, 25, 46),
                    mouth=(199, (608, -128), (480, -128)), solid=(48, 102, 106, 25)),
    # the cistern: the pump room's walk 119, the pool 127, 139 and its door 140, the nook 120 to 122; in from the south by
    # id's line 117 (to its sector 117, not kept)
    "CISTERN": dict(secs=(119, 127, 139, 140, 120, 121, 122),
                    mouth=(117, (-1408, 1168), (-1560, 1208)), solid=()),
    # the study (the console room 55, its light 54, the dais 56, the steps 57, the console's block 100, the alcove 101 over
    # the steps' north end); in by door 69's arch from the east (id's line 516 to 68, not kept). The eve of the parts has
    # not the finds in it (eve27.GATE False): G10's furniture alone
    "STUDY": dict(secs=(54, 55, 56, 57, 100, 101),
                  mouth=(516, (256, -576), (256, -704)), solid=(101,)),
}
ORDER = ("CISTERN", "TRIALS", "GALLERY", "STORE", "WAITING")     # west to east along the corridor
WORDS = {"WAITING": "WAITING HALL", "TRIALS": "TRIALS HALL", "STORE": "FITTERS", "GALLERY": "GALLERY", "CISTERN": "CISTERN"}

# MAP27's own on the eve, taken off a part (map_vacant, map_hinge): doorway 3's two faces (frame 701, far 700: portals,
# the frame's AJFRAME scale), the gate's row (id's 409, split in four: three seams with the row's USE) and the burst wall
# (id's 827, split in three: its middle a seam into the pocket), each made one plain wall again
DOORWAY3 = (701, 700)
PLAIN_WALLS = {"row": ((1984, 320), (1984, -128)), "burst wall": ((1984, -256), (1984, -672))}

# === the lab's layout: each part's offset (multiples of 64), the corridor =============================================
AT = {"CISTERN": (1600, -896), "TRIALS": (-384, -768), "GALLERY": (512, 384), "STORE": (1024, -704),
      "WAITING": (4288, 1216)}
CORRIDOR = (-128, 32, 2992, 160)          # x1, y1, x2, y2: floor 0, ceiling 256
TOP = 256
NECK_CEIL = 128
OPEN = 16                                 # the opening's depth (ajarmap.opening, MAP11's)
START = (-64, 96, 0)
# the cistern's neck rises to id's 117 (floor 40, ceiling 128) in three steps (16, 32, 40) from the corridor's floor
CISTERN_STEPS = (16, 32, 40)
CISTERN_STEP = 32                          # each step's depth but the last (to the mouth's slant)

# id's hiding places: (part, MAP10's x, y, the sector it is to stand in, Doom's thing, what id has there)
MEDIKIT, SHELLS = 2012, 2008               # (a medikit; 2008 is Doom's 4 shells, 2049 a box of shells)
BOX_OF_SHELLS = 2049
FINDS = (
    ("CISTERN", -1824, 1248, (120, 121, 122), MEDIKIT, "id's megasphere (thing 507)"),
    ("TRIALS", 1440, 352, (93,), BOX_OF_SHELLS, "id's blue keycard (thing 50)"),
    ("WAITING", 1680, -1024, (71,), MEDIKIT, "id's berserk (2023), with a box of rockets, a cell and armour bonuses"),
    ("GALLERY", -160, 1888, (24,), BOX_OF_SHELLS, "id's 4 shells (thing 101; the block's top: a chaingun, 4 stimpacks)"),
)


# id's other mouths (where MAP27 has more of the house beyond: trim() walls them up), shown shut (PLAN.md, "MAP11: the
# waiting hall and the museum's way, as built"): each a picture of its own laid where the wall was, the room's wall
# carried over it (tools/gfx_parts.py draws them, in the plain package: no wad there, so the table is written out and
# part() asserts it against what it finds). w: the opening's width; wall: the room's wall (look27's laying); shift:
# where in its 64 the wall stands at the line's start (_lay's offset); room: the room's height there; head: id's
# opening's head over the room's floor (the lower ceiling of its two sides on the eve); shut: the height the doors or
# the shutter are drawn to (doors: the leaf's 96 at most; a shutter: the head, 8 under the room's ceiling at most).
# kind: shut double doors of the Institute for 112 to 128, a steel roller shutter, down, for wider ones.
MOUTHS = {
    ("WAITING", 60): dict(w=128, wall="CA", shift=32, room=144, head=120),     # the octagon's north (to id's 159)
    ("WAITING", 546): dict(w=112, wall="CA", shift=40, room=144, head=128),    # its west, to the pump room
    ("WAITING", 749): dict(w=128, wall="CA", shift=32, room=144, head=96),     # its south
    ("WAITING", 594): dict(w=192, wall="LB", shift=0, room=128, head=128),     # the museum's lobby's west, to the lift
    ("WAITING", 521): dict(w=240, wall="EX", shift=41, room=256, head=168),    # the cross hall's slanting mouth
    ("GALLERY", 187): dict(w=256, wall="EX", shift=0, room=256, head=168),     # the gallery's west, to the round hall
    ("GALLERY", 213): dict(w=128, wall="EX", shift=32, room=256, head=120),    # its north end, doorway 1's yard side
    ("GALLERY", 818): dict(w=192, wall="CA", shift=0, room=240, head=72),      # the canteen's west
    ("STUDY", 946): dict(w=184, wall="LA", shift=8, room=256, head=128),       # the study's south, to the lift 59
    ("STORE", 280): dict(w=128, wall="AR", shift=0, room=72, head=68),         # alcove 31's east
    ("STORE", 374): dict(w=128, wall="AR", shift=0, room=72, head=68),         # bay 33's east
}
for (_n, _l), _s in MOUTHS.items():
    _s["kind"] = "doors" if 112 <= _s["w"] <= 128 else "shutter"
    _s["shut"] = min(_s["head"], ajarmap.DOOR_H) if _s["kind"] == "doors" else min(_s["head"], _s["room"] - 8)
    _s["name"] = f"AJPM{_n[0]}{_l}"
    assert len(_s["name"]) <= 8, _s
assert len({s["name"] for s in MOUTHS.values()}) == len(MOUTHS)


def mouth(name, dx, dy):
    """The part's mouth as the own map draws its edge: (from, to), the trimmed wall's second end to its first, moved."""
    _, a, b = PARTS[name]["mouth"]
    return (b[0] + dx, b[1] + dy), (a[0] + dx, a[1] + dy)


# === the signs (gfx.py draws them as MAP11's names over ways: gfx_institute.sign) ======================================
def _shift(a, b, out):
    lo, hi = sorted((a[0], b[0]) if out[0] == 0 else (a[1], b[1]))
    return lo % 64 if out in ((0, 1), (-1, 0)) else -hi % 64


def doorways():
    """Each part's doorway in the corridor's wall: (name, a, b, out), a-b its opening's mouth on the corridor side."""
    x1, y1, x2, y2 = CORRIDOR
    out = []
    for name in ORDER:
        dx, dy = AT[name]
        (p, q) = mouth(name, dx, dy)
        if name == "WAITING":
            assert p[0] == q[0] == x2 + OPEN and {p[1], q[1]} == {y1, y2}, ("the waiting hall's mouth", p, q)
            out.append((name, (x2, y1), (x2, y2), (1, 0)))
        elif name == "TRIALS":
            lo, hi = sorted((p[0], q[0]))
            out.append((name, (lo, y1), (hi, y1), (0, -1)))
        else:
            lo, hi = sorted((p[0], q[0]))
            out.append((name, (lo, y2), (hi, y2), (0, 1)))
    return out


SIGNS = {}                  # (look, wall, words, shift, width, the opening's height) -> texture: gfx.py draws them
for _n, _a, _b, _o in doorways():
    _w = abs(_a[0] - _b[0]) + abs(_a[1] - _b[1])
    assert len(WORDS[_n]) * 6 + 5 <= _w, (_n, _w)
    SIGNS.setdefault((LOOK, "CO", WORDS[_n], _shift(_a, _b, _o), _w, ajarmap.DOOR_H), f"AJIQ{LOOK}{len(SIGNS):02d}")


def sign_of(name, a, b, out, wall="CO"):
    w = abs(a[0] - b[0]) + abs(a[1] - b[1])
    return SIGNS[(LOOK, wall, WORDS[name], _shift(a, b, out), w, ajarmap.DOOR_H)]


# === the parts in the early maps (the classic package only; PLAN.md, "MAP27's parts in the maps 11 to 20: the placement")
# A map that takes a part is built twice: tools/build.py makes the plain level as ever (ajar.pk3: no doorway, no wing),
# and tools/classic.py makes it again from the same generator, imported afresh (plain_level), with a doorway in one of
# its walls, a corridor of ours and the part (ajar-classic.pk3, loaded after ajar.pk3, overrides it). WINGS: per map,
# the part, its offset, the doorway (its mouth a-b in the map's wall, `out` into the corridor), the wall it is in (the
# look's part: the sign over it is drawn on that wall) and the piece's number. The signs are this file's SIGNS (AJIQ...),
# after the lab's, so that no other picture is renumbered.
WINGS = {
    # MAP13 "Sight Unseen": the trials hall, east of the optics hall (PLAN.md, "MAP13: the trials hall, as built")
    "MAP13": dict(part="TRIALS", at=(960, 384), door=((768, 384), (768, 480)), out=(1, 0), wall="LA", number=1),
    # MAP11 "By Appointment": the waiting hall and the museum's way, east of the lobby (PLAN.md, "MAP11: the waiting
    # hall and the museum's way, as built"). Its sign is named by the map's number (AJIQ311), not by its place in
    # this table, so that wings added by tasks merged in another order number nothing differently; later wings do
    # the same (AJIQ317, AJIQ320).
    "MAP11": dict(part="WAITING", at=(2688, 1600), door=((1024, 416), (1024, 544)), out=(1, 0), wall="LB", number=1,
                  sign=f"AJIQ{LOOK}11"),
    # MAP17 "Made to Order": the gallery and the canteen, north of the dispatch wing (PLAN.md, "MAP17: the gallery and
    # the canteen, as built"). Its sign's key (the wall CO, 32 into its 64, 128 wide) is the lab's GALLERY sign's, so
    # SIGNS gives it the lab's picture (the same picture) and AJIQ317 is not drawn
    "MAP17": dict(part="GALLERY", at=(1344, 1152), door=((1824, 960), (1952, 960)), out=(0, 1), wall="CO", number=1,
                  sign=f"AJIQ{LOOK}17"),
}
for _w in WINGS.values():
    _a, _b = _w["door"]
    _n = abs(_a[0] - _b[0]) + abs(_a[1] - _b[1])
    assert len(WORDS[_w["part"]]) * 6 + 5 <= _n, (_w, _n)
    SIGNS.setdefault((LOOK, _w["wall"], WORDS[_w["part"]], _shift(_a, _b, _w["out"]), _n, ajarmap.DOOR_H),
                     _w.get("sign") or f"AJIQ{LOOK}{len(SIGNS):02d}")
assert len(set(SIGNS.values())) == len(SIGNS), SIGNS


# === the eve, made once ============================================================================================
_EVE = []
NOTES = []                  # for the build's summary (classic.build prints a piece's notes)


def eve(wadf, xl):
    """MAP27's eve's house, as map_vacant.house(eve=True) makes it for MAP27, made once. The module state that house()
    fills for MAP27's summary and checks (map_vacant, look27, eve27) is put back as it was, so that a MAP27 built before
    this in the same run says and checks what it did; and is empty while house() runs, as for MAP27."""
    if _EVE:
        return _EVE[0]
    import eve27
    import look27
    import map_vacant
    state = [(map_vacant, ("HALL_LOOK", "SEAM_NODE", "PARTS", "EVE_NOTES")), (look27, ("NOTES",)),
             (eve27, ("NOTES", "BODIES", "RUNS", "BENCHLESS", "BACKS"))]
    saved = []
    for mod, names in state:
        for n in names:
            obj = getattr(mod, n)
            saved.append((obj, copy.deepcopy(obj)))
            obj.clear()
    try:
        eve27.GATE = False              # (MAP27's frame S and the finds before it are not the earlier maps')
        p = map_vacant.house(wadf, xl, True, gate=False)
    finally:
        eve27.GATE = True
        for obj, was in saved:
            obj.clear()
            if isinstance(obj, dict):
                obj.update(was)
            else:
                obj.extend(was)
    _EVE.append(p)
    return p


# === a part ==========================================================================================================
def _height(tex):
    import look27
    return look27.HEIGHT.get(tex[3:5], 256) if tex.startswith("AJI") else 128


def _lay(p, i):
    """A one-sided wall laid as look27 lays the eve's (its texture by where it is along its own direction; hung from the
    ceiling so that its foot is on the floor)."""
    l = p.lines[i]
    a, b = p.verts[l["v1"]], p.verts[l["v2"]]
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    u = (a[0] * (b[0] - a[0]) + a[1] * (b[1] - a[1])) / n
    sd = p.sides[l["sidefront"]]
    S = p.sectors[sd["sector"]]
    h = _height(sd["texturemiddle"])
    for q in ("offsetx_mid", "offsety_mid", "offsetx_top", "offsety_top", "offsetx_bottom", "offsety_bottom",
              "scalex_mid", "scaley_mid"):
        sd.pop(q, None)
    ox = round(u % 64, 3)
    sd["offsetx"] = int(ox)
    if ox != int(ox):
        sd["offsetx_mid"] = round(ox - int(ox), 3)
    sd["offsety"] = (S["heightfloor"] + h - S["heightceiling"]) % h
    l.pop("dontpegbottom", None)


def _own_side(p, i):
    l = p.lines[i]
    if sum(1 for o in p.lines if o is not None and l["sidefront"] in (o.get("sidefront"), o.get("sideback"))) > 1:
        p.sides.append(dict(p.sides[l["sidefront"]]))
        l["sidefront"] = len(p.sides) - 1
    return p.sides[l["sidefront"]]


def _plain_wall(p, a, b, what, stripped):
    """The one-sided lines on a-b (MAP10's, a to b), pieces of one wall the eve split (the gate's row, the burst wall:
    seams with a USE), one plain wall of the room again: one line from a to b, the wall's texture, laid on."""
    A, B = (a[0] + p.dx, a[1] + p.dy), (b[0] + p.dx, b[1] + p.dy)
    d = (B[0] - A[0], B[1] - A[1])
    n2 = d[0] * d[0] + d[1] * d[1]

    def along(v):
        return ((v[0] - A[0]) * d[0] + (v[1] - A[1]) * d[1]) / n2

    def on(v):
        return abs((v[0] - A[0]) * d[1] - (v[1] - A[1]) * d[0]) < 1e-6 and -1e-9 <= along(v) <= 1 + 1e-9
    got = [i for i, l in enumerate(p.lines) if l is not None and on(p.verts[l["v1"]]) and on(p.verts[l["v2"]])]
    if not got:
        return
    got.sort(key=lambda i: along(p.verts[p.lines[i]["v1"]]))
    spans = [(along(p.verts[p.lines[i]["v1"]]), along(p.verts[p.lines[i]["v2"]])) for i in got]
    assert all("sideback" not in p.lines[i] for i in got), (what, got)
    assert abs(spans[0][0]) < 1e-9 and abs(spans[-1][1] - 1) < 1e-9 and all(
        abs(spans[k][1] - spans[k + 1][0]) < 1e-9 for k in range(len(spans) - 1)), (what, spans)
    first = got[0]
    tex = None
    for i in got:
        sd = p.sides[p.lines[i]["sidefront"]]
        tex = tex or sd.get("texturemiddle") or sd.get("texturetop")
        stripped += [f"line {i} {k} {v} ({what})" for k, v in p.lines[i].items()
                     if k in ("special", "id") or k.startswith("arg")]
        stripped += [f"line {i} a seam ({what})" for k in ("user_seam",) if p.lines[i].get(k)]
    l = p.lines[first]
    l["v2"] = p.lines[got[-1]]["v2"]
    for i in got[1:]:
        p.lines[i] = None
    for k in [k for k in l if k in ("special", "id", "twosided", "dontpegtop", "user_seam") or k.startswith("arg")
              or k in ("playeruse", "repeatspecial")]:
        del l[k]
    l["blocking"] = True
    sd = _own_side(p, first)
    for q in ("texturetop", "texturebottom"):
        sd.pop(q, None)
    sd["texturemiddle"] = tex
    _lay(p, first)
    p.seams = [i for i in p.seams if i not in got]
    NOTES.append(f"{p.part}: the {what} (lines {got}) one plain wall again, line {first}, {tex}")


def _strip(p, name):
    """MAP27's own off the part: what is taken, as text."""
    stripped = []
    # doorway 3: a plain open doorway, as wide and high as id's (its door sector open to id's height, 4 under 161's)
    for i in DOORWAY3:
        l = p.lines[i]
        if l is None:
            continue
        for k in [k for k in l if k == "special" or k == "id" or k.startswith("arg")]:
            stripped.append(f"line {i} {k} {l[k]} (doorway 3's {'frame' if i == DOORWAY3[0] else 'far'} face)")
            del l[k]
        for k in ("sidefront", "sideback"):
            if k in l:
                sd = p.sides[l[k]]
                for q in ("scalex_mid", "scaley_mid"):
                    sd.pop(q, None)
                S = p.sectors[sd["sector"]]
                if sd.get("texturetop", "").startswith("BIGDOOR"):
                    # id's leaf's foot over the open doorway: the room's wall (look27 keeps these two lines id's)
                    sd["texturetop"] = T("CA")
                    sd["offsety_top"] = 0
    for what, (a, b) in PLAIN_WALLS.items():
        _plain_wall(p, a, b, what, stripped)
    for i, l in enumerate(p.lines):
        if l is None:
            continue
        for k in [k for k in l if k in ("special", "id") or k.startswith("arg")]:
            stripped.append(f"line {i} {k} {l[k]}")
            del l[k]
        for k in [k for k in l if k in ("playeruse", "repeatspecial", "playercross", "monsteractivate", "user_seam")]:
            del l[k]
    import classic as C
    for i, t in enumerate(p.things):
        if t is None:
            continue
        if t["type"] in (C.NOTE_T, ajarmap.FRAME_T, ajarmap.DOOR_T) or t.get("id"):
            stripped.append(f"thing {i} type {t['type']}" + (f" id {t['id']}" if t.get("id") else ""))
            p.things[i] = None
    for i, s in enumerate(p.sectors):
        if s is None:
            continue
        for k in ("id", "moreids"):
            if k in s:
                stripped.append(f"sector {i} {k} {s[k]}")
                del s[k]
        s.pop("user_music", None)           # (MAP27's, by place: the lab's own plays)
        s["user_piece"] = p.number
    p.seams = [i for i in p.seams if p.lines[i] is not None]
    assert not p.seams, (name, p.seams)
    used = {l[k] for l in p.lines if l is not None for k in ("v1", "v2")}
    p.verts = [v if i in used else None for i, v in enumerate(p.verts)]     # (the split walls' joints)
    return stripped


def _move(p, dx, dy):
    ddx, ddy = dx - p.dx, dy - p.dy
    assert ddx % 64 == 0 and ddy % 64 == 0, ("a part moves by 64s (its flats stay on the grid)", dx, dy)
    p.verts = [None if v is None else (v[0] + ddx, v[1] + ddy) for v in p.verts]
    for t in p.things:
        if t is not None:
            t["x"] += ddx
            t["y"] += ddy
    p.dx, p.dy = dx, dy


def walk(p):
    """Where the player walks in piece p: {sector: {sector}} (map_vacant.walk_graph's rule on the eve: a two-sided line
    not blocking, its opening 56 or more, a step up of 24 or less, a drop either way)."""
    import map_vacant as V
    g = {}
    for i, l in enumerate(p.lines):
        if l is None or "sideback" not in l or l.get("blocking"):
            continue
        a, b = p.side_sector(i, 0), p.side_sector(i, 1)
        if a == b:
            continue
        for u, v in ((a, b), (b, a)):
            fu, cu = p.sectors[u]["heightfloor"], p.sectors[u]["heightceiling"]
            fv, cv = p.sectors[v]["heightfloor"], p.sectors[v]["heightceiling"]
            if cv - fv < V.OPENING or cu - fu < V.OPENING or fv - fu > V.STEP or min(cu, cv) - max(fu, fv) < V.OPENING:
                continue
            g.setdefault(u, set()).add(v)
    return g


def _shut(p, name, house):
    """Each closed mouth of part `name` (p.closed) shows a way that is shut: its picture (MOUTHS, gfx_parts.py) laid
    where the room's wall was, from the line's start, its foot on the floor as the wall's. Asserts that the table is
    what the part has: the mouths, their widths, walls, the wall's place in its 64, the room's height and id's
    opening's head (from the eve's house, before the trim: the line's other side)."""
    want = {k for k in MOUTHS if k[0] == name}
    got = set()
    for i, va, vb, s, tex in p.closed:
        spec = MOUTHS.get((name, i))
        assert spec, (name, "a closed mouth with no picture in MOUTHS", i, va, vb)
        got.add((name, i))
        sd = _own_side(p, i)
        S = p.sectors[s]
        hl = house.lines[i]
        sides = [house.side_sector(i, k) for k in (0, 1) if ("sidefront", "sideback")[k] in hl]
        others = [o for o in sides if o != s]
        assert len(others) == 1, (name, i, "id's mouth has no room beyond it", sides)
        O = house.sectors[others[0]]
        head = min(S["heightceiling"], O["heightceiling"]) - S["heightfloor"]
        have = dict(w=round(math.dist(va, vb)), wall=tex[3:5], shift=int(sd.get("offsetx", 0)),
                    room=S["heightceiling"] - S["heightfloor"], head=head)
        assert tex == T(have["wall"]) and all(spec[k] == v for k, v in have.items()), (name, i, spec, have)
        sd["texturemiddle"] = spec["name"]
        sd["offsetx"] = 0                    # (the picture's wall begins `shift` into its 64; a fraction stays on)
        NOTES.append(f"{name}: id's mouth {i} ({spec['w']} wide, its head {head} over the floor) shut: "
                     f"{'double doors' if spec['kind'] == 'doors' else 'a roller shutter'} {spec['shut']} high, "
                     f"{spec['name']}")
    assert got == want, (name, "MOUTHS lists mouths the part has not closed", sorted(want - got))


def part(wadf, xl, name, dx, dy, number):
    """Part `name` (PARTS) of MAP27's eve as a classic Piece, MAP10's (x, y) at (x + dx, y + dy) (multiples of 64), its
    piece number `number` (user_piece); its mouth a seam (its own map must have the edge mouth(name, dx, dy)). Asserts
    the kept sectors, that nothing of MAP27's own is left, and that every kept sector but PARTS[name]["solid"] is
    reached on foot from the mouth."""
    import map_vacant as V
    spec = PARTS[name]
    p = copy.deepcopy(eve(wadf, xl))
    p.number, p.part, p.notes = number, name, []
    keep = p.trim(sectors=spec["secs"])
    got = {i for i, s in enumerate(p.sectors) if s is not None}
    assert got == set(spec["secs"]) == keep, (name, sorted(got ^ set(spec["secs"])))
    # the walls trim() made: laid on as the room's wall (MAP27's other mouths, closed)
    line, a, b = spec["mouth"]
    closed = []
    for i in p.walled:
        _lay(p, i)
        l = p.lines[i]
        if i != line:
            va, vb = p.verts[l["v1"]], p.verts[l["v2"]]
            closed.append((i, (va[0] - p.dx, va[1] - p.dy), (vb[0] - p.dx, vb[1] - p.dy),
                           p.side_sector(i, 0), p.sides[l["sidefront"]]["texturemiddle"]))
    p.closed = closed
    _shut(p, name, eve(wadf, xl))
    stripped = _strip(p, name)
    p.stripped = stripped
    # nothing of MAP27's left: no line special or id, no thing id, no sector tag; no frame, door or note
    import classic as C
    for i, l in enumerate(p.lines):
        assert l is None or not any(k in l for k in ("special", "id", "arg0")), (name, "line", i, l)
    for t in p.things:
        assert t is None or (not t.get("id") and t["type"] not in (C.NOTE_T, ajarmap.FRAME_T, ajarmap.DOOR_T)
                             and t["type"] not in C.MONSTER_TYPES and t["type"] != 1), (name, t)
    for s in p.sectors:
        assert s is None or not s.get("id"), (name, s)
    # every kept sector on foot from the mouth's
    front = p.side_sector(line, 0)
    g = walk(p)
    reached = V.reach(g, front)
    want = set(spec["secs"]) - set(spec["solid"])
    assert reached == want, (name, "not reached on foot from the mouth", sorted(want - reached), sorted(reached - want))
    _move(p, dx, dy)
    (A, B) = mouth(name, dx, dy)
    p.seam(line, B, A)
    # no sidedef that no line uses (GZDoom loses its way in a UDMF map with one: classic.Piece._sew_recess); the eve's
    # own and the walls made plain again leave some
    used = {l[k] for l in p.lines if l is not None for k in ("sidefront", "sideback") if k in l}
    unused = [i for i, sd in enumerate(p.sides) if sd is not None and i not in used]
    p.sides = [sd if i in used else None for i, sd in enumerate(p.sides)]
    if unused:
        p.notes.append(f"{name}: {len(unused)} sidedefs no line uses taken out")
    p.notes.append(f"{name}: MAP27's eve's sectors {list(spec['secs'])} at + ({dx}, {dy}); from the mouth (line {line}, "
                   f"sector {front}) on foot {len(reached)} sectors" + (f", not walked into {list(spec['solid'])} "
                   "(filled to the roof, a block's top)" if spec["solid"] else "")
                   + f"; mouths closed: {[(i, va, vb, s) for i, va, vb, s, _ in closed] or 'none'}; MAP27's own taken "
                   f"off: {'; '.join(stripped) or 'nothing'}")
    return p


# === the lab =======================================================================================================
def own_map():
    m = Map()
    m.align |= gfx_institute.ALIGNED
    look = dict(wall=T("CO"), ftex=T("FC"), ctex=T("KC"))
    x1, y1, x2, y2 = CORRIDOR
    m.sector(rect(x1, y1, x2, y2), floor=0, ceil=TOP, light=180, **look)
    for name, a, b, out in doorways():
        ajarmap.opening(m, a, b, out, 0)
        c, d = (a[0] + out[0] * OPEN, a[1] + out[1] * OPEN), (b[0] + out[0] * OPEN, b[1] + out[1] * OPEN)
        m.line(a, b, upper=sign_of(name, a, b, out), lower=T("CO"), dontpegtop=True, dontpegbottom=True, exact=True)
        dx, dy = AT[name]
        p, q = mouth(name, dx, dy)
        if name == "WAITING":
            assert {c, d} == {p, q}
            continue
        m.line(c, d, upper=T("CO"), lower=T("CO"), dontpegtop=True, dontpegbottom=True)
        lo, hi = sorted((c[0], d[0]))
        if name == "CISTERN":
            # up to id's 117 in three steps; the last to the mouth's slant
            y = c[1]
            for k, f in enumerate(CISTERN_STEPS):
                if k < len(CISTERN_STEPS) - 1:
                    m.sector(rect(lo, y, hi, y + CISTERN_STEP), floor=f, ceil=NECK_CEIL, light=170, **look)
                    y += CISTERN_STEP
                else:
                    west, east = (p, q) if p[0] < q[0] else (q, p)
                    assert (west[0], east[0]) == (lo, hi) and min(west[1], east[1]) > y, ("the cistern's neck", p, q, y)
                    m.sector([(lo, y), west, east, (hi, y)], floor=f, ceil=NECK_CEIL, light=170, **look)
        else:
            far = p[1]
            assert p[1] == q[1] and (min(p[0], q[0]), max(p[0], q[0])) == (lo, hi), (name, p, q, c, d)
            m.sector(rect(lo, min(c[1], far), hi, max(c[1], far)), floor=0, ceil=NECK_CEIL, light=170, **look)
    m.thing(START[0], START[1], 1, angle=START[2])
    return m


def _segs(lines, verts):
    return [(verts[l["v1"]], verts[l["v2"]]) for l in lines]


def _cross(a, b, c, d):
    """Segments a-b and c-d cross or overlap other than at a shared end."""
    def orient(p, q, r):
        v = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        return 0 if abs(v) < 1e-6 else (1 if v > 0 else -1)
    o1, o2, o3, o4 = orient(a, b, c), orient(a, b, d), orient(c, d, a), orient(c, d, b)
    if o1 * o2 < 0 and o3 * o4 < 0:
        return True
    if o1 == o2 == 0:                       # collinear: an overlap longer than a point
        ax = 0 if abs(b[0] - a[0]) > abs(b[1] - a[1]) else 1
        lo1, hi1 = sorted((a[ax], b[ax]))
        lo2, hi2 = sorted((c[ax], d[ax]))
        return min(hi1, hi2) - max(lo1, lo2) > 1e-6
    return False


def apart(pieces, m):
    """Nothing overlaps: no line of one piece (or of the own map) crosses or lies along a line of another, but each
    seam (the piece's line and the own map's edge between the same two points); and no piece's vertex lies inside
    another's sector, nor the own map's inside a piece's."""
    verts, lines, _, _, _ = m.parts()
    own = _segs(lines, verts)
    seams = set()
    for p in pieces:
        for i in p.seams:
            l = p.lines[i]
            seams.add(frozenset((p.verts[l["v1"]], p.verts[l["v2"]])))
    groups = [[(p.verts[l["v1"]], p.verts[l["v2"]]) for l in p.lines if l is not None] for p in pieces] + [own]
    names = [p.part for p in pieces] + ["own"]
    boxes = []
    for g in groups:
        xs = [v[0] for s in g for v in s]
        ys = [v[1] for s in g for v in s]
        boxes.append((min(xs), min(ys), max(xs), max(ys)))
    crossings = 0
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            bi, bj = boxes[i], boxes[j]
            box = (max(bi[0], bj[0]), max(bi[1], bj[1]), min(bi[2], bj[2]), min(bi[3], bj[3]))
            if box[0] > box[2] or box[1] > box[3]:
                continue

            def near(s):
                return not (max(s[0][0], s[1][0]) < box[0] or min(s[0][0], s[1][0]) > box[2]
                            or max(s[0][1], s[1][1]) < box[1] or min(s[0][1], s[1][1]) > box[3])
            gi = [s for s in groups[i] if near(s)]
            gj = [s for s in groups[j] if near(s)]
            for s in gi:
                for t in gj:
                    if frozenset(s) in seams and frozenset(t) == frozenset(s):
                        continue
                    if _cross(s[0], s[1], t[0], t[1]):
                        raise ValueError(f"PARTS: {names[i]}'s line {s} meets {names[j]}'s {t}")
                    crossings += 1
    inside = 0
    for i, p in enumerate(pieces):
        others = [q for q in pieces if q is not p]
        for v in {v for s in groups[i] for v in s}:
            for q in others:
                if q.sector_at(v) is not None:
                    raise ValueError(f"PARTS: {p.part}'s vertex {v} is inside {q.part}'s sector {q.sector_at(v)}")
            inside += 1
    on_seam = {v for s in seams for v in s}
    for v in {v for s in own for v in s} - on_seam:
        for q in pieces:
            if q.sector_at(v) is not None:
                raise ValueError(f"PARTS: the own map's vertex {v} is inside {q.part}'s sector {q.sector_at(v)}")
    NOTES.append(f"PARTS apart: {crossings} pairs of near lines met nowhere but at the {len(seams)} seams; no vertex "
                 f"inside another's sector")


def level(wadf, xl):
    NOTES.clear()
    pieces = [part(wadf, xl, name, *AT[name], number=k + 1) for k, name in enumerate(ORDER)]
    by = {p.part: p for p in pieces}
    for name, x, y, secs, kind, idhas in FINDS:
        p = by[name]
        s = p.sector_at((x + p.dx, y + p.dy))
        assert s in secs, (name, x, y, s, secs)
        p.add_thing(kind, x, y)
        NOTES.append(f"find: {name} at MAP10's ({x}, {y}) (sector {s}; lab ({x + p.dx}, {y + p.dy})): Doom's {kind}; "
                     f"id has there {idhas}")
    m = own_map()
    apart(pieces, m)
    for p in pieces:
        NOTES.append(f"{p.part}: closed mouths (shut: MOUTHS' pictures on the room's wall, tools/gfx_parts.py): "
                     + ("; ".join(f"line {i} {a}-{b} of sector {s}, {MOUTHS[(p.part, i)]['name']} on {tex}"
                                  for i, a, b, s, tex in p.closed) or "none"))
    pieces[-1].notes += NOTES               # (classic.build prints each piece's notes)
    return pieces, m


# === an early map with its part (the classic package only; WINGS above) ==============================================
def plain_level(names):
    """The early map's generator (the last module of `names`), imported afresh together with the modules before it,
    in tools/build.py's order: what they number among themselves is then numbered as in the plain package (MAP11's
    SIGNS and FACES: MAP12's and MAP13's pictures over ways take the numbers after MAP11's). Whatever this process had
    imported of them before (MAP25 brings in MAP11 and MAP21, and MAP21 adds to SIGNS) is put back afterwards."""
    import importlib
    import sys
    saved = {n: sys.modules.pop(n) for n in names if n in sys.modules}
    try:
        mods = [importlib.import_module(n) for n in names]
    finally:
        for n in names:
            sys.modules.pop(n, None)
        sys.modules.update(saved)
    return mods[-1]


def _root():
    import os
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def same_as_plain(name, m):
    """The level `name` in the plain package made just before (./build.sh: tools/build.py writes AJAR_OUT or
    build/ajar.pk3, then tools/classic.py runs) is m's TEXTMAP byte for byte: the level the wing is added to is the
    plain one. Stops the build when they differ; a note, also when there is no plain package to compare with."""
    import hashlib
    import os
    import struct
    import zipfile
    path = os.path.join(_root(), os.environ.get("AJAR_OUT") or os.path.join("build", "ajar.pk3"))
    mine = m.textmap(name).encode()
    sha = hashlib.sha1(mine).hexdigest()[:12]
    if not os.path.exists(path):
        return f"{name}: the plain level ({len(mine)} bytes, sha1 {sha}) not compared: no plain package at {path}"
    with zipfile.ZipFile(path) as z:
        data = z.read(f"maps/{name}.wad")
    count, at = struct.unpack("<ii", data[4:12])
    lumps = {}
    for i in range(count):
        pos, size, n = struct.unpack("<ii8s", data[at + 16 * i:at + 16 * i + 16])
        lumps[n.rstrip(b"\0").decode()] = data[pos:pos + size]
    if lumps.get("TEXTMAP") != mine:
        raise SystemExit(f"{name}: the plain level made again for the classic package is not {path}'s maps/{name}.wad "
                         f"(sha1 {sha} here): the plain package is stale (./build.sh makes both), or the generator "
                         "numbers its pictures differently when imported here (plain_level)")
    return f"{name}: the plain level is {os.path.basename(path)}'s maps/{name}.wad byte for byte ({len(mine)} bytes, sha1 {sha})"


def proof_kept(name, puzzle):
    """The level's PUZZLE is the one its kept proof is keyed on (tools/build.py: build/proofs.json, tools/proofkeys.py:
    the SHA-1 of tools/solve.py and of the puzzle as the solver is given it). A note; stops the build when it is not."""
    import proofkeys
    kept = proofkeys.load()
    if not kept.get(name):
        return f"{name}: PUZZLE not compared with a kept proof (none in {proofkeys.KEPT})"
    lines, key = proofkeys.find(kept, name, proofkeys.solver(), puzzle)
    if lines is None:
        raise SystemExit(f"{name}: its PUZZLE is not the one its kept proof is keyed on (build/proofs.json)")
    return f"{name}: PUZZLE is the kept proof's ({key[:12]})"


def _inside(p, poly):
    """p strictly inside the polygon (on its edge: not)."""
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])) < 1e-9 and \
                min(a[0], b[0]) - 1e-9 <= p[0] <= max(a[0], b[0]) + 1e-9 and min(a[1], b[1]) - 1e-9 <= p[1] <= max(a[1], b[1]) + 1e-9:
            return False
    hit = False
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]):
            hit = not hit
    return hit


def wing_apart(m, old, pieces, door):
    """The wing (the own sectors from index `old` on, and the pieces) overlaps no sector of the early map (its first
    `old`): no point of a new sector's 8 grid inside one of the map's (the new ones are drawn on the 16 grid), no vertex
    of a piece inside a sector of the own map, no line of a piece across one of the own map's (apart()); and the wing
    meets the map at the doorway's line alone, so that every line of sight from the wing into the map passes the room
    the doorway is in. Returns a note."""
    polys = m.polys
    for k in range(old, len(polys)):
        xs = [v[0] for v in polys[k]]
        ys = [v[1] for v in polys[k]]
        for x in range(int(min(xs)) + 4, int(max(xs)), 8):
            for y in range(int(min(ys)) + 4, int(max(ys)), 8):
                if not _inside((x, y), polys[k]):
                    continue
                for j in range(old):
                    if _inside((x, y), polys[j]):
                        raise ValueError(f"the wing's sector {k} overlaps the map's sector {j} at ({x}, {y})")
    for p in pieces:
        for v in {v for v in p.verts if v is not None}:
            for j, poly in enumerate(polys):
                if _inside(v, poly):
                    raise ValueError(f"{p.part}'s vertex {v} is inside the own map's sector {j}")
    apart(pieces, m)
    verts, lines, sides, _, _ = m.parts()
    joins = []
    for ld in lines:
        if "sideback" not in ld:
            continue
        s1, s2 = sides[ld["sidefront"]]["sector"], sides[ld["sideback"]]["sector"]
        if (s1 < old) != (s2 < old):
            joins.append(frozenset((verts[ld["v1"]], verts[ld["v2"]])))
    (ax, ay), (bx, by) = door
    on = all(abs((bx - ax) * (v[1] - ay) - (by - ay) * (v[0] - ax)) < 1e-9
             and min(ax, bx) <= v[0] <= max(ax, bx) and min(ay, by) <= v[1] <= max(ay, by) for s in joins for v in s)
    length = sum(math.dist(*tuple(s)) for s in joins)
    assert joins and on and abs(length - math.dist(*door)) < 1e-6, ("the wing meets the map elsewhere than at its doorway", joins)
    return (f"the wing apart from the map: no sector of the map under the wing's {len(polys) - old} sectors or its "
            f"pieces; {NOTES[-1]}; the wing meets the map at the doorway {door[0]}-{door[1]} alone")


# --- the wings alive (2026-12-11): MAP11 and MAP13 ----------------------------------------------------------------------
# Vadim's play note (2026-12-11): the wings "look strange: completely empty, no monsters, items; all out of the normal
# player route ... Make them organic and natural parts of the maps." The session's design, one principle for both: one
# of the level's own doors, which leaned in the room the wing hangs off, leans deep inside the wing instead; the level's
# monsters live in the wing (residents, deaf but for MAP11's waiting hall, the level's start); taking that door springs
# an ambush there (cause 10 + its colour, added after the level's own ambushes); supplies lie along the way, so that
# tools/budget.py's ratios (Resident) are not below the plain level's; the doorway is open to monsters. The wing is
# joined to its room by an open doorway: one region of the PUZZLE ("hall" in both maps), so the door's `lean` and the
# PUZZLE do not change. No frame, key, line special or secret in a wing. All of it in the classic level only (level11,
# level13): the plain maps stay byte for byte. Residents, ambushers and supplies go into the level's own map, after
# everything of the plain level's: udmf.Map._skills thins them on skills 1 and 2 as it thins the level's own (by kind
# in the order placed; ambushers by their order among the level's), and the level's own thinning does not change
# (asserted). The places: LIVE11 (level11) and LIVE13 (level13), in the built map's coordinates.
ZOMBIE, SERGEANT, IMP, DEMON, CHAINGUNNER, REVENANT = 3004, 9, 3001, 3002, 65, 66
STIMPACK, ARMOUR_BONUS, SHOTGUN, BULLETS_BOX = 2011, 2015, 2001, 2048       # (MEDIKIT, SHELLS, BOX_OF_SHELLS above)
RADIUS = {3004: 20, 9: 20, 3001: 20, 65: 20, 3002: 30, 58: 30, 69: 24, 3005: 31, 66: 20}
KIND = {3004: "zombieman", 9: "sergeant", 3001: "imp", 65: "chaingunner", 3002: "demon", 58: "spectre", 69: "knight",
        3005: "cacodemon", 66: "revenant"}
TALL = 64                                 # what a monster needs over its floor (Doom's here are 56 high, a knight 64)
SOLID_DOOM = {30: 16, 31: 16, 32: 16, 33: 16, 35: 16, 36: 16, 37: 16, 2028: 16}     # Doom's solid decorations here
LEAN_CLEAR = 32                           # a leaning door's middle from any solid thing's edge


def _seg_dist(p, a, b):
    ax, ay = b[0] - a[0], b[1] - a[1]
    n = ax * ax + ay * ay
    t = 0 if not n else max(0.0, min(1.0, ((p[0] - a[0]) * ax + (p[1] - a[1]) * ay) / n))
    return math.dist(p, (a[0] + t * ax, a[1] + t * ay))


def solids(piece):
    """The piece's solid things: (x, y, radius). The eve's (AjarEve27Solid, 20302: its radius args[2], else 16) and
    Doom's solid decorations (room 70's four green columns)."""
    out = []
    for t in piece.things:
        if t is None:
            continue
        if t["type"] == 20302:
            out.append((t["x"], t["y"], t.get("arg2") or 16))
        elif t["type"] in SOLID_DOOM:
            out.append((t["x"], t["y"], SOLID_DOOM[t["type"]]))
    return out


def clear_spot(piece, x, y, r, what, solid, tall=TALL):
    """(x, y) stands in the piece with its radius r free: no wall, step, blocking or monster-blocking line and no
    solid thing within r, and `tall` over the floor. Returns the sector (the piece's own numbering, id's)."""
    s = piece.sector_at((x, y))
    assert s is not None, (what, "not in the wing", (x, y))
    S = piece.sectors[s]
    f = S["heightfloor"]
    assert S["heightceiling"] - f >= tall, (what, "no room over its floor", (x, y), s)
    for i, l in enumerate(piece.lines):
        if l is None:
            continue
        a, b = piece.verts[l["v1"]], piece.verts[l["v2"]]
        if _seg_dist((x, y), a, b) >= r:
            continue
        sides = [piece.side_sector(i, k) for k in (0, 1)]
        ok = None not in sides and not l.get("blocking") and not l.get("blockmonsters") and all(
            piece.sectors[o]["heightfloor"] == f and piece.sectors[o]["heightceiling"] - f >= tall for o in sides)
        assert ok, (what, "a wall or a step within its radius", (x, y), r, i, a, b)
    for sx, sy, sr in solid:
        assert math.dist((x, y), (sx, sy)) >= r + sr, (what, "in a solid thing", (x, y), (sx, sy, sr))
    return s


def lean_moved(m, piece, colour, old, new, sector, solid):
    """The level's door `colour` leans at `new` (x, y, angle) in the wing instead of `old`: exactly one such door
    thing, leaning (no frame), at `old` in the plain level; at `new` it stands in `sector` (id's), LEAN_CLEAR or more
    from every solid thing's edge, its 64 wide face clear of the walls. Returns the free way on either side of its face
    (to the first wall, step or solid thing, up to 256)."""
    ours = [t for t in m.things if t["type"] == ajarmap.DOOR_T and t["args"][1] == colour]
    at = [t for t in ours if (t["x"], t["y"], t["angle"]) == old and not t["args"][2]]
    assert len(ours) == 1 and len(at) == 1, ("the door that is to lean in the wing", colour, old, ours)
    x, y, ang = new
    s = clear_spot(piece, x, y, 20, f"door {colour}", [], tall=ajarmap.DOOR_H)
    assert s == sector, (f"door {colour} in sector", sector, s)
    for sx, sy, sr in solid:
        assert math.dist((x, y), (sx, sy)) - sr >= LEAN_CLEAR, (f"door {colour} near a solid thing", (sx, sy))
    # its face: 64 across the way it faces
    ux, uy = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
    free = []
    for side in (1, -1):
        w = 0
        while w < 256:
            px, py = x + side * ux * (32 + w + 4), y + side * uy * (32 + w + 4)
            q = piece.sector_at((px, py))
            if q is None or piece.sectors[q]["heightfloor"] != piece.sectors[s]["heightfloor"] or any(
                    math.dist((px, py), (sx, sy)) < sr for sx, sy, sr in solid) or any(
                    _seg_dist((px, py), piece.verts[l["v1"]], piece.verts[l["v2"]]) < 1 and (
                        "sideback" not in l or l.get("blocking")) for l in piece.lines if l is not None):
                break
            w += 4
        free.append(w)
    assert all(piece.sector_at((x + side * ux * 31, y + side * uy * 31)) == s for side in (1, -1)), \
        (f"door {colour}'s face in a wall", free)
    at[0].update(x=x, y=y, angle=ang)
    return free


def residents(m, piece, rows, solid, placed, what):
    """The wing's residents: rows of (kind, angle, deaf, [(x, y), ...]), each into the level's own map after all of its
    things (thinned by udmf.Map._skills as its own), deaf with UDMF's `ambush`; each clear (clear_spot) and clear of
    every monster placed before it in the wing (`placed`, which it joins: (x, y, r)). Returns [(sector, kind)]."""
    out = []
    for kind, angle, deaf, spots in rows:
        r = RADIUS[kind]
        for x, y in spots:
            s = clear_spot(piece, x, y, r, f"{what}: a {KIND[kind]}", solid)
            for px, py, pr in placed:
                assert math.dist((x, y), (px, py)) >= r + pr, (what, "two monsters in each other", (x, y), (px, py))
            placed.append((x, y, r))
            m.thing(x, y, kind, angle=angle, **({"ambush": True} if deaf else {}))
            out.append((s, kind))
    return out


def wing_ambush(m, piece, colour, waves, solid, placed, what):
    """The wing's ambush on the door `colour` first taken: waves of (kind, angle, after, [(x, y), ...]) by
    ajarmap.ambush, after the level's own ambushes (their order, and so their thinning, unchanged). Each spot clear
    (clear_spot) and clear of the others and of the residents (`placed`)."""
    spots = []
    for kind, angle, after, at in waves:
        r = RADIUS[kind]
        for x, y in at:
            clear_spot(piece, x, y, r, f"{what}: an ambusher ({KIND[kind]})", solid)
            for px, py, pr in placed + spots:
                assert math.dist((x, y), (px, py)) >= r + pr, (what, "an ambush spot in a monster", (x, y), (px, py))
            spots.append((x, y, r))
        ajarmap.ambush(m, 10 + colour, kind, *at, angle=angle, after=after)


def supplies(m, piece, rows, solid, what):
    """Pickups into the level's own map: rows of (Doom's thing, (x, y)), each in the piece, clear of walls and solid
    things by 16."""
    for kind, (x, y) in rows:
        clear_spot(piece, x, y, 16, f"{what}: a pickup {kind}", solid, tall=16)
        m.thing(x, y, kind)


def reckon(m, pieces):
    """tools/budget.py's reckoning of the joined level on Resident (3): the own map's things with udmf.Map._skills, and
    the pieces' things by their skill flags."""
    import budget
    things, skills = list(m.things), list(m._skills())
    for p in pieces:
        for t in p.things:
            if t is not None:
                things.append(t)
                skills.append(next((n for n in range(1, 6) if t.get(f"skill{n}")), 9))
    return budget.reckon(things, skills, 3)


def budget_kept(plain, joined, what):
    """The classic level's ammunition against its monsters, and its health against them, not below the plain level's
    (budget.py, Resident). Returns a note."""
    pa, ja = plain["dmg"] / plain["hp"], joined["dmg"] / joined["hp"]
    ph, jh = plain["heal"] / plain["hp"], joined["heal"] / joined["hp"]
    assert ja >= pa and jh >= ph, (what, "the budget", plain, joined)
    return (f"{what}'s budget (Resident): the plain level ammunition {plain['dmg']} against {plain['hp']} hp (x{pa:.3f}), "
            f"heal {plain['heal']} ({ph:.4f} a hp); with the wing alive {joined['dmg']} against {joined['hp']} "
            f"(x{ja:.3f}), heal {joined['heal']} ({jh:.4f})")


def skills_note(m, first, what):
    """The monsters and ambushers of the level's own map from index `first` on, by kind on skills 1, 2 and 3 up
    (udmf.Map._skills)."""
    sk = m._skills()[first:]
    out = []
    for level in (1, 2, 3):
        cnt = {}
        for t, s in zip(m.things[first:], sk):
            if s > level:
                continue
            kind = t["args"][1] if t["type"] == ajarmap.AMBUSH_T else t["type"]
            if kind in KIND:
                key = ("ambusher " if t["type"] == ajarmap.AMBUSH_T else "") + KIND[kind]
                cnt[key] = cnt.get(key, 0) + 1
        out.append(f"skill {level}{' and up' if level == 3 else ''}: "
                   + ", ".join(f"{v} {k}" for k, v in sorted(cnt.items())))
    return f"{what}: " + "; ".join(out)


def thinning_kept(m, plain_m, what):
    """The plain level's things are thinned on every skill as they are in the plain level."""
    n = len(plain_m.things)
    assert [t["type"] for t in m.things[:n]] == [t["type"] for t in plain_m.things], (what, "the level's own things")
    assert m._skills()[:n] == plain_m._skills(), (what, "the level's own thinning changed")
    assert getattr(plain_m, "ambushers", -1) <= getattr(m, "ambushers", -1), what


def alive(m, plain_m, piece, door, live, mouth, corridor, what):
    """A wing alive (`live`: LIVE11 or LIVE13): its door moved into it, the residents, the ambush, the supplies; the
    doorway open to monsters; the level's own thinning and the budget kept. `corridor`: the boxes of the corridor of
    ours (its things are the wing's). Returns notes."""
    plain = reckon(plain_m, [])
    first = len(m.things)
    solid = solids(piece)
    colour, old, new, sector = live["door"]
    free = lean_moved(m, piece, colour, old, new, sector, solid)
    placed = []
    lodged = residents(m, piece, live["residents"], solid, placed, what)
    near = [(x, y) for x, y, _ in placed if math.dist((x, y), mouth) < 300]
    assert not near, (what, "a resident within 300 of the wing's mouth", near)
    wing_ambush(m, piece, colour, live["ambush"], solid, placed, what)
    supplies(m, piece, live["supplies"], solid, what)
    thinning_kept(m, plain_m, what)
    for k, v in m.lineprops.items():
        if set(k) == set(door):
            assert not v.get("blockmonsters") and not v.get("blocking"), (what, "the doorway shut to monsters", v)

    def in_wing(t):
        return any(x1 <= t["x"] <= x2 and y1 <= t["y"] <= y2 for x1, y1, x2, y2 in corridor) or \
            piece.sector_at((t["x"], t["y"])) is not None
    import classic as C
    lodgers = [i for i, t in enumerate(m.things) if (t["type"] in C.MONSTER_TYPES or t["type"] == ajarmap.AMBUSH_T)
               and in_wing(t)]
    n_amb = sum(len(w[3]) for w in live["ambush"])
    assert lodgers == list(range(first, first + len(placed) + n_amb)), (what, "in the wing: its residents and its "
                                                                       "ambush alone", lodgers)
    S = piece.sectors[sector]
    return [f"{what}'s wing alive: door {colour} moved from {old} to {new} (sector {sector}, light {S['lightlevel']}; "
            f"free way beside its face {free[0]} and {free[1]}, up to 256); {len(lodged)} residents (deaf: "
            f"{sum(1 for row in live['residents'] if row[2] for _ in row[3])}; by sector "
            f"{sorted({s for s, _ in lodged})}), the ambush on {colour} first taken "
            f"{n_amb} (cause {10 + colour}), {len(live['supplies'])} supplies; the doorway open to monsters",
            skills_note(m, first, f"{what}'s wing, its residents and ambushers"),
            budget_kept(plain, reckon(m, [piece]), what)]


# --- MAP13 "Sight Unseen" with the trials hall ---------------------------------------------------------------------------
# The doorway: a plain opening (MAP11's, ajarmap.opening: 16 deep, 96 high) in the optics hall's east wall (x 768), y
# 384..480, 96 wide, with TRIALS HALL over it, its line shut to monsters. Frame 102's recess and stub are at y 288..352
# (the stub x 784..832): 32 of wall between them and the doorway. The TEAL leaf leans 40 off the wall at (728, 520), its
# face 64 wide (y 488..552): 8 clear of the doorway. The corridor (MAP11's look: CO, FC, KC; 160 high) runs east from
# the opening to x 1568, y 384..480, and turns south at its end, x 1440..1568, down to the trials hall's mouth (id's line
# 200) at y 192. The part at + (960, 384): x 1344..3008, y -480..1120, east of everything of MAP13's (x 1280 at most).
LEAN13 = (728, 520)                      # the TEAL leaf's place (map_institute3: ajarmap.pair), which does not move
FRAME102 = (288, 352)                    # frame 102's mouth in the same wall (its stub behind it: x 784..832)
# the corridor: its east run 160 wide behind the doorway's 16 (y 360: 8 clear of frame 102's stub, whose top is y
# 352), its south leg the mouth's 128 down to the trials hall
CORRIDOR13 = dict(east=(784, 360, 1568, 520), turn=(1440, 1568), ceil=160, light=176)
WALL_H = 256                             # the look's wall pictures (CO): a lower wall shows their foot (lay13)
FINDS13 = ((MEDIKIT, 1424, 352), (BOX_OF_SHELLS, 1456, 352))     # MAP10's: in closet 93, where id's blue card lies
# what the corridor has (Vadim's coordinator, 2026-12-11: "make it a corridor of the Institute"): two shut doors of
# the Institute in its north wall, a third and two thirds along the run (their west ends, on the 64s: the face is
# gfx_institute.face, the corridor's wall CO with the look's plain leaf at its foot, 64 wide; no special, no sector);
# between them on the south wall the eve's corridor things as eve27.g1 has them (its corridor south 123): the notice
# board with the bench under it (x: their middle), further on the fire point; on the end wall the run walks toward
# (x 1568) MAP18's SAFETY FIRST as the eve hangs it (eve27.sign), on the run's axis
SHUT13 = (1024, 1280)
NOTICE13, FIRE13, END13 = 1136, 1248, "safety"
FACES = {}                  # (look, wall, shift, keys, words) -> texture: gfx.py draws them (gfx_institute.face)
for _x in SHUT13:
    FACES.setdefault((LOOK, "CO", _x % 64, "", ""), f"AJIU{LOOK}{len(FACES):02d}")


class _Walls:
    """eve27.Dress's piece for walls of an early map's own (Dress places on a piece's lines, in MAP10's coordinates
    less the piece's offset): no offset; each wall() a line a-b, its front side (into the room) on its right. The
    things go into `things` (a piece's: written with it)."""

    def __init__(self, things):
        self.dx = self.dy = 0
        self.verts, self.lines, self.things = [], [], things

    def wall(self, a, b):
        self.verts += [a, b]
        self.lines.append(dict(v1=len(self.verts) - 2, v2=len(self.verts) - 1))
        return len(self.lines) - 1


def corridor_things(things, row, y1, notice, fire, end=None):
    """A wing's corridor's things (eve27's actors and pictures, placed here: not eve27.dress, which is MAP27's), on
    the corridor's south wall (y1, its front north, into the run): the notice board with the bench under it, their
    middle at x `notice`; the fire point, its board's middle at x `fire`; and `end` (a, b, key): eve27's sign `key` on
    the wall a-b (its front to the right of a to b), or none. eve27.BODIES is left as it was. Returns what is in the
    way: (what, its reach out of the south wall). MAP13 (dress13) and MAP11 (level11)."""
    import eve27 as E
    d = E.Dress(_Walls(things))
    d.row = row
    kept = len(E.BODIES)
    south = d.p.wall((notice + 64, y1), (notice - 64, y1))           # (westward: its front is north, into the run)
    d.wall("noticeboard", south, None, z=40, scale=70)               # as eve27.g1 (line 79)
    E.furn(d, "bench", south, None)
    fw = d.p.wall((fire + 64, y1), (fire - 64, y1))
    E.firepoint(d, fw, 64)                                           # (its board's middle at `fire`)
    if end:
        E.sign(d, end[2], d.p.wall(end[0], end[1]), None)
    del E.BODIES[kept:]                                              # (MAP27's list: the notes of its own bodies)
    return [(f"{t['key'] or 'a block'} at ({t['x']:.0f}, {t['y']:.0f})", t["y"] + t["r"] - y1)
            for t in d.placed if t["kind"] == "solid"]


def dress13(things, x1, y1, x2, y2):
    """MAP13's corridor's things: corridor_things, and SAFETY FIRST on the end wall the run walks toward (x2, southward:
    its front is west, down the run)."""
    return corridor_things(things, "MAP13", y1, NOTICE13, FIRE13, ((x2, y2), (x2, y1), END13))


# The wing alive (2026-12-11: "the wings alive", above). GREEN, which leaned in the optics hall at (40, 440) facing east,
# leans in booth A (id's 88, the west booth, nearer the way in) as the door under trial: facing south into the hall, 60
# in front of the eve's instrument on its tripod (x 2176, y 810, radius 10). GREEN's `lean` stays "hall" (the wing is
# the hall's region). The residents (deaf) on the big floor (x 1792..2944, y -480..704), none within 300 of the mouth
# (MOUTH13: the trials hall's end of the corridor); two demons in the north strip beside the booths' block (x 2048..2688);
# the chaingunner at the east end. The ambush on GREEN first taken (the level's own in the optics hall, two imps and two
# sergeants, stays): three demons in the north strip either side of the booths, then two imps and a revenant in the
# west annex (x 1344..1792, y 0..192) by the mouth, between him and the way back. Supplies by the annex's end of the hall
# for the way back; the closet's find stays.
MOUTH13 = (1504, 192)
LIVE13 = dict(
    door=(ajarmap.GREEN, (40, 440, 0), (2176, 750, 270), 88),
    residents=[
        (IMP, 90, True, [(2260, -390)]),                   # by the south wall, between the instruments on tripods
        (SERGEANT, 90, True, [(2660, -390)]),
        (SERGEANT, 0, True, [(1900, -300)]),
        (IMP, 0, True, [(1880, 560)]),                      # by the LOAD blackboard (the west wall)
        (ZOMBIE, 0, True, [(1900, 380)]),
        (IMP, 180, True, [(2368, 250), (2700, 0)]),         # mid-floor
        (SERGEANT, 180, True, [(2200, 100)]),
        (ZOMBIE, 180, True, [(2560, 350)]),
        (DEMON, 270, True, [(1960, 800), (2780, 800)]),     # the north strip, beside the booths' block
        (CHAINGUNNER, 180, True, [(2860, 380)]),            # the east end
    ],
    ambush=[
        (DEMON, 270, 0, [(1960, 1000), (2368, 1040), (2780, 1000)]),
        (IMP, 0, 3, [(1560, 60), (1660, 150)]),
        (REVENANT, 0, 3, [(1700, 50)]),
    ],
    supplies=[(STIMPACK, (1860, 30)), (STIMPACK, (1860, 160)), (BULLETS_BOX, (1940, 96)), (BOX_OF_SHELLS, (2000, 30)),
              (MEDIKIT, (2000, 160))],
)


def alive13(m, I3, piece, door):
    """MAP13's wing alive (LIVE13)."""
    x1, y1, x2, y2 = CORRIDOR13["east"]
    t1, t2 = CORRIDOR13["turn"]
    return alive(m, I3.m, piece, door, LIVE13, MOUTH13, [(x1, y1, x2, y2), (t1, MOUTH13[1], t2, y2)], "MAP13")


def level13(wadf, xl):
    """MAP13 for the classic package: the plain level (tools/map_institute3.py, imported afresh: plain_level) and the
    wing. tools/classic.py levels(): MAP13."""
    w = WINGS["MAP13"]
    I3 = plain_level(("map_institute1", "map_institute2", "map_institute3"))
    assert I3.LOOK == LOOK, ("the wing is drawn in the Institute's look 3; MAP13 is built in", I3.LOOK)
    notes = [same_as_plain("MAP13", I3.m), proof_kept("MAP13", I3.PUZZLE)]
    m = copy.deepcopy(I3.m)
    old = len(m.polys)
    m.align |= gfx_institute.ALIGNED
    # the doorway, clear of frame 102 and of the leaf
    (a, b), out = w["door"], w["out"]
    lo, hi = sorted((a[1], b[1]))
    assert a[0] == b[0] == 768 and out == (1, 0), "the doorway is in the optics hall's east wall"
    assert hi - lo >= 64 and lo - FRAME102[1] >= 32 and hi <= LEAN13[1] - 32 - 8 and hi <= 640, (lo, hi)
    leaf = [t for t in m.things if t["type"] == ajarmap.DOOR_T and t["args"][1] == ajarmap.TEAL]
    assert sorted((t["x"], t["y"]) for t in leaf) == [(40, 520), LEAN13], ("the TEAL leaves", leaf)
    ajarmap.opening(m, a, b, out, 0)
    c, d = (a[0] + out[0] * OPEN, a[1] + out[1] * OPEN), (b[0] + out[0] * OPEN, b[1] + out[1] * OPEN)
    m.line(a, b, upper=T(w["wall"]), lower=T(w["wall"]), dontpegtop=True, dontpegbottom=True)
    m.line(a, b, upper=sign_of(w["part"], a, b, out, w["wall"]), exact=True)      # (open to monsters: the wing alive)
    # the corridor is lower than the look's 256 high walls: each wall of it hung from its ceiling as far down the picture
    # as puts the picture's foot (the skirting, the dado) on the floor, as MAP27's eve lays them (look27; _lay)
    lay = {"offsety": (WALL_H - CORRIDOR13["ceil"]) % WALL_H}        # (an integer: UDMF's offsety is one)
    m.line(c, d, upper=T("CO"), lower=T("CO"), dontpegtop=True, dontpegbottom=True, sideuser=lay)
    # the corridor, round to the part's mouth
    dx, dy = w["at"]
    x1, y1, x2, y2 = CORRIDOR13["east"]
    t1, t2 = CORRIDOR13["turn"]
    p, q = mouth(w["part"], dx, dy)
    assert x1 == c[0] and y1 < lo and hi < y2 and t2 == x2 and {p, q} == {(t1, p[1]), (t2, p[1])} and p[1] < y1, (p, q)
    assert y1 > FRAME102[1], ("the corridor clear of frame 102's stub (its top y 352)", y1)
    assert x2 - x1 > 0 and all(208 <= y <= 800 for y in (y1, y2)), "the corridor's east run in the free ground east of the hall"
    poly = [(x1, y1), (x1, y2), (x2, y2), (x2, p[1]), (t1, p[1]), (t1, y1)]
    m.sector(poly, floor=0, ceil=CORRIDOR13["ceil"], light=CORRIDOR13["light"], wall=T("CO"), ftex=T("FC"), ctex=T("KC"))
    for e, f in zip(poly, poly[1:] + poly[:1]):
        if {e, f} != {p, q}:                                # (not the mouth: the seam; the opening's face has its own)
            m.line(e, f, sideuser=lay)
    # the two shut doors in the north wall: the face (gfx_institute.face: the wall over the leaf) on a piece of it
    for sx in SHUT13:
        assert x1 + 64 <= sx and sx + 64 <= t1 - 32 and sx % 64 == 0, ("a shut door on the run's north wall", sx)
        m.cut((sx, y2), (sx + 64, y2))
        m.line((sx, y2), (sx + 64, y2), mid=FACES[(LOOK, "CO", sx % 64, "", "")], sideuser=lay)
    # the part, east of everything of MAP13's
    piece = part(wadf, xl, w["part"], dx, dy, number=w["number"])
    east = max(v[0] for poly in m.polys[:old] for v in poly)
    assert min(v[0] for v in piece.verts if v is not None) > east + 16, ("the part east of MAP13", east)
    found = []
    for kind, x, y in FINDS13:
        s = piece.sector_at((x + dx, y + dy))
        assert s == 93, ("the find in closet 93", x, y, s)
        piece.add_thing(kind, x, y)
        found.append(f"Doom's {kind} at ({x + dx}, {y + dy})")
    # the corridor's things (written with the piece: its things, in the map's coordinates)
    things = len(piece.things)
    reach = dress13(piece.things, x1, y1, x2, y2)
    for what, r in reach:
        assert (y2 - y1) - r >= 64, ("64 of free way past", what, r)
    for t in piece.things[things:]:
        assert x1 < t["x"] <= x2 and y1 <= t["y"] <= y2, ("a thing of the corridor's outside it", t)
    notes.append(f"MAP13's corridor: shut doors (AJIU) at x {', '.join(f'{s}..{s + 64}' for s in SHUT13)} of its north "
                 f"wall; {len(piece.things) - things} things of the eve's (the notice board and bench at x {NOTICE13}, "
                 f"the fire point at x {FIRE13}, {END13} on the end wall at y {(y1 + y2) // 2}); the free way past the "
                 f"bench {min((y2 - y1) - r for _, r in reach):.0f}")
    notes += alive13(m, I3, piece, (a, b))
    notes.append(wing_apart(m, old, [piece], (a, b)))
    notes += [f"MAP13's wing: the doorway {a}-{b} ({hi - lo} wide, TRIALS HALL over it, open to monsters); the corridor "
              f"x {x1}..{x2}, y {y1}..{y2}, then south at x {t1}..{t2} to the mouth at y {p[1]}; the trials hall at + "
              f"({dx}, {dy}); the find in closet 93 (id's blue card's place): {'; '.join(found)}"]
    piece.notes += notes
    return [piece], m


# --- MAP11 "By Appointment" with the waiting hall and the museum's way ---------------------------------------------------
# PLAN.md, "MAP11: the waiting hall and the museum's way, as built (2026-12-11)". The doorway: a plain opening (MAP11's,
# ajarmap.opening: 16 deep, 96 high) in the lobby's east wall (x 1024), y 416..544, 128 wide, WAITING HALL over it, its
# line shut to monsters: 64 of wall to frame 102's mouth (y 288..352; its stub x 1024..1088), 96 to the lobby's north
# wall; nothing hangs on that wall, nothing stands by it. The corridor (MAP11's look: CO, FC, KC; 160 high, 160 wide)
# runs straight east from the opening, x 1040..1408, y 400..560, to the hall's west doorway (id's doorway 3, the lab's
# seam on line 698), a shut door of the Institute in its north wall, the eve's notice board with its bench and its fire
# point on its south wall: MAP13's corridor's things, face and light rule. The part at + (2688, 1600): x 1408..4480, y -320..1344; its westernmost walls (the mouth,
# x 1408, y 416..544, and the octagon's west bay, line 546, y 896..1088) stand 48 east of the canteen's east wall (x
# 1360, y 672..1120); everything else of it east of x 1600 where MAP11 has the gallery's RED recess stub (x 1360..1424,
# y 1184..1248). In the classic package the level begins in the octagon's east half, facing west.
LOBBY11 = (0, 0, 1024, 640)
FRAME102_11 = (288, 352)                 # frame 102's mouth in the lobby's east wall (its stub x 1024..1088 behind it)
CORRIDOR11 = dict(box=(1040, 400, 1408, 560), ceil=160, light=180)      # light: between the rooms it joins (MAP13's
                                        # rule), the lobby 200, the hall 160
# what the corridor has, as MAP13's (one building): a shut door of the Institute in its north wall (its west end on the
# 64s; the face AJIU300, MAP13's: FACES), one in the 368 of the run as MAP13 has two in its 784; on the south wall the
# eve's notice board with the bench under it and, further on, the fire point (corridor_things, MAP13's dress13's); no
# notice on an end wall: the run's ends are the opening and the hall's doorway 3
SHUT11 = (1216,)
NOTICE11, FIRE11 = 1136, 1312           # x of the notice board's and bench's middle, of the fire point's board
START11 = (-288, -1120, 180)            # MAP10's: the octagon's east half on doorway 3's axis, 160 west of door 166's
                                        # arch, facing west (the lit squares, their palms either side ahead)
OLD_START11 = (512, 80, 90)             # the plain level's start, in the lobby
FINDS11 = ((MEDIKIT, 1664, -1024), (BOX_OF_SHELLS, 1712, -1024))    # MAP10's: in closet 71, id's berserk's place
for _x in SHUT11:
    assert (LOOK, "CO", _x % 64, "", "") in FACES, "MAP11's corridor's shut doors are MAP13's face (AJIU300)"
# The wing alive (2026-12-11: "the wings alive", above). RED, which leaned in the lobby at (330, 610) facing south,
# leans in the room of the four green columns (id's room 70) as an exhibit of the museum: in its east part, before the
# north-east column (4448, 416), facing west toward the way in, so that it is seen from the cross hall through the
# room's open side; off the line from the way in to the brass plate between the east columns (FOUR COLUMNS. FOUND ON
# THE SITE.), which it would hide. RED's `lean` stays "hall" (the wing is the lobby's region). The residents: in the
# waiting hall (the start: not deaf) three zombiemen and a sergeant, behind the lit squares with their palms (seen from
# the start) and in the south bay (x 1920..2112, y 128..256) and the north; none within 300 of the start or on its line
# to doorway 3 (y 480); in the museum's way (deaf) three imps and two sergeants behind the cross hall's cases and in its
# arms, two demons in the room of the columns (its south lobe and its north-west lobe). The ambush on RED first taken
# (MAP11 had none): three imps in the cross hall between him and the arch, then two demons on the octagon's side of the
# arch (door 166). Supplies: a shotgun and two packs of four shells 100 west of the start, on his way (the plain
# level's shotgun by the old start stays); a trail of eight armour bonuses from behind the start through the arch and
# east along the cross hall: Doom's way of saying "this way too"; in the cross hall a box of bullets and two stimpacks.
# The closet's find stays. Over the arch on the octagon's side MUSEUM (MUSEUM11), the Institute's sign as over every
# way (gfx_institute.sign), on the octagon's wall CA as it lies there (32 into its 64 at the line's start, its foot on
# the floor), the plate over the arch's head (104 over the octagon's floor; the wall over it 40 high): AJIQ311M, named
# from MAP11 (no picture of SIGNS renumbered).
START_LINE11 = ((1472, 480), (2400, 480))     # from doorway 3 to the start: no resident of the hall within 64 of it
LIVE11 = dict(
    door=(ajarmap.RED, (330, 610, 270), (4384, 400, 180), 70),
    residents=[
        (ZOMBIE, 0, False, [(1800, 900)]),                  # behind the west lit square (its palm at 1984, 808)
        (SERGEANT, 0, False, [(2100, 620)]),                # behind the east one (its palm at 2240, 608)
        (ZOMBIE, 90, False, [(2016, 192)]),                 # the south bay
        (ZOMBIE, 270, False, [(2016, 1250)]),               # the north, under the shut north doors
        (IMP, 180, True, [(3310, 620), (3640, 96), (3380, 890)]),     # behind case 1, case 2, the north arm's corner
        (SERGEANT, 90, True, [(3330, -240)]),               # the south arm's end
        (SERGEANT, 180, True, [(3790, 500)]),               # the east arm's north corner
        (DEMON, 90, True, [(4180, 130)]),                   # the room of the columns: its south lobe
        (DEMON, 270, True, [(4100, 650)]),                  # ... its north-west lobe, behind the column (4192, 672)
    ],
    ambush=[
        (IMP, 0, 0, [(2950, 420), (3150, 420), (3420, 330)]),
        (DEMON, 0, 3, [(2490, 400), (2490, 560)]),
    ],
    supplies=[(SHOTGUN, (2300, 480)), (SHELLS, (2300, 436)), (SHELLS, (2300, 524))]
             + [(ARMOUR_BONUS, p) for p in ((2470, 480), (2700, 480), (2880, 440), (3060, 400), (3260, 380),
                                            (3480, 380), (3700, 390), (3920, 390))]
             + [(BULLETS_BOX, (2700, 360)), (STIMPACK, (3000, 520)), (STIMPACK, (3600, 480))],
)
MUSEUM11 = dict(words="MUSEUM", wall="CA", shift=32, w=128, head=104, at=((2560, 544), (2560, 416)), room=158,
                name=f"AJIQ{LOOK}11M")
SIGNS.setdefault((LOOK, MUSEUM11["wall"], MUSEUM11["words"], MUSEUM11["shift"], MUSEUM11["w"], MUSEUM11["head"]),
                 MUSEUM11["name"])
assert len(set(SIGNS.values())) == len(SIGNS) and len(MUSEUM11["name"]) <= 8, SIGNS
assert len(MUSEUM11["words"]) * 6 + 5 <= MUSEUM11["w"]


def museum11(piece):
    """MUSEUM over door 166's arch, on the octagon's side: the arch's line (MUSEUM11["at"], its front the octagon's)
    shows the sign over the arch instead of the wall; asserts that the wall there is what MUSEUM11 says. Returns a
    note."""
    s = MUSEUM11
    hits = [i for i, l in enumerate(piece.lines) if l is not None
            and (piece.verts[l["v1"]], piece.verts[l["v2"]]) == s["at"]]
    assert len(hits) == 1, ("the arch's line", hits)
    i = hits[0]
    l = piece.lines[i]
    assert "sideback" in l and piece.side_sector(i, 0) == s["room"], ("the arch's line faces the octagon", l)
    sd = piece.sides[l["sidefront"]]
    users = [j for j, k in enumerate(piece.lines) if k is not None and l["sidefront"] in (k["sidefront"], k.get("sideback"))]
    assert users == [i], ("the arch's side is the line's own", users)
    front, back = piece.sectors[s["room"]], piece.sectors[piece.side_sector(i, 1)]
    head = back["heightceiling"] - front["heightfloor"]
    assert (sd.get("texturetop"), int(sd.get("offsetx_top", 0)), head, round(math.dist(*s["at"]))) == \
        (T(s["wall"]), s["shift"], s["head"], s["w"]), ("MUSEUM11 is not the arch", sd, head)
    assert (front["heightceiling"] - front["heightfloor"] + int(sd.get("offsety_top", 0))) % 256 == 0, \
        ("the octagon's wall laid with its foot on the floor", sd)
    assert front["heightceiling"] - back["heightceiling"] >= 5 + 6 + 15, "the plate has room over the arch"
    sd["texturetop"] = s["name"]
    sd["offsetx_top"] = 0                     # (the picture begins `shift` into the wall's 64)
    return (f"MAP11: MUSEUM ({s['name']}) over door 166's arch, the octagon's side (line {i}): the plate {s['head'] + 4}.."
            f"{s['head'] + 15} over the floor, the wall over the arch {s['head']}..{front['heightceiling']}")


def level11(wadf, xl):
    """MAP11 for the classic package: the plain level (tools/map_institute1.py, imported afresh: plain_level) and the
    wing, the level's start moved into the waiting hall. tools/classic.py levels(): MAP11."""
    w = WINGS["MAP11"]
    I1 = plain_level(("map_institute1",))
    assert I1.LOOK == LOOK, ("the wing is drawn in the Institute's look 3; MAP11 is built in", I1.LOOK)
    notes = [same_as_plain("MAP11", I1.m), proof_kept("MAP11", I1.PUZZLE)]
    m = copy.deepcopy(I1.m)
    old = len(m.polys)
    m.align |= gfx_institute.ALIGNED
    # the doorway: in the lobby's east wall, clear of frame 102 and of the corner; nothing hung there, nothing by it
    (a, b), out = w["door"], w["out"]
    lo, hi = sorted((a[1], b[1]))
    assert a[0] == b[0] == LOBBY11[2] and out == (1, 0), "the doorway is in the lobby's east wall"
    assert hi - lo == 128 and lo - FRAME102_11[1] >= 32 and hi <= LOBBY11[3] - 64, ("the doorway's clearances", lo, hi)
    hung = [k for k, v in m.lineprops.items() if v.get("mid") and all(p[0] == a[0] for p in k)
            and max(p[1] for p in k) > lo - 32 and min(p[1] for p in k) < hi + 32]
    near = [t for t in m.things if a[0] - 64 <= t["x"] <= a[0] + 16 and lo - 64 <= t["y"] <= hi + 64]
    assert not hung and not near, ("something hangs or stands by the doorway", hung, near)
    ajarmap.opening(m, a, b, out, 0)
    c, d = (a[0] + out[0] * OPEN, a[1] + out[1] * OPEN), (b[0] + out[0] * OPEN, b[1] + out[1] * OPEN)
    m.line(a, b, upper=T(w["wall"]), lower=T(w["wall"]), dontpegtop=True, dontpegbottom=True)
    m.line(a, b, upper=sign_of(w["part"], a, b, out, w["wall"]), exact=True)      # (open to monsters: the wing alive)
    lay = {"offsety": (WALL_H - CORRIDOR11["ceil"]) % WALL_H}           # (the walls' foot on the floor: level13's way)
    m.line(c, d, upper=T("CO"), lower=T("CO"), dontpegtop=True, dontpegbottom=True, sideuser=lay)
    # the corridor, straight east to the hall's west doorway
    dx, dy = w["at"]
    x1, y1, x2, y2 = CORRIDOR11["box"]
    p, q = mouth(w["part"], dx, dy)                                    # (x2, 544) to (x2, 416): the lab's seam
    assert x1 == c[0] and p == (x2, hi) and q == (x2, lo) and y2 - y1 == 160 and y1 == lo - 16 and y2 == hi + 16, (p, q)
    assert y1 > FRAME102_11[1] and y2 <= 656, "the corridor in the free ground east of the lobby (frame 102's stub, the canteen)"
    poly = [(x1, y1), (x1, y2), (x2, y2), p, q, (x2, y1)]
    m.sector(poly, floor=0, ceil=CORRIDOR11["ceil"], light=CORRIDOR11["light"], wall=T("CO"), ftex=T("FC"), ctex=T("KC"))
    for e, f in zip(poly, poly[1:] + poly[:1]):
        if {e, f} != {c, d}:                            # (the opening's face has its own; the mouth's laid too)
            m.line(e, f, sideuser=lay)
    # the shut door in the north wall: MAP13's face (the wall over the leaf) on a piece of it, as level13
    for sx in SHUT11:
        assert x1 + 64 <= sx and sx + 64 <= x2 - 32 and sx % 64 == 0, ("a shut door on the run's north wall", sx)
        m.cut((sx, y2), (sx + 64, y2))
        m.line((sx, y2), (sx + 64, y2), mid=FACES[(LOOK, "CO", sx % 64, "", "")], sideuser=lay)
    # the part, east of the lobby and the canteen
    marks = len(NOTES)
    piece = part(wadf, xl, w["part"], dx, dy, number=w["number"])
    shut = NOTES[marks:]
    assert not any(s.get("special") for s in piece.sectors if s is not None), "a sector special in the wing (a secret?)"
    # the start: the plain level's, moved into the octagon (its only player start: no coop or deathmatch starts)
    starts = [t for t in m.things if t["type"] in (1, 2, 3, 4, 11)]
    assert len(starts) == 1 and (starts[0]["x"], starts[0]["y"], starts[0]["angle"]) == OLD_START11, starts
    sx, sy, sa = START11
    assert piece.sector_at((sx + dx, sy + dy)) == 158, ("the start in the octagon", piece.sector_at((sx + dx, sy + dy)))
    octagon = [v for i, l in enumerate(piece.lines) if l is not None and 158 in (piece.side_sector(i, 0),
                                                                                   piece.side_sector(i, 1))
               for v in (piece.verts[l["v1"]], piece.verts[l["v2"]])]
    assert sx + dx > (min(v[0] for v in octagon) + max(v[0] for v in octagon)) / 2 and sa == 180, "east half, facing west"
    starts[0].update(x=sx + dx, y=sy + dy, angle=sa)
    # the find, in closet 71 (id's berserk's place)
    found = []
    for kind, x, y in FINDS11:
        s = piece.sector_at((x + dx, y + dy))
        assert s == 71, ("the find in closet 71", x, y, s)
        piece.add_thing(kind, x, y)
        found.append(f"Doom's {kind} at ({x + dx}, {y + dy})")
    # the corridor's things on its south wall (written with the piece: its things, in the map's coordinates), as MAP13's
    things = len(piece.things)
    reach = corridor_things(piece.things, "MAP11", y1, NOTICE11, FIRE11)
    for what, r in reach:
        assert (y2 - y1) - r >= 64, ("64 of free way past", what, r)
    for t in piece.things[things:]:
        assert x1 < t["x"] <= x2 and y1 <= t["y"] <= y2, ("a thing of the corridor's outside it", t)
    n_things, way = len(piece.things) - things, min((y2 - y1) - r for _, r in reach)
    # the wing alive (LIVE11): RED in the room of the columns, the residents, the ambush on RED, the supplies; no
    # monster or ambush of the plain level's in the corridor or the part (alive() asserts); MUSEUM over the arch
    hall = [(x, y) for kind, _, deaf, spots in LIVE11["residents"] if not deaf for x, y in spots]
    for x, y in hall:
        assert piece.sector_at((x, y)) == 158 and math.dist((x, y), (sx + dx, sy + dy)) >= 300 and \
            _seg_dist((x, y), *START_LINE11) >= 64, ("a resident of the waiting hall too near the start or its way", x, y)
    notes += alive(m, I1.m, piece, (a, b), LIVE11, (a[0], (lo + hi) / 2), [CORRIDOR11["box"]], "MAP11")
    notes.append(museum11(piece))
    notes.append(wing_apart(m, old, [piece], (a, b)))
    notes += shut
    notes += [f"MAP11's wing: the doorway {a}-{b} ({hi - lo} wide, WAITING HALL over it, open to monsters; {lo - 352} "
              f"of wall to frame 102, {640 - hi} to the corner); the corridor x {x1}..{x2}, y {y1}..{y2}, "
              f"{CORRIDOR11['ceil']} high, light {CORRIDOR11['light']}, shut doors (AJIU) at x "
              f"{', '.join(f'{s}..{s + 64}' for s in SHUT11)} of its north wall, {n_things} things of the eve's (the "
              f"notice board and its bench at x {NOTICE11}, the fire point at x {FIRE11}) on its south wall, {way:.0f} "
              f"of way past them; the waiting hall and the "
              f"museum's way at + ({dx}, {dy}); the start moved from {OLD_START11} to ({sx + dx}, {sy + dy}) facing "
              f"west; the find in closet 71 (id's berserk's place): {'; '.join(found)}"]
    piece.notes += notes
    return [piece], m


# --- the wings alive (2026-12-11): MAP17 and MAP20
# Vadim's play note (2026-12-11): the wings "look strange: completely empty, no monsters, items; all out of the normal
# player route (no doors, keys, secrets) ... Make them organic and natural parts of the maps." One rule for both (the
# session's design): one of the level's own doors, which leaned in the room the wing hangs off, leans deep inside the
# wing instead (door_moved_w: its one thing record moved); the level's monsters live in the wing, deaf (UDMF ambush) and
# thinned on the easier skills as the level's placed monsters are (thinned_w: udmf.Map._skills over the level's things
# with them placed after); taking the door springs an ambush there, added after the level's own ambushes (ajarmap.ambush
# counting on from the level's: their thinning by order is as it was); supplies along the way, so that tools/budget.py's
# figures for the classic level are not below the plain level's (budget_w); the doorway open to monsters. The wing is
# joined to its room by an open doorway, so it is that room's place in the proof: MAP17's PUZZLE (BLUE's lean "wing")
# and MAP20's measure do not change, nor do the plain package's maps (same_as_plain).
ZOMBIE_W, SERGEANT_W, IMP_W, DEMON_W, SPECTRE_W = 3004, 9, 3001, 3002, 58
CHAINGUNNER_W, KNIGHT_W, CACO_W, REVENANT_W = 65, 69, 3005, 66
RADIUS_W = {IMP_W: 20, ZOMBIE_W: 20, SERGEANT_W: 20, CHAINGUNNER_W: 20, DEMON_W: 30, SPECTRE_W: 30, KNIGHT_W: 24,
            CACO_W: 31, REVENANT_W: 20}
NAME_W = {IMP_W: "imp", ZOMBIE_W: "zombieman", SERGEANT_W: "sergeant", CHAINGUNNER_W: "chaingunner", DEMON_W: "demon",
          SPECTRE_W: "spectre", KNIGHT_W: "hell knight", CACO_W: "cacodemon", REVENANT_W: "revenant"}
STIMPACK_W, ROCKETS_W, MEGASPHERE_W = 2011, 2046, 83     # (MEDIKIT and BOX_OF_SHELLS: above)
SOLID_W = 20302                       # AjarEve27Solid (eve27.zs): the eve's furniture in the way, its radius args[2]
FAR_W = 300                           # no resident within this of the wing's doorway or the part's mouth


def door_moved_w(things, colour, old, new, angle):
    """The level's one door thing of `colour` leaning at `old` (not hung: no frame) now leans at `new` facing `angle`.
    `things`: a udmf.Map's things (args a tuple) or UDMF thing records (arg1, arg2). Asserted that exactly one such
    thing was there. Returns its index."""
    hits = []
    for i, t in enumerate(things):
        if t is None or t["type"] != ajarmap.DOOR_T:
            continue
        col, frame = (t["args"][1], t["args"][2]) if "args" in t else (t.get("arg1", 0), t.get("arg2", 0))
        if col == colour and not frame and (t["x"], t["y"]) == tuple(old):
            hits.append(i)
    assert len(hits) == 1, ("the door that leant in the room", colour, old, hits)
    t = things[hits[0]]
    kind = type(t["x"])
    t.update(x=kind(new[0]), y=kind(new[1]), angle=angle)
    return hits[0]


def thinned_w(things, added):
    """The lowest skill each of `added` (thing dicts) is there on, thinned as the level's placed monsters are: Map._skills
    over the level's `things` with these placed after them (each kind counted on from the level's own)."""
    tmp = Map()
    tmp.things = list(things) + [dict(t) for t in added]
    return tmp._skills()[len(things):]


def walls_w(piece):
    """What a monster standing in the part must keep clear of: its one-sided lines, its blocking ones and those between
    floors of different heights (a ledge, a step, the block's foot)."""
    out = []
    for ld in piece.lines:
        if ld is None:
            continue
        a, b = piece.verts[ld["v1"]], piece.verts[ld["v2"]]
        if "sideback" not in ld or ld.get("blocking") or ld.get("blockmonsters"):
            out.append((a, b))
            continue
        f = piece.sectors[piece.sides[ld["sidefront"]]["sector"]]
        g = piece.sectors[piece.sides[ld["sideback"]]["sector"]]
        if f["heightfloor"] != g["heightfloor"]:
            out.append((a, b))
    return out


def _meets_w(a, b, box):
    """The segment a-b meets the box (x1, y1, x2, y2)."""
    x1, y1, x2, y2 = box
    t0, t1 = 0.0, 1.0
    dx, dy = b[0] - a[0], b[1] - a[1]
    for p, q in ((-dx, a[0] - x1), (dx, x2 - a[0]), (-dy, a[1] - y1), (dy, y2 - a[1])):
        if p == 0:
            if q < 0:
                return False
            continue
        t = q / p
        if p < 0:
            t0 = max(t0, t)
        else:
            t1 = min(t1, t)
        if t0 > t1:
            return False
    return True


def solids_w(piece):
    """The part's furniture in the way (AjarEve27Solid): (x, y, radius)."""
    return [(t["x"], t["y"], t.get("arg2") or 16) for t in piece.things if t is not None and t["type"] == SOLID_W]


def stand_w(what, x, y, r, inside, walls, taken, margin=4):
    """A thing of radius r at (x, y) stands free: `inside` (a test of the point) holds, no wall of `walls` meets its box
    (grown by 1), nothing of `taken` ((x, y, radius): furniture, the door, the others placed) within r + its radius +
    margin of it (by box, as Doom's things touch). It is then taken."""
    assert inside((x, y)), (what, "not where it is meant to stand", x, y)
    box = (x - r - 1, y - r - 1, x + r + 1, y + r + 1)
    hit = [w for w in walls if _meets_w(w[0], w[1], box)]
    assert not hit, (what, "meets a wall", x, y, r, hit)
    near = [o for o in taken if max(abs(x - o[0]), abs(y - o[1])) < r + o[2] + margin]
    assert not near, (what, "stands in another's place", x, y, r, near)
    taken.append((x, y, r))


def budget_w(things, skills):
    """tools/budget.py's figures on "Resident" (skill 3): monsters' health, ammunition's damage, health picked up."""
    import budget
    r = budget.reckon(things, skills, 3)
    return dict(hp=r["hp"], dmg=r["dmg"], heal=r["heal"], ratio=r["dmg"] / max(r["hp"], 1), cure=r["heal"] / max(r["hp"], 1))


def by_skill_w(rows):
    """rows: (kind, lowest skill). How many of each kind stand on skills 1, 2 and 3 (and up), as text."""
    out = []
    for level in (1, 2, 3):
        n = {}
        for kind, s in rows:
            if s <= level:
                n[NAME_W.get(kind, kind)] = n.get(NAME_W.get(kind, kind), 0) + 1
        out.append(f"skill {level}{' and up' if level == 3 else ''}: {sum(n.values())} ("
                   + ", ".join(f"{v} {k}" for k, v in sorted(n.items())) + ")")
    return "; ".join(out)



def in_poly_w(p, poly):
    """The point p is inside the polygon (even-odd)."""
    x, y = p
    inside = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
            inside = not inside
    return inside


def stair_w(m, floors, piece, mouth, mline, walk, opening):
    """MAP20's stair takes walking monsters (STAIR20_RULE): a box `size` wide (a demon's, 60) centred on a grid over the
    opening, the stair's sectors (floors: sector -> floor) and the walk within `beyond` of the mouth, crossing no wall,
    stands over floors at most `most` apart (Doom's step and drop: a thing's box over floors further apart does not
    move there). What a box stands over: the floor at its centre and both sides of every line it meets (as Doom's
    P_CheckPosition). The mouth (id's 117) joins the last step to the walk (the seam: one-sided in each half until
    tools/classic.py joins them). Returns a note."""
    size, most, grid, beyond = STAIR20_RULE
    h = size / 2
    polys = m._split()
    fl = {k: m.sectors[k]["floor"] for k in range(len(polys))}
    region = [polys[k] for k in floors]
    seam = {tuple(mouth[0]), tuple(mouth[1])}
    xs = [v[0] for p in region for v in p] + [mouth[0][0], mouth[1][0]]
    ys = [v[1] for p in region for v in p] + [mouth[0][1], mouth[1][1]]
    big = (min(xs) - size - beyond, min(ys) - size - beyond, max(xs) + size + beyond, max(ys) + size + beyond)
    edges = {(e, f): k for k, poly in enumerate(polys) for e, f in zip(poly, poly[1:] + poly[:1])}
    last = STEPS20[-1][1]
    wf = walk["heightfloor"]
    segs = []
    for k, poly in enumerate(polys):
        for e, f in zip(poly, poly[1:] + poly[:1]):
            if not _meets_w(e, f, big):
                continue
            other = edges.get((f, e))
            props = m.lineprops.get(frozenset((e, f)), {})
            if props.get("blocking") or props.get("blockmonsters"):
                segs.append((e, f, None))
            elif other is not None:
                segs.append((e, f, {fl[k], fl[other]}))
            elif {e, f} == seam:
                segs.append((e, f, {fl[k], wf}))
            else:
                segs.append((e, f, None))
    for i, ld in enumerate(piece.lines):
        if ld is None:
            continue
        a, b = piece.verts[ld["v1"]], piece.verts[ld["v2"]]
        if not _meets_w(a, b, big):
            continue
        f = piece.sectors[piece.sides[ld["sidefront"]]["sector"]]["heightfloor"]
        if i == mline:
            segs.append((a, b, {f, last}))
        elif "sideback" in ld and not ld.get("blocking") and not ld.get("blockmonsters"):
            segs.append((a, b, {f, piece.sectors[piece.sides[ld["sideback"]]["sector"]]["heightfloor"]}))
        else:
            segs.append((a, b, None))
    walk_k = piece.side_sector(mline, 0)
    (ax, ay), (bx, by) = mouth

    def to_mouth(p):
        dx, dy = bx - ax, by - ay
        t = max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / (dx * dx + dy * dy)))
        return math.dist(p, (ax + t * dx, ay + t * dy))

    def floor_at(p):
        for k in floors:
            if in_poly_w(p, polys[k]):
                return fl[k]
        if piece.sector_at(p) == walk_k and to_mouth(p) <= beyond:
            return wf
        return None

    boxes, met, worst = 0, set(), 0
    for x in range(int(big[0]) // grid * grid, int(big[2]) + 1, grid):
        for y in range(int(big[1]) // grid * grid, int(big[3]) + 1, grid):
            f0 = floor_at((x, y))
            if f0 is None:
                continue
            box = (x - h, y - h, x + h, y + h)
            under = {f0}
            wall = False
            for a, b, fs in segs:
                if _meets_w(a, b, box):
                    if fs is None:
                        wall = True
                        break
                    under |= fs
            if wall:
                continue
            boxes += 1
            worst = max(worst, max(under) - min(under))
            assert max(under) - min(under) <= most, ("a box of the stair over floors too far apart", (x, y), size, sorted(under))
            if len(under) > 1:
                met.add(tuple(sorted(under)))
    chain = [m.sectors[opening]["floor"]] + [f for _, f in STEPS20] + [wf]
    pairs = {tuple(sorted(r)) for r in zip(chain, chain[1:])}
    assert pairs <= met, ("the stair's rule sampled no box across a riser", sorted(pairs - met), sorted(met))
    return (f"MAP20's stair takes walking monsters: {boxes} boxes {size} wide on a grid of {grid} (the opening, the "
            f"stair, the walk to {beyond} beyond the mouth; those crossing a wall left out) stand over floors at most "
            f"{worst} apart (Doom's limit {most}); floors met under one box: {sorted(met)}")

# --- MAP17 "Made to Order" with the gallery and the canteen --------------------------------------------------------------
# PLAN.md, "MAP17: the gallery and the canteen, as built (2026-12-11)". MAP17's plain level is finished by look17.apply
# (MAP17's own look over Post Box), which wraps its parts() and refuses anything added to the map after it: so the wing
# is a udmf Map of its own (the opening and the lead), and _Joined puts the two together as records, the plain level's
# exactly as look17 left them but for the one wall the doorway is cut into.
# The doorway: a plain opening as MAP17's own (ajarmap.opening: 16 deep, 96 high, AJTRIM jambs and AJTRIMF flats, as the
# passage from the press hall into the wing; look 4 keeps them as built) in the dispatch wing's north wall (y 960, x
# 1728..2176: one line of the corridor's picture CO, nothing hung on it), x 1824..1952, 128 wide, GALLERY over it on the
# wing's side (the names over ways' picture on the wall's own CO, as PRESS over the passage), its line shut to monsters.
# Nothing stands by it: the TEAL leaf at (1800, 870) is 24 west of its west jamb and 90 off the wall, the medikit at
# (1760, 920) 64 west, the revenant at (2000, 900) 48 east. The lead: the mouth's 128 straight north, y 976..1024, 48
# long (a neck: nothing in it), the Institute's corridor (CO laid with its foot on the floor, FC, KC), ceiling 160,
# light 212 between the wing's 185 and the gallery's 240. It is the mouth's width, not 160: the gallery's south wall
# runs on either side of its mouth (x 1728..1824, 1952..2048) on the line the lead would end on. The part at + (1344,
# 1152): the gallery x 1728..2048, y 1024..2560 (its mouth, id's line 199, x 1824..1952 at y 1024), the canteen x
# 1024..1728, y 2112..3392, all north of everything of MAP17's (y 960 at most).
WING17 = (1728, -448, 2176, 960)          # the dispatch wing (map_dispatch: its floor's box)
LEAD17 = dict(ceil=160, light=212)
NEAR17 = 24                               # what stands within 96 of the wall stands at least this far off the jambs
# the find: at block 25's west foot, where id has 4 shells (thing 101) and the lab a box of shells; plain pickups, not a
# secret: a medikit and a box of shells (the shotgun and the super shotgun are the hall's and the press hall's: he has
# both before steel door B lets him into the wing). MAP10's coordinates, in the canteen 24
FINDS17 = ((MEDIKIT, -160, 1864), (BOX_OF_SHELLS, -160, 1912))
BLOCK25 = (-96, 1792, 96, 1984)           # MAP10's: id's tall pier (sector 25), its top 240 over the canteen's floor
# The wing alive (2026-12-11; "the wings alive" above), in the built map's coordinates. BLUE leans at block 25's south
# foot, 56 off its face and parallel to it, its face to the canteen's south part: he sees it as he comes up from the
# opening (mouth 46). In the plain level it leans in the dispatch wing at (1800, 650), angle 0. The PUZZLE does not
# know where a door leans but by region: BLUE's lean is "wing", and the gallery and the canteen are the wing's.
BLUE17_OLD = (1800, 650)
BLUE17 = (1360, 2888, 270)
CANTEEN17_IN = (1568, 2272)               # inside the canteen's opening: what its residents face
# residents (deaf): (kind, x, y, angle; None: facing CANTEEN17_IN). The gallery's about half way along by the east wall
# and its north end, facing its mouth; the canteen's among the tables, by the block and up its east side
RESIDENTS17 = (
    (IMP_W, 1990, 1780, 270), (IMP_W, 1990, 1860, 270), (CHAINGUNNER_W, 1900, 1900, 270),      # the gallery, half way
    (CACO_W, 1888, 2470, 270),                                                                  # ... its north end
    (SERGEANT_W, 1180, 2712, None), (SERGEANT_W, 1240, 3240, None),                             # the canteen: the tables
    (IMP_W, 1370, 3240, None), (IMP_W, 1130, 2840, None), (IMP_W, 1520, 3300, None),
    (DEMON_W, 1530, 2780, None), (DEMON_W, 1380, 2560, None),
    (KNIGHT_W, 1490, 3040, None),                                                               # ... by the block
)
# the ambush on BLUE first taken (cause 10 + BLUE), after the level's own (a revenant, then a cacodemon, in the dispatch
# wing): (kind, after, spots, angle; None: facing BLUE's place). A hell knight and two imps in the gallery's south half,
# between him and the way back, facing north; then two spectres in the canteen behind him
AMBUSH17 = (
    (KNIGHT_W, 0, ((1888, 1320),), 90),
    (IMP_W, 0, ((1790, 1480), (1986, 1480)), 90),
    (SPECTRE_W, 2, ((1130, 3090), (1520, 3180)), None),
)
# supplies along the way (the find at the block's west foot stays): a box of rockets and boxes of shells in the
# canteen, stimpacks in the gallery a third and two thirds along, what budget_w asks for besides
SUPPLIES17 = (
    (ROCKETS_W, 1520, 2160), (BOX_OF_SHELLS, 1120, 3160),
    (STIMPACK_W, 1888, 1536), (STIMPACK_W, 1888, 2048),
    # what budget_w asks for besides (ammunition x2.290 and health 0.0282 a hp, the plain level's): a box of shells by
    # the canteen's opening in the gallery, a box of rockets up the canteen's east side, a medikit inside its opening, a
    # stimpack further in
    (BOX_OF_SHELLS, 1800, 2440), (ROCKETS_W, 1560, 2600), (MEDIKIT, 1620, 2330), (STIMPACK_W, 1400, 2420),
)


def _u(start, end):
    """Where an aligned wall texture stands at `start` of the axis-parallel side start-end (udmf.Map.parts: side())."""
    if start[1] == end[1]:
        return start[0] if end[0] > start[0] else -start[0]
    return start[1] if end[1] > start[1] else -start[1]


class _Joined:
    """An early map's own map for the classic package when its plain level is finished and may not be added to (MAP17:
    look17.apply has wrapped its parts()): the plain level's records as they are (plain.parts()) and the wing's own
    sectors, a udmf Map of their own, joined at the doorway a-b. The plain level's one-sided wall through a-b is split at
    a and b (each piece laid as udmf lays a wall cut there); its middle becomes the doorway's line, two-sided: its front
    the plain room's side with `upper` over the opening and the wall `wall` under it (dontpegtop, dontpegbottom, as
    ajarmap.opening's line with a name over it), its back the wing's side of its own one-sided line a-b, which goes, and
    `flags` on it (blockmonsters, if it is to be shut to them). The plain level's records come first, then the new pieces
    of the wall, then the wing's. `things`: a function given the plain level's thing records, which may change them in
    place (the door moved into the wing: door_moved_w). polys: the plain level's sectors, then the wing's (wing_apart
    reads them)."""

    def __init__(self, plain, wing, door, upper, wall, align, things=None, **flags):
        self.plain, self.wing, self.door, self.upper, self.wall, self.align, self.flags = \
            plain, wing, door, upper, wall, align, flags
        self.things = things
        self.polys = plain.polys + wing.polys
        self.split = None                      # the plain wall's line and its ends, for the notes
        self._cache = None

    def parts(self):
        if self._cache is None:
            self._cache = self._join()
        return copy.deepcopy(self._cache)

    def _join(self):
        pv, pl, ps, psec, pth = self.plain.parts()
        if self.things:
            self.things(pth)
        wv, wl, ws, wsec, wth = self.wing.parts()
        a, b = self.door
        assert a[0] == b[0] or a[1] == b[1], ("the doorway lies along an axis", a, b)

        def on(v, p, q):
            return (q[0] - p[0]) * (v[1] - p[1]) == (q[1] - p[1]) * (v[0] - p[0]) and \
                min(p[0], q[0]) <= v[0] <= max(p[0], q[0]) and min(p[1], q[1]) <= v[1] <= max(p[1], q[1])
        hits = [i for i, ld in enumerate(pl) if "sideback" not in ld and on(a, pv[ld["v1"]], pv[ld["v2"]])
                and on(b, pv[ld["v1"]], pv[ld["v2"]])]
        assert len(hits) == 1, ("the doorway is cut into one wall of the plain level", a, b, hits)
        i = hits[0]
        L = pl[i]
        A, B = pv[L["v1"]], pv[L["v2"]]
        near, far = sorted((a, b), key=lambda v: math.dist(A, v))
        sd = ps[L["sidefront"]]
        assert sd.get("texturemiddle") == self.wall and self.wall in self.align and self.upper not in self.align, \
            ("the wall the doorway is cut into", sd, self.wall)
        assert sd.get("offsetx_mid", 0.0) == float(_u(A, B) % 64) and not any(
            k.startswith("offsetx") and k != "offsetx_mid" for k in sd), ("the wall laid as udmf lays it", sd)
        assert not any(k in L for k in ("special", "id", "twosided")), ("a plain wall", L)
        self.split = (A, B, near, far)
        verts = list(pv)

        def vert(v):
            if v not in verts:
                verts.append(v)
            return verts.index(v)

        def laid(side, start, end, keys):
            out = {k: v for k, v in side.items() if not k.startswith("offsetx")}
            for k in keys:
                if _u(start, end) % 64:
                    out[k] = float(_u(start, end) % 64)
            return out
        lines, sides = [dict(ld) for ld in pl], [dict(s) for s in ps]
        # the wall before the doorway (from A), the doorway's line, the wall after it (to B)
        pieces = []
        if A != near:
            lines[i] = dict(L, v2=vert(near))
            sides[L["sidefront"]] = laid(sd, A, near, ("offsetx_mid",))
        else:
            lines[i] = None
        if far != B:
            sides.append(laid(sd, far, B, ("offsetx_mid",)))
            pieces.append(dict(L, v1=vert(far), v2=L["v2"], sidefront=len(sides) - 1))
        # the wing's own line a-b (one-sided, its front the opening's), whose side becomes the doorway's back
        mine = [j for j, ld in enumerate(wl) if "sideback" not in ld and {wv[ld["v1"]], wv[ld["v2"]]} == {a, b}]
        assert len(mine) == 1, ("the wing has one wall at the doorway", mine)
        wside = ws[wl[mine[0]]["sidefront"]]
        front = {k: v for k, v in sd.items() if k != "texturemiddle"}
        front.update(texturetop=self.upper, texturebottom=self.wall)
        front = laid(front, near, far, ("offsetx_bottom",))
        back = {k: v for k, v in wside.items() if k != "texturemiddle" and not k.startswith("offsetx")}
        back.update(texturetop=self.upper, texturebottom=self.wall)
        back = laid(back, far, near, ("offsetx_bottom",))
        sides.append(front)
        door = dict(v1=vert(near), v2=vert(far), sidefront=len(sides) - 1)
        sides.append(dict(back, sector=None))           # (the wing's sector, set below)
        door.update(sideback=len(sides) - 1, twosided=True, dontpegtop=True, dontpegbottom=True, **self.flags)
        back_at, back_sector = len(sides) - 1, wside["sector"]
        lines += pieces + [door]
        # the wing's records after the plain level's: its vertices at a and b are the plain level's
        nv, ns, nsec = len(verts), len(sides), len(psec)
        wmap = {}
        for k, v in enumerate(wv):
            wmap[k] = vert(v) if v in (a, b) else None
        for k, v in enumerate(wv):
            if wmap[k] is None:
                verts.append(v)
                wmap[k] = len(verts) - 1
        for j, ld in enumerate(wl):
            if j == mine[0]:
                continue
            ld = dict(ld, v1=wmap[ld["v1"]], v2=wmap[ld["v2"]])
            for k in ("sidefront", "sideback"):
                if k in ld:
                    ld[k] += ns
            lines.append(ld)
        sides += [dict(s, sector=s["sector"] + nsec) for s in ws]
        sides[back_at]["sector"] = back_sector + nsec
        lines = [ld for ld in lines if ld is not None]
        used = {ld[k] for ld in lines for k in ("sidefront", "sideback") if k in ld}
        # the wing's side of its own line a-b is used by no line now: take it out, renumbering what follows
        gone = ns + wl[mine[0]]["sidefront"]
        assert gone not in used, "the wing's own side at the doorway is still used"
        sides = sides[:gone] + sides[gone + 1:]
        for ld in lines:
            for k in ("sidefront", "sideback"):
                if k in ld and ld[k] > gone:
                    ld[k] -= 1
        assert {ld[k] for ld in lines for k in ("sidefront", "sideback") if k in ld} == set(range(len(sides))), \
            "every side used by a line, once"
        return verts, lines, sides, psec + wsec, pth + wth


def level17(wadf, xl):
    """MAP17 for the classic package: the plain level (tools/map_dispatch.py, imported afresh with the Institute's maps
    before it in tools/build.py's order: plain_level), finished by its look, and the wing joined to it (_Joined).
    tools/classic.py levels(): MAP17."""
    import classic as C
    w = WINGS["MAP17"]
    D = plain_level(("map_institute1", "map_institute2", "map_institute3", "map_institute4", "map_institute5",
                     "map_institute6", "map_dispatch"))
    assert D.LOOK == LOOK, ("the wing is drawn in the Institute's look 3; MAP17 is built in", D.LOOK)
    notes = [same_as_plain("MAP17", D.m), proof_kept("MAP17", D.PUZZLE)]
    plain = D.m                                    # (look17.apply's: nothing may be added to it)
    old = len(plain.polys)
    x1, y1, x2, y2 = WING17
    # the doorway: in the dispatch wing's north wall, clear of its corners; nothing hung there, nothing stands by it
    (a, b), out = w["door"], w["out"]
    lo, hi = sorted((a[0], b[0]))
    assert a[1] == b[1] == y2 and out == (0, 1) and a == (lo, y2), "the doorway is in the wing's north wall, a its west end"
    assert hi - lo == 128 and lo - x1 >= 64 and x2 - hi >= 64, ("the doorway's clearances", lo, hi)
    hung = [k for k, v in plain.lineprops.items() if v.get("mid") and all(p[1] == y2 for p in k)
            and max(p[0] for p in k) > lo - 32 and min(p[0] for p in k) < hi + 32]
    near = [t for t in plain.things if t["y"] >= y2 - 96 and lo - NEAR17 < t["x"] < hi + NEAR17]
    assert not hung and not near, ("something hangs or stands by the doorway", hung, near)
    # the wing's own map: the opening (MAP17's own way: ajarmap.opening, as I1.opening without its look's `over`,
    # which the joined line carries) and the lead
    W = Map()
    W.align |= gfx_institute.ALIGNED
    ajarmap.opening(W, a, b, out, 0)
    c, d = (a[0], a[1] + OPEN), (b[0], b[1] + OPEN)
    lay = {"offsety": (WALL_H - LEAD17["ceil"]) % WALL_H}           # (the walls' foot on the floor: level13's way)
    W.line(c, d, upper=T("CO"), lower=T("CO"), dontpegtop=True, dontpegbottom=True, sideuser=lay)
    dx, dy = w["at"]
    p, q = mouth(w["part"], dx, dy)                                    # (1824, 1024) to (1952, 1024): the lab's seam
    assert {p, q} == {(lo, p[1]), (hi, p[1])} and p[1] > c[1], ("the lead straight north to the mouth", p, q)
    poly = rect(lo, c[1], hi, p[1])
    W.sector(poly, floor=0, ceil=LEAD17["ceil"], light=LEAD17["light"], wall=T("CO"), ftex=T("FC"), ctex=T("KC"))
    for e, f in zip(poly, poly[1:] + poly[:1]):
        if {e, f} != {c, d}:                            # (the opening's face has its own; the mouth's laid too)
            W.line(e, f, sideuser=lay)
    # the wall it is cut into, as look17 left it: the wing's CO, laid by where it is; the sign drawn on that wall
    wall = T(w["wall"])
    sign = sign_of(w["part"], a, b, out, w["wall"])
    # the part, north of everything of MAP17's
    marks = len(NOTES)
    piece = part(wadf, xl, w["part"], dx, dy, number=w["number"])
    shut = NOTES[marks:]
    top = max(v[1] for poly in plain.polys for v in poly)
    assert top == y2 and min(v[1] for v in piece.verts if v is not None) == p[1] > y2 + OPEN, ("the part north of MAP17", top)
    assert not any(s.get("special", 0) & 1024 or s.get("secret") for s in piece.sectors if s is not None), \
        "a secret in the wing (MAP17 counts three)"
    # the find, at block 25's west foot
    found = []
    for kind, x, y in FINDS17:
        s = piece.sector_at((x + dx, y + dy))
        assert s == 24 and x + 20 <= BLOCK25[0] - 32, ("the find in the canteen at block 25's foot", x, y, s)
        close = [t for t in piece.things if t is not None and math.dist((t["x"], t["y"]), (x + dx, y + dy)) < 40]
        assert not close, ("the find clear of the canteen's things", close)
        piece.add_thing(kind, x, y)
        found.append(f"Doom's {kind} at ({x + dx}, {y + dy})")
    # none of the plain level's monsters or ambushes in the lead or the part (the part's own: part() asserts): what lives
    # there is the wing's own, below
    def in_wing(t):
        return (lo <= t["x"] <= hi and y2 <= t["y"] <= p[1]) or piece.sector_at((t["x"], t["y"])) is not None
    lodgers = [t for t in plain.things if (t["type"] in C.MONSTER_TYPES or t["type"] == ajarmap.AMBUSH_T) and in_wing(t)]
    assert not lodgers, ("the plain level's monsters in the wing", lodgers)
    # --- the wing alive ("the wings alive" above): BLUE, the residents, the ambush on BLUE, the supplies
    gallery, canteen = {40, 41, 103, 104, 105}, {24}
    walls = walls_w(piece)
    taken = solids_w(piece)
    mouths = (((lo + hi) / 2, y2), ((p[0] + q[0]) / 2, p[1]))          # the doorway's middle, the gallery's mouth's
    bx, by, bang = BLUE17
    stand_w("BLUE", bx, by, 20, lambda v: piece.sector_at(v) in canteen, walls, taken, margin=32)
    face = BLOCK25[1] + dy - by
    assert bang == 270 and BLOCK25[0] + dx < bx < BLOCK25[2] + dx and 32 + 20 <= face <= 64, \
        ("BLUE at block 25's south foot, parallel to it, its face to the south", BLUE17, face)
    rows, placed = [], []
    for kind, x, y, ang in RESIDENTS17:
        r = RADIUS_W[kind]
        where = gallery if y < 2560 and x >= 1728 else canteen
        stand_w(NAME_W[kind], x, y, r, lambda v, where=where: piece.sector_at(v) in where, walls, taken)
        assert all(math.dist((x, y), m0) > FAR_W for m0 in mouths), ("a resident by the wing's mouth", kind, x, y)
        if ang is None:
            ang = round(math.degrees(math.atan2(CANTEEN17_IN[1] - y, CANTEEN17_IN[0] - x))) % 360
        placed.append(dict(x=x, y=y, type=kind, angle=ang, ambush=True))
    for t, s in zip(placed, thinned_w(plain.things, placed)):
        W.thing(t["x"], t["y"], t["type"], angle=t["angle"], ambush=True, skill=s)
        rows.append((t["type"], s))
    # the ambush, counted on from the level's own (ajarmap.ambush: W.ambushers), so theirs is thinned as it was
    W.ambushers = plain.ambushers
    first = plain.ambushers + 1
    for kind, after, spots, ang in AMBUSH17:
        for x, y in spots:
            stand_w(f"{NAME_W[kind]} (ambush)", x, y, RADIUS_W[kind], lambda v: piece.sector_at(v) in gallery | canteen,
                    walls, taken)
        if ang is None:
            ang = round(math.degrees(math.atan2(by - spots[0][1], bx - spots[0][0]))) % 360
        ajarmap.ambush(W, 10 + ajarmap.BLUE, kind, *spots, angle=ang, after=after)
    came = [(t["args"][1], t["skill"]) for t in W.things if t["type"] == ajarmap.AMBUSH_T]
    for kind, x, y in SUPPLIES17:
        assert piece.sector_at((x, y)) in gallery | canteen, ("a supply out of the wing", kind, x, y)
        W.thing(x, y, kind)
    # BLUE's one thing record moved (the plain level's records are otherwise as look17 left them); the doorway open to
    # monsters
    moved = []
    own = _Joined(plain, W, (a, b), sign, wall, plain.align,
                  things=lambda th: moved.append(door_moved_w(th, ajarmap.BLUE, BLUE17_OLD, (bx, by), bang)))
    own.parts()
    A, B, _, _ = own.split
    assert (A, B) == ((x1, y2), (x2, y2)), ("the wing's north wall is one line, west to east, as built", A, B)
    before, after = plain.parts()[4], own.parts()[4]
    assert len(moved) == 1 and len(after) == len(before) + len(W.things) and \
        [k for k in range(len(before)) if before[k] != after[k]] == moved, "the plain level's things changed but BLUE"
    # the budget: not below the plain level's (ammunition's damage, health picked up, each against monsters' health)
    finds = [dict(x=x + dx, y=y + dy, type=kind) for kind, x, y in FINDS17]
    was = budget_w(plain.things, plain._skills())
    now = budget_w(plain.things + W.things + finds, plain._skills() + W._skills() + [1] * len(finds))
    assert now["ratio"] >= was["ratio"] and now["cure"] >= was["cure"], ("the budget", was, now)
    notes.append(wing_apart(own, old, [piece], (a, b)))
    notes += shut
    notes += [f"MAP17's wing: the doorway {a}-{b} ({hi - lo} wide, 96 high, AJTRIM, {sign} (GALLERY) over it on the wing's "
              f"{wall}, open to monsters; {lo - x1} of wall to the west corner, {x2 - hi} to the east); the wing's north "
              f"wall (line {A}-{B}) split at its jambs; the lead x {lo}..{hi}, y {c[1]}..{p[1]}, {LEAD17['ceil']} high, "
              f"light {LEAD17['light']}; the gallery and the canteen at + ({dx}, {dy}); the find at block 25's west "
              f"foot (id's 4 shells' place): {'; '.join(found)}",
              f"MAP17's wing alive: BLUE moved from {BLUE17_OLD} (angle 0, the dispatch wing) to ({bx}, {by}) angle {bang} "
              f"(block 25's south foot); residents (deaf) {by_skill_w(rows)}; the ambush on BLUE (cause "
              f"{10 + ajarmap.BLUE}, ambushers {first}.. after the level's {first} own) {by_skill_w(came)}; supplies "
              + ", ".join(f"{k} at ({x}, {y})" for k, x, y in SUPPLIES17)
              + f"; budget (skill 3) plain hp {was['hp']}, ammunition {was['dmg']} (x{was['ratio']:.3f}), heal {was['heal']} "
              f"({was['cure']:.4f} a hp); classic hp {now['hp']}, ammunition {now['dmg']} (x{now['ratio']:.3f}), heal "
              f"{now['heal']} ({now['cure']:.4f} a hp)"]
    piece.notes += notes
    return [piece], own


# --- MAP20 "High Water" with the cistern ---------------------------------------------------------------------------------
# PLAN.md, "MAP20: the cistern, as built" (point 5 of "Which part where"). In the classic package only: the plain MAP20
# (tools/map_highwater.py, imported afresh: plain_level) with a doorway in the pump house's north wall, a short stair
# of ours and the cistern of MAP27's eve. Not a WINGS entry: WINGS hangs an Institute sign over its doorway (SIGNS,
# AJIQ...), and this doorway is one of MAP20's own (map_highwater.opening: 32 deep, 96 high, the level's trim) in the
# level's look, with a plate in the level's manner over it (gfx_highwater.supply, SUPPLY20).
# The place: the coal dock's music box (map_highwater._SECOND_BOX: x 2368.., y 1408..1760) stands north-east, and the
# cistern reaches 600 east of its mouth, so the mouth's east end can be at x 1728 at most (its pool's east edge then
# x 2328, 40 short of the box); the doorway, 32 from the pump house's west wall (x 1792..1920), is east of that: the
# stair goes north one step, turns west on a landing and goes north again down its last step to the mouth.
DOOR20 = ((1792, 768), (1920, 768))      # the doorway's mouth in the pump house's north wall (map_highwater.PH: y 768)
AT20 = (3136, -128)                      # the cistern: MAP10's (x, y) at (x + 3136, y - 128): x 1216..2328, y 1024..2048
OPEN20 = 32                              # the doorway's depth (the level's own openings)
CEIL20, LIGHT20 = 232, 192               # the stair's ceiling (the look's PU walls are 192: whole at the last step);
                                         # its light between the pump house's 180 and the cistern's walk's 208
# the stair behind the doorway, in the order walked: (polygon, floor), the last at id's 117's 40 (CISTERN_STEPS) with
# the mouth as its north edge and its west wall splayed out to the mouth's west end. Walking monsters take it
# (2026-12-11; until then two steps of 16, each 32 deep, under the doorway, and a last step 48 deep at its east end: a
# monster wider than 32 stood over three floors 32 apart, and Doom refuses a drop or a climb of more than 24 under a
# thing's box, so none came through): one step of 24, 64 deep, so that nothing 60 wide stands on the opening (104)
# and the landing at once; the last step takes a notch of the landing (x 1600..1728, y 960..992), so that it is 80
# deep at the least and nothing 60 wide stands on the landing and the walk at once. The landing is an L: its south
# part (y 864..960) whole, its east part (x 1728..1920, y 960..992) under the pipes (PIPE20). STAIR20_RULE: asserted.
STEPS20 = (
    (rect(1792, 800, 1920, 864), 80),
    ([(1600, 864), (1600, 960), (1728, 960), (1728, 992), (1920, 992), (1920, 864)], 56),     # the landing: the turn west
    ([(1600, 960), (1576, 1080), (1728, 1040), (1728, 960)], 40),        # the last step: north to the mouth
)
LANDING20 = 1                            # (STEPS20's landing)
STAIR20_RULE = (60, 24, 4, 64)           # no box this wide stands over floors more than this apart (Doom's step and
                                         # drop); sampled on a grid of this, the walk to this beyond the mouth
SUPPLY20_NAME = "AJVSUPLY"               # the plate (gfx_highwater.make draws it with MAP20's pictures)
SUPPLY20 = dict(kind="sign", w=128, base="AJVPH", shift=1792 % 64, words=("INSTITUTE", "SUPPLY"), head=200)
FINDS20 = ((MEDIKIT, -1496, 1278), (BOX_OF_SHELLS, -1456, 1278))      # MAP10's: on the walk 119 by the foot of the stair
FIND20_SECTOR = 119                      # (until the wing was alive they lay on 122, id's megasphere's place)
# The wing alive (2026-12-11; "the wings alive" above), the built map's coordinates. GREEN leans on the walk at the
# pool's edge before the pool's north pier (the three piers all stand in the pool, none on the walk: the one by the
# walk's north tip is the furthest from the mouth), 40 off the edge, facing the mouth: seen across the walk from the
# foot of the stair. In the plain level it leans in the pump house at (2208, 384), angle 180. The measure's places are
# the frames', never where a door leans, and the cistern has no frame: its pool stays still water with no rule.
GREEN20_OLD = (2208, 384)
GREEN20 = (1818, 1598, 253)              # (253: toward the mouth's middle)
MOUTH20 = (1652, 1060)                   # the middle of the cistern's mouth (id's 117), what the residents face
# residents (deaf): (kind, x, y): three imps on the walk along the pool's edge, two spectres standing in the pool, a
# chaingunner at the walk's far end (its north tip); each facing the mouth
RESIDENTS20 = (
    (IMP_W, 1580, 1424), (IMP_W, 1700, 1504), (IMP_W, 2000, 1560),
    (SPECTRE_W, 1500, 1700), (SPECTRE_W, 2232, 1520),          # (clear of the way across the pool to door 140)
    (CHAINGUNNER_W, 1952, 1688),
)
# the ambush on GREEN first taken (cause 10 + GREEN), after the level's own (four imps and two hell knights in the pump
# house): (kind, after, spots): two cacodemons over the pool, then two demons on the stair's landing, the way back,
# facing the last step he comes up by
AMBUSH20 = (
    (CACO_W, 0, ((1460, 1620), (1850, 1740))),
    (DEMON_W, 3, ((1720, 920), (1860, 936))),
)
LANDING20_UP = (1664, 1000)              # the last step, what the landing's demons face
# supplies on the walk by the foot of the stair (the find moved there, FINDS20, and these), what budget_w asks for
SUPPLIES20 = ((BOX_OF_SHELLS, 1720, 1150), (STIMPACK_W, 1600, 1200), (STIMPACK_W, 1760, 1150),
              (ROCKETS_W, 1680, 1200),           # (the box of rockets: budget_w's, ammunition x1.999 the plain level's)
              (2007, 1640, 1200))                # (a clip: the same, x2.105 since the walkway's rifle and shells, 2026-12-26)
# the nook a counted secret: id's megasphere's place on 122 (MAP27's AFTER has id's megasphere there), the secret on 122
MEGA20 = (MEGASPHERE_W, -1824, 1248)     # MAP10's
SECRET20_SECTOR = 122
# the eve's pump-room pipes (eve27.pipe_run, as the cistern's walk has them) along the landing's north and east walls:
# the supply main, from the wall over the stair's head to the wall by the last step; the feed's underside RUN_Z["walk"]
# over the landing's floor, as on the walk; the water against the walls' order (from the works toward the cistern)
PIPE20 = dict(lines=(((1728, 992), (1920, 992)), ((1920, 992), (1920, 864))), start=12, end=12, flow=-1,
              valves=((1, 64),), flows=((0, 96),))


class _Records:
    """Ajar's own map for classic.records() as a udmf.Map's whole records: its parts() are those of its TEXTMAP, read
    back. MAP20's map has a chunk (the left-handed bath, tools/lefthand.py) and joins, which Map.textmap() puts in and
    Map.parts() does not, and classic.records() takes an own map's parts()."""

    def __init__(self, text):
        import re
        out = dict(vertex=[], linedef=[], sidedef=[], sector=[], thing=[])
        field = re.compile(r'(\w+)=("(?:[^"\\]|\\.)*"|[^;]*);')
        for ln in text.splitlines()[1:]:
            kind, body = ln.split("{", 1)
            assert body.endswith("}"), ln
            d = {}
            for k, v in field.findall(body[:-1]):
                if v in ("true", "false"):
                    d[k] = v == "true"
                elif v.startswith('"'):
                    d[k] = v[1:-1]
                elif any(c in v for c in ".eE"):
                    d[k] = float(v)
                else:
                    d[k] = int(v)
            out[kind].append(d)
        self.records = ([(d["x"], d["y"]) for d in out["vertex"]], out["linedef"], out["sidedef"], out["sector"],
                        out["thing"])

    def parts(self):
        return copy.deepcopy(self.records)


def dress20(things):
    """The landing's pipes (PIPE20), written with the part's piece. Returns the parts' places (x, y)."""
    import eve27 as E
    d = E.Dress(_Walls(things))
    d.row = "MAP20"
    kept, was = len(E.RUNS), len(things)
    lines = [d.p.wall(a, b) for a, b in PIPE20["lines"]]
    E.pipe_run(d, "MAP20's landing", lines, E.B.RUN_Z["walk"], start=PIPE20["start"], end=PIPE20["end"],
               flow=PIPE20["flow"], valves=PIPE20["valves"], flows=PIPE20["flows"])
    del E.RUNS[kept:]                                                # (MAP27's list: the notes of its own runs)
    return [(t["x"], t["y"]) for t in things[was:]]


def level20(wadf, xl):
    """MAP20 for the classic package: the plain level (tools/map_highwater.py, imported afresh: plain_level; its
    measure and checks run again as it is made, on the plain map) and the wing. tools/classic.py levels(): MAP20."""
    import classic as C
    H = plain_level(("map_institute1", "map_clockdept", "map_highwater"))
    assert H.LOOK == LOOK, ("the wing is drawn in the Institute's look 3 and the plate in MAP20's: MAP20 is built in", H.LOOK)
    m = H.m
    notes = [same_as_plain("MAP20", m)]
    plain = m.textmap("MAP20")
    assert C.textmap([], _Records(plain)) == plain, "MAP20's records do not come back whole from its TEXTMAP"
    notes.append(f"MAP20: no PUZZLE; its measure ran again on the plain map as it was made ({len(H.MEASURE)} lines, no "
                 "problem: a problem stops the build) and its records come back whole from its TEXTMAP")
    old = len(m.polys)
    things0, skills0, records0 = copy.deepcopy(m.things), m._skills(), _Records(plain).records[4]     # (the plain level's)
    # --- the doorway: one of the level's own, in the pump house's plain north wall
    (a, b) = DOOR20
    x1, x2 = a[0], b[0]
    px1, py1, px2, py2 = H.PH
    assert a[1] == b[1] == py2 and x2 - x1 == 128 and x1 - px1 >= 32 and px2 - x2 >= 32, ("the doorway", DOOR20, H.PH)
    for key in m.lineprops:
        p, q = tuple(key)
        assert not (p[1] == q[1] == py2 and max(p[0], q[0]) > px1 and min(p[0], q[0]) < px2), \
            ("the pump house's north wall has a line of its own already", p, q, m.lineprops[key])
    near = [(t["type"], t["x"], t["y"]) for t in m.things
            if math.dist((min(max(t["x"], x1), x2), py2), (t["x"], t["y"])) < 64]
    assert not near, ("things of the level's within 64 of the doorway", near)
    H.opening((x1, py2, x2, py2 + OPEN20), H.PH_Z)
    door_sector = len(m.polys) - 1
    head = H.PH_Z + 96
    assert SUPPLY20["head"] == head and SUPPLY20["w"] == x2 - x1 and SUPPLY20["shift"] == _shift(a, b, (0, 1)), SUPPLY20
    base = H.WALLS[SUPPLY20["base"]]
    assert H.PUMP["wall"] == SUPPLY20["base"] and base["z0"] - base["H"] <= head and base["z0"] >= H.PH_Z + 288, base
    H.PICS[SUPPLY20_NAME] = dict(SUPPLY20, H=base["H"], z0=base["z0"])     # (the look's hook lays it as the level's)
    m.line(a, b, upper=SUPPLY20_NAME, exact=True)                    # (open to monsters: the wing alive)
    # --- the stair, in the Institute's pump-room look from its first step down
    dx, dy = AT20
    mA, mB = mouth("CISTERN", dx, dy)
    look = dict(wall=T("PU"), ftex=T("FP"), ctex=T("KP"))
    floors = {door_sector: H.PH_Z}
    for poly, floor in STEPS20:
        floors[m.sector(poly, floor=floor, ceil=CEIL20, light=LIGHT20, **look)] = floor
    steps = list(floors)[1:]
    chain = [H.PH_Z] + [f for _, f in STEPS20]
    assert [u - v for u, v in zip(chain, chain[1:])] == [24, 24, 16] and chain[-1] == CISTERN_STEPS[-1], ("the steps", chain)
    last = STEPS20[-1][0]
    assert any((last[i], last[(i + 1) % len(last)]) == (mA, mB) for i in range(len(last))), ("the last step's mouth", mA, mB)
    assert STEPS20[0][0][0] == (x1, py2 + OPEN20) and STEPS20[0][0][3] == (x2, py2 + OPEN20), "the first step behind the doorway"
    # each wall hung from the stair's ceiling so that the picture's foot is on its own step's floor (as MAP27's eve lays
    # its walls: _lay); a riser shows the lower step's wall (lower-unpegged: from that step's ceiling), and so does the
    # wall over the doorway's head on the stair's side (upper-unpegged)
    hgt = _height(T("PU"))
    off = {k: (f + hgt - CEIL20) % hgt for k, f in floors.items()}
    polys = m._split()
    edges = {(e, f): k for k, poly in enumerate(polys) for e, f in zip(poly, poly[1:] + poly[:1])}
    risers = []
    for k in steps:
        for e, f in zip(polys[k], polys[k][1:] + polys[k][:1]):
            other = edges.get((f, e))
            if other is None:
                m.line(e, f, sideuser={"offsety": off[k]})
            elif other in floors:
                lower = k if floors[k] < floors[other] else other
                m.line(e, f, dontpegtop=True, dontpegbottom=True, sideuser={"offsety": off[lower]})
                risers.append((floors[other], floors[k]))
            else:
                raise AssertionError(("a step of the stair meets the map's sector", other, e, f))
    assert {frozenset(r) for r in risers} == {frozenset(r) for r in zip(chain, chain[1:])}, ("the risers", risers, chain)
    del H.LOOK_PROBLEMS[:]
    m.parts()                                                        # (the look's hook lays the walls, the plate)
    assert not H.LOOK_PROBLEMS, ("the look's hook", H.LOOK_PROBLEMS)
    # --- the part, and the find in id's nook
    piece = part(wadf, xl, "CISTERN", dx, dy, number=1)
    mline = PARTS["CISTERN"]["mouth"][0]
    walk = piece.sectors[piece.side_sector(mline, 0)]
    mouth_floor = walk["heightfloor"]
    assert 0 < chain[-1] - mouth_floor <= 24, ("id's step down from the last step onto the walk", chain[-1], mouth_floor)
    # the riser at the mouth (id's 117 seen from the walk: its lower face, there only because of our seam) laid as the
    # stair's risers and the walk's walls: lower-unpegged, so that it shows the rows of the walls beside it at its
    # height (the look's foot, the black tiles), not PU's cream band from its top
    l117 = piece.lines[mline]
    front = piece.sides[l117["sidefront"]]
    assert front.get("texturebottom") == T("PU") and front.get("offsety", 0) == (mouth_floor + hgt - walk["heightceiling"]) % hgt, \
        ("the mouth's front side is no longer laid as the walk's walls", front, walk)
    l117["dontpegbottom"] = True
    found = []
    for kind, x, y in FINDS20:
        s = piece.sector_at((x + dx, y + dy))
        assert s == FIND20_SECTOR, ("the find on the walk", x, y, s)
        piece.add_thing(kind, x, y)
        found.append(f"Doom's {kind} at ({x + dx}, {y + dy})")
    # the nook a counted secret: id's megasphere's place on 122, the secret on 122 (the dais's top, 48)
    kind, x, y = MEGA20
    top = piece.sectors[SECRET20_SECTOR]
    assert piece.sector_at((x + dx, y + dy)) == SECRET20_SECTOR and top["heightfloor"] == 48 and not top.get("special"), \
        ("the megasphere on the dais's top, no special there yet", top)
    piece.add_thing(kind, x, y)
    piece.set_sector(SECRET20_SECTOR, special=1024)
    found.append(f"a megasphere at ({x + dx}, {y + dy}) on {SECRET20_SECTOR}, a counted secret")
    # --- the landing's pipes, on its east part (the L's: x 1728..1920, y 960..992 and its south part's east end)
    land = STEPS20[LANDING20][0]
    lx1, ly1, lx2, ly2 = min(v[0] for v in land), min(v[1] for v in land), max(v[0] for v in land), max(v[1] for v in land)
    placed = dress20(piece.things)
    assert placed and all(in_poly_w((x, y), land) for x, y in placed), ("the pipes on the landing", placed)
    # --- walking monsters take the stair (STAIR20_RULE)
    notes.append(stair_w(m, floors, piece, (mA, mB), mline, walk, door_sector))
    # --- what the level computes does not know the wing: no sector of it in a music box (the second half's, the dock's,
    # beyond the sluice), no tag, no line special or id, no monster or ambush spot
    def bbox(pts):
        xs, ys = [v[0] for v in pts], [v[1] for v in pts]
        return min(xs), min(ys), max(xs), max(ys)
    boxes = H._MUSIC_BOX + H._SECOND_BOX
    wing = [(f"own {k}", bbox(m.polys[k])) for k in range(old, len(m.polys))]
    pts = {}
    for l in piece.lines:
        for k in ("sidefront", "sideback"):
            if l is not None and k in l:
                pts.setdefault(piece.sides[l[k]]["sector"], []).extend((piece.verts[l["v1"]], piece.verts[l["v2"]]))
    assert set(pts) == set(PARTS["CISTERN"]["secs"]), sorted(pts)
    wing += [(f"the cistern's {i}", bbox(v)) for i, v in sorted(pts.items())]
    for what, (bx1, by1, bx2, by2) in wing:
        for r in boxes:
            assert not (bx1 < r[2] and r[0] < bx2 and by1 < r[3] and r[1] < by2), ("a sector of the wing in a music box", what, r)
    assert all(not m.sectors[k]["id"] and not m.sectors[k]["special"] for k in range(old, len(m.polys))), "a tag in the wing"
    own = bbox([v for k in range(old, len(m.polys)) for v in m.polys[k]])
    for key, props in m.lineprops.items():
        if all(own[0] <= v[0] <= own[2] and own[1] <= v[1] <= own[3] for v in key):
            assert not any(k in props for k in ("special", "id", "args")), ("a line special in the wing", key, props)
    wbox = bbox([v for _, bb in wing for v in (bb[:2], bb[2:])])
    inside = [t for t in things0 if wbox[0] <= t["x"] <= wbox[2] and wbox[1] <= t["y"] <= wbox[3] and t["y"] > py2]
    assert not inside, ("a thing of the plain level's in the wing", inside)
    assert not any(t["type"] in C.MONSTER_TYPES for t in piece.things if t is not None), "a monster of the part's in the wing"
    # --- the wing alive ("the wings alive" above): GREEN, the residents, the ambush on GREEN, the supplies; the level's
    # own things, placed after all of its own (the plain level's things, their order and so their thinning as they were)
    walk_s, pool_s = {119}, {127}
    walls = walls_w(piece)
    taken = solids_w(piece)
    mouths = (((x1 + x2) / 2, py2), MOUTH20)
    gx, gy, gang = GREEN20
    stand_w("GREEN", gx, gy, 20, lambda v: piece.sector_at(v) in walk_s, walls, taken, margin=32)
    assert gang == round(math.degrees(math.atan2(MOUTH20[1] - gy, MOUTH20[0] - gx))) % 360, ("GREEN faces the mouth", gang)
    moved = door_moved_w(m.things, ajarmap.GREEN, GREEN20_OLD, (gx, gy), gang)
    placed20 = []
    for kind, x, y in RESIDENTS20:
        where = pool_s if kind == SPECTRE_W else walk_s
        stand_w(NAME_W[kind], x, y, RADIUS_W[kind], lambda v, where=where: piece.sector_at(v) in where, walls, taken)
        assert all(math.dist((x, y), m0) > FAR_W for m0 in mouths), ("a resident by the wing's mouth", kind, x, y)
        ang = round(math.degrees(math.atan2(MOUTH20[1] - y, MOUTH20[0] - x))) % 360
        m.thing(x, y, kind, angle=ang, ambush=True)                  # (thinned by the level's own Map._skills)
        placed20.append(len(m.things) - 1)
    skills = m._skills()
    rows = [(m.things[i]["type"], skills[i]) for i in placed20]
    assert rows == list(zip([k for k, _, _ in RESIDENTS20], thinned_w(things0, [m.things[i] for i in placed20]))), \
        ("the residents thinned otherwise than the level's placed monsters", rows)
    first = m.ambushers + 1
    lwalls = list(zip(land, land[1:] + land[:1]))
    for kind, after, spots in AMBUSH20:
        for x, y in spots:
            if kind == DEMON_W:
                stand_w("a demon (ambush)", x, y, RADIUS_W[kind], lambda v: in_poly_w(v, land), lwalls,
                        [(px, py, 8) for px, py in placed] + [(o[0], o[1], o[2]) for o in taken if o[1] < 1024])
            else:
                stand_w(f"{NAME_W[kind]} (ambush)", x, y, RADIUS_W[kind], lambda v: piece.sector_at(v) in pool_s, walls, taken)
        ax, ay = LANDING20_UP if kind == DEMON_W else MOUTH20
        ang = round(math.degrees(math.atan2(ay - spots[0][1], ax - spots[0][0]))) % 360
        ajarmap.ambush(m, 10 + ajarmap.GREEN, kind, *spots, angle=ang, after=after)
    came = [(t["args"][1], t["skill"]) for t in m.things[len(things0):] if t["type"] == ajarmap.AMBUSH_T]
    for kind, x, y in SUPPLIES20:
        assert piece.sector_at((x, y)) in walk_s, ("a supply off the walk", kind, x, y)
        m.thing(x, y, kind)
    # the plain level's things: as they were but GREEN, their thinning as it was; the chunk's after them as they were
    assert m._skills()[:len(things0)] == skills0, "the plain level's things thinned otherwise"
    assert [k for k in range(len(things0)) if m.things[k] != things0[k]] == [moved], "the plain level's things changed but GREEN"
    records = _Records(m.textmap("MAP20"))
    after = records.records[4]
    k = len(records0) - len(things0)
    assert [i for i in range(len(things0)) if after[i] != records0[i]] == [moved] and after[len(after) - k:] == records0[len(things0):], \
        "the plain level's thing records changed but GREEN's"
    # the budget: not below the plain level's
    finds = [dict(x=x + dx, y=y + dy, type=kind) for kind, x, y in FINDS20 + (MEGA20,)]
    was = budget_w(things0, skills0)
    now = budget_w(m.things + finds, m._skills() + [1] * len(finds))
    assert now["ratio"] >= was["ratio"] and now["cure"] >= was["cure"], ("the budget", was, now)
    notes.append(wing_apart(m, old, [piece], DOOR20))
    notes.append(f"MAP20's wing: the doorway {a}-{b} (128 wide, {OPEN20} deep, the level's own; INSTITUTE SUPPLY over it "
                 f"({SUPPLY20_NAME}), open to monsters); the stair: {' '.join(map(str, chain))} (risers {len(risers)}), "
                 f"one step north, the landing an L in x {lx1}..{lx2}, y {ly1}..{ly2} (its pipes: {len(placed)} parts), the last "
                 f"step to the mouth {mA}-{mB}; its ceiling {CEIL20}, light {LIGHT20}; the cistern at + ({dx}, {dy}), "
                 f"its box {wbox}; no sector of the wing in a music box {boxes}; the find on the walk and the nook's "
                 f"secret: {'; '.join(found)}")
    notes.append(f"MAP20's wing alive: GREEN moved from {GREEN20_OLD} (angle 180, the pump house) to ({gx}, {gy}) angle {gang} "
                 f"(the walk at the pool's edge); residents (deaf) {by_skill_w(rows)}; the ambush on GREEN (cause "
                 f"{10 + ajarmap.GREEN}, ambushers {first}.. after the level's {first} own) {by_skill_w(came)}; supplies "
                 + ", ".join(f"{k} at ({x}, {y})" for k, x, y in SUPPLIES20)
                 + f"; budget (skill 3) plain hp {was['hp']}, ammunition {was['dmg']} (x{was['ratio']:.3f}), heal {was['heal']} "
                 f"({was['cure']:.4f} a hp); classic hp {now['hp']}, ammunition {now['dmg']} (x{now['ratio']:.3f}), heal "
                 f"{now['heal']} ({now['cure']:.4f} a hp)")
    piece.notes += notes
    return [piece], records


# --- MAP14 "On the Level" with the fitters' store and the Flip (the classic package only) ---------------------------
# PLAN.md, "The Flip in MAP14: the room in the fitters' store" (the design, 2026-12-11; its picks agreed), and "MAP14: the
# fitters' store with the Flip, as built". The store (PARTS["STORE"], the eve's fitters' shop) at + (DX14, DY14), south
# of the canteen. The way in: a squeeze in the canteen's west wall (empty hands only, no monster), FITTERS STORE over it
# on a plate lit by itself; a corridor of ours (the Institute's: CO, FC, KC, 160 high) west, south down the store's west
# side with a step west half way, east under the store and north into id's doorway 1. In the store: frame 102 near the
# north end of the south-west block's east face (id's line 328); the Flip (kind 20, YELLOW and PINK: ajarmap.flip)
# leaning round the corner, against the block's north face, on the way in. YELLOW's far side in closet 12's west wall;
# PINK's in a closet of ours behind bay 7, straight across the middle aisle from closet 12 (bay 7's bench off). Both are
# seen from the aisle through glass, closet 12's where the eve's open door 15 stood, ours in a strip 8 deep as door 15.
# In closet 12 a lever: it opens for good the cage in ours, whose brass bars face the glass (key 3 seen behind them, from
# the aisle and from the lever through both panes) and whose gate, a steel door with no handle (ajarmap.steel), faces
# PINK's far side; the gate is seen rising through the bars. Key 3 is the safe room's door's second lock (2 and 3: lock
# 46). The store lived in as every wing ("the wings alive"): residents, deaf; an ambush on key 3 in the store between
# him and the way out and in the canteen outside the squeeze; supplies. id's other two mouths shut by pictures of
# MAP14's own (low goods hatches: gfx_parts.hatch). All of it MAP14's copy of the store only: nothing of MAP27, its eve
# or the parts lab changes, and the plain package's MAP14 stays byte for byte (same_as_plain).
DX14, DY14 = -832, -3264                  # MAP10's (x, y) at (x - 832, y - 3264): the store x -512..1088, y -2304..-960


def at14(x, y):
    """MAP10's (x, y) in MAP14 (the store's offset)."""
    return (x + DX14, y + DY14)


START14 = (0, -840)                       # the plain level's start, facing north
CANTEEN14 = (-448, -896, 448, -160)
TABLES14 = ((-336, -720, -208, -592), (208, -720, 336, -592), (-336, -464, -208, -400), (208, -464, 336, -400))
# the squeeze: in the canteen's west wall, 48 wide, its middle 36 degrees off straight ahead from the start; the wall
# there free (nothing hangs, no frame, gap or button; RED's face, y -362..-298, is 42 under it)
SQUEEZE14 = ((-448, -256), (-448, -208))
SQUEEZE14_OUT = (-1, 0)
SQUEEZE14_LIT = 240                       # the plate over it lit by itself (the canteen is 190)
# RED leans 110 further south than in the plain level (x -400, y -330): there it stood between the start and the
# squeeze and hid the way in; here it is 45 degrees left of straight ahead from the start, the squeeze 36, apart on the
# screen. Still in the canteen, by its frame 101 (y -576..-512), clear of the table (x -336..-208, y -464..-400)
RED14 = ((-400, -330), (-400, -440))
# the corridor (one sector, 160 high): from the squeeze west (x -656..-464, y -320..-160), south (x -656..-528) to y -1120,
# a step west (x -784..-528, y -1248..-1120), south again (x -784..-656) to y -1856, east (y -1984..-1856) to x -160,
# and north (x -352..-224) to the store's mouth (id's doorway 1, y -1792)
CORRIDOR14 = [(-464, -160), (-656, -160), (-656, -1120), (-784, -1120), (-784, -1984), (-160, -1984), (-160, -1856),
              (-224, -1856), (-224, -1792), (-352, -1792), (-352, -1856), (-656, -1856), (-656, -1248), (-528, -1248),
              (-528, -320), (-464, -320)]
CORRIDOR14_CEIL, CORRIDOR14_LIGHT = 160, 176
LAY14 = {"offsety": (WALL_H - CORRIDOR14_CEIL) % WALL_H}
# the corridor's things (eve27's, as MAP13's corridor has them): shut doors of the Institute (MAP13's face AJIU300, on
# the 64s), the notice board with its bench, the fire point, SAFETY FIRST on the east run's end wall
SHUT14 = (((-528, -832), (-528, -896)), ((-656, -640), (-656, -576)), ((-656, -1600), (-656, -1536)))
NOTICE14 = (-656, -960)                   # on the first run's west wall: the board's and the bench's middle
FIRE14 = (-592, -1248)                    # on the step's south wall: the board's middle
END14 = ((-160, -1856), (-160, -1984), "safety")
# the plates (gfx_parts.make: gfx_institute2.bay_sign): over the squeeze on the canteen's side, on its far face
PLATES14 = {"AJIQ314S": ("EX", 0, 48, "FITTERS\nSTORE", 64), "AJIQ314C": ("CO", 16, 48, "CANTEEN", 64)}
# in the store (MAP10's coordinates)
FRAME14 = (328, 48)                       # frame 102: id's line 328, 48 along (y 1456..1520): see level14
FLIP14 = (1024, 1584, 90)                 # the Flip, leaning against the block's north face (y 1536), facing north
FAR14_YELLOW = (965, 16)                  # YELLOW's far side: closet 12's west wall (id's line 965), y 1760..1824
LEVER14 = (964, 8, 72)                    # the lever: closet 12's south wall (id's 964), x 968..904
LEVER14_TEX, LEVER14_SHIFT = "AJI14LV", 56     # (gfx_parts.make: the closet's wall CK, 56 into its 64 at the lever's start)
PANE12_LINE = 970                         # closet 12's side of door 15
# our closet (PINK's side), behind bay 7 (id's 1280..1344, y 1728..1856; its back, line 259, a seam into G)
BAY7, BAY7_BACK = (1280, 1728, 1344, 1856), 259
GLASS14 = (1344, 1728, 1352, 1856)        # as door 15: floor 8, ceiling 76; the pane on its east edge
SHOW14 = (1352, 1728, 1392, 1856)         # behind the pane, before the bars (no way in)
BARS14 = (1392, 1760, 1408, 1824)         # the cage's bars, the brass on the west edge
CAGE14 = (1408, 1744, 1456, 1840)         # the cage (key 3)
GATE14 = (1456, 1760, 1472, 1824)         # its gate (ajarmap.steel), the mouth on the east edge
FRONT14 = (1472, 1744, 1520, 1840)        # before the gate; PINK's far side in its east wall, y 1760..1824
KEY14 = (1432, 1792)
CLOSET_CEIL14, PANE_H14 = 136, 68         # (a far side needs 96; door 15's opening 8..76)
CAGE_TAG14 = 1410
LEVER14_ID, GATE14_ID, PANE12_ID, PANE14_ID = 1401, 1402, 1403, 1404
# finds where id hides one (closet 5: the soul sphere; 34: a cell pack, here a charge; 49: the berserk): Doom's thing,
# x, y, closet
FINDS14 = ((MEDIKIT, 1472, 2240, 5), (2047, 1440, 1344, 34), (BOX_OF_SHELLS, 832, 1344, 49))
# id's two mouths shut by MAP14's own pictures: low goods hatches (gfx_parts.hatch), not the squat double doors
HATCH14 = {("STORE", 280): "AJPQS280", ("STORE", 374): "AJPQS374"}
# the safe room's door: its two faces with the plates of keys 2 and 3 (gfx_institute.face)
SAFE14 = (((368, 928), (432, 928), (0, 1), "LB", "SAFE"), ((368, 944), (432, 944), (0, -1), "EV", ""))
for (_a, _b, _o, _p, _s), _n in zip(SAFE14, ("AJIU314S", "AJIU314T")):
    assert FACES.setdefault((LOOK, _p, _shift(_a, _b, _o), "23", _s), _n) == _n
# the store alive (MAP10's coordinates; id has zombiemen and sergeants on these spots on the hardest skills): residents
# (deaf), none within 300 of the store's mouth or the squeeze
RESIDENTS14 = [
    (IMP, 270, True, [(1184, 2016), (864, 2016)]),             # the north walk
    (IMP, 180, True, [(1760, 1632)]),                         # the east aisle
    (SERGEANT, 180, True, [(1440, 1568)]),                    # between the east blocks
    (SERGEANT, 90, True, [(1760, 1248)]),
    (DEMON, 90, True, [(1184, 1120)]),                        # the south walk
    (DEMON, 180, True, [(1760, 1120)]),
    (CHAINGUNNER, 225, True, [(1760, 2016)]),                 # the north-east corner
]
CORRIDOR14_RESIDENTS = [(SERGEANT, 270, (-720, -1184)), (IMP, 90, (-720, -1700))]     # (MAP14's coordinates)
# key 3 taken: in the store between him and the way out (the walk between the west blocks, the west aisle), then two
# demons; in the canteen outside the squeeze, facing it
AMBUSH14 = [
    (IMP, 0, 0, [(800, 1600), (930, 1620), (560, 1720)]),
    (DEMON, 0, 3, [(470, 1800), (640, 1900)]),
]
AMBUSH14_CANTEEN = [(SERGEANT, 180, 0, [(-280, -240), (-220, -320)]), (IMP, 180, 0, [(-360, -300)])]
SUPPLIES14 = [(STIMPACK, (1184, 1440)), (BOX_OF_SHELLS, (1200, 1600)), (MEDIKIT, (1800, 1900)), (MEDIKIT, (500, 2050))]
CORRIDOR14_SUPPLIES = [(STIMPACK, (-592, -560)), (BULLETS_BOX, (-592, -1060)), (STIMPACK, (-720, -1400)),
                       (BOX_OF_SHELLS, (-400, -1940))]

# The proofs (tools/build.py and tools/solvecheck.py prove CLASSIC_PUZZLES as "MAP14 classic" and "MAP14 store").
# The level: the plain PUZZLE (map_institute4) with the safe room's door locked "23", the squeeze both ways and key 3 in
# the store. `optional`: the store can be lost for good, and only once key 3 is held (the model, 2026-12-17: 386 of its
# 2294 states lose it, all with key 3): four doors and three frames, so that past VIOLET a door is always in hand. What
# is lost with it then is the store's residents, its supplies and its finds: no key but key 3, no frame, no counted secret
# (level14 asserts it).
CLASSIC14 = dict(
    start="canteen", goal="exit", names=ajarmap.NAMES, complete=True, optional=("store",),
    walk=[("top", "first"), ("first", "canteen"),
          ("first", "cashier", "1"), ("cashier", "first"),
          ("top", "safe", "23"), ("safe", "top"),
          ("canteen", "store", "", "squeeze"), ("store", "canteen", "", "squeeze")],
    keys={"1": "top", "2": "cold", "3": "store"},
    frames={101: "canteen", ajarmap.HOME: "car", ajarmap.HOME2: "first"},
    doors={
        ajarmap.RED: dict(home="car", lean="canteen"),
        ajarmap.GREEN: dict(home="cold", lean="first"),
        ajarmap.BLUE: dict(home="line", lean="cashier"),
        ajarmap.VIOLET: dict(home="line", lean="safe"),
    },
    home_chain=dict(frames=[ajarmap.HOME, ajarmap.HOME2], doors=[ajarmap.BLUE, ajarmap.VIOLET], level=1),
    lift=dict(car="car", floors=["canteen", "first", "top"], buttons={"canteen": (0, 2), "top": (1,)}),
)
# The store by itself (the solver does not model a Flip beside a lift): in by the squeeze with empty hands; the Flip in
# frame 102 opens onto YELLOW (closet 12: the lever, L) and PINK (our closet: the cage, open once L is thrown, key 3);
# out with key 3. 4 door actions with the Flip's pick-up (hung, down, hung again); whoever hangs it twice before the
# lever goes round once more.
STORE14 = dict(
    start="canteen", goal="out", complete=True, names={**ajarmap.NAMES, **ajarmap.FLIP_NAMES},
    walk=[("canteen", "store", "", "squeeze"), ("store", "canteen", "", "squeeze"),
          ("pink", "cage", "L"), ("cage", "pink"),
          ("canteen", "out", "3")],
    keys={"L": "yellow", "3": "cage"},
    frames={102: "store"},
    doors={ajarmap.FLIP_KEY: dict(flip=("yellow", "pink"), lean="store")},
)
CLASSIC_PUZZLES = {"MAP14": {"classic": CLASSIC14, "store": STORE14}}


def _own_spot(poly, x, y, r, what, solid=(), boxes=()):
    """(x, y) inside the own map's polygon `poly` with its radius r clear of its walls, of solid things and of `boxes`
    (x1, y1, x2, y2: what stands in it, a table)."""
    assert _inside((x, y), poly), (what, "not in its place", (x, y))
    for e, f in zip(poly, poly[1:] + poly[:1]):
        assert _seg_dist((x, y), e, f) >= r, (what, "a wall within its radius", (x, y), e, f)
    for sx, sy, sr in solid:
        assert math.dist((x, y), (sx, sy)) >= r + sr, (what, "in a solid thing", (x, y), (sx, sy))
    for x1, y1, x2, y2 in boxes:
        assert not (x1 - r < x < x2 + r and y1 - r < y < y2 + r), (what, "in a table", (x, y))


def _own_sides(p, i):
    """Line i of piece p with sides of its own (id's maps share some): returns (front, back)."""
    l = p.lines[i]
    out = []
    for k in ("sidefront", "sideback"):
        if k not in l:
            out.append(None)
            continue
        if sum(1 for o in p.lines if o is not None and l[k] in (o.get("sidefront"), o.get("sideback"))) > 1:
            p.sides.append(dict(p.sides[l[k]]))
            l[k] = len(p.sides) - 1
        out.append(p.sides[l[k]])
    return out


def dress14(things):
    """The corridor's things (eve27's actors, as corridor_things places MAP13's and MAP11's): the notice board with the
    bench under it on the first run's west wall, the fire point on the step's south wall, SAFETY FIRST on the east run's
    end wall. Returns what is in the way: (what, its reach out of its wall)."""
    import eve27 as E
    d = E.Dress(_Walls(things))
    d.row = "MAP14"
    kept = len(E.BODIES)
    x, y = NOTICE14
    nb = d.p.wall((x, y - 64), (x, y + 64))                         # (northward: its front is east, into the run)
    d.wall("noticeboard", nb, None, z=40, scale=70)
    E.furn(d, "bench", nb, None)
    fx, fy = FIRE14
    E.firepoint(d, d.p.wall((fx + 64, fy), (fx - 64, fy)), 64)      # (westward: its front is north)
    E.sign(d, END14[2], d.p.wall(END14[0], END14[1]), None)
    del E.BODIES[kept:]
    out = []
    for t in d.placed:
        if t["kind"] != "solid":
            continue
        reach = t["x"] + t["r"] - x if abs(t["x"] - x) < 64 and abs(t["y"] - y) <= 64 else t["y"] + t["r"] - fy
        out.append((f"{t['key'] or 'a block'} at ({t['x']:.0f}, {t['y']:.0f})", reach))
    return out


def level14(wadf, xl):
    """MAP14 for the classic package: the plain level (tools/map_institute4.py, imported afresh: plain_level), the
    squeeze, the corridor and the store with the Flip, key 3 and the safe room's second lock. tools/classic.py
    levels(): MAP14."""
    import classic as C
    I4 = plain_level(("map_institute1", "map_institute2", "map_institute3", "map_institute4"))
    assert I4.LOOK == LOOK, ("the store is drawn in the Institute's look 3; MAP14 is built in", I4.LOOK)
    notes = [same_as_plain("MAP14", I4.m), proof_kept("MAP14", I4.PUZZLE)]
    # the classic proof is the plain one with lock 2 made 2 and 3, the squeeze and key 3 in the store
    P = I4.PUZZLE
    walk = [("top", "safe", "23") if w == ("top", "safe", "2") else w for w in P["walk"]]
    assert walk != P["walk"] and CLASSIC14 == dict(P, walk=walk + [("canteen", "store", "", "squeeze"),
                                                                    ("store", "canteen", "", "squeeze")],
                                                    keys=dict(P["keys"], **{"3": "store"}), optional=("store",)), \
        "CLASSIC14 is not the plain PUZZLE with the store"
    plain_m = I4.m
    m = copy.deepcopy(plain_m)
    old = len(m.polys)
    first = len(m.things)
    m.align |= gfx_institute.ALIGNED
    used_ids = {v.get("id") for v in m.lineprops.values()} | {s.get("id") for s in m.sectors} | \
        {t.get("id") for t in m.things}
    assert not used_ids & {LEVER14_ID, GATE14_ID, PANE12_ID, PANE14_ID, CAGE_TAG14, 102, ajarmap.far_id(ajarmap.YELLOW),
                           ajarmap.far_id(ajarmap.PINK)}, "an id of the store's taken in MAP14"

    # --- the squeeze, its plates, the corridor -----------------------------------------------------------------------
    a, b = SQUEEZE14
    out = SQUEEZE14_OUT
    lo, hi = sorted((a[1], b[1]))
    assert a[0] == b[0] == CANTEEN14[0] and hi - lo == 48 and out == (-1, 0), "the squeeze in the canteen's west wall"
    mid = (a[0], (lo + hi) / 2)
    off = math.degrees(math.atan2(START14[0] - mid[0], mid[1] - START14[1]))
    assert 0 < off <= 45, ("the squeeze within 45 degrees of straight ahead from the start", off)
    hung = [sorted(k) for k, v in m.lineprops.items() if all(p[0] == a[0] for p in k)
            and max(p[1] for p in k) > lo - 32 and min(p[1] for p in k) < hi + 32]
    near = [t for t in m.things if a[0] <= t["x"] <= a[0] + 48 and lo - 48 <= t["y"] <= hi + 48
            and t["type"] in C.MONSTER_TYPES | {ajarmap.DOOR_T, ajarmap.FRAME_T}]
    assert not hung and not near, ("something hangs or stands at the squeeze", hung, near)
    (rx, ry), (nx, ny) = RED14
    reds = [t for t in m.things if t["type"] == ajarmap.DOOR_T and t["args"][1] == ajarmap.RED]
    assert len(reds) == 1 and (reds[0]["x"], reds[0]["y"]) == (rx, ry) and not reds[0]["args"][2], ("RED leaning", reds)
    _own_spot([(CANTEEN14[0], CANTEEN14[1]), (CANTEEN14[2], CANTEEN14[1]), (CANTEEN14[2], CANTEEN14[3]),
               (CANTEEN14[0], CANTEEN14[3])], nx, ny, 20, "RED", boxes=TABLES14)
    reds[0].update(x=nx, y=ny)
    notes.append(f"MAP14: RED leans at ({nx}, {ny}), not ({rx}, {ry}): there it hid the squeeze from the start")
    ajarmap.squeeze(m, a, b, out, 0)
    c, d = (a[0] + out[0] * 16, a[1]), (b[0] + out[0] * 16, b[1])
    for (p, q), o, (name, (wall, shift, w, words, oh)) in zip(((a, b), (c, d)), (out, (1, 0)), PLATES14.items()):
        assert (_shift(p, q, o), abs(p[1] - q[1])) == (shift, w), ("a plate's place in its wall", name, _shift(p, q, o))
    m.line(a, b, upper="AJIQ314S", dontpegtop=True, lit=SQUEEZE14_LIT, exact=True)
    m.line(c, d, upper="AJIQ314C", dontpegtop=True, sideuser=LAY14, exact=True)
    poly = CORRIDOR14
    m.sector(poly, floor=0, ceil=CORRIDOR14_CEIL, light=CORRIDOR14_LIGHT, wall=T("CO"), ftex=T("FC"), ctex=T("KC"))
    mp, mq = mouth("STORE", DX14, DY14)
    assert mp in poly and mq in poly and poly.index(mq) == poly.index(mp) - 1, ("the corridor ends at the mouth", mp, mq)
    assert any(e[0] == f[0] == c[0] and min(e[1], f[1]) <= lo and max(e[1], f[1]) >= hi
                          for e, f in zip(poly, poly[1:] + poly[:1])), "the corridor begins at the squeeze's far face"
    for e, f in zip(poly, poly[1:] + poly[:1]):
        if {e, f} != {mp, mq}:
            m.line(e, f, sideuser=LAY14)
    face = FACES[(LOOK, "CO", 0, "", "")]
    for p, q in SHUT14:
        o = (1, 0) if p[0] == -528 else (-1, 0)
        assert _shift(p, q, o) == 0 and abs(p[1] - q[1]) == 64 and any(
            e[0] == f[0] == p[0] and min(e[1], f[1]) <= min(p[1], q[1]) and max(e[1], f[1]) >= max(p[1], q[1])
            for e, f in zip(poly, poly[1:] + poly[:1])), ("a shut door on a wall of the corridor", p, q)
        m.cut(p, q)
        m.line(p, q, mid=face, sideuser=LAY14)

    # --- the store -----------------------------------------------------------------------------------------------------
    marks = len(NOTES)
    piece = part(wadf, xl, "STORE", DX14, DY14, number=1)
    shut = NOTES[marks:]
    assert not any(s.get("special", 0) & 1024 for s in piece.sectors if s is not None), "a secret in the store"

    def sec_of(x, y):
        return piece.sector_at(at14(x, y))

    # id's two other mouths: MAP14's goods hatches instead of the parts lab's double doors
    for key, name in HATCH14.items():
        got = [i for i, l in enumerate(piece.lines) if l is not None and "sideback" not in l
               and piece.sides[l["sidefront"]].get("texturemiddle") == MOUTHS[key]["name"]]
        assert len(got) == 1 and MOUTHS[key]["kind"] == "doors", (key, got)
        piece.sides[piece.lines[got[0]]["sidefront"]]["texturemiddle"] = name
        notes.append(f"MAP14: id's mouth {key[1]} shut by a goods hatch ({name}), not the lab's doors")
    # bay 7: its bench off (the eve's workbench, its tools and its solid blocks), its back a seam into our closet
    x1, y1, x2, y2 = BAY7
    off_bench = [i for i, t in enumerate(piece.things) if t is not None and x1 + 8 < t["x"] - DX14 <= x2
                 and y1 <= t["y"] - DY14 <= y2 and 20300 <= t["type"] < 20400]
    assert len(off_bench) >= 4, ("bay 7's bench", off_bench)
    for i in off_bench:
        piece.things[i] = None
    l = piece.lines[BAY7_BACK]
    assert (piece.verts[l["v1"]], piece.verts[l["v2"]]) == (at14(x2, y2), at14(x2, y1)) and "sideback" not in l
    sd = _own_side(piece, BAY7_BACK)
    sd["texturemiddle"] = T("AR")                     # (the bay's wall, not the eve's tool board, over the glass's head)
    _lay(piece, BAY7_BACK)
    piece.seam(BAY7_BACK, at14(x2, y2), at14(x2, y1))
    # closet 12: raised for a far side; glass in door 15's opening; YELLOW's far side; the lever
    assert sec_of(950, 1792) == 12 and piece.sectors[12]["heightfloor"] == 8
    piece.set_sector(12, heightceiling=CLOSET_CEIL14)
    for i, l in enumerate(piece.lines):
        if l is not None and "sideback" not in l and piece.side_sector(i, 0) == 12:
            _lay(piece, i)
    l = piece.lines[PANE12_LINE]
    assert (piece.side_sector(PANE12_LINE, 0), piece.side_sector(PANE12_LINE, 1)) == (12, 15)
    S15 = piece.sectors[15]
    assert S15["heightceiling"] - S15["heightfloor"] == PANE_H14 and S15["heightfloor"] == 8
    front, back = _own_sides(piece, PANE12_LINE)
    front["offsety"] = (8 + 160 - CLOSET_CEIL14) % 160          # (the closet's wall over the glass, laid as its walls)
    span = abs(piece.verts[l["v1"]][1] - piece.verts[l["v2"]][1])
    for sd in (front, back):
        sd.update(texturemiddle="AJPANE", scalex_mid=float(128 / span), scaley_mid=float(128 / PANE_H14))
    l.update(blocking=True, blockprojectiles=True, blockhitscan=True, id=PANE12_ID)
    piece.notes.append(f"line {PANE12_LINE}: glass (AJPANE) in door 15's opening, id {PANE12_ID}")
    line, at = FAR14_YELLOW
    piece.cut(line, at, ajarmap.far_id(ajarmap.YELLOW), 102, far_colour=ajarmap.YELLOW)
    line, f1, f2 = LEVER14
    lp = piece.split(line, f1, f2)[1]
    sd = piece.sides[piece.lines[lp]["sidefront"]]
    assert int(sd.get("offsetx", 0)) % 64 == LEVER14_SHIFT and not sd.get("offsetx_mid"), (sd, "the lever's place in its wall")
    sd.update(texturemiddle=LEVER14_TEX, offsetx=0)
    piece.set_line(lp, "Door_Open", CAGE_TAG14, 16)            # once, and it stays up (and the lever thrown)
    piece.lines[lp]["id"] = LEVER14_ID
    # frame 102: the north end of line 328 (y 1472..1536) is refused: the block's north wall runs along its stub's box
    line, at = FRAME14
    try:
        piece.cut_place(line, at + 16)
        raise AssertionError("frame 102 could stand at the north end of line 328 after all")
    except ValueError as e:
        why = str(e)
    piece.cut(line, at, 102, ajarmap.far_id(ajarmap.YELLOW))
    notes.append(f"MAP14: frame 102 cut into id's line {line} at {at} (MAP10's y {1408 + at}..{1408 + at + 64}): at "
                 f"{at + 16} {why}")
    # the finds
    found = []
    for kind, x, y, closet in FINDS14:
        assert sec_of(x, y) == closet, ("a find in its closet", x, y, sec_of(x, y))
        piece.add_thing(kind, x, y)
        found.append(f"Doom's {kind} in closet {closet} at {at14(x, y)}")

    # --- our closet behind bay 7: the glass, the bars, the cage, its gate, PINK's far side -----------------------------
    look = dict(wall=T("CK"), ftex=T("FC"), ctex=T("KC"))
    own = len(m.polys)
    for box, ceil, light in ((GLASS14, 8 + PANE_H14, 240), (SHOW14, CLOSET_CEIL14, 240), (BARS14, 96, 224),
                             (CAGE14, CLOSET_CEIL14, 224), (FRONT14, CLOSET_CEIL14, 224)):
        m.sector(rect(*at14(*box[:2]), *at14(*box[2:])), floor=8, ceil=ceil, light=light, **look)
    gx1, gy1, gx2, gy2 = GATE14
    ajarmap.steel(m, at14(gx2, gy1), at14(gx2, gy2), (-1, 0), 8, CAGE_TAG14)
    m.line(at14(gx2, gy1), at14(gx2, gy2), id=GATE14_ID)
    fx2 = FRONT14[2]
    ajarmap.recess(m, at14(fx2, 1760), at14(fx2, 1824), (1, 0), 8, ajarmap.far_id(ajarmap.PINK), 102,
                   far_colour=ajarmap.PINK)
    sx1, sy1, sx2, sy2 = SHOW14
    m.line(at14(sx1, sy1), at14(sx1, sy2), id=PANE14_ID, mid="AJPANE", midboth=True, blocking=True,
           blockprojectiles=True, blockhitscan=True, exact=True, midscale=(128 / (sy2 - sy1), 128 / PANE_H14))
    bx1, by1, bx2, by2 = BARS14
    m.line(at14(bx1, by1), at14(bx1, by2), mid="AJGRIL", midboth=True, blocking=True, wrapmidtex=True, exact=True)
    ajarmap.key(m, 3, *at14(*KEY14))
    # the closet's walls laid as the eve's (CK, 160 high: its foot on the floor); the glass's under its head
    for k in range(own, len(m.polys)):
        poly_k = m.polys[k]
        s = m.sectors[k]
        if s["wall"] != T("CK"):
            continue
        lay = {"offsety": (s["floor"] + 160 - s["ceil"]) % 160}
        for e, f in zip(poly_k, poly_k[1:] + poly_k[:1]):
            key = frozenset((e, f))
            if key not in m.lineprops:
                m.line(e, f, sideuser=lay)

    # --- the Flip, leaning on the way in, round the corner from frame 102 -----------------------------------------------
    fx, fy, fang = FLIP14
    solid = solids(piece)
    s = clear_spot(piece, *at14(fx, fy), 20, "the Flip", [], tall=ajarmap.DOOR_H)
    assert s == 0, ("the Flip in the hall", s)
    for sx, sy, sr in solid:
        assert math.dist(at14(fx, fy), (sx, sy)) - sr >= LEAN_CLEAR, ("the Flip near a solid thing", (sx, sy))
    for side in (1, -1):
        assert piece.sector_at(at14(fx + side * 31, fy)) == 0, "the Flip's face in a wall"
    ajarmap.flip(m, ajarmap.YELLOW, ajarmap.PINK, *at14(fx, fy), angle=fang)

    # --- the store alive; the corridor's residents and supplies; key 3's ambush ---------------------------------------
    placed = []
    rows = [(kind, ang, deaf, [at14(x, y) for x, y in spots]) for kind, ang, deaf, spots in RESIDENTS14]
    lodged = residents(m, piece, rows, solid, placed, "MAP14")
    smid = (c[0], (lo + hi) / 2)
    smouth = ((mp[0] + mq[0]) / 2, mp[1])
    for x, y, _ in placed:
        assert math.dist((x, y), smouth) >= FAR_W and math.dist((x, y), smid) >= FAR_W, ("a resident by a way in", x, y)
    things = len(piece.things)
    reach = dress14(piece.things)
    for what, r in reach:
        assert 128 - r >= 64, ("64 of free way past", what, r)
    csolid = [(t["x"], t["y"], t.get("arg2") or 16) for t in piece.things[things:] if t["type"] == 20302]
    for kind, ang, (x, y) in CORRIDOR14_RESIDENTS:
        r = RADIUS[kind]
        _own_spot(poly, x, y, r, f"a resident of the corridor ({KIND[kind]})", csolid)
        assert math.dist((x, y), smouth) >= FAR_W and math.dist((x, y), smid) >= FAR_W, ("a resident by a way in", x, y)
        m.thing(x, y, kind, angle=ang, ambush=True)
        placed.append((x, y, r))
    swaves = [(kind, ang, after, [at14(x, y) for x, y in spots]) for kind, ang, after, spots in AMBUSH14]
    spots = []
    for kind, ang, after, at in swaves:
        for x, y in at:
            clear_spot(piece, x, y, RADIUS[kind], f"MAP14: an ambusher ({KIND[kind]})", solid)
            for px, py, pr in placed + spots:
                assert math.dist((x, y), (px, py)) >= RADIUS[kind] + pr, ("an ambush spot in a monster", (x, y))
            spots.append((x, y, RADIUS[kind]))
        ajarmap.ambush(m, 3, kind, *at, angle=ang, after=after)
    canteen = [(CANTEEN14[0], CANTEEN14[1]), (CANTEEN14[2], CANTEEN14[1]), (CANTEEN14[2], CANTEEN14[3]),
               (CANTEEN14[0], CANTEEN14[3])]
    for kind, ang, after, at in AMBUSH14_CANTEEN:
        for x, y in at:
            _own_spot(canteen, x, y, RADIUS[kind], f"MAP14: an ambusher in the canteen ({KIND[kind]})", boxes=TABLES14)
            for px, py, pr in spots:
                assert math.dist((x, y), (px, py)) >= RADIUS[kind] + pr, ("an ambush spot in another", (x, y))
            spots.append((x, y, RADIUS[kind]))
        ajarmap.ambush(m, 3, kind, *at, angle=ang, after=after)
    supplies(m, piece, [(kind, at14(x, y)) for kind, (x, y) in SUPPLIES14], solid, "MAP14")
    for kind, (x, y) in CORRIDOR14_SUPPLIES:
        _own_spot(poly, x, y, 16, f"a pickup of the corridor ({kind})", csolid)
        m.thing(x, y, kind)

    # --- the safe room's door: locks 2 and 3 ------------------------------------------------------------------------
    for (p, q, o, wall, words), name in zip(SAFE14, ("AJIU314S", "AJIU314T")):
        props = m.lineprops[frozenset((p, q))]
        if words:
            assert props.get("special") == 13 and props.get("args") == (0, 24, 150, ajarmap.LOCK["2"]) and \
                props.get("id") == 301, ("the safe room's door as the plain level has it", props)
            m.line(p, q, args=(0, 24, 150, ajarmap.LOCK["23"]))
        else:
            assert props.get("special") == 12, ("the safe room's door free inside", props)
        m.line(p, q, upper=name)

    # --- what the level is: its own things as they were, the budget, apart from the map, nothing counted lost -------
    thinning_kept(m, plain_m, "MAP14")
    notes.append(budget_kept(reckon(plain_m, []), reckon(m, [piece]), "MAP14"))
    notes.append(skills_note(m, first, "MAP14's store, corridor and key 3's ambush"))
    lost_ok = {MEDIKIT, STIMPACK, BOX_OF_SHELLS, BULLETS_BOX, SHELLS, 2047} | set(KIND) | \
        {ajarmap.AMBUSH_T, ajarmap.DOOR_T, ajarmap.KEY_T["3"]}
    sbox = piece.bounds()
    inside = [t for t in m.things[first:] if sbox[0] <= t["x"] <= sbox[2] and sbox[1] <= t["y"] <= sbox[3]
              or _inside((t["x"], t["y"]), poly)]
    bad = [t for t in inside if t["type"] not in lost_ok] + \
        [t for t in piece.things if t is not None and t["type"] < 20000 and t["type"] not in lost_ok | {ajarmap.FRAME_T}]
    assert not bad, ("in the store or its corridor something not a monster, a supply or key 3 (lost with the store)", bad)
    assert not any(s.get("special") for s in m.sectors[old:]), "a sector special in the corridor or the closet (a secret?)"
    assert not any(s.get("special", 0) & 1024 for s in piece.sectors if s is not None), "a secret in the store"
    notes.append(wing_apart(m, old, [piece], (a, b)))
    for key, name in HATCH14.items():                  # (part() names the lab's picture; MAP14 shows its own)
        shut = [n.replace(MOUTHS[key]["name"], f"MAP14's own {name} (a goods hatch) instead") for n in shut]
    notes += shut
    notes.append(f"MAP14's store: the squeeze {a}-{b} in the canteen's west wall ({off:.0f} degrees off straight ahead "
                 f"from the start; FITTERS STORE over it, lit {SQUEEZE14_LIT}); the corridor {len(poly)} corners, "
                 f"{CORRIDOR14_CEIL} high, light {CORRIDOR14_LIGHT}, shut doors at {list(SHUT14)}, {len(reach)} solid "
                 f"blocks of the eve's things (free way past them {min(128 - r for _, r in reach):.0f}); the store at + "
                 f"({DX14}, {DY14}); bay 7's bench off ({len(off_bench)} things); finds: {'; '.join(found)}; residents "
                 f"{len(lodged)} in the store, {len(CORRIDOR14_RESIDENTS)} in the corridor; key 3's ambush "
                 f"{sum(len(w[3]) for w in AMBUSH14)} in the store, {sum(len(w[3]) for w in AMBUSH14_CANTEEN)} in the canteen")
    piece.notes += notes
    return [piece], m


# --- MAP23 "Sleeping Dogs" with MAP27's study as the keepers' specimen room THEN ---------------------------------------
# PLAN.md, "MAP23: the keepers' specimen room". The first part in a map with two times (ajarthen.Times): it lies in the
# THEN copy alone, west of the kennels' passage, at + (-1408, 1280) of NOW's coordinates, THEN + (0, -8192): MAP10's (0, 0)
# at (-1408, -6912), all multiples of 64. The plain level has a room there already, the stand-in (map_sleepingdogs,
# section 8): its sector is the map's last and its furniture the map's last things, so both are taken off a copy, and the
# corridor's west end is the edge the part's mouth is sewn to. The doorway, the door, the corridor, the light NOW, every
# thing before the stand-in's: the plain level's, checked (outside_kept). No WINGS row: the plate over the door is the
# house's own (dogs23, 10).
def _outside(m, first, room, box):
    """The map's records but the wing's: every line with a side in a sector before `first` or in the corridor and the
    doorway (up to `room`), its ends, flags and sides (their sector's own fields among them); and the other sectors'."""
    verts, lines, sides, sectors, _ = m.parts()

    def side(ld, k):
        if k not in ld:
            return None
        sd = dict(sides[ld[k]])
        i = sd.pop("sector")
        return (i, tuple(sorted(sd.items())), tuple(sorted(sectors[i].items())))
    out = set()
    for ld in lines:
        ss = [side(ld, k) for k in ("sidefront", "sideback")]
        if any(s and s[0] >= room for s in ss) or {verts[ld["v1"]], verts[ld["v2"]]} == set(box):
            continue
        flags = tuple(sorted((k, v) for k, v in ld.items() if k not in ("v1", "v2", "sidefront", "sideback")))
        out.add((verts[ld["v1"]], verts[ld["v2"]], flags, *ss))
    return out, sectors[:room]


def level23(wadf, xl):
    """MAP23 for the classic package: the plain level (tools/map_sleepingdogs.py, imported afresh: plain_level), its
    stand-in taken off and the study sewn on. tools/classic.py levels(): MAP23."""
    import spec23
    S = plain_level(("map_sleepingdogs",))
    W = S.SPEC_WING
    notes = [same_as_plain("MAP23", S.m)]
    m = copy.deepcopy(S.m)
    assert W["room"] == len(m.sectors) - 1, ("the stand-in is the map's last sector", W, len(m.sectors))
    del m.sectors[W["room"]:], m.polys[W["room"]:], m.things[W["things"]:]
    dx, dy = spec23.AT[0] + S.OFF[0], spec23.AT[1] + S.OFF[1]
    piece = part(wadf, xl, "STUDY", dx, dy, number=1)
    # lit as THEN's rooms are: steady, the floor at THEN's own light (id's blinking light over its middle taken off)
    piece.sectors[55]["lightlevel"] = S.t.light[1]
    piece.sectors[54].pop("special", None)
    # the study's things: G10's furniture came with the part; the row, the table, the page at their old places
    placed = spec23.furnish(m, S.OFF, stand_in=False)
    for t in placed:
        assert piece.sector_at((t["x"] + dx, t["y"] + dy)) in PARTS["STUDY"]["secs"], ("a thing outside the study", t)
    # the stand-in has the very same row (kind, key, place; the floors under them are each room's own)
    there = [(t["kind"], t["key"], t["x"], t["y"], t["z"]) for t in S.SPEC_PLACED]
    here = [(t["kind"], t["key"], t["x"], t["y"], t["z"]) for t in placed]
    assert there[len(there) - len(here):] == here, "the row is one row in both rooms"
    a, b = mouth("STUDY", dx, dy)
    was, now = (_outside(k, W["first"], W["room"], (a, b)) for k in (S.m, m))
    assert was == now, ("MAP23 outside the wing is not the plain level's", len(was[0] ^ now[0]))
    assert m.things[:W["things"]] == S.m.things[:W["things"]] and m._skills()[:W["things"]] == S.m._skills()[:W["things"]]
    door = tuple(S.t.then.P((S.SPEC_X[0], y)) for y in S.SPEC_Y)
    notes.append(wing_apart(m, W["first"], [piece], door))
    notes.append(f"MAP23's specimen room THEN: MAP27's study at + ({dx}, {dy}), its mouth {a}-{b} the end of the corridor behind "
                 f"the doorway {door[0]}-{door[1]}; {len(placed)} things of the row; outside the room the plain level's "
                 f"{len(was[0])} lines, {W['room']} sectors and {W['things']} things, field for field")
    piece.notes += notes
    return [piece], m
