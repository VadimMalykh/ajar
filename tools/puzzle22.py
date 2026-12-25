"""MAP22 "Day Return": the door puzzle as designed (PLAN.md, "MAP22 'Day
Return': the first version, as decided" and "MAP22: BLUE's ambush with an
arch-vile; the way out is gated"), checked before the map is built.

    python3 tools/puzzle22.py              PUZZLE22: solution, states, stuck, lost
    python3 tools/puzzle22.py all          that, and every variant
    python3 tools/puzzle22.py keys         that, and it without each room key
    python3 tools/puzzle22.py bolt [all 1 2 3 4 open]   (a process each stays under 3 GB)  the bolt on the way round the dome's door as state, without the level's
                                           optional places; without each room key; and the map as it stood without it

MAP10's square forty years earlier, by day, the bus new; and the same square
now, at night, the old bus. Regions THEN end in T, NOW in N. The goal is
hanging BLUE in the brass frame of the line's night room then (home_frame,
home_door: the gate parts the frame from BLUE's far side).

  sqT       the square then: the stop, the bus's two faces, the lane, the shelter
  hotelT    line 1 (a fixed doorway)        stationT  line 5 (a fixed doorway)
  theatreT  RED's far side then; its stage door drops into pitT, whose
            doorway is the bus's door 8
  depotT    YELLOW's far side then; the clocked door stands here; its wicket
            lets out into the lane, a step down, and never in. Its bus gate
            onto the lane (a long cause, "gate", worked by a lever inside the
            depot then): down at the start; up, the lane and the depot are
            joined on foot both ways, then and now alike (now it stands as it
            was left then)
  lineT     the night room then, west of the gate, behind the shelter's brass
            door (keys 1 and 2): BLUE's far side then, the stair's landing
  lineE     the night room then, east of the gate: the brass frame HOME
            (BLUE's alone) and frame 125. The gate is a bolted door, the bolt
            on this side: the automatic key "g", got on first coming here
            (in the level: crossing the line north of frame 125, the only
            way in), opens it both ways for good
  stop2T    the other stop then: the 20. Its door 1 is door 8 of the 10, its
            door 2 the pit's doorway, its door 3 frame 126, its door 4 obsT
  obsT      the observatory's library then; domeT behind the door with the
            plate 2 (key 2), out by its stair (a door fits)
  museumT   the museum then, behind the door with the plate 1 (key 1), both
            ways: the great hall, the gallery, the cellar
  sqN       the square now: MAP10's, at night, the old bus
  stop2N, obsN, domeN, museumN   the same now. Key 3 lies in domeN
  theatreN  RED's far side now (as in MAP10): BLUE leans here. pitN as then
  depotN    YELLOW's far side now (as in MAP10); its wicket as then
  hotelN    line 1 now (a fixed doorway, door 1 of the old bus): MAP10's hotel,
            no frame, no key, no stand in it, nothing the way out needs
  stationN  line 5 now (a fixed doorway, door 5 of the old bus): MAP10's
            station, as hotelN; YELLOW is never seen there (below)
  lineN     the night room now, whole (the gate's wall is down): BLUE's far
            side and frame 105. MAP10's hole down into the shelter is shut by
            Doom's stone: with it open (lineN to sqN) the level can be lost,
            the player through the clocked door in 125 and down the hole
            (672 stuck states)

Frames. The bus then: 121 (door 2: RED hangs there at the start), 122 (door
7, in its back), 123 (door 6, brass, no twin), 124 (door 4). The old bus now:
MAP10's own 101 (door 2) and 102 (door 7), and 104 (door 4). The 20: 106 now
and 126 then (its door 3). 101/121, 102/122, 104/124 and 106/126 are twins
and take any door at both times: no frame of a bus is the clocked door's
alone (Vadim, 2026-11-27: hanging it there is the accident). 105/125 in the
night room's south wall are twins and the clocked door's alone. A colour door joins places, never times: hung on the
bus then it runs to its far side then, on the old bus now to the same place
now.

The turn and the keys. The first time the clocked door hangs, the times are
joined and what is now comes through: that is the turn. Nothing is to be had
from the districts before it: key 1 is carried by what then comes to the
hotel, key 2 by what comes to the theatre. Here: an automatic key "t", got
on first standing in sqN, opens galleryK, theatreK and museumK, where keys 1, 2
and 4 lie (key 4 is carried by what the turn brings to the museum; key 3
lies in the dome now). Keys 1 and 2 open the museum and the dome; the
shelter's brass door wants 3 and 4. (In
the level the turn comes at the hanging, a free step earlier.)

As first designed (2026-11-27): 8 door actions, 12437 states, 0 stuck. Gated
(2026-11-27): 12 door actions, 28633 states, 0 stuck, nothing lost; with `all`
the same without door 6's frame, 15 without door 7's, 12 with no way out of
the theatre but RED, each with 0 stuck. The shelter's brass door stays locked
from both sides: free from inside there are 92 stuck states.

Bigger (2026-11-27; PLAN.md, "MAP22 bigger"): the other stop, the
observatory, the museum, keys 3 and 4, door 4 an ordinary frame. 12 door
actions, 761148 states, 0 stuck, nothing lost (about 3 minutes). The dome and
the museum's cellar have no frame, and no squeeze on the way out: with
MAP10's drop, squeeze and frame there RED can be shut in for good (29856
stuck states).

The second version of the peace (2026-12-01; PLAN.md, "MAP22: the second
version of the peace"): the depot's bus gate, a long cause (causes "gate",
set in depotT; walks sqT-depotT and sqN-depotN while it is up). The
first-aid posts are outside the door puzzle. With the gate: 10 door actions
(12 without it), 1212387 states, 0 stuck, nothing lost. The shortest walk uses the gate once (the depot then on foot,
after YELLOW has been swapped out of 122); the walk of 12 without it is still
a walk.

Room 106 of the hotel then (2026-12-21; PLAN.md, "MAP22: the room on its side,
as built"): room106T, off hotelT by an ordinary door both ways, its lying
frame a way into the room on its side and back by the same frame (no door
action, no frame a door goes into).

The lobby on its side (2026-12-21; PLAN.md, "MAP22: the lobby on its side, as
built"): the gallery over the hotel's lobby then, reached from hotelT one way
only, through the lobby's frames, before the turn too; left by the gap in its
rail.

The two frames' roles since 2026-12-22 (PLAN.md, "MAP22: key 1 in room 106, the
lobby's frame a secret under a hatch"): key 1 lies in 106 on its side
(side106T: upright it is out of reach), from the start, before the turn "t" as
after it, so that 106's frame is on the only way. The lobby's is optional:
lobbyT (the lobby on its side, by frame A under its hatch: the level's fourth
secret) and galleryT (by B, one way: the prize). Both are regions, so "can be
lost for good: nothing" says that the secret can be had from every state from
which the goal still can. With it: 10 door actions, 1,387,344 states, 0 stuck,
nothing lost for good. No key can be done without (`python3 tools/puzzle22.py
keys`: each of the four taken out, no solution).

The fitters' trial bay (2026-12-23; PLAN.md, "MAP22: the door found hanging in
the fitters' trial bay, the start as it was"): the depot's bay behind the
yard's middle garage door, bayT (open onto the yard then) and bayN (shut in: it
joins nothing), the trial frame in its north wall at both times (107/127,
twins, the clocked door's alone). The clocked door hangs there at the start; the
level starts on the square then, as before. At the turn the bay door then
comes down for good. (With the bay open for ever: 47,800 stuck states, YELLOW
hung now, the clocked door in the trial frame, the gate down, the player
outside.) The solver has no link that shuts at a key, and needs none: from
depotT the bay is entered here only while the clocked door hangs in the trial
frame. After the turn that is never again, as in the level. Before it the level
also lets him carry the door back in and hang it again: the state that makes is
one he was in, or could be in, without having carried it out (his hands were
full: no other door moved), so the states are the level's, and only ways are
left out. bayN and bayT are lost with the bay door: `optional`.

The hotel now (2026-12-24; PLAN.md, "MAP22: the hotel NOW behind door 1"):
hotelN, joined to sqN both ways.

PINK's room over the depot (2026-12-25; PLAN.md, "MAP22: PINK's room over the
depot, finished"): pinkT, the crew's room then, joined to depotT both ways at
any time (the doorway in the garage's face and the stair inside; out by the hole
too); pinkN, the same room now, the level's fifth secret, reached from depotN
only while the fire stair is down (a long cause, "stair", up at the start, its
catch in pinkT) and left at any time (a drop from the landing). No frame, no key.

The station now (2026-12-25; PLAN.md, "MAP22: the station NOW behind door 5"):
stationN, joined to sqN both ways. No state has the player NOW while YELLOW
still leans in stationT, so what would stand on its far platform NOW before
YELLOW is taken THEN is never seen.

The way round the dome's door (2026-12-25; PLAN.md, "MAP22: key 2 is needed: the way round the dome's door is bolted
on the dome's side"): the passage from the top of the dome's stair to the library was open both ways in the map from
the first, and here one way, so that the map let him into the dome without key 2 and this model did not. In the map a
door bolted on the passage's side stands in it now. The bolt as state is with_bolt(): drawn on coming into the dome (it
is within reach there whatever he carries, and every way out goes by it), as the gate's "g"; "r" drawn THEN, "q" drawn
NOW; the way in from the library then while "r", now while "r" or "q" (what is done THEN stays done; drawn NOW it
changes nothing THEN). A bolt is drawn only by who has been in the dome, so has key 2 (bolt() checks it in every
state), and with key 2 the dome's own door is open to him: the bolt gives no way that is not there without it, so
PUZZLE22, the build's proof, has the links alone and is as it was (with the bolt it would be too large for the build).
"""
import copy
import sys

