// The whole map in three goes (PLAN.md, "MAP33, the third secret level"
// and "The three goes lab"; the lab is map THIRD, tools/map_third.py, its
// helpers tools/ajarthird.py; the tests are in thirdtest.zs, MAP=THIRD
// MODE=3..9 tools/smoke.sh).
//
// The map is played several times (goes), each go in its own part. Go k
// plays part k. Going through time door k (at the end of part k), the player
// is in box k + 1, the start of part k + 1, with the clock at 0 again: the
// whole map is as it was at the start, every earlier go is played again in
// step with the clock, and the player goes on as the next self. Health,
// armour, weapons and ammunition go with them (it is the same player); a
// door in their hands does not (it is where it was at the start: the
// existing rule, plate.zs's NextGo).
//
// Map contract (tools/ajarthird.py makes all of it):
//  * AjarThird thing (20160), one: the map is played in goes. args[0] the
//    sector tag of the exit door (an AjarShutter, ajartime.shutter), args[1]
//    the sector tag of the room behind it (the player there is through it),
//    args[2] the seconds it stays open after the plates (0: 10).
//    And an AjarZone of fight FIGHT (9), box 0, over the whole map: what the
//    paradox's end takes in (paradox.zs works by zones).
//  * Line id 3310 + k: time door k (a portal recess, ajarmap.recess).
//    Line id 3320 + k: box k's door, where time door k - 1 comes out. Sector
//    tag 3330 + k: box k (its room and its door's recess). The number of
//    parts is the last box's number.
//  * AjarPlate (plate.zs) with args[3] n: plate n, at the end of part n
//    (args[0..2] 0). It is pressed by the player or any earlier self on it.
//  * AjarThirdHall thing (20161): a WINDOW HALL. args[0] its number h,
//    args[1] the part whose go fights there, args[2] its sector tag (every
//    sector of the hall: a sector has one tag, so its pits, pedestals and
//    walkways carry it), args[3] a second tag that also counts (0 none).
//  * AjarThirdPost thing (20162): a monster of hall args[0]'s fight, Doom
//    editor number args[1], facing the thing's angle: THE FUTURE SEEN.
//    A post that bursts (Bursts) may carry where its death's soot goes:
//    args[2] the directions of the walls its soot climbs, bit 0 east, 1
//    north, 2 west, 3 south (0: none): the first wall face that way, found
//    by a trace (high, over the floors: SOOT_TRACE_Z under the ceiling),
//    its foot at the face's lowest solid part there or the post's floor;
//    args[3] its shift along that face, to the left of the direction;
//    args[4] 4 d + k: the burn spilled down the edge of the post's own floor
//    d away in direction k (a drop), hanging from that edge (0: none).
//  * AjarThirdLamp thing (20520): a work floodlight on a tripod beside the
//    bursting post at x args[0], y args[1] (its fall marks the post's death).
//  * AjarThirdFallen thing (20169): an ordinary monster of part args[0],
//    Doom editor number args[1] (AjarHandler.AmbushClass), facing the thing's
//    angle, that an earlier go can see before its own go comes there: it is
//    seen as that go will have left it (MAP33: every ordinary monster of part
//    2, seen from part 1 through the gallery's glass, the workshop's open way
//    on and from the gantry). It may stand in a window hall of its part.
//  * AjarThirdWatch thing (20163): the earlier self of go args[2] must not
//    come into a sector with tag args[0] while hall args[1]'s fight is not
//    won (a paradox).
//  * AjarThirdWin thing (20164): the AjarShutter with tag args[1] is opened
//    by hall args[0]'s win.
//  * AjarThirdWind thing (20165): a plate on a wall; USE winds the clock on.
//    args[0] its picture: 0 AJW3 (two arrowheads on to a plate with a self on
//    it), 1 AJW4 (two arrowheads on to a shutter: the plate by a way that
//    opens by its time, MAP33's at the gantry's west mouth).
//  * AjarThirdLock thing (20168): a window hall's LOBBY. args[0] the hall's
//    number, args[1] the tag of the outer AjarShutter (between the lobby and
//    the way the player comes), args[2] the inner one's (between the lobby
//    and the hall), args[3] the lobby's sector tag (also the hall's second
//    tag: the lobby is in the hall). The inner shutter's sector counts as in
//    the hall too.
//  * AjarThirdPair thing (20178), at most one, and AjarThirdCaged things (20179): A PAIR BEHIND BARS between
//    part 1's start and box 2, and the cage it looks onto (bars.zs has the contract and the rules).
//  * The line said at the start of go k may be the map's own: the string
//    <MAPNAME>_GO<k> of the LANGUAGE lump (src/language.txt), said in place
//    of the first lines of the engine's (ThirdWords).
//  * AjarThirdLast thing (20166), at most one: THE LAST HALL (last.zs; the
//    lab is map LAST, tools/map_last.py). args[0] the sector tag of the hall
//    (its floor, pits, pedestals, bays: where its monsters are), args[1] the
//    seconds plate 1 must be held (0: 30), args[2] the seconds a later plate
//    must be held while the earlier ones are (0: 15), args[3] the tag of an
//    AjarShutter the alarm opens (the last stand's gate; 0 none), args[4]
//    the damage that staggers an earlier self (0: never).
//    AjarThirdGuard thing (20167): a monster of the last hall, Doom editor
//    number args[0] (AjarHandler.AmbushClass), at the thing's place (a flyer
//    at its height) and angle, of wave args[1] (0 or 1: wave 1). Sector tag
//    3360 + k: stand k, where go k stands at the last hall (its plate, its
//    time door), open to the hall behind a railing nobody crosses
//    (ajarthird.railing).
//    AjarThirdShare thing (20170): a place of the hall's SHARE, args[0] what
//    it is (0 an invulnerability sphere, 1 a megasphere); all of the map's
//    together are one item (one on each stand).
//    AjarThirdLever thing (20171): a plate on a stand's wall (as a wind
//    plate), args[0] its number n (unique), args[1] its kind (1 steam, 2
//    breaker), args[2] steam: the number of its vents, args[3] the seconds
//    it lasts (0: steam 6, breaker 5).
//    AjarThirdVent thing (20172): a point of the hall's floor that steam
//    lever args[0]'s steam blows over, within args[1] (0: 96) of it, at its
//    floor's height (mark that floor: a colour).
//  * AjarThirdCommon thing (20173), at most one: A COMMON PLACE (common.zs;
//    the lab is map YARD, tools/map_yard.py). args[0] the sector tag of every
//    sector of the place that is no part's level (stairs into it, the tops of
//    what stands in it). Sector tag 3390 + k: part k's LEVEL in it, where go k
//    walks (a sector has one tag: the place is args[0] or any of these).
//    AjarThirdComer thing (20174): a monster of part args[1]'s GROUP, Doom
//    editor number args[0] (AjarHandler.AmbushClass), at the thing's place
//    (a flyer at its height) and angle; args[2] 1: SEEN FALLEN.
//    AjarThirdWay thing (20175): part args[0]'s way on from its level, the
//    AjarShutter with tag args[1] (made `nomonsters`); args[2] its "not
//    before": the seconds of its go before which it does not open (0: none).
//    Railings along the levels stop players only (ajarthird.rim:
//    `blockplayers`), so that shots, sight and flyers pass between the levels;
//    every other way out of the place blocks monsters (ajarthird.sealed).
//
// The rules:
//  * ONE CLOCK (ot, AjarTimeHandler's) for the whole map, 0 at the start of
//    each go, on the HUD: "this go / the longest earlier go" while an earlier
//    go is still playing, then this go's alone; under it what the earlier
//    selves will do (the timetable, ThirdSchedule).
//  * EARLIER SELVES: every earlier go is an AjarGhost that is where the
//    player was at that tic of it, in its part's colour (TRNSLATE: AjarSelf1
//    yellow, AjarSelf2 green, AjarSelf3 red), until its go's end, then gone.
//    It does not fire (Claude's choice: its shots are seen in a window hall,
//    as part of the hall's record) and nothing hits it. Standing on an
//    AjarPlate it presses it (plate.zs). What it did to doors it does again
//    at its tic (goes.zs: GoWatch, GhostDoors, FirstDoors), if it can.
//    Touching one is the paradox (as in a room of goes; the parts are not
//    joined, so it cannot happen in THIRD).
//  * WINDOW HALLS: the go of the hall's part is recorded there, tic by tic
//    from its start, as time.zs records a hall (AjarTrack: monsters living
//    and dead, missiles, puffs, blood, what lies about; not players, not
//    earlier selves, not the level's own Ajar things). In every later go,
//    from its start, the record is played by puppets (AjarEcho) in step with
//    the clock, and the hall's real things are held still and unseen
//    (ThirdFreezeHall); when the record is over the puppets go and the hall is
//    as it was left. Nothing of the go that is on can reach a window hall of
//    an earlier part (the parts are not joined), so nothing it does there
//    needs to be put right.
//  * THE FUTURE SEEN (posts): before the go of the post's hall, a body lies
//    at each post (an AjarFigure of the monster's last death picture; one
//    that leaves no body shows nothing), and the shutters the hall's win
//    opens (AjarThirdWin) stand open. At the start of that go the bodies
//    go, the monsters stand at their posts alive and idle (AMBUSH: they wake
//    when they see the player), and those shutters are shut. When every
//    post's monster is dead and no monster lives in the hall, it is won and
//    they open. In a later go they are shut until the tic it was won then.
//    A hall with no posts and a shutter its win opens (MAP33's coal yard and
//    its gate) is won when no monster lives in it.
//    A watch whose earlier self comes into its sectors while the hall is not
//    won ends the universe.
//    A post whose monster BURSTS when it dies (a mancubus, an arachnotron, a
//    spider mastermind, a cyberdemon: Bursts) leaves marks with its body: a
//    scorch on its floor (three times its radius across, as much as its floor
//    holds), soot on each wall face its thing names, and its floodlight (if it
//    has one) fallen and burnt. They are there exactly when the body lies
//    there (ThirdMarks): before the hall's go from the start; in it from the
//    tic the monster is dead; in a later go from that tic of the clock (when
//    the record shows it die). Nothing records, holds or counts them.
//    A FALLEN thing (AjarThirdFallen) is the future seen without a hall: in
//    every go before its part's, a body lies there (as at a post); at the
//    start of its part's go the body goes and the monster stands there alive,
//    with no target and not in ambush (it may wake at a sound); in later goes
//    nothing is done. Nothing is enforced: it is in no hall's win, no watch
//    and no paradox (if that go leaves it alive, the earlier go saw it dead).
//    In a WINDOW HALL of its part (MAP33's workshop) it is that hall's
//    monster like any other: at the go's start it stands there before the
//    tic's record and win (ThirdNextGo's ThirdFallenBegin comes before
//    ThirdHalls and ThirdFuture), so the hall is recorded with it from its
//    first tic and is not won before it stands; in later goes the hall's
//    record is played and what that go left is held unseen (ThirdFreezeHall).
//    Before its go the hall is not recorded or held, so its body is seen.
//  * LOBBIES (AjarThirdLock; MAP33's coal yard, boiler house and workshop, in
//    place of lines no monster crosses at open doorways): in the hall's go,
//    at its start, the outer shutter is open and the inner one shut. Once the
//    player (alive) stands in the lobby clear of the outer shutter, it shuts
//    (whoever is under it is put into the lobby; a monster under it holds it
//    up); once it is shut the inner one opens and stays open. At the hall's
//    win both open for good. The tics it locked (the outer began to shut)
//    and opened (the inner began to open) are kept as wonTic is; in a later
//    go the shutters are as they were at each tic (also when winding on),
//    before the hall's go as at its start. A hall with a lobby is won when
//    nothing of it lives (as one with an AjarThirdWin).
//  * THE END: the exit door is open while every plate is pressed and
//    args[2] seconds more (keyed, shut.zs: it beeps its last three seconds).
//    Time door k opens, in go k, once the player stands on plate k while
//    plates 1 .. k-1 are pressed (go 1: once they stand on plate 1; go 2:
//    the moment the exit door opens). Too late: in go k (2 <= k < parts),
//    once the earlier selves will never again hold plates 1 .. k-1 all at
//    once and time door k has not opened; in the last go, once the exit
//    door has shut and will not open again and the player is not through.
//  * A SAVE at the start of each go (LevelLocals.MakeAutoSave).
//  * WINDING ON (AjarThirdWind): to two seconds before the next moment an
//    earlier self steps on its plate, or before this go's way on from a common
//    place opens by its time once its group is dead (rule 2 of A COMMON
//    PLACE; so also in go 1), whichever is first (none: a message, which in
//    go 1 says when the way opens if its group still lives). The player's record
//    over the stretch is them standing there, pale (AjarThirdTake.paleFrom,
//    paleTo: seen through, presses nothing, not touched); what the earlier
//    selves did to doors meanwhile is done; window halls are put as they are
//    then; the shutters, the exit door and the plates as the records have
//    them. No price (the lab). From go 2, the first time in a go the player is
//    within 512 of a wind plate and sees it while the next such step is more than
//    ten seconds away, that is said (ThirdWindHint; text THIRD_WINDHINT).
//  * THE LAST HALL (only with an AjarThirdLast; last.zs has it in full):
//    every go fights it anew and the earlier selves fight in it really.
//    1. It is empty until plate 1 is first pressed in a go (go 1: by the
//       player; later: by the first self at its record's tic): the alarm.
//       Each guard's monster comes in a teleport fog, awake, its first
//       target the nearest it sees of the player and the earlier selves; the
//       gate (args[3]) opens for the go; a sound and a line.
//    2. At each go's start the hall is as at the start: what an earlier go
//       left (monsters, bodies, missiles, drops) goes, the kill counters lose
//       it, the gate is shut. Nothing of it is recorded or played by puppets.
//    3. From the alarm a go's record has what the player fired (bullets,
//       shells, their missiles: time.zs's RecordTake), and in later goes the
//       earlier self fires it again, really, from the alarm; it can be shot
//       then (what it shoots turns on it) and is never harmed. Before the
//       alarm it is as above.
//    4. Time door 1 opens once the player has stood on plate 1 args[1]
//       seconds in all since the alarm; time door k (1 < k < parts) once on
//       plate k args[2] seconds in all while plates 1 .. k-1 are pressed. The
//       HUD shows the sum. The exit door and too late as above.
//    5. The first time in a go the player comes onto their stand: a save.
//    6. No winding on once the alarm is on in the go, nor into it.
//    7. The timetable: one line an earlier self (its first step on its plate,
//       the seconds it stood there that counted), and in the last go the
//       first and the last moment the exit door is open.
//    8. Paradoxes as above; an earlier self cannot die.
//    The ways the selves help each other (each only with its things or
//    argument: a map without them plays as above; PLAN.md, "The last fight
//    lab: four ways the selves help each other"):
//    9. WAVES: the alarm brings wave 1 only. Wave k (1 < k < parts) comes at
//       the first tic, from the alarm on, plate k is pressed in the go (go
//       k: the player on it; a later go: self k by its record, not in a pale
//       stretch); so never in go 1. The last wave (parts) in the last go
//       only, the first tic the player stands in the hall (its tag). Each as
//       the alarm's (fog, awake, first target), a sound and a line; cleared
//       at each go's start with the rest. On a map with waves the timetable
//       has a line an earlier self that fired: its first and last shot.
//    10. THE SHARE: at each go's start a pale copy at each share thing, not
//       to be taken. At the alarm they become real, unless an earlier self
//       took it in its go (the first in the records): then they stay pale
//       and all go at its tic (said at the alarm; the timetable). The player
//       touching a real copy takes the item; every copy goes; the record has
//       the tic.
//    11. THE STAGGER (args[4] n > 0): an earlier self sums the damage that
//       hits it from the alarm (not its own, another self's or a player's),
//       falling by 1 a tic; at n it is staggered for 105 tics: the shots of
//       its record in them are not fired (nor later), it flickers pale with
//       the player's pain picture, the pain sound, a line the first time in
//       a go. It stands and presses its plate as its record has it.
//    12. THE LEVERS: USE works one once a go, from the alarm on (before: a
//       line); the record has the tic, and in every later go it works by
//       itself then (it is that self's: the player cannot work it). STEAM:
//       for its seconds, every 4 tics 6 damage to each living monster and
//       player on the floor within reach of its vents (never an earlier
//       self), puffs and a hiss. BREAKER: for its seconds every living
//       monster in the hall is held as it is (state, place, angle; not
//       thrust) and can be hurt and killed; sparks, the hall's light
//       flickers. Each is a timetable line of the self that works it.
//  * A COMMON PLACE (only with an AjarThirdCommon; common.zs has it in full):
//    every part goes through it on its own level, and an earlier self there
//    is really there, as at the last hall.
//    1. In go k, group k comes the first time the player (alive) stands on
//       level k: each monster in a teleport fog, awake, its first target the
//       nearest it sees of the player and the earlier selves in the place (the
//       player if none); a sound and a line. The tic is kept (comeTic[k]).
//    2. Part k's way: open in every go before k; in go k shut until group k
//       is dead (every monster of it; a dying pain elemental still lives, and
//       its lost souls are of its group): the tic is kept (doneTic[k],
//       cmDone), and the way opens then, with a line. A way with a time
//       (args[2]) opens at the first tic its group is dead AND the clock is
//       at its time or past it: dead before it, a line says once when it
//       opens and that the plate on the wall winds the clock on, and its
//       opening at the time is said too. While the time is not reached the
//       timetable has a line under the clock, "your way on opens m:ss" (or the
//       map's own words: <MAPNAME>_WAY<k> of LANGUAGE, with %s for the time).
//       The tic it opened is kept apart (cmOpen[k]; doneTic[k] stays the
//       group's, for rule 3). In a later go shut until cmOpen[k], open after
//       (as a hall's win: ThirdShutters; also when winding on).
//    3. In a later go, group k comes again, really, at comeTic[k]. From then
//       until its record leaves the place (its last tic in it), self k is
//       there: it can be shot (never harmed), monsters may go for it, it fires
//       again what the player fired there (6). At doneTic[k] whatever of group
//       k still lives dies (its death played). A pale stretch is not there.
//    4. In a go before k group k is not there; at each comer SEEN FALLEN a
//       body lies (the gallery's rule); at the start of go k the bodies go.
//    5. At each go's start the place is as at the start: the groups' monsters
//       (wherever they went), and in the place every monster, body, missile and
//       dropped thing, and the missiles of the groups and the selves anywhere
//       go; the kill counters lose them (as the last hall's).
//    6. What the player fires from group k's coming on, while in the place, is
//       written in the go's take (the last hall's record). A self fires it
//       again while it is there, AIMED AGAIN: a hitscan turned to the nearest
//       living monster of the place it sees within 15 degrees (horizontally)
//       of its angle, its pitch to the monster's middle; a missile sent at its
//       speed to such a monster near its way, else as recorded. One consumer
//       for the place and the last hall (LastSelvesFight): an event is fired at
//       its tic or dropped, never late.
//    7. The timetable: "k is in the yard m:ss to m:ss" for each earlier self
//       that was (its group's tic to its leaving).
//    8. No paradox of its own; winding on is not refused there; nothing asks
//       the selves to be there together.

