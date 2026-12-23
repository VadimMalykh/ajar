"""Then and now: a place built twice (PLAN.md, "The then and now lab";
src/zscript/then.zs; the lab is tools/map_then.py).

Every room exists twice, NOW and THEN (forty years earlier): the same plan,
THEN shifted by a fixed offset (`Times(off=)`), so "the same spot at the
other time" is a point plus or minus the offset. NOW wears MAP11's look 3
(Post Box: flaking, dim), THEN look 2 (Thaw: white, bright).

    t = Times(m)                         # puts the AjarThen thing that names the offset
    t.room((x1, y1, x2, y2), wall=LA, ftex=FA, ctex=KA, then=dict(light=230))
    t.both(lambda c: c.room(...) if c.now else ...)   # any description, run once per copy
    t.frame(a, b, out, 101)             # frame 101 NOW, 101 + THEN_ID THEN: twins

A Copy (t.now, t.then) puts things in its own time: points are given in NOW's
coordinates and shifted; a texture given as a Part (LA, FA, ... below, or
Part("XX")) is MAP11's texture of that part in the copy's look; light is the
copy's unless given. Per-copy differences: `now=` and `then=` (dicts that
override the common properties, or False: not in that copy), or `only=NOW`.

The clocked door (colour CLOCKED): clocked() puts the door and its other leaf
(the shadow, never seen leaning: it hangs in the twin frame whenever the door
hangs). Long causes: cause() is a fixture THEN with 2 or 3 settings, worked
by lever() (live THEN, dead NOW) and target(); the NOW sectors it moves carry
their heights per setting (heights()); the THEN pieces that show it are
beam() and belt_run(). A frame with no twin (frame(only=)) does not take the
clocked door.

A colour door joins places, never times (2026-11-26): far() builds its far
side at both times (line id far_id NOW, + THEN_ID THEN), and the door opens
on the copy at the time of the frame it hangs in.

Three times (the three times lab, tools/map_before.py; PLAN.md, "The three
times lab"): Times(before=True) builds a third copy, BEFORE, ten years before
THEN, at NOW + 2 x the offset, in MAP11's look 1 (bright). A frame n NOW is
n + THEN_ID THEN and n + 2 x THEN_ID BEFORE; a colour door's far side the
same. `before=` beside `now=` and `then=`; `only=` one time or several
(only=(THEN, BEFORE)). The ten-year door (colour TENYEAR, ten_year()) joins a
frame THEN to its twin BEFORE as the clocked door joins NOW and THEN. A cause
BEFORE (cause(when=BEFORE), its lever() and target() BEFORE too) moves every
sector with its tag, THEN and NOW (and BEFORE: what shows it). check_ids()
says whether a map's frames and far sides keep clear of each other and of the
ids the engine reserves.

A door left hanging (the old door lab, the same map; PLAN.md, "The old door
lab"): Times(old=True) switches on the rule that a colour door hung at an
earlier time is an old door in the same frame at every later time (then.zs).
frame_cause() is a long cause whose setting follows what hangs in a frame.

The leak (the leak lab, tools/map_leak.py; PLAN.md, "The leak lab";
src/zscript/leak.zs): NOW cut into regions (region(), and leak() in each
sector's raw=), a region Doom's while fire doors (fire_door()) and colour doors
left hanging THEN join it to a source. Its look taken is look() (Post Box
names to the IWAD's), its tenants and items the things with tid DOOMS, and
limbo() is where a tenant waits while its region is untaken.

After (the after lab, tools/map_after.py; PLAN.md, "The after lab"):
Times(after=True) builds a copy LATER than NOW, AFTER, at NOW minus the
offset (args[4] 1 of the AjarThen thing: a point more than half the offset
before NOW is AFTER; then.zs T_AFTER, 3). A frame n NOW is n + 3 x THEN_ID
AFTER (n + 60), a colour door's far side the same (Copy.fid, far_line: the
time's number times THEN_ID, as BEFORE's). `after=` beside `now=` and
`then=`; only=AFTER. AFTER has no leak: its sectors carry no region. A
fire door (fire_door) has a leaf AFTER too, built as NOW's (user_fire, the
cause's tid: leak.zs moves it as it moves NOW's, a Doom door while shut
THEN, standing open while open THEN; it joins no regions). A sector AFTER
with a cause's tag and heights() is put at its setting at once (then.zs).
The clocked door does not reach AFTER. A map may have AFTER without
BEFORE; with neither, everything here is as before.

One time on the automap (PLAN.md, "One time on the automap"; then.zs,
AjarThenHandler.ShowTime): the copies would lie side by side on the map, so at
run time the automap draws only the time the player stands in (the lines and
sectors of every other time are flagged not drawn, flipped as the player
crosses). Nothing here does it and nothing is asked of a generator: a line or
sector a map hides itself stays hidden, and one whose ends lie at two times is
left alone (keep a line within one copy).
"""
import ajarmap
from udmf import rect

