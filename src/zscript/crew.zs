// The manned room lab (PLAN.md, "The manned room lab (map CREW): what it has to show" and "The manned room lab
// (built 2026-12-08)"; the map CREW, tools/map_crew.py; the tests crewtest.zs, MAP=CREW MODE=1, 3..8
// tools/smoke.sh). A room of goes (plate.zs) with a limit of goes and with posts: in each go a post is held by a
// real self, the player or an earlier self, or else by a figure of the player's later self, who does the post's
// act. Every rule here is switched on by an AjarCrewRoom only: a room of goes without one is as it was. Hooks: one
// line each in plate.zs (BeginGoes, GoesTick three times, NextGo, Anew twice, EndGoes, GoesClock); pdox.zs
// (AjarPdoxCause.Activate) and shut.zs (AjarShutter.Wants) one each, for the minute that waits (below); paradox.zs
// (ParadoxWatch) and time.zs (GhostLook) one each, for its grace.
//
// Map contract:
//  * AjarCrewRoom thing (20440): args[0] a room of goes' fight number; args[1] its limit of goes (0: none);
//    args[2] the sector tag of its way on (an AjarCrewWay; 0: none); args[3] 1: the player has the fist only (at
//    the first tic every other weapon and all ammunition are taken). The room has an AjarPdoxRoom too (pdox.zs)
//    when a post's act is a cause's lever: its causes are put back at each go and its earlier selves throw again
//    what they threw, and the paradox lab's watch on where an earlier self walks holds.
//  * AjarPost thing (20441), the post's spot (within REACH of its middle, as a plate's): args[0] the fight;
//    args[1] and args[2] from and to, in seconds of the go's clock (its tics from * 35 to to * 35, the last not
//    included); args[3] the tid of what its act activates (0: no act), args[4] the second of the act. Its angle
//    is the way the one who mans it faces.
//  * AjarCrewWay thing (20442): a shutter (shut.zs, ajartime.shutter's args), the room's way on, open by the
//    posts and shut behind him once the room is over (below); it points (its angle) to the side that leads out of
//    the room, as AjarCreditWay.
//  * AjarCrewStart thing (20452): a START lever of a manned room (MAP34's rig: PLAN.md, "MAP34: the rig's minute
//    waits for START"): args[0] the fight; its tid is its lever line's (Thing_Activate, special 130, repeatable).
//    The line's middle picture is the lever up, and the picture of the same name with N after it is the lever
//    thrown: this sets it (thrown while the minute runs, up while it waits and while the room is not on); not in
//    ANIMDEFS, so the engine does not flip it. The thing stands on the lever's spot. A manned room with at least one
//    is a room whose minute waits (below); one with none (the lab CREW) is as it was.
//
// The rules (PLAN.md's seven points):
//  * THE LIMIT. The room holds no more goes than args[1]. Each go's line in the box says which go it is of how
//    many, and so does the corner of the screen while the room is on (AjarCrewHud). When the last go goes into
//    the box (a time door), the box's door into the hall stays shut and it says "This minute holds no more of
//    you."; that go goes on with the player in the box, and the plate that forgets is what is left. Nothing ends.
//  * THE FIGURE. At a post's first tic, if no real self (the player alive in the hall, or an earlier self whose
//    record still runs, not in a stretch it wound over) stands on its spot, a figure of the player (AjarCrewFigure,
//    an AjarGhost drawn with the translation AjarLater: the player's green turned to a pale steel blue) stands on the
//    middle of the spot, facing the post's way, until the post's last tic, and then is gone. At the act's second it does the
//    act as an earlier self throws a lever: a long cause's lever if the cause is at the setting it had when the
//    room was first come into (else it mimes, and nothing happens), anything else Activate()d; a click, its arm
//    raised for ten tics. It presses a plate it stands on and is a body wherever an earlier self is found by its
//    class (plates, shutters). Touching it is the paradox, as touching an earlier self: once the player has been
//    clear of it in this go ("You touched your later self."). The first time one is in the player's sight (in
//    the line of sight, within 40 degrees of the view): "That is you, later. / You have still to be there."
//    (once a level).
//  * PAID. A post on which a real self stands at its first tic is HELD: no figure, and the act is that self's
//    own (an earlier self does again what it did). It stays held while at every tic some real self stands on
//    it; the first tic none does it is LEFT for the rest of the go (said once, with the moment), and no figure
//    comes. Held to its last tic, it is PAID in this go.
//  * THE WAY ON is open in a go once every post of the room is paid in it (so every post's time is past). Come up
//    to while shut it says why, once each time: how many posts are "still held by somebody you have still to be"
//    (held by figures), else how many were left. Once the room is over, left by it, the way on shuts behind him
//    and stays shut (Vadim, 2026-12-11; PLAN.md, "MAP34: the rig's way on shuts behind him"): it stays open while
//    he is in its mouth, and from the first tic his body is wholly out of its opening and 8 or more past its far
//    face, on the side it points to (AjarCrewWay.BEYOND), it comes down (in 12 tics, as any shutter) and nothing
//    lets it go: one who runs back into its way while it comes down is put out on its far side, the side it points
//    to (AjarShutter.Clear), so he is never back in the room once it is over. Down, it is shut for good, whatever
//    the room's rules. Shut behind him it says nothing. (AjarCrewWay's fields `behind` and `sealed`, kept with the
//    game.)
//  * THE PLATE THAT FORGETS forgets the goes as everywhere and puts the player back where the room was first
//    come into (as in a room with a credit gate, pdox.zs), the box's door open again, go 1 of the limit.
//  * THE MINUTE WAITS FOR START (a room with an AjarCrewStart only; Vadim, 2026-12-10: "give me time to understand
//    the puzzle and make some plan"). When the room is first come into, at each new go and after the plate that
//    forgets, nothing runs: the go's clock (ot) stays at 0, no earlier self and no figure is there, no post begins,
//    and the room's only rules are the first lines of GoesTick (he is out of its zones: it is over) and the place of
//    first entry. He may walk wherever he can reach, and nothing he does counts: a time door taken spends no go (in
//    go 1 he is put back where the room was first come into, in a later go he is in the box, the same go), the
//    room's levers (its causes', AjarPdoxCause) do not answer (the cause and its picture as they were), and a
//    shutter held by a plate stays shut. A START lever of the room thrown while it waits ends the wait: the go
//    begins at the next tic as its tic 0, from where he stands (its record starts there, and no copy is "parted
//    from" yet, so two selves that begin on one spot are safe until they part), the earlier selves at their own
//    first places, each of them at a START lever too. THE GRACE (Vadim, 2026-12-11: "when I turn Start lever, I
//    bump into previous me with PARADOX"): he throws the lever a little beside where an earlier self threw it, so
//    the two do not begin inside each other. For the first three seconds of the go (CREW_GRACE tics of ot) no earlier
//    self can be touched, and each is seen pale, as MAP31's self that wound time (GhostLook, time.zs). It is "not
//    parted from" all that while, so one who still stands in a copy when the three seconds end is safe until they
//    part. That is all the grace changes: a pale self still holds its post, throws its levers and presses plates,
//    and the figures of later selves keep their rule. Thrown while the minute runs it changes nothing. While it
//    waits the clock reads 0:00 in gold and "the minute waits for START" under it, and the boards' lamps show how
//    the last go left each post (AjarPost.lastState: taken when a go ends, all dark at the first entry and after the
//    plate that forgets); once it runs, this go's.