class AjarThirdMark : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
}
class AjarThird : AjarThirdMark {}
class AjarThirdHall : AjarThirdMark {}
class AjarThirdPost : AjarThirdMark {}
class AjarThirdWatch : AjarThirdMark {}
class AjarThirdWin : AjarThirdMark {}
class AjarThirdLock : AjarThirdMark {}
class AjarThirdFallen : AjarThirdMark {}

// What a BURSTING post's death leaves (AjarTimeHandler.Bursts, ThirdMarks; PLAN.md, "MAP33: the wrecks and the
// scorched walls"): a scorch on the floor under the body, soot up the wall behind it, the burn spilled down its
// floor's edge, and a work floodlight beside it on a tripod (a map thing, AjarThirdLamp) toppled and burnt. Scenery only: not solid, not shot, no tid, counted
// for nothing; the recorders skip them by this class (time.zs, as AjarFigure), and a window hall neither records
// nor holds them (ThirdCounts: the level's own Ajar things).
class AjarThirdBurn : Actor
{
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+NOGRAVITY
		+NOINTERACTION
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOTELEPORT
	}
}

// The scorch: soot black, a broken edge, laid flat on the post's floor (scaled to its size by the handler).
class AjarThirdScorch : AjarThirdBurn
{
	Default { +FLATSPRITE +INVISIBLE RenderStyle "Translucent"; Alpha 1.0; }
	States { Spawn: AJ3Q C -1; Stop; }
}

