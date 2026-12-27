"""Map helpers for a map played whole in three goes (MAP33; the lab is map
THIRD, tools/map_third.py). src/zscript/third.zs has the contract; PLAN.md,
"The three goes lab"."""
import re

import ajarmap
import ajartime

THIRD_T = 20160     # AjarThird: the map is played in goes (one to a map)
HALL_T = 20161      # AjarThirdHall: a window hall
POST_T = 20162      # AjarThirdPost: a monster of the future seen
WATCH_T = 20163     # AjarThirdWatch: where an earlier self must not come before a hall is won
WIN_T = 20164       # AjarThirdWin: a shutter a hall's win opens
WIND_T = 20165      # AjarThirdWind: a plate on a wall that winds the clock on
LAST_T = 20166      # AjarThirdLast: the last hall, where every go fights the same fight (one to a map)
GUARD_T = 20167     # AjarThirdGuard: a monster of the last hall, there from the alarm
LOCK_T = 20168      # AjarThirdLock: a window hall's lobby, two shutters that lock the player in with its fight
FALLEN_T = 20169    # AjarThirdFallen: a monster of a later part, seen dead before its go
SHARE_T = 20170     # AjarThirdShare: one item for the three selves of a last hall, shown on each stand
LEVER_T = 20171     # AjarThirdLever: a plate on a stand's wall that works one of the last hall's machines
VENT_T = 20172      # AjarThirdVent: a point of a last hall's floor that a steam lever blows over
COMMON_T = 20173    # AjarThirdCommon: a COMMON PLACE the parts go through on their own levels (one to a map)
COMER_T = 20174     # AjarThirdComer: a monster of a part's group there, come when that part's go stands on its level
WAY_T = 20175       # AjarThirdWay: a part's way on from its level, a shutter its group's death opens
SECOND_T = 20176    # AjarThirdSecond: a monster of a window hall's second wave, come with the earlier self on the gantry
EMPTIED_T = 20177   # AjarThirdEmptied: what lies in this thing's sector is not seen before a go
PAIR_T = 20178      # AjarThirdPair: a Pair behind bars between part 1's start and box 2 (one to a map)
CAGED_T = 20179     # AjarThirdCaged: a monster in the cage its far frame looks onto
FIGHT = 9           # the fight number of the AjarZone over the whole map (the paradox's room)


def time_door(k):
    """The line id of time door k (at the end of part k)."""
    return 3310 + k


def box_door(k):
    """The line id of box k's door (where time door k - 1 comes out)."""
    return 3320 + k


def box_tag(k):
    """The sector tag of box k: its room and its door's recess."""
    return 3330 + k


def third(m, x, y, exit_tag, out_tag, zone, *, seconds=10):
    """The map is played in goes (third.zs). `exit_tag`: the AjarShutter
    that is the exit door, open while every plate is stood on and `seconds`
    more; `out_tag`: the sector tag of the room behind it (through the door).
    `zone` (x1, y1, x2, y2): the whole map, for the paradox (an AjarZone of
    fight FIGHT)."""
    m.thing(x, y, THIRD_T, args=(exit_tag, out_tag, seconds))
    ajartime.zone(m, FIGHT, 0, *zone)


def time_door_at(m, k, a, b, out, floor, **look):
    """Time door k, in the end room of part k: a-b its 64-wide mouth, `out`
    pointing out of the room. Through it, the player is in box k + 1."""
    ajarmap.recess(m, a, b, out, floor, time_door(k), box_door(k + 1), far_colour=ajartime.TIME, **look)


def box_door_at(m, k, a, b, out, floor, **look):
    """Box k's door (in its wall, `out` pointing out of the box): where the
    player comes out of time door k - 1. Shut for good."""
    ajarmap.recess(m, a, b, out, floor, box_door(k), time_door(k - 1), far_colour=ajartime.TIME, tag=box_tag(k), **look)


def box(m, k, poly, **look):
    """Box k's room (its sectors carry box_tag(k))."""
    return m.sector(poly, id=box_tag(k), **look)


def hall(m, x, y, h, part, tag, tag2=0):
    """Window hall h: every sector with `tag` (and `tag2`). The go of `part`
    fights there and is recorded; every later go sees it played back."""
    m.thing(x, y, HALL_T, args=(h, part, tag, tag2))