CLOCKED = 10        # the clocked door's colour (AjarDoor.CLOCKED)
TENYEAR = 11        # the ten-year door's (AjarDoor.TENYEAR): THEN to BEFORE
SHADOW = 3          # AjarDoor args[3] of its other leaf
NOW, THEN, BEFORE, AFTER = 0, 1, 2, 3       # (AFTER: then.zs T_AFTER; it lies at NOW minus the offset, SHIFT)
SIDE = 4            # a side copy, THEN two days on (the quarter lab, Times(side=True); then.zs T_SIDE): where BEFORE lies
SHIFT = {NOW: 0, THEN: 1, BEFORE: 2, AFTER: -1, SIDE: 2}     # each time's place: NOW + SHIFT x the offset
ID_STEP = {NOW: 0, THEN: 1, BEFORE: 2, AFTER: 3, SIDE: 2}    # a copy's frame and far side ids: NOW's + ID_STEP x THEN_ID
LOOK = {NOW: 3, THEN: 2, BEFORE: 1, AFTER: 3, SIDE: 2}       # MAP11's looks: 3 Post Box, 2 Thaw, 1 (the third time's, bright); AFTER: NOW's (a map dresses it Doom's)
LIGHT = {NOW: 120, THEN: 216, BEFORE: 240, AFTER: 96, SIDE: 216}
THEN_ID = 20        # a THEN frame's line id: its NOW twin's + THEN_ID
OFF = (0, 4096)     # THEN is NOW shifted by this
THEN_T, CAUSE_T, TARGET_T, EMITTER_T, BELT_T, MUSIC_T = 20180, 20181, 20182, 20183, 20184, 20185
FRAME_CAUSE_T = 20208       # AjarThenFrameCause (then.zs): a long cause that follows a frame (the old door lab)
HIDDEN = 1000       # a thing with tid HIDDEN + a cause's tid is there only in its setting 0 (in a pit the heap covers)
LEVER = {NOW: "AJTHD3", THEN: "AJTHL2"}     # a cause's lever: dead NOW, live THEN (tools/gfx_then.py)
LIVE = {NOW: "AJTHL3", THEN: "AJTHL2", BEFORE: "AJTHL1"}     # a lever that works at every time (a gate's)
DEAD = {NOW: "AJTHD3", THEN: "AJTHD2"}      # where a cause's lever was, at a later time (tools/gfx_before.py)
SEIZED = ("AJ34RU", "AJ34RUN")              # a cause's lever NOW seized with rust, up and down (tools/gfx_borrowed.py)
SEIZED_T = 20264                            # AjarThenSeized (then.zs)


class Part(str):
    """A texture named by its part in MAP11's looks (gfx_institute): each copy
    puts its own look's."""


LB, CO, LA, AR = Part("LB"), Part("CO"), Part("LA"), Part("AR")     # walls
FL, FC, FA, FR = Part("FL"), Part("FC"), Part("FA"), Part("FR")     # floors
KL, KC, KA = Part("KL"), Part("KC"), Part("KA")                     # ceilings


def heights(floors=None, ceils=None, hold=False, raised=None):
    """UDMF fields (a sector's raw=) for a NOW sector moved by a cause: its
    floor and/or ceiling in each setting (0, 1, 2). `hold`: its ceiling does
    not come down while anything stands in it, and the cause's openings wait
    for it (a hole). `raised`: the flat its floor shows while it stands
    higher than in setting 0 (a crate's lid on a heap that was never there)."""
    raw = {"user_raised": raised} if raised else {}
    if floors is not None:
        raw["user_floors"] = 1
        raw.update((f"user_f{i}", v) for i, v in enumerate(floors))
    if ceils is not None:
        raw["user_ceils"] = 1
        raw.update((f"user_c{i}", v) for i, v in enumerate(ceils))
    if hold:
        raw["user_hold"] = 1
    return raw


class Copy:
    def __init__(self, times, when):
        self.m, self.times, self.when = times.m, times, when
        self.now, self.then, self.before, self.after = when == NOW, when == THEN, when == BEFORE, when == AFTER
        self.side = when == SIDE
        self.dx, self.dy = times.off[0] * SHIFT[when], times.off[1] * SHIFT[when]
        self.look, self.light = LOOK[when], times.light[when]

    def P(self, p):
        return (p[0] + self.dx, p[1] + self.dy)

    def tex(self, v):
        return f"AJI{v}{self.look}" if isinstance(v, Part) else v

    def _dress(self, k, keys=("wall", "ftex", "ctex", "side", "mid", "upper", "lower")):
        return {key: self.tex(v) if key in keys else v for key, v in k.items()}

    def sector(self, poly, **k):
        k.setdefault("light", self.light)
        return self.m.sector([self.P(p) for p in poly], **self._dress(k))

    def room(self, box, **k):
        return self.sector(rect(*box), **k)

    def line(self, a, b, **k):
        self.m.line(self.P(a), self.P(b), **self._dress(k))

    def cut(self, *pts):
        self.m.cut(*(self.P(p) for p in pts))

    def thing(self, x, y, type, **k):
        x, y = self.P((x, y))
        self.m.thing(x, y, type, **k)

    def fid(self, n):
        """A frame's line id in this copy (AFTER: n + 3 x THEN_ID; SIDE: n + 2 x THEN_ID)."""
        return n + THEN_ID * ID_STEP[self.when]

    def frame(self, a, b, out, n, floor=0, twin=True, target=None, **k):
        """Frame n (n + THEN_ID THEN, n + 2 x THEN_ID BEFORE); its portal is
        emptied at load, so any line id does as the dummy target: its twin's
        (`target`: another, for a frame that has no copy at that time). `twin`
        False: a frame in this copy alone, line id n whichever copy."""
        fid = self.fid(n) if twin else n
        self.times.used(fid, f"frame {n}")
        ajarmap.recess(self.m, self.P(a), self.P(b), out, floor, fid,
                       (target or (n if self.then else n + THEN_ID)) if twin else n, **k)

    def far(self, a, b, out, colour, floor=0, target=None, **k):
        """A plain door's far side, in this copy only (`target`: any frame's
        line id), line id far_id(colour) whichever copy. Against the rule
        since 2026-11-26 (PLAN.md, "Colour doors join places, never times"):
        a far side is built at both times, Times.far. No map uses it since
        MAP21 followed (2026-11-26)."""
        ajarmap.recess(self.m, self.P(a), self.P(b), out, floor, ajarmap.far_id(colour), target,
                       far_colour=colour, **k)

    def opening(self, a, b, out, floor=0, **k):
        ajarmap.opening(self.m, self.P(a), self.P(b), out, floor, **k)

    def far_line(self, colour):
        """The line id of a colour's far side in this copy (Times.far):
        far_id(colour) NOW, + THEN_ID THEN, + 2 x THEN_ID BEFORE (then.zs,
        AjarHandler.FarAt)."""
        return ajarmap.far_id(colour) + THEN_ID * ID_STEP[self.when]


