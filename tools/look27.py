"""MAP27 "Vacant Possession": the eve's house in the Institute's look (PLAN.md, "MAP27: the eve wears the Institute's
look", "MAP27: the eve in the Institute's look (built 2026-12-05)"; on Refueling Base, "MAP27 on Refueling Base: stage 1
as built (2026-12-05)"). tools/map_vacant.py's eve_look() calls apply() on the eve's copy of Refueling Base (a
classic.Piece) and own_look() for the eve's rooms of Ajar's own map (the night room and its passage).

The house always was the Institute's: on the eve it wears MAP11's look 3, "Post Box" (tools/gfx_institute.py, names
AJI<part>3), room by room, on id's geometry. Only textures, flats, light and dressing things change; heights, lines'
specials, the puzzle's things, the doors and the frames do not. AFTER (Doom's time) and The Chasm (id's at both times)
are not touched. Stage 1 was plain: the rooms are the try-out's reading of Refueling Base (tools/looktry.py
HAND["MAP10"], each place one of the Institute's room kinds). The look pass (stage 3, PLAN.md "MAP27 on Refueling Base:
the eve's look pass (built 2026-12-06)") changes which kind some places are (RECAST: the round hall's pods are booths,
the cloakroom; the caves the Institute's cellars, the pump room) and what covers the sky: nothing on the eve's house
is under the sky. The yard is a roofed gallery (ROOFED: the hall's lit ceiling at id's heights, its lights steady),
its three lamp posts in the walls' niches filled to the roof (POSTS); the round hall's opening a roof-light
(ROOF_LIGHT: gfx_institute's AJIKR3, glazed panes, and the hall's brightest light, 255, under it). The pods' faces
toward the hall wear the booth's wall (POD_FACES); their nukage is gone (a room's floor), the nukage cave's is water
(WATER: Doom's FWATER1, harmless). No pictures are hung.

AJAR_LOOK27 (the build's switch):
  unset, 1   the Institute's look, and on the eve the Institute's own doors: door 3 and the night room's are the
             game's ordinary colour doors (YELLOW, VIOLET; the Flip, GREEN and PINK, its own), drawn as MAP26's wide doors, one ordinary
             leaf (src/zscript/hinge.zs reads the eve's sector LOOK_SECTOR's user_look27; tools/gfx_hinge.py's
             AJHIB<look> the face seen shut); AFTER id's leaves, no numeral
  0          id's textures on the eve (the light up, lamps for candles) and id's leaves at both times (not tested on
             Refueling Base)

The table: PLACES, from looktry.HAND["MAP10"] (place k: its kind, its sectors), less the sectors map_vacant cuts away
(id's exit 149, the back passages, doorway 2's yard side 64). The build checks that every sector of the eve's copy is in exactly one place.

How a wall is laid (as the Institute's levels lay theirs): every upper, middle and lower texture of a side of the
house becomes the wall of its own sector's room, 64 wide, laid by world position (its x offset the side's start
along the line's direction, so pieces of one wall run on with no seam), and from the floor up (its y offset puts the
texture's foot on the side's sector's floor whatever the line's pegging): the walls are 256 high (CK, EV 160, PU 192)
and tile above that. A one-sided wall loses its lower-unpegged flag (it is pegged by its offset instead, so that what
classic.Piece.cut() makes of it later, a frame's mouth with the wall over it, runs on in line). Instead of the wall:
  * a wall of id's books or crates, or of the store's bays' back walls (BOOKS: looktry's CRATES and STACKS) wears the
    archive's stack SK, in any room;
  * a lower texture under 64 high between two floors of one place (a step, a low platform's front, a crate) the
    riser SR, its top at the higher floor;
  * a side of a sector open to the sky (a yard: its ceiling F_SKY1) the experiment hall's wall EX.
Kept as they are: both sides of the hinge doorways' frame faces and far faces (KEEP_LINES_OF: map_hinge.hinge_faces's;
arches() changes only heights and specials), a middle texture on a two-sided line that bars a way (blocking); one that
only dresses goes (NOTES says which). What classic.Piece.cut() makes (the ten-year frame) comes after and is not
touched.
Floors and ceilings: the row's; a liquid floor of id's (LIQUID) the pump room's wet floor FP, and its damage off; a
sky stays sky; the pump room's caged lamp KQ on the biggest roofed sector of the first pump room (LAMP_SECTOR, panned
32 so that the lamp is whole).
Light: id's + H.EVE_LIGHT (at most 240), and no room under LIGHT_FLOOR (MAP11's darkest room, the pump room, 110).
Things: Hell's and the corpses out; id's candles and torches out: the Institute's lamps are in its ceilings. Nothing is
added that stands.
"""
import math
import os

