"""Checks a level's door puzzle: solvable, how long, and no way to get stuck.

A puzzle is a dict:
  start, goal   region names
  walk          [(from, to)] one-way walking links (drops); add both ways if needed
                (a fixed doorway is one link each way). (from, to, keys) is a
                locked door: it needs every key in `keys` ("23" is keys 2 and 3).
                (from, to, keys, "squeeze") is a way too small for a door:
                it needs empty hands as well (see "Squeezes" in PLAN.md)
  keys          optional {key name: region where it lies}
  auto          optional: the keys that are not keys but something that happens
                by itself on first coming to that region (a bolted door that
                opens as you arrive: see ajarmap.bolted). Use letters for them
  frames        {frame line id: region}
  names         optional {colour: name} for the printed solution
  doors         {colour: dict(home=region, frame=id) or dict(home=region, lean=region)
                or dict(home=region, thief=True): the thief starts with it}
                A leaf of a Pair (ajarmap.pair) has no home: dict(pair=the
                other leaf's key, lean=region or frame=id). The two leaves
                have keys of their own (ajarmap.LEAVES), not their colour.
                Hung both, each frame leads to the other; one alone is shut
  thief         optional dict(zone=region, sees=[regions]): one thief, which
                stays in `zone` and can see the player there and in `sees`.
                A porter (MAP16) has more: takes=(doors): the only doors it
                takes; into=frame id: it hangs what it carries in that frame
                only (which need not be in its zone), never swaps, and never
                takes a door out of it; watched=True: it picks up a leaning
                door only while it sees the player, as it takes a hung one;
                respawn=True: killing it only makes it drop what it carries
                (another comes). A porter is also the player's to use: with
                its frame empty and the player where it sees them, a door it
                takes that hangs or leans in its zone can be left to it, and
                it carries that door to its frame (a move of the player's
                that costs no action)
  nailer        optional dict(zone=region or [regions]): one nailer, which can
                walk to the frames in those regions. (region, key) in the
                list: only once the player has that key (a gate that opens)
  home_frame    optional frame id (ajarmap.way_home): the level is also won by
                hanging in it the door whose home is that frame's region
                (or the door `home_door`, where a grille parts the two;
                the search then goes on past that. The door is not fixed
                there (2026-12-02): it comes down again, or is swapped out,
                as any hung door, and the way out is shut again)
  home_chain    optional dict(frames=[two frame ids], doors=[two colours])
                (ajarmap.way_through): the level is won when those two doors
                hang in those two frames, either way round. With
                level=n, only while the lift stands at floor n as well: one
                of the frames is in the car, the other on that landing, and
                they face each other only there (MAP14). With
                secret=dict(frame=id, door=colour) (ajarmap.way_longer) there
                is a longer loop as well, and a secret way out: that door
                and one of the two in the two frames, the other of the two
                in the frame `secret` names. It is won too, and lost() says
                if it can ever be put out of reach
  no_stray      optional [regions] where no Stray door can ever hang: none
                leans there, and no door is carried in (every way in is a
                squeeze, and no far side is there but a blank's own, whose
                door never leaves). No draw is made from a frame there
  pool          optional [regions] of the level's stray places, which only a
                Stray door opens onto (it may also open onto the far side
                of a coloured door). The Stray doors themselves are not
                listed: see below
  only          optional {frame id: colour, or a tuple of colours}: no other
                door hangs in that frame
  stays         optional {frame id: colour}: that door, once hung in that
                frame, stays there for good (MAP03's old door, rusted to
                its frame). Not a way out the player builds: since
                2026-12-02 that comes down again as any hung door
  dash          optional dict(at=region, to=region, limit=units, legs={(a, b):
                units}): a way that a lever in `at` opens for a few seconds
                (ajarmap.shutter). Whatever is carried gets from `at` to `to`
                if a route from "lever" to "shutter" is no longer than
                `limit`. A leg is a stretch that can be run with a door in
                hand, one way; its ends are "lever", "shutter", a frame's
                line id or a far side's (200 + colour). A hung door joins
                its frame and its far side. A list of such dicts: one for
                each lever and its shutter (each has its own "lever" and
                "shutter" ends)
  lift          optional dict(car=region, floors=[the region of each landing,
                from the bottom], buttons={region: (the floors a button
                there sends the car to)}, at=the floor it starts on, 0 if
                not given) (ajarmap.lift_button): one lift. The car is a
                region like any other, with frames and far sides of its
                own, and is joined on foot to the landing it stands at.
                Sending it costs nothing, and a door rides in it
  lures         optional [dict(home=region, to=region, key=letter, name=word)]:
                a monster that follows the player through doors and, on
                reaching `to`, does something (MAP16's baron on the
                weighbridge). It has a place of its own in the state, and
                starts in `home`. When the player steps through a hung door
                from the region it is in, it may come with them or stay (both
                happen: the player's choice). It goes by hung doors only:
                never by a drop, a squeeze or a doorway of the building's
                (walk links). Killed (a free move, any time, wherever it is)
                another is at `home`. In `to` it gives the player the key
                `key` for good and is gone from the state. `name` is for the
                printed solution ("monster" if not given).
                The older form, dict(at=region, door=colour, frame=id,
                to=region, key=letter, needs=letters), is a move only: with
                that door hanging in that frame and every key in `needs`, the
                player in `at` may go through it to `to` and has the key `key`
  sights        optional {key (a letter): what sets it off} (ajarmap.target):
                something that is shot, and opens steel doors (walk links
                that need that key) for good. dict(through=door): a target
                in that door's home, shot from wherever the door hangs, so
                the player has to be in that frame's region.
                dict(at=region, lines=[{door: (frames it may hang in)}]): an
                emitter's button in `at`, and the arrangements of doors,
                any one of which puts its beam on the sensor. A line may also
                hold "cut": {blank door: (frames)}: that blank is cut at one
                of those frames (MAP17's returns room: {BLANK: (106, 107),
                "cut": {BLANK: (106, 107)}} is the blank joining 106 and 107,
                cut at either end and hung in the other)
A door with barred=True (a rail before its far side) is never walked through.

Two times (levels 21 on: the same rooms now and forty years earlier, then).
To the solver both are regions like any other; three things join them:
  twins         optional {now frame id: then frame id}: the same frame in both
                times. Both ids are listed in `frames`, each with its region.
                An `only` given for one id holds for its twin too (unless the
                twin has an `only` of its own)
  the clocked door  a door dict(clock=True, frame=id) or dict(clock=True,
                lean=region), with no home (ajartime). Hung in a frame that
                has a twin, it fills that frame and its twin and joins their
                two regions both ways; it is taken down (or swapped out) from
                either side. It hangs, or is swapped in, only where the frame
                and its twin are both free but for the door swapped out. In
                the state it is at the now id. A plain door fills its own
                frame only, and joins places, never times (Vadim, 2026-11-26):
                with home_then=region beside its home, hung in a then frame
                (a twin's then id) it leads to home_then, the same far side
                forty years earlier, and hung in a now frame to home. Without
                home_then its far side is the one place `home` (the first
                MAP21, and the lab before the rule).
  then_frames   optional (frame ids): frames then that have no twin now (a
                brass frame in a night room that is whole only then) Not modelled with a thief, a nailer, a dash or
                the Stray pool (solve() refuses those)
  causes        optional {name: dict(states=(...), start=state, at=[regions],
                via={frame id: region})}: a fixture then, with a few states
                (a valve, a belt, a beam). In one of `at`, or in a `via`
                region while the clocked door hangs in that frame (shot
                through it), the player sets it to any of its states: a move
                that costs nothing, like a shot target
  walk          a fifth element (from, to, keys, squeeze, when): `squeeze` is
                "squeeze" or "" / None, and `when` a dict: {cause: state, or
                a tuple of states} and/or "hung": (door, frame id); the link
                is there only while all of it holds (for the clocked door
                either twin id will do); "apart": True, only while the clocked
                door hangs nowhere (the two times apart: MAP23's bones, which
                stand in now for a monster alive then only then). Things left
                in a region a cause cuts off stay there

Three times (the three times lab, tools/map_before.py: before, ten years
before then). As two times, and:
  befores       optional {then frame id: before frame id}: the same frame
                then and before (a then id is its now twin's + 20, a before
                id + 40). Both ids are listed in `frames`. A then frame that
                is only in `befores` (no now twin) is a then frame all the same
  more clocked doors  dict(clock=True, span=1, ...): the ten-year door, which
                joins a then frame to its before twin as the clocked door
                (span 0, the default) joins now and then: it fills the frame
                and its twin under its own span, is kept at the then id, and
                hangs nowhere else. One clocked door for each span. Carried,
                any door goes through either
  home_before   beside home and home_then: a plain door hung in a before
                frame (a `befores` value, or one of before_frames) leads to
                its far side before
  before_frames optional (frame ids): frames before that have no twin then
  causes        with door=colour: shot through that clocked door only, in a
                `via` frame (a cause before is shot from then through the
                ten-year door; any clocked door if not given)
  "apart"       means what it means for two times: the clocked door (span 0)
                hangs nowhere, now and then apart; the ten-year door does not
                count

A door left hanging (the old door lab, tools/map_before.py; PLAN.md, "The old
door lab"), with old=True:
  old           a plain door (no clock, no pair) hung in a then or before
                frame is an old door in the same frame at every later time
                (its `befores` and `twins` ids nearer now): it fills that
                frame, joins its region to the door's far side at that time
                (home_then, home), and is never taken down or swapped out
                there. A plain door is not hung (nor swapped in) where a
                later frame at its spot is filled by anything but what goes
                with the door swapped out. A clocked door is swapped in for a
                plain door whose old self is all that fills its twin (the
                old self comes down with it: PLAN.md, "The old door rule,
                mended", 2026-11-28)

Four times (the four-times lab ROUND, tools/map_round.py; PLAN.md, "MAP30: what the tools take at four times"): with
`old`, and
  afters        optional {now frame id: after frame id}: the same frame NOW and AFTER (forty years after NOW; an
                after id is its now twin's + 60). Listed in `frames` too. A plain door hung NOW, THEN or BEFORE in a
                frame whose spot has an after frame (by its `befores` and `twins` to the now id) is an old door in
                the after frame as well: it fills it, is never taken down or swapped out there, and keeps a plain
                door out of the frames at its spot at the earlier times (as any later frame filled)
  after_open    optional True (then.zs, Times(after_open=True)): such an old self AFTER stands open, and joins its
                frame's region to the door's far side AFTER (home_after) both ways; without it, it is shut and joins
                nothing
  home_after    beside home: the door's far side AFTER (a plain door hung in an after frame leads there too)
  walk          a fifth element's "free": frame id: the link is there only while no door (an old self too) fills
                that frame (MAP30's street AFTER: Doom's wall stands across a gateway while a door's old self hangs
                in the frame before it)

The blank door (the blank door lab, tools/map_blank.py; PLAN.md, "The blank
door lab"), a door dict(blank=True, lean=region): it has no far side until it
is cut. In the state (its last element: one entry for each blank door, in
order of key) a blank is uncut (None) or cut at a frame id.
  cut           one action: the player carries an uncut blank and is in the
                region of an empty plain frame (not in `only` or `stays`, not
                the home_frame, not a frame of home_chain): that frame is the
                blank's far side for good. Nothing hangs or is swapped there
                again (it is no frame any more), the blank stays carried, and
                its home is that frame's region from then on
  uncut         it is picked up, carried, taken through doors and down drops
                as any door, but never hung or swapped in: cutting is all a
                frame does with it
  cut           it is a plain door whose home is its frame's region: hung,
                unhinged, swapped; hung, it joins its frame's region and that
                home both ways. With `pool` its far side is one more place a
                Stray door may open onto while it hangs nowhere (an uncut one
                has none); with `dash` a hung cut blank joins its frame and its
                far side, whose leg end is the cut frame's id
Not modelled with times (twins, befores and the like), a lift, a thief, a
nailer or `old` (solve() refuses those), and it never makes a home_frame's way
out (it has no `home`).

The fitter's rules (the fitter's lab, tools/map_fitter.py; MAP29), with blanks:
  patterns      optional {frame id: colour, or None}: fitter's patterns
                (ajarmap.pattern), each id listed in `frames` with its region as
                well. A blank is cut there as at a plain frame (one action, the
                player in its region, an uncut blank in hand, the pattern not
                yet cut): it is the blank's far side for good. Nothing ever
                hangs or is swapped there, cut or not, and no Stray door is
                drawn from there. A blank cut at a pattern has the pattern's
                colour (None: it stays plain); one cut at a plain frame has none
  only          (as above) also admits a cut blank by its colour: a colour in
                the tuple admits a blank cut at a pattern of that colour, and
                the token "plain" (ajarmap.PLAIN_DOOR) one cut at a pattern of
                colour None. A blank cut at a plain frame matches neither. So a
                bay (ajarmap.bay) is `only={frame: (its colour or "plain", the
                way-out door)}`; an `only` frame is never cut (_cuttable)
  stands        optional {stand id: region}: door stands (ajarmap.stand, the
                fitters' rack). A stand holds one door or none, any door (an
                uncut blank too). In its region: with a door carried and the
                stand empty, put it there; with empty hands, take the door on
                it; carried and full, swap the two. One action each. A door on
                a stand joins nothing and fills no frame (it hangs nowhere: its
                far side is in the Stray pool as a leaning door's). Not
                modelled with a thief, a nailer, a lift, times (twins, befores
                and the like, `old`) or the clocked door: solve() refuses those

The building site (the fitter's lab, tools/map_fitter.py; MAP29), with blanks and `pool`:
  sites         optional {site frame id: region}: frames with no room behind
                them (ajarmap.site), NOT listed in `frames`. In its region,
                an uncut blank carried is hung there: one action, and it is a
                Stray door from then on, open at once onto a place of the pool
                for a few seconds and then gone for good (its place in the
                state ("gone",)), the hands empty. The player may go through
                it to that place at once: with one place to open onto (see
                pool_only) that is a move of his ("... through it to P", one
                action in all); with more, a draw (see below), which no win
                may depend on. Nothing else hangs in a site frame, and no
                other draw is made in the level: its Stray doors are those
                made at its sites
  pool_only     optional True (ajarmap.places_only): the pool is the
                level's stray places alone, `pool`; not the far side of a
                door that hangs nowhere

The hatch door (the hatch door lab, tools/map_hatch.py; PLAN.md, "The hatch
door lab"), a door dict(hatch=True, home=region, lean=region or frame=id): a
colour door in every respect but one. It is picked up, carried, hung,
unhinged, swapped, taken by a thief and hung by one as any door; a frame it
hangs in is filled; while it hangs nowhere its far side is one more place a
Stray door may open onto. But hung, only the hatch in its leaf is open: sight,
shots and sound pass, no body. So nothing walks through it: not the player,
not a lure, not a thief, and a dash does not run through it (it joins no
frame and far side for a run). What it is for: a `sights` entry
dict(through=it), a target in its home shot from wherever it hangs, works
through it as through any door. Refused (solve() raises): a hatch door with
times (twins, befores and the like), a lift or `old`, or one that is also a
clocked door, a Pair's leaf or a blank.

The Trio (the Trio lab, tools/map_trio.py; PLAN.md, "The Trio lab"): three
leaves of one trio, each a door dict(trio=(number, index), lean=region or
frame=id), index 1, 2, 3 for leaves I, II, III (ajarmap.trio_leaves). A leaf
has no far side of its own (no `home`): hung, it opens onto the frame where
another leaf of its trio hangs, ONE WAY: through leaf X's frame the player
goes from X's frame's region to that frame's region, and not back (what that
frame opens onto is its own leaf's business). Which leaf, by the PUZZLE's
  trio_rule     "ring": I onto II, II onto III, III onto I, always (a leaf
                whose next one hangs nowhere is shut); "next": each leaf onto
                the next of I, II, III, I that hangs somewhere (two hung are
                a Pair; three hung, a ring one way)
It is picked up, carried, hung, unhinged and swapped as any door, a lure
follows the player through it (one way, as he goes), and it makes no way out
by itself (no home). Not modelled: a dash through it (it joins nothing for a
run), a `sights` entry through it, the Stray pool (a leaf is never a place a
Stray door opens onto, as a Pair's). Refused (solve() raises): a Trio with
times (twins, befores and the like), `old`, a lift, a thief or a nailer; a
leaf that is also a clocked door, a Pair's leaf, a blank or a hatch door, or
has a home; a trio that is not three leaves I, II, III; trio_rule missing.

The Flip as an ordinary door (the lab FLIP, tools/map_flip.py; PLAN.md, "The
Flip as an ordinary door: the lab FLIP"), a door dict(flip=(region_a,
region_b), lean=region): one leaf with two far sides and no home. It has a
next side, region_a at the start. Every hang, plain or a swap in, makes it
open onto the next side, and the other becomes next; taken down, nothing
changes, and nothing changes while it hangs. Hung in a frame, it joins the
frame's region and the side it opened onto at that hang, both ways, as a
colour door joins its home. In the state (an element after the blanks', on a
level with a Flip only: one entry for each Flip, in order of key) a Flip's
next side, 0 region_a, 1 region_b. It is
picked up, carried and taken through doors as any door, a lure follows the
player through it, and it makes no way out (no home). Not modelled: a dash
through it (it joins nothing for a run), a `sights` entry through it, the
Stray pool. Refused (solve() raises): a Flip with times (twins, befores and
the like), `old`, a lift, a thief, a nailer or `pool`; a Flip that is also a
clocked door, a Pair's leaf, a Trio's, a blank or a hatch door, has a home or
does not start leaning.

One day passing (MAP29's fourth version: the night, then the morning after; PLAN.md, "MAP29: the fourth version").
Not the time-travel maps' twins, `old` or clocked door, which join one place at times years apart: here the same
place goes from one hour to the next once, by itself, and its ways open and shut with it.
  daybreak      optional dict(hours=(first, second), at=[regions], hung={frame id: colour}, say=words): the level
                begins at the first hour (MAP29: "night") and turns to the second ("day") once, for good. The moment
                the player is in one of `at` at the first hour with every door of `hung` hanging in its frame (a
                colour there admits a blank cut at a pattern of that colour, as `only` does), it is the second hour.
                It is forced: in such a state nothing else can be done first (no step on, no door action, no key, no
                free move), and it costs no action. The printed solution has it as a line of its own, `say` ("the
                <second hour> comes" if not given). It is kept in the state as a key that is never lost, named
                DAYBREAK + the second hour (no other key may begin with DAYBREAK)
  walk          a fifth element's "hour": one of the two hours: the link is there only at that hour (a way open by
                night only, or by day only); a link without it is there at both
  lost()        a place or key had by day (at the second hour) is reported if any state can lose it. One had at night
                only is lost for every play when the morning comes, and is reported only if it can be lost while the
                night's work is not done: a state in which every door of `hung` hangs counts as the morning already,
                wherever the player stands, since the change comes at his next step into `at` by whatever way he
                takes (that he could first take a door down again is a difference for the search, not for him). The
                stuck analysis does not use this: stuck is about winning
Refused (solve() raises): daybreak with a thief, a nailer, a dash, the Stray pool or site frames (their moves are
luck, and would have to be ordered against a morning that lets nothing happen first), or with times (twins,
befores, then_frames, before_frames, afters, `old`, a clocked door); an "hour" in a walk link without daybreak, or
naming neither of its hours; a key, sight or lure's key beginning with DAYBREAK; a cause named "hour".

Regions are places you can walk around freely. Walking, picking up a key and
stepping through a hung door are free; pick up / hang / unhinge / swap cost
one action each. Keys are never lost.

The thief is not an opponent to be outplayed but a source of disorder: it may
at any time pick up a door leaning in its zone, hang the one it carries in an
empty frame there, and, while it can see the player, take a hung door down or
swap it. The player can kill it when in its zone; its door then leans there.
Every arrangement the two of them can produce is explored, and from each one
the player must be able to win by their own moves alone.

The nailer is the same kind of thing. While it lives, a door hanging in a
frame in its zone may or may not be nailed, so taking it down or swapping it
there is luck: it can happen, but no win may depend on it. The player, in
its zone, can kill it. (Which doors are nailed is not kept: that would
multiply the states by every subset of doors.)

So is a dash that is not sure: a quicker runner may get through with any
arrangement of doors, so from `at` the player may find themselves in `to`
with whatever they carry, but no win may depend on it.

So is a Stray door's draw. With empty hands (that is, perhaps holding a Stray
door: they are not counted, and a level may have any number) in a place with
a frame, the player may at any time find themselves in any place of the
pool, or at the far side of any door that hangs nowhere just then: with empty hands, or with a door that leant nearby, if the frame was
empty; with the door that hung there, and the frame empty, if it was not.
The printed solution uses no Stray door, and no win may depend on a draw.
"""
from collections import deque