class Times:
    def __init__(self, m, off=OFF, at=(0, 0), light=None, before=False, old=False, after=False, side=False,
                 after_open=False):
        """`at`: a point of NOW (the AjarThen thing): a point is THEN if it
        lies more than half the offset from it, along the offset. `before`:
        a third copy, BEFORE, at twice the offset (args[2] of the AjarThen
        thing 3: a point past one and a half offsets is BEFORE). `old`: a
        colour door left hanging is an old door at every later time (args[3]
        1). `after`: a copy AFTER, at NOW minus the offset (args[4] 1). `side`
        (the quarter lab): a copy SIDE, THEN two days on, at twice the offset
        where BEFORE would lie (args[2] 4; not with `before`); its ids are
        NOW's + 2 x THEN_ID (ID_STEP). `after_open` (the four-times lab ROUND, tools/map_round.py; with `old` and
        `after`): an old self AFTER stands open onto its door's far side AFTER, as the old selves THEN and NOW do,
        instead of shut (args[4] 2; then.zs AjarThen.AfterOpen)."""
        assert not (before and side), "SIDE lies where BEFORE would"
        assert not after_open or (old and after), "old selves AFTER stand open: Times(old=True, after=True)"
        self.m, self.off = m, off
        self.light = dict(LIGHT, **(light or {}))
        self.now, self.then = Copy(self, NOW), Copy(self, THEN)
        self.before = Copy(self, BEFORE) if before else None
        self.after = Copy(self, AFTER) if after else None
        self.side = Copy(self, SIDE) if side else None
        self.copies = (self.now, self.then) + ((self.before,) if before else ()) + ((self.after,) if after else ()) \
            + ((self.side,) if side else ())
        self.by = {c.when: c for c in self.copies}
        self.ids = {}                   # the frames' and far sides' line ids: what each is (check_ids)
        args = off + ((3,) if before else (4,) if side else ())
        if old:
            args = off + (3 if before else 4 if side else 0, 1)
        if after:
            args = off + (3 if before else 4 if side else 0, 1 if old else 0, 2 if after_open else 1)
        m.thing(at[0], at[1], THEN_T, args=args)

    def used(self, line_id, what):
        """A frame's or far side's line id, kept for check_ids(); one used twice stops the build."""
        assert line_id not in self.ids, f"line id {line_id}: {self.ids[line_id]} and {what}"
        self.ids[line_id] = what

    def _each(self, now, then, before=None, only=None, after=None, side=None):
        """The copies a description is built in, each with its own differences:
        `only` one time (NOW, THEN, BEFORE, AFTER, SIDE) or several, and a copy's dict False
        leaves it out too."""
        for c in self.copies:
            extra = (now, then, before, after, side)[c.when]
            if extra is not False and (only is None or c.when in (only if isinstance(only, tuple) else (only,))):
                yield c, extra or {}

    def both(self, build):
        """Runs build(copy) for NOW, then for THEN (and BEFORE, then AFTER, if there are)."""
        for c in self.copies:
            build(c)

    def sector(self, poly, *, now=None, then=None, before=None, only=None, after=None, side=None, **k):
        return [c.sector(poly, **dict(k, **extra)) for c, extra in self._each(now, then, before, only, after, side)]

    def room(self, box, *, now=None, then=None, before=None, only=None, after=None, side=None, **k):
        return self.sector(rect(*box), now=now, then=then, before=before, only=only, after=after, side=side, **k)

    def line(self, a, b, *, now=None, then=None, before=None, only=None, after=None, side=None, **k):
        for c, extra in self._each(now, then, before, only, after, side):
            c.line(a, b, **dict(k, **extra))

    def cut(self, *pts, only=None):
        for c, _ in self._each(None, None, None, only):
            c.cut(*pts)

    def frame(self, a, b, out, n, floor=0, *, only=None, now=None, then=None, before=None, after=None, side=None, **k):
        """A twinned frame: n NOW, n + THEN_ID THEN (and n + 2 x THEN_ID
        BEFORE). With `only` one time (NOW, THEN or BEFORE) a frame in that
        copy alone, line id n, with no twin: it does not take the clocked
        door. With `only` several times, a frame at each of those, twinned."""
        alone = only is not None and not isinstance(only, tuple)
        made = [c.when for c, _ in self._each(now, then, before, only, after, side)]
        for c, extra in self._each(now, then, before, only, after, side):
            other = [w for w in made if w != c.when]          # the dummy target: THEN's copy, or NOW's for THEN
            target = None if alone or not other else n + THEN_ID * ID_STEP[THEN if THEN in other else other[0]]
            c.frame(a, b, out, n, floor, twin=not alone, target=target, **dict(k, **extra))

    def opening(self, a, b, out, floor=0, *, only=None, **k):
        for c, _ in self._each(None, None, None, only):
            c.opening(a, b, out, floor, **k)

    def far(self, a, b, out, colour, floor=0, target=None, *, now=None, then=None, before=None, after=None, side=None,
            **k):
        """A colour door's far side at every time, the same spot (Vadim,
        2026-11-26: a colour door joins places, never times). Line id
        far_id(colour) NOW, + THEN_ID THEN, + 2 x THEN_ID BEFORE
        (Copy.far_line). Hung in a frame NOW the door opens on the copy NOW,
        hung in a frame THEN (a twin's or one with no twin) on the copy THEN,
        BEFORE on BEFORE's; the other copies stay shut. `target`: any portal
        line id as the dummy target (default: the copy THEN's, or NOW's for
        THEN). `now=`, `then=`, `before=`, `after=`: per-copy differences, as room(); AFTER: 260 + colour."""
        for c, extra in self._each(now, then, before, None, after, side):
            other = self.copies[0 if c.then else 1]
            self.used(c.far_line(colour), f"far side {colour}")
            ajarmap.recess(self.m, c.P(a), c.P(b), out, floor, c.far_line(colour),
                           target or other.far_line(colour), far_colour=colour, **dict(k, **extra))

    # --- the clocked door ------------------------------------------------------------------------
    def clocked(self, x, y, angle=0, *, frame=0, n=0, when=NOW):
        """The clocked door leaning at x, y (in the copy `when`), or hung in
        frame `frame` (that copy's line id); `n` numbers it if a map has
        more than one. Its shadow is the second AjarDoor, the same pair
        number (args[4] 100 + n)."""
        c = self.by[when]
        c.thing(x, y, ajarmap.DOOR_T, angle=angle, args=(0, CLOCKED, frame, 0, 100 + n))
        c.thing(x, y, ajarmap.DOOR_T, angle=angle, args=(0, CLOCKED, 0, SHADOW, 100 + n))

    def ten_year(self, x, y, angle=0, *, frame=0, n=1, when=THEN, aged=False):
        """The ten-year door, as clocked(): it joins a frame THEN to the same
        frame BEFORE (then.zs). Its pair number is 100 + n, n other than the
        clocked door's. `aged`: the same make eighty years on (MAP27's, AFTER),
        a look only: both leaves carry the UDMF field user_aged (AjarDoor.Aged:
        the sprite AJEY, the leaf AJDE11, the hand AJEYA0; gfx_clockdoor.leaf3_aged)."""
        c = self.by[when]
        look = dict(user_aged=1) if aged else {}
        c.thing(x, y, ajarmap.DOOR_T, angle=angle, args=(0, TENYEAR, frame, 0, 100 + n), **look)
        c.thing(x, y, ajarmap.DOOR_T, angle=angle, args=(0, TENYEAR, 0, SHADOW, 100 + n), **look)

    # --- long causes --------------------------------------------------------------------------------
    def cause(self, x, y, tid, settings=2, *, tag=0, basin=0, depth=0, start=0, when=THEN):
        """A fixture THEN at x, y (an invisible thing; its look is the
        caller's): `tid` is its number (its lever and targets name it),
        `settings` 2, 3 or 4 (MAP21's beam). In each setting n the NOW sectors tagged `tag`
        go to their heights() for n, and the basin `basin` (ajarwater)
        stands `depth` over its floor in setting 1 and over, dry in 0.
        Starts in `start`. `when` BEFORE: a fixture BEFORE, and the sectors
        with its tag THEN and NOW (and BEFORE) are those it moves."""
        self.by[when].thing(x, y, CAUSE_T, id=tid, args=(settings, tag, basin, depth, start))

    def lever(self, a, b, cause, *, foot=True, tex=None, when=THEN):
        """The fixture's lever on the 64-long wall piece a-b: THEN, USE
        steps its setting on (Thing_Activate); NOW the same lever is dead.
        `tex`: its own pictures, {NOW: dead, THEN: live} (MAP21's, with a
        name plate over them), instead of the plain ones. `when` BEFORE: live
        BEFORE, dead THEN and NOW (DEAD)."""
        if when == BEFORE:
            tex = tex or {**DEAD, BEFORE: LIVE[BEFORE]}
            self.cut(a, b)
            peg = dict(dontpegbottom=True) if foot else {}
            self.before.line(a, b, special=130, args=(cause,), playeruse=True, repeatspecial=True, mid=tex[BEFORE],
                             exact=True, **peg)
            for c in (self.then, self.now):
                c.line(a, b, mid=tex[c.when], exact=True, **peg)
            return
        tex = tex or LEVER
        self.cut(a, b)
        peg = dict(dontpegbottom=True) if foot else {}
        self.then.line(a, b, special=130, args=(cause,), playeruse=True, repeatspecial=True, mid=tex[THEN],
                       exact=True, **peg)
        self.now.line(a, b, mid=tex[NOW], exact=True, **peg)

    def seized(self, a, b, cause, tid, at, tex=None):
        """The cause's lever NOW on the wall piece a-b (where lever() put it), seized with rust (MAP34; then.zs,
        AjarThenSeized): drawn as the past left it, `tex` (setting 0, any other; default SEIZED) by the cause's
        setting, and USE at it says why it does not move. `tid` a thing id of its own, `at` a spot NOW for the
        thing that stands for it."""
        tex = tex or SEIZED
        self.now.line(a, b, special=130, args=(tid,), playeruse=True, repeatspecial=True, mid=tex[0], exact=True,
                      user_seized0=tex[0], user_seized1=tex[1])
        self.now.thing(at[0], at[1], SEIZED_T, id=tid, args=(cause,))

    def frame_cause(self, x, y, tid, frame, *, tag=0, basin=0, depth=0, gate=0, colour=0, when=NOW):
        """A long cause whose setting is what hangs in `frame` (a line id,
        at its own time): 0 while it is empty, 1 while a colour door (or an
        old one) hangs there; its sectors, basin and depth as cause(). With
        `gate` (a cause's tid) and `colour`: 0 while that cause stands in its
        setting 0, else 1 with the frame empty, 2 with that colour's door in
        it, 0 with any other (a belt's heap: then.zs, AjarThenFrameCause).
        The thing stands at x, y in the copy `when` (where makes no
        difference)."""
        self.by[when].thing(x, y, FRAME_CAUSE_T, id=tid, args=(frame, tag, basin, depth, gate * 16 + colour))

    def target(self, x, y, cause, setting=None, z=28, when=THEN):
        """Something to shoot THEN, at x, y (12 clear of its wall), `z` up:
        a shot of the player's (from either time, through a hung door too)
        sets the cause to `setting`, or steps it on (None). `when`: the
        cause's time, if not THEN."""
        self.by[when].thing(x, y, TARGET_T, height=z, args=(cause, 0 if setting is None else setting + 1))

    def beam(self, x, y, cause, angles):
        """THEN's emitter at x, y: in setting n (1, 2, 3) it shines along
        angles[n - 1] to the first wall."""
        self.then.thing(x, y, EMITTER_T, args=(cause,) + tuple(angles))

    def belt_run(self, x, y, cause, tag, speed):
        """THEN's belt `tag` (ajarmap.belt(scroll=False)) runs in setting 1
        at `speed` (x, y units a tic) and stands in 0."""
        self.then.thing(x, y, BELT_T, args=(cause, tag, 128 + speed[0], 128 + speed[1]))

    def hidden(self, x, y, type, cause, when=NOW):
        """An item at x, y that is there only in the cause's setting 0 (and
        once the floor under it is back): what lies in a pit a heap covers."""
        self.by[when].thing(x, y, type, id=HIDDEN + cause)

    def music(self, a, b, at, tid, *, when=NOW):
        """A lever on the wall piece a-b that turns the music by time off and
        on; `at` is a spot in the room for the thing that stands for it."""
        c = self.by[when]
        c.cut(a, b)
        c.line(a, b, special=130, args=(tid,), playeruse=True, repeatspecial=True, mid=LIVE[when], exact=True,
               dontpegbottom=True)
        c.thing(at[0], at[1], MUSIC_T, id=tid)

    # --- added for MAP21 (tools/map_longrun.py) ------------------------------------------------------
    def clock_frame(self, a, b, out, n, floor=0, *, when=(NOW, THEN), **k):
        """Frame n (n + THEN_ID THEN), which takes the clocked door only in
        the copies `when` (its trim says so, CLOCK_TRIM; then.zs refuses any
        other door there: "This frame takes only the clocked door.") and any
        door in the others. In a PUZZLE graph: only={n: the clocked door}, and
        for a twin that takes any door its own only={n + THEN_ID: every door}."""
        for c in self.copies:
            if c.after and AFTER not in when:      # (no copy AFTER: the clocked door does not reach it)
                continue
            extra = dict(only=CLOCK_ONLY, trim=CLOCK_TRIM) if c.when in when else {}
            c.frame(a, b, out, n, floor, **dict(k, **extra))

    # --- the machine's frame (MAP25, the after lab's MODE=12; PLAN.md, "MAP25: the machine is the way AFTER, in one step")
    def machine_frame(self, a, b, out, n, floor=0, *, now=False, when=THEN, **k):
        """A machine's frame: n + THEN_ID THEN takes the clocked door only (CLOCK_MACHINE), and the clocked door hung
        there has its other leaf AFTER, in the frame at the same spot (n + 3 x THEN_ID, CLOCK_ONLY: nothing else goes
        into it, and USE at the leaf does not take it down: then.zs, MachineRefuses). `now`: a frame NOW at the same
        spot too (line id n, no twin: it takes any door but the clocked one, which has no other time there). `when`
        SIDE: the machine's frame SIDE instead (the quarter lab: the 15th)."""
        assert self.after, "a machine's frame reaches AFTER: Times(after=True)"
        k = dict(dict(trim=CLOCK_TRIM), **k)
        self.by[when].frame(a, b, out, n, floor, target=self.after.fid(n), only=CLOCK_MACHINE, **k)
        self.after.frame(a, b, out, n, floor, target=self.by[when].fid(n), only=CLOCK_ONLY, **k)
        if now:
            self.now.frame(a, b, out, n, floor, twin=False, **{key: v for key, v in k.items() if key != "trim"})

    # --- the rig (the quarter lab, tools/map_quarter.py; PLAN.md, "The quarter lab") -----------------------------------
    def rig_frame(self, a, b, out, n, floor=0, *, trim=None, bare_trim=None, **k):
        """The rig's frame: n + 2 x THEN_ID SIDE takes the clocked door only (CLOCK_RIG), and the clocked door hung there
        has its other leaf THEN, two days back, in the frame at the same spot (n + THEN_ID, RIG_BARE: "not wired", it
        takes no door; the leaf in it comes down as any: then.zs, RigFrame, RigBare). `trim`, `bare_trim`: their
        surrounds (default the clock frame's)."""
        assert self.side, "the rig joins SIDE to THEN: Times(side=True)"
        self.side.frame(a, b, out, n, floor, target=self.then.fid(n), only=CLOCK_RIG, trim=trim or CLOCK_TRIM, **k)
        self.then.frame(a, b, out, n, floor, target=self.side.fid(n), only=RIG_BARE, trim=bare_trim or CLOCK_TRIM, **k)

    def locked(self, x, y, tid):
        """The thing that says "Locked for the night." for every line that
        does Thing_Activate(tid) (then's doors: locked_door())."""
        self.then.thing(x, y, LOCKED_T, id=tid)


    # --- the leak (the leak lab, tools/map_leak.py; PLAN.md, "The leak lab"; src/zscript/leak.zs) -------------------
    def region(self, n, x, y, *, source=False, tag=0, when=NOW):
        """Region n (1..30) of the leak NOW: its thing at x, y (tid REGION_TID + n). `source`: always Doom's.
        `tag`: its NOW sectors that stand differently while it is taken (heights(): setting 0 untaken, 1 taken;
        moved as a cause's are, then.zs). Its sectors are those whose raw= has leak(n). `when` AFTER (the four-times
        lab ROUND): a region AFTER, its thing in the copy AFTER; the leak counts the frames of a region at the time
        its thing stands at (leak.zs), and its sectors AFTER are put at their setting at once (then.zs SetCause)."""
        assert 1 <= n <= 30
        self.by[when].thing(x, y, LEAK_REGION_T, id=REGION_TID + n, args=(1 if source else 0, tag))

    def limbo(self, box, when=NOW, **k):
        """NOW (or `when`), out of the way: where a tenant waits while its region is not taken (a closed room nobody
        sees)."""
        self.by[when].room(box, **k)
        self.by[when].thing((box[0] + box[2]) / 2, (box[1] + box[3]) / 2, LEAK_LIMBO_T)

    def look(self, parts, when=NOW):
        """A region's look taken, for leak(look=): {Part or a texture name of NOW (or `when`): Doom's texture (the
        IWAD's, by name)}, as the string the sector carries ("AJICO3=STARTAN3 ...")."""
        return " ".join(f"{self.by[when].tex(k)}={v}" for k, v in parts.items())

    def fire_door(self, a, b, out, tid, tag, *, thick=16, floor=0, high=156, start=0, target=None, at=None,
                  face=None, light=160, held=None, hangs=False, buttons=(), closer=0, after=True):
        """A fire door filling the wall `thick` deep between two places of the leak: a-b its mouth (any of
        ajarmap.BOLT_WIDTHS: its steel leaf is drawn as wide; `face` another picture as wide as the mouth),
        `out` toward the other side; the two places NOW are the regions it joins. THEN a long cause (`tid`, two
        settings: shut, open; `start`), its leaf (sectors tagged `tag`) moved by it up to `high`, worked by USE
        at either face and by `target` (x, y), a thing to shoot; the cause's thing stands at `at`. NOW, while
        shut THEN, a Doom door (USE, shuts by itself; no monster opens it); while open THEN it stands open and
        cannot be shut (leak.zs). The leak follows the setting THEN. `held` (MAP25's D9): (the tid of a thing of
        its own, why): a door that cannot be shut THEN either; it stands open from the start, and USE at it THEN
        says why (AjarLeakHeld, leak.zs: why 1 "The cables hold it open."); no target.
        `hangs` (MAP25, 2026-11-29): `high` is a leaf hung down into the opening (under its top, so that an open
        door is seen to be a door), and NOW too a door open THEN stands at `high` (its leaf's user_fopen), not 4
        under the lowest ceiling beside it; a door shut THEN keeps Doom's travel when opened by USE NOW.
        `buttons`: release buttons beside it (release()), each (p, q, pictures) on a 64 piece of wall.
        Either way the leaves sound as they move (leak.zs: the THEN leaf carries user_firethen, the cause's tid).
        `closer` (MAP25's D1, 2026-11-29: PLAN.md "MAP25: RED is needed: D1 shuts itself"): a door that cannot be left
        open. THEN its leaf is a Doom door (Door_Raise by USE at either face, open `closer` tics, then it shuts
        itself, Doom's sound sequence) and never sets its cause, which stays shut (0): for the leak it is always
        shut, and NOW it is a Doom door, as any fire door shut THEN. No target, no release button.
        On a map with AFTER (Times(after=True)) the door has a third leaf, AFTER, built as NOW's (leak.zs moves it as
        NOW's: a Doom door while shut THEN, open and not to be shut while open THEN; it joins no regions); `after`
        False: none."""
        c = (a[0] + out[0] * thick, a[1] + out[1] * thick)
        d = (b[0] + out[0] * thick, b[1] + out[1] * thick)
        face = face or ajarmap.bolt_face(ajarmap.mouth(a, b))
        for cp in (self.now, self.then) + ((self.after,) if self.after and after else ()):
            P = cp.P
            dress = dict(floor=floor, ceil=floor, light=light, wall=face, ftex="AJTRIMF", ctex="AJTRIMF")
            if cp.now or cp.after:
                raw = dict(leak(0, fire=tid), **({"user_fopen": high} if hangs and not held else {}))
                leaf = self.m.sector([P(a), P(b), P(d), P(c)], **dress, raw=raw)
                use = dict(special=12, args=(0, 24, 150))
            elif closer:
                leaf = self.m.sector([P(a), P(b), P(d), P(c)], **dress, raw=dict(user_firethen=tid))
                use = dict(special=12, args=(0, 24, closer))
            else:
                leaf = self.m.sector([P(a), P(b), P(d), P(c)], **dress, id=tag,
                                     raw=dict(heights(ceils=(floor, high), hold=True), user_firethen=tid))
                use = dict(special=130, args=(held[0] if held else tid,))
            for p, q in ((a, b), (c, d)):
                self.m.line(P(p), P(q), **use, playeruse=True, repeatspecial=True, exact=True, back=leaf)
            for p, q in ((a, c), (b, d)):
                self.m.line(P(p), P(q), mid="AJTRIM", dontpegbottom=True)
        at = at or ((a[0] + b[0]) / 2 - out[0] * 32, (a[1] + b[1]) / 2 - out[1] * 32)
        assert not (closer and (held or target or buttons or start)), "a door with a closer is shut, its own"
        self.cause(*at, tid, 2, tag=0 if closer else tag, start=1 if held else start)
        if held:
            self.then.thing(at[0] - out[0] * 16, at[1] - out[1] * 16, LEAK_HELD_T, id=held[0], args=(held[1],))
        elif target:
            self.target(*target, tid)
        assert not (held and buttons), "a door held open has no release button"
        for p, q, pics in buttons:
            self.release(p, q, tid, pics, start)

    def release(self, p, q, tid, pics, start=0):
        """A fire door's release button on the 64 piece of wall p-q (MAP25, 2026-11-29): `pics` its pictures,
        {NOW: dead, "open": lamp green, "shut": lamp red}. THEN the piece works the door's cause as USE at its face
        does (Thing_Activate `tid`), and its lamp follows the cause's setting however it was changed (leak.zs: the
        line's user_lampopen and user_lampshut; it starts as `start`); a click is heard at it. NOW the same box,
        dead: its lamp dark, no special."""
        self.cut(p, q)
        self.then.line(p, q, special=130, args=(tid,), playeruse=True, repeatspecial=True,
                       mid=pics["open" if start else "shut"], user_lampopen=pics["open"], user_lampshut=pics["shut"])
        self.now.line(p, q, mid=pics[NOW])

    # --- the standing doorway (the after lab, tools/map_after.py; src/zscript/after.zs) ---------------------------------
    def standing(self, n, a, b, out, flag, at, *, floor=0, trim=None):
        """The standing doorway: fixed doorway n (ajarmap.doorway) from the mouth a-b NOW (its frame, line id 150 + n)
        to the same mouth AFTER (its far end, 250 + n), `out` into the mouth at both times. It is the building's own, no
        carried door: open exactly while the clocked door hangs in the frame `flag` (a line id: a clock frame THEN;
        MAP25's machine, 170), shut a dark blank face (AjarStanding; `at` a spot NOW for its thing). Two-way. In a PUZZLE
        graph: a walk link each way that needs the flag."""
        assert self.after, "a standing doorway joins NOW to AFTER: Times(after=True)"
        self.used(150 + n, f"standing doorway {n}")
        self.used(250 + n, f"standing doorway {n}, AFTER")
        ajarmap.doorway(self.m, n, self.now.P(a), self.now.P(b), out, floor, self.after.P(a), self.after.P(b), out, floor,
                        trim=trim)
        self.now.thing(at[0], at[1], STANDING_T, args=(n, flag))


