"""MAP25 "Open Door Policy": the leak as a graph, and the check the build runs (PLAN.md, "MAP25 "Open Door Policy":
the first version, as decided", "Nothing can be lost; how it is proved"; tools/map_opendoor.py builds the level
from the numbers here, src/zscript/leak.zs is the engine's rule).

    python3 tools/puzzle25.py            the check, its figures
    python3 tools/puzzle25.py steps      ... and the seven steps, played in the model, line by line

The level NOW is cut into regions (REGIONS); a region is taken while a chain of open edges joins it to the source
(SRC). An edge is a fire door left open THEN (FIRE: its cause's tid, the two regions, its setting at the start), or
a colour door left hanging THEN: its old self NOW in a frame of a region (FRAMES) joins that region to the region of
its far side (FAR). D9 cannot be shut (the cables hold it open THEN), so H is always taken, as the source is. D1
cannot be left open (SHUT, 2026-11-29: its closer shuts it THEN a few seconds after it is opened; PLAN.md "MAP25: RED
is needed: D1 shuts itself"), so the hall is never joined to A through it: its setting is always 0.

The player walks NOW between places (PLACES, a region each, some regions cut in two by something that is there
only taken or only untaken: W3's stair, the strongroom's Doom door ...) by the links in walks_now(), and THEN
between the places THEN by walks_then() (a fire door THEN is gone through by opening it and shutting it again
behind: THEN is one piece). A hung door joins places: the clocked door its frame NOW and THEN; a colour door its
frame's place and its far side's place at the frame's time; an old door NOW (a colour door hung THEN) its frame's
place NOW and its far side's place NOW. A Doom key (KEYS) lies in its region and is there only while that region
is taken; picked up it is the player's for good. The source is one place on foot (SRC): Entryway's ledge behind its
start, where the throat comes in, is a lift (classic.py, Piece.lift, 2026-11-29), so the way back south from
Entryway's room to the throat is there (before, a drop of 48 into the room was one way).

What the check shows (check(), the build stops on the first thing that does not hold):
  * for every setting of the fire doors the way through sets (WAY_DOORS; every other one open, D1 shut) and every place
    RED and GREEN can be (leaning at home, or hung in any frame NOW or THEN), with the clocked door in the hall's
    frame 101 and BLUE leaning in its closet: every place NOW is reached on foot from the hall but those that only
    a door leads to (E1, entered through a door that hangs there) and the upper spine while W3 is taken (its stair
    a pit); every place THEN is reached; and each of the four doors can be fetched from where it is;
  * the seven steps, played (steps()): each key and door is where the step needs it, and the step is needed (what
    it gets is not to be had in the state before it);
  * no shorter way (no_shorter()): the upper spine has no way up NOW but W3's stair, which is there only while W3
    is not taken, and no frame; E1 has no fire door, and is never taken in any setting of the fire doors without
    a door left hanging in one of its frames; the brass frame is covered in every setting with DN open;
  * RED is needed (red_needed()): while RED and BLUE are at home, in every setting of the fire doors, wherever GREEN
    hangs or leans and wherever the clocked door hangs, E1 is not taken (so the red skull is not there), no way leads
    into the strongroom without the blue card (so RED stays at home) nor through the machine's second mouth without
    the red skull (so BLUE, AFTER in the hall, stays there; until 2026-12-03 the machine hall's closet): no red skull
    without the blue card. "Every setting" is proved by the leak's being
    monotone: an edge more open takes no region less, so a region not taken with every fire door open (D1 shut: it
    cannot be open) is taken in no setting; the settings of WAY_DOORS are walked besides.
The second version (PLAN.md, "MAP25, second version, part A", "part B" and "the two parts joined", 2026-11-30):
  * the trip to the theatre (theatre_check, step 5b; PLAN.md "MAP25: the field trials room and the crew's job"): the
    theatre a graph of its own beside THEN's hall, joined to it at THEN's porter's lodge by the turnstile (empty hands
    only) and the Institute's field trials room; the test portal A one way into the lighting booth, where YELLOW leans
    and the only frame is (145): YELLOW hung there is the booth's only way out; the machine's second key lies there
    too, on the fitting crew's toolbox (State.hallkey), so it is not brought out of the booth before YELLOW hangs in
    145; home by portal B, one way, from the office room to the trials room;
  * the experiment (MACHINE, step E, machine_lines): the clocked door into the machine's frame THEN, behind a shutter
    raised by the desk's two keys turned (State.shutter: both keys in their switches, spent); the machine hall's doors
    THEN stand open;
  * the two joined (joined_lines): over the check's states before and after the experiment the level is still
    finished from each; no experiment without the trip; RED still needed.
BLUE and the way out behind the machine (PLAN.md, "MAP25: BLUE and the way out behind the machine (2026-11-30)"): NOW
the machine hall, its corridor, the passage north of Entryway (its neck to Entryway open NOW only while the machine
ran, 2026-12-02 to 12-03), the night room and BLUE's closet (MH_CL, behind a Doom door with the red skull's lock in the
hall's east wall) were one pocket (POCKET), reached only through the clocked door hung THEN in the machine, by the neck
while it hung there, or through BLUE hung outside it (pocket_links; what stands now: below); the clocked door is taken down from the machine THEN alone (its NOW end, 150, is a far side). So BLUE
is never had before the experiment, the way out is built only with the clocked door in the machine (pocket_search),
and the brass frame needs no ledger. The stores' closet keeps its Doom door and holds Doom's supplies.
The machine's first key behind the stores' red door (PLAN.md, "MAP25: the machine's first key behind the stores' red
door (2026-12-02)"): the desk's two switches are empty at the start; the first key (FIRST_KEY, State.firstkey) lies NOW
in the stores' closet (ST_CL, there while the stores are taken, behind the red skull's Doom door), the second in the
theatre's booth (State.hallkey). USE at the desk THEN puts each key in hand into its switch (State.second_in); with both
in they turn (turn_keys). So without the red skull there is no experiment (red_lines).
The second half in after (PLAN.md, "MAP25: the second half in after, the version as decided" and "... (built
2026-12-03)"): the place AFTER (AFTER_PLACES, walks_after: NOW's block later, no leak), reached only by the standing
doorway (153 NOW, 253 AFTER) behind the red skull's Doom door in the machine's second mouth, open while the clocked door
hangs in the machine (doorway_links); MAP21's post NOW is open (its Doom door is the second mouth's) and BLUE leans AFTER
in the hall: steps 6 and 7 fetch it there and hang it in the brass frame AFTER (its cover DN's: clear with DN shut
THEN); hung in the brass frame NOW it ends the level as before (finish_after plays both ends); after_lines.
The machine is the way AFTER, in one step (PLAN.md, "MAP25: the machine is the way AFTER, in one step (built
2026-12-03)"; Vadim: "Far side AFTER only when door set into machine. This way it moves me between AFTER and THEN"):
the clocked door hung THEN in the machine's frame (170) has its other leaf AFTER in the frame at the same spot (210,
the machine's south face AFTER): it joins the machine hall THEN (T_MH) to the machine hall AFTER (A_MH), and nothing
NOW (door_links). The machine has no frame NOW; the second mouth, its red skull's door and the standing doorway are
gone; the red skull's Doom door stands AFTER across the neck to Entryway (NECK_DOOR: its key face the passage's).
NOW the machine hall, the post, the passage and the night room (POCKET) were sealed (12-03 to 12-05: the passage and
the night room opened NOW again on 12-05, below): no way in on foot or through the machine; BLUE's far side NOW (the
night room) the only door that opened there, a dead end (pocket_links). The level
ends only with BLUE in the brass frame AFTER (NOW's is no frame). A colour door hung NOW or THEN in a frame whose spot
has a frame AFTER (161, 162, 164) has an old self there AFTER, shut, rusted: that frame AFTER takes nothing while it
hangs, and a door hung AFTER there keeps a colour door out of the frame at its spot NOW and THEN (old_after_lines).
The yellow door NOW (PLAN.md, "MAP25: the yellow door NOW, the cloakroom's backpack, AFTER one storey and its frames old
(built 2026-12-05)"; Vadim: "maybe we could show here yellow door as before"): the stub of the passage south of the
yellow door is a place of its own NOW (SRC_ST, below); the passage beyond the yellow door (SRC_P2) and the night room
NOW (BLUE's far side, no frame: a dead end) are reached on foot from it with the yellow card, and back to it without a
key (walks_now); DN as its cause has it. The machine hall's
doorway in the stub is the passage's wall NOW: the machine hall NOW with its corridor and the ruined post (POCKET: MH,
MH_CL) is sealed, never reached, on foot or through any door (pocket_links). Nothing hangs NOW north of the neck: no
frame there.
Since 2026-12-05 (PLAN.md, "MAP25: the red skull's door at the neck stands open NOW (built 2026-12-05)") the red skull's
Doom door of AFTER stands across the neck NOW too; since "MAP25: the red skull's door at the neck is shut NOW, its lock
to Entryway (built 2026-12-05)" it is shut NOW, AFTER's door mirrored: from Entryway's side (SRC) the red skull's lock,
from the stub (SRC_ST) no key; once open it stays open (nothing shuts it again). So the stub NOW is a place of its own:
SRC to SRC_ST only with the red skull, SRC_ST to SRC always, and the yellow door joins the stub (not Entryway) to
SRC_P2 (walks_now). Whoever stands in the stub with the neck's door still shut came from behind the yellow door and is
never shut in (stub_lines).
"""
import itertools
import sys

# --- the regions (leak.zs: a bit each, 1..30) ---------------------------------------------------------------------
HALL, A, B, C, D, E, F, G, H = range(1, 10)          # the hall; the spine's stretches A (by the hall) to H (by the source)
W1, E1, E2, W3, E3, W4, E4, ST, NS = range(10, 19)   # the wings, E1 the sealed specimen room; ST the stores, NS the north stair
U1, U2, U3, U4 = range(19, 23)                       # the upper spine
DUCT, NIGHT, SRC, LODGE = range(23, 27)              # the duct; the night room; the source (the throat, Entryway); the porter's lodge
STRETCHES = (A, B, C, D, E, F, G, H)
REGIONS = {HALL: "the hall", A: "A", B: "B", C: "C", D: "D", E: "E", F: "F", G: "G", H: "H",
           W1: "W1 the dispensary", E1: "E1 the specimen room", E2: "E2 the strongroom wing", W3: "W3 the stair wing",
           E3: "E3 the reading rooms", W4: "W4 the laboratories", E4: "E4 the canteen", ST: "the stores",
           NS: "the north stair", U1: "U1", U2: "U2", U3: "U3", U4: "U4", DUCT: "the duct", NIGHT: "the night room",
           SRC: "the source (the throat, Entryway)", LODGE: "the porter's lodge"}
SOURCES = {SRC}

# --- the fire doors: name -> (the cause's tid, region, region, start setting THEN: 0 shut, 1 open) --------------------
FIRE = {
    "D1": (61, HALL, A, 0), "D2": (62, A, B, 1), "D3": (63, B, C, 1), "D4": (64, C, D, 1), "D5": (65, D, E, 1),
    "D6": (66, E, F, 1), "D7": (67, F, G, 1), "D8": (68, G, H, 1), "D9": (69, H, SRC, 1),
    "FW1": (71, A, W1, 1), "FE2": (72, C, E2, 1), "FW3": (73, D, W3, 1), "FE3": (74, D, E3, 1), "FW4": (75, E, W4, 1),
    "FE4": (76, F, E4, 1), "FST": (77, G, ST, 1), "FNS": (78, G, NS, 1),
    "DU1": (81, W3, U1, 1), "DUa": (82, U1, U2, 1), "DUb": (83, U2, U3, 1), "DUc": (84, U3, U4, 1), "DU2": (85, NS, U4, 1),
    "HS": (86, E3, DUCT, 1), "HN": (87, DUCT, E4, 1),
    "DN": (88, SRC, NIGHT, 1),
}
HELD = {"D9"}                        # cannot be shut: THEN the machine's cables run through it
SHUT = {"D1"}                        # cannot be left open: THEN its closer shuts it a few seconds after it is opened
WAY_DOORS = ("FW3", "DU1", "DN")     # the fire doors the way through sets (the check's states)

# --- frames (NOW line id -> region; THEN's is + 20) and far sides (colour -> region NOW) ---------------------------------
THEN_ID = 20
FRAMES = {101: HALL, 102: HALL, 103: B, 104: D, 105: F, 106: H, 107: W1, 108: E2, 109: W3, 110: E3, 111: W4, 112: E4,
          113: ST, 114: NS, 115: E1, 116: E1, 118: LODGE}
BRASS = 117                          # the night room's brass frame: BLUE's alone; NOW no frame since 2026-12-03 (its
                                     # recess a shut frame: no way out); AFTER BRASS_AFTER (177), covered while DN is open
RED, BLUE, GREEN = 1, 2, 3           # (ajarmap's colours)
CLOCKED = 10
FAR = {RED: H, BLUE: NIGHT, GREEN: HALL}
# the machine hall (tools/map_opendoor_machine.py; PLAN.md, "MAP25, second version, part B" and "MAP25: the machine is
# the way AFTER, in one step"): its frame MACHINE + 20 THEN takes the clocked door only, with the shutter up
# (State.shutter: the desk's two keys turned, the first from the stores' closet, FIRST_KEY, State.firstkey, the second
# from the toolbox in the theatre's booth, theatre_trip, State.hallkey), and is not one of the leak's frames (no region
# join); hung there the clocked door joins the hall THEN (T_MH) to the hall AFTER (A_MH: its other leaf in the frame at
# the same spot AFTER, MACHINE + 3 x THEN_ID, 210), and it is taken down again THEN alone (the leaf AFTER is not taken).
# The machine has no frame NOW. THEN the hall's doors onto the passage stand open. NOW the hall with its corridor (MH)
# and MAP21's post, ruined (MH_CL) are the pocket, sealed: its doorway in the passage the passage's wall NOW, no frame in
# it, nothing opens into it (since 2026-12-05; from 2026-12-03 to 12-05 the pocket held the passage and the night room
# too, the neck to Entryway shut for good, and BLUE's far side NOW opened into it). The passage south of the yellow door
# is the stub (SRC_ST) NOW, behind the neck's red skull's door, the passage beyond it SRC_P2, the night room NIGHT:
# reached on foot with the yellow card
MACHINE = 150
POCKET = {"MH", "MH_CL"}
NORTH_NOW = {"SRC_P2", "NIGHT"}      # NOW beyond the yellow door: the passage's north end, DN, the night room
# AFTER the red skull's Doom door across the neck between Entryway's piece (A_SRC) and the passage (A_MH): from the
# passage the red skull (lock 129; once open it stays open), from Entryway's side no key (map_opendoor.NECK_DOOR); NOW
# (since 2026-12-05) the same door mirrored, its lock to Entryway: SRC to the stub SRC_ST (walks_now)
NECK_DOOR = ("A_MH", "A_SRC")
NAMES = {RED: "RED", BLUE: "BLUE", GREEN: "GREEN", CLOCKED: "the clocked door"}