class AjarCrewRoom : Actor
{
	bool armed;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void Tick()
	{
		Super.Tick();
		if (armed) return;
		armed = true;
		if (args[3]) FistOnly(players[consoleplayer].mo);
	}

	// every weapon but the fist and all ammunition taken; the fist in hand
	static void FistOnly(Actor mo)
	{
		if (!mo || !mo.player) return;
		Array<class<Inventory> > gone;
		for (Inventory it = mo.Inv; it; it = it.Inv)
			if ((it is "Weapon" && !(it is "Fist")) || it is "Ammo") gone.Push(it.GetClass());
		for (int i = 0; i < gone.Size(); i++) mo.TakeInventory(gone[i], 0x7FFFFFFF);
		if (!mo.FindInventory("Fist")) mo.GiveInventory("Fist", 1);
		let f = Weapon(mo.FindInventory("Fist"));
		if (f && mo.player.ReadyWeapon != f) mo.player.PendingWeapon = f;
	}
}

class AjarPost : Actor
{
	const REACH = 28;           // how near its middle a self must stand (as a plate's)
	const FEET = 4;             // and how near its floor
	// this go
	int state;                  // CREW_* below
	AjarCrewFigure fig;
	bool parted;                // the player has been clear of its figure in this go
	int pose;                   // the figure's arm raised until this tic
	bool playerWas;             // the player stood on it at the last tic
	int heldBy;                 // (the tests) at its first tic: 1 the player, 2 an earlier self (bits), 0 a figure
	int lastState;              // how the last go left it (CREW_*; a room whose minute waits shows it while it waits)

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	int First() { return args[1] * 35; }
	int Last() { return args[2] * 35; }         // the first tic after it
	int ActTic() { return args[4] * 35; }
	double FloorHere() { return level.PointInSector(pos.xy).floorplane.ZAtPoint(pos.xy); }
	bool On(Actor a) { return a && a.health > 0 && (a.pos.xy - pos.xy).Length() <= REACH && abs(a.pos.z - FloorHere()) <= FEET; }
}

// The player's later self at a post (the header): drawn as an earlier self, in a tint of its own. It comes and goes as
// everything that is there from one time and not from another (AjarThenCorpse, then.zs): fading in over FADE tics from
// its post's first tic and out over the FADE before its last. Only the look: it is a body from the first tic to the last.
class AjarCrewFigure : AjarGhost
{
	States { Spawn: PLAY A -1; Stop; }
	void Come(int tics)        // the tics since its first or to its last, whichever are fewer
	{
		double a = clamp(double(tics) / AjarThenCorpse.FADE, 0., 1.);
		A_SetRenderStyle(a, a < 1 ? STYLE_Translucent : STYLE_Normal);
	}
}

