"""MAP24 "Left Hanging": the door puzzle (PLAN.md, "MAP24 "Left Hanging": the
first version, as decided", and "MAP24: the way out built: BLUE hung fifty
years ago"; since 2026-12-05 "MAP24: found in any pier, the string moved by
hand, a clean night room": the night room has no grille, a hatch from a
vestibule behind the brass door keeps BLUE out), checked in the build as
MAP21's to MAP23's.

    python3 tools/puzzle24.py              PUZZLE24: solution, states, stuck, lost
    python3 tools/puzzle24.py all          that, and the design's "To prove" lines, each by a variant

The endurance wing three times: NOW (the ruin), THEN (the 1960s, the doors on
test) and BEFORE (ten years before THEN: the wing's site, two yards under the
sky). Four doors: the clocked door (NOW and THEN; leans in the lobby NOW),
the ten-year door (THEN and BEFORE; hangs on test in 122 / 142 at the start),
GREEN (hangs NOW in 101, room A's doorway, at the start: since 2026-12-04 the
first door is found NOW and left BEFORE, PLAN.md "MAP24: the first door is
found NOW and left BEFORE"; until then it hung BEFORE in 141 at the start) and
BLUE (leans NOW in the vestibule behind the brass door). A door left hanging is an old door at every
later time (`old`). Regions NOW end in N, THEN in T, BEFORE are the yards, the
cellar and the pit; `exit` is the goal: BLUE's old self NOW in the brass frame
106 (BLUE hung BEFORE in 146, fifty years ago).

  hallN     the start: the lobby (frame 105, the clocked door leaning), the
            hall off it with bay C (frame 102), the wet bay E five steps down
            (barred NOW: its frame 103 seen, not reached), the hoist's shaft
            and the stair up to its top, the landing over the sump; the sump
            itself (a broken stair down to its bottom 128 under the hall),
            GREEN's far side NOW in the bottom's wall
  testN     room A NOW (frame 101), open to the lobby at all times (since
            2026-12-04); the brass door in its north wall to the vestibule,
            there only while a colour door hangs BEFORE in 141 (a cause that
            follows that frame: GREEN or BLUE), and with no lock. Back freely
  vestN     the vestibule behind the brass door NOW (2026-12-05): BLUE
            leaning at the start; in its north side the hatch into the night
            room (ajarmap.squeeze: empty hands only, both ways). Back to the
            test room freely
  nightN    the night room NOW (ajarmap.way_home, one clean room since
            2026-12-05; until then a grille parted it into nightW and
            nightE): BLUE's far side in its west end behind a pane of glass
            (since 2026-12-11), the brass frame 106 in its east end: plain
            brass, any door, since 2026-12-11 (BLUE's alone until then).
            With BLUE's old self in 106 the room opens onto itself and
            walking into either end is `exit`
  paneN     BLUE's far side NOW (since 2026-12-11): its recess in the night
            room's west mouth, behind the pane (an outfall: a grate before
            the pane). A look into the room and no way: back only through
            BLUE (tools/frame_survey.py's variant C)
  strongN   the strongroom NOW: frame 104 and no other way in; key 1
  galleryN  the gallery NOW, across the hoist's landing (there while the
            hoist was left up BEFORE); down is a drop into the shaft. A secret
  ledgeN    the sump's ledge, 112 over its bottom: key 2. Reached only by
            swimming, while the sump stands full (96 deep: the valve open THEN
            and GREEN hung at the wet bay's spot, 103 NOW, 123 THEN or 143
            BEFORE, its old self in the cistern NOW); down is a drop
  cisternN  the cistern NOW (frame 103; filled by the valve), behind bars
            from the hall: entered and left only through the door in 103
            (the clocked door hung THEN in 123, or old GREEN from the sump)
  hallT     the lobby THEN (frame 125), the hall (bay C with the test rig,
            frame 122), the dry pump bay (frame 123), the hoist's stair
  testT     room A THEN (frame 121), open to the lobby at all times
  strongT   the strongroom THEN: frame 124 only; the megasphere (a secret)
  galleryT  the gallery THEN across the landing: the valve
  storeT    GREEN's far side THEN: the store, locked for the night
  yardA     the site BEFORE: pier 142 (and the brass pier 146)
  plotA     the plot of room A BEFORE, railed off: the first frame 141. Its
            gate (keys 1 and 2, both ways) is the only way in or out
  yardB     the far yard BEFORE: piers 143 and 144 (the strongroom's ground),
            the hoist and its lever. No way between the yards
  cellarB   GREEN's far side BEFORE: the old building's cellar
  nstoreT   the night room's place THEN, the programme's store, sealed:
            BLUE's far side THEN in its west end, frame 126 (BLUE's alone,
            the twin of 106) in its east end. Only BLUE leads there
  pitB      BLUE's far side BEFORE: a trial pit of the dig, sealed, open to
            the sky. Only BLUE leads there
  (yardA also has the brass pier 146 BEFORE, BLUE's alone: the last frame,
  the twin of 126 and 106)

The second version (2026-12-01) adds:
  alcoveN   the alcove off the sump NOW (the third secret): up the heap's
            top tier, while the heap lies in the sump (the belt run THEN with
            GREEN, or old GREEN, in 123); down is a drop
  fitWestN, fitWestT   the fitters' room's west strip (NOW the fourth
            secret): open while the string line is at B BEFORE (partition B
            built, A not)
  fitEastN, fitEastT   its east strip: open while the line is at A (the
            start); the middle of the room is the hall's (hallN, hallT)
  The yard's string line BEFORE (yardA, moved by hand: USE on the string
  or its pegs, since 2026-12-05; until then a lever on a post) and the
  goods belt THEN (hallT, its lever in the pump bay) are causes.

The sump keeps its water when GREEN comes off (water.zs keeps no history) and
drains only through an old GREEN NOW in an outfall room: the solver asks for
the stricter condition, the link as it stands (what the player can be sure of).
"""
import copy
import sys