# --- places NOW (a region each) and what joins them ---------------------------------------------------------------------
PLACES = {"HALL": HALL, "LODGE": LODGE, "LODGE_CL": LODGE, "W1": W1, "E1": E1, "E2": E2, "E2_ST": E2, "W3": W3,
          "W3_HEAD": W3, "E3": E3, "W4": W4, "E4": E4, "ST": ST, "ST_CL": ST, "NS": NS, "NS_HEAD": NS,
          "U1": U1, "U2": U2, "U3": U3, "U4": U4, "DUCT": DUCT, "NIGHT": NIGHT, "SRC": SRC, "SRC_ST": SRC,
          "SRC_P2": SRC, "MH": SRC,
          "MH_CL": SRC,
          **{n: r for n, r in zip("ABCDEFGH", STRETCHES)}}
PLACE_OF = {HALL: "HALL", LODGE: "LODGE", W3: "W3", NS: "NS", E2: "E2", ST: "ST", SRC: "SRC"}     # a region's main place
for _n, _r in PLACES.items():
    PLACE_OF.setdefault(_r, _n)
FRAME_PLACE = {n: PLACE_OF[r] for n, r in FRAMES.items()}
FRAME_PLACE[BRASS] = "NIGHT"                 # (the brass frame AFTER's place, A_NIGHT; NOW no frame)
FRAME_PLACE[MACHINE] = "MH"
FAR_PLACE = {RED: "H", BLUE: "NIGHT", GREEN: "HALL"}
# where a fire door is walked through NOW (its two places), where it is not a region's main place
FIRE_PLACES = {"DU1": ("W3_HEAD", "U1"), "DU2": ("NS_HEAD", "U4"), "DN": ("SRC_P2", "NIGHT")}
# Doom's keys: name -> (editor number, the place it lies in); there only while that place's region is taken
KEYS = {"blue card": (5, "W1"), "yellow card": (6, "U3"), "red skull": (38, "E1")}
# the machine's first key (ledger25.zs AjarFirstKey): (editor number, the place it lies in); there only while that
# place's region is taken (one of Doom's things of the stores), behind the red skull's Doom door; picked up it is the
# player's until the desk's first switch takes it
FIRST_KEY = (20241, "ST_CL")
# the doors at the start: (leaning, place) or (hung, frame id NOW / THEN)
START_DOORS = {CLOCKED: ("lean", "HALL"), GREEN: ("lean", "HALL"), RED: ("lean", "E2_ST"), BLUE: ("lean", "A_HALL")}
UPPER = {"U1", "U2", "U3", "U4"}

# --- AFTER (PLAN.md, "MAP25: the second half in after, the version as decided" and "... (built 2026-12-03)") --------
# The place AFTER (tools/map_opendoor_after.py): NOW's block again, later, Doom's, no region and no leak. Its places
# (A_ + NOW's place): A_MH (the machine hall, the post, the corridor, the passage south of the yellow door), A_SRC_P2 beyond
# the yellow door, A_NIGHT, A_SRC (the neck, Entryway's piece or the stand-in, the throat, the vestibule), the spine
# A_H..A_A, A_HALL, and the wings that are built AFTER; no floor above, no stairs, no duct, no lodge. It is reached
# only through the clocked door hung in the machine (THEN's hall to A_MH; until 2026-12-03 by the standing doorway in
# the machine's second mouth), and from A_MH south only by the red skull's door at the neck (NECK_DOOR). AFTER every fire door built there is walked through
# both ways in every setting (shut THEN: a Doom door the player opens), the yellow door takes the yellow card (from
# beyond it, none), E1's doorway is open, so are the strongroom's and the stores' closet's (no doors). The frames
# AFTER are the hall's two and D's (FRAMES_AFTER: 161, 162, 164); far sides AFTER RED's in H, GREEN's in the hall,
# BLUE's in the night room; the brass frame AFTER (BRASS_AFTER, 177: in the model BRASS hung "after") takes BLUE
# alone and is clear exactly while DN is shut THEN (its cover has DN's tag). No door hung NOW or THEN reaches AFTER: a
# colour door hung NOW or THEN in 101, 102 or 104 has an old self AFTER in that frame, shut (then.zs OldHang, since
# 2026-12-03), which fills it and joins nothing (State.frame_free); the clocked door takes no frame AFTER (its leaf
# AFTER in the machine is the far leaf of 170). BLUE leans AFTER in the hall.
AFTER_PLACES = {"A_MH", "A_MH_CL", "A_SRC_P2", "A_NIGHT", "A_SRC", "A_HALL", "A_W1", "A_E1", "A_E2", "A_E2_ST", "A_W3",
                "A_E3", "A_W4", "A_E4", "A_ST", "A_ST_CL", "A_NS", *("A_" + n for n in "ABCDEFGH")}
FRAMES_AFTER = (101, 102, 104)      # NOW's ids of the frames built AFTER as well (161, 162, 164)
NO_AFTER = {"DU1", "DUa", "DUb", "DUc", "DU2", "HS", "HN"}     # fire doors with no leaf AFTER (what they join is not)
# the fire doors the way through shuts THEN before it goes south AFTER (tools/smoke_MAP25_1.cfg, map25.zs MODE=1):
# the spine's D2..D8, the wings' that are AFTER, DN
SHUT_FOR_AFTER = ("D2", "D3", "D4", "D5", "D6", "D7", "D8", "FW1", "FE2", "FW3", "FE3", "FW4", "FE4", "FST", "FNS", "DN")


def place_doors():
    for name, (tid, a, b, start) in FIRE.items():
        yield name, FIRE_PLACES.get(name, (PLACE_OF[a], PLACE_OF[b]))


_MEMO = {}                           # (the checks look at many states alike: walks_now, walks_then and taken remembered)


def walks_now(taken, keys):
    """The links on foot NOW, (from, to), in a state of the leak (`taken`, a bit per region) with `keys` in hand."""
    k = ("now", taken, frozenset(keys))
    if k not in _MEMO:
        _MEMO[k] = _walks_now(taken, keys)
    return list(_MEMO[k])


def _walks_now(taken, keys):
    t = lambda r: bool(taken >> r & 1)
    out = []
    for name, (p, q) in place_doors():
        out += [(p, q), (q, p)]                                   # shut THEN: a Doom door by USE; open: open
    if t(LODGE):
        out += [("LODGE", "LODGE_CL"), ("LODGE_CL", "LODGE")]      # the lodge's closet: a Doom door, no lock
    if t(E2):
        out += [("E2_ST", "E2")] + ([("E2", "E2_ST")] if "blue card" in keys else [])
    if t(ST):
        out += [("ST_CL", "ST")] + ([("ST", "ST_CL")] if "red skull" in keys else [])    # (Doom's supplies)
    out += [("MH_CL", "MH"), ("MH", "MH_CL")]                     # MAP21's post, ruined, open (in the sealed pocket:
                                                                  # nothing leads into the machine hall NOW)
    if not t(W3):
        out.append(("W3", "W3_HEAD"))                              # W3's stair: whole only while W3 is not taken
    out.append(("W3_HEAD", "W3"))                                  # (down: the stair, or a drop into the pit)
    out.append(("NS_HEAD", "NS"))                                  # the north stair's upper flight and a drop: down only
    # the neck's red skull's Doom door NOW (since 2026-12-05, map_opendoor.NECK_DOOR): from Entryway's side (SRC) the
    # red skull's lock, from the stub (SRC_ST) no key; once open it stays open. Keys are never lost and nothing shuts
    # it again, so "open" needs no state of its own: whoever opened it holds the red skull still
    if "red skull" in keys:
        out.append(("SRC", "SRC_ST"))
    out.append(("SRC_ST", "SRC"))
    if "yellow card" in keys:
        out.append(("SRC_ST", "SRC_P2"))                           # the yellow door from the stub of the passage
    out.append(("SRC_P2", "SRC_ST"))                               # from beyond it, no key
    return out


def walks_then():
    """THEN on foot: every fire door (opened, gone through, shut again), the stairs whole, E1's and the lodge's
    ordinary doorways (NOW walled up), the passage north of Entryway and the machine hall (NOW a pocket), and east of
    the hall MAP21's security post with the corridor's first stretch (T_MH_CL: NOW BLUE's place, the post ruined;
    PLAN.md "MAP25: the machine hall's surroundings as MAP21's"): open from the hall. The stretch is a place of its own
    (STRETCH) since 2026-12-28: the goods way is sealed on the 15th, only the turnstile leads there (turnstile_links)."""
    if "then" in _MEMO:
        return list(_MEMO["then"])
    out = []
    for name, (p, q) in place_doors():
        out += [(p, q), (q, p)]
    for p, q in (("HALL", "LODGE"), ("A", "E1"), ("W3", "W3_HEAD"), ("NS", "NS_HEAD"), ("SRC", "SRC_P2"),
                 ("SRC", "MH"), ("MH", "MH_CL")):     # (THEN: the passage's neck to Entryway, the machine hall's
                                                         # doors standing open, its doorway east into the post)
        out += [(p, q), (q, p)]
    _MEMO["then"] = [("T_" + p, "T_" + q) for p, q in out]
    return list(_MEMO["then"])


THEN_PLACES = {"T_" + p for p in PLACES if p not in ("LODGE_CL", "E2_ST", "ST_CL", "SRC_ST")}  # (the closets: NOW
                                                        # only; MH_CL THEN is the security post;
                                                        # the stub THEN is T_SRC's: the neck open, no door)
# the corridor's first stretch THEN, east of the post, to its grille: no frame, nothing to take; joined to the post by the
# turnstile alone (a squeeze, tools/ajarmap.py: empty hands only, both ways), the goods way beside it sealed for the
# experiment (post21.goods_sealed; PLAN.md, "The same places that differ between maps", 3)
STRETCH = "T_MH_ST"
THEN_PLACES.add(STRETCH)


def turnstile_links(doors):
    """The turnstile's links with the doors as they are: both ways, none with a door in hand."""
    if any(w[0] == "carried" for w in doors.values()):
        return []
    return [("T_MH_CL", STRETCH), (STRETCH, "T_MH_CL")]


def walks_after(keys):
    """AFTER on foot: every fire door built AFTER both ways (a shut one by USE), D9 open, E1's doorway, the strongroom's
    and the stores' closet's open doorways, the post's, the neck's red skull's Doom door (NECK_DOOR: from the passage
    the red skull; from Entryway's side none), the yellow door (the yellow card from the machine hall's side; from
    beyond it, none)."""
    out = []
    for name, (p, q) in place_doors():
        if name not in NO_AFTER:
            out += [("A_" + p, "A_" + q), ("A_" + q, "A_" + p)]
    for p, q in (("A", "E1"), ("E2", "E2_ST"), ("ST", "ST_CL"), ("MH", "MH_CL")):
        out += [("A_" + p, "A_" + q), ("A_" + q, "A_" + p)]
    out.append(NECK_DOOR[::-1])
    if "red skull" in keys:
        out.append(NECK_DOOR)
    if "yellow card" in keys:
        out.append(("A_MH", "A_SRC_P2"))
    out.append(("A_SRC_P2", "A_MH"))
    assert {p for l in out for p in l} <= AFTER_PLACES, {p for l in out for p in l} - AFTER_PLACES
    return out


# --- the law ------------------------------------------------------------------------------------------------------------
def taken(fire, olds=()):
    """The regions taken (a bit each): `fire` {name: setting THEN}, `olds` [(region, region)] joined by old doors."""
    k = ("taken", tuple(sorted(fire.items())), tuple(olds))
    if k not in _MEMO:
        _MEMO[k] = _taken(fire, olds)
    return _MEMO[k]


def _taken(fire, olds=()):
    edges = [(a, b) for n, (tid, a, b, s) in FIRE.items() if fire.get(n, s) == 1 and n not in SHUT] + list(olds)
    t = sum(1 << s for s in SOURCES)
    grew = True
    while grew:
        grew = False
        for a, b in edges:
            ia, ib = t >> a & 1, t >> b & 1
            if ia != ib:
                t |= (1 << a) | (1 << b)
                grew = True
    return t


def regions_of(t):
    return [REGIONS[r] for r in sorted(REGIONS) if t >> r & 1]




class State:
    """Where things stand: the fire doors THEN, the doors (colour -> ("lean", place) | ("now", frame) | ("then",
    frame NOW id) | ("carried",)), the keys in hand, the player's place ("T_..." THEN), the machine's first key
    (`firstkey`: "closet", in the stores' closet; "hand"; "desk", in its switch), the second key in hand (`hallkey`, from
    the crew's toolbox in the theatre's booth: theatre_trip) or in its switch (`second_in`), and the desk's keys turned
    (`shutter`: both in their switches, the shutter over frame 170 THEN up, for good)."""

    def __init__(self, fire=None, doors=None, keys=(), at="HALL", hallkey=False, shutter=False, firstkey=None,
                 second_in=False):
        self.fire = {n: s for n, (tid, a, b, s) in FIRE.items()}
        self.fire.update(fire or {})
        self.doors = {**START_DOORS, **(doors or {})}
        self.keys = set(keys)
        self.at = at
        self.hallkey = hallkey
        self.shutter = shutter
        self.firstkey = firstkey or ("desk" if shutter else "closet")
        self.second_in = second_in or shutter
        assert not shutter or (self.firstkey == "desk" and self.second_in and not hallkey)

    def copy(self):
        return State(dict(self.fire), dict(self.doors), set(self.keys), self.at, self.hallkey, self.shutter,
                     self.firstkey, self.second_in)

    def olds(self):
        """The old doors NOW: (frame, colour) of every colour door hung THEN."""
        return [(w[1], c) for c, w in self.doors.items() if c != CLOCKED and w[0] == "then"]

    def taken(self):
        return taken(self.fire, [(FRAMES[f], FAR[c]) for f, c in self.olds()])

    def links(self):
        """Every link the player can walk now (both times), the hung doors' too."""
        t = self.taken()
        out = walks_now(t, self.keys) + walks_then() + walks_after(self.keys)
        out += turnstile_links(self.doors)
        out += door_links(self.doors)
        return out

    def reach(self, frm=None):
        """The places reached from `frm` (the player's place)."""
        frm = frm or self.at
        k = ("reach", frm, tuple(sorted(self.fire.items())), tuple(sorted(self.doors.items())), frozenset(self.keys))
        if k not in _MEMO:
            nxt = {}
            for p, q in self.links():
                nxt.setdefault(p, set()).add(q)
            seen, todo = {frm}, [frm]
            while todo:
                p = todo.pop()
                for q in nxt.get(p, ()):
                    if q not in seen:
                        seen.add(q)
                        todo.append(q)
            _MEMO[k] = frozenset(seen)
        return set(_MEMO[k])

    def where(self, c):
        """The places from which door c is taken down or picked up. The clocked door in the machine only from THEN:
        its leaf AFTER (210) is not taken down (then.zs MachineRefuses), and NOW the machine has no frame."""
        w = self.doors[c]
        if w[0] == "lean":
            return {w[1]}
        if w[0] == "carried":
            return {self.at}
        p = FRAME_PLACE[w[1]]
        if c == CLOCKED:
            return {"T_" + p} if w[1] == MACHINE else {p, "T_" + p}
        return {p} if w[0] == "now" else {"A_" + p} if w[0] == "after" else {"T_" + p}

    def frame_free(self, f, when, door=None):
        """Frame f (NOW id) at `when` ("now", "then", "after") is free: nothing hangs in it, nor an old door NOW; AFTER
        (since 2026-12-03, then.zs OldHang) nor the old self of a colour door hung in it NOW or THEN; NOW or THEN, no
        colour door hangs AFTER in the frame at its spot (OldRefuses: a door at a later time keeps it out), unless the
        door to hang (`door`) is the clocked door, which leaves no old self."""
        for c, w in self.doors.items():
            if when == "after" or w[0] == "after":
                if w == ("after", f) and when == "after":
                    return False
                if when == "after" and c != CLOCKED and w[0] in ("now", "then") and w[1] == f and f in FRAMES_AFTER:
                    return False                       # its old self AFTER, rusted shut
                if w == ("after", f) and when in ("now", "then") and door != CLOCKED:
                    return False                       # a door AFTER at its spot keeps a colour door out
                continue
            if w[0] in ("now", "then") and w[1] == f:
                if c == CLOCKED or w[0] == when or (w[0] == "then" and when == "now"):
                    return False
        return True

    def brass_clear(self):
        return not self.taken() >> NIGHT & 1

    def brass_after_clear(self):
        """The brass frame AFTER: its cover has DN's tag, down while DN is open THEN."""
        return self.fire["DN"] == 0

    def held(self):
        """The clocked door hangs in the machine (170 THEN; its other leaf AFTER in 210)."""
        return self.doors[CLOCKED] == ("now", MACHINE)