// Soot up a wall: 192 wide (dense over 160) and 256 high, black at its foot, 1 off the wall's face.
class AjarThirdSoot : AjarThirdBurn
{
	Default { Height 256; +WALLSPRITE +INVISIBLE RenderStyle "Translucent"; Alpha 1.0; }
	States { Spawn: AJ3Q D -1; Stop; }
}

// The burn spilled over the edge of the post's floor: 144 wide, hanging 64 down the face below the edge, 1 off it.
class AjarThirdDrip : AjarThirdBurn
{
	Default { Height 64; +WALLSPRITE +INVISIBLE RenderStyle "Translucent"; Alpha 1.0; }
	States { Spawn: AJ3Q E -1; Stop; }
}

// A work floodlight on a tripod beside a bursting post (thing 20520, tools/map_station.py): args[0], args[1] the
// x, y of its post. Whole and lit while no body lies at the post; when one does, its wreck where it stood: the
// same floodlight toppled on its side, two legs in the air, the lens burst, burnt, dark (an upright sprite, so that
// it reads from the gantry as well as from close).
class AjarThirdLamp : AjarThirdBurn
{
	Vector3 home;               // where it stands (taken the first time it is asked: ThirdMarks may come before PostBeginPlay)
	bool homed, wrecked;

	Default { Radius 6; Height 56; }
	States
	{
	Spawn:
		AJ3Q A -1 Bright;
		Stop;
	Wreck:
		AJ3Q B -1;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (!homed) { home = pos; homed = true; }
	}

	// whole (false) or its wreck (true), where it stood
	void Wreck(bool w)
	{
		if (!homed) { home = pos; homed = true; }
		if (w == wrecked) return;
		wrecked = w;
		if (pos != home) SetOrigin(home, false);
		A_SetSize(-1, w ? 30 : 56);
		if (w) SetStateLabel("Wreck");
		else SetStateLabel("Spawn");
	}
}

// A plate on a wall: USE winds the clock on (AjarTimeHandler.ThirdWind).
class AjarThirdWind : AjarWind
{
	// its own picture (gfx_time.py): two arrowheads on to a plate with a self on it (AJW3); args[0] 1: on to
	// a shutter (AJW4: the plate by a way that opens by its time)
	States
	{
	Spawn:
		AJW3 A -1 Bright;
		Stop;
	On:
		AJW3 B -1 Bright;
		Stop;
	Shutter:
		AJW4 B -1 Bright;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Shutter");
		else SetStateLabel("On");
	}

	override bool Used(Actor user)
	{
		let h = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		let mo = PlayerPawn(user);
		if (!h || !mo || !mo.player || !h.third) return false;
		h.ThirdWind(mo);
		return true;
	}
}

// One go's record, with the stretches it wound over (pale, not lived).
class AjarThirdTake : AjarTake
{
	Array<int> paleFrom, paleTo;

	bool Pale(int t)
	{
		for (int i = 0; i < paleFrom.Size(); i++) if (t >= paleFrom[i] && t < paleTo[i]) return true;
		return false;
	}
}