SPANS = ("twins", "befores")     # a clocked door's span: 0 now and then, 1 then and before (the ten-year door)
DAYBREAK = "@"                   # the key that says the second hour has come (see `daybreak`): "@day"


def _dawn(p):
    """The key held once `daybreak`'s second hour has come, or None (no daybreak)."""
    db = p.get("daybreak")
    return DAYBREAK + db["hours"][1] if db else None


def _broke(p, keys, hung, cutat):
    """Whether daybreak's change comes now, before anything else: it is still the first hour, and every door of its
    `hung` hangs in its frame (the player's region is the caller's to check)."""
    db = p["daybreak"]
    return _dawn(p) not in keys and all(hung.get(f) is not None and _admits(p, c, hung[f], cutat)
                                        for f, c in db["hung"].items())


def _twins(p, span=0):
    """{frame id: its twin's id}, both ways (see `twins`; span 1: `befores`)."""
    t = p.get(SPANS[span], {})
    return {**t, **{b: a for a, b in t.items()}}


def _span(p, c):
    return p["doors"][c].get("span", 0)


def _home(p, c, f):
    """Where door c hung in frame f leads: its far side, at the frame's time
    (see `home_then`, `home_before`)."""
    d = p["doors"][c]
    if "home_after" in d and f in p.get("afters", {}).values():
        return d["home_after"]
    if "home_before" in d and (f in p.get("befores", {}).values() or f in p.get("before_frames", ())):
        return d["home_before"]
    then = f in p.get("twins", {}).values() or f in p.get("then_frames", ()) or f in p.get("befores", {})
    return d["home_then"] if "home_then" in d and then else d["home"]