def door_links(doors):
    """The links the hung doors make: the clocked door its frame NOW and THEN (in the machine: THEN's hall T_MH and the
    hall AFTER, A_MH, its other leaf there; nothing NOW); a colour door hung NOW its frame's place and its far side's;
    one hung THEN, the old door NOW the same, and THEN its frame's place THEN and its far side's THEN; one hung AFTER
    its frame's place AFTER and its far side's AFTER. An old self AFTER (of a colour door hung NOW or THEN in 101, 102
    or 104) is shut: no link."""
    k = ("doors", tuple(sorted(doors.items())))
    if k not in _MEMO:
        out = []
        for c, w in doors.items():
            if c == CLOCKED and w == ("now", MACHINE):
                out += [("T_MH", "A_MH"), ("A_MH", "T_MH")]      # THEN's hall to the hall AFTER, one step
            elif w[0] == "now":
                p = FRAME_PLACE[w[1]]
                out += [(p, "T_" + p), ("T_" + p, p)] if c == CLOCKED else [(p, FAR_PLACE[c]), (FAR_PLACE[c], p)]
            elif w[0] == "then" and c != CLOCKED:
                p = FRAME_PLACE[w[1]]
                out += [(p, FAR_PLACE[c]), (FAR_PLACE[c], p)]     # the old door NOW (THEN it opens onto THEN's far side)
                out += [("T_" + p, "T_" + FAR_PLACE[c]), ("T_" + FAR_PLACE[c], "T_" + p)]
            elif w[0] == "after":                                 # hung AFTER: onto its far side AFTER (no old door)
                p = "A_" + FRAME_PLACE[w[1]]
                out += [(p, "A_" + FAR_PLACE[c]), ("A_" + FAR_PLACE[c], p)]
        _MEMO[k] = out
    return list(_MEMO[k])


# --- the actions of the steps (each checks what it needs) ---------------------------------------------------------------
class Stuck(Exception):
    pass


def go(s, to, why=""):
    if to not in s.reach():
        raise Stuck(f"{to} is not reached from {s.at}{': ' + why if why else ''}")
    s.at = to


def take(s, c):
    if s.at not in s.where(c):
        raise Stuck(f"{NAMES[c]} is not at {s.at} ({s.doors[c]})")
    if any(w[0] == "carried" for w in s.doors.values()):
        raise Stuck("hands full")
    s.doors[c] = ("carried",)


def hang(s, c, f, when):
    if s.doors[c] != ("carried",):
        raise Stuck(f"{NAMES[c]} is not in hand")
    p = {"now": "", "then": "T_", "after": "A_"}[when] + FRAME_PLACE[f]
    if s.at != p:
        raise Stuck(f"the player is at {s.at}, frame {f} {when} is at {p}")
    if when == "after":
        if c == CLOCKED:
            raise Stuck("the clocked door takes no frame AFTER (in the machine its leaf AFTER is 170's other leaf)")
        if f != BRASS and f not in FRAMES_AFTER:
            raise Stuck(f"no frame {f} AFTER" + (" that takes a door: the machine's is 170's far end" if f == MACHINE
                                                  else ""))
        if f == BRASS and (c != BLUE or not s.brass_after_clear()):
            raise Stuck("the brass frame AFTER refuses (covered: DN open THEN; or not BLUE)")
    elif f == BRASS:
        raise Stuck("the brass frame NOW is no frame (2026-12-03), nor is there one THEN")
    if f == MACHINE:
        if c != CLOCKED:
            raise Stuck("the machine's frame takes only the clocked door")
        if when == "now":
            raise Stuck("the machine has no frame NOW: nothing hangs there")
        if not s.shutter:
            raise Stuck("the shutter is down over the machine's frame (" + empty_switches(s) + ")")
    if not s.frame_free(f, when, c) or (c == CLOCKED and not s.frame_free(f, "then" if when == "now" else "now", c)):
        raise Stuck(f"frame {f} {when} is not free")
    s.doors[c] = ("now", f) if c == CLOCKED else (when, f)       # (the clocked door hangs at both times)


def empty_switches(s):
    """What the desk lacks, as Stuck says it."""
    out = [f"the desk's {n} switch is empty" for n, there in (("first", s.firstkey == "desk"), ("second", s.second_in))
           if not there]
    return "; ".join(out) or "both keys in"


def turn_keys(s):
    """THEN at the machine's desk (USE at its panel): each key in hand that the desk lacks goes into its switch (the
    first into the first, the second into the second), for good; with both in they turn and the shutter goes up for
    good. With no key in hand that the desk lacks, nothing happens."""
    if s.at != "T_MH":
        raise Stuck(f"the desk is in the machine hall THEN, the player is at {s.at}")
    put = False
    if s.firstkey == "hand":
        s.firstkey, put = "desk", True
    if s.hallkey:
        s.hallkey, s.second_in, put = False, True, True
    if not put:
        raise Stuck("no key in hand for the desk: nothing happens (" + empty_switches(s) + ")")
    if s.firstkey == "desk" and s.second_in:
        s.shutter = True


def first_key(s):
    """The machine's first key picked up in the stores' closet NOW (there while the stores are taken)."""
    num, p = FIRST_KEY
    if s.firstkey != "closet":
        raise Stuck("the machine's first key is not in the stores' closet")
    if s.at != p:
        raise Stuck(f"the machine's first key lies in {p}, the player is at {s.at}")
    if not s.taken() >> PLACES[p] & 1:
        raise Stuck(f"the machine's first key is not there: {REGIONS[PLACES[p]]} is not taken")
    s.firstkey = "hand"


def fetch_first(s, why=""):
    """To the stores' closet NOW (behind the red skull's Doom door) for the machine's first key, and back to where the
    player was."""
    back = s.at
    go(s, FIRST_KEY[1], why or "the stores' Doom door (the red skull)")
    first_key(s)
    go(s, back, "back from the stores' closet")


def key(s, name):
    num, p = KEYS[name]
    if s.at != p:
        raise Stuck(f"the {name} lies in {p}, the player is at {s.at}")
    if not s.taken() >> PLACES[p] & 1:
        raise Stuck(f"the {name} is not there: {REGIONS[PLACES[p]]} is not taken")
    s.keys.add(name)


def setfire(s, name, v):
    if not s.at.startswith("T_"):
        raise Stuck(f"{name} is set THEN, the player is at {s.at}")
    if name in HELD:
        raise Stuck(f"{name} cannot be shut")
    if name in SHUT and v:
        raise Stuck(f"{name} cannot be left open: its closer shuts it")
    s.fire[name] = v


def has_key_now(s, name):
    """The key can be picked up from here in this state (its place reached, its region taken)."""
    num, p = KEYS[name]
    return p in s.reach() and bool(s.taken() >> PLACES[p] & 1)


def steps(say=print, experiment=5, trip=True, key_first=False):
    """The way through, in the model; each step says what it needs and that it is needed. The trip to the theatre
    (step 5b) comes after step 5, with empty hands, and the machine's first key from the stores' closet (step 5c, the
    red skull's Doom door) after it (`key_first`: before it); the experiment (step E) after step `experiment` (5: as
    played, hands empty, both keys in hand; 1..4: the check that it cannot come before the red skull,
    experiment_needs_red(): then the trip is made just before it, the first key is not to be had, and step E is
    Stuck at the shutter); BLUE (step 6) only with the clocked door in the machine, from the hall AFTER. `trip` False: no trip at all (the check that the experiment is not had without it: step E is Stuck at
    the shutter). Returns the state at the end (the way out built) and the lines."""
    s = State()
    out = []

    def note(line):
        out.append(line)
        say(line)

    t = s.taken()
    assert not t >> HALL & 1 and all(t >> r & 1 for r in STRETCHES) and not t >> E1 & 1 and t >> NIGHT & 1, regions_of(t)
    note(f"start: D1 shut THEN, the rest open: taken {len(regions_of(t))} of {len(REGIONS)} (not the hall, the "
         "lodge, E1); the night room taken")
    # 1. See it: the clocked door into the hall's frame 101; THEN the white corridor to its far end
    take(s, CLOCKED)
    hang(s, CLOCKED, 101, "now")
    go(s, "T_HALL")
    assert {"T_" + p for p in "ABCDEFGH"} <= s.reach()
    go(s, "HALL")
    note("1  the clocked door in 101: THEN the corridor to its far end, every door of it walked")
    if experiment == 1:
        step_e(s, note, trip)
    # 2. Doom's things are in Doom's rooms: the blue card in W1, taken
    before = has_key_now(s, "blue card")
    off = s.copy()
    off.fire["FW1"] = 0
    assert not has_key_now(off, "blue card"), "the blue card is there with W1 kept shut"
    go(s, "W1", "through D1 by USE, A")
    key(s, "blue card")
    note(f"2  the blue card in W1 (taken: {before}; with FW1 shut THEN it is not there)")
    if experiment == 2:
        step_e(s, note, trip)
    # 3. A Doom door is there only while its room is Doom's: E2's strongroom, RED
    off = s.copy()
    off.fire["FE2"] = 0
    assert "E2_ST" not in off.reach(), "the strongroom is reached with E2 kept shut"
    nokey = s.copy()
    nokey.keys.discard("blue card")
    assert "E2_ST" not in nokey.reach(), "the strongroom is reached without the blue card"
    go(s, "E2_ST")
    take(s, RED)
    note("3  E2 taken: its Doom door (blue card), the strongroom, RED (not reached with FE2 shut, nor without the card)")
    if experiment == 3:
        step_e(s, note, trip)
    # 4. The leak goes round by the floor above: the yellow card in U3, W3's stair
    assert not has_key_now(s, "yellow card"), "the yellow card is to be had before W3 and DU1 are shut"
    go(s, "HALL")
    go(s, "T_HALL", "through the clocked door with RED")
    go(s, "T_W3")
    setfire(s, "FW3", 0)
    go(s, "T_W3_HEAD")
    setfire(s, "DU1", 0)
    go(s, "T_HALL")
    go(s, "HALL")
    t = s.taken()
    assert not t >> W3 & 1 and t >> U3 & 1, regions_of(t)
    go(s, "W3_HEAD", "W3's stair, whole")
    go(s, "U3", "DU1 by USE, U1, U2")
    key(s, "yellow card")
    note("4  THEN FW3 and DU1 shut: W3 Post Box, its stair whole; NOW up it, DU1 by USE, the yellow card in U3 (Doom's)")
    if experiment == 4:
        step_e(s, note, trip)
    # 5. A door left hanging carries the leak: RED hung THEN in E1's frame 115; the red skull through RED's far side in H
    assert not has_key_now(s, "red skull"), "the red skull is to be had before RED hangs THEN in E1"
    go(s, "NS", "U4, DU2 by USE, the north stair's upper flight, the drop")
    go(s, "HALL")
    go(s, "T_HALL")
    go(s, "T_E1", "E1's ordinary door THEN")
    hang(s, RED, 115, "then")
    t = s.taken()
    assert t >> E1 & 1, regions_of(t)
    go(s, "T_HALL")
    go(s, "HALL")
    go(s, "H")
    go(s, "E1", "RED's far side in H, onto old RED in 115")
    key(s, "red skull")
    go(s, "H")
    note("5  RED hung THEN in E1's 115: old RED NOW onto its far side in H, E1 taken; in from H: the red skull")
    # 5b. the theatre THEN (hands empty): the machine's second key; 5c. NOW the stores' closet: the machine's first key
    def key_step():
        if s.firstkey != "closet":
            return
        nored = s.copy()
        nored.keys.discard("red skull")
        assert FIRST_KEY[1] not in nored.reach(), "the stores' closet without the red skull"
        assert s.taken() >> PLACES[FIRST_KEY[1]] & 1, "the stores are not taken"
        go(s, FIRST_KEY[1], "G, FST, the stores, their Doom door (the red skull)")
        first_key(s)
        note("5c NOW the stores' closet (G, FST, the stores, their Doom door: the red skull): the machine's first key, "
             "Doom's (there while the stores are taken), beside the soul sphere and the blue armour")
    if key_first:
        key_step()
    if trip and not (s.hallkey or s.second_in):
        assert POCKET.isdisjoint(s.reach()), "the pocket NOW before the trip"
        note(theatre_trip(s))
    if not key_first:
        key_step()
    assert s.held() or POCKET.isdisjoint(s.reach()), "the pocket NOW (BLUE's closet) before the experiment"
    if experiment == 5:
        step_e(s, note, trip)
    # 6. AFTER (2026-12-03): the clocked door in the machine (again, if it came out after an early experiment); through
    # it, one step, the machine hall AFTER (its other leaf in the machine's frame AFTER); the red skull's Doom door at
    # the neck; the horde seen; back THEN through the machine to shut the spine's doors, the wings' and DN; AFTER
    # again, south on foot to the hall AFTER, BLUE
    if not s.held():
        go(s, "T_HALL", "the clocked door in 101")
        take(s, CLOCKED)
        go(s, "T_MH")
        hang(s, CLOCKED, MACHINE, "then")
        note("E' the clocked door down from 101 THEN, into the machine again (170): it runs again")
    go(s, "A_MH", "through the clocked door in the machine: the machine hall AFTER, one step")
    assert POCKET.isdisjoint(s.reach()), "the pocket NOW with the clocked door in the machine"
    nokey = s.copy()
    nokey.keys.discard("red skull")
    r = nokey.reach()
    assert {"A_MH", "A_MH_CL"} <= r and "A_SRC" not in r and "A_HALL" not in r, "AFTER's south without the red skull"
    stopped = s.copy()
    stopped.doors[CLOCKED] = ("now", 101)
    stopped.at = "T_MH"
    assert AFTER_PLACES.isdisjoint(stopped.reach()), "AFTER with the machine stopped"
    go(s, "A_SRC", "the red skull's Doom door at the neck: the vestibule's steps, the horde seen")
    go(s, "T_MH", "back THEN through the machine")
    for name in SHUT_FOR_AFTER:
        go(s, "T_" + FIRE_PLACES.get(name, (PLACE_OF[FIRE[name][1]], PLACE_OF[FIRE[name][2]]))[0], f"THEN to {name}")
        setfire(s, name, 0)
    go(s, "A_MH", "back through the machine, AFTER")
    assert s.doors[BLUE] == ("lean", "A_HALL") and "A_HALL" in s.reach()
    go(s, "A_HALL", "AFTER: the neck's door, D9, the spine southwards a door at a time (each by USE), D1")
    take(s, BLUE)
    note(f"6  through the clocked door in the machine ({MACHINE + THEN_ID}), one step, into the machine hall AFTER (its "
         f"other leaf in {MACHINE + 3 * THEN_ID}): the post, the passage reached, not the neck's south without the red "
         f"skull (its Doom door, the passage's side), nothing AFTER with the machine stopped; the horde seen from the "
         f"vestibule; back THEN through the machine: {', '.join(SHUT_FOR_AFTER)} shut; AFTER again, south on foot, "
         f"each door by USE, D1, the hall AFTER: BLUE")
    # 7. The way out AFTER: north on foot, the yellow door (the yellow card), DN (shut THEN: the cover over the brass
    # frame AFTER is up), BLUE in the brass frame AFTER
    assert s.brass_after_clear(), "the brass frame AFTER covered with DN shut"
    o = s.copy()
    o.fire["DN"] = 1
    assert not o.brass_after_clear()
    nokey = s.copy()
    nokey.keys.discard("yellow card")
    assert "A_NIGHT" not in nokey.reach(), "the night room AFTER on foot without the yellow card"
    go(s, "A_NIGHT", "north on foot AFTER: the spine, D9, the neck's open door, the passage, the yellow door, DN by USE")
    hang(s, BLUE, BRASS, "after")
    assert s.held()
    note("7  north on foot AFTER (the spine, D9, the neck's door open, the machine hall's passage, the yellow door: the yellow "
         "card, DN by USE): the brass frame AFTER clear (its cover has DN's tag: up while DN is shut THEN), BLUE in it: "
         "the way out (the clocked door in the machine)")
    return s, out