ROWS = {                    # an Institute room kind: its wall, floor, ceiling (look 3's parts)
    "lobby":     ("LB", "FL", "KL"),
    "corridor":  ("CO", "FC", "KC"),
    "canteen":   ("CA", "FN", "KC"),
    "cloakroom": ("CK", "FC", "KC"),
    "archive":   ("AR", "FR", "KA"),
    "lab":       ("LA", "FA", "KA"),
    "hall":      ("EX", "FE", "KE"),
    "pump":      ("PU", "FP", "KP"),
    "way":       ("EV", "FE", "KE"),
}
LOOK = 3                    # the Institute's look: MAP11's Post Box
HEIGHT = {"CK": 160, "PU": 192, "EV": 160}       # gfx_institute.HEIGHT; every other wall 256
CUT = (149, 78, 79, 80, 81, 85, 74, 75, 76, 64)  # map_vacant: id's exit, the two back passages and doorway 2's
                                                 # yard side (YARD_MOUTH), cut away
# the look pass (stage 3): places whose kind is not the try-out's, each a place of its own
RECAST = (
    ("cloakroom", (98, 112, 110, 111, 113, 114, 115, 116)),    # the round hall's four pods (and their arches): booths
    ("pump", (117,)),                                           # the cave way south-west of the round hall
    ("pump", (118, 109)),                                       # the round cave
    ("pump", (156, 150, 155, 154, 153)),                        # from it to the octagon (id's grey cement, a cave's)
    ("pump", (167, 168, 169, 170, 171, 173, 184, 185, 179, 183, 180, 181, 182)),   # the cyberdemon's cave, its stair,
)                                                               # ledge, bay and the two windows (id's grating kept)
ROOFED = (40, 41, 103, 104, 105)    # the yard: a gallery, roofed with its row's (the hall's) ceiling at id's height
POSTS = (48, 102, 106)              # the yard's lamp posts, 32 by 32 in its walls' niches: filled to the roof
ROOF_LIGHT = (95,)                  # the round hall's opening to the sky: the roof-light
ROOF_LIGHT_FLAT = "KR"              # (gfx_institute.roof_light: look 3 only)
BRIGHT = ((47, 95), 255)            # the round hall's middle, under the roof-light: its brightest light
LIGHT_FX = (1, 2, 3, 4, 8, 12, 13, 17)   # Doom's blinking and flickering sectors: steady under the yard's roof
POD_FACES = (96, 40)                # the hall's sides within this of a pod's box: the faces toward it, the booth's wall
WATER = ((139, 127, 140), "FWATER1")    # the nukage cave by the start: water on the eve (Doom's, harmless)


def _places():
    """place: (its row, its sectors), from the try-out's reading of Refueling Base (looktry.HAND["MAP10"])."""
    import looktry
    out = {}
    recast = {s for _, secs in RECAST for s in secs}
    for k, (kind, secs) in enumerate(looktry.HAND["MAP10"]):
        keep = tuple(s for s in secs if s not in CUT and s not in recast)
        if keep:
            out[f"R{k}"] = (kind, keep)
    for k, (kind, secs) in enumerate(RECAST):
        out[f"L{k}"] = (kind, secs)
    return out


PLACES = None               # (filled by apply(): looktry imports this module)
KEEP_LINES_OF = ("frame", "far")    # map_vacant.FACES: each hinge doorway's two face lines (the Flip's PINK side: its far face)
BOOKS = ("PANBOOK",)        # (+ looktry.CRATES and STACKS["MAP10"]: apply())
LIQUID = ("NUKAGE", "FWATER", "BLOOD", "SLIME0", "LAVA")     # (looktry's: SLIME09 to 16 are rock and metal)
SKY = "F_SKY1"
YARD_WALL = "EX"
RISER, RISER_MAX = "SR", 64
STACK = "SK"
LIGHT_FLOOR = 110
LAMP_SECTOR = (119, 32)     # the pump room's caged lamp KQ: sector, its flat panned (the biggest roofed sector of the pump
                            # rooms, as looktry.institute() chooses: the cave by the start's nukage)