def _now(p, f, span=0):
    """The id a clocked door hung in frame f is kept at: the now one (the
    then one for the ten-year door, span 1)."""
    t = p.get(SPANS[span], {})
    return f if f in t or not t else _twins(p, span).get(f, f)


def _plain(p, c):
    """A door with a far side of its own: no clock, no pair (and no Trio leaf)."""
    return not p["doors"][c].get("clock") and "pair" not in p["doors"][c] and "trio" not in p["doors"][c]


def _trio_target(p, c, where):
    """The leaf a hung Trio leaf c opens onto under the PUZZLE's trio_rule (it hangs in a frame), or None: shut."""
    n, i = p["doors"][c]["trio"]
    leaves = {d["trio"][1]: k for k, d in p["doors"].items() if d.get("trio", (None,))[0] == n}
    for step in ((1,) if p.get("trio_rule") == "ring" else (1, 2)):
        k = leaves.get((i - 1 + step) % 3 + 1)
        if k is not None and where[k][0] == "frame":
            return k
    return None


def _flips(p):
    """The Flips' keys, in order: the order of the state's last element."""
    return tuple(c for c in sorted(p["doors"]) if "flip" in p["doors"][c])


def _blanks(p):
    """The blank doors' keys, in order: the order of the state's last element."""
    return tuple(c for c in sorted(p["doors"]) if p["doors"][c].get("blank"))