// The way on of a manned room: open by the posts; once the room is over it shuts behind him (the header).
class AjarCrewWay : AjarShutter
{
	const BEYOND = 8;           // clear of it: his body wholly out of its opening and this far past its far face
	bool behind;                // the room is over and he has been clear of it on its far side: it shuts behind him
	                            // (never let go: one in its way as it comes down is put out on its far side, Clear())
	bool sealed;                // it came down with him on its far side: shut for good

	override bool Wants()
	{
		if (sealed) return false;
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		return th && th.CrewWayOpen(args[0]);
	}

	override void Tick()
	{
		Latch();
		Super.Tick();
	}

	// how far the player's body is past its far face, on the side it points to (< 0: in its opening or on the
	// room's side)
	double Past(Actor mo)
	{
		double along, across;
		[along, across] = Rel(mo.pos.xy);
		return along - HalfThick() - mo.radius;
	}

	void Latch()
	{
		if (sealed) return;
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		let mo = players[consoleplayer].mo;
		if (!th || !mo) return;
		Know();
		if (behind) { if (IsShut()) sealed = true; return; }    // down (Clear() keeps him on its far side): for good
		if (th.CrewOver(args[0]) && Past(mo) >= BEYOND) behind = true;      // clear of it: it shuts behind him, and
		                                                        // nothing lets it go (Vadim, 2026-12-11)
	}
}

// A START lever of a manned room: the minute waits until it is thrown (the header).
class AjarCrewStart : Actor
{
	Array<int> lineIdx;         // its lever's lines (special 130 on its tid)
	string upPic;               // their picture up (the map's), and thrown: the same name with N after it
	int shown;                  // the picture shown: 0 up, 1 thrown, -1 not yet set

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void BeginPlay() { Super.BeginPlay(); shown = -1; }

	override void Activate(Actor activator)
	{
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		if (th) th.CrewStart(self, activator);
	}

	override void Tick()
	{
		Super.Tick();
		if (shown < 0 && !lineIdx.Size() && tid)
		{
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special != 130 || l.args[0] != tid || !l.sidedef[0]) continue;
				lineIdx.Push(i);
				if (upPic == "") upPic = TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
			}
		}
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		int s = th && th.CrewRuns(args[0]) ? 1 : 0;
		if (s == shown || upPic == "") return;
		shown = s;
		TextureID pic = TexMan.CheckForTexture(s ? upPic .. "N" : upPic, TexMan.Type_Any);
		if (!pic.IsValid()) return;
		for (int i = 0; i < lineIdx.Size(); i++) level.lines[lineIdx[i]].sidedef[0].SetTexture(Side.mid, pic);
	}

	// (the tests) its lever is shown thrown
	bool Thrown()
	{
		if (!lineIdx.Size()) return false;
		return TexMan.GetName(level.lines[lineIdx[0]].sidedef[0].GetTexture(Side.mid)) ~== upPic .. "N";
	}
}