import solve
from ajarmap import RED, BLUE, YELLOW, HOME, NAMES
from ajarthen import THEN_ID

CLOCK = 10                                      # the clocked door's key
F2, F7, F4 = 101, 102, 104                      # the old bus's frames now: doors 2, 7 and 4; then = + THEN_ID
F5 = 105                                        # the night room's south wall now; then (125) east of the gate
F6 = 123                                        # door 6 of the bus then: no twin
F3B = 106                                       # door 3 of the 20, at the other stop: now; then = + THEN_ID
FT = 107                                        # the fitters' trial frame in the depot's bay: now; then = + THEN_ID

PUZZLE22 = dict(
    start="sqT", goal="exit", names={**NAMES, CLOCK: "the clocked door"}, complete=True,
    old=True,                                   # the old door rule (PLAN.md, "The two laws in MAP21, MAP22 and MAP24")
    frames={F2: "sqN", F7: "sqN", F4: "sqN", F5: "lineN", F3B: "stop2N", FT: "bayN",
            F2 + THEN_ID: "sqT", F7 + THEN_ID: "sqT", F4 + THEN_ID: "sqT", F5 + THEN_ID: "lineE",
            F3B + THEN_ID: "stop2T", FT + THEN_ID: "bayT", F6: "sqT", HOME: "lineE"},
    twins={f: f + THEN_ID for f in (F2, F7, F4, F5, F3B, FT)},
    then_frames=(F6, HOME),
    only={F5: CLOCK, F5 + THEN_ID: CLOCK, FT: CLOCK, FT + THEN_ID: CLOCK, HOME: BLUE},     # (no frame of a bus is the clocked door's alone)
    optional=("bayN", "bayT"),                  # shut off for good at the turn: nothing is in them
    home_frame=HOME,
    home_door=BLUE,
    walk=[
        ("bayT", "depotT"),                                     # the trial bay then, onto the yard; in again while the
        ("depotT", "bayT", "", "", {"hung": (CLOCK, FT)}),      # clocked door hangs there: above (bayN: shut in)
        ("sqT", "hotelT"), ("hotelT", "sqT"),                   # line 1
        ("sqN", "hotelN"), ("hotelN", "sqN"),                   # ... and now: an optional place, no frame in it
        ("hotelT", "room106T"), ("room106T", "hotelT"),         # room 106 then: its door ...
        ("room106T", "side106T"), ("side106T", "room106T"),     # ... and the room on its side, by the lying frame both ways:
                                                                # key 1 lies there (upright it is out of reach)
        ("sqT", "stationT"), ("stationT", "sqT"),               # line 5
        ("sqN", "stationN"), ("stationN", "sqN"),               # ... and now: optional as the hotel now
        ("theatreT", "pitT"), ("pitT", "stop2T"), ("stop2T", "pitT"),   # the stage door: a drop; door 2 of the 20
        ("theatreN", "pitN"), ("pitN", "stop2N"), ("stop2N", "pitN"),
        ("sqT", "stop2T"), ("stop2T", "sqT"), ("sqN", "stop2N"), ("stop2N", "sqN"),     # door 8 of the 10: door 1 of the 20
        ("stop2T", "obsT"), ("obsT", "stop2T"), ("stop2N", "obsN"), ("obsN", "stop2N"), # door 4 of the 20
        ("obsT", "domeT", "2"), ("domeT", "obsT"),              # the dome's door; out by its stair, a door in hand or not
        ("obsN", "domeN", "2"), ("domeN", "obsN"),
        ("sqT", "museumT", "1"), ("museumT", "sqT", "1"),       # the museum's door on the square
        ("sqN", "museumN", "1"), ("museumN", "sqN", "1"),
        ("depotT", "sqT"), ("depotN", "sqN"),                   # the wicket: a step down, never in
        ("lineT", "lineE", "g"), ("lineE", "lineT", "g"),       # the gate: bolted on its east side
        ("sqT", "lineT", "34"), ("lineT", "sqT", "34"),         # the shelter's brass door
        ("hotelT", "lobbyT"), ("lobbyT", "hotelT"),             # the lobby on its side (the level's fourth secret,
                                                                # counted on first standing there): by A under its
                                                                # hatch, and back by A
        ("lobbyT", "galleryT"), ("galleryT", "hotelT"),         # ... out by B on the gallery (the prize), one way; down
                                                                # by the gap in its rail
        ("theatreT", "theatreK", "t"), ("theatreK", "theatreT", "t"),
        ("museumT", "museumK", "t"), ("museumK", "museumT", "t"),   # ... and to the museum key 4
        ("sqT", "depotT", "", "", {"gate": "up"}),              # the depot's bus gate, up: the lane and the depot
        ("sqN", "depotN", "", "", {"gate": "up"}),              # joined on foot, then and now (now as left then)
        ("depotT", "pinkT"), ("pinkT", "depotT"),               # PINK's room over the garage then: its own doorway
        ("depotN", "pinkN", "", "", {"stair": "down"}), ("pinkN", "depotN"),    # ... now: by the fire stair; out, a drop
    ],
    causes=dict(gate=dict(states=("down", "up"), start="down", at=["depotT"]),
                stair=dict(states=("up", "down"), start="up", at=["pinkT"])),
    keys={"1": "side106T", "2": "theatreK", "3": "domeN", "4": "museumK", "t": "sqN", "g": "lineE"},
    auto="tg",
    doors={
        CLOCK: dict(clock=True, frame=FT),
        RED: dict(home="theatreN", home_then="theatreT", frame=F2 + THEN_ID),
        YELLOW: dict(home="depotN", home_then="depotT", lean="stationT"),
        BLUE: dict(home="lineN", home_then="lineT", lean="theatreN"),
    },
)