import solve
from ajarmap import BLUE, GREEN, NAMES
from ajarthen import THEN_ID, CLOCKED, TENYEAR

NOW_FRAMES = {101: "testN", 102: "hallN", 103: "cisternN", 104: "strongN", 105: "hallN"}
THEN_FRAMES = {121: "testT", 122: "hallT", 123: "hallT", 124: "strongT", 125: "hallT"}
BEFORE_FRAMES = {141: "plotA", 142: "yardA", 143: "yardB", 144: "yardB"}
HOME_FRAMES = {106: "nightN", 126: "nstoreT", 146: "yardA"}     # the night room's spot: the brass frame, its twins
HOME, HOME_THEN, HOME_BEFORE = 106, 126, 146
A_FRAME = 141                                   # the first frame BEFORE: the history follows it (the cause 11)
A_NOW = 101                                     # where GREEN hangs at the start (room A's doorway NOW)
SUMP_FULL = {"valve": "open", "hung": (GREEN, 103)}     # GREEN in 103, or old in 103 (hung in 123 or 143)
OPENS = ({"hung": (GREEN, A_FRAME)}, {"hung": (BLUE, A_FRAME)})     # a colour door BEFORE in 141: GREEN or BLUE
OUT = {"hung": (BLUE, HOME)}                    # BLUE in 106: its old self (BLUE hung BEFORE in 146)
# The second version (PLAN.md, "MAP24 "Left Hanging": the second version, as decided"). The heap lies in the sump
# NOW while the belt was left running THEN with GREEN in 123 (or old GREEN there: GREEN left BEFORE in 143): its top
# tier leads up into the alcove (the third secret); back is a drop. The fitters' room's strips (THEN and NOW): the
# west one open only with the string line at B, the east one only at A (the middle is the hall's)
HEAP_IN_SUMP = {"belt": "running", "hung": (GREEN, 123)}
ALCOVE_WALK = [("hallN", "alcoveN", "", None, HEAP_IN_SUMP), ("alcoveN", "hallN")]
FITTERS_WALK = [link for time in "NT" for side, at in (("West", "B"), ("East", "A"))
                for link in ((f"hall{time}", f"fit{side}{time}", "", None, {"line": at}),
                             (f"fit{side}{time}", f"hall{time}", "", None, {"line": at}))]