PARK = 106                          # H's frame: a door in hand waits there NOW while the clocked door is carried


def step_e(s, note, trip=True):
    """E. The experiment: with a door in hand (RED, after step 3 or 4) it waits in H's frame PARK NOW (a door is put
    down only by hanging it); the trip to the theatre first if it is not made yet (`trip`); THEN the clocked door down
    from 101, along the spine THEN, H, D9, the anteroom, the passage, the machine hall's open doors; the shutter down
    over the machine's frame (it takes nothing) until both keys are in the desk's switches and turned (the first from
    the stores' closet, the second the theatre's: USE at the desk puts in what is in hand); hung in the machine (170):
    it runs; through it, one step, the machine hall AFTER, quiet. As played (after 5b and 5c) that is all, hands empty
    (BLUE is AFTER in the hall, beyond the neck's red skull's door). Early (after steps 1..4: experiment_needs_red) the first key is not
    had and the clocked door stops at the shutter (Stuck); the code after that (the door taken down again THEN, hung
    back in 101, the door in hand taken again) is kept for a way that would get that far."""
    assert not s.held() and s.doors[CLOCKED] == ("now", 101)
    assert POCKET.isdisjoint(s.reach()), "the pocket NOW (BLUE's closet) is reached before the experiment"
    assert s.doors[BLUE] == START_DOORS[BLUE], "BLUE had before the experiment"
    carried = [c for c, w in s.doors.items() if w == ("carried",)]
    for c in carried:
        go(s, FRAME_PLACE[PARK])
        hang(s, c, PARK, "now")
    if trip and not (s.hallkey or s.second_in):
        theatre_trip(s)
    go(s, "T_HALL", "the clocked door in 101")
    take(s, CLOCKED)
    assert POCKET.isdisjoint(s.reach()) and "HALL" not in s.reach(), "a way NOW with the clocked door in hand THEN"
    go(s, "T_MH", "THEN: the spine, H, D9, the anteroom, the passage, the machine hall's doors")
    try:
        hang(s.copy(), CLOCKED, MACHINE, "then")
        raise AssertionError("the machine's frame takes the door with the shutter down")
    except Stuck:
        pass
    turn_keys(s)
    hang(s, CLOCKED, MACHINE, "then")
    assert s.held()
    go(s, "A_MH", "through the clocked door: the machine hall AFTER, quiet")
    assert POCKET.isdisjoint(s.reach()), "the pocket NOW through the machine"
    back = bool(carried) or s.doors[RED] == ("lean", "E2_ST") or "red skull" not in s.keys
    if back:
        go(s, "T_MH", "back through the machine's door")
        take(s, CLOCKED)
        go(s, "T_HALL")
        hang(s, CLOCKED, 101, "then")
        for c in carried:
            go(s, FRAME_PLACE[PARK], "NOW through 101")
            take(s, c)
    note("E  the experiment: " + (f"{NAMES[carried[0]]} hung NOW in H's {PARK} (hands needed); " if carried
                                  else "hands empty; ")
         + f"THEN the clocked door down from 101, along the spine THEN to the machine hall (its doors open), the "
         f"shutter down over the machine's frame until both keys are in the desk's switches and turned (USE at the "
         f"desk: the first from the stores' closet, the second the theatre's, both in at once), hung in the machine "
         f"({MACHINE + THEN_ID}): it runs; through it ({MACHINE + 3 * THEN_ID}, its other leaf AFTER), the machine hall "
         f"AFTER, quiet" + ("; back THEN through it, the door taken down again (the machine stops) and hung in 101"
                          + (f", {NAMES[carried[0]]} taken down again" if carried else "") if back else ""))


# --- nothing can be lost ------------------------------------------------------------------------------------------------
def positions(c, after=False):
    """Every place door c can be: leaning at home, hung NOW or THEN in a frame that takes it; `after`: AFTER too (the
    hall's two and D's, BLUE the brass frame AFTER), which is had only once the machine has run. (No brass frame NOW
    since 2026-12-03.)"""
    yield START_DOORS[c]
    for f in FRAMES:
        yield ("now", f)
        yield ("then", f)
    if after:
        for f in FRAMES_AFTER:
            yield ("after", f)
        if c == BLUE:
            yield ("after", BRASS)


# the desk's keys in the check's states: (the first key: "closet", "hand", "desk" in its switch; the second: "none" not
# had, "hand", "in" its switch); both in is the shutter up
DESKS = [(f, k) for f in ("closet", "hand", "desk") for k in ("none", "hand", "in")]


def desk_state(desk):
    first, second = desk
    return dict(firstkey=first, hallkey=second == "hand", second_in=second == "in",
                shutter=first == "desk" and second == "in")


def the_states(machine=False, desk=None, keys=None):
    """The check's states, (state, where from, what): the way doors' settings x RED x GREEN (check_states), BLUE at
    home; `machine` the clocked door in the machine (else in 101), each from the machine hall THEN, AFTER and the hall
    AFTER;
    `desk` the machine's two keys (DESKS; default: both in their switches after the experiment, which needs them, both
    where they lie before it); `keys` Doom's keys in hand (default: all of them)."""
    desk = desk or (("desk", "in") if machine else ("closet", "none"))
    after = desk == ("desk", "in")                     # (a door AFTER: only once the machine has run, the shutter up)
    for bits in itertools.product((0, 1), repeat=len(WAY_DOORS)):
        fire = dict(zip(WAY_DOORS, bits))
        for red in positions(RED, after):
            for green in positions(GREEN, after):
                if red[0] != "lean" and green[0] != "lean" and red[1] == green[1] and \
                        ((red[0] == "after") == (green[0] == "after") or red[1] in FRAMES_AFTER):
                    continue                                   # one door to a frame (AFTER: an old self fills it)
                if not machine and (("now", 101) in (red, green) or ("then", 101) in (red, green)):
                    continue                                   # (the clocked door fills 101 and its twin)
                # an old door NOW fills its frame NOW: no colour door hangs there NOW as well
                bad = False
                for c1, w1 in ((RED, red), (GREEN, green)):
                    for c2, w2 in ((RED, red), (GREEN, green)):
                        if c1 != c2 and w1[0] == "then" and w2[0] == "now" and w1[1] == w2[1]:
                            bad = True
                if bad:
                    continue
                clocked = ("now", MACHINE) if machine else ("now", 101)
                for frm in (("T_MH", "A_MH", "A_HALL") if machine else ("HALL",)):
                    s = State(fire, {CLOCKED: clocked, RED: red, GREEN: green}, keys=KEYS if keys is None else keys,
                              **desk_state(desk))
                    what = (f"{fire} RED {red} GREEN {green}" + (f" the clocked door in the machine, from {frm}"
                                                                 if machine else "")
                            + f" the first key {desk[0]}, the second {desk[1]}, the shutter "
                            + ("up" if s.shutter else "down"))
                    yield s, frm, what


def detour(s):
    """The clocked door taken down THEN from the machine (s.held()) and hung in the first frame free for it at both
    times (the hall's 101 or 102, else the next): NOW reached again. Returns (the state, the frame), the player THEN at
    its frame."""
    o = s.copy()
    o.at = "T_MH"
    take(o, CLOCKED)
    f = next(f for f in FRAMES if FRAMES[f] != E1 and o.frame_free(f, "now", CLOCKED) and o.frame_free(f, "then", CLOCKED)
             and "T_" + FRAME_PLACE[f] in o.reach())
    go(o, "T_" + FRAME_PLACE[f])
    hang(o, CLOCKED, f, "then")
    return o, f


STUB_STATES = [0]                    # check_states' states looked at from the stub NOW (stub_lines)


def check_states(machine=False, desk=None):
    """The check's states: the way doors' settings x RED x GREEN; returns (states, the exceptions seen). Every place
    THEN is reached (THEN is at peace: the machine hall's doors stand open), every door but BLUE fetched, the pocket
    NOW (the machine hall, its corridor, the post: sealed) never reached; the passage beyond the yellow door and the
    night room NOW are reached (every key in hand: the neck's door with the red skull, the yellow door from the stub).
    Without `machine` (the clocked
    door in 101): every place NOW but the pocket and those a door alone leads to is reached, AFTER is not, and BLUE,
    leaning AFTER in the hall, is not fetched: not to be had before the experiment. With `machine` (the experiment
    done: RED and GREEN may hang in 101 then): from the machine hall THEN and AFTER and the hall AFTER; AFTER is
    reached; NOW once the clocked door is taken down THEN from the machine and hung outside again (detour()); and the
    level finishable (finishable())."""
    n, seen = 0, {}
    for s, frm, what in the_states(machine, desk):
        n += 1
        t = s.taken()
        r = s.reach(frm)
        assert POCKET.isdisjoint(r), f"{what}: the pocket NOW (sealed) reached"
        if machine:
            assert {"A_MH", "T_MH"} <= r, f"{what}: through the machine"
            assert AFTER_PLACES <= r, f"{what}: AFTER not reached: {sorted(AFTER_PLACES - r)}"
            o, f = detour(s)
            r = r | o.reach()
            assert POCKET.isdisjoint(r), f"{what}: the pocket NOW (sealed) reached once the clocked door is out"
        else:
            assert AFTER_PLACES.isdisjoint(r), f"{what}: AFTER reached before the experiment"
        missing = sorted(set(PLACES) - r)
        allowed = set()
        if t >> W3 & 1:
            allowed |= UPPER | {"W3_HEAD", "NS_HEAD"}  # the floor above NOW: W3's stair is a pit
        allowed |= {"E1", "LODGE"}                     # (only a door leads into E1 NOW, or the lodge)
        if not t >> LODGE & 1:
            allowed.add("LODGE_CL")                    # (the lodge's closet: Doom's only)
        if not t >> E2 & 1:
            allowed.add("E2_ST")
        if not t >> ST & 1:
            allowed.add("ST_CL")
        allowed |= POCKET                              # (sealed NOW: never reached)
        extra = set(missing) - allowed
        assert not extra, f"{what}: NOW not reached: {sorted(extra)}"
        assert THEN_PLACES <= r, f"{what}: THEN not reached: {sorted(THEN_PLACES - r)}"
        for c in (CLOCKED, RED, GREEN, BLUE):
            if c == BLUE:
                assert machine or not s.where(BLUE) & r, f"{what}: BLUE had before the experiment"
                if not machine:
                    continue                           # AFTER, in the hall: not before the experiment
            if not s.where(c) & r:
                # a door in a closet that is Doom's only, or in E1 NOW: fetched once the region is taken
                # again (its fire door opened THEN), or (E1) through the door itself
                if fetch_after(s, c, frm):
                    seen.setdefault(f"{NAMES[c]} fetched after a change THEN", 0)
                    seen[f"{NAMES[c]} fetched after a change THEN"] += 1
                    continue
                raise AssertionError(f"{what}: {NAMES[c]} at {s.doors[c]} cannot be fetched")
        if machine:
            finishable(s, frm, what)
        assert "SRC" in s.reach("SRC_ST"), f"{what}: shut in the stub of the passage NOW"
        assert "T_MH" in s.reach(STRETCH), f"{what}: shut in the corridor's stretch THEN"
        STUB_STATES[0] += 1
        for p in missing:
            seen[p] = seen.get(p, 0) + 1
    return n, seen


def fetch_after(s, c, frm="HALL"):
    """Door c is fetched once every fire door is opened again THEN (the player can reach THEN in every state)."""
    o = s.copy()
    o.fire = {k: 1 for k in FIRE}
    if o.held():
        o, f = detour(o)
        frm = o.at
    return bool(o.where(c) & o.reach(frm))


def finishable(s, frm, what):
    """With the experiment done, the level is finished from s, played to its end in the model (finish_after)."""
    finish_after(s, frm, what)


def finish_after(s, frm, what):
    """The level played to its end from s, the experiment done (the clocked door in the machine, the shutter up; the
    player at `frm`, hands empty): the keys not had are got (the clocked door taken down THEN from the machine and hung
    outside the pocket meanwhile, detour(); the blue card in W1; the red skull: RED fetched, from the strongroom or
    wherever it hangs, hung THEN in E1's 115 or 116, whichever GREEN is not in, and E1 entered NOW by RED's far side in
    H; the clocked door back into the machine); BLUE fetched from the hall AFTER (through the machine, the neck's red
    skull's door); DN shut THEN; BLUE carried on foot to the night room AFTER (the yellow door: the yellow card) and
    hung in the brass frame AFTER (NOW's is no frame since 2026-12-03). Returns the final state."""
    o = s.copy()
    o.at = frm
    assert o.held() and o.shutter and not any(w[0] == "carried" for w in o.doors.values()), what
    assert "yellow card" in o.keys, what
    if not {"blue card", "red skull"} <= o.keys:
        o, f = detour(o)
        if "blue card" not in o.keys:
            go(o, "W1", what)
            key(o, "blue card")
        if "red skull" not in o.keys:
            if not has_key_now(o, "red skull"):
                if not o.where(RED) & o.reach():           # a door kept from the player by a fire door shut THEN: opened
                    for name in WAY_DOORS:
                        if o.fire[name] == 0:
                            p = FIRE_PLACES.get(name, (PLACE_OF[FIRE[name][1]], PLACE_OF[FIRE[name][2]]))[0]
                            go(o, "T_" + p, what)
                            setfire(o, name, 1)
                go(o, next(iter(o.where(RED) & o.reach())), what)
                take(o, RED)
                f2 = next(f2 for f2 in (115, 116) if o.doors[GREEN][0] not in ("now", "then") or o.doors[GREEN][1] != f2)
                go(o, "T_E1", what)
                hang(o, RED, f2, "then")
            assert has_key_now(o, "red skull"), f"{what}: the red skull is not there"
            go(o, "E1", what)
            key(o, "red skull")
        go(o, "T_" + FRAME_PLACE[f], what)
        take(o, CLOCKED)
        go(o, "T_MH", what)
        hang(o, CLOCKED, MACHINE, "then")
    if not o.where(BLUE) & o.reach():
        raise AssertionError(f"{what}: BLUE cannot be fetched")
    go(o, next(iter(o.where(BLUE) & o.reach())), what)
    take(o, BLUE)
    if o.fire["DN"]:
        go(o, "T_SRC_P2", what)
        setfire(o, "DN", 0)
    assert o.brass_after_clear(), f"{what}: the brass frame AFTER covered with DN shut"
    go(o, "A_NIGHT", f"{what}: BLUE on foot to the night room AFTER")
    hang(o, BLUE, BRASS, "after")
    assert o.held(), what
    return o


