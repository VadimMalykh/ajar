"""MAP25's AFTER, look 2, "Doom for good" (tools/look25_after.py applies it; PLAN.md, "Look: MAP25's AFTER, the
board"). Forty years ago Doom came through and dressed what it took as a tech base; eighty years on it has had the
place for good and the base has turned to hell. Nothing grows and nothing is weathered (that is look 1), the roofs
stay on (but the machine hall's, the base's). The Institute is all but gone under it. IWAD names only (nothing drawn:
there is no gfx_look25_after_2.py; HOW TO WRITE ANOTHER AFTER LOOK is at the head of tools/look25_after_1.py):

  * every region its own material family from Doom II's hell and gothic sets, so that regions stay tellable from
    each other (REGIONS): the spine green marble with its faces, the hall and the lodge wood with skulls, the wings
    each another (W1 flesh, E1 red rock, E2 black ash, W3 gothic green stone with the hanged, E3 skin on iron, W4
    brown stone and the crucified, E4 red snake skin, the stores cracked stone and bleeding wood, the north stair's
    room brown ash), the source's vestibule and the night room the darkest and most organic (faces, bodies), the
    machine hall and its post grey rock and iron; the trims, jambs, steps and panels to go with each; a little fire
    and blood as accents on the panels and the pictures' places of a few regions (FIRELAVA, FIREWALA, FIREBLU1,
    BFALL1, DBRAIN1);
  * where NOW's look cuts no pieces and AFTER's twin was never Ajar's (the post, the night room, the rubble's
    faces, the corridors' stand-ins), dress() lays the region's wall, floor and ceiling on the sectors' own, and a
    line hook (given_hook) lays the region's wall (a low step's face: its step) over what is still the tech base's
    on the lines given their own texture (never Ajar's, a door, a switch, bars or glass, the rubble, the sky);
  * floors that never read as harmful to walk on (stone, marble, wood, bone: no blood, lava, nukage or slime);
    ceilings of flesh, wood or dark stone; a lamp cell's ceiling dark or a low red glow, never a tech light;
  * the light about as AFTER has it today (24 darker was black on the first board), the lamp cells no brighter than
    the room, the roofed rooms a little lighter (LIGHT_UP: the spine 8; the hall, the wings and the court's roofed
    cells 24, E2, W4 and the north stair's room 32; the rest 16) to carry the darker walls and the air; the air
    (sector colour, surfaces only) a warm red-brown per region, lighter in the spine, stronger in the wings and the
    source (AIR); the source's spot (board view 17) is Entryway's or a chunk's, out of a look's reach: as today;
  * Doom's tech lamps and columns NOW's taken look leaves AFTER are gone; where each stood, hell's furniture of the
    region's (FURNITURE: torches, candelabra, skull piles, impaled bodies, skull columns, the evil eye), and in the
    wider rooms a few bodies hanging from the ceiling and things on the floor (never solid: decor25.zs KINDS).
The base wins: no fire door's notice, no letter or direction plate, no clock is named (the pictures' places are
dressed only by kind, PICS128 and PICS64, never those); the colour doors keep their colours.
"""

# the pictures' places (look25.places' kinds) the look dresses: never a letter plate, a direction plate, a clock (the
# base's surviving sprites stand there); a fire door's notice is no picture's place
PICS128 = ("newspaper", "schematic", "directory", "passboard", "medicine", "hatch", "jars", "drawers", "cardindex",
           "strongroom", "bookcase", "periodicals", "labcab", "console", "fume", "serving", "menu", "rack",
           "noticeboard")
PICS64 = ("cross", "floorplate", "plate")


def pics(big, small=None):
    return {**{k: big for k in PICS128}, **{k: small or big for k in PICS64}}


DEFAULT = dict(step="STEP4")

SPINE = dict(wall="MARBLE1", trim="MARBLE3", jamb="MARBGRAY", panel="MARBLE2", step="MARBLE3", floor="DEM1_5",
             ceil="FLOOR7_2", lamp="FLAT5_7", pics=pics("MARBFACE", "MARBFAC4"))