DAMAGE = (4, 5, 7, 11, 16)         # Doom's sector types that hurt (map_vacant.DAMAGE)
LOOK_SECTOR = 134                  # id's start's sector: its user_look27 (1) says the eve shows the colour doors (hinge.zs)
PICTURES = ()                      # (none in stage 1: the look pass is stage 3)
NOTES = []


def setting():
    """AJAR_LOOK27: 1 (unset) or 0."""
    v = (os.environ.get("AJAR_LOOK27") or "1").strip()
    assert v in ("0", "1"), f"AJAR_LOOK27={v}: unset or 1 (the Institute's look, its colour doors on the eve) or 0 " \
                            f"(the lab's first take); 2 is no more: the eve's doors are the Institute's ordinary " \
                            f"colour doors, no other choice (PLAN.md, \"MAP27: the eve's doors are the Institute's " \
                            f"ordinary doors\")"
    return int(v)


def T(part):
    return f"AJI{part}{LOOK}"


def row_of(p):
    """sector -> row (and a check that every sector of the piece is in exactly one place)."""
    got = {}
    for place, (row, secs) in PLACES.items():
        assert row in ROWS, (place, row)
        for s in secs:
            assert s not in got, f"MAP27's eve: sector {s} in two places"
            got[s] = row
    have = {i for i, s in enumerate(p.sectors) if s is not None}
    assert have == set(got), f"MAP27's eve: sectors in no place {sorted(have - set(got))}, places' sectors not there " \
                             f"{sorted(set(got) - have)}"
    return got


def place_of(s):
    return next(k for k, (_, secs) in PLACES.items() if s in secs)