def post(m, x, y, h, kind, angle=0):
    """A monster of Doom editor number `kind` that hall h's fight has at x, y:
    before that fight's go a body lies there (if it leaves one), in it the
    monster stands there idle. Put it where it cannot leave (a pedestal 64
    high, a pit) or give it a monster that leaves no body."""
    m.thing(x, y, POST_T, angle=angle, args=(h, kind))


def fallen(m, x, y, part, kind, angle=0, **kw):
    """An ordinary monster of Doom editor number `kind` in `part`, at x, y,
    facing `angle`, that an earlier go sees before its own go comes there
    (through glass): in every go before `part`'s a body lies there (if it
    leaves one), as that go will leave it; at the start of `part`'s go it
    stands there alive, with no target and not in ambush; later goes find what
    that go left. Nothing is enforced (no win, no watch of its own). It may
    stand in a window hall of `part` (MAP33's workshop): there it is the
    hall's monster from the go's first tic (recorded, counted for its win).
    `kw` goes to Map.thing (`skill=`)."""
    m.thing(x, y, FALLEN_T, angle=angle, args=(part, kind), **kw)


def watch(m, x, y, tag, h, go=1):
    """The earlier self of `go` must not come into a sector with `tag` while
    hall h's fight is not won (the paradox)."""
    m.thing(x, y, WATCH_T, args=(tag, h, go))


def win(m, x, y, h, shutter_tag, *, always=False, wave=False):
    """The AjarShutter of `shutter_tag` is opened by hall h's win: open in
    the goes before its fight's, shut in that go until the win, and in later
    goes as it was then. `always`: it stands open in every go (MAP33's
    gantry: part 1's ground, the win no matter). `wave`: not the win opens it
    but the death of the hall's second wave (second()), in the hall's go; shut
    in the goes before; in later goes as it was then."""
    m.thing(x, y, WIN_T, args=(h, shutter_tag, 1) if always else (h, shutter_tag, 2) if wave else (h, shutter_tag))


def second(m, x, y, h, kind, angle=0, z=0, skill=None):
    """A monster of Doom editor number `kind` in window hall h's SECOND WAVE
    (gantry.zs): it comes here, `z` over the floor (a flyer), when the self that
    hall's watch() names stands in the watched place: in that self's own go the
    player, in the hall's go the earlier self by its record. The hall's win
    does not wait for it, and the watch is no paradox then. `skill` as post()'s."""
    kw = {"height": float(z)} if z else {}
    if skill:
        kw["skill"] = skill
    m.thing(x, y, SECOND_T, angle=angle, args=(kind, h), **kw)


def emptied(m, x, y, go):
    """What lies to be picked up in the sector at x, y is not seen before go
    `go` (gantry.zs): the later self will have taken it."""
    m.thing(x, y, EMPTIED_T, args=(go,))


def barred(m, x, y, near, far, locker):
    """THE PAIR BEHIND BARS at the goes' start (bars.zs): `near` the frame in part 1's start, `far` the one in box 2
    (line ids; both with bars on their mouths, their floors at one height), `locker` the tag of the AjarShutter that
    opens when all of the cage (caged()) is dead. Its far leaf hangs from the start, rusted (ajarmap.pair)."""
    m.thing(x, y, PAIR_T, args=(near, far, locker))


def caged(m, x, y, kind, angle=0):
    """A monster of Doom editor number `kind` in that Pair's cage: alive again at every go's start, idle until it
    sees the player straight or is hurt."""
    m.thing(x, y, CAGED_T, angle=angle, args=(kind,))


def lock(m, x, y, h, outer, inner, lobby):
    """Window hall h's way in is a LOBBY (third.zs, AjarThirdLock): `lobby`
    the tag of its sectors (give it to the hall as its second tag, so that
    they are in the hall: recorded, and its monsters may come into them),
    `outer` the tag of the AjarShutter between it and the way the player
    comes, `inner` that of the one between it and the hall (counted in the
    hall too). In the hall's go: the outer one open and the inner one shut
    until the player stands in the lobby clear of the outer one; then the
    outer one shuts, and once it is shut the inner one opens. Both open at
    the win, for good. In a later go as they were then, tic by tic; before
    the hall's go as at its start. Make the outer one worked from the
    lobby's side (its face a-b there): whoever is under it when it shuts is
    put into the lobby."""
    m.thing(x, y, LOCK_T, args=(h, outer, inner, lobby))