PUZZLE24 = dict(
    start="hallN", goal="exit", old=True, complete=True,
    names={**NAMES, CLOCKED: "the clocked door", TENYEAR: "the ten-year door"},
    frames={**NOW_FRAMES, **THEN_FRAMES, **BEFORE_FRAMES, **HOME_FRAMES},
    twins={**{f: f + THEN_ID for f in NOW_FRAMES}, HOME: HOME_THEN},
    befores={**{f: f + THEN_ID for f in THEN_FRAMES if f + THEN_ID in BEFORE_FRAMES}, HOME_THEN: HOME_BEFORE},
    doors={CLOCKED: dict(clock=True, lean="hallN"),
           TENYEAR: dict(clock=True, span=1, frame=122),
           GREEN: dict(home="hallN", home_then="storeT", home_before="cellarB", frame=A_NOW),
           BLUE: dict(home="paneN", home_then="nstoreT", home_before="pitB", lean="vestN")},
    # the home spot's frames: 106 NOW takes any door since 2026-12-11 (an `only` of its own with every door, or its
    # twin's would hold for it), 126 THEN and 146 BEFORE take BLUE only. The game lets the clocked door into 106 and
    # then fills 126 with its leaf, which the solver's twin rule refuses (126's `only`); no state reaches it (nobody
    # carries a door into the night room NOW: the hatch takes empty hands, BLUE's far side is behind the pane)
    only={HOME: (BLUE, GREEN, CLOCKED, TENYEAR), HOME_THEN: BLUE, HOME_BEFORE: BLUE,
          # frame A (2026-12-04): 121 and 141 refuse the ten-year door (hung in 121 it joined room A THEN to the plot
          # BEFORE, past the gate); 101 and 121 take the colour doors and the clocked door, 141 the colour doors
          A_NOW: (GREEN, BLUE, CLOCKED), A_NOW + THEN_ID: (GREEN, BLUE, CLOCKED), A_FRAME: (GREEN, BLUE)},
    causes={"hoist": dict(states=("down", "up"), start="down", at=["yardB"]),
            "valve": dict(states=("shut", "open"), start="shut", at=["galleryT"]),
            # the second version: the goods belt THEN (its lever in the pump bay)
            "belt": dict(states=("standing", "running"), start="standing", at=["hallT"]),
            # ... and the builders' string line BEFORE (moved by hand in yard A, 2026-12-05): where the partition was built
            "line": dict(states=("A", "B"), start="A", at=["yardA"])},
    walk=[
        *ALCOVE_WALK,
        *FITTERS_WALK,
        ("hallN", "testN"), ("testN", "hallN"), ("hallT", "testT"), ("testT", "hallT"),   # room A: always open
        *[("testN", "vestN", "", None, o) for o in OPENS], ("vestN", "testN"),     # the brass door: there while a
                                                                                   # colour door hangs in 141; no lock
        ("yardA", "plotA", "12"), ("plotA", "yardA", "12"),                        # the plot's gate: keys 1 and 2
        ("vestN", "nightN", "", "squeeze"), ("nightN", "vestN", "", "squeeze"),    # the hatch (2026-12-05)
        ("nightN", "exit", "", None, OUT),                                         # into either end of the room opened
        ("hallN", "galleryN", "", None, {"hoist": "up"}), ("galleryN", "hallN"),   # across the landing; a drop
        ("hallT", "galleryT", "", None, {"hoist": "up"}), ("galleryT", "hallT"),
        ("hallN", "ledgeN", "", None, SUMP_FULL), ("ledgeN", "hallN"),             # a swim; a drop
    ],
    keys={"1": "strongN", "2": "ledgeN"},
)


def variant(change):
    q = copy.deepcopy(PUZZLE24)
    change(q)
    q.pop("complete")
    return q


def no_hoist(q):
    q["causes"]["hoist"]["states"] = ("down",)


def no_valve(q):
    q["causes"]["valve"]["states"] = ("shut",)


def not_in(frame, door, also=None):
    """`door` never hangs in `frame` (every other door does); `also`: the twin's own list, where the frame's
    would hold for its twin too."""
    def change(q):
        every = tuple(sorted(q["doors"]))
        q.setdefault("only", {})[frame] = tuple(c for c in every if c != door)
        if also:
            q["only"][also] = every
    return change


def no_blue_in_146(q):
    """BLUE never hangs BEFORE in 146 (the pier takes no door)."""
    q["only"][HOME_BEFORE] = ()


def no_green_at_e(q):
    """GREEN at the wet bay's spot at no time (103, 123, 143)."""
    for f in (103, 123, 143):
        not_in(f, GREEN, None)(q)