extend class AjarTimeHandler
{
	const FIGHT_THIRD = 9;      // the AjarZone over the whole map (ajarthird.FIGHT)
	const WIND_LEAD = 70;       // winding on stops two seconds before a step onto a plate
	const HELD_OPEN = 1000000;  // a shutter kept open (AjarShutter.keyed)
	static int TimeDoorId(int k) { return 3310 + k; }
	static int BoxDoorId(int k) { return 3320 + k; }
	static int BoxTag(int k) { return 3330 + k; }

	bool third;                 // this map is played in goes (AjarThird)
	int tgo;                     // the go that is on, from 1 (0: not begun)
	int parts;
	int thirdLoads;             // times a saved game was loaded into this level (tests)
	transient bool thirdSeen;   // (not in a save: false on the first tic after a load)
	transient double hallMs;    // what the window halls (ThirdHalls) took this tic, in ms (MAP33's tests measure it)
	AjarThird thirdMark;
	AjarShutter exitDoor;
	int openTics;               // the exit door stays open so long after the plates
	int exitUntil;              // ... until this tic of the go
	bool exitOpened;            // it has opened in this go
	bool tdOpen;                // this go's time door has opened
	Array<AjarPlate> plates;    // plates[n - 1]: plate n

	// window halls
	Array<AjarThirdHall> halls;
	Array<AjarTrack> hTrack;    // hTrack[i]: hall i's record (from its part's go on)
	Array<int> wonTic;          // the tic of its part's go at which hall i was won (-1: not)
	Array<int> secHall;         // by sector index: the hall it is in, + 1 (0: none)
	// what is held still and unseen while a hall is played
	Array<Actor> tfz, tfzTarget;
	Array<int> tfzHall, tfzTics, tfzFlags;
	Array<double> tfzx, tfzy, tfzz, tfzvx, tfzvy, tfzvz;

	// the future seen
	Array<AjarThirdPost> posts;
	Array<Actor> postIs;        // what stands for it now: a body (AjarFigure), the monster, or none
	// what a bursting post's death leaves (ThirdMarks), by post: does it burst, its scorch (none if it does not),
	// and the tic of its part's go at which its monster died (-1: not, or not yet); the soots and the floodlights
	// with the index of their post (-1: a floodlight whose post is not in the level: whole for good)
	Array<bool> postBursts;
	Array<AjarThirdScorch> postScorch;
	Array<int> postDied;
	Array<AjarThirdSoot> soots;
	Array<int> sootPost;
	Array<AjarThirdDrip> drips;
	Array<int> dripPost;
	Array<AjarThirdLamp> lamps;
	Array<int> lampPost;
	Array<AjarThirdWatch> watches;
	Array<int> watchTic;        // the tic of this go at which the watched self comes into it (-1: never)
	Array<AjarThirdWin> winners;
	// the fallen (AjarThirdFallen): what stands for each now, as postIs (not posts: in no hall's win)
	Array<AjarThirdFallen> fallenAt;
	Array<Actor> fallenIs;
	// the lobbies (AjarThirdLock): the tic of the hall's go its outer shutter began to shut, and its inner one to open (-1: not)
	Array<AjarThirdLock> locks;
	Array<int> lockTic, lockOpen;

	// the schedule: what the earlier selves will do in this go (ThirdSchedule)
	Array<int> plFrom, plTo, plSelf;    // the spans an earlier self stands on its plate
	int heldLast;               // the last tic at which plates 1..go-1 are all held by earlier selves
	Array<AjarThirdWind> winds; // the plates on walls that wind the clock on
	int windSaid;               // the tic of this go at which the wind plate was told of (-1: not yet; ThirdWindHint)
	int windSays;               // how often it was told of in this go (the tests: once)
	Array<int> heldFrom, heldTo;        // the spans they are
	Array<string> tLine;        // the timetable's lines, and their colours (Font.CR_*)
	Array<int> tColor;

	// --- the map ------------------------------------------------------------------
	// WorldLoaded (time.zs), a new level: is it played in goes?
	void ThirdLoaded()
	{
		thirdMark = AjarThird(ThinkerIterator.Create("AjarThird").Next());
		if (!thirdMark) return;
		third = true;
		fight = FIGHT_THIRD;
		openTics = 35 * (thirdMark.args[2] ? thirdMark.args[2] : 10);
		exitDoor = FindShutter(thirdMark.args[0]);
		for (parts = 1; level.CreateSectorTagIterator(BoxTag(parts + 1)).Next() >= 0; parts++) {}
		let pi = ThinkerIterator.Create("AjarPlate");
		AjarPlate p;
		while (p = AjarPlate(pi.Next()))
		{
			int n = p.args[3];
			if (n < 1) continue;
			while (plates.Size() < n) plates.Push(null);
			plates[n - 1] = p;
		}
		for (int i = 0; i < level.sectors.Size(); i++) secHall.Push(0);
		let hi = ThinkerIterator.Create("AjarThirdHall");
		AjarThirdHall hl;
		while (hl = AjarThirdHall(hi.Next()))
		{
			halls.Push(hl); hTrack.Push(null); wonTic.Push(-1);
			for (int t = 2; t <= 3; t++)
			{
				if (!hl.args[t]) continue;
				let it = level.CreateSectorTagIterator(hl.args[t]);
				int s;
				while ((s = it.Next()) >= 0) secHall[s] = halls.Size();
			}
		}
		let ri = ThinkerIterator.Create("AjarThirdPost");
		AjarThirdPost ps;
		while (ps = AjarThirdPost(ri.Next())) { posts.Push(ps); postIs.Push(null); }
		ThirdBurnLoaded();
		let fi = ThinkerIterator.Create("AjarThirdFallen");
		AjarThirdFallen fl;
		while (fl = AjarThirdFallen(fi.Next())) { fallenAt.Push(fl); fallenIs.Push(null); }
		let wi = ThinkerIterator.Create("AjarThirdWatch");
		AjarThirdWatch w;
		while (w = AjarThirdWatch(wi.Next())) { watches.Push(w); watchTic.Push(-1); }
		let wpi = ThinkerIterator.Create("AjarThirdWind");
		AjarThirdWind wp;
		while (wp = AjarThirdWind(wpi.Next())) winds.Push(wp);
		let ni = ThinkerIterator.Create("AjarThirdWin");
		AjarThirdWin wn;
		while (wn = AjarThirdWin(ni.Next())) winners.Push(wn);
		// a lobby: its inner shutter's sector is in the hall (the lobby is, by the hall's second tag)
		let li = ThinkerIterator.Create("AjarThirdLock");
		AjarThirdLock lk;
		while (lk = AjarThirdLock(li.Next()))
		{
			locks.Push(lk); lockTic.Push(-1); lockOpen.Push(-1);
			int hx = HallIx(lk.args[0]);
			if (hx < 0 || !lk.args[2]) continue;
			let it = level.CreateSectorTagIterator(lk.args[2]);
			int s;
			while ((s = it.Next()) >= 0) secHall[s] = hx + 1;
		}
		let h = Doors();
		for (int k = 1; k <= parts; k++) { h.Link(TimeDoorId(k), 0, TIME_TEX); h.Link(BoxDoorId(k), 0, TIME_TEX); }
		LastLoaded();               // last.zs: a last hall?
		CommonLoaded();             // common.zs: a common place?
		GantryLoaded();             // gantry.zs: a hall's second wave?
		PairLoaded();               // bars.zs: a Pair behind bars at the start?
	}

	clearscope static string ThirdClock(int t) { return String.Format("%d:%02d", t / 35 / 60, t / 35 % 60); }

	// The hall (index) of hall number n, or -1.
	int HallIx(int n)
	{
		for (int i = 0; i < halls.Size(); i++) if (halls[i].args[0] == n) return i;
		return -1;
	}

	int HallAt(Vector2 p) { return secHall[level.PointInSector(p).Index()] - 1; }

	bool SecTagged(Vector2 p, int tag)
	{
		if (!tag) return false;
		let it = level.CreateSectorTagIterator(tag);
		int s, at = level.PointInSector(p).Index();
		while ((s = it.Next()) >= 0) if (s == at) return true;
		return false;
	}

	// Which box the player is in (0: none).
	int BoxOf(Actor mo)
	{
		for (int k = 2; k <= parts; k++) if (SecTagged(mo.pos.xy, BoxTag(k))) return k;
		return 0;
	}

	// --- the tic ------------------------------------------------------------------
	void ThirdTick(PlayerPawn mo)
	{
		if (!thirdSeen) { thirdSeen = true; if (tgo) thirdLoads++; }
		if (paradox) { ParadoxTick(mo); ThirdTests(mo); return; }
		if (!tgo) ThirdBegin(mo);
		if (tgo < parts && mo.health > 0 && BoxOf(mo) == tgo + 1) ThirdNextGo(mo);
		GoWatch(ot);                // goes.zs: what the player did to doors, in this go's log
		ThirdRecordSelf(mo);
		ThirdSelves();
		GhostDoors();               // goes.zs: the earlier selves do again what they did to doors
		GantryTick(mo);             // gantry.zs: a hall's second wave
		PairTick(mo);               // bars.zs: the Pair behind bars at the start
		CommonTick(mo);             // common.zs: the common place's fights
		LastTick(mo);               // last.zs: the last hall's fight
		ThirdTouch(mo);
		if (!paradox)
		{
			double t0 = MSTimeF();
			ThirdHalls();
			hallMs = MSTimeF() - t0;
			ThirdHold();
			ThirdFuture(mo);
			ThirdMarks();
		}
		if (!paradox)
		{
			ThirdShutters(false);
			ThirdEnd(mo);
			if (!paradox) ThirdWindHint(mo);
		}
		ThirdTests(mo);
		if (!paradox) ot++;
	}

	// The first go begins (the level's first tic).
	void ThirdBegin(PlayerPawn mo)
	{
		tgo = 1;
		ot = 0;
		DoorBegin();                // timedoor.zs: every door as it is at the start
		dHold.Clear();
		for (int i = 0; i < dDoor.Size(); i++) dHold.Push(-1);
		takes.Clear(); logs.Clear(); ghosts.Clear(); parted.Clear();
		takes.Push(new("AjarThirdTake")); logs.Push(new("AjarGoLog"));
		slotCls.Clear();
		GantryBegin(mo);            // gantry.zs
		PairBegin(mo);              // bars.zs
		ThirdHallsBegin();
		ThirdPosts();
		ThirdMarks();
		ThirdFallenBegin();
		ThirdShutters(true);
		ThirdExitShut();
		LastBegin(mo);              // last.zs
		CommonBegin(mo);            // common.zs
		ThirdSchedule();
		Say(ThirdWords(1, String.Format("Go 1 of %d. Your part ends at plate 1; a door with a clock\non it leads to before, into the start of the next part.", parts)));
		LevelLocals.MakeAutoSave();
	}

	// Through time door `go`: box go + 1, the start of the next go.
	void ThirdNextGo(PlayerPawn mo)
	{
		GoWatch(ot);                // (the last of what was done)
		let h = Doors();
		AjarDoor had = h.carried;
		// the halls as they are, before they are played again
		DropAllHallPuppets();
		for (int i = 0; i < halls.Size(); i++) ThirdUnfreeze(i);
		DropGhosts();
		FirstDoors();               // plate.zs: every door touched is as it was at the start
		for (int i = 0; i < logs.Size(); i++) { logs[i].next = 0; logs[i].pNext = 0; logs[i].kNext = 0; logs[i].broken.Clear(); }
		takes.Push(new("AjarThirdTake")); logs.Push(new("AjarGoLog"));
		parted.Clear();
		tgo++;
		ot = 0;
		GantryBegin(mo);            // gantry.zs
		PairBegin(mo);              // bars.zs
		ThirdHallsBegin();
		ThirdPosts();
		ThirdMarks();
		ThirdFallenBegin();
		ThirdShutters(true);
		ThirdExitShut();
		LastBegin(mo);              // last.zs
		CommonBegin(mo);            // common.zs
		ThirdSchedule();
		ThirdClearDoor(mo);
		mo.A_SetBlend("white", 1.0, 40);
		mo.A_StartSound("misc/teleport", CHAN_AUTO);
		string door = had ? "\nThe " .. had.Label() .. " door does not come through: it is where it was." : "";
		string last = tgo < parts ? "" : lastMark ? "\nThe way out is the door across the last hall: open while every plate\nis held, and ten seconds more."
			: "\nThe way out is the door in the last room: open while every plate\nis stood on, and ten seconds more.";
		Say(ThirdWords(tgo, String.Format("Go %d of %d. It is the start again: through the glass your earlier\nself sets off. This room's only way out is your own part.", tgo, parts)) .. last .. door);
		LevelLocals.MakeAutoSave();
	}

	// What is said at the start of go k: the map's own words if its LANGUAGE has
	// <MAPNAME>_GO<k> (MAP33: where the player is and what the go is for), else `plain`.
	static string ThirdWords(int k, string plain)
	{
		string key = String.Format("%s_GO%d", level.mapname.MakeUpper(), k);
		string s = StringTable.Localize("$" .. key);
		return s == key || s == "" ? plain : s;
	}

	// The player comes out of the box's door a few units past its line, which
	// leads nowhere and is solid: they would be stuck in it. A step on, clear of it.
	void ThirdClearDoor(PlayerPawn mo)
	{
		let it = level.CreateLineIdIterator(BoxDoorId(tgo));
		int li = it.Next();
		if (li < 0) return;
		Line l = level.lines[li];
		Vector2 mid = l.v1.p + l.delta / 2, n = (l.delta.y, -l.delta.x).Unit();
		double d = (mo.pos.xy - mid) dot n;
		if (d < 0) { n = -n; d = -d; }
		if (d > mo.radius) return;
		mo.SetOrigin((mo.pos.xy + n * (mo.radius + 1 - d), mo.pos.z), false);
	}

	void ThirdExitShut()
	{
		windSaid = -1;
		windSays = 0;
		exitUntil = 0;
		exitOpened = false;
		tdOpen = false;
		if (exitDoor) { exitDoor.keyed = 0; exitDoor.ShutNow(); }
		let h = Doors();
		for (int k = 1; k <= parts; k++) h.Link(TimeDoorId(k), 0, TIME_TEX);
	}

	// --- earlier selves ---------------------------------------------------------------
	void ThirdRecordSelf(PlayerPawn mo)
	{
		AjarTake t = takes[takes.Size() - 1];
		t.x.Push(mo.pos.x); t.y.Push(mo.pos.y); t.z.Push(mo.pos.z); t.ang.Push(mo.angle); t.pit.Push(mo.pitch);
		t.sf.Push((int(mo.sprite) << 8) | (mo.frame & 127));
	}

	static bool PaleAt(AjarTake t, int j)
	{
		let tt = AjarThirdTake(t);
		return tt && tt.Pale(j);
	}

	void ThirdSelves()
	{
		static const string colours[] = { "AjarSelf1", "AjarSelf2", "AjarSelf3" };
		for (int i = 0; i < takes.Size() - 1; i++)
		{
			while (ghosts.Size() <= i) ghosts.Push(null);
			AjarTake t = takes[i];
			AjarGhost g = ghosts[i];
			if (ot >= t.x.Size())
			{
				// its go is over: it went through its time door
				if (g) g.Destroy();
				ghosts[i] = null;
				continue;
			}
			Vector3 p = (t.x[ot], t.y[ot], t.z[ot]);
			if (!g)
			{
				g = AjarGhost(Actor.Spawn(lastMark || commonMark ? "AjarLastSelf" : "AjarGhost", p));     // (last.zs; common.zs)
				g.bShootable = false;
				g.A_SetTranslation(colours[min(i, 2)]);
				ghosts[i] = g;
			}
			g.SetOrigin(p, true);
			g.angle = t.ang[ot];
			g.pitch = t.pit[ot];
			g.sprite = t.sf[ot] >> 8;
			g.frame = t.sf[ot] & 127;
			// a stretch it wound over: pale, and nobody (no plate) feels it
			bool pale = PaleAt(t, ot);
			g.A_SetRenderStyle(pale ? PALE_ALPHA : 1.0, pale ? STYLE_Translucent : STYLE_Normal);
			g.health = pale ? 0 : g.SpawnHealth();
		}
	}

	// Touching an earlier self (paradox.zs's rule; not to be had in THIRD, whose parts are apart).
	void ThirdTouch(PlayerPawn mo)
	{
		if (mo.health <= 0) return;
		for (int i = 0; i < takes.Size() - 1 && i < ghosts.Size(); i++)
		{
			while (parted.Size() <= i) parted.Push(false);
			AjarGhost g = ghosts[i];
			if (!g || ot >= takes[i].x.Size()) continue;
			if (PaleAt(takes[i], ot)) { parted[i] = false; continue; }
			if (!Touching(mo, g)) { parted[i] = true; continue; }
			if (!parted[i]) continue;
			EndUniverse(mo, i);
			return;
		}
	}

	// --- window halls ------------------------------------------------------------------
	// A go begins: the hall of its part is recorded from now; the halls of
	// earlier parts are played from their records' start, their real things
	// held still and unseen until then.
	void ThirdHallsBegin()
	{
		hallOwn.Clear(); hallOwnOf.Clear();
		for (int i = 0; i < halls.Size(); i++)
		{
			int part = halls[i].args[1];
			if (part == tgo)
			{
				hTrack[i] = new("AjarTrack");
				hTrack[i].box = 100 + i;
				wonTic[i] = -1;
				for (int p = 0; p < posts.Size(); p++) if (HallIx(posts[p].args[0]) == i) postDied[p] = -1;
				for (int k = 0; k < locks.Size(); k++) if (HallIx(locks[k].args[0]) == i) { lockTic[k] = -1; lockOpen[k] = -1; }
			}
			else if (part < tgo && hTrack[i]) ThirdFreezeHall(i);
		}
	}

	// What a window hall records and, while it is played, holds unseen.
	bool ThirdCounts(Actor a)
	{
		if (!a || a.player || a is "AjarGhost" || a is "AjarEcho" || a.bInvisible) return false;
		let inv = Inventory(a);
		if (inv) return !inv.owner;
		if (a.bIsMonster || a.bMissile || a.bCorpse) return true;
		if (!a.bNoBlockmap) return false;
		String n = a.GetClassName();
		return !(n.Left(4) ~== "Ajar");      // the level's own things: plates, doors, figures, zones, the paradox's
	}

	void ThirdHalls()
	{
		bool rec = false;
		for (int i = 0; i < halls.Size(); i++)
		{
			AjarTrack tr = hTrack[i];
			if (!tr) continue;
			int part = halls[i].args[1];
			if (part == tgo) { rec = true; continue; }
			if (part > tgo) continue;
			int n = tr.first.Size();
			if (ot < n) PlayBack(tr, ot);           // time.zs
			else if (ot == n) { DropPuppets(tr.box); ThirdUnfreeze(i); }
		}
		if (rec) RecordHalls();
	}

	// time.zs's Record, for every hall that is being recorded, in one pass.
	void RecordHalls()
	{
		for (int i = 0; i < halls.Size(); i++)
		{
			AjarTrack tr = hTrack[i];
			if (!tr || halls[i].args[1] != tgo) continue;
			tr.first.Push(tr.slot.Size());
			for (int j = 0; j < tr.live.Size(); j++) tr.liveSeen[j] = 0;
		}
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			int hi = HallAt(a.pos.xy);
			if (hi < 0 || halls[hi].args[1] != tgo || !hTrack[hi] || !ThirdCounts(a)) continue;
			AjarTrack tr = hTrack[hi];
			int f = (int(a.sprite) << 8) | (a.frame & 127) | ((a.bBright || (a.CurState && a.CurState.bFullbright)) ? 128 : 0);
			int i = tr.live.Find(a);
			if (i == tr.live.Size())
			{
				slotCls.Push(a.GetClass());
				tr.live.Push(a); tr.liveSlot.Push(slotCls.Size() - 1); tr.liveSf.Push(-1); tr.liveSeen.Push(1);
				tr.lx.Push(0); tr.ly.Push(0); tr.lz.Push(0); tr.la.Push(0);
			}
			tr.liveSeen[i] = 1;
			if (tr.liveSf[i] == f && tr.lx[i] == a.pos.x && tr.ly[i] == a.pos.y && tr.lz[i] == a.pos.z && tr.la[i] == a.angle) continue;
			tr.liveSf[i] = f; tr.lx[i] = a.pos.x; tr.ly[i] = a.pos.y; tr.lz[i] = a.pos.z; tr.la[i] = a.angle;
			tr.Put(tr.liveSlot[i], f, a.pos, a.angle);
		}
		for (int h = 0; h < halls.Size(); h++)
		{
			AjarTrack tr = hTrack[h];
			if (!tr || halls[h].args[1] != tgo) continue;
			for (int i = tr.live.Size() - 1; i >= 0; i--)
			{
				if (tr.liveSeen[i]) continue;
				tr.Put(tr.liveSlot[i], -1, (0, 0, 0), 0);
				tr.live.Delete(i); tr.liveSlot.Delete(i); tr.liveSf.Delete(i); tr.liveSeen.Delete(i);
				tr.lx.Delete(i); tr.ly.Delete(i); tr.lz.Delete(i); tr.la.Delete(i);
			}
		}
	}

	// The puppets of a played hall as its record has them at tic `to`, from `from` (winding).
	void HallPuppetsAt(AjarTrack tr, int from, int to)
	{
		int s = tr.first.Size();
		int a = from < s ? tr.first[from] : tr.slot.Size();
		int b = to < s ? tr.first[to] : tr.slot.Size();
		Array<int> last;
		for (int i = 0; i < slotCls.Size(); i++) last.Push(-1);
		for (int r = a; r < b; r++) last[tr.slot[r]] = r;
		for (int i = 0; i < last.Size(); i++) if (last[i] >= 0) Puppet(tr, last[i]);
	}

	void DropAllHallPuppets()
	{
		for (int i = 0; i < halls.Size(); i++) DropPuppets(100 + i);
	}

	void ThirdFreezeHall(int h)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (HallAt(a.pos.xy) != h || !ThirdCounts(a) || tfz.Find(a) < tfz.Size()) continue;
			tfz.Push(a); tfzHall.Push(h); tfzTarget.Push(a.target); tfzTics.Push(a.tics);
			tfzFlags.Push((a.bSkullFly ? 1 : 0) | (a.bShootable ? 2 : 0) | (a.bSolid ? 4 : 0));
			tfzx.Push(a.pos.x); tfzy.Push(a.pos.y); tfzz.Push(a.pos.z);
			tfzvx.Push(a.vel.x); tfzvy.Push(a.vel.y); tfzvz.Push(a.vel.z);
			a.tics = -1;
			a.bSkullFly = false;
			a.bShootable = false;
			a.bSolid = false;
			a.bInvisible = true;
		}
		ThirdHold();
	}

	// Held: no state runs (tics -1), and nothing moves it.
	void ThirdHold()
	{
		for (int i = 0; i < tfz.Size(); i++)
		{
			Actor a = tfz[i];
			if (!a) continue;
			a.vel = (0, 0, 0);
			a.target = null;
			if (a.pos.x != tfzx[i] || a.pos.y != tfzy[i] || a.pos.z != tfzz[i]) a.SetOrigin((tfzx[i], tfzy[i], tfzz[i]), false);
		}
	}

	void ThirdUnfreeze(int h)
	{
		for (int i = tfz.Size() - 1; i >= 0; i--)
		{
			if (tfzHall[i] != h) continue;
			Actor a = tfz[i];
			if (a)
			{
				a.SetOrigin((tfzx[i], tfzy[i], tfzz[i]), false);
				a.bInvisible = false;
				a.tics = tfzTics[i];
				a.vel = (tfzvx[i], tfzvy[i], tfzvz[i]);
				a.target = tfzTarget[i];
				a.bSkullFly = (tfzFlags[i] & 1) != 0;
				a.bShootable = (tfzFlags[i] & 2) != 0;
				a.bSolid = (tfzFlags[i] & 4) != 0;
			}
			tfz.Delete(i); tfzHall.Delete(i); tfzTarget.Delete(i); tfzTics.Delete(i); tfzFlags.Delete(i);
			tfzx.Delete(i); tfzy.Delete(i); tfzz.Delete(i); tfzvx.Delete(i); tfzvy.Delete(i); tfzvz.Delete(i);
		}
	}

	// --- the future seen --------------------------------------------------------------
	// Does a monster of this class leave a body (its death ends in a picture that stays)?
	static bool LeavesBody(class<Actor> cls)
	{
		if (!cls) return false;
		State st = GetDefaultByType(cls).FindState("Death");
		for (int n = 0; st && n < 60; n++)
		{
			if (st.tics == -1) return st.sprite != Actor.GetSpriteIndex("TNT1");
			st = st.NextState;
		}
		return false;
	}

	// Does a monster of this class burst when it dies (its fuel tanks, its plasma cells: a mancubus, an arachnotron,
	// a spider mastermind, a cyberdemon, or a class made from one)? Its post's death leaves marks (ThirdMarks).
	static bool Bursts(class<Actor> cls)
	{
		if (!cls) return false;
		let d = GetDefaultByType(cls);
		return d is "Fatso" || d is "Arachnotron" || d is "SpiderMastermind" || d is "Cyberdemon";
	}

	const SCORCH_PX = 64;       // the scorch picture's radius (AJ3QC: 128 across, its broken edge within it)
	const SCORCH_EDGE = 8;      // a scorch keeps so far inside its floor's edge
	const SOOT_TRACE_Z = 128;   // the trace to a soot's wall runs so far under the ceiling at the post (over every floor)
	const SOOT_REACH = 2048;    // and finds its face within so far

	// The level is loaded: for each post that bursts and leaves a body, its scorch, three times the monster's radius
	// across or as much of it as its own floor holds (ScorchRadius); its soot, up the first wall face in each
	// direction its thing names (args[2]: bit 0 east, 1 north, 2 west, 3 south; shifted along the face by args[3]),
	// found by a trace high over the floors, its foot at the face's lowest solid part there; the burn down its
	// floor's edge (args[4]: 4 d + k); and the floodlights (AjarThirdLamp) matched to their posts by args[0],
	// args[1]. All hidden or whole until ThirdMarks says otherwise.
	void ThirdBurnLoaded()
	{
		for (int i = 0; i < posts.Size(); i++)
		{
			AjarThirdPost p = posts[i];
			class<Actor> cls = AjarHandler.AmbushClass(p.args[1]);
			bool b = Bursts(cls) && LeavesBody(cls);
			postBursts.Push(b); postDied.Push(-1); postScorch.Push(null);
			if (!b) continue;
			double fz = level.PointInSector(p.pos.xy).floorplane.ZAtPoint(p.pos.xy);
			double r = ScorchRadius(p.pos.xy, fz, 1.5 * GetDefaultByType(cls).radius);
			let s = AjarThirdScorch(Actor.Spawn("AjarThirdScorch", (p.pos.xy, fz + 1)));
			if (!s) continue;
			s.angle = (int(p.pos.x) * 7 + int(p.pos.y) * 13) % 360;      // (turned by its place: the same in every run)
			s.scale = (r / SCORCH_PX, r / SCORCH_PX);
			postScorch[i] = s;
			for (int k = 0; k < 4; k++)
			{
				if (!(p.args[2] & (1 << k))) continue;
				Vector2 dir = (cos(90 * k), sin(90 * k)), left = (-dir.y, dir.x);
				Vector2 from = p.pos.xy + left * p.args[3];
				double tz = level.PointInSector(from).ceilingplane.ZAtPoint(from) - SOOT_TRACE_Z;
				let t = AjarThirdSoot(Actor.Spawn("AjarThirdSoot", (from, tz)));
				if (!t) continue;
				FLineTraceData d;
				t.LineTrace(90 * k, SOOT_REACH, 0, TRF_THRUACTORS, 0, 0, 0, d);
				if (d.HitType != TRACE_HitWall || !d.HitLine) { t.Destroy(); continue; }
				Vector2 at = d.HitLocation.xy - dir;
				// its foot: the lowest solid part of the face there (an upper part: the far side's ceiling), not under
				// the post's floor
				double foot = level.PointInSector(at).floorplane.ZAtPoint(at);
				Line hl = d.HitLine;
				if (hl.frontsector && hl.backsector)
				{
					// (a two-sided line, hit over its opening: the face from the opening's top up)
					Vector2 h = d.HitLocation.xy;
					double top = min(hl.frontsector.ceilingplane.ZAtPoint(h), hl.backsector.ceilingplane.ZAtPoint(h));
					if (top < d.HitLocation.z) foot = max(foot, top);
				}
				t.SetOrigin((at, max(foot, fz)), false);
				t.angle = 90 * k + 180;
				soots.Push(t); sootPost.Push(i);
			}
			if (p.args[4] > 0)
			{
				int k = p.args[4] % 4;
				Vector2 dir = (cos(90 * k), sin(90 * k));
				let e = AjarThirdDrip(Actor.Spawn("AjarThirdDrip", (p.pos.xy + dir * (p.args[4] / 4 + 1), fz - 64)));
				if (e) { e.angle = 90 * k; drips.Push(e); dripPost.Push(i); }
			}
		}
		let li = ThinkerIterator.Create("AjarThirdLamp");
		AjarThirdLamp l;
		while (l = AjarThirdLamp(li.Next()))
		{
			int at = -1;
			for (int i = 0; i < posts.Size(); i++) if (posts[i].pos.x == l.args[0] && posts[i].pos.y == l.args[1]) at = i;
			lamps.Push(l); lampPost.Push(at);
		}
	}

	// The radius of a scorch at p on a floor at fz: r, or less (by 8) until the floor round it, out to r + SCORCH_EDGE,
	// is all at fz (it must not hang over a casing's edge, a pit's rim or a step).
	static double ScorchRadius(Vector2 p, double fz, double r)
	{
		for (; r > 24; r -= 8)
		{
			bool ok = true;
			for (int a = 0; a < 360 && ok; a += 10)
				for (int k = 0; k < 3 && ok; k++)
				{
					double dd = k == 0 ? r + SCORCH_EDGE : k == 1 ? r * 0.66 : r * 0.33;
					Vector2 q = p + (cos(a), sin(a)) * dd;
					if (level.PointInSector(q).floorplane.ZAtPoint(q) != fz) ok = false;
				}
			if (ok) return r;
		}
		return r;
	}

	// Each tic, at each go's start and after winding on: the marks of each bursting post are there exactly when its
	// body lies there. In a go before its hall's part: from the start, with the body (AjarFigure). In the part's go:
	// from the tic its monster is dead (postDied, kept). In a later go: from that tic of the clock on, when the
	// hall's record shows it die (the record is written at the same tic: ThirdHalls).
	void ThirdMarks()
	{
		for (int i = 0; i < posts.Size(); i++)
		{
			if (!postBursts[i]) continue;
			int hi = HallIx(posts[i].args[0]);
			int part = hi >= 0 ? halls[hi].args[1] : 0;
			Actor m = postIs[i];
			if (tgo == part && postDied[i] < 0 && m && m.bIsMonster && m.health <= 0) postDied[i] = ot;
			bool lies = tgo < part ? m is "AjarFigure" : postDied[i] >= 0 && (tgo == part || ot >= postDied[i]);
			ShowMarks(i, lies);
		}
	}

	void ShowMarks(int i, bool on)
	{
		if (postScorch[i]) postScorch[i].bInvisible = !on;
		for (int k = 0; k < soots.Size(); k++) if (sootPost[k] == i && soots[k]) soots[k].bInvisible = !on;
		for (int k = 0; k < drips.Size(); k++) if (dripPost[k] == i && drips[k]) drips[k].bInvisible = !on;
		for (int k = 0; k < lamps.Size(); k++) if (lampPost[k] == i && lamps[k]) lamps[k].Wreck(on);
	}

	// A go begins: what stands at each post.
	void ThirdPosts()
	{
		for (int i = 0; i < posts.Size(); i++)
		{
			AjarThirdPost p = posts[i];
			int hi = HallIx(p.args[0]);
			int part = hi >= 0 ? halls[hi].args[1] : 0;
			class<Actor> cls = AjarHandler.AmbushClass(p.args[1]);
			if (tgo < part)
			{
				// its body, as it will lie
				if (postIs[i] || !LeavesBody(cls)) continue;
				Actor f = Actor.Spawn("AjarFigure", p.pos);
				if (!f) continue;
				f.args[0] = 2; f.args[1] = p.args[1];
				f.angle = p.angle;
				postIs[i] = f;
			}
			else if (tgo == part)
			{
				if (postIs[i] && postIs[i] is "AjarFigure") postIs[i].Destroy();
				postIs[i] = null;
				if (!cls) continue;
				Vector3 at = (p.pos.xy, level.PointInSector(p.pos.xy).floorplane.ZAtPoint(p.pos.xy));
				Actor m = Actor.Spawn(cls, at, ALLOW_REPLACE);
				if (!m) continue;
				m.angle = p.angle;
				m.bAmbush = true;           // idle at its post: it wakes when it sees the player
				m.target = null;
				postIs[i] = m;
			}
			else postIs[i] = null;          // its hall's record shows it now
		}
	}

	// A go begins: what lies or stands at each fallen thing (AjarThirdFallen; the head's rules).
	void ThirdFallenBegin()
	{
		for (int i = 0; i < fallenAt.Size(); i++)
		{
			AjarThirdFallen p = fallenAt[i];
			int part = p.args[0];
			class<Actor> cls = AjarHandler.AmbushClass(p.args[1]);
			if (tgo < part)
			{
				// its body, as that go will leave it
				if (fallenIs[i] || !LeavesBody(cls)) continue;
				Actor f = Actor.Spawn("AjarFigure", p.pos);
				if (!f) continue;
				f.args[0] = 2; f.args[1] = p.args[1];
				f.angle = p.angle;
				fallenIs[i] = f;
			}
			else if (tgo == part)
			{
				if (fallenIs[i] && fallenIs[i] is "AjarFigure") fallenIs[i].Destroy();
				fallenIs[i] = null;
				if (!cls) continue;
				Vector3 at = (p.pos.xy, level.PointInSector(p.pos.xy).floorplane.ZAtPoint(p.pos.xy));
				Actor m = Actor.Spawn(cls, at, ALLOW_REPLACE);
				if (!m) continue;
				m.angle = p.angle;
				m.target = null;            // (not in ambush: an ordinary monster of its place, it may wake at a sound)
				fallenIs[i] = m;
			}
			// a later go: what its go left is what is there
		}
	}

	// The hall of the go that is on: is it won?
	void ThirdFuture(PlayerPawn mo)
	{
		for (int i = 0; i < halls.Size(); i++)
		{
			if (halls[i].args[1] != tgo || wonTic[i] >= 0) continue;
			bool any = false, alive = false;
			for (int p = 0; p < posts.Size(); p++)
			{
				if (HallIx(posts[p].args[0]) != i) continue;
				any = true;
				Actor m = postIs[p];
				if (m && m.bIsMonster && m.health > 0) alive = true;
			}
			if (!any && !HasWinner(i)) continue;
			bool lives = HallLives(i);              // (every tic: it follows the hall's monsters)
			if (alive || lives) continue;
			wonTic[i] = ot;
			string gw = GantryWon(i);               // (gantry.zs: its second wave is still to come)
			Say(gw != "" ? gw : any ? "The hall is won: the shutters it held shut open." : "Nothing lives here any more: the way on opens.");
		}
		// a watched self comes into its place while the hall is not won
		for (int w = 0; w < watches.Size(); w++)
		{
			AjarThirdWatch wt = watches[w];
			int hi = HallIx(wt.args[1]), s = wt.args[2] - 1;
			if (GantryOn() && w == gwW) continue;       // (gantry.zs: it brings the hall's second wave instead)
			if (hi < 0 || halls[hi].args[1] != tgo || wonTic[hi] >= 0 || s < 0 || s >= takes.Size() - 1) continue;
			if (watchTic[w] < 0 || ot < watchTic[w] || s >= ghosts.Size() || !ghosts[s]) continue;
			EndUniverse(mo, s, String.Format("Your earlier self came onto the gantry at %s,\nand then everything in the hall below was dead. Here it is not.",
				ThirdClock(watchTic[w])), true);
			return;
		}
	}

	// Does a shutter open on hall h's win (an AjarThirdWin names it, or it has a lobby)?
	bool HasWinner(int h)
	{
		for (int i = 0; i < winners.Size(); i++) if (HallIx(winners[i].args[0]) == h) return true;
		for (int i = 0; i < locks.Size(); i++) if (HallIx(locks[i].args[0]) == h) return true;
		return false;
	}

	// Does anything of hall h live? Its monsters are followed wherever they go
	// (hallOwn: a lost soul that flew out of the hall still lives for its win),
	// and a pain elemental that is dying still counts: its lost souls are to
	// come (it leaves no body, so it is gone when it is done). Without both a
	// hall was won and then alive again (THIRD MODE=3, about one run in two
	// once the tic's random numbers fell otherwise).
	Array<Actor> hallOwn;
	Array<int> hallOwnOf;
	bool HallLives(int h)
	{
		bool lives = false;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || HallAt(a.pos.xy) != h || gwMon.Find(a) < gwMon.Size()) continue;     // (its second wave holds nothing: gantry.zs)
			if (a.health > 0)
			{
				lives = true;
				if (hallOwn.Find(a) == hallOwn.Size()) { hallOwn.Push(a); hallOwnOf.Push(h); }
			}
			else if (a is "PainElemental") lives = true;
		}
		for (int i = hallOwn.Size() - 1; i >= 0; i--)
		{
			if (!hallOwn[i] || hallOwn[i].health <= 0) { hallOwn.Delete(i); hallOwnOf.Delete(i); continue; }
			if (hallOwnOf[i] == h) lives = true;
		}
		return lives;
	}

	// The shutters a hall's win opens: open before its go, shut in it until
	// the win, and in a later go as they were then. `now`: at once.
	void ThirdShutters(bool now)
	{
		for (int i = 0; i < winners.Size(); i++)
		{
			int hi = HallIx(winners[i].args[0]);
			AjarShutter s = FindShutter(winners[i].args[1]);
			if (hi < 0 || !s) continue;
			int part = halls[hi].args[1];
			bool want = winners[i].args[2] == 2 ? GantryStores(hi) : winners[i].args[2] == 1 || tgo < part || (tgo == part && wonTic[hi] >= 0) || (tgo > part && wonTic[hi] >= 0 && ot >= wonTic[hi]);
			HoldShutter(s, want, now);
		}
		ThirdLocks(now);
		CommonWays(now);            // common.zs: the ways on from its levels
		PairShutter(now);           // bars.zs: the locker
	}

	// A shutter kept open (or shut) by the halls' rules; `now`: at once.
	void HoldShutter(AjarShutter s, bool open, bool now)
	{
		s.keyed = open ? HELD_OPEN : 0;
		if (!now) return;
		s.Know();
		if (open) { s.want = true; s.Move(s.High()); }
		else s.ShutNow();
	}

	// The lobbies (AjarThirdLock; the head's rules). In the hall's go (not `now`) the player standing in the
	// lobby clear of the outer shutter locks it; the inner opens once the outer is shut.
	void ThirdLocks(bool now)
	{
		for (int i = 0; i < locks.Size(); i++)
		{
			AjarThirdLock lk = locks[i];
			int hi = HallIx(lk.args[0]);
			AjarShutter o = FindShutter(lk.args[1]), n = FindShutter(lk.args[2]);
			if (hi < 0 || !o || !n) continue;
			int part = halls[hi].args[1];
			bool won = wonTic[hi] >= 0, outer, inner;
			if (tgo < part) { outer = true; inner = false; }
			else if (tgo == part)
			{
				if (!now && !won && lockTic[i] < 0 && InLobby(lk, o)) lockTic[i] = ot;
				if (!now && lockTic[i] >= 0 && lockOpen[i] < 0 && o.IsShut()) lockOpen[i] = ot;
				outer = won || lockTic[i] < 0;
				inner = won || lockOpen[i] >= 0;
			}
			else
			{
				bool w = won && ot >= wonTic[hi];
				outer = w || lockTic[i] < 0 || ot < lockTic[i];
				inner = w || (lockOpen[i] >= 0 && ot >= lockOpen[i]);
			}
			HoldShutter(o, outer, now);
			HoldShutter(n, inner, now);
		}
	}

	// Is the player (alive) in the lobby, clear of its outer shutter?
	bool InLobby(AjarThirdLock lk, AjarShutter o)
	{
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || !SecTagged(mo.pos.xy, lk.args[3])) return false;
		o.Know();
		double r = mo.radius;
		return mo.pos.x + r <= o.x1 || mo.pos.x - r >= o.x2 || mo.pos.y + r <= o.y1 || mo.pos.y - r >= o.y2;
	}

	// --- the end -------------------------------------------------------------------
	bool Through(Actor mo) { return thirdMark && SecTagged(mo.pos.xy, thirdMark.args[1]); }

	bool PlatesHeld(int upTo)
	{
		for (int n = 1; n <= upTo; n++) if (n > plates.Size() || !plates[n - 1] || !plates[n - 1].pressed) return false;
		return true;
	}

	void ThirdEnd(PlayerPawn mo)
	{
		// the exit door: open while every plate is pressed, and openTics more
		if (PlatesHeld(parts - 1))
		{
			exitOpened = true;
			exitUntil = ot + openTics;
		}
		if (exitDoor) exitDoor.keyed = max(0, exitUntil - ot);
		// this go's time door: once the player stands on its plate while the earlier ones are pressed
		// (a map with a last hall: by the sum, last.zs's LastPlates)
		if (!lastMark && tgo < parts && !tdOpen && tgo <= plates.Size() && plates[tgo - 1] && plates[tgo - 1].mine && PlatesHeld(tgo - 1))
		{
			tdOpen = true;
			Doors().Link(TimeDoorId(tgo), BoxDoorId(tgo + 1), TIME_TEX);
			mo.A_StartSound("doors/dr1_open", CHAN_AUTO);
			Say("The door with a clock on it is open:\nthrough it is the start again, and your next part.");
		}
		// too late
		if (tgo >= 2 && tgo < parts && !tdOpen && ot - 1 > heldLast)
		{
			EndUniverse(mo, -1, String.Format("Your earlier self left its plate for the last time at %s,\nand the door never opened in this go.",
				ThirdClock(heldLast + 1)));
			return;
		}
		if (tgo == parts && tgo >= 2 && ot - 1 > heldLast && exitUntil <= ot && exitDoor && exitDoor.IsShut() && !Through(mo))
			EndUniverse(mo, -1, "The exit door has shut for the last time,\nand you are not through it.");
	}

	// --- the schedule: what the earlier selves will do in this go ----------------------
	void ThirdSchedule()
	{
		static const int colours[] = { Font.CR_YELLOW, Font.CR_GREEN, Font.CR_RED };
		plFrom.Clear(); plTo.Clear(); plSelf.Clear(); heldFrom.Clear(); heldTo.Clear(); tLine.Clear(); tColor.Clear();
		int n = takes.Size() - 1;           // earlier selves
		// each one's plate spans
		for (int i = 0; i < n && i < plates.Size(); i++)
		{
			AjarTake t = takes[i];
			AjarPlate p = plates[i];
			if (!p) continue;
			int start = -1;
			for (int j = 0; j <= t.x.Size(); j++)
			{
				bool on = j < t.x.Size() && OnAt(p, t, j) && !PaleAt(t, j);
				if (on && start < 0) start = j;
				else if (!on && start >= 0) { plFrom.Push(start); plTo.Push(j); plSelf.Push(i); start = -1; }
			}
		}
		// the tics at which plates 1..n are all held by them
		heldLast = n ? -1 : 0x7FFFFFFF;
		if (n)
		{
			int len = 0x7FFFFFFF;
			for (int i = 0; i < n; i++) len = min(len, takes[i].x.Size());
			int start = -1;
			for (int j = 0; j <= len; j++)
			{
				bool all = j < len;
				for (int i = 0; all && i < n; i++)
				{
					bool on = false;
					for (int s = 0; !on && s < plFrom.Size(); s++) on = plSelf[s] == i && j >= plFrom[s] && j < plTo[s];
					all = on;
				}
				if (all) heldLast = j;
				if (all && start < 0) start = j;
				else if (!all && start >= 0) { heldFrom.Push(start); heldTo.Push(j); start = -1; }
			}
		}
		PairSchedule();             // bars.zs: first in time
		// the watched places: when the watched self comes into one
		for (int w = 0; w < watches.Size(); w++)
		{
			watchTic[w] = -1;
			int s = watches[w].args[2] - 1;
			if (s < 0 || s >= n) continue;
			AjarTake t = takes[s];
			for (int j = 0; j < t.x.Size() && watchTic[w] < 0; j++)
				if (SecTagged((t.x[j], t.y[j]), watches[w].args[0])) watchTic[w] = j;
			int hi = HallIx(watches[w].args[1]);
			if (watchTic[w] >= 0 && hi >= 0 && halls[hi].args[1] == tgo)
			{
				tLine.Push(String.Format(GantryOn() && w == gwW ? "%d comes onto the gantry  %s  (the hall's second wave comes with it)"
					: "%d comes onto the gantry  %s  (the hall below must be won)", s + 1, ThirdClock(watchTic[w])));
				tColor.Push(colours[min(s, 2)]);
			}
		}
		for (int s = 0; s < plFrom.Size() && !lastMark; s++)        // (a last hall has its own lines: LastSchedule)
		{
			tLine.Push(String.Format("%d on plate %d  %s - %s", plSelf[s] + 1, plSelf[s] + 1, ThirdClock(plFrom[s]), ThirdClock(plTo[s])));
			tColor.Push(colours[min(plSelf[s], 2)]);
		}
		if (tgo == parts && n && !lastMark)
			for (int s = 0; s < heldFrom.Size(); s++)
			{
				tLine.Push(String.Format("the exit door open  %s - %s", ThirdClock(heldFrom[s] + 1), ThirdClock(heldTo[s] + openTics)));
				tColor.Push(Font.CR_WHITE);
			}
		LastSchedule();             // last.zs
		CommonSchedule();           // common.zs
	}

	// --- winding on ------------------------------------------------------------------
	void ThirdWind(PlayerPawn mo)
	{
		if (paradox) { Say("Nothing is playing: there is nothing to wind on to."); return; }
		// the targets: two seconds before an earlier self's next step onto its plate (from go 2), and before this
		// go's way on opens by its time (common.zs); the earliest wins
		int who = -1, waits;
		int next = tgo >= 2 ? ThirdWindNext(who) : -1;
		int to = next >= 0 ? next - WIND_LEAD : -1;
		int way = CommonWindNext(waits);
		bool toWay = way >= 0 && (to < 0 || way < to);
		if (toWay) to = way;
		int gw = GantryNext();      // gantry.zs: ... and before a hall's second wave
		bool toGantry = gw >= 0 && (to < 0 || gw - WIND_LEAD < to);
		if (toGantry) { to = gw - WIND_LEAD; toWay = false; }
		if (to < 0 && waits)
		{
			Say(String.Format("Your way on opens at %s, once nothing of them lives:\nuntil then there is nothing to wind on to.", ThirdClock(waits)));
			return;
		}
		if (to < 0 && tgo < 2) { Say("Nothing is playing: there is nothing to wind on to."); return; }
		if (LastNoWind(to)) return; // last.zs: not in the last fight, nor into it
		if (to < 0) { Say("No earlier self steps onto its plate after this:\nthere is nothing to wind on to."); return; }
		ThirdWindTo(mo, to);
		mo.A_SetBlend("white", 0.5, 14);
		mo.A_StartSound("switches/normbutn", CHAN_AUTO);
		if (toWay) Say(String.Format("The clock goes on to %s: two seconds before\nyour way on from the yard opens.", ThirdClock(ot)));
		else if (toGantry) Say(String.Format("The clock goes on to %s: two seconds before\nyour earlier self %d comes onto the gantry.", ThirdClock(ot), GantrySelf() + 1));
		else Say(String.Format("The clock goes on to %s: two seconds before\nyour earlier self %d steps onto plate %d.", ThirdClock(ot), who + 1, who + 1));
	}

	// The next tic an earlier self steps onto its plate that winding on would go to (-1: none),
	// and which self.
	int ThirdWindNext(out int who)
	{
		int next = -1;
		who = -1;
		for (int s = 0; s < plFrom.Size(); s++)
			if (plFrom[s] - WIND_LEAD > ot && (next < 0 || plFrom[s] < next)) { next = plFrom[s]; who = plSelf[s]; }
		return next;
	}

	// Said once a go (from go 2): near a wind plate, in sight of it, while the next step of an
	// earlier self onto its plate is more than ten seconds away (after Vadim's first play of MAP33:
	// he waited for his earlier selves and did not see what the plate is for).
	void ThirdWindHint(PlayerPawn mo)
	{
		if (tgo < 2 || windSaid >= 0 || mo.health <= 0) return;
		bool near = false;
		for (int i = 0; i < winds.Size() && !near; i++)
			near = winds[i] && mo.Distance3D(winds[i]) <= 512 && mo.CheckSight(winds[i], SF_IGNOREVISIBILITY);
		if (!near) return;
		int who;
		int next = ThirdWindNext(who), gw = GantryNext();
		if (gw >= 0 && (next < 0 || gw < next)) next = gw;
		if (next < 0 || next - ot <= 35 * 10) return;
		windSaid = ot;
		windSays++;
		string s = StringTable.Localize("$THIRD_WINDHINT");
		if (s == "THIRD_WINDHINT" || s == "") s = "Your earlier self is %s away. The plate on the wall winds the clock on.";
		Say(String.Format(s, ThirdClock(next - ot)));
	}

	// The clock goes on to `to` at once. (Also the tests' way to sample a long go.)
	void ThirdWindTo(PlayerPawn mo, int to)
	{
		int from = ot;
		if (to <= from) return;
		// the player's own record over the stretch: standing here, pale
		let t = AjarThirdTake(takes[takes.Size() - 1]);
		int sf = (int(mo.sprite) << 8) | (mo.frame & 127);
		while (t.x.Size() < to)
		{
			t.x.Push(mo.pos.x); t.y.Push(mo.pos.y); t.z.Push(mo.pos.z); t.ang.Push(mo.angle); t.pit.Push(mo.pitch); t.sf.Push(sf);
		}
		t.paleFrom.Push(from); t.paleTo.Push(to);
		// what the earlier selves did to doors meanwhile, in its order
		for (int j = from; j < to; j++) { ot = j; GhostDoors(); }
		ot = to;
		// window halls: a played one is as its record has it then; the one recorded did not change
		for (int i = 0; i < halls.Size(); i++)
		{
			AjarTrack tr = hTrack[i];
			if (!tr) continue;
			int part = halls[i].args[1];
			if (part == tgo) { while (tr.first.Size() < to) tr.first.Push(tr.slot.Size()); continue; }
			if (part > tgo) continue;
			int n = tr.first.Size();
			if (from >= n) continue;
			if (to < n) HallPuppetsAt(tr, from, to);
			else { DropPuppets(tr.box); ThirdUnfreeze(i); }
		}
		// the shutters, and the exit door as the earlier selves' plates have it then
		ThirdShutters(true);
		if (tgo == parts)
		{
			// (in an earlier go the exit door needs the player's own plate: nothing opened it meanwhile)
			int last = -1;
			for (int s = 0; s < heldFrom.Size(); s++) if (heldFrom[s] < to) last = min(heldTo[s], to) - 1;
			exitUntil = last >= 0 ? last + 1 + openTics : 0;
		}
		if (exitDoor)
		{
			exitDoor.keyed = max(0, exitUntil - to);
			exitDoor.Know();
			if (exitUntil > to) { exitDoor.want = true; exitDoor.Move(exitDoor.High()); }
			else exitDoor.ShutNow();
		}
		ThirdSelves();
		ThirdMarks();
	}

	// --- the HUD: the clock and the timetable ------------------------------------------
	ui void ThirdOverlay(RenderEvent e)
	{
		if (!tgo) return;
		int len = 0;
		for (int i = 0; i < takes.Size() - 1; i++) len = max(len, takes[i].x.Size());
		string c = ThirdClock(ot);
		if (ot < len) c = c .. " / " .. ThirdClock(len);
		Screen.DrawText(BigFont, Font.CR_WHITE, 320 - BigFont.StringWidth(c) / 2, 12, c, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		string g = String.Format("go %d of %d", tgo, parts);
		Screen.DrawText(SmallFont, Font.CR_GRAY, 320 - SmallFont.StringWidth(g) / 2, 14 + BigFont.GetHeight(), g, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		for (int i = 0; i < tLine.Size(); i++)
			Screen.DrawText(SmallFont, tColor[i], 320 - SmallFont.StringWidth(tLine[i]) / 2, 26 + BigFont.GetHeight() + 10 * i, tLine[i],
				DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		string w = CommonWayLine();         // common.zs: this go's way on, while its time is not reached
		if (w != "")
			Screen.DrawText(SmallFont, Font.CR_WHITE, 320 - SmallFont.StringWidth(w) / 2, 26 + BigFont.GetHeight() + 10 * tLine.Size(), w,
				DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		LastOverlay(e);             // last.zs: a plate's sum
	}
}