def plate(m, x, y, n):
    """Plate n (the end of part n), on the floor."""
    m.thing(x, y, ajartime.PLATE_T, args=(0, 0, 0, n))


def wind(m, x, y, angle, z=30, *, face=0):
    """A plate on a wall, facing `angle`, `z` over the floor: USE winds the
    clock on to two seconds before an earlier self next steps on its plate,
    or before this go's way on from a common place opens by its time (way(),
    `not_before`), whichever is first. Stand it 2 off the wall. `face`: its
    picture, 0 two arrowheads on to a plate with a self on it (AJW3), 1 on to
    a shutter (AJW4: the plate by a way that opens by its time)."""
    if face:
        m.thing(x, y, WIND_T, angle=angle, height=float(z), args=(face,))
    else:
        m.thing(x, y, WIND_T, angle=angle, height=float(z))


def stand_tag(k):
    """The sector tag of stand k: where go k stands at the last hall."""
    return 3360 + k


def last(m, x, y, hall_tag, *, first=30, later=15, gate=0, stagger=0):
    """The last hall (third.zs, AjarThirdLast): every sector with `hall_tag`
    (its floor, pedestals, bays). Empty until plate 1 is first pressed in a
    go: the alarm, and its guards come. Time door 1 opens once plate 1 has
    been stood on `first` seconds in all since the alarm; time door k > 1
    once plate k has been stood on `later` seconds in all while the earlier
    plates are pressed. `gate`: the tag of an AjarShutter (ajartime.shutter)
    that the alarm opens for the rest of the go (the last stand's way down).
    `stagger` n: an earlier self that has taken n damage (summed from the
    alarm, falling by 1 a tic) is staggered: it holds its fire for three
    seconds (0: never, as before)."""
    m.thing(x, y, LAST_T, args=(hall_tag, first, later, gate, stagger))


def guard(m, x, y, kind, angle=0, z=0, skill=None, wave=1):
    """A monster of Doom editor number `kind` in the last hall: it comes,
    here, facing `angle`, awake, with its `wave`: wave 1 at the alarm; wave k
    (1 < k < the number of parts) the first time plate k is pressed in a go
    from the alarm on (so never in go 1); the last wave in the last go only,
    the first time the player stands in the hall (a sector with its tag).
    `z` over the floor (a flyer). `skill` n: there from difficulty n up
    (Map.thing's; without it on all)."""
    kw = {"height": float(z)} if z else {}
    if skill:
        kw["skill"] = skill
    m.thing(x, y, GUARD_T, angle=angle, args=(kind,) if wave == 1 else (kind, wave), **kw)


def share(m, x, y, kind=0):
    """One of the places of the last hall's SHARE (third.zs, AjarThirdShare):
    every share thing of the map together is one item, `kind` 0 an
    invulnerability sphere, 1 a megasphere. Put one on each stand, clear of
    the plate, the time door and the wind plate. At each go's start a pale
    copy stands at each, not to be taken; at the alarm they become real
    unless an earlier self took it (then they vanish at the tic it did); the
    first self to take one has it, and every copy goes."""
    m.thing(x, y, SHARE_T, args=(kind,))


def lever(m, x, y, angle, n, kind, tag=0, seconds=0, z=30):
    """Lever n (unique in the map) of the last hall (third.zs,
    AjarThirdLever): a plate on a stand's wall facing `angle`, `z` over the
    floor, worked with USE once a go from the alarm on; in every later go it
    works again by itself at the tic it was worked. `kind` 1 STEAM: for
    `seconds` (0: 6) steam blows over the floor round every vent (vent())
    whose number is `tag`, hurting whatever lives there but the earlier
    selves; 2 BREAKER: for `seconds` (0: 5) every monster in the hall is
    stunned (it can be hurt and killed); `tag` unused. Stand it 2 off the
    wall."""
    m.thing(x, y, LEVER_T, angle=angle, height=float(z), args=(n, kind, tag, seconds))