def no_belt(q):
    """The belt is never run THEN."""
    q["causes"]["belt"]["states"] = ("standing",)


def no_green_at_123(q):
    """GREEN never at 123 at its time: never hung THEN in 123 nor BEFORE in 143 (it may hang NOW in 103)."""
    not_in(123, GREEN, also=103)(q)
    not_in(143, GREEN)(q)


def no_secrets(q):
    """The walks into the second version's secrets taken out."""
    q["walk"] = [w for w in q["walk"] if not any(r in w[:2] for r in SECRETS)]


def no_line_b(q):
    """The string line is never moved to B."""
    q["causes"]["line"]["states"] = ("A",)


def no_colour_in_141(q):
    """No colour door (GREEN, BLUE) ever hangs BEFORE in 141 (2026-12-04)."""
    every = q.get("only", {}).get(A_FRAME, tuple(sorted(q["doors"])))
    every = every if isinstance(every, tuple) else (every,)
    q.setdefault("only", {})[A_FRAME] = tuple(c for c in every if c not in (GREEN, BLUE))


def plot_facts(p):
    """After solve(p): the design's facts of the plot's gate (2026-12-04), as [(line, holds)]: no state the
    player can bring about has him in the plot without both keys, or a colour door in 141 while he stands outside
    the plot without both keys."""
    states = list(solve.solve.plain[0])
    both = lambda s: "1" in s[3] and "2" in s[3]
    colours = [i for i, c in enumerate(sorted(p["doors"])) if c in (GREEN, BLUE)]
    in141 = lambda s: any(s[2][i] == ("frame", A_FRAME) for i in colours)
    return [("the plot never entered without both keys", not any(s[0] == "plotA" and not both(s) for s in states)),
            ("a colour door in 141 with the player outside the plot only with both keys",
             not any(in141(s) and s[0] != "plotA" and not both(s) for s in states))]


SECRETS = ("alcoveN", "fitWestN", "fitWestT")
NEVER = {}          # a variant's title: the region it must never reach (it may well be solvable)
NEVER["without the belt run THEN: the alcove never reached"] = "alcoveN"
NEVER["without GREEN at 123 at its time (hung THEN in 123 or BEFORE in 143): the alcove never reached"] = "alcoveN"
NEVER["without the line at B: the west strip never reached (THEN or NOW)"] = ("fitWestN", "fitWestT")
NEVER["with no colour door ever in 141: the night room never reached"] = ("vestN", "nightN")

VARIANTS = [
    ("without the hoist (it never goes up)", no_hoist),
    ("without the valve (it never opens)", no_valve),
    ("without GREEN left in 144", not_in(144, GREEN)),
    ("without GREEN left THEN in 123 (it may hang NOW in 103 or BEFORE in 143)", not_in(123, GREEN, also=103)),
    ("without GREEN at the wet bay's spot at any time (103, 123, 143)", no_green_at_e),
    ("without the ten-year door in 123 (143)", not_in(123, TENYEAR, also=103)),
    ("without the ten-year door in 144 (124)", not_in(144, TENYEAR)),
    ("without BLUE hung in 146 (the pier takes no door)", no_blue_in_146),
    ("without the belt run THEN: the alcove never reached", no_belt),
    ("without GREEN at 123 at its time (hung THEN in 123 or BEFORE in 143): the alcove never reached", no_green_at_123),
    ("without the line at B: the west strip never reached (THEN or NOW)", no_line_b),
    ("without the second version's secrets: the way out as before", no_secrets),
    ("with no colour door ever in 141: the night room never reached", no_colour_in_141),
]


def reached(p, region):
    """After solve(p): the states the player's own moves reach in which he stands in `region`."""
    return [s for s in solve.solve.plain[0] if s[0] == region]


def where(p, s):
    return dict(zip(sorted(p["doors"]), s[2]))


def describe(p, s):
    here, carried, locs, keys, _, _, _, _, cs = s
    nm = p["names"]
    parts = [f"in {here}", f"holding {nm.get(carried, carried)}" if carried is not None else "empty hands"]
    for c, loc in zip(sorted(p["doors"]), locs):
        if c != carried:
            parts.append(f"{nm.get(c, c)} {'hung in' if loc[0] == 'frame' else 'leans in'} {loc[1]}")
    parts.append("keys " + ("".join(keys) or "none"))
    parts.append(" ".join(f"{n} {v}" for n, v in zip(sorted(p["causes"]), cs)))
    return "; ".join(parts)