def without_frame(f, p=PUZZLE22):
    """p without a frame (a now id: its twin too): is it needed?"""
    q = copy.deepcopy(p)
    for x in (f, q["twins"].pop(f, None)):
        if x is not None:
            q["frames"].pop(x)
    q["then_frames"] = tuple(x for x in q["then_frames"] if x != f)
    return q


def no_pit(p=PUZZLE22):
    """The theatre with no way out but RED, at both times."""
    q = copy.deepcopy(p)
    q["walk"] = [w for w in q["walk"] if not {"pitT", "pitN"} & set(w[:2])]
    return q


def without_key(k, p=PUZZLE22):
    """p with room key k nowhere: is it needed? (every door that wants it stays shut)"""
    q = copy.deepcopy(p)
    q["keys"][k] = "nowhere"
    return q


def smaller(p=PUZZLE22):
    """p without its optional places (PINK's room and the fire stair, the lobby on its side, the hotel and the station
    now): no frame, key or door is in them."""
    q = copy.deepcopy(p)
    gone = {"pinkT", "pinkN", "lobbyT", "galleryT", "hotelN", "stationN"}
    q["walk"] = [w for w in q["walk"] if not gone & set(w[:2])]
    del q["causes"]["stair"]
    return q


ROUND = (("obsT", "domeT"), ("domeT", "obsT"), ("obsN", "domeN"), ("domeN", "obsN"))