def vent(m, x, y, n, reach=0):
    """A vent of steam lever group `n` (lever(..., tag=n)): the steam blows
    over the floor within `reach` (0: 96) of it, at its floor's height. Mark
    the floor they cover (a colour), so that it can be told."""
    m.thing(x, y, VENT_T, args=(n, reach))


def railing(m, a, b):
    """A stand's front a-b over the last hall: the gantry's railing, a
    two-sided line nobody walks or flies over; shots and sight pass it."""
    m.line(a, b, mid="AJRAIL", midboth=True, blocking=True, blockmonsters=True, dontpegbottom=True)


def tiles(x1, y1, x2, y2, holes):
    """The rectangle x1..x2, y1..y2 less the rectangles `holes` (x1, y1, x2,
    y2), as rectangles: a floor round its islands (pedestals, blocks, a
    pillar: each declared by itself, or left out for a solid one)."""
    xs = sorted({x1, x2} | {v for h in holes for v in (h[0], h[2]) if x1 < v < x2})
    ys = sorted({y1, y2} | {v for h in holes for v in (h[1], h[3]) if y1 < v < y2})
    def free(ax, ay):
        return not any(h[0] <= ax < h[2] and h[1] <= ay < h[3] for h in holes)
    rows = []
    for ya, yb in zip(ys, ys[1:]):
        run = None
        for xa, xb in zip(xs, xs[1:]):
            if free(xa, ya):
                run = (run[0], xb) if run else (xa, xb)
            elif run:
                rows.append((run[0], ya, run[1], yb)); run = None
        if run:
            rows.append((run[0], ya, run[1], yb))
    # strips of the same width one over the other become one
    out = []
    for r in rows:
        for i, o in enumerate(out):
            if o[0] == r[0] and o[2] == r[2] and o[3] == r[1]:
                out[i] = (o[0], o[1], o[2], r[3])
                break
        else:
            out.append(r)
    return out


def closed(m, tag_a, tag_b):
    """Every line between a sector with `tag_a` and one with `tag_b` blocks
    players and monsters (a stand's railing over the last hall). Returns how
    many there are."""
    text = m.textmap()
    tags = [int(t.group(1)) if t else 0 for t in
            (re.search(r"\bid=(-?\d+);", s) for s in re.findall(r"sector\{([^}]*)\}", text))]
    sides = [int(s) for s in re.findall(r"sidedef\{[^}]*?sector=(\d+);", text)]
    n = 0
    for ld in re.findall(r"linedef\{([^}]*)\}", text):
        if "sideback" not in ld:
            continue
        f = tags[sides[int(re.search(r"sidefront=(\d+);", ld).group(1))]]
        k = tags[sides[int(re.search(r"sideback=(\d+);", ld).group(1))]]
        if {f, k} != {tag_a, tag_b}:
            continue
        assert "blocking=true" in ld and "blockmonsters=true" in ld, f"a line between tags {tag_a} and {tag_b} is open: {ld}"
        n += 1
    return n


def ways(m):
    """Sector -> the sectors beside it over a two-sided line that does not
    block (players: a rim, `blockplayers`, is closed to a walk)."""
    text = m.textmap()
    sides = [int(s) for s in re.findall(r"sidedef\{[^}]*?sector=(\d+);", text)]
    nxt = {}
    for ld in re.findall(r"linedef\{([^}]*)\}", text):
        if "sideback" not in ld or "blocking=true" in ld or "blockplayers=true" in ld:      # (a rim: closed to a walk)
            continue
        f = sides[int(re.search(r"sidefront=(\d+);", ld).group(1))]
        k = sides[int(re.search(r"sideback=(\d+);", ld).group(1))]
        nxt.setdefault(f, set()).add(k)
        nxt.setdefault(k, set()).add(f)
    return nxt


def reach(m, start, nxt=None):
    """The sectors reached on foot from sector `start` (or from any of a list
    of them), both ways over every two-sided line that does not block (heights
    are not looked at: a drop counts as a way back up, which only makes the
    check stricter). `nxt`: ways(m), when it is made already."""
    nxt = nxt if nxt is not None else ways(m)
    starts = list(start) if isinstance(start, (list, tuple, set)) else [start]
    seen, todo = set(starts), list(starts)
    while todo:
        for q in nxt.get(todo.pop(), ()):
            if q not in seen:
                seen.add(q)
                todo.append(q)
    return seen