REGIONS = {
    **{s: SPINE for s in "ABCDEFGH"},
    "A": dict(SPINE, pics=pics("MARBFAC2", "MARBFAC4")),
    "C": dict(SPINE, pics=pics("MARBFAC3", "MARBFAC4")),
    "E": dict(SPINE, pics=pics("MARBFAC2", "MARBFAC4")),
    "G": dict(SPINE, pics=pics("MARBFAC3", "MARBFAC4")),
    "hall": dict(wall="WOOD1", trim="WOODMET1", jamb="WOODGARG", panel="WOOD4", step="WOOD1", floor="FLAT5_2",
                 ceil="CEIL1_1", lamp="CEIL5_2", pics=pics("WOODMET2", "WOODGARG")),
    "lodge": dict(wall="WOOD9", trim="WOODMET1", jamb="WOODGARG", panel="WOOD4", step="WOOD1", floor="FLAT5_1",
                  ceil="CEIL1_1", lamp="CEIL5_2", pics=pics("WOODMET4", "WOODGARG")),
    "src": dict(wall="SP_FACE1", trim="SKSPINE1", jamb="SK_LEFT", panel="BFALL1", step="SKINEDGE", floor="FLAT5_8",
                ceil="SFLR6_4", lamp="FLOOR1_6", pics=pics("SP_FACE2", "BFALL1")),
    "night": dict(wall="SLOPPY1", trim="SKSPINE1", jamb="SK_RIGHT", panel="DBRAIN1", step="SKINEDGE",
                  floor="FLAT5_7", ceil="SFLR6_4", lamp="FLOOR1_6", pics=pics("SP_FACE2", "DBRAIN1")),
    "machine": dict(wall="SP_ROCK1", trim="METAL", jamb="SUPPORT3", panel="METAL", step="METAL",
                    floor="RROCK13", ceil="RROCK03", lamp="RROCK03", pics=pics("METAL1", "SUPPORT3")),
    "W1": dict(wall="SKIN2", trim="SKSPINE1", jamb="SKINEDGE", panel="SKINFACE", step="SKINLOW", floor="FLAT5_6",
               ceil="SFLR6_4", lamp="FLOOR1_6", pics=pics("SKINFACE", "SKSPINE1")),
    "E1": dict(wall="ROCKRED1", trim="ROCKRED3", jamb="SP_HOT1", panel="FIRELAVA", step="ROCKRED2",
               floor="FLAT5_8", ceil="RROCK03", lamp="FLOOR1_6", pics=pics("FIRELAVA", "SP_HOT1")),
    "E2": dict(wall="ASHWALL2", trim="ASHWALL7", jamb="STONE7", panel="FIREBLU1", step="ASHWALL7",
               floor="FLAT5_7", ceil="RROCK03", lamp="FLOOR1_6", pics=pics("FIREBLU1", "STONE7")),
    "W3": dict(wall="GSTONE1", trim="GSTONE2", jamb="GSTSATYR", panel="GSTLION", step="GSTONE2", floor="MFLR8_1",
               ceil="FLAT5_4", lamp="FLAT5_7", pics=pics("SP_DUDE1", "SP_DUDE4")),
    "E3": dict(wall="SKINMET1", trim="SKINEDGE", jamb="SKINSYMB", panel="SKINCUT", step="SKINMET2",
               floor="FLAT5_5", ceil="SFLR7_4", lamp="FLOOR1_6", pics=pics("SKINSCAB", "SKINCUT")),
    "W4": dict(wall="BSTONE1", trim="STONE6", jamb="BSTONE2", panel="BSTONE3", step="BSTONE2", floor="RROCK11",
               ceil="RROCK09", lamp="FLAT5_7", pics=pics("SP_DUDE7", "SP_DUDE8")),
    "E4": dict(wall="SKSNAKE2", trim="SKSPINE1", jamb="SKINEDGE", panel="SP_FACE2", step="SKINLOW",
               floor="FLAT5_8", ceil="SFLR6_1", lamp="FLOOR1_6", pics=pics("SKINFACE", "SP_FACE2")),
    "ST": dict(wall="STONE7", trim="WOOD10", jamb="WOODMET3", panel="BLODRIP1", step="STONE6", floor="RROCK13",
               ceil="CEIL5_2", lamp="FLAT5_7", pics=pics("WOODMET4", "WOODMET3")),
    "NS": dict(wall="ASHWALL4", trim="ROCKRED3", jamb="SUPPORT3", panel="FIREWALA", step="ASHWALL4",
               floor="RROCK03", ceil="FLAT5_7", lamp="FLOOR1_6", pics=pics("FIREWALA", "ROCKRED3")),
    "court": dict(wall="STONE6", floor="RROCK13", ceil="CEIL5_2"),
    "wells": dict(wall="STONE7", floor="RROCK13", ceil="CEIL5_2"),
    "yards": dict(wall="ASHWALL7", floor="RROCK13", ceil="CEIL5_2"),
    **{u: dict(wall="STONE6", floor="RROCK13", ceil="CEIL5_2") for u in ("U1", "U2", "U3", "U4")},
}
WINGS = ("W1", "E1", "E2", "W3", "E3", "W4", "E4", "ST", "NS")

# the air (sector colour, surfaces only) by region: the spine lighter, the wings and the source stronger
AIR = {**{s: 0xFFCCB8 for s in "ABCDEFGH"}, "hall": 0xFFC8B0, "lodge": 0xFFC8B0, "machine": 0xFFC0B0,
       "src": 0xF4A890, "night": 0xECA088, "court": 0xFFC0B0, "wells": 0xFFC0B0, "yards": 0xFFC0B0,
       **{w: 0xFFBCA0 for w in WINGS}}