STANDING_T = 20291                              # AjarStanding (after.zs): the standing doorway
LEAK_REGION_T, LEAK_LIMBO_T = 20230, 20231     # AjarLeakRegion, AjarLeakLimbo (leak.zs)
LEAK_HELD_T = 20232                             # AjarLeakHeld (leak.zs): a fire door held open THEN says why (MAP25's D9)
HELD_CABLES = 1                                 # ... "The cables hold it open."
ADOPTED = 951       # an ambusher's tid (AjarAmbush, ajar.zs): what comes is a tenant of the region it comes in (leak.zs)
REGION_TID = 20     # a region's thing has the tid REGION_TID + its number (it is a long cause: then.zs moves its sectors)
DOOMS = 950         # Doom's things (tenants and items) carry this tid; a thing's region is where it stands at the start


def leak(region, look="", light=None, *, doom=False, fire=0, damage=0):
    """UDMF fields (a NOW sector's raw=) for the leak (leak.zs): the sector is of region `region` (0: of none).
    `look`: Times.look(), its textures taken, by the Post Box name each stands for: flats by its own, a wall's
    middle by its own, a step's or a lintel's face (a line's upper and lower) by the look of the sector that face
    belongs to (udmf.py names it after that sector's wall). `light`: its light taken. `doom`: a Doom door's leaf,
    whose lines' USE specials work only while it is taken. `fire`: the leaf NOW of a fire door, the cause's tid.
    `damage`: what it does to the player taken (nukage), every 32 tics."""
    raw = {"user_leak": region} if region else {}
    if look:
        raw["user_look"] = look
    if light is not None:
        raw["user_dlight"] = light
    if doom:
        raw["user_doom"] = 1
    if fire:
        raw["user_fire"] = fire
    if damage:
        raw["user_ddamage"] = damage
    return raw