def apart(m, starts):
    """No part is joined to another on foot: `starts` {part: a sector of it,
    or a list of them (a part whose way on is a door: the sectors beyond its
    far sides too)}; what is reached from each is reached from no other."""
    nxt = ways(m)
    got = {p: reach(m, s, nxt) for p, s in starts.items()}
    for p in got:
        for q in got:
            assert p == q or not got[p] & got[q], f"part {p} and part {q} are joined on foot"
    return got


def level_tag(k):
    """The sector tag of part k's LEVEL in the map's common place: where go k
    walks there (its floor, its ledge). A sector has one tag, so a level's
    sectors do not carry the place's tag: the place is that tag or any of
    these."""
    return 3390 + k


def common(m, x, y, tag):
    """The map's COMMON PLACE (third.zs, AjarThirdCommon; common.zs): every
    sector with `tag` (what is in it and no part's level: stairs into it, the
    tops of pumps) or with a level_tag(k). Each part k goes through it on its
    own level; its group (comer()) comes the first time go k stands on level
    k, and comes again in later goes at that tic, while the earlier self k is
    there and fires again what it fired there. At most one to a map. Close
    every way out of it to monsters (sealed())."""
    m.thing(x, y, COMMON_T, args=(tag,))


def comer(m, x, y, part, kind, angle=0, z=0, fallen=False, skill=None):
    """A monster of Doom editor number `kind` in `part`'s GROUP at the common
    place: it comes here, facing `angle`, `z` over the floor (a flyer), awake,
    the first time go `part` stands on its level, and again in every later go
    at that tic. `fallen`: SEEN FALLEN, a body lies here in the goes before
    `part`'s (if it leaves one). `skill` n: there from difficulty n up
    (Map.thing's; without it the monster is thinned as its kind is)."""
    kw = {"height": float(z)} if z else {}
    if skill:
        kw["skill"] = skill
    m.thing(x, y, COMER_T, angle=angle, args=(kind, part, 1 if fallen else 0), **kw)


def way(m, x, y, part, shutter_tag, *, not_before=0):
    """Part `part`'s way on from its level in the common place: the
    AjarShutter of `shutter_tag` (ajartime.shutter, `nomonsters=True`). Open
    in the goes before `part`'s; in its go shut until its group is dead; in
    later goes shut until the tic it opened then, open after.
    `not_before` s > 0: in its go it opens no sooner than s seconds into the
    go (at the first tic its group is dead and the clock is at s or past);
    until then the timetable says when, and a wind plate (wind()) winds the
    clock on to two seconds before it once the group is dead (common.zs)."""
    if not_before:
        m.thing(x, y, WAY_T, args=(part, shutter_tag, not_before))
    else:
        m.thing(x, y, WAY_T, args=(part, shutter_tag))


def rim(m, a, b):
    """A railing along a level's edge in the common place: a two-sided line
    that stops players only (`blockplayers`): shots, sight and flying
    monsters pass it. ways() counts it as closed to a walk."""
    m.line(a, b, mid="AJRAIL", midboth=True, blockplayers=True, dontpegbottom=True)


def sealed(m, tags):
    """Every two-sided line between a sector with one of `tags` and one
    without blocks monsters (`blockmonsters` or `blocking`): nothing that
    walks or flies leaves the common place. Returns how many there are."""
    text = m.textmap()
    stags = [int(t.group(1)) if t else 0 for t in
             (re.search(r"\bid=(-?\d+);", s) for s in re.findall(r"sector\{([^}]*)\}", text))]
    sides = [int(s) for s in re.findall(r"sidedef\{[^}]*?sector=(\d+);", text)]
    n = 0
    for ld in re.findall(r"linedef\{([^}]*)\}", text):
        if "sideback" not in ld:
            continue
        f = stags[sides[int(re.search(r"sidefront=(\d+);", ld).group(1))]] in tags
        k = stags[sides[int(re.search(r"sideback=(\d+);", ld).group(1))]] in tags
        if f == k:
            continue
        assert "blocking=true" in ld or "blockmonsters=true" in ld, f"a way out of the common place is open to monsters: {ld}"
        n += 1
    return n