def with_bolt(p=PUZZLE22):
    """p with the bolt on the way round the dome's door: "r" drawn THEN, "q" drawn NOW (above)."""
    q = copy.deepcopy(p)
    q["walk"] = [w for w in q["walk"] if tuple(w[:2]) not in ROUND] + [
        ("obsT", "domeT", "2"), ("obsN", "domeN", "2"),         # the dome's own door
        ("domeT", "obsT", "r"), ("obsT", "domeT", "r"),         # the way round, its bolt drawn
        ("domeN", "obsN", "q"), ("obsN", "domeN", "q"), ("domeN", "obsN", "r"), ("obsN", "domeN", "r")]
    q["keys"].update(r="domeT", q="domeN")
    q["auto"] += "rq"
    return q


def without_bolt(p=PUZZLE22):
    """p with the way round open both ways, as the map was built until 2026-12-25."""
    q = copy.deepcopy(p)
    q["walk"] += [("obsT", "domeT"), ("obsN", "domeN")]
    return q


def bolt(cases=()):
    """All of it, or the cases named: "all", a key's number, "open" (one process for all of them passes 3 GB)."""
    cases = cases or ("all", "1", "2", "3", "4", "open")
    p = with_bolt(smaller())
    if "all" in cases:
        report(p, "with the bolt, without the optional places", quiet=True)
        drawn = [s for s in solve.solve.dist if {"r", "q"} & set(s[3])]
        print(f"    the bolt drawn in {len(drawn)} states, without key 2 in {sum('2' not in s[3] for s in drawn)}", flush=True)
    for k in "1234":
        if k in cases:
            report(without_key(k, p), f"with the bolt, without key {k}", quiet=True)
    if "open" in cases:
        report(without_key("2", without_bolt(smaller())), "the way round open, as built until 2026-12-25, without key 2", quiet=True)