CLOCK_ONLY = 6                          # AjarFrame args[4]: it takes the clocked door only (then.zs, ClockedRefuses)
CLOCK_TRIM = ("AJCKTR", "AJCKTF")       # ... and its trim (tools/gfx_then.py)
CLOCK_MACHINE = 8                       # AjarFrame args[4]: a machine's frame THEN: the clocked door only, its other leaf
                                        # AFTER (then.zs, MachineFrame; Times.machine_frame)
NO_TENYEAR = 9                          # AjarFrame args[4]: any door but the ten-year door (then.zs, ClockedRefuses; MAP24's frame A)
CLOCK_RIG, RIG_BARE = 10, 11            # AjarFrame args[4]: the rig's frame SIDE, its bare twin THEN (then.zs; Times.rig_frame)
CLOCK_SHUT = 13                         # AjarFrame args[4]: the machine's frame NOW in MAP21: the clocked door's, and it takes
                                        # no door, the machine being shut at the other time (then.zs, ClockedRefuses)
LOCKED_T = 20186                        # AjarThenLocked (then.zs)
AMBUSH_BOLTS, AMBUSH_CAUSE = 62, 63     # AjarAmbush causes (ajar.zs): a sector tag first open; a cause first set to a setting


def ambush(m, cause, arg, kind, *spots, angle=0, after=0, near=0):
    """As ajarmap.ambush (thinned the same way, counted with it), for the
    causes that need a number of their own (args[4]): AMBUSH_BOLTS, `arg` a
    sector tag, the monsters come when a sector with that tag first stands
    open (a bolted door's bolts drawn: ajarmap.bolted); AMBUSH_CAUSE, `arg`
    a cause's tid * 16 + a setting, they come when that cause is first set
    to that setting by a change (not at the start) and NOW has followed."""
    for x, y in spots:
        i = m.ambushers = getattr(m, "ambushers", -1) + 1
        m.thing(x, y, ajarmap.AMBUSH_T, angle=angle, args=(cause, kind, after, near, arg),
                skill=1 if i % 2 == 0 else 3 if i % 4 == 3 else 2)