def _cuttable(p, f):
    """Whether a blank may be cut at frame f: a plain frame, no way out's, no time's."""
    chain = p.get("home_chain", {})
    special = set(p.get("only", {})) | set(p.get("stays", {})) | {p.get("home_frame")} | set(chain.get("frames", ()))
    special |= {chain.get("secret", {}).get("frame")} | set(p.get("then_frames", ())) | set(p.get("before_frames", ()))
    for k in SPANS:
        special |= set(_twins(p, SPANS.index(k)))
    return f not in special


def _later(p, f):
    """The frames at f's spot at the later times, nearer now: a before frame's
    then and now twins, a then frame's now twin (see `old`)."""
    then = {b: a for a, b in p.get("befores", {}).items()}.get(f, f)
    now = {b: a for a, b in p.get("twins", {}).items()}
    out = ([then] if then != f else []) + ([now[then]] if then in now else [])
    afters = p.get("afters")
    if afters and (out[-1] if out else f) in afters:      # ... and its after frame, AFTER (four times: `afters`)
        out.append(afters[out[-1] if out else f])
    return out


def _hung(p, where):
    """{frame id: the door that fills it}: a clocked door fills two; with
    `old` a plain door also fills its frame at each later time."""
    hung = {}
    for c, loc in where.items():
        if loc[0] == "frame":
            hung[loc[1]] = c
            if p["doors"][c].get("clock"):
                hung[_twins(p, _span(p, c))[loc[1]]] = c
            elif p.get("old") and _plain(p, c):
                for g in _later(p, loc[1]):
                    hung.setdefault(g, c)
    return hung


def _holds(p, when, cs, hung, keys=()):
    """Whether a walk link's condition (its fifth element) holds."""
    names = sorted(p.get("causes", {}))
    for k, v in when.items():
        if k == "hour":                                # (daybreak) a way open at one hour only
            if (_dawn(p) in keys) != (p["daybreak"]["hours"].index(v) == 1):
                return False
        elif k == "hung":
            if hung.get(v[1]) != v[0]:
                return False
        elif k == "apart":
            if v != (not any(p["doors"][c].get("clock") and not _span(p, c) for c in hung.values())):
                return False
        elif k == "free":                              # (four times) that frame holds no door, an old self neither
            if hung.get(v) is not None:
                return False
        elif cs[names.index(k)] != v and not (isinstance(v, tuple) and cs[names.index(k)] in v):
            return False
    return True