def report(p, title, quiet=False):
    actions, steps, seen, stuck = solve.solve(p)
    print(f"== {title}: " + (f"solvable in {actions} door actions" if actions is not None else "NO SOLUTION")
          + f", {seen} states, {len(stuck)} stuck", flush=True)
    if actions is not None and not quiet:
        for st in steps:
            print("    " + st)
    report.stuck, report.gone = stuck, []
    if actions is not None:
        report.gone = solve.lost(p)
        print("    can be lost for good: " + (", ".join(w for w, _ in report.gone) or "nothing"))
    for s in sorted(stuck, key=repr)[:5]:
        print("    stuck e.g.: " + describe(p, s))
    sys.stdout.flush()
    return actions


def to_prove():
    """The design's "To prove" lines: each a variant with no solution, or a fact of every state the player can
    bring about. Returns the lines that do not hold."""
    bad = []
    for line, holds in plot_facts(PUZZLE24):                # (solve.solve's last puzzle is PUZZLE24: main() solved it)
        print(f"== {line}: {'holds' if holds else 'DOES NOT HOLD'}", flush=True)
        if not holds:
            bad.append(line)
    for title, change in VARIANTS:
        q = variant(change)
        n = report(q, title, quiet=True)
        if title in NEVER:
            regions = NEVER[title] if isinstance(NEVER[title], tuple) else (NEVER[title],)
            gone = not any(reached(q, r) for r in regions)
            print(f"    {', '.join(regions)} reached: {'never' if gone else 'yes'}")
            if not gone:
                bad.append(title)
        elif "second version's secrets" in title:
            short = solve.solve(copy.deepcopy(PUZZLE24))[0]
            print(f"    the way out: {n} door actions against {short} with them")
            if n != short:
                bad.append(title)
        elif "ten-year door in 123" in title:
            gone = not reached(q, "yardB")
            print(f"    yard B reached: {'never' if gone else 'yes'}")
            if not gone:
                bad.append(title)
        elif "ten-year door in 144" in title:
            gone = not reached(q, "strongT")
            print(f"    the strongroom THEN (the megasphere) reached: {'never' if gone else 'yes'}")
            if not gone:
                bad.append(title)
        elif "left THEN in 123" in title:
            # decided 2026-11-28: the long way round stays (GREEN carried THEN through the clocked door hung in 123
            # into the cistern NOW and swapped in for it in 103): it must only be longer than the way as designed
            short = solve.solve(copy.deepcopy(PUZZLE24))[0]
            print(f"    the way round: {n} door actions against {short}" if n is not None else "    no way round")
            if n is not None and n <= short:
                bad.append(title)
        elif n is not None:
            bad.append(title)
    return bad


def clocked_only_now(q):
    """An option, not built and not taken (decided 2026-11-28: the long way round stays): with the bars, frame 103 takes only the clocked door NOW (ajarthen.clock_frame(when=
    (NOW,)), its clock trim), 123 any door. With the bars alone GREEN still gets into 103 NOW: carried THEN through
    the clocked door hung in 123 into the cistern and swapped in there for it (17 door actions)."""
    q.setdefault("only", {}).update({103: (CLOCKED,), 123: tuple(sorted(q["doors"]))})


def main(args):
    actions = report(PUZZLE24, "PUZZLE24 (MAP24 as decided)")
    if "all" in args:
        main_bad = []                           # the puzzle itself: stuck states and lost things fail too (2026-12-04)
        if actions is None:
            main_bad.append("no solution")
        if report.stuck:
            main_bad.append(f"{len(report.stuck)} stuck")
        if report.gone:
            main_bad.append("can be lost: " + ", ".join(w for w, _ in report.gone))
        bad = main_bad + to_prove()
        print("To prove: " + ("all hold" if not bad else "DO NOT HOLD: " + "; ".join(bad)))
        if bad:
            print("An option (not built): the bars, and 103 the clocked door's alone NOW")
            report(variant(clocked_only_now), "  with it", quiet=True)
            report(variant(lambda q: (clocked_only_now(q), q["only"].update({123: (CLOCKED, TENYEAR)}))),
                   "  with it, without GREEN left THEN in 123", quiet=True)


if __name__ == "__main__":
    main(sys.argv[1:])