def no_shorter():
    """Steps 4, 5 and 7 have no shorter way. Returns lines to print."""
    out = []
    # 4: the only link NOW onto the upper floor from below is W3's stair, and it is there only while W3 is untaken
    ups = set()
    for tk in (0, (1 << 31) - 2):                                       # nothing taken; everything taken
        for p, q in walks_now(tk, set(KEYS)):
            if q in UPPER | {"W3_HEAD", "NS_HEAD"} and p not in UPPER | {"W3_HEAD", "NS_HEAD"}:
                ups.add((p, q, tk))
    assert {(p, q) for p, q, tk in ups} == {("W3", "W3_HEAD")} and all(tk == 0 for p, q, tk in ups), ups
    assert not [f for f, r in FRAMES.items() if r in (U1, U2, U3, U4)], "a frame in the upper spine"
    assert PLACES[KEYS["yellow card"][1]] in (U1, U2, U3, U4)
    out.append("step 4: the one way up NOW is W3's stair, there only while W3 is not taken (E5's has lost its lower "
               "flight); the upper spine has no frame; the yellow card is Doom's, in U3")
    # ... and with W3 not taken and U3 taken, over every setting of the doors round them (the rest open)
    round_ = ("FW3", "DU1", "DUa", "DUb", "DUc", "DU2", "FNS", "D4", "D5", "D6", "D7", "D8", "FW1", "D2", "D3")
    ways, best = 0, None
    for bits in itertools.product((0, 1), repeat=len(round_)):
        fire = dict(zip(round_, bits))
        t = taken(fire)
        if not t >> W3 & 1 and t >> U3 & 1:
            ways += 1
            changed = tuple(n for n in round_ if fire[n] != FIRE[n][3])
            if best is None or len(changed) < len(best[0]):
                best = [changed]
            elif len(changed) == len(best[0]):
                best.append(changed)
    assert best and min(len(b) for b in best) == 2 and ("FW3", "DU1") in best, best
    out.append(f"   of {2 ** len(round_)} settings of {len(round_)} doors round W3 and the floor above, {ways} have "
               f"W3 untaken and U3 taken; the fewest changes from the start: {len(best[0])}, "
               + " or ".join("+".join(b) for b in best))
    # 5: E1 has no fire door; never taken without a door left hanging in its frames
    assert not [n for n, (tid, a, b, s) in FIRE.items() if E1 in (a, b)]
    names = [n for n in FIRE if n not in HELD | SHUT]
    every = [taken({n: v for n in names}) for v in (0, 1)]
    olds = [taken({n: 1 for n in names}, [(FRAMES[f], FAR[c])]) for f in FRAMES if FRAMES[f] != E1 for c in FAR]
    assert not any(t >> E1 & 1 for t in every + olds)
    out.append("step 5: E1 has no fire door, so no setting of the fire doors takes it (every door open, every door "
               "shut, and every other frame with a door left hanging in it, looked at); only an old door in 115 or 116")
    # 7: DN open: the night room is taken whatever else stands
    for bits in itertools.product((0, 1), repeat=12):
        fire = dict(zip(names[:12], bits), DN=1)
        assert taken(fire) >> NIGHT & 1
    for c in (RED, GREEN, BLUE):
        for f in FRAMES:
            assert taken({"DN": 1}, [(FRAMES[f], FAR[c])]) >> NIGHT & 1
    for v in (0, 1):
        o = State(fire={"DN": v}, doors={CLOCKED: ("now", MACHINE), BLUE: ("carried",)}, at="A_NIGHT", shutter=True)
        try:
            hang(o, BLUE, BRASS, "after")
            assert not v, "the brass frame AFTER takes BLUE with DN open THEN"
        except Stuck:
            assert v, "the brass frame AFTER refuses BLUE with DN shut THEN"
        n = State(fire={"DN": v}, doors={CLOCKED: ("now", MACHINE), BLUE: ("carried",)}, at="NIGHT", shutter=True)
        try:
            hang(n, BLUE, BRASS, "now")
            raise AssertionError("the brass frame NOW takes BLUE")
        except Stuck:
            pass
    out.append("step 7: with DN open the night room NOW is taken in every setting looked at (4096, and each door left "
               "hanging in each frame); the brass frame AFTER's cover has DN's tag: it takes BLUE with DN shut THEN and "
               "refuses it with DN open; NOW the brass frame is no frame (nothing hangs there, DN open or shut)")
    return out



# --- RED is needed (2026-11-29: the owner finished the level without RED, by GREEN and D1 left open) ----------------
RED_SEALED = [0]                     # red_needed's states: the pocket NOW not reached (pocket_lines)


def red_needed(clocks=None, shutter=False):
    """No red skull without the blue card. Returns (the states, lines to print). While RED leans in the strongroom
    and BLUE AFTER in the hall: E1 is never taken, the strongroom is not entered without the blue card, the stores'
    closet not without the red skull, and AFTER is entered only through the clocked door in the machine (into the
    machine hall AFTER) and not beyond the neck's red skull's door without the red skull; so neither door leaves home and
    E1 stays untaken until the blue card is had. `clocks`: where the clocked door is (default: leaning at home, or in
    any of the leak's frames); `shutter`: the desk's keys turned (the shutter over the machine's frame up). The pocket
    NOW is not reached either (RED_SEALED)."""
    greens = list(positions(GREEN))
    clocks = clocks or [START_DOORS[CLOCKED]] + [("now", f) for f in FRAMES]
    n, e2_in, st_in = 0, set(), set()
    for bits in itertools.product((0, 1), repeat=len(WAY_DOORS)):
        fire = dict(zip(WAY_DOORS, bits))
        for g in greens:
            for c in clocks:
                if c[0] == "now" and g[0] != "lean" and g[1] == c[1]:
                    continue                                   # (the clocked door fills its frame at both times)
                s = State(fire, {CLOCKED: c, GREEN: g}, keys={"yellow card"}, shutter=shutter)
                n += 1
                t = s.taken()
                assert not t >> E1 & 1, f"RED is not needed: {fire} GREEN {g} the clocked door {c}: E1 taken, " \
                                        f"{regions_of(t)}"
                for p, q in s.links():
                    assert q != "E2_ST", f"{fire} GREEN {g} the clocked door {c}: into the strongroom from {p} " \
                                         "without the blue card"
                    assert q != "ST_CL", f"{fire} GREEN {g} the clocked door {c}: into {q} from {p} without the " \
                                         "red skull"
                    assert q not in AFTER_PLACES or p in AFTER_PLACES or \
                        (c == ("now", MACHINE) and (p, q) == ("T_MH", "A_MH")), \
                        f"{fire} GREEN {g} the clocked door {c}: AFTER ({q}) from {p}"
                    assert (p, q) != NECK_DOOR, f"{fire} GREEN {g} the clocked door {c}: the neck AFTER without the " \
                                                "red skull"
                assert POCKET.isdisjoint(s.reach()), f"{fire} GREEN {g} the clocked door {c}: the pocket"
                RED_SEALED[0] += 1
                e2_in.add(bool(t >> E2 & 1))
                st_in.add(bool(t >> ST & 1))
    # every setting of every fire door: the leak is monotone in the open edges, so every door open (D1 shut) is the most
    most = {k: 1 for k in FIRE}
    for g in greens:
        t = State(most, {GREEN: g}).taken()
        assert not t >> E1 & 1, f"RED is not needed: every fire door open, GREEN {g}: E1 taken"
    for tk in (0, (1 << 31) - 2):
        assert not [p for p, q in walks_now(tk, {"yellow card"}) if q in ("E2_ST", "ST_CL")]
    # (with RED out of the strongroom, E1 is taken in other ways too: RED hung THEN in the hall's 102 or the lodge's
    # 118 and GREEN THEN in 115 or 116, and so on; each has had the blue card)
    other = sorted({f"RED THEN in {fr} + GREEN THEN in {fg}" for fr in FRAMES if FRAMES[fr] != E1 and fr != 101
                    for fg in (115, 116)
                    if State({}, {CLOCKED: ("now", 101), RED: ("then", fr), GREEN: ("then", fg)}).taken() >> E1 & 1})
    line = (f"RED is needed: in {n} states ({len(WAY_DOORS)} way doors' {2 ** len(WAY_DOORS)} settings, D1 shut: its "
            f"closer, x GREEN in {len(greens)} places x the clocked door in {len(clocks)}; RED and BLUE at home) and "
            f"with every fire door open, E1 is never taken: the red skull is not there; no way into the strongroom "
            f"without the blue card, nor AFTER beyond the machine hall (BLUE's hall: the red skull's door at the neck) "
            f"without the red skull: no red skull without the blue card, no BLUE without the red skull")
    return n, [line, "   with RED fetched, E1 is taken also by " + (", ".join(other) or "nothing else")
               + " (each after the blue card)"]


# --- the trip to the theatre (2026-11-30; tools/map_opendoor_theatre.py, PLAN.md "MAP25: the theatre without notices"
# and "MAP25: the field trials room and the crew's job")
# THEN only, and a world of its own: no door but YELLOW is ever there (the porter's turnstile takes empty hands alone,
# both ways), and YELLOW never leaves the booth (a door does not go through its own far side, and the booth has no
# other way out). So the theatre is a small graph beside the Institute's, joined to it at T_LODGE (the porter's lodge
# THEN) by the turnstile. Places: INST (the Institute THEN), TRIALS (the field trials room: its row of test doorways,
# portal A among them, the others shut; portal B's end), BOOTH (the lighting booth), GODS (YELLOW's far side), FRONT
# (the foyer, the office room, the stalls, the pit, the stage; beside it the cut rooms, TH_ROOMS). Portal A, TRIALS to BOOTH, one way (its end in the
# booth a sill 64 over the floor); the booth's door to the gods never opens THEN; the gods' drop to the stalls, down
# only; portal B, FRONT to TRIALS, one way too (its end in the trials room the arrivals gate, a dark pane behind its
# mouth: else the theatre's ground would be walked to from the room without YELLOW ever hung). YELLOW: "lean" (in the
# booth, beside its frame, as at the start), "carried", or hung in the theatre's one frame (TH_FRAMES); the machine's
# second key: taken or not (it lies on the fitting crew's toolbox in the booth, TH_KEY_AT; once taken, kept until the
# desk's switch takes it). A state is (the player's place, YELLOW, the key).
TH_FRAMES = {145: "BOOTH"}                                   # the booth's: the only frame of the theatre THEN
TH_BOOTH = 145
TH_KEY_AT = "BOOTH"                                          # the machine's second key, on the crew's toolbox
TH_WALKS = [("TRIALS", "BOOTH", "portal A (one way: its sill)"), ("GODS", "FRONT", "the gods' drop to the stalls"),
            ("FRONT", "TRIALS", "portal B (one way: the gate's pane)")]
# the theatre's cut rooms (2026-12-02, PLAN.md "MAP25: the theatre's cut rooms"): MAP03's front of house and backstage
# whole, as places only (no door but YELLOW, no frame but 145, nothing to take): the cloakroom by its door from the
# foyer, the bar by its opening, the circle up its stairs from the bar (the door at their foot an ordinary door, both
# ways) and down its gap to the stalls (a drop), the backstage corridor by its opening off the stage, and the green
# room. Each is entered only from FRONT (the stage is FRONT's) or from another of them, and leads only back to those.
TH_ROOMS = {"CLOAK": "the cloakroom", "BAR": "the bar", "CIRCLE": "the circle and its stairs",
            "BACK": "the backstage corridor and the green room"}
TH_WALKS += [("FRONT", "CLOAK", "the cloakroom's door"), ("CLOAK", "FRONT", "the cloakroom's door"),
             ("FRONT", "BAR", "the bar's opening"), ("BAR", "FRONT", "the bar's opening"),
             ("BAR", "CIRCLE", "the door at the foot of the circle's stairs, up them"),
             ("CIRCLE", "BAR", "down the circle's stairs, the door at their foot"),
             ("CIRCLE", "FRONT", "the circle's gap, a drop to the stalls"),
             ("FRONT", "BACK", "the backstage corridor's opening off the stage"),
             ("BACK", "FRONT", "the backstage corridor's opening onto the stage")]
TH_GROUND = {"FRONT"} | set(TH_ROOMS)                       # the theatre's ground: FRONT and the cut rooms
TH_START, TH_GOAL = ("INST", "lean", False), ("INST", TH_BOOTH, True)


def th_moves(st, hang=True):
    """(next state, what is done) from state st (`hang` False: YELLOW is never hung)."""
    at, y, k = st
    out = [((q, y, k), why) for p, q, why in TH_WALKS if p == at]
    if y != "carried" and at in ("INST", "TRIALS"):              # the turnstile: empty hands only
        out.append((({"INST": "TRIALS", "TRIALS": "INST"}[at], y, k), "the porter's turnstile"))
    if isinstance(y, int):                                       # through YELLOW hung, both ways
        if at == TH_FRAMES[y]:
            out += [(("GODS", y, k), "through YELLOW"), ((at, "carried", k), "YELLOW taken down")]
        if at == "GODS":
            out.append(((TH_FRAMES[y], y, k), "back through YELLOW"))
    if y == "lean" and at == "BOOTH":
        out.append(((at, "carried", k), "YELLOW taken"))
    if y == "carried" and hang:
        out += [((at, f, k), f"YELLOW hung in {f}") for f, p in TH_FRAMES.items() if p == at]
    if at == TH_KEY_AT and not k:
        out.append(((at, y, True), "the machine's second key taken from the toolbox"))
    return out


def th_reach(st, hang=True):
    seen, todo = {st}, [st]
    while todo:
        for nxt, why in th_moves(todo.pop(), hang):
            if nxt not in seen:
                seen.add(nxt)
                todo.append(nxt)
    return seen