def describe(p, s):
    here, carried, locs, keys, _, _, _, _, cs = s[:9]
    parts = [f"in {here}", f"holding {p['names'].get(carried, carried)}" if carried is not None else "empty hands"]
    for c, loc in zip(sorted(p["doors"]), locs):
        if c != carried:
            parts.append(f"{p['names'].get(c, c)} {'hung in' if loc[0] == 'frame' else 'leans in'} {loc[1]}")
    parts.append("keys " + ("".join(keys) or "none"))
    return "; ".join(parts)


def report(p, title, quiet=False):
    actions, steps, seen, stuck = solve.solve(p)
    print(f"== {title}: " + (f"solvable in {actions} door actions" if actions is not None else "NO SOLUTION")
          + f", {seen} states, {len(stuck)} stuck", flush=True)
    if actions is None:
        return
    if not quiet:
        for st in steps:
            print("    " + st)
    print("    can be lost for good: " + (", ".join(w for w, _ in solve.lost(p)) or "nothing"))
    for s in sorted(stuck, key=repr)[:5]:
        print("    stuck e.g.: " + describe(p, s))
    sys.stdout.flush()


def main(args):
    if args[:1] == ["bolt"]:
        return bolt(args[1:])
    report(PUZZLE22, "PUZZLE22 (MAP22 as designed)")
    if "all" in args:
        report(no_pit(), "the theatre with no way out but RED", quiet=True)
        for f in (F7, F6, F3B, F4):             # (RED hangs in door 2's at the start)
            report(without_frame(f), f"without frame {f}", quiet=True)
    if "keys" in args:
        for k in "1234":
            report(without_key(k), f"without key {k}", quiet=True)


if __name__ == "__main__":
    main(sys.argv[1:])