# the roofed rooms a little lighter than AFTER today, to carry the darker walls and the stronger air (never black)
LIGHT_UP = {**{s: 8 for s in "ABCDEFGH"}, "hall": 24, "lodge": 24, "machine": 16, "src": 16, "night": 16,
            "court": 24, "wells": 24, "yards": 24, **{w: 24 for w in WINGS}, "E2": 32, "W4": 32, "NS": 32}
for _r, _c in AIR.items():
    REGIONS[_r] = dict(REGIONS.get(_r, {}), air=_c)

GONE = ("TLP2", "ELEC", "COLU", "TLMP")      # the tech lamps and columns: gone
# where each stood, the region's furniture (in turn); in the wider rooms, things hanging and things on the floor
FURNITURE = {
    **{s: ("CBRA", "TRED") for s in "ABCDEFGH"},
    "hall": ("COL3", "TRED", "COL6"), "lodge": ("CBRA", "COL4"),
    "src": ("POL3", "TRED"), "night": ("POL6", "TRED"), "machine": ("TRED", "FCAN"),
    "W1": ("POL1", "SMRT"), "E1": ("TRED", "COL6"), "E2": ("TBLU", "SMBT"), "W3": ("COL1", "CBRA"),
    "E3": ("POL4", "TRED"), "W4": ("POL2", "SMRT"), "E4": ("CEYE", "POL3"), "ST": ("POL4", "CAND"),
    "NS": ("FCAN", "SMRT"),
}
HANG = {"hall": ("HDB1", "HDB3"), "W1": ("GOR2", "HDB4"), "E1": ("GOR3",), "E2": ("HDB5",), "W3": ("GOR1", "GOR4"),
        "E3": ("HDB2",), "W4": ("GOR2", "HDB6"), "E4": ("HDB1",), "ST": ("GOR5",), "NS": ("HDB3",),
        "src": ("GOR1",), "night": ("HDB6",)}
FLOORTHING = {"hall": ("POL3", "CAND"), "W1": ("POL5",), "E1": ("CAND",), "E2": ("CAND",), "W3": ("CAND",),
              "E3": ("POL3",), "W4": ("CAND",), "E4": ("CAND",), "ST": ("CAND",), "NS": ("CAND",),
              **{s: ("CAND",) for s in "ABCDEFGH"}}
HANG_SHARE, FLOOR_SHARE = 0.18, 0.12
# floors that read as harmful (never laid, and none left on a floor the look dresses); walls never painted over
HARMFUL = ("BLOOD", "LAVA", "NUKAGE", "SLIME", "RROCK01", "RROCK02", "RROCK05", "RROCK06", "RROCK07", "RROCK08",
           "FLOOR6_1")
KEEP_WALL = ("SW1", "SW2", "DOOR", "EXIT", "LITE", "MIDBARS", "MIDGRATE", "PLAT")
# a texture given to a line AFTER (not the sector's own) that the hook leaves: Ajar's, doors, switches, bars and
# glass, the rubble, the sky
KEEP_GIVEN = ("AJ", "DOOR", "BIGDOOR", "SPCDOOR", "ZDOOR", "SW1", "SW2", "EXIT", "MID", "PLAT", "ROCK3", "SKY",
              "F_SKY", "-")
RENAMED = {}            # (region, name) -> count: what the hook laid over (for a diagnosis)