def th_shortest():
    prev, todo = {TH_START: None}, [TH_START]
    while todo:
        st = todo.pop(0)
        if st == TH_GOAL:
            break
        for nxt, why in th_moves(st):
            if nxt not in prev:
                prev[nxt] = (st, why)
                todo.append(nxt)
    path, st = [], TH_GOAL
    while prev[st]:
        st, why = prev[st]
        path.append(why)
    return path[::-1]


def theatre_trip(s):
    """Step 5b of the way through: the Institute's side of the trip (the hands empty, the porter's lodge THEN
    reached), and the trip in the theatre's graph: the machine's second key taken (s.hallkey), YELLOW left in 145, the
    player home in the lodge THEN; the line for steps()."""
    assert not any(w[0] == "carried" for w in s.doors.values()), "a door in hand: the turnstile does not take it"
    assert "T_LODGE" in s.reach(), "THEN's porter's lodge (the porter's door) is not reached"
    path = th_shortest()
    assert path and TH_GOAL in th_reach(TH_START)
    assert not any("stage" in why for why in path)
    s.hallkey, s.at = True, "T_LODGE"
    return (f"5b the theatre THEN, hands empty: the porter's door, the trials room, portal A (its row's theatre "
            f"doorway) down into the lighting booth (no way back), the machine's second key from the fitting crew's "
            f"toolbox, YELLOW taken, hung in {TH_BOOTH}, through it into the gods, their drop to the stalls, the "
            f"foyer, the office's door, portal B into the trials room, the porter's door home ({len(path)} moves; the "
            f"stage not on the way; the Institute as it was)")


def theatre_check():
    """Every state of the theatre's graph reached from the start: the player gets home, and the trip is finished from
    each (YELLOW in the booth's frame, the key taken, the player at the Institute); no state is stuck: the booth is
    always left (through YELLOW: from every state in it with YELLOW in hand it is hung in 145), and only through
    YELLOW in 145 (never back by portal A, never by its door); YELLOW never leaves the booth; once it has hung there,
    it hangs in 145 whenever the player is anywhere but the booth (so MAP03's door is there for good); the key is not
    brought out of the booth before YELLOW hangs in 145 (every state with the key and the player outside the booth has
    YELLOW in 145; without hanging it, the key is had in the booth alone); the booth and the gods are not reached from
    the ground but by portal A."""
    states = th_reach(TH_START)
    for st in states:
        reach = th_reach(st)
        assert any(p == "INST" for p, y, k in reach), f"{st}: the Institute is not got back to"
        assert TH_GOAL in reach, f"{st}: the trip is never finished with the player home"
        if st[0] == "BOOTH":
            assert any(p == "GODS" for p, y, k in reach), f"{st}: the booth is not left"
            for (q, y, k), why in th_moves(st):
                assert q in ("BOOTH", "GODS"), f"{st}: out of the booth to {q}"
                assert q == "BOOTH" or st[1] == TH_BOOTH and why == "through YELLOW", f"{st}: out of the booth by {why}"
        if st[1] == "carried":
            assert st[0] == "BOOTH", f"{st}: YELLOW out of the booth"
            assert any(y == TH_BOOTH for p, y, k in reach), f"{st}: YELLOW in hand, no way to {TH_BOOTH}"
        if st[0] != "BOOTH":
            assert st[1] == TH_BOOTH or (st[1] == "lean" and st[0] in ("INST", "TRIALS") and not st[2]), st
        if st[2] and st[0] != "BOOTH":
            assert st[1] == TH_BOOTH, f"{st}: the key out of the booth, YELLOW not in {TH_BOOTH}"
    for (p, y, k) in states:            # into the booth and the gods only by portal A; onto the ground only from the gods
        for (q, y2, k2), why in th_moves((p, y, k)):
            if q in ("BOOTH", "GODS") and p not in ("BOOTH", "GODS"):
                assert why.startswith("portal A"), (p, q, why)
            if q in TH_GROUND and p not in TH_GROUND:
                assert p == "GODS", (p, q, why)
    nohang = th_reach(TH_START, hang=False)
    assert all(st[0] == "BOOTH" for st in nohang if st[2]), "the key out of the booth without YELLOW hung"
    booth = [st for st in states if st[0] == "BOOTH"]
    carried = [st for st in states if st[1] == "carried"]
    away = [st for st in states if st[0] != "BOOTH" and st[1] != "lean"]
    keyout = [st for st in states if st[2] and st[0] != "BOOTH"]
    hung = sorted({y for p, y, k in states if isinstance(y, int)})
    return [f"the trip to the theatre (THEN; the theatre a graph of its own, joined to THEN's porter's lodge by the "
            f"turnstile, empty hands only, and the trials room; portal A one way into the booth, YELLOW leaning there, "
            f"the booth's {TH_BOOTH} the only frame, the booth's door shut for good, the machine's second key on the "
            f"crew's toolbox in the booth, portal B from the office room to the trials room, one way too): "
            f"{len(states)} states from the start; from each the Institute is got back to and the trip finished (YELLOW "
            f"in {TH_BOOTH}, the key taken, the player home); no state stuck: the booth is left from each of the "
            f"{len(booth)} in it, only through YELLOW in {TH_BOOTH} (never back by portal A, never by its door), "
            f"YELLOW in hand is hung in {TH_BOOTH} from each of the {len(carried)} with it in hand, all in the booth; "
            f"once hung, YELLOW hangs in {TH_BOOTH} in each of the {len(away)} states with the player outside the "
            f"booth; the key comes out of the booth only with YELLOW hung there (in each of the {len(keyout)} states "
            f"with the key outside it; without hanging, {len(nohang)} states, the key had in the booth alone); the "
            f"booth and the gods are reached from outside only by portal A, the theatre's ground only by the gods' "
            f"drop; YELLOW hangs in "
            + ", ".join(map(str, hung)) + f" only; the shortest trip {len(th_shortest())} moves"]



def theatre_rooms_check():
    """The theatre's cut rooms in the trip's graph: each is reached, each entered only from FRONT or another of them,
    and each leads only back to those; the line for check()."""
    states = th_reach(TH_START)
    home = {"FRONT"} | set(TH_ROOMS)
    for st in states:
        for (q, y, k), why in th_moves(st):
            p = st[0]
            if q in TH_ROOMS and q != p:
                assert p in home, f"{st}: into {q} from {p} ({why})"
            if p in TH_ROOMS and q != p:
                assert q in home, f"{st}: out of {p} to {q} ({why})"
    inside = [st for st in states if st[0] in TH_ROOMS]
    assert {st[0] for st in inside} == set(TH_ROOMS), "a cut room never reached"
    return [f"the theatre's cut rooms, places of the trip's graph: " + ", ".join(f"{n} ({w})" for n, w in TH_ROOMS.items())
            + f": each is entered only from FRONT (the stage is FRONT's) or from another of them, and leads only back "
            f"to those ({len(inside)} states with the player in one of them)"]


def experiment_anywhere():
    """The experiment after step 5 (it needs THEN, which the clocked door in 101 first gives, and both of the desk's
    keys: the first from the stores' closet, behind the red skull's door, so not before step 5; experiment_needs_red),
    the first key fetched before the trip or after it: the rest of the way, played as it is, still ends with BLUE in the
    brass frame. Returns the orders tried."""
    done = []
    for key_first in (False, True):
        s, lines = steps(lambda line: None, experiment=5, key_first=key_first)
        assert s.doors[BLUE] == ("after", BRASS) and s.held(), key_first
        done.append("before" if key_first else "after")
    return done


def experiment_needs_trip():
    """Without the trip the experiment comes after none of steps 1 to 5: the clocked door carried THEN to the machine
    stops at the shutter, and the desk's second switch is empty. Returns the steps tried."""
    done = []
    for k in range(1, 6):
        try:
            steps(lambda line: None, experiment=k, trip=False)
            raise AssertionError(f"the experiment after step {k} without the trip")
        except Stuck as e:
            assert "second switch is empty" in str(e), (k, e)
        done.append(k)
    return done


def experiment_needs_red():
    """With the trip made, the experiment comes after none of steps 1 to 4 (before the red skull, step 5): the first
    key is not had, the clocked door carried THEN to the machine stops at the shutter, and the desk's first switch is
    empty (the second key went into its own). Returns the steps tried."""
    done = []
    for k in range(1, 5):
        try:
            steps(lambda line: None, experiment=k)
            raise AssertionError(f"the experiment after step {k}, before the red skull")
        except Stuck as e:
            assert "first switch is empty" in str(e) and "second switch is empty" not in str(e), (k, e)
        done.append(k)
    return done


def red_lines():
    """Without the red skull there is no experiment (2026-12-02): the machine's first key lies only in the stores'
    closet, which is entered only from the stores and only with the red skull (over every place of the clocked door and
    BLUE, every key, the leak at its least and its most), and only while the stores are taken; over the check's states
    with every key but the red skull, the second key in hand, in its switch or not had, the closet is not reached from
    the hall NOW or THEN and the desk's first switch stays empty (USE at the desk does not raise the shutter); the
    experiment comes after none of steps 1..4."""
    num, place = FIRST_KEY
    assert place == "ST_CL" and PLACES[place] == ST and "T_" + place not in THEN_PLACES
    assert place not in set(FRAME_PLACE.values()) | set(FAR_PLACE.values()) | {p for _, p in KEYS.values()}
    m = 0
    for b in every_door_place(BLUE):
        for c in every_door_place(CLOCKED):
            if c[0] == "now" and b[0] in ("now", "then") and b[1] == c[1]:
                continue
            for keys in (set(KEYS), set(KEYS) - {"red skull"}):
                for tk in (sum(1 << r for r in SOURCES), (1 << 31) - 2):
                    links = walks_now(tk, keys) + walks_then() + door_links({**START_DOORS, CLOCKED: c, BLUE: b})
                    into = {(p, q) for p, q in links if q == place}
                    assert into <= {("ST", place)}, (b, c, into)
                    assert bool(into) == ("red skull" in keys and bool(tk >> ST & 1)), (b, c, keys, tk, into)
                    m += 1
    n = 0
    nored = set(KEYS) - {"red skull"}
    for second in ("none", "hand", "in"):
        for s, frm, what in the_states(False, ("closet", second), nored):
            for p in (frm, "T_HALL"):
                n += 1
                assert place not in s.reach(p), f"{what}: the stores' closet without the red skull, from {p}"
            o = s.copy()
            o.at = "T_MH"
            try:
                turn_keys(o)
            except Stuck:
                pass
            assert not o.shutter and o.firstkey == "closet", what
    ks = experiment_needs_red()
    return [f"without the red skull no experiment: the machine's first key lies in the stores' closet alone (Doom's, "
            f"there while the stores are taken); in {m} configurations (the clocked door and BLUE in every place, every "
            f"key and every key but the red skull, the leak at its least and its most) the only way into the closet is "
            f"from the stores by their Doom door, with the red skull, while the stores are taken; in {n} states (the "
            f"check's with every key but the red skull, the second key not had, in hand or in its switch, each from the "
            f"hall NOW and THEN) the closet is not reached and the desk's first switch stays empty, the shutter down; "
            f"with the trip made the experiment comes after none of steps {ks[0]}..{ks[-1]} (the clocked door carried "
            f"THEN to the machine stops at the shutter: the desk's first switch is empty)"]


# --- the pocket NOW, sealed; the way through the machine to AFTER (PLAN.md, "MAP25: BLUE and the way out behind the
# machine" and "MAP25: the machine is the way AFTER, in one step") -----------------------------------------------------
def every_door_place(c):
    """Every place door c can be, carried included (AFTER too); the clocked door: leaning at home, carried, hung in any
    of the leak's frames or in the machine."""
    if c == CLOCKED:
        return [START_DOORS[CLOCKED], ("carried",), ("now", MACHINE)] + [("now", f) for f in FRAMES]
    return list(positions(c, True)) + [("carried",)]


def pocket_links():
    """The links into the pocket NOW (the machine hall, its corridor, the ruined post) from outside it (and out of it),
    into NOW's north beyond the yellow door (NORTH_NOW: the passage's north end, the night room) from elsewhere, and
    into AFTER from anywhere else, over every place the clocked door and BLUE can be (RED and GREEN at home: their far
    sides, H and the hall, are elsewhere), with every key, every key but the red skull and every key but the yellow
    card, the leak with nothing taken but the source and with everything taken: into the pocket or out of it nothing
    (since 2026-12-05: its doorway in the passage is the passage's wall NOW); into NOW's north only the yellow door from
    the stub of the passage (SRC_ST), with the yellow card, and BLUE's far side (BLUE hung NOW, or THEN
    and its old self NOW: the night room NOW); out of it the yellow door from behind (no key) and BLUE's far side;
    between AFTER and anywhere else only the clocked door hung in the machine (THEN's hall to the hall AFTER); the
    neck's red skull's door AFTER open from the passage exactly with the red skull. Nothing hangs NOW north of the
    neck: no frame of the leak in SRC, SRC_ST, NORTH_NOW or the pocket. Returns (the configurations looked at, those
    with a link into AFTER, those with BLUE's far side into the night room NOW, those with the yellow door open from the
    stub)."""
    n, afters, blues, yellows = 0, 0, 0, 0
    for b in every_door_place(BLUE):
        for c in every_door_place(CLOCKED):
            if c[0] == "now" and b[0] in ("now", "then") and b[1] == c[1]:
                continue
            for keys in (set(KEYS), set(KEYS) - {"red skull"}, set(KEYS) - {"yellow card"}):
                s = State(doors={CLOCKED: c, BLUE: b}, keys=keys)
                for tk in (sum(1 << r for r in SOURCES), (1 << 31) - 2):
                    links = walks_now(tk, s.keys) + walks_then() + walks_after(s.keys) + door_links(s.doors)
                    a = b_ = y = False
                    for p, q in links:
                        if (p in AFTER_PLACES) != (q in AFTER_PLACES):
                            assert c == ("now", MACHINE) and {p, q} == {"T_MH", "A_MH"}, \
                                f"BLUE {b} the clocked door {c}: {p} -> {q}"
                            a = True
                        assert (p in POCKET) == (q in POCKET), f"BLUE {b} the clocked door {c}: {p} -> {q}: the pocket"
                        if (p in NORTH_NOW) != (q in NORTH_NOW):
                            if (p, q) == ("SRC_ST", "SRC_P2"):
                                assert "yellow card" in keys, f"BLUE {b} the clocked door {c}: the yellow door"
                                y = True
                            elif (p, q) != ("SRC_P2", "SRC_ST"):
                                assert b[0] in ("now", "then") and "NIGHT" in (p, q) and FAR_PLACE[BLUE] == "NIGHT", \
                                    f"BLUE {b} the clocked door {c}: {p} -> {q}"
                                b_ = True
                    assert ("SRC_P2", "SRC_ST") in links
                    assert y == ("yellow card" in keys), (b, c, keys)
                    assert (NECK_DOOR in links) == ("red skull" in keys), (b, c, keys)
                    assert a == (c == ("now", MACHINE)), (b, c)
                    afters += a
                    blues += b_
                    yellows += y
                    n += 1
    assert {FRAME_PLACE[f] for f in FRAMES} & (POCKET | NORTH_NOW | {"SRC", "SRC_ST"}) == set(), \
        "a frame of the leak north of the neck, or in the pocket"
    assert FRAME_PLACE[MACHINE] in POCKET and FRAME_PLACE[BRASS] in NORTH_NOW    # (no frame there NOW: hang refuses)
    return n, afters, blues, yellows