def _moves(p, state, nailed=False):
    """Yields (cost, description, next state): what the player can be sure
    of doing. With `nailed`, instead, only what they can do if the nailer
    has not got there first."""
    here, carried, locs, keys, thief, nails, car, lur, cs, cut, *tail = state
    colours = sorted(p["doors"])
    where = dict(zip(colours, locs))
    nm = lambda c: p.get("names", {}).get(c, c)
    lures = p.get("lures", ())
    hung = _hung(p, where)
    blanks = _blanks(p)
    cutat = dict(zip(blanks, cut))                   # a blank door's far side (its cut frame), or None: uncut
    spent = set(cut) - {None}
    pats = p.get("patterns", {})
    flips = _flips(p)
    fl = tail[0] if tail else ()                     # (a level with a Flip: its last element; with none, no element)
    nxt = dict(zip(flips, fl))                       # a Flip's next side: 0 its first, 1 its second

    def turned(c):
        """The Flips' next sides once c is hung (a Flip turns at every hang; any other door: as they are)."""
        return tuple(1 - v if k == c else v for k, v in zip(flips, fl))

    def out(region=here, carry=carried, at=car, cuts=cut, flipped=fl, **change):
        w = dict(where)
        w.update({int(k[1:]): v for k, v in change.items()})
        return (region, carry, tuple(w[c] for c in colours), keys, thief, nails, at, lur, cs, cuts, *((flipped,) if flips else ()))

    def moved(n, i, to):
        """State n with lure i come along to `to` (and done there)."""
        lu, ls = lures[i], list(n[7])
        ks = n[3]
        if to == lu["to"]:
            ls[i] = None
            ks = tuple(sorted(set(ks) | {lu["key"]}))
        else:
            ls[i] = to
        return n[:3] + (ks,) + n[4:7] + (tuple(ls),) + n[8:]

    db = p.get("daybreak")
    if db and here in db["at"] and _broke(p, keys, hung, cutat):
        yield 0, db.get("say", f"the {db['hours'][1]} comes"), (
            here, carried, locs, tuple(sorted(keys + (_dawn(p),))), thief, nails, car, lur, cs, cut, *tail)
        return                                       # it comes by itself, before anything else
    for k, region in p.get("keys", {}).items():
        if region == here and k not in keys:
            yield 0, f"take key {k}", (here, carried, locs, tuple(sorted(keys + (k,))), thief, nails, car, lur, cs, cut, *tail)
            if k in p.get("auto", ()):
                return                               # it happens by itself, before anything else
    for a, b, *more in p["walk"]:
        need = tuple(more[0]) if more else ()            # "23": keys 2 and 3
        squeeze = len(more) > 1 and more[1]
        if squeeze and carried is not None:              # a squeeze: no door fits
            continue
        if a == here and all(k in keys for k in need) and (len(more) < 3 or _holds(p, more[2], cs, hung, keys)):
            yield 0, f"walk to {b}" + (f" (key {', '.join(need)})" if need else "") + (
                " (squeeze)" if squeeze else ""), out(region=b)
    if thief & 1 and here == p["thief"]["zone"]:
        loot = [c for c, loc in where.items() if loc == ("thief",)]
        w = dict(where)
        for c in loot:
            w[c] = ("lean", here)
        again = p["thief"].get("respawn")              # another comes: killing it only drops what it carries
        if loot or not again:
            yield 0, "kill the thief" + (f" (it drops {nm(loot[0])})" if loot else ""), (
                here, carried, tuple(w[c] for c in colours), keys, 1 if again else 0, nails, car, lur, cs, cut, *tail)
    t = p.get("thief")
    if t and t.get("into") is not None and thief & 1 and (here == t["zone"] or here in t.get("sees", ())):
        if not any(loc == ("frame", t["into"]) for loc in where.values()):
            for c, loc in where.items():
                if c in t.get("takes", (c,)) and (loc == ("lean", t["zone"]) or (
                        loc[0] == "frame" and loc[1] != t["into"] and p["frames"][loc[1]] == t["zone"])):
                    yield 0, f"let the thief carry {nm(c)} to {t['into']}", out(**{f"d{c}": ("frame", t["into"])})
    for i, lu in enumerate(lures):
        if "home" in lu:                             # a monster with a place: killed, another is at home
            if lur[i] is not None and lur[i] != lu["home"]:
                ls = list(lur)
                ls[i] = lu["home"]
                yield 0, f"kill the {lu.get('name', 'monster')} (another comes to {lu['home']})", (
                    here, carried, locs, keys, thief, nails, car, tuple(ls), cs, cut, *tail)
        elif (here == lu["at"] and lu["key"] not in keys and all(k in keys for k in lu.get("needs", ""))
                and where[lu["door"]] == ("frame", lu["frame"]) and not p["doors"][lu["door"]].get("hatch")):
            yield 0, f"through {nm(lu['door'])} to {lu['to']}, followed (key {lu['key']})", (
                lu["to"], carried, locs, tuple(sorted(keys + (lu["key"],))), thief, nails, car, lur, cs, cut, *tail)
    if nails and here in _zone(p["nailer"], keys):
        yield 0, "kill the nailer", (here, carried, locs, keys, thief, 0, car, lur, cs, cut, *tail)
    for k, sg in p.get("sights", {}).items():
        if k in keys:
            continue
        if "through" in sg:
            loc = where[sg["through"]]
            ok = loc[0] == "frame" and p["frames"][loc[1]] == here
        else:
            ok = here == sg["at"] and any(all(all(cutat.get(b) in gs for b, gs in fs.items()) if c == "cut"
                                              else where[c][0] == "frame" and where[c][1] in fs for c, fs in alt.items())
                                          for alt in sg["lines"])
        if ok:
            yield 0, sg.get("say", f"set off {k}"), (here, carried, locs, tuple(sorted(keys + (k,))), thief, nails, car, lur, cs, cut, *tail)
    for i, name in enumerate(sorted(p.get("causes", {}))):
        cz = p["causes"][name]
        how = None if here in cz.get("at", ()) else next(
            (f for f, r in cz.get("via", {}).items() if r == here and p["doors"].get(hung.get(f), {}).get("clock")
             and cz.get("door", hung.get(f)) == hung.get(f)), False)
        if how is not False:
            for st in cz["states"]:
                if st != cs[i]:
                    yield 0, f"set the {name} to {st}" + (f" (shot through {nm(hung[how])} in {how})" if how else ""), (
                        here, carried, locs, keys, thief, nails, car, lur, cs[:i] + (st,) + cs[i + 1:], cut, *tail)
    lift = p.get("lift")
    if lift:
        stops = lift["floors"]
        if here == lift["car"]:
            yield 0, f"out of the lift to {stops[car]}", out(region=stops[car])
        elif here == stops[car]:
            yield 0, "into the lift", out(region=lift["car"])
        for n in lift["buttons"].get(here, ()):
            if n != car:
                yield 0, f"send the lift to {stops[n]}", out(at=n)
    runs = {f: c for f, c in hung.items() if not p["doors"][c].get("hatch") and "trio" not in p["doors"][c]
            and "flip" not in p["doors"][c]}
    # (no run through a hatch door, nor through a Trio leaf, nor through a Flip: not modelled)
    for dash in _dashes(p):
        if here == dash["at"] and _run(dash, runs, {c: f for c, f in cutat.items() if f is not None}) <= dash["limit"]:
            yield 0, f"pull the lever and run to {dash['to']}", out(region=dash["to"])
    for f, c in hung.items():
        twin = p["doors"][c].get("pair")
        oneway = False
        if p["doors"][c].get("clock"):               # the clocked door: this frame to itself at the other time
            if where[c][1] != f:
                continue                             # (once, from the now id)
            ends = (p["frames"][f], p["frames"][_twins(p, _span(p, c))[f]])
        elif twin is not None:                         # a Pair: to the frame its twin hangs in, if it hangs
            if where[twin][0] != "frame" or twin < c:
                continue
            ends = (p["frames"][f], p["frames"][where[twin][1]])
        elif "trio" in p["doors"][c]:                  # a Trio leaf: one way, to the frame its target leaf hangs in
            t = _trio_target(p, c, where)
            if t is None:
                continue                             # shut
            ends, oneway = (p["frames"][f], p["frames"][where[t][1]]), True
        elif p["doors"][c].get("barred") or p["doors"][c].get("hatch"):
            continue                                 # a rail before its far side, or the hatch door: shots and
                                                     # sight, no walking
        elif c in cutat:
            ends = (p["frames"][f], p["frames"][cutat[c]])     # a cut blank: to the frame it was cut at
        elif where[c] != ("frame", f) and f in p.get("afters", {}).values() and not p.get("after_open"):
            continue                                 # an old self AFTER, shut (four times, without after_open)
        elif c in nxt:
            ends = (p["frames"][f], p["doors"][c]["flip"][1 - nxt[c]])     # a Flip: to the side it opened onto
        else:
            ends = (p["frames"][f], _home(p, c, f))
        for a, b in ((ends,) if oneway else (ends, ends[::-1])):
            if a == here and b != here:
                yield 0, f"through {nm(c)} to {b}", out(region=b)
                for i, lu in enumerate(lures):         # a lure here may come too
                    if "home" in lu and lur[i] == here:
                        yield 0, f"through {nm(c)} to {b}, the {lu.get('name', 'monster')} behind" + (
                            f" (key {lu['key']})" if b == lu["to"] else ""), moved(out(region=b), i, b)
    for c, loc in where.items():
        if loc == ("lean", here) and carried is None:
            yield 1, f"pick up {nm(c)}", out(carry=c, **{f"d{c}": ("carried",)})
    for k, region in sorted(p.get("stands", {}).items()):
        if region != here:
            continue                                 # a door stand: put a door on it, take it off, or swap
        on = next((c for c, loc in where.items() if loc == ("stand", k)), None)
        if carried is None and on is not None:
            yield 1, f"take {nm(on)} off stand {k}", out(carry=on, **{f"d{on}": ("carried",)})
        elif carried is not None and on is None:
            yield 1, f"put {nm(carried)} on stand {k}", out(carry=None, **{f"d{carried}": ("stand", k)})
        elif carried is not None:
            yield 1, f"swap {nm(on)} for {nm(carried)} on stand {k}", out(
                carry=on, **{f"d{on}": ("carried",), f"d{carried}": ("stand", k)})
    for f, region in sorted(p.get("sites", {}).items()):
        if region == here and carried in cutat and cutat[carried] is None:     # a site frame: a STRAY door made
            w = dict(where)
            w[carried] = ("gone",)
            yield 1, f"hang {nm(carried)} in site {f}: a STRAY door, gone", out(carry=None, **{f"d{carried}": ("gone",)})
            places = _places(p, w, cutat, colours)
            if len(places) == 1:                     # one place to open onto: no draw
                yield 1, f"hang {nm(carried)} in site {f}: a STRAY door, through it to {places[0]}", out(
                    region=places[0], carry=None, **{f"d{carried}": ("gone",)})
    twins = _twins(p)
    clock = carried is not None and p["doors"][carried].get("clock")
    span = _span(p, carried) if clock else 0
    ctw = _twins(p, span) if span else twins       # the frames the carried clocked door joins
    for f, region in p["frames"].items():
        if region != here or f in spent:
            continue                                 # (a blank's far side: no frame any more)
        c = hung.get(f)
        if f in pats:                                # a fitter's pattern: a blank is cut here, nothing hangs
            if carried in cutat and cutat[carried] is None:
                yield 1, f"cut {nm(carried)} at {f}", out(cuts=tuple(f if b == carried else x for b, x in cutat.items()))
            continue
        if carried in cutat and cutat[carried] is None:
            if c is None and _cuttable(p, f):        # an uncut blank: cut here, or nothing
                yield 1, f"cut {nm(carried)} at {f}", out(cuts=tuple(f if b == carried else x for b, x in cutat.items()))
            continue
        if c is not None and p.get("old") and _plain(p, c) and where[c] != ("frame", f):
            continue                                 # an old door: rusted to its frame
        if (carried is not None and p.get("old") and _plain(p, carried)
                and any(hung.get(g) not in (None, c) for g in _later(p, f))):
            continue                                 # a later time has a door in this frame
        if c is not None and p.get("stays", {}).get(f) == c:
            continue                                 # a door that never comes down (MAP03's old one). (A way out
                                                     # built, plain or secret, is not that since 2026-12-02: its
                                                     # door comes down again, or is swapped out, as any)
        only = p.get("only", {})
        takes = only.get(f, only.get(twins.get(f), carried))
        sec = p.get("home_chain", {}).get("secret", {})
        if carried is not None and f == sec.get("frame") and carried == sec.get("door"):
            continue                                 # a longer chain's third door, in its own room: it would open onto itself
        if carried is not None and not _admits(p, takes, carried, cutat):
            continue                                 # a frame that takes one door only, or two
        to = f
        if clock:
            mine = (c,) if c is not None and p.get("old") and _plain(p, c) and where[c] == ("frame", f) else ()
            if f not in ctw or hung.get(ctw[f]) not in (None,) + mine:
                continue                             # it fills the twin as well: that must be free (but for the
                                                     # old self of the door swapped out, with `old`: it comes down)
            more = only.get(ctw[f], only.get(f, carried))
            if carried not in (more if isinstance(more, tuple) else (more,)):
                continue
            to = _now(p, f, span)
        if c is None and carried is not None:
            yield 1, f"hang {nm(carried)} in {f}", out(carry=None, flipped=turned(carried), **{f"d{carried}": ("frame", to)})
        elif c is not None and bool(nails and region in _zone(p["nailer"], keys)) != nailed:
            continue                                 # it may be nailed: see _luck
        elif c is not None and carried is None:
            yield 1, f"unhinge {nm(c)} from {f}", out(carry=c, **{f"d{c}": ("carried",)})
        elif c is not None:
            yield 1, f"swap {nm(c)} for {nm(carried)} in {f}", out(
                carry=c, flipped=turned(carried), **{f"d{c}": ("carried",), f"d{carried}": ("frame", to)})