def dress(A, mine):
    import gfx_look25
    import look25
    mine = set(mine)
    ours = {v for r in REGIONS.values() for v in r.values() if isinstance(v, str)}
    walls = flats = ceils = lamps = 0
    for i in sorted(mine):
        r = REGIONS.get(A.rname[i])
        s = A.secs[i]
        if not r or A.is_leaf(i) or s.get("lift"):
            continue
        # what NOW's roles did not reach (the twin never Ajar's): the region's wall, step, floor and ceiling
        w = s["wall"]
        if "wall" in r and A.can_dress_wall(i) and w not in ours and not str(w).startswith(KEEP_WALL):
            A.wall(i, r["wall"])
            walls += 1
        sd = s["side"]
        if "step" in r and isinstance(sd, str) and sd.startswith("STEP"):
            A.side(i, r["step"])
        f = s["ftex"]
        if "floor" in r and isinstance(f, str) and not f.startswith(("AJ", "F_SKY")) and f not in ours:
            A.flat(i, floor=r["floor"])
            flats += 1
        c = s["ctex"]
        if not A.under_sky(i) and isinstance(c, str) and not c.startswith("AJ") and c not in ours:
            want = r.get("lamp", r.get("ceil")) if A.is_lamp(i) else r.get("ceil")
            if want:
                A.flat(i, ceil=want)
                ceils += 1
        if A.is_lamp(i) and not A.under_sky(i):                # the lamps out: no brighter than the room
            plain = [A.secs[k] for k in A.neighbours(i) if k in mine and not A.is_lamp(k) and not A.under_sky(k)]
            if plain:
                s["light"] = plain[0]["light"]
            lamps += 1
    for i in mine:
        if not A.under_sky(i) and not A.is_leaf(i) and LIGHT_UP.get(A.rname[i]):
            A.light(i, A.secs[i]["light"] + LIGHT_UP[A.rname[i]])
    given_hook(A, mine, ours)
    harmful = sorted({A.secs[i]["ftex"] for i in mine if str(A.secs[i]["ftex"]).startswith(HARMFUL)})
    # Doom's tech lamps and columns: hell's furniture where each stood
    kinds = gfx_look25.doom_kinds()
    spots = []
    for th in A.m.things:
        if (th["type"] == look25.DOOM_T and th["x"] < -3168 and th["args"][1] == look25.ALWAYS
                and kinds[th["args"][0]] in GONE):
            k = A.sector_at(th["x"], th["y"])
            if k is not None and k in mine:
                spots.append((th["x"], th["y"], A.rname[k]))
    gone = A.remove_decor(GONE)
    put = 0
    for n, (x, y, rn) in enumerate(spots):
        choice = FURNITURE.get(rn)
        if choice:
            A.decor(x, y, choice[n % len(choice)])
            put += 1
    # the wider rooms: a few bodies hanging, a few things on the floor
    hung = floor = 0
    for i in sorted(mine):
        if A.under_sky(i) or A.is_leaf(i) or not A.wide(i, 128) or A.height(i) < 112:
            continue
        rn = A.rname[i]
        x, y = A.mid(i)
        b = A.box(i)
        r = A.rnd("hang2", i)
        if rn in HANG and r < HANG_SHARE:
            dx = round((A.rnd("hx2", i) - 0.5) * (b[2] - b[0] - 64))
            dy = round((A.rnd("hy2", i) - 0.5) * (b[3] - b[1] - 64))
            at = free(A, i, x + dx, y + dy)
            if at:
                A.decor(*at, HANG[rn][int(A.rnd("hk2", i) * len(HANG[rn]))])
                hung += 1
        elif rn in FLOORTHING and r > 1 - FLOOR_SHARE:
            at = free(A, i, x, y)
            if at:
                A.decor(*at, FLOORTHING[rn][int(A.rnd("fk2", i) * len(FLOORTHING[rn]))])
                floor += 1
    return (f"{walls} cells' own walls, {flats} floors and {ceils} ceilings laid by dress; {lamps} lamp cells out; "
            f"{gone} of Doom's lamps and columns gone, {put} of hell's furniture where they stood, {hung} hanging, "
            f"{floor} on the floor; harmful floors left: {harmful or 'none'}")


def free(A, i, x, y, near=24):
    """A spot in sector i near (x, y), off the grid (5, 3 beside it) and at least `near` from every thing there is
    so far and every thing the looks put, or None."""
    taken = [(t["x"], t["y"]) for t in A.m.things] + [(t[0], t[1]) for t in A.things]
    for ox, oy in ((5, 3), (29, 3), (5, 27), (-19, 3), (5, -21), (29, 27), (-19, -21)):
        p = (x + ox, y + oy)
        if A.sector_at(*p) == i and all(abs(p[0] - u) >= near or abs(p[1] - v) >= near for u, v in taken):
            return p
    return None


def given_hook(A, mine, ours):
    """The textures given to lines AFTER (the post's, the rooms' stand-ins: not their sectors' own walls) that are
    still Doom's tech base: the region's wall (a step's face: its step) on the side seen from a sector of mine."""
    old = A.m.line_hook

    def hook(ld, sides, a, b, si, other, given):
        if old:
            old(ld, sides, a, b, si, other, given)
        for key, f, o in (("sidefront", si, other), ("sideback", other, si)):
            if key not in ld or f not in mine:
                continue
            r = REGIONS.get(A.rname[f])
            if not r or "wall" not in r:
                continue
            sd = sides[ld[key]]
            for part, g in (("texturemiddle", "mid"), ("texturetop", "upper"), ("texturebottom", "lower")):
                v = sd.get(part)
                if not v or v != given.get(g) or v in ours or str(v).startswith(KEEP_GIVEN):
                    continue
                if part == "texturemiddle" and other is not None:
                    continue                                    # a railing, a grille, glass: as it is
                new = r["wall"]
                if part == "texturebottom" and o is not None and A.secs[o]["floor"] - A.secs[f]["floor"] <= 32:
                    new = r.get("step", new)
                sd[part] = new
                RENAMED[(A.rname[f], v)] = RENAMED.get((A.rname[f], v), 0) + 1
                A._name(new)

    A.m.line_hook = hook
