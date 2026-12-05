"""MAP27 "Vacant Possession": the eve's house in the Institute's look (PLAN.md, "MAP27: the eve wears the Institute's
look", "MAP27: the eve in the Institute's look (built 2026-12-05)"; on Refueling Base, "MAP27 on Refueling Base: stage 1
as built (2026-12-05)"). tools/map_vacant.py's eve_look() calls apply() on the eve's copy of Refueling Base (a
classic.Piece) and own_look() for the eve's rooms of Ajar's own map (the night room and its passage).

The house always was the Institute's: on the eve it wears MAP11's look 3, "Post Box" (tools/gfx_institute.py, names
AJI<part>3), room by room, on id's geometry. Only textures, flats, light and dressing things change; heights, lines'
specials, the puzzle's things, the doors and the frames do not. AFTER (Doom's time) and The Chasm (id's at both times)
are not touched. Stage 1 is plain (the look pass with shots is stage 3): the rooms are the try-out's reading of
Refueling Base (tools/looktry.py HAND["MAP10"], each place one of the Institute's room kinds), the yard keeps its sky
and the round hall its opening, no pictures are hung.

AJAR_LOOK27 (the build's switch):
  unset, 1   the Institute's look, and on the eve the Institute's own doors: doors 1, 2, 3 and the night room's are the
             game's ordinary colour doors (GREEN, PINK, YELLOW, VIOLET), drawn as MAP26's wide doors, one ordinary
             leaf (src/zscript/hinge.zs reads the eve's sector LOOK_SECTOR's user_look27; tools/gfx_hinge.py's
             AJHIB<look> the face seen shut); AFTER id's leaves, no numeral
  0          id's textures on the eve (the light up, lamps for candles) and id's leaves at both times (not tested on
             Refueling Base)

The table: PLACES, from looktry.HAND["MAP10"] (place k: its kind, its sectors), less the sectors map_vacant cuts away
(id's exit 149, the back passages). The build checks that every sector of the eve's copy is in exactly one place.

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
CUT = (149, 78, 79, 80, 81, 85, 74, 75, 76)      # map_vacant: id's exit and the two back passages, cut away


def _places():
    """place: (its row, its sectors), from the try-out's reading of Refueling Base (looktry.HAND["MAP10"])."""
    import looktry
    out = {}
    for k, (kind, secs) in enumerate(looktry.HAND["MAP10"]):
        keep = tuple(s for s in secs if s not in CUT)
        if keep:
            out[f"R{k}"] = (kind, keep)
    return out


PLACES = None               # (filled by apply(): looktry imports this module)
KEEP_LINES_OF = ("frame", "far")    # map_vacant.DOORS: each hinge doorway's two face lines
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
    """The eve's copy `p` in the Institute's look (look 1); `doors`: map_vacant.DOORS (their face lines kept)."""
    global PLACES, BOOKS
    if PLACES is None:                  # (looktry imports this module: its table is read here, once)
        import looktry
        PLACES = _places()
        BOOKS = BOOKS + looktry.CRATES + looktry.STACKS["MAP10"]
    NOTES.clear()
    row = row_of(p)
    keep = {d[k] for d in doors.values() for k in KEEP_LINES_OF}
    sky = {i for i, s in enumerate(p.sectors) if s is not None and s["textureceiling"] == SKY}
    secs = p.sectors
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
    # floors, ceilings, light
    liquid = []
    for i, s in enumerate(secs):
        if s is None:
            continue
        r = ROWS[row[i]]
        if s["texturefloor"].startswith(LIQUID):
            liquid.append(f"{i} ({s['texturefloor']})")
            s["texturefloor"] = T("FP")
            if p.doom["sectors"][i]["special"] in DAMAGE:
                s.pop("special", None)
        else:
            s["texturefloor"] = T(r[1])
        if s["textureceiling"] != SKY:
            s["textureceiling"] = T(r[2])
        s["lightlevel"] = max(LIGHT_FLOOR, s["lightlevel"])
    ls, pan = LAMP_SECTOR
    secs[ls]["textureceiling"] = T("KQ")
    secs[ls]["xpanningceiling"] = float((secs[ls].get("xpanningceiling", 0) + pan) % 64)
    secs[ls]["ypanningceiling"] = float((secs[ls].get("ypanningceiling", 0) + pan) % 64)
    NOTES.append(f"MAP27 the eve's look: liquid floors made FP, their damage off: {', '.join(liquid) or 'none'}; KQ on "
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