def _admits(p, takes, carried, cutat):
    """Whether a frame whose `only` is `takes` (a door, or a tuple of them) takes the door carried: by its key, or a
    blank cut at a fitter's pattern by that pattern's colour ("plain" for a pattern of colour None)."""
    takes = takes if isinstance(takes, tuple) else (takes,)
    if carried in takes:
        return True
    pats = p.get("patterns", {})
    at = cutat.get(carried)
    return at in pats and ("plain" if pats[at] is None else pats[at]) in takes


DOOR_STEP = 64      # what stepping through a hung door adds to a run


def _dashes(p):
    """The level's timed ways: `dash` is one, or a list of them (MAP08 since the blank door: the fitting shop's grille
    and the dock's shutter, each with its own lever, legs and limit)."""
    d = p.get("dash") or ()
    return (d,) if isinstance(d, dict) else tuple(d)


def _run(dash, hung, far=None):
    """The shortest run from the lever to the shutter, in map units, by the
    legs of `dash` and the doors that hang (`hung`: {frame id: colour}).
    `far`: {colour: its far side's leg end} where that is not 200 + colour
    (a cut blank door: the frame it was cut at)."""
    far = far or {}
    best, todo = {"lever": 0}, ["lever"]
    while todo:
        a = todo.pop()
        steps = [(y, d) for (x, y), d in dash["legs"].items() if x == a]
        steps += [(far.get(c, 200 + c), DOOR_STEP) for f, c in hung.items() if f == a and c not in dash.get("pairs", {})]
        steps += [(f, DOOR_STEP) for f, c in hung.items() if far.get(c, 200 + c) == a and c not in dash.get("pairs", {})]
        twins = {c: f for f, c in hung.items()}      # a Pair, both leaves hung: frame to frame
        steps += [(twins[dash["pairs"][c]], DOOR_STEP) for f, c in hung.items()
                  if f == a and dash.get("pairs", {}).get(c) in twins]
        for b, d in steps:
            if best[a] + d < best.get(b, 1e9):
                best[b] = best[a] + d
                todo.append(b)
    return best.get("shutter", 1e9)


def _zone(who, keys):
    z = who["zone"]
    z = (z,) if isinstance(z, str) else tuple(z)
    return tuple(r if isinstance(r, str) else r[0] for r in z if isinstance(r, str) or r[1] in keys)


def _chain(p, s):
    """0, or the length of the loop of doors that runs through the night
    room: 2 (the way out) or 3 (the secret one). See home_chain."""
    chain = p.get("home_chain")
    if not chain:
        return 0
    if chain.get("level", s[6]) != s[6]:
        return 0                                     # the car is not level with the other brass frame
    where = dict(zip(sorted(p["doors"]), s[2]))
    brass = {("frame", f) for f in chain["frames"]}
    a, b = chain["doors"]
    if {where[a], where[b]} == brass:
        return 2
    more = chain.get("secret")
    if more and where[more["door"]] in brass:
        for x, y in ((a, b), (b, a)):
            if where[x] in brass and where[y] == ("frame", more["frame"]):
                return 3
    return 0


def _won(p, s):
    if s[0] == p["goal"]:
        return True
    if p.get("home_chain"):
        return _chain(p, s) > 0
    f = p.get("home_frame")
    if f is None:
        return False
    return any(loc == ("frame", f) and (c == p["home_door"] if "home_door" in p
                                        else "home" in p["doors"][c] and _home(p, c, f) == p["frames"][f])
               for c, loc in zip(sorted(p["doors"]), s[2]))


def _luck(p, state):
    """Yields the states that the nailer being slow, or the draw of a Stray
    door, can turn `state` into."""
    here, carried, locs, keys, thief, nails, car, lur, cs, cut, *tail = state
    if nails:
        for _, _, n in _moves(p, state, True):
            yield n
    for dash in _dashes(p):
        if here == dash["at"]:
            yield (dash["to"],) + state[1:]
    colours = sorted(p["doors"])
    where = dict(zip(colours, locs))
    cutat = dict(zip(_blanks(p), cut))
    if p.get("sites"):                               # the level's Stray doors are those made at its sites
        if carried in cutat and cutat[carried] is None and here in p["sites"].values():
            w = dict(where)
            w[carried] = ("gone",)
            places = _places(p, w, cutat, colours)
            for place in places if len(places) > 1 else ():     # (one place: the player's move, _moves)
                yield (place, None, tuple(w[k] for k in colours), keys, thief, nails, car, lur, cs, cut, *tail)
        return
    if carried is not None or not p.get("pool"):
        return
    hung = _hung(p, where)
    for f, region in p["frames"].items():
        if region != here or f in cutat.values() or region in p.get("no_stray", ()) or f in p.get("patterns", {}):
            continue                                 # (a blank's far side takes no Stray door either, nor a pattern)
        hands = [hung.get(f)]                       # what was swapped out, or nothing...
        if hands[0] is None:                         # ...or a door snatched up on the way
            hands += [c for c, loc in where.items() if loc == ("lean", here)]
        for c in hands:
            w = dict(where)
            if c is not None:
                w[c] = ("carried",)
            for place in _places(p, w, cutat, colours):
                yield (place, c, tuple(w[k] for k in colours), keys, thief, nails, car, lur, cs, cut, *tail)


