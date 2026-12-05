"""MAP27 "Vacant Possession": the eve's house in the Institute's look (PLAN.md, "MAP27: the eve wears the Institute's
look" and "MAP27: the eve in the Institute's look (built 2026-12-05)"). tools/map_vacant.py's eve_look() calls apply()
on the eve's copy of Monster Condo (a classic.Piece) and own_look() for the eve's rooms of Ajar's own map (the night
room and its passage, the found door's room).

The house always was the Institute's: on the eve it wears MAP11's look 3, "Post Box" (tools/gfx_institute.py, names
AJI<part>3), room kind by room kind, on id's geometry. Only textures, flats, light and dressing things change; heights,
lines' specials, the puzzle's things, the doors, the frames and the plates do not. AFTER (Doom's time) and The Chasm
(id's at both times) are not touched.

AJAR_LOOK27 (the build's switch):
  unset, 1   the Institute's look, and on the eve the Institute's own doors: doors 1, 2, 3 and the night room's are the
             game's ordinary colour doors (BLUE, GREEN, YELLOW, VIOLET), drawn as MAP26's wide doors, one ordinary
             leaf (src/zscript/hinge.zs reads the eve's sector LOOK_SECTOR's user_look27; tools/gfx_hinge.py's
             AJHIB<n> the face seen shut); AFTER id's leaves with
             their brass numerals, as ever (PLAN.md, "MAP27: the eve's doors are the Institute's ordinary doors")
  0          the hinge lab's first take (id's textures, the light up, lamps for candles, id's leaves at both times): as
             before this look
  (2, the Institute's look with a panelled door drawn for it, and id's leaves on the eve, the old default, are gone:
  Vadim, 2026-12-05, "no new doors that we didn't have before". 2 is refused.)

The table: each place of the house (puzzle27's names) is one kind of the Institute's rooms (ROWS: wall, floor,
ceiling). PLACES lists every sector of id's of the eve's copy (MAP27's own numbers; 79, id's exit, is cut away): a
sector that is in none of the places as read (a passage, a closet, a niche, a door's sector) is in the place it opens
onto, and where it lies between two, in the smaller one's (by floor area: XC < U < CK < R8 < CE < SW < TW < NW < NE < CH
< SH). The build checks that every sector is in exactly one place.

How a wall is laid (as the Institute's levels lay theirs): every upper, middle and lower texture of a side of the
house becomes the wall of its own sector's room, 64 wide, laid by world position (its x offset the side's start
along the line's direction, so pieces of one wall run on with no seam), and from the floor up (its y offset puts the
texture's foot on the side's sector's floor whatever the line's pegging): the walls are 256 high (CK, EV 160, PU 192)
and tile above that. A one-sided wall loses its lower-unpegged flag (it is pegged by its offset instead, so that what
classic.Piece.cut() makes of it later, a frame's mouth with the wall over it, runs on in line). Instead of the wall:
  * a wall of id's books (PANBOOK) wears the archive's stack SK, in any room;
  * a lower texture under 64 high between two floors of one place (a step, a low platform's front, a crate) the
    riser SR, its top at the higher floor;
  * a side of a sector open to the sky (a yard: its ceiling F_SKY1) the experiment hall's wall EX.
Kept as they are: both sides of the hinge doorways' frame faces and far faces (KEEP_LINES: map_hinge.hinge_faces's;
arches() changes only heights and specials), a middle texture on a two-sided line that bars a way (blocking); one that
only dresses goes (none in Monster Condo's house: NOTES says). What classic.Piece.cut() makes (the ten-year frame, the
found door's frame) and the plates (things) come after and are not touched.
Floors and ceilings: the row's; a liquid floor of id's (LIQUID) the pump room's wet floor FP, and its damage off; a
sky stays sky; the north cellar's ceiling KQ (the pump room's caged lamp) on its one square sector, id's teleporter
pad 81, panned 32 so that the lamp is whole (gfx_institute.pump_lamp is drawn round the flat's corners).
Light: id's + H.EVE_LIGHT (at most 240), as the lab's take, and no room under LIGHT_FLOOR (MAP11's darkest room, the
pump room, 110).
Things: Hell's and the corpses out (as the lab's take); id's candles and torches out: the Institute's lamps are in its
ceilings (the tube on each tile of KL, KC, KA, KE; KQ in the pump room), MAP11's way. Nothing is added that stands.
Pictures without words (PICTURES), laid from the floor up as the walls: the archive's card index in the central hall
(128 high: its top row of drawers and its plate are under the ceiling), a blackboard on room 8's stair landing (the
one wall of room 8 high enough, 200: the board is 120 to 196 over the floor). Gauges in the cellar would stand only in
a room at least 142 high (the dials are 82 to 152 over the floor), and the cellar is 128: not hung.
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
# place: (its row, its sectors). Named as in PLAN.md "the version as decided" ("the house, as read") and puzzle27.py;
# what each place holds beyond that reading is said beside it.
PLACES = {
    # the south hall, the yellow skull's vault and the south-east wing round it (151 to 167, 174, 175: off the hall by
    # door 164), the yard with the nukage (105 to 110), the west closets (99 to 104, 131 to 134), the east bays
    # (171 to 186), the closet 112 behind door 113, the hall's two pillars (111, 186)
    "SH": ("lobby", (94, 95, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 131, 132, 133,
                     134, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 160,
                     161, 162, 163, 164, 165, 166, 167, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179,
                     180, 181, 182, 183, 184, 185, 186)),
    # the way round the south-west; block 97 (between it and the south hall) and door 140 (to the twin hall): the
    # smaller place's
    "SW": ("corridor", (96, 97, 98, 139, 140, 141, 142)),
    # the twin hall: its yard 115 with the steps and the ring round it, the pit 117, its north end (122, 123 and 19
    # behind it)
    "TW": ("canteen", (19, 115, 116, 117, 118, 119, 122, 123, 124, 125, 126, 127, 128, 135, 136, 137, 138)),
    "CK": ("cloakroom", (129, 130)),
    # the central hall, the octagon 28, the blue door's closet 63 and its door 64, the red skull's block 50 and its
    # four steps, the east closet (53, 54, door 55), the bookcases' closet 74 to 76, the window ledges 1 to 6 and 9, the
    # west arm's end 7, the fireplaces 88 to 91 and 120, 121, doorway 1's sector 114 (between it and the south hall),
    # the step 85 before doorway 2
    "CH": ("archive", (0, 1, 2, 3, 4, 5, 6, 7, 9, 10, 11, 28, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 63, 64,
                       73, 74, 75, 76, 83, 85, 88, 89, 90, 91, 114, 120, 121)),
    # room 8, its stairs and the ledge with its steps (12 to 23; door 18 to the central hall, door 13), the crate 25,
    # doorway 3's sector 27 (between it and the north-west hall)
    "R8": ("lab", (8, 12, 13, 14, 15, 16, 17, 18, 20, 21, 22, 23, 25, 27)),
    # the closet under the octagon, arch 24 and the switch's niche 29
    "U": ("lab", (24, 29, 30)),
    # the north-west hall: its yard 31 with the steps, the pit 42, the ring 43, 44, its twin closets 45, 46, the north
    # end (48 and 47 behind it), the switch's niche 39
    "NW": ("hall", (26, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48)),
    # the north-east rooms, the lift 70, the secret passage 92, 93 off 84, doorway 2's sector 87
    "NE": ("lab", (61, 62, 65, 66, 67, 68, 69, 70, 84, 86, 87, 92, 93)),
    # the north cellar, the red post 80, id's teleporter pad 81
    "CE": ("pump", (71, 72, 80, 81)),
    # the corridor behind the red door, the red door's sector 82, the switch 78
    "XC": ("way", (77, 78, 82)),
}
KEEP_LINES_OF = ("frame", "far")    # map_vacant.DOORS: each hinge doorway's two face lines
BOOKS = ("PANBOOK",)
LIQUID = ("NUKAGE", "FWATER", "BLOOD", "SLIME", "LAVA")
SKY = "F_SKY1"
YARD_WALL = "EX"
RISER, RISER_MAX = "SR", 64
STACK = "SK"
LIGHT_FLOOR = 110
LAMP_SECTOR = (81, 32)             # the cellar's ceiling lamp KQ: sector, its flat panned
DAMAGE = (4, 5, 7, 11, 16)         # Doom's sector types that hurt (map_vacant.DAMAGE)
LOOK_SECTOR = 95                   # id's start's sector: its user_look27 (1) says the eve shows the colour doors (hinge.zs)
# pictures: (place, line, from (units along it from its first vertex), part): the piece from there, 128 long, wears it
PICTURES = (("CH", 1, 256, "CI"),         # the central hall's north wall (x -704..-576), 128 high
            ("R8", 643, 0, "BB"))         # the east wall of room 8's stair landing 23 (200 high)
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