// The go and the limit in the corner of the screen, while a manned room with a limit is on.
class AjarCrewHud : EventHandler
{
	override void RenderOverlay(RenderEvent e)
	{
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		if (!th || !th.goes || th.paradox || th.crewLimit <= 0 || th.crewGo <= 0) return;
		string s = String.Format("go %d of %d", th.crewGo, th.crewLimit);
		int c = th.crewFull ? Font.CR_RED : th.crewGo >= th.crewLimit ? Font.CR_ORANGE : Font.CR_GOLD;
		Screen.DrawText(BigFont, c, 632 - BigFont.StringWidth(s), 12, s, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
	}
}

extend class AjarTimeHandler
{
	const CREW_BEFORE = 0;          // a post in this go: its time has not come
	const CREW_FIGURE = 1;          // ... a figure holds it
	const CREW_HELD = 2;            // ... a real self holds it
	const CREW_LEFT = 3;            // ... a real self held it and left it before its last tic
	const CREW_PAID = 4;            // ... a real self held it to its last tic
	const CREW_GONE = 5;            // ... a figure held it to its last tic, and is gone
	const CREW_SIGHT = 40;          // a figure within so many degrees of the player's view is in sight
	const CREW_GRACE = 105;         // after START, so many tics of the go's clock in which no earlier self can be touched

	bool crewKnown;
	Array<AjarCrewRoom> crewRooms;
	Array<AjarPost> crewPosts;
	int crewLimit, crewGo;          // the manned room that is on: its limit (0: none) and this go's number (the HUD)
	bool crewFull;                  // its last go has gone into the box, and the box's door stays shut
	bool crewWaySaid;               // the way on's "not yet", said once each time the player comes up
	bool crewSeenSaid;              // "That is you, later.", once a level
	int crewEntryState;             // 0 none, 1 came in in the air (kept the first tic they stand), 2 kept
	Vector3 crewEntry;
	double crewEntryA;
	Array<AjarCrewStart> crewStartLevers;
	bool crewWait;                  // the manned room that is on waits for START: nothing runs (the header)
	int crewUnthrowTid, crewUnthrowAt;  // a cause's lever refused while the minute waits: its picture put back next tic
	// (the tests)
	int crewRefusals, crewWayRefusals, crewLeftSaid, crewFigures, crewActs, crewMimes, crewSeenTic, crewTouched;
	int crewStarts, crewStartRefused, crewWaitDoors, crewLeversRefused;
	string crewWayLine;

	void CrewKnow()
	{
		if (crewKnown) return;
		crewKnown = true;
		let it = ThinkerIterator.Create("AjarCrewRoom");
		AjarCrewRoom r;
		while (r = AjarCrewRoom(it.Next())) crewRooms.Push(r);
		// the posts in the order of their times (a room's post 1 is its earliest), whatever the thinkers' order
		let si = ThinkerIterator.Create("AjarCrewStart");
		AjarCrewStart st;
		while (st = AjarCrewStart(si.Next())) crewStartLevers.Push(st);
		let pi = ThinkerIterator.Create("AjarPost");
		AjarPost p;
		while (p = AjarPost(pi.Next()))
		{
			int i = 0;
			while (i < crewPosts.Size() && (crewPosts[i].args[1] < p.args[1] || (crewPosts[i].args[1] == p.args[1] && crewPosts[i].args[2] <= p.args[2]))) i++;
			crewPosts.Insert(i, p);
		}
	}

	AjarCrewRoom CrewRoom(int k)
	{
		CrewKnow();
		for (int i = 0; i < crewRooms.Size(); i++) if (crewRooms[i] && crewRooms[i].args[0] == k) return crewRooms[i];
		return null;
	}

	// Does manned room k wait for START (it has a START lever)?
	bool CrewWaits(int k)
	{
		CrewKnow();
		if (!CrewRoom(k)) return false;
		for (int i = 0; i < crewStartLevers.Size(); i++) if (crewStartLevers[i] && crewStartLevers[i].args[0] == k) return true;
		return false;
	}

	// Is the minute of manned room k running (the room on, START thrown)?
	bool CrewRuns(int k) { return goes && fight == k && phase == LIVE && !crewWait && CrewRoom(k) != null; }

	// Is it the grace after START (the header): the first CREW_GRACE tics of a go in a room whose minute waits for
	// START? No earlier self can be touched then (ParadoxWatch, paradox.zs), and each is seen pale (GhostLook, time.zs).
	bool CrewGrace() { return goes && !crewWait && ot < CREW_GRACE && CrewWaits(fight); }

	// Is the place p in the manned room that is on, while its minute waits (shut.zs: its shutters stay shut)?
	bool CrewWaitsAt(Vector2 p)
	{
		if (!crewWait || !goes) return false;
		int k, b;
		[k, b] = Where(p);
		return k == fight;
	}

	bool CrewTesting() { return CVar.GetCVar("ajar_autotest").GetInt() != 0; }
	static string CrewNum(int n)
	{
		switch (n)
		{
		case 1: return "one"; case 2: return "two"; case 3: return "three"; case 4: return "four"; case 5: return "five";
		case 6: return "six"; case 7: return "seven"; case 8: return "eight"; case 9: return "nine";
		}
		return String.Format("%d", n);
	}
	static string CrewTime(int tic) { return String.Format("%d:%02d", tic / 35 / 60, tic / 35 % 60); }

	// Every post of the room as before its time, its figure gone.
	void CrewReset(int k)
	{
		for (int i = 0; i < crewPosts.Size(); i++)
		{
			let p = crewPosts[i];
			if (!p || p.args[0] != k) continue;
			if (p.fig) p.fig.Destroy();
			p.fig = null;
			p.state = CREW_BEFORE;
			p.parted = p.playerWas = false;
			p.pose = p.heldBy = 0;
		}
		crewWaySaid = false;
	}

	// --- the hooks (plate.zs) ---------------------------------------------------------------------
	// BeginGoes: the room is first come into.
	void CrewBegin()
	{
		crewFull = false;
		crewWait = false;
		crewEntryState = 0;
		crewLimit = crewGo = 0;
		let r = CrewRoom(fight);
		if (!r) return;
		CrewReset(fight);
		CrewForget(fight);
		crewLimit = r.args[1];
		crewGo = 1;
		crewWait = CrewWaits(fight);
		CrewKeepEntry(players[consoleplayer].mo, true);
		let h = Doors();
		// (a room whose minute waits says its own two lines alone: with the room of goes' two before them the four
		// covered the top of the crew board he has come to read, and by then he has met the door with a clock)
		string limit = String.Format("This minute holds %s of you, no more. This is go 1 of %d.", CrewNum(crewLimit), crewLimit);
		if (crewLimit && h) Say(crewWait ? limit .. "\nIt does not run until you throw START." : h.said .. "\n" .. limit);
	}

	// How the last go left every post of room k: none (the first entry, the plate that forgets).
	void CrewForget(int k)
	{
		for (int i = 0; i < crewPosts.Size(); i++) if (crewPosts[i] && crewPosts[i].args[0] == k) crewPosts[i].lastState = CREW_BEFORE;
	}

	// GoesTick: the player has gone into the box by a time door. True: the room is full, no new go.
	bool CrewRefuse(PlayerPawn mo)
	{
		let r = CrewRoom(fight);
		if (!r || !r.args[1] || takes.Size() < r.args[1]) return false;
		if (!crewFull)
		{
			crewFull = true;
			crewRefusals++;
			Doors().Link(BoxLine(fight, 1), 0, TIME_TEX);
			Say("This minute holds no more of you.");
			if (CrewTesting()) Console.Printf("AJARTEST info crew full: go %d into the box at ot %d, its door shut", takes.Size(), ot);
		}
		at = 1;
		return true;
	}

	// NextGo: a new go begins (its line, with the limit).
	void CrewNextGo(bool killed)
	{
		let r = CrewRoom(fight);
		if (!r) return;
		// how the go that ends left each post (shown on the boards while the next one waits)
		for (int i = 0; i < crewPosts.Size(); i++) if (crewPosts[i] && crewPosts[i].args[0] == fight) crewPosts[i].lastState = crewPosts[i].state;
		CrewReset(fight);
		crewGo = takes.Size();
		crewWait = CrewWaits(fight);
		let h = Doors();
		if (!crewLimit || !h) return;
		string s = h.said, n = String.Format("Go %d", crewGo), of = String.Format("Go %d of %d", crewGo, crewLimit);
		s.Replace(n .. ".", of .. ".");
		s.Replace(n .. ":", of .. ":");
		if (crewWait) s = s .. "\nThe minute waits for START.";
		if (crewGo >= crewLimit) s = s .. "\nIt is the last this minute holds.";
		Say(s);
	}

	// Anew: every go forgotten. The player back where the room was first come into (true), unless `back` (the
	// paradox lab's rule did it already); the box's door open again.
	bool CrewAnew(PlayerPawn mo, bool back)
	{
		let r = CrewRoom(fight);
		if (!r) return back;
		CrewReset(fight);
		CrewForget(fight);
		crewGo = 1;
		crewWait = CrewWaits(fight);
		if (crewFull) { crewFull = false; GoesDoors(true); }
		if (back) return back;
		if (!CrewPutBack(mo)) return false;
		if (CrewTesting()) Console.Printf("AJARTEST info crew anew: back at (%d,%d) where room %d was first come into", mo.pos.x, mo.pos.y, fight);
		return true;
	}

	// Anew, after its words: a room whose minute waits says so.
	void CrewAnewSaid()
	{
		let h = Doors();
		if (crewWait && h && CrewRoom(fight)) Say(h.said .. "\nThe minute waits for START.");
	}

	// The player put back where the room was first come into, if it is free (true).
	bool CrewPutBack(PlayerPawn mo)
	{
		if (crewEntryState != 2 || !mo) return false;
		Vector3 was = mo.pos;
		mo.SetOrigin(crewEntry, false);
		if (!mo.TestMobjLocation())
		{
			mo.SetOrigin(was, false);
			if (CrewTesting()) Console.Printf("AJARTEST info crew: the place of first entry is not free");
			return false;
		}
		mo.angle = crewEntryA;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		at = 0;
		return true;
	}

	// --- the minute that waits (the header) ---------------------------------------------------------------
	// GoesTick: he has gone into the box by a time door while the minute waits: no go is spent (true). In go 1 he
	// is put back where the room was first come into; in a later go he stays in the box, the same go.
	bool CrewWaitDoor(PlayerPawn mo)
	{
		if (!crewWait || !CrewRoom(fight)) return false;
		crewWaitDoors++;
		int g = takes.Size();
		if (g <= 1 && CrewPutBack(mo))
		{
			mo.A_SetBlend("white", 0.6, 25);
			mo.A_StartSound("misc/teleport", CHAN_AUTO);
			Say("The minute has not begun: no go is spent.\nYou are back where you came in.");
		}
		else
		{
			at = 1;
			mo.A_SetBlend("white", 0.4, 20);
			Say(String.Format("The minute has not begun: this is still go %d of %d.", g, crewLimit));
		}
		if (CrewTesting()) Console.Printf("AJARTEST info crew wait: a time door before START in go %d, no go spent (%s)", g, at ? "in the box" : "back where the room was first come into");
		return true;
	}

	// GoesTick: while the minute waits nothing runs but the place of first entry (true: the tic ends here).
	bool CrewWaitTick(PlayerPawn mo)
	{
		CrewUnthrowDue();
		if (!crewWait) return false;
		if (!CrewRoom(fight)) { crewWait = false; return false; }
		CrewKeepEntry(mo, false);
		return true;
	}

	// AjarCrewStart: a START lever thrown.
	void CrewStart(AjarCrewStart s, Actor user)
	{
		if (!user || !user.player || !s) return;
		if (!goes || fight != s.args[0] || phase != LIVE || paradox || !CrewRoom(fight))
		{
			user.A_StartSound("*usefail", CHAN_AUTO);
			return;
		}
		if (!crewWait)
		{
			crewStartRefused++;
			user.A_StartSound("*usefail", CHAN_AUTO);
			Say("The minute is running.");
			if (CrewTesting()) Console.Printf("AJARTEST info crew start: thrown at ot %d while the minute runs, nothing changes", ot);
			return;
		}
		crewWait = false;
		crewStarts++;
		ot = 0;
		parted.Clear();             // paradox.zs: every self begins inside the copies that begin on its spot (and CrewGrace)
		s.A_StartSound("switches/exitbutn", CHAN_AUTO);
		user.A_StartSound("plats/pt1_strt", CHAN_AUTO);
		Say("The minute runs.");
		if (CrewTesting()) Console.Printf("AJARTEST info crew start: go %d begins at (%d,%d), START %d", takes.Size(), user.pos.x, user.pos.y, s.tid);
	}

	// AjarPdoxCause.Activate (pdox.zs): the player throws a lever of the room while its minute waits: refused (true),
	// the cause as it was, its picture put back at the next tic (the engine flips it after the special).
	bool CrewLeverStill(Actor c, Actor user)
	{
		if (!crewWait || !c || !user || !user.player || !CrewWaitsAt(c.pos.xy)) return false;
		crewLeversRefused++;
		crewUnthrowTid = c.tid;
		crewUnthrowAt = level.maptime;
		user.A_StartSound("*usefail", CHAN_AUTO);
		Say("Nothing answers before the minute runs.");
		if (CrewTesting()) Console.Printf("AJARTEST info crew wait: the lever of cause %d refused", c.tid);
		return true;
	}

	void CrewUnthrowDue()
	{
		if (!crewUnthrowTid || level.maptime <= crewUnthrowAt) return;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special != 130 || l.args[0] != crewUnthrowTid || !l.sidedef[0]) continue;
			string n = TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
			int len = n.Length();
			if (len < 2 || n.Mid(len - 1, 1) != "N") continue;
			TextureID up = TexMan.CheckForTexture(n.Left(len - 1), TexMan.Type_Any);
			if (up.IsValid()) l.sidedef[0].SetTexture(Side.mid, up);
		}
		crewUnthrowTid = 0;
	}

	// GoesClock (plate.zs): while the minute waits, 0:00 in gold and what it waits for (true: nothing else drawn).
	ui bool CrewWaitClock()
	{
		if (!crewWait || !goes) return false;
		string o = "0:00";
		Screen.DrawText(BigFont, Font.CR_GOLD, 320 - BigFont.StringWidth(o) / 2, 12, o, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		string w = "the minute waits for START";
		Screen.DrawText(SmallFont, Font.CR_GOLD, 320 - SmallFont.StringWidth(w) / 2, 14 + BigFont.GetHeight(), w, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		return true;
	}

	// EndGoes: the room is over.
	void CrewEnd()
	{
		if (!CrewRoom(fight)) return;
		CrewReset(fight);
		crewLimit = crewGo = 0;
		crewFull = false;
		crewWait = false;
		crewEntryState = 0;
	}

	// Where the player first came into the room, kept the first tic they stand in it.
	void CrewKeepEntry(Actor mo, bool first)
	{
		if (!mo || (!first && crewEntryState != 1)) return;
		crewEntryState = 1;
		if (mo.pos.z > mo.floorz + 1) return;
		crewEntry = mo.pos; crewEntryA = mo.angle;
		crewEntryState = 2;
	}

	// GoesTick, after pdox.zs: every post, the figures, the way on.
	void CrewTick(PlayerPawn mo)
	{
		let r = CrewRoom(fight);
		if (!r) return;
		crewGo = takes.Size();
		CrewKeepEntry(mo, false);
		for (int i = 0; i < crewPosts.Size(); i++) if (crewPosts[i] && crewPosts[i].args[0] == fight) CrewPostTick(mo, crewPosts[i]);
		CrewTouch(mo);
		if (paradox) return;
		CrewSeen(mo);
		CrewWayTell(mo, r);
	}

	// Who stands on post p now: 1 the player, 2 an earlier self (bits).
	int CrewRealOn(Actor mo, AjarPost p)
	{
		int who = 0;
		int k, b;
		[k, b] = Where(mo.pos.xy);
		if (k == fight && b == 0 && p.On(mo)) who |= 1;
		for (int i = 0; i < takes.Size() - 1 && i < ghosts.Size(); i++)
		{
			let g = ghosts[i];
			if (!g || ot >= takes[i].x.Size() || ot < takes[i].wound) continue;
			if (p.On(g)) who |= 2;
		}
		return who;
	}

	void CrewPostTick(Actor mo, AjarPost p)
	{
		int n = crewPosts.Find(p) + 1;
		if (ot < p.First()) return;
		if (ot >= p.Last())
		{
			if (p.state == CREW_HELD)
			{
				p.state = CREW_PAID;
				if (CrewTesting()) Console.Printf("AJARTEST info crew post %d paid in go %d at ot %d", n, takes.Size(), ot);
			}
			else if (p.state == CREW_FIGURE)
			{
				if (p.fig) p.fig.Destroy();
				p.fig = null;
				p.state = CREW_GONE;
				if (CrewTesting()) Console.Printf("AJARTEST info crew post %d's figure gone in go %d at ot %d", n, takes.Size(), ot);
			}
			return;
		}
		if (p.state == CREW_BEFORE)
		{
			p.heldBy = CrewRealOn(mo, p);
			if (p.heldBy)
			{
				p.state = CREW_HELD;
				p.playerWas = (p.heldBy & 1) != 0;
				if (CrewTesting()) Console.Printf("AJARTEST info crew post %d held in go %d at ot %d by %s", n, takes.Size(), ot, (p.heldBy & 1) ? "the player" : "an earlier self");
			}
			else
			{
				p.state = CREW_FIGURE;
				double z = p.FloorHere();
				p.fig = AjarCrewFigure(Actor.Spawn("AjarCrewFigure", (p.pos.xy, z)));
				if (p.fig)
				{
					p.fig.angle = p.angle;
					p.fig.A_SetTranslation('AjarLater');
					p.parted = !Touching(mo, p.fig);
				}
				crewFigures++;
				if (CrewTesting()) Console.Printf("AJARTEST info crew post %d's figure in go %d at ot %d", n, takes.Size(), ot);
			}
		}
		if (p.state == CREW_FIGURE)
		{
			if (p.args[3] && ot == p.ActTic()) CrewAct(p, n);
			if (p.fig)
			{
				SelfShow(p.fig, Actor.GetSpriteIndex("PLAY"), ot < p.pose ? 4 : 0);
				p.fig.Come(min(ot - p.First() + 1, p.Last() - ot));
			}
		}
		else if (p.state == CREW_HELD)
		{
			int who = CrewRealOn(mo, p);
			if (!who)
			{
				p.state = CREW_LEFT;
				crewLeftSaid++;
				string whose = p.playerWas ? "You left" : "Your earlier self left";
				Say(String.Format("%s the post at %s, and it is kept until %s.\nIn this go nobody holds it to the end.", whose, CrewTime(ot), CrewTime(p.Last())));
				if (CrewTesting()) Console.Printf("AJARTEST info crew post %d left in go %d at ot %d (%s)", n, takes.Size(), ot, p.playerWas ? "the player" : "an earlier self");
			}
			p.playerWas = (who & 1) != 0;
		}
	}

	// The figure of post p (its n) does the post's act, as an earlier self throws a lever.
	void CrewAct(AjarPost p, int n)
	{
		let tn = AjarThenHandler.Get();
		let it = level.CreateActorIterator(p.args[3]);
		Actor a;
		bool done = false;
		while (a = it.Next())
		{
			let c = AjarThenCause(a);
			if (c && tn)
			{
				// as an earlier self of a go that found the room as it was first come into: thrown only if the cause
				// is at that setting now, else mimed
				int first = clamp(c.args[4], 0, c.Settings() - 1);
				int ci = pdxCause.Find(c);
				if (ci < pdxFirst.Size()) first = pdxFirst[ci];
				if (c.setting != first)
				{
					crewMimes++;
					if (CrewTesting()) Console.Printf("AJARTEST info crew post %d's figure mimes at ot %d: cause %d at %d (the room began at %d)", n, ot, c.tid, c.setting, first);
					continue;
				}
				tn.SetCause(c, (c.setting + 1) % c.Settings(), p.fig);
			}
			else a.Activate(p.fig);
			done = true;
		}
		if (!p.fig) return;
		p.pose = ot + 10;
		if (!done) return;
		crewActs++;
		p.fig.A_StartSound("switches/normbutn", CHAN_AUTO);
		if (CrewTesting()) Console.Printf("AJARTEST info crew post %d's figure acts at ot %d (tid %d)", n, ot, p.args[3]);
	}

	// Touching a figure: the paradox, as touching an earlier self (paradox.zs, ParadoxWatch).
	void CrewTouch(PlayerPawn mo)
	{
		if (paradox || !ParadoxHere() || mo.health <= 0) return;
		int k, b;
		[k, b] = Where(mo.pos.xy);
		bool inHall = k == fight && b == 0;
		for (int i = 0; i < crewPosts.Size(); i++)
		{
			let p = crewPosts[i];
			if (!p || p.args[0] != fight || !p.fig) continue;
			if (!Touching(mo, p.fig)) { p.parted = true; continue; }
			if (!p.parted || !inHall) continue;
			// (EndUniverse takes a copy by its place among the earlier selves: the figure is put after them)
			while (ghosts.Size() < takes.Size()) ghosts.Push(null);
			ghosts.Push(p.fig);
			p.fig = null;
			crewTouched++;
			EndUniverse(mo, ghosts.Size() - 1, "You touched your later self.");
			return;
		}
	}

	// The first figure in the player's sight, once a level.
	void CrewSeen(PlayerPawn mo)
	{
		if (crewSeenSaid || mo.health <= 0) return;
		for (int i = 0; i < crewPosts.Size(); i++)
		{
			let p = crewPosts[i];
			if (!p || p.args[0] != fight || !p.fig) continue;
			if (abs(Actor.DeltaAngle(mo.angle, mo.AngleTo(p.fig))) > CREW_SIGHT || !mo.CheckSight(p.fig, SF_IGNOREVISIBILITY)) continue;
			crewSeenSaid = true;
			crewSeenTic = ot;
			Say("That is you, later.\nYou have still to be there.");
			if (CrewTesting()) Console.Printf("AJARTEST info crew seen: post %d's figure at ot %d", i + 1, ot);
			return;
		}
	}

	// The way on, shut to the player who comes up to it: why, once each time.
	void CrewWayTell(PlayerPawn mo, AjarCrewRoom r)
	{
		if (!r.args[2]) return;
		let it = ThinkerIterator.Create("AjarCrewWay");
		AjarCrewWay w;
		while (w = AjarCrewWay(it.Next())) if (w.args[0] == r.args[2]) break;
		if (!w || w.behind || w.sealed) return;     // shut behind him once the room is over: nothing is said
		if (!w.Before(mo, CREDIT_APPROACH)) { crewWaySaid = false; return; }
		if (crewWaySaid || CrewWayOpen(r.args[2])) return;
		crewWaySaid = true;
		crewWayRefusals++;
		int figs = 0, left = 0;
		for (int i = 0; i < crewPosts.Size(); i++)
		{
			let p = crewPosts[i];
			if (!p || p.args[0] != fight) continue;
			if (p.state == CREW_FIGURE || p.state == CREW_GONE) figs++;
			else if (p.state == CREW_LEFT) left++;
		}
		if (figs) crewWayLine = String.Format("Not yet: %s still held by somebody you have still to be.", figs == 1 ? "one post is" : CrewNum(figs) .. " posts are");
		else if (left) crewWayLine = String.Format("Not yet: %s left before %s time was out.", left == 1 ? "one post was" : CrewNum(left) .. " posts were", left == 1 ? "its" : "their");
		else crewWayLine = "Not yet: a post's time is not out.";
		Say(crewWayLine);
		if (CrewTesting()) Console.Printf("AJARTEST info crew way on refused at ot %d (go %d): %d by figures, %d left", ot, takes.Size(), figs, left);
	}

	// AjarCrewWay: is the way on with sector tag `tag` open now?
	bool CrewWayOpen(int tag)
	{
		if (!tag) return false;
		CrewKnow();
		for (int j = 0; j < crewRooms.Size(); j++)
		{
			let r = crewRooms[j];
			if (!r || r.args[2] != tag) continue;
			int k = r.args[0];
			if (won.Find(k) < won.Size())       // the room is over, left by it: open until it has shut behind him, then
			{                                   // shut for good (AjarCrewWay.Latch)
				let w = CrewWayOf(tag);
				return !w || !(w.behind || w.sealed);
			}
			if (!goes || fight != k || phase != LIVE || paradox || !takes.Size()) return false;
			for (int i = 0; i < crewPosts.Size(); i++)
				if (crewPosts[i] && crewPosts[i].args[0] == k && crewPosts[i].state != CREW_PAID) return false;
			return true;
		}
		return false;
	}

	// the way on with sector tag `tag`
	AjarCrewWay CrewWayOf(int tag)
	{
		let it = ThinkerIterator.Create("AjarCrewWay");
		AjarCrewWay w;
		while (w = AjarCrewWay(it.Next())) if (w.args[0] == tag) return w;
		return null;
	}

	// is the manned room whose way on has sector tag `tag` over (left: in `won`, and not on again)?
	bool CrewOver(int tag)
	{
		if (!tag) return false;
		CrewKnow();
		for (int j = 0; j < crewRooms.Size(); j++)
		{
			let r = crewRooms[j];
			if (!r || r.args[2] != tag) continue;
			int k = r.args[0];
			return won.Find(k) < won.Size() && !(goes && fight == k);
		}
		return false;
	}

	// (the tests) post n (from 1) of the map
	AjarPost CrewPost(int n) { CrewKnow(); return n >= 1 && n <= crewPosts.Size() ? crewPosts[n - 1] : null; }
}