def _places(p, w, cutat, colours):
    """Where a Stray door may open, the doors being at `w`: the level's stray
    places, and the far side of every door that hangs nowhere (but not the
    room of a longer chain's third door: ajarmap.way_longer); with pool_only
    the stray places alone. In order."""
    if p.get("pool_only"):
        return sorted(set(p["pool"]))
    shut = p.get("home_chain", {}).get("secret", {}).get("door")
    far = {p["doors"][k]["home"] for k in colours if w[k][0] != "frame" and k != shut and "home" in p["doors"][k]}
    far |= {p["frames"][g] for k, g in cutat.items() if g is not None and w[k][0] != "frame"}     # a cut blank's
    return sorted(set(p["pool"]) | far)


def _thief(p, state):
    """Yields the states the thief can turn `state` into."""
    here, carried, locs, keys, thief, nails, car, lur, cs, cut, *tail = state
    if not thief & 1:
        return
    t = p["thief"]
    colours = sorted(p["doors"])
    where = dict(zip(colours, locs))
    seen = here == t["zone"] or here in t.get("sees", ())

    def out(**change):
        w = dict(where)
        w.update({int(k[1:]): v for k, v in change.items()})
        return (here, carried, tuple(w[c] for c in colours), keys, thief, nails, car, lur, cs, cut, *tail)

    takes, into = t.get("takes"), t.get("into")
    loot = next((c for c, loc in where.items() if loc == ("thief",)), None)
    if loot is None and (seen or not t.get("watched")):
        for c, loc in where.items():
            if loc == ("lean", t["zone"]) and (takes is None or c in takes):
                yield out(**{f"d{c}": ("thief",)})
    hung = _hung(p, where)
    for f, region in p["frames"].items():
        c = hung.get(f)
        if into is not None:                           # a porter: it hangs in its own frame only, and never swaps
            if f == into and c is None and loot is not None:
                yield out(**{f"d{loot}": ("frame", f)})
            elif (f != into and region == t["zone"] and c is not None and seen and loot is None
                  and (takes is None or c in takes)):
                yield out(**{f"d{c}": ("thief",)})
            continue
        if region != t["zone"] or (c is not None and takes is not None and c not in takes):
            continue
        if c is None and loot is not None:
            yield out(**{f"d{loot}": ("frame", f)})
        elif c is not None and seen and loot is None:
            yield out(**{f"d{c}": ("thief",)})
        elif c is not None and seen:
            yield out(**{f"d{c}": ("thief",), f"d{loot}": ("frame", f)})


def _search(p, start, with_luck):
    dist, prev, back = {start: 0}, {}, {}
    queue = deque([start])
    while queue:                                   # 0-1 BFS
        s = queue.popleft()
        if _won(p, s) and (s[0] == p["goal"] or "home_door" not in p):
            continue                               # (with home_door the player may go on: see lost())
        for cost, what, n in _moves(p, s):
            back.setdefault(n, []).append(s)
            if n not in dist or dist[s] + cost < dist[n]:
                dist[n] = dist[s] + cost
                prev[n] = (s, what)
                (queue.append if cost else queue.appendleft)(n)
        if with_luck:
            for n in list(_thief(p, s)) + list(_luck(p, s)):
                if n not in dist:                  # not in `back`: not the player's doing
                    dist[n] = dist[s]
                    queue.appendleft(n)
    return dist, prev, back


