"""MAP26's looks: Ajar's own rooms dressed (tools/map_anydoor.py calls dress() at the end of own(); PLAN.md "Look: MAP26,
Ajar's own rooms"). Doom's pieces keep id's look; nothing moves, no thing is added: only the textures, flats and
lights of Ajar's own sectors change (and, on the two openings of J1's room, the face over them: the room's wall,
upper-unpegged, so that it runs on over the opening).

AJAR_LOOK26: 0 the level as it is (this file does nothing); 1, 2, 3 that look in every group; unset or "mix" the
table MIX below, group by group (Vadim, 2026-12-02: look 1, "Seamless", for every group; the game's build is the
AJAR_LOOK26=1 build, file for file).
The looks are data, one module a look (tools/gfx_look26_<n>.py: PLACES, place -> what it wears; NAME; ALIGN):
  1 "Seamless"            Doom all through: each room in the textures of the id room it touches (the IWAD's names)
  2 "As MAP25"            MAP01's palette as MAP25's chosen Doom look has it (tools/gfx_look25_1.py)
  3 "What Came Through"   the Institute forty years on (MAP25's NOW, MAP11's "Post Box"; ajar.pk3's textures)

A place's spec: any of wall, floor, ceil, side (a step's face: the lower texture of a step up to the sector), light,
color (None: no tint), bottom (the texture's row at the floor: a wall taller than its room is hung from the ceiling,
as every wall of the level is, and lowered so that this row stands at the floor: MAP11's 256 high walls at 192, as
MAP25's 192 high rooms show them). What a spec leaves out stays as the plain level has it.

The places (map_anydoor.own(), each sector's d_look note) and their groups (the board's rows):
  j1       j1_door (the red door's sector: its track), j1_corridor (from the red door, at -24), j1_step (the two
           steps), j1_landing (the top of the steps, at 0), j1_room (192 high), j1_s (the corridor on to the hub's S)
  alcoves  n, sw, w (the sectors behind the hub's N, SW and W doors)
  far      bay_green (A's closet's bay, GREEN's far side), bay_violet (A's blue armour room's bay, VIOLET's far side),
           d_step, d_top (D's block: the stair's first step and its top, the third doorway in its north wall), d_vest
           (the night room's vestibule, the third doorway's far end: built in Dead Simple's walls)
(The group blue, BLUE's room, went with the room in MAP26's third version: BLUE's far side is in the night room, the
usual one in every look.)
Never dressed: the waves' waiting room (never seen), the night room (ajarmap.way_home: the same in every level), the
recesses of frames and far sides (ajarmap.recess).
The tour: src/zscript/map26.zs MODE=10 (tools/smoke_MAP26_10.cfg); the board: tools/board26_shots.sh,
tools/board26_page.sh, design/map26-board.html.
"""
import importlib
import os

GROUPS = ("j1", "alcoves", "far")
# The choice (Vadim, 2026-12-02: "Let's go with seamless option"): the look (0 to 3) of each group. 1 everywhere.
MIX = {
    "j1": 1,
    "alcoves": 1,
    "far": 1,
}
PLACE_GROUP = {
    "j1_door": "j1", "j1_corridor": "j1", "j1_step": "j1", "j1_landing": "j1", "j1_room": "j1", "j1_s": "j1",
    "n": "alcoves", "sw": "alcoves", "w": "alcoves",
    "bay_green": "far", "bay_violet": "far", "d_step": "far", "d_top": "far", "d_vest": "far",
}
KEYS = {"wall": "wall", "floor": "ftex", "ceil": "ctex", "side": "side", "light": "light", "color": "color"}
NOTES = []


def setting():
    """AJAR_LOOK26: "mix" (unset or mix: the table MIX), 0, 1, 2 or 3."""
    v = (os.environ.get("AJAR_LOOK26") or "mix").strip()
    if v == "0":
        return 0
    if v == "mix":
        return "mix"
    assert v in ("1", "2", "3"), f"AJAR_LOOK26={v}: unset, mix, 0, 1, 2 or 3"
    return int(v)


def groups_for(n):
    g = dict(MIX) if n == "mix" else {g: n for g in GROUPS}
    assert set(g) == set(GROUPS) and all(v in (0, 1, 2, 3) for v in g.values()), g
    return g


def module(k):
    return importlib.import_module(f"gfx_look26_{k}")


def dress(m, room=None, openings=()):
    """own()'s last step. `room`: J1's room's place name; `openings`: its edges to lower ceilings (a, b), where the
    face over the opening is the room's wall laid on from the wall above (upper-unpegged)."""
    NOTES.clear()
    n = setting()
    if n == 0:
        return None
    groups = groups_for(n)
    if not any(groups.values()):
        return None                                     # nothing chosen: the plain level, byte for byte
    used, done = set(), {}
    for s in m.sectors:
        place = s.get("d_look")
        if not place:
            continue
        k = groups[PLACE_GROUP[place]]
        if not k:
            continue
        mod = module(k)
        spec = mod.PLACES.get(place, {})
        assert set(spec) <= set(KEYS) | {"bottom"}, (k, place, spec)
        plain_side = s["side"] == s["wall"]             # (udmf: a sector's side is its wall unless given)
        for key, field in KEYS.items():
            if key in spec:
                s[field] = spec[key]
        if "side" not in spec and plain_side:
            s["side"] = s["wall"]
        if "bottom" in spec:
            h = s["ceil"] - s["floor"]
            if h < spec["bottom"]:
                s["lift"] = h - spec["bottom"]          # udmf: a hung wall drawn -lift lower (offsety)
        used |= {s[f] for f in ("wall", "ftex", "ctex", "side")}
        m.align |= set(getattr(mod, "ALIGN", ())) & {s["wall"], s["side"]}
        if spec:
            done[place] = k
    if room and groups[PLACE_GROUP[room]]:
        wall = module(groups[PLACE_GROUP[room]]).PLACES[room]["wall"]
        for a, b in openings:
            m.line(a, b, upper=wall, dontpegtop=True)
    check_iwad(used)
    NOTES.append("MAP26's look: " + ", ".join(f"{g} {groups[g]}" for g in GROUPS) + f"; {len(done)} places dressed")
    return groups


def check_iwad(names):
    """Every Doom name a look uses is one doom2.wad has (when it is there: tools/classic.py's run); Ajar's own (AJ...)
    are ajar.pk3's, which is always loaded with ajar-classic.pk3."""
    import look25
    if not os.path.exists(look25.IWAD):
        NOTES.append(f"the Doom names not checked: no IWAD at {look25.IWAD}")
        return
    tex, flats, _ = look25.iwad_names(look25.IWAD)
    bad = sorted(nm for nm in names if not nm.startswith("AJ") and nm not in tex and nm not in flats)
    assert not bad, f"MAP26's look names what doom2.wad does not have: {bad}"