def pocket_search():
    """The way out over AFTER, as a small game of its own, every state looked at (the links proved by pocket_links():
    into AFTER and out of it only through the clocked door hung in the machine; the pocket NOW, the machine hall, never
    reached; since 2026-12-05 BLUE's far side NOW opens onto the night room NOW, which is walked to anyway: it is NOW's,
    no place of its own here). A state: the player AFTER ("A") or anywhere NOW or THEN ("O"), what is in hand, the
    clocked door ("F" in a frame of the leak, "M" in the machine, "H" in hand), BLUE ("home" leaning in the hall AFTER,
    "out" hung NOW or THEN, "after" in a frame AFTER, "brassA" the brass frame AFTER, "H" in hand), the shutter up.
    Moves: O to A and back through the machine (the clocked door in it; THEN's hall is O's); the clocked door taken from
    a frame, or THEN from the machine (its leaf AFTER is not taken down); hung in a frame, or THEN in the machine with
    the shutter up (no frame takes it AFTER); BLUE taken where it is (in the hall AFTER, a frame AFTER, the brass frame
    AFTER, NOW or THEN), hung NOW or THEN, AFTER in a frame or in the brass frame AFTER (no frame NOW north of the neck
    takes a door); the desk's keys turned (THEN), hands empty. The level ends with BLUE hung in the brass frame AFTER.
    Returns (the states, the states with BLUE hung NOW or THEN: its far side open onto the night room NOW)."""
    start = ("O", None, "F", "home", False)

    def moves(st):
        at, hand, clk, blue, up = st
        out = []
        if clk == "M" and at in ("O", "A"):
            out.append(({"O": "A", "A": "O"}[at], hand, clk, blue, up))
        if hand is None and at == "O" and clk in ("F", "M"):
            out.append((at, "C", "H", blue, up))
        if hand == "C" and at == "O":
            out.append((at, None, "F", blue, up))
            if up:
                out.append((at, None, "M", blue, up))
        if hand is None and ((at == "O" and blue == "out") or (at == "A" and blue in ("home", "after", "brassA"))):
            out.append((at, "B", clk, "H", up))
        if hand == "B":
            if at == "A":
                out += [(at, None, clk, "after", up), (at, None, clk, "brassA", up)]
            elif at == "O":
                out.append((at, None, clk, "out", up))
        if hand is None and at == "O" and not up:
            out.append((at, hand, clk, blue, True))
        return out

    def reach(st):
        seen, todo = {st}, [st]
        while todo:
            for nxt in moves(todo.pop()):
                if nxt not in seen:
                    seen.add(nxt)
                    todo.append(nxt)
        return seen

    def ends(st):
        return st[0] == "A" and st[3] == "brassA"

    states = reach(start)
    for st in states:
        at, hand, clk, blue, up = st
        assert at in ("O", "A"), st
        if at == "A":
            assert clk == "M" and hand != "C", f"{st}: AFTER with the clocked door out of the machine"
        if ends(st):
            assert clk == "M", f"{st}: the way out built, the clocked door not in the machine"
        assert any(ends(x) for x in reach(st)), f"{st}: stuck, never finished"
    far = [st for st in states if st[3] == "out"]
    return states, far


def pocket_lines():
    """The pocket NOW sealed, AFTER through the machine alone, BLUE never had before the experiment, the yellow card
    still needed, BLUE's far side harmless, the level ends only with the clocked door in the machine."""
    n = 0
    for desk in DESKS:
        for s, frm, what in the_states(False, desk):
            for p in (frm, "T_HALL"):
                n += 1
                r = s.reach(p)
                assert POCKET.isdisjoint(r) and AFTER_PLACES.isdisjoint(r) and not s.where(BLUE) & r, \
                    f"{what}: the pocket or AFTER from {p}"
    for c in (RED, GREEN, BLUE):
        o = State(doors={c: ("carried",)}, at="T_MH", shutter=True)
        try:
            hang(o, c, MACHINE, "then")
            raise AssertionError(f"{NAMES[c]} hangs in the machine")
        except Stuck:
            pass
    refused = 0
    for c in (CLOCKED, RED, GREEN, BLUE):
        for when, at in (("now", "MH"), ("after", "A_MH")):
            o = State(doors={CLOCKED: ("carried",)} if c == CLOCKED else {c: ("carried",)}, at=at, shutter=True)
            if c != CLOCKED:
                o.doors[CLOCKED] = ("now", MACHINE)
            try:
                hang(o, c, MACHINE, when)
                raise AssertionError(f"{NAMES[c]} hangs in the machine {when}")
            except Stuck:
                refused += 1
    o = State(doors={CLOCKED: ("now", MACHINE)}, keys=KEYS, shutter=True)
    assert o.where(CLOCKED) == {"T_MH"}, o.where(CLOCKED)
    o.at = "T_MH"
    try:
        shut = o.copy()
        shut.shutter = False
        shut.doors[CLOCKED] = ("carried",)
        hang(shut, CLOCKED, MACHINE, "then")
        raise AssertionError("the machine takes the clocked door with the shutter down")
    except Stuck:
        pass
    RED_SEALED[0] = 0
    rn = sum(red_needed(None, up)[0] for up in (False, True))
    sealed = RED_SEALED[0]
    assert sealed == rn, (sealed, rn)
    m, afters, blues, yellows = pocket_links()
    states, far = pocket_search()
    # the yellow card: with BLUE in hand, the night room NOW and AFTER is reached only by the yellow door (NOW from the
    # stub of the passage, behind the neck's red skull's door; AFTER from the machine hall's passage)
    yn = 0
    for c in every_door_place(CLOCKED):
        if c == ("carried",):
            continue
        for at in ("T_MH", "HALL", "T_HALL", "H", "SRC", "SRC_ST", "A_MH", "A_HALL", "A_H"):
            o = State(doors={CLOCKED: c, BLUE: ("carried",)}, keys={"blue card", "red skull"}, at=at,
                      fire={"DN": 0})
            yn += 1
            assert not {"NIGHT", "SRC_P2", "A_NIGHT", "A_SRC_P2"} & o.reach(), (c, at)
            k = o.copy()
            k.keys.add("yellow card")
            if not at.startswith(("A_", "T_")):
                assert {"NIGHT", "SRC_P2"} <= k.reach() and POCKET.isdisjoint(k.reach()), (c, at)
    return [f"the machine hall NOW, sealed (since 2026-12-03; since 2026-12-05 the pocket is the hall alone): the "
            f"machine hall, its corridor and MAP21's post (ruined), its doorway in the passage the passage's wall NOW; "
            f"in {m} configurations (the clocked door and BLUE in every place they can be, AFTER too, every key, every "
            f"key but the red skull and every key but the yellow card, the leak at its least and its most) no link "
            f"leads into it or out of it, on foot or through any hung door; no frame of the leak is in it",
            f"the yellow door NOW (since 2026-12-05): at the end of the stub of the passage, behind the neck's red "
            f"skull's door (shut NOW, its lock to Entryway); in the same configurations the only links from the stub or "
            f"anywhere else NOW "
            f"into the passage beyond the yellow door and the night room NOW are the yellow door from the stub, with the "
            f"yellow card ({yellows} of them), and BLUE's far side in the night room NOW ({blues} of them: BLUE hung "
            f"NOW, or THEN with its old self NOW); out of them the yellow door from behind (no key) and BLUE's far side; "
            f"DN between them, as its cause has it; nothing hangs NOW north of the neck (no frame of the leak in "
            f"Entryway's place, the stub, beyond the yellow door or in the machine hall; the brass frame NOW is none)",
            f"AFTER is reached only through the clocked door in the machine: in the same configurations the only links "
            f"between AFTER and anywhere else ({afters} of them, every one with the clocked door hung in the machine) "
            f"are its two leaves' (THEN's machine hall to the machine hall AFTER, both ways); AFTER beyond the machine "
            f"hall, its post and its passage only with the red skull (the Doom door at the neck, from the passage; "
            f"from Entryway's side no key)",
            f"BLUE is never had before the experiment: it leans AFTER in the hall; in {n} states (the check's with the "
            f"clocked door in 101, each of the machine's two keys where it lies, in hand or in its switch, the shutter up "
            f"and down, each from the hall NOW and THEN) and {sealed} more (red_needed's: the clocked door at home, in "
            f"any of the leak's frames or in the machine, the shutter up and down) neither the pocket nor AFTER is "
            f"reached (but the machine hall AFTER, with the clocked door in the machine), on foot or through any hung "
            f"door; no colour door hangs in the machine, no door in it NOW or AFTER ({refused} hangs refused), the "
            f"clocked door is taken from the machine only THEN (170), and hung there only with the shutter up",
            f"the way out through the machine ({len(states)} states of the game of AFTER and the rest, every move "
            f"looked at): AFTER never with the clocked door out of the machine or in hand; the pocket NOW never; the "
            f"level ends (BLUE in the brass frame AFTER, the player AFTER) only with the clocked door in the machine; "
            f"from every state it is still finished, none stuck",
            f"BLUE's far side NOW is harmless: hung NOW or THEN, BLUE (or its old self NOW) opens onto the night room "
            f"NOW, the room the yellow door leads to on foot, a dead end with no frame and nothing in it; it joins its "
            f"frame's place to it as RED's far side does to H, and from the room the way back is on foot, the yellow "
            f"door from behind and the neck's door from the stub, no key for either (the stub's line); from each of the "
            f"{len(far)} states of the game with BLUE hung so the level is still finished",
            f"the yellow card is still needed: with BLUE in hand, the red skull and DN shut THEN, from the machine hall "
            f"THEN, the hall NOW and THEN, H, Entryway's place NOW, the stub of the passage NOW, AFTER from the machine "
            f"hall, the hall and H, and the clocked door in every frame ({yn} states), neither the passage beyond the "
            f"yellow door nor the night room is reached without it, NOW or AFTER; with it, NOW both are reached and the "
            f"machine hall NOW is not",
            stub_line()]


def stub_line():
    """The stub of the passage NOW (SRC_ST, since 2026-12-05: PLAN.md "MAP25: the red skull's door at the neck is
    shut NOW, its lock to Entryway"): over the configurations of pocket_links (the clocked door and BLUE in every place
    they can be, AFTER too, every key, every key but the red skull and every key but the yellow card, the leak at its
    least and its most) the only links into it are the neck's door from Entryway's place (SRC) with the red skull and
    the yellow door from behind (SRC_P2, no key); out of it always the neck's door back to Entryway (no key: no lock on
    the stub's side) and the yellow door with the yellow card; no frame of the leak, no far side, no key and no door's
    home is in it. Nobody is shut in it: from the stub Entryway's place is reached in each of those configurations and
    in each state of check_states (before the experiment and after it, STUB_STATES)."""
    n = 0
    for b in every_door_place(BLUE):
        for c in every_door_place(CLOCKED):
            if c[0] == "now" and b[0] in ("now", "then") and b[1] == c[1]:
                continue
            for keys in (set(KEYS), set(KEYS) - {"red skull"}, set(KEYS) - {"yellow card"}):
                s = State(doors={CLOCKED: c, BLUE: b}, keys=keys)
                for tk in (sum(1 << r for r in SOURCES), (1 << 31) - 2):
                    links = walks_now(tk, keys) + walks_then() + walks_after(keys) + door_links(s.doors)
                    into = {(p, q) for p, q in links if q == "SRC_ST" and p != q}
                    out = {(p, q) for p, q in links if p == "SRC_ST" and p != q}
                    assert into == {("SRC_P2", "SRC_ST")} | ({("SRC", "SRC_ST")} if "red skull" in keys else set()), \
                        (b, c, keys, tk, into)
                    assert out == {("SRC_ST", "SRC")} | ({("SRC_ST", "SRC_P2")} if "yellow card" in keys else set()), \
                        (b, c, keys, tk, out)
                    n += 1
    homes = {w[1] for w in START_DOORS.values() if w[0] == "lean"}
    assert "SRC_ST" not in (set(FRAME_PLACE.values()) | set(FAR_PLACE.values()) | {p for _, p in KEYS.values()}
                            | {FIRST_KEY[1]} | homes)
    assert STUB_STATES[0] > 0
    return (f"the stub of the passage NOW (since 2026-12-05 behind the neck's red skull's door, shut NOW, its lock to "
            f"Entryway): in {n} configurations (as above) it is entered only through the neck's door from Entryway's "
            f"place with the red skull or from behind the yellow door (no key); out of it the neck's door back to "
            f"Entryway is always open to the player (no lock on the stub's side), the yellow door with the yellow card; "
            f"no frame, far side, key or door's home is in it; nobody is shut in it: from it Entryway's place is "
            f"reached in each of those configurations and in each of the {STUB_STATES[0]} states of the checks (before "
            f"the experiment and after it)")


# --- the two parts joined (PLAN.md, "MAP25, second version: the two parts joined") ----------------------------------
def finish_joined(s, frm, what):
    """The level is finished from s (a state of the check, nothing in hand): the trip if the second key is neither in
    hand nor in its switch (THEN's porter's lodge reached, hands empty); the first key from the stores' closet if it
    lies there; the experiment if it is not run (the clocked door from 101 THEN to the machine hall THEN, the keys in
    hand into the desk's switches, turned, hung in the machine); then
    finish_after(): the keys not had, BLUE from the hall AFTER, DN shut THEN, BLUE on foot to the brass frame AFTER."""
    o = s.copy()
    o.at = frm
    assert not any(w[0] == "carried" for w in o.doors.values()), what
    if not (o.hallkey or o.second_in):
        assert "T_LODGE" in o.reach(), f"{what}: THEN's porter's lodge (the porter's door) not reached"
        theatre_trip(o)
    if o.firstkey == "closet":
        fetch_first(o, what)
    if not o.held():
        assert "T_MH" in o.reach() and POCKET.isdisjoint(o.reach()) and AFTER_PLACES.isdisjoint(o.reach()), \
            f"{what}: the machine hall"
        go(o, "T_HALL")
        take(o, CLOCKED)
        go(o, "T_MH", what)
        if not o.shutter:
            turn_keys(o)
        hang(o, CLOCKED, MACHINE, "then")
    assert o.held() and o.shutter, what
    o = finish_after(o, o.at, what)
    assert o.doors[BLUE] == ("after", BRASS), what


def joined_lines():
    """Over the check's states before the experiment (the clocked door in 101), each of the machine's two keys where it
    lies, in hand or in its switch (DESKS: the shutter up with both in), and after it (in the machine, from the machine
    hall THEN and AFTER and the hall AFTER): the level is played to its end from every one. RED is still needed (red_needed, the
    shutter up and down, the clocked door at home, in the leak's frames or in the machine)."""
    n = 0
    for machine, desk in [(False, d) for d in DESKS] + [(True, ("desk", "in"))]:
        for s, frm, what in the_states(machine, desk):
            n += 1
            finish_joined(s, frm, what)
    rn = sum(red_needed(c, up)[0] for up in (False, True) for c in (None, [("now", MACHINE)]))
    ks = experiment_needs_trip()
    return [f"the two parts joined: the machine hall's doors THEN stand open, the shutter over the machine's frame "
            f"goes up only with the desk's two keys in their switches and turned (the first from the stores' closet "
            f"behind the red skull's door, the second from the crew's toolbox in the theatre's booth); in {n} states "
            f"(the check's before the experiment, each key where it lies, in hand or in its switch, {len(DESKS)} ways, "
            f"the shutter up with both in, and after it) the level is played to its end from each (the trip while the "
            f"second key is not had, the first key while it lies in the closet, the experiment while it is not run, "
            f"BLUE from the hall AFTER, DN shut THEN, BLUE on foot to the brass frame AFTER)",
            f"without the trip the experiment comes after none of steps {ks[0]}..{ks[-1]} (the clocked door carried "
            f"THEN to the machine stops at the shutter: the desk's second switch is empty); RED is still needed ({rn} "
            f"states: the shutter up and down, the clocked door at home, in the leak's frames or in the machine: no red "
            f"skull without the blue card)"]