def solve(p):
    """Returns (actions in the shortest solution, its steps, states seen, stuck states).
    The solution is the player's alone (the thief does nothing in it); the
    states are everything player and thief can bring about between them."""
    colours = sorted(p["doors"])
    trios = [c for c in colours if "trio" in p["doors"][c]]
    if trios:
        if any(p.get(k) for k in ("twins", "befores", "then_frames", "before_frames", "old", "lift", "thief", "nailer")):
            raise ValueError("the Trio is not modelled with times, an old door, a lift, a thief or a nailer")
        if any(p["doors"][c].get(k) or k in p["doors"][c] for c in trios for k in ("clock", "pair", "blank", "hatch", "home")):
            raise ValueError("a Trio's leaf is not a clocked door, a Pair's leaf, a blank or a hatch door, and has no home")
        if p.get("trio_rule") not in ("ring", "next"):
            raise ValueError("a Trio needs trio_rule, 'ring' or 'next'")
        for n in {p["doors"][c]["trio"][0] for c in trios}:
            if sorted(p["doors"][c]["trio"][1] for c in trios if p["doors"][c]["trio"][0] == n) != [1, 2, 3]:
                raise ValueError(f"the Trio {n} is not three leaves I, II and III")
    if any(d.get("clock") for d in p["doors"].values()):
        if any(p.get(k) for k in ("thief", "nailer", "dash", "pool")):
            raise ValueError("the clocked door is not modelled with a thief, a nailer, a dash or the Stray pool")
        spans = [d.get("span", 0) for d in p["doors"].values() if d.get("clock")]
        if len(spans) != len(set(spans)):
            raise ValueError("one clocked door for each span")
        for c in colours:
            if p["doors"][c].get("clock") and "frame" in p["doors"][c] and p["doors"][c]["frame"] not in _twins(p, _span(p, c)):
                raise ValueError("the clocked door hangs only in a frame with a twin")
    flips = _flips(p)
    if flips:
        if any(p.get(k) for k in ("twins", "befores", "then_frames", "before_frames", "old", "lift", "thief", "nailer", "pool")):
            raise ValueError("the Flip is not modelled with times, an old door, a lift, a thief, a nailer or the Stray pool")
        if any(p["doors"][c].get(k) or k in p["doors"][c] for c in flips for k in ("clock", "pair", "trio", "blank", "hatch", "home")):
            raise ValueError("a Flip is not a clocked door, a Pair's leaf, a Trio's, a blank or a hatch door, and has no home")
        if any("lean" not in p["doors"][c] or len(p["doors"][c]["flip"]) != 2 for c in flips):
            raise ValueError("a Flip has two sides, flip=(region_a, region_b), and starts leaning (lean=region)")
    hatches = [c for c in colours if p["doors"][c].get("hatch")]
    if hatches:
        if any(p.get(k) for k in ("twins", "befores", "then_frames", "before_frames", "old", "lift")):
            raise ValueError("the hatch door is not modelled with times, an old door or a lift")
        if any(p["doors"][c].get(k) or k in p["doors"][c] for c in hatches for k in ("clock", "pair", "blank")):
            raise ValueError("a hatch door is a colour door: not a clocked door, a Pair's leaf or a blank")
        if any("home" not in p["doors"][c] for c in hatches):
            raise ValueError("a hatch door has a home (its far side's region)")
    blanks = _blanks(p)
    if blanks:
        if any(p.get(k) for k in ("twins", "befores", "then_frames", "before_frames", "old", "lift", "thief", "nailer")):
            raise ValueError("the blank door is not modelled with times, an old door, a lift, a thief or a nailer")
        if any("lean" not in p["doors"][c] for c in blanks):
            raise ValueError("a blank door starts leaning (lean=region), uncut")
    if p.get("stands") and (any(p.get(k) for k in ("thief", "nailer", "lift", "twins", "befores", "then_frames", "before_frames", "old"))
                            or any(d.get("clock") for d in p["doors"].values())):
        raise ValueError("a door stand is not modelled with a thief, a nailer, a lift, times or the clocked door")
    pats = p.get("patterns", {})
    if pats:
        if not blanks:
            raise ValueError("a pattern is for blank doors: the level has none")
        if any(f not in p["frames"] for f in pats):
            raise ValueError("a pattern's id is listed in `frames` with its region")
        chain = p.get("home_chain", {})
        if set(pats) & (set(p.get("only", {})) | set(p.get("stays", {})) | {p.get("home_frame")} | set(chain.get("frames", ()))):
            raise ValueError("a pattern is no frame: not in `only` or `stays`, not a way out's")
    if p.get("sites"):
        if not blanks or not p.get("pool"):
            raise ValueError("a site frame is for blank doors, and opens onto the level's pool: the level has none")
        if set(p["sites"]) & set(p["frames"]):
            raise ValueError("a site frame is no frame: not listed in `frames`")
    db = p.get("daybreak")
    hours = [link[4]["hour"] for link in p["walk"] if len(link) > 4 and link[4] and "hour" in link[4]]
    if hours and not db:
        raise ValueError("a walk link with an \"hour\" needs `daybreak`, the level's two hours")
    if db:
        if any(p.get(k) for k in ("thief", "nailer", "dash", "pool", "sites")):
            raise ValueError("daybreak is not modelled with a thief, a nailer, a dash, the Stray pool or site frames")
        if (any(p.get(k) for k in ("twins", "befores", "then_frames", "before_frames", "afters", "old"))
                or any(d.get("clock") for d in p["doors"].values())):
            raise ValueError("daybreak is not modelled with times (twins, befores and the like, `old`, the clocked door)")
        if len(db["hours"]) != 2 or db["hours"][0] == db["hours"][1]:
            raise ValueError("daybreak has two hours, hours=(first, second)")
        if any(h not in db["hours"] for h in hours):
            raise ValueError(f"a walk link's \"hour\" is one of daybreak's hours {db['hours']}")
        if not db.get("at") or not db.get("hung") or any(f not in p["frames"] for f in db["hung"]):
            raise ValueError("daybreak needs `at` (regions) and `hung` ({frame id: colour}, each frame in `frames`)")
        mine = set(p.get("keys", {})) | set(p.get("sights", {})) | {lu["key"] for lu in p.get("lures", ())}
        if any(str(k).startswith(DAYBREAK) for k in mine) or "hour" in p.get("causes", {}):
            raise ValueError(f"with daybreak no key begins with {DAYBREAK!r} and no cause is named \"hour\"")
    start =(p["start"], None, tuple(
        ("frame", _now(p, d["frame"], d.get("span", 0)) if d.get("clock") else d["frame"]) if "frame" in d
        else ("thief",) if d.get("thief") else ("lean", d["lean"])
        for d in (p["doors"][c] for c in colours)), (), 1 if p.get("thief") else 0,
        0, p.get("lift", {}).get("at", 0), tuple(lu.get("home") for lu in p.get("lures", ())),
        tuple(p["causes"][n]["start"] for n in sorted(p.get("causes", {}))), tuple(None for _ in blanks),
        *((tuple(0 for _ in flips),) if flips else ()))
    # the solution: the thief and the nailer do nothing in it, and no Stray door is used
    dist, prev, back = _search(p, start, False)
    wins = [s for s in dist if _won(p, s)]
    solve.plain = dist, prev                       # for secret()
    if not wins:
        return None, [], len(dist), []
    best = min(wins, key=dist.get)
    actions = dist[best]
    steps, s = [], best
    while s in prev:
        s, what = prev[s]
        steps.append(what)
    steps.reverse()
    if p.get("thief") or p.get("nailer") or p.get("pool") or p.get("dash") or p.get("sites"):
        dist, prev, back = _search(p, start[:5] + (1 if p.get("nailer") else 0,) + start[6:], True)
        wins = [s for s in dist if _won(p, s)]
    alive, todo = set(wins), list(wins)
    while todo:
        for s in back.get(todo.pop(), ()):
            if s not in alive:
                alive.add(s)
                todo.append(s)
    stuck = [s for s in dist if s not in alive]
    solve.back, solve.dist = back, dist            # for lost()
    return actions, steps, len(dist), stuck


def secret(p):
    """After solve(p): (actions, steps) of the shortest way to the secret way
    out of a `home_chain` that has one, by the player's moves alone; or
    (None, [])."""
    dist, prev = solve.plain
    ends = [s for s in dist if _chain(p, s) == 3]
    if not ends:
        return None, []
    s = min(ends, key=dist.get)
    actions, steps = dist[s], []
    while s in prev:
        s, what = prev[s]
        steps.append(what)
    return actions, steps[::-1]


def lost(p):
    """After solve(p): the places and keys that can be lost for good, as
    [(what, a state it cannot be reached from)]. A level where this is empty
    stays fully reachable whatever the player (and the thief) does, for
    those who want every kill, item and secret. With `home_door` a way out
    that has been built is not the end: the player may still go anywhere
    they can from there (taking that door down again, since 2026-12-02,
    as any hung door), so having had to build it to get out of somewhere
    loses nothing."""
    back, dist = solve.back, solve.dist
    live = [s for s in dist if not _won(p, s)]
    regions = {p["start"]} | {r for link in p["walk"] for r in link[:2]} | set(p["frames"].values())
    regions |= set(p.get("pool", ())) | set(p.get("stands", {}).values()) | set(p.get("sites", {}).values())
    for cz in p.get("causes", {}).values():
        regions |= set(cz.get("at", ())) | set(cz.get("via", {}).values())
    for d in p["doors"].values():
        regions |= ({d["home"]} if "home" in d else set()) | ({d["lean"]} if "lean" in d else set())
        regions |= {d["home_then"]} if "home_then" in d else set()
        regions |= {d["home_before"]} if "home_before" in d else set()
        regions |= set(d.get("flip", ()))
    if p.get("thief"):
        regions.add(p["thief"]["zone"])
    tests = [(r, lambda s, r=r: s[0] == r) for r in sorted(regions - {p["goal"]})]
    tests += [(f"key {k}", lambda s, k=k: k in s[3]) for k in sorted(set(p.get("keys", {})) | set(p.get("sights", {})))]
    if p.get("home_chain", {}).get("secret"):
        tests.append(("the secret way out", lambda s: _chain(p, s) == 3))
    db = p.get("daybreak")
    if db:                                         # (daybreak) each state: the second hour, and the night's work done
        day = {s: _dawn(p) in s[3] for s in dist}
        done = {s: day[s] or _broke(p, s[3], _hung(p, dict(zip(sorted(p["doors"]), s[2]))),
                                    dict(zip(_blanks(p), s[9]))) for s in dist}
    out = []
    for what, there in tests:
        ok = {s for s in dist if there(s)}
        # (daybreak) a place had by day may be lost from any state; one had at night only, only from a state where
        # the night's work is not done yet (a place had nowhere: from any)
        night = db and ok and not any(day[s] for s in ok)
        todo = list(ok)
        while todo:
            for s in back.get(todo.pop(), ()):
                if s not in ok:
                    ok.add(s)
                    todo.append(s)
        bad = [s for s in live if s not in ok and not (night and done[s])]
        if bad:
            out.append((what, bad[0]))
    return out