RESERVED = set(range(270, 290)) | {190, 193, 500, 590, 591}     # line ids the engine keeps (ajar.zs: STRAY_ID.., HOME_MOUTH, ...)


def check_ids(m):
    """A map's frames and far sides keep clear of each other and of the ids
    the engine reserves: every portal line's id (frames, far sides; n,
    n + THEN_ID, n + 2 x THEN_ID) is on that line alone and is no reserved
    one, and no thing but its frame has a frame's tid (a lever's
    Thing_Activate names a cause by its tid). Returns the problems."""
    out = []
    portal = {}
    for edge, p in m.lineprops.items():
        if p.get("special") == 156:
            portal.setdefault(p.get("id"), []).append(edge)
    for i, edges in portal.items():
        if len(edges) > 1:
            out.append(f"line id {i}: {len(edges)} portal lines")
        if i in RESERVED:
            out.append(f"line id {i} is one the engine keeps")
    others = {p.get("id") for p in m.lineprops.values() if p.get("id") and p.get("special") != 156}
    out += [f"line id {i}: a portal line's and another line's" for i in sorted(set(portal) & others)]
    frames = [t.get("id") for t in m.things if t["type"] == ajarmap.FRAME_T]
    rest = [t.get("id") for t in m.things if t["type"] != ajarmap.FRAME_T and t.get("id")]
    out += [f"tid {i}: a frame's and another thing's" for i in sorted(set(frames) & set(rest))]
    out += [f"tid {i}: two frames" for i in sorted({i for i in frames if frames.count(i) > 1})]
    return out