def apply(p, doors, look):
    """The eve's copy `p` in the Institute's look (look 1); `doors`: map_vacant.FACES (their face lines kept)."""
    global PLACES, BOOKS
    if PLACES is None:                  # (looktry imports this module: its table is read here, once)
        import looktry
        PLACES = _places()
        BOOKS = BOOKS + looktry.CRATES + looktry.STACKS["MAP10"]
    NOTES.clear()
    row = row_of(p)
    keep = {d[k] for d in doors.values() for k in KEEP_LINES_OF if k in d}
    sky = {i for i, s in enumerate(p.sectors) if s is not None and s["textureceiling"] == SKY}
    assert sky == set(ROOFED + POSTS + ROOF_LIGHT), f"MAP27's eve: id's sky over {sorted(sky)}"
    secs = p.sectors
    for s in POSTS:                                         # (no way changes: a post stood 248 high)
        secs[s]["heightfloor"] = secs[s]["heightceiling"]
    # the pods' boxes (with their arches): the hall's sides within POD_FACES[1] of one face a pod
    hall, near = POD_FACES
    pods = PLACES["L0"][1]
    pod_box = []
    for s in pods:
        xs, ys = [], []
        for l in p.lines:
            if l is None:
                continue
            if any(k in l and p.sides[l[k]]["sector"] == s for k in ("sidefront", "sideback")):
                for v in (l["v1"], l["v2"]):
                    xs.append(p.verts[v][0])
                    ys.append(p.verts[v][1])
        pod_box.append((min(xs) - near, min(ys) - near, max(xs) + near, max(ys) + near))

    def faces_pod(i):
        a, b = p.verts[p.lines[i]["v1"]], p.verts[p.lines[i]["v2"]]
        return any(all(x0 <= v[0] <= x1 and y0 <= v[1] <= y1 for v in (a, b)) for x0, y0, x1, y1 in pod_box)
    pod_faces = []
    count = {}
    for place, (r, ss) in PLACES.items():
        count[r] = count.get(r, 0) + len(ss)
    NOTES.append("MAP27 the eve's look: AJAR_LOOK27=%d; sectors by row: %s" % (look, ", ".join(f"{r} {n}" for r, n in count.items())))

    def own(line, k):
        """line's side k as a side of its own (id's maps share some)."""
        l = p.lines[line]
        if sum(1 for o in p.lines if o is not None and l[k] in (o.get("sidefront"), o.get("sideback"))) > 1:
            p.sides.append(dict(p.sides[l[k]]))
            l[k] = len(p.sides) - 1
        return p.sides[l[k]]

    walls, risers, stacks, yards, gone_mids, kept_mids = 0, 0, 0, 0, [], []
    for i, l in enumerate(p.lines):
        if l is None or i in keep:
            continue
        a, b = p.verts[l["v1"]], p.verts[l["v2"]]
        n = math.hypot(b[0] - a[0], b[1] - a[1])
        u = (a[0] * (b[0] - a[0]) + a[1] * (b[1] - a[1])) / n       # where the line starts along its own direction
        two = "sideback" in l
        for k in ("sidefront", "sideback"):
            if k not in l:
                continue
            sd = p.sides[l[k]]
            s = sd["sector"]
            if s not in row:
                continue
            o = p.sides[l["sideback" if k == "sidefront" else "sidefront"]]["sector"] if two else None
            S, O = secs[s], secs[o] if o is not None else None
            F, C = S["heightfloor"], S["heightceiling"]
            wall = YARD_WALL if s in sky else ROWS[row[s]][0]
            if s == hall and faces_pod(i):
                wall = ROWS["cloakroom"][0]
                pod_faces.append(i)
            parts = [q for q in ("texturetop", "texturemiddle", "texturebottom") if sd.get(q) and sd[q] != "-"]
            if not parts:
                continue
            sd = own(i, k)
            if not two:
                # a wall: the whole side, pegged by its offsets (the line's lower-unpegged off)
                old = sd["texturemiddle"]
                part = STACK if old in BOOKS else wall
                h = HEIGHT.get(part, 256)
                sd["texturemiddle"] = T(part)
                ox = round(u % 64, 3)
                sd["offsetx"] = int(ox)                 # (UDMF's offsetx is a whole number: a slanting wall's
                sd["offsety"] = (F + h - C) % h         # fraction goes on its middle part's own)
                for q in ("offsetx_mid", "offsety_mid"):
                    sd.pop(q, None)
                if ox != int(ox):
                    sd["offsetx_mid"] = round(ox - int(ox), 3)
                l.pop("dontpegbottom", None)
                walls += 1
                stacks += part == STACK
                yards += s in sky
                continue
            bx, by = sd.get("offsetx", 0), sd.get("offsety", 0)
            for q in parts:
                old = sd[q]
                if q == "texturemiddle":
                    if l.get("blocking"):
                        kept_mids.append((i, old))
                    else:
                        gone_mids.append((i, old))
                        del sd[q]
                    continue
                if q == "texturetop":
                    part = STACK if old in BOOKS else wall
                    h = HEIGHT.get(part, 256)
                    oy = (F + h - C) if l.get("dontpegtop") else (F - O["heightceiling"])
                    key = "top"
                else:
                    step = O["heightfloor"] - F
                    if 0 < step < RISER_MAX and row.get(o) is not None and place_of(o) == place_of(s):
                        part, h = RISER, 64
                        oy = (O["heightfloor"] - C) if l.get("dontpegbottom") else 0
                        risers += 1
                    else:
                        part = STACK if old in BOOKS else wall
                        h = HEIGHT.get(part, 256)
                        oy = (F + h - C) if l.get("dontpegbottom") else (F + h - O["heightfloor"])
                    key = "bottom"
                sd[q] = T(part)
                ox = round((u - bx) % 64, 3)
                sd[f"offsetx_{key}"] = int(ox) if ox == int(ox) else ox
                sd[f"offsety_{key}"] = (oy - by) % h
                walls += 1
                stacks += part == STACK
                yards += s in sky
    NOTES.append(f"MAP27 the eve's look: {walls} wall textures laid ({stacks} stacks, {risers} risers, {yards} round "
                 f"the yards); kept: the hinge doorways' face lines {sorted(keep)}, mids that bar a way "
                 f"{kept_mids or 'none'}; mids that only dressed, gone: {gone_mids or 'none'}")
    NOTES.append(f"MAP27 the eve's look: the hall's faces toward its pods, the booth's wall: lines {sorted(set(pod_faces))}")
    # floors, ceilings, light
    liquid = []
    water, wflat = WATER
    for i, s in enumerate(secs):
        if s is None:
            continue
        r = ROWS[row[i]]
        if s["texturefloor"].startswith(LIQUID):
            # id's liquid: water in the nukage cave, the pump room's wet floor in the cellars, else the room's floor
            s["texturefloor"] = wflat if i in water else T("FP") if row[i] == "pump" else T(r[1])
            liquid.append(f"{i} ({p.doom['sectors'][i]['ftex']}: {s['texturefloor']})")
            if p.doom["sectors"][i]["special"] in DAMAGE:
                s.pop("special", None)
        else:
            s["texturefloor"] = T(r[1])
        # the sky (the yard, the round hall's opening): roofed; the roof-light over the round hall's middle
        s["textureceiling"] = T(ROOF_LIGHT_FLAT) if i in ROOF_LIGHT else T(r[2])
        if i in sky and p.doom["sectors"][i]["special"] in LIGHT_FX:
            s.pop("special", None)
        s["lightlevel"] = max(LIGHT_FLOOR, s["lightlevel"])
    lit, level = BRIGHT
    for i in lit:
        secs[i]["lightlevel"] = level
    NOTES.append(f"MAP27 the eve's look: id's sky over sectors {sorted(sky)} roofed: the yard {list(ROOFED)} with "
                 f"{T(ROWS[row[ROOFED[0]]][2])} (its lights steady), its posts {list(POSTS)} filled to the roof, the round "
                 f"hall's opening {list(ROOF_LIGHT)} the roof-light {T(ROOF_LIGHT_FLAT)}, light {level} over {list(lit)}")
    ls, pan = LAMP_SECTOR
    secs[ls]["textureceiling"] = T("KQ")
    secs[ls]["xpanningceiling"] = float((secs[ls].get("xpanningceiling", 0) + pan) % 64)
    secs[ls]["ypanningceiling"] = float((secs[ls].get("ypanningceiling", 0) + pan) % 64)
    NOTES.append(f"MAP27 the eve's look: id's liquid floors (water, the wet floor FP or the room's), their damage off: "
                 f"{', '.join(liquid) or 'none'}; KQ on "
                 f"sector {ls}")
    # the candles and torches (the lab's take made them lamps): out
    gone = 0
    for k, t in enumerate(p.things):
        if t is not None and t["type"] == LAMP_T:
            p.things[k] = None
            gone += 1
    NOTES.append(f"MAP27 the eve's look: {gone} lamps (id's candles and torches) taken out")
    for place, line, at, part in PICTURES:
        hang(p, line, at, part, row)
    secs[LOOK_SECTOR]["user_look27"] = look