MACHINE_STATES = [0]                 # check_states(machine=True)'s count (old_after_lines)


def machine_lines(n_old):
    """The experiment's lines (PLAN.md, "MAP25, second version, part B" and "MAP25: BLUE and the way out behind the
    machine"): the check over the states with the clocked door in the machine, the experiment after every step, RED
    still needed with the clocked door there."""
    n, seen = check_states(machine=True)
    MACHINE_STATES[0] = n
    ks = experiment_anywhere()
    rn, _ = red_needed([("now", MACHINE)])
    return [f"the experiment: the machine's frame {MACHINE + THEN_ID} THEN takes the clocked door only, and only with "
            f"the shutter up; hung there its other leaf hangs AFTER in the frame at the same spot "
            f"({MACHINE + 3 * THEN_ID}): it joins the machine hall THEN to the machine hall AFTER, one step, and "
            f"nothing NOW (the machine has no frame NOW); it is taken down again THEN alone. In {n} states (the "
            f"settings of {', '.join(WAY_DOORS)} x RED x GREEN, 101 free for them now, each from the machine hall THEN "
            f"and AFTER and from the hall AFTER): every place THEN reached, every place AFTER, every place NOW but the "
            f"pocket (sealed) and those a door alone leads to once the clocked door is taken down THEN and hung outside "
            f"again, every door fetched, and the level played to its end (the keys not had got with the clocked door "
            f"out of the machine, back into it, BLUE from the hall AFTER, DN shut THEN, the brass frame AFTER clear, "
            f"BLUE carried on foot to it)",
            "    not reached on foot NOW, in how many states: " + ", ".join(f"{k} {v}" for k, v in sorted(seen.items())),
            f"the experiment after step 5 (the red skull: the machine's first key from the stores' closet), the first "
            f"key fetched {' or '.join(reversed(ks))} the trip: the rest of the way ends with BLUE from the hall AFTER "
            f"in the brass frame AFTER; before it AFTER is not reached in any of the {n_old} states of the check, nor "
            f"the pocket NOW, before or after",
            f"RED is still needed with the clocked door in the machine ({rn} states more: E1 never taken, no way into "
            f"the strongroom without the blue card, nor AFTER beyond the machine hall (the red skull's door at the neck) "
            f"without the red skull)"]


def post_lines():
    """MAP21's security post THEN (T_MH_CL; PLAN.md "MAP25: the machine hall's surroundings as MAP21's") and the
    corridor's first stretch (STRETCH): the post walked to from the machine hall THEN alone, the stretch from the post
    alone, by the turnstile, both ways; no frame, far side, key or door there, so over every place the clocked door and
    BLUE can be, every key, the leak at its least and its most, the only links that touch them are the hall's doorway's
    and the turnstile's, and with a door in hand the turnstile's are not there. (check_states asserts both reached in
    every state: THEN_PLACES, and the hall reached again from the stretch.)"""
    assert {"T_MH_CL", STRETCH} <= THEN_PLACES and "MH_CL" in POCKET
    assert not {STRETCH, STRETCH[2:]} & (set(FRAME_PLACE.values()) | set(FAR_PLACE.values()) | {p for _, p in KEYS.values()}
                                         | {FIRST_KEY[1]} | {w[1] for w in START_DOORS.values()})
    assert "MH_CL" not in set(FRAME_PLACE.values()) | set(FAR_PLACE.values()) | {p for _, p in KEYS.values()}
    n = 0
    for b in every_door_place(BLUE):
        for c in every_door_place(CLOCKED):
            if c[0] == "now" and b[0] in ("now", "then") and b[1] == c[1]:
                continue
            s = State(doors={CLOCKED: c, BLUE: b}, keys=KEYS)
            for tk in (sum(1 << r for r in SOURCES), (1 << 31) - 2):
                links = (walks_now(tk, s.keys) + walks_then() + walks_after(s.keys) + door_links(s.doors)
                         + turnstile_links(s.doors))
                touch = {(p, q) for p, q in links if p in ("T_MH_CL", STRETCH) or q in ("T_MH_CL", STRETCH)}
                hands = ("carried",) in (b, c)
                assert touch == {("T_MH", "T_MH_CL"), ("T_MH_CL", "T_MH")} | (
                    set() if hands else {("T_MH_CL", STRETCH), (STRETCH, "T_MH_CL")}), f"BLUE {b} the clocked door {c}: {touch}"
                n += 1
    for c in (CLOCKED, RED, GREEN, BLUE):
        s = State(doors={c: ("carried",)}, keys=KEYS, at="T_MH")
        assert "T_MH_CL" in s.reach() and STRETCH not in s.reach(), f"{NAMES[c]} carried into the corridor's stretch"
    return [f"MAP21's security post THEN (NOW ruined, in the sealed pocket; AFTER ruined, the supplies there) and the "
            f"corridor's first stretch to its grille, the goods way between them sealed: reached in every state of the "
            f"check, the post on foot from the machine hall THEN only and back, the stretch from the post by the turnstile "
            f"only and back, with empty hands (never with any of the four doors); in {n} configurations (the clocked door and BLUE in every place, every key, the leak at its least "
            f"and its most) no other link touches them: no frame, far side, key or door there"]


def after_lines():
    """AFTER (PLAN.md, "MAP25: the second half in after, the version as decided", the model): the hall AFTER is reached
    first only on foot down the spine (D1 from A) or through GREEN hung AFTER in D's 164 (its far side in the hall's
    south wall); BLUE is had nowhere but there; the clocked door takes no frame AFTER; the frames AFTER are the hall's
    two and D's, the machine hall and H have none; RED hung AFTER in the hall's 161 or 162 opens onto H, GREEN in 164
    onto the hall; the level ends only with BLUE hung in the brass frame AFTER, clear only with DN shut THEN (NOW's is
    no frame since 2026-12-03). Returns lines to print."""
    n = 0
    for c in every_door_place(CLOCKED):
        for r in every_door_place(RED):
            for g in every_door_place(GREEN):
                if r[0] == g[0] == "after" and r[1] == g[1]:
                    continue
                if (r[0] == "after" and r[1] in (161 - 60, 162 - 60)) or (g[0] == "after" and g[1] in (101, 102)):
                    continue                    # (a door hung in the hall AFTER: the player has been there)
                for keys in (set(KEYS), set(KEYS) - {"red skull"}):
                    s = State(doors={CLOCKED: c, RED: r, GREEN: g}, keys=keys)
                    into = {p for p, q in s.links() if q == "A_HALL" and p != "A_HALL"}
                    ok = {"A_A"} | ({"A_D"} if g == ("after", 104) else set())
                    assert into <= ok, (c, r, g, into)
                    n += 1
    assert START_DOORS[BLUE] == ("lean", "A_HALL")
    o = State(doors={CLOCKED: ("now", MACHINE), RED: ("carried",)}, keys=KEYS, at="A_HALL", shutter=True)
    for f in (101, 102):
        x = o.copy()
        hang(x, RED, f, "after")
        assert ("A_HALL", "A_H") in x.links() and ("A_H", "A_HALL") in x.links(), f
    o = State(doors={CLOCKED: ("now", MACHINE), GREEN: ("carried",)}, keys=KEYS, at="A_D", shutter=True)
    hang(o, GREEN, 104, "after")
    assert ("A_D", "A_HALL") in o.links()
    refused = 0
    for f in list(FRAMES) + [BRASS, MACHINE]:
        for c in (CLOCKED, RED, GREEN, BLUE):
            for dn in (0, 1):
                o = State(fire={"DN": dn}, doors={CLOCKED: ("now", 101) if c == CLOCKED else ("now", MACHINE),
                                                  c: ("carried",)}, keys=KEYS, shutter=True)
                o.at = "A_" + FRAME_PLACE[f]
                good = c != CLOCKED and (f in FRAMES_AFTER or (f == BRASS and c == BLUE and dn == 0))
                try:
                    hang(o, c, f, "after")
                    assert good, (f, c, dn)
                except Stuck:
                    assert not good, (f, c, dn)
                    refused += 1
    assert FRAME_PLACE[MACHINE] == "MH" and FRAME_PLACE[106] == "H" and not {101, 102, 104} & {106, MACHINE}
    return [f"AFTER: the hall AFTER is first reached only on foot down the spine (D1 from A) or through GREEN hung "
            f"AFTER in D's 164 (in {n} configurations: the clocked door, RED and GREEN in every place, every key and "
            f"every key but the red skull); BLUE leans there and nowhere else, so it is in hand nowhere before it; RED "
            f"hung AFTER in the hall's 161 or 162 opens onto H AFTER, GREEN in 164 onto the hall AFTER: neither needed, "
            f"the way back on foot always there",
            f"AFTER takes doors in 161, 162 and 164 alone (no frame in the machine hall, in H, in the wings or in the "
            f"night room but the brass frame AFTER, BLUE's alone, clear only with DN shut THEN); the clocked door "
            f"takes no frame AFTER (in the machine its leaf AFTER is 170's other leaf, not taken down there) and is "
            f"taken from the machine only THEN, where the player then is ({refused} hangs refused, every door at every "
            f"frame's spot AFTER, DN open and shut); the level ends only with BLUE hung in the brass frame AFTER (its "
            f"cover up: DN shut THEN); NOW's is no frame"]


def old_after_lines(n_machine):
    """A door left hanging, AFTER (2026-12-03; then.zs OldHang): a colour door hung NOW or THEN in 101, 102 or 104 has
    an old self AFTER in 161, 162 or 164, shut (forty years if hung NOW, eighty if THEN). Proved: that frame AFTER takes
    no door while it hangs; a door hung AFTER there keeps a colour door out of the frame at its spot NOW and THEN (not
    the clocked door, which leaves no old self); no old self AFTER joins any two places (door_links: the colour doors
    hung NOW or THEN, every frame, link nothing AFTER); nothing can be lost with it (check_states with the machine run
    covers RED and GREEN in every place, AFTER too, but where an old self fills the frame AFTER: `n_machine` states, the
    level finished from each; the frames AFTER are never needed: finish_after hangs nothing there)."""
    refused, kept_out, clocked_ok, links = 0, 0, 0, 0
    for f in FRAMES_AFTER:
        for c in (RED, GREEN, BLUE):
            for when in ("now", "then"):
                for d in (RED, GREEN, BLUE):
                    if d == c:
                        continue
                    o = State(doors={CLOCKED: ("now", MACHINE), c: (when, f), d: ("carried",)}, keys=KEYS,
                              at="A_" + FRAME_PLACE[f], shutter=True)
                    try:
                        hang(o, d, f, "after")
                        raise AssertionError(f"{NAMES[d]} hangs AFTER in {f + 60} over old {NAMES[c]} ({when})")
                    except Stuck:
                        refused += 1
                    o = State(doors={CLOCKED: ("now", MACHINE), d: ("after", f), c: ("carried",)}, keys=KEYS,
                              at=("T_" if when == "then" else "") + FRAME_PLACE[f], shutter=True)
                    try:
                        hang(o, c, f, when)
                        raise AssertionError(f"{NAMES[c]} hangs {when} in {f} with {NAMES[d]} AFTER in {f + 60}")
                    except Stuck:
                        kept_out += 1
            o = State(doors={CLOCKED: ("carried",), c: ("after", f)}, keys=KEYS, at=FRAME_PLACE[f], shutter=True)
            hang(o, CLOCKED, f, "now")
            clocked_ok += 1
    for c in (RED, GREEN, BLUE):
        for w in positions(c):
            if w[0] in ("now", "then"):
                assert not {p for l in door_links({c: w}) for p in l} & AFTER_PLACES, (c, w)
                links += 1
    olds = 0
    for s, frm, what in the_states(True):
        if any(w[0] in ("now", "then") and w[1] in FRAMES_AFTER for c, w in s.doors.items() if c != CLOCKED):
            olds += 1
    return [f"a door left hanging, AFTER (since 2026-12-03): a colour door hung NOW or THEN in 101, 102 or 104 has an "
            f"old self AFTER in 161, 162 or 164, shut and rusted (forty years if hung NOW, eighty if THEN): no frame "
            f"AFTER takes a door over one ({refused} hangs refused), a door hung AFTER there keeps a colour door out of "
            f"the frame at its spot NOW and THEN ({kept_out} refused; the clocked door is not kept out, {clocked_ok} "
            f"hung: it leaves no old self); no old self AFTER joins any two places ({links} placements of RED, GREEN and "
            f"BLUE NOW and THEN: none links anything AFTER); nothing can be lost with it: the frames AFTER are never "
            f"needed (RED in 161 or 162, GREEN in 164 optional, the way back on foot), and of the {n_machine} states "
            f"of the check with the machine run, {olds} have an old self AFTER, each played to its end"]


def check(say=lambda s: None):
    """The build's check (tools/map_opendoor.py runs it): lines to print. Stops the build if anything fails."""
    s, lines = steps(say)
    n, seen = check_states()
    out = [f"MAP25: the leak: {len(REGIONS)} regions, {len(FIRE)} fire doors ({', '.join(sorted(HELD))} held open, "
           f"{', '.join(sorted(SHUT))} held shut by its closer), "
           f"{len(FRAMES)} frames NOW (the brass frame NOW none since 2026-12-03)"]
    out += ["    " + line for line in lines]
    out.append(f"    nothing can be lost: {n} states (the settings of {', '.join(WAY_DOORS)} x RED x GREEN), "
               "every place THEN reached in each, every place NOW but the pocket and those a door alone leads to, "
               "every door fetched but BLUE (AFTER, in the hall: not before the experiment), AFTER not reached")
    out.append("        not reached on foot NOW, in how many states: " + ", ".join(f"{k} {v}" for k, v in sorted(seen.items())))
    out += ["    " + line for line in no_shorter()]
    out += ["    " + line for line in red_needed()[1]]
    out += ["    " + line for line in theatre_check()]
    out += ["    " + line for line in theatre_rooms_check()]
    ml = machine_lines(n)
    out += ["    " + line for line in ml]
    out += ["    " + line for line in pocket_lines()]
    out += ["    " + line for line in post_lines()]
    out += ["    " + line for line in joined_lines()]
    out += ["    " + line for line in red_lines()]
    out += ["    " + line for line in after_lines()]
    out += ["    " + line for line in old_after_lines(MACHINE_STATES[0])]
    return out


if __name__ == "__main__":
    print("\n".join(check(print if sys.argv[1:] == ["steps"] else (lambda s: None))))