LAMP_T = 2028


def hang(p, line, at, part, row):
    """The picture `part` (128 wide) on the one-sided wall `line`, from `at` along it (None: the first place where the
    piece starts on the 64s of the world, so that the wall's bands run on into the picture's), its foot on the floor."""
    l = p.lines[line]
    assert "sideback" not in l, f"picture on line {line}: two-sided"
    a, b = p.verts[l["v1"]], p.verts[l["v2"]]
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    d = ((b[0] - a[0]) / n, (b[1] - a[1]) / n)
    u = a[0] * d[0] + a[1] * d[1]
    if at is None:
        at = (-u) % 64
        if at + 128 > n:
            raise ValueError(f"picture on line {line}: {n:g} long, no 128 on the 64s")
    cuts = [x for x in (at, at + 128) if 0 < x < n]
    pieces = p.split(line, *cuts) if cuts else [line]
    k = pieces[1] if at > 0 else pieces[0]
    sd = p.sides[p.lines[k]["sidefront"]]
    S = p.sectors[sd["sector"]]
    h = 192 if part == "GA" else 256
    sd["texturemiddle"] = T(part)
    sd["offsetx"] = 0
    sd["offsety"] = (S["heightfloor"] + h - S["heightceiling"]) % h
    NOTES.append(f"MAP27 the eve's look: {T(part)} on line {line} from {at:g} (sector {sd['sector']}, "
                 f"{S['heightceiling'] - S['heightfloor']} high)")


def own_look(look):
    """The eve's rooms of Ajar's own map in the look (None in look 0): the night room and its passage (the way to the
    night room, EV), the found door's room (the lab, LA)."""
    if not look:
        return None
    return dict(way=dict(wall=T("EV"), ftex=T("FE"), ctex=T("KE")), lab=dict(wall=T("LA"), ftex=T("FA"), ctex=T("KA")),
                align={T("EV"), T("LA")})
