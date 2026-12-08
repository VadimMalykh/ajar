// The manned room lab (PLAN.md, "The manned room lab (map CREW): what it has to show" and "The manned room lab
// (built 2026-12-08)"; the map CREW, tools/map_crew.py; the tests crewtest.zs, MAP=CREW MODE=1, 3..8
// tools/smoke.sh). A room of goes (plate.zs) with a limit of goes and with posts: in each go a post is held by a
// real self, the player or an earlier self, or else by a figure of the player's later self, who does the post's
// act. Every rule here is switched on by an AjarCrewRoom only: a room of goes without one is as it was. Hooks: one
// line each in plate.zs (BeginGoes, GoesTick twice, NextGo, Anew, EndGoes).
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
//    posts (below); it points (its angle) to the side that leads out of the room, as AjarCreditWay.
//
// The rules (PLAN.md's seven points):
//  * THE LIMIT. The room holds no more goes than args[1]. Each go's line in the box says which go it is of how
//    many, and so does the corner of the screen while the room is on (AjarCrewHud). When the last go goes into
//    the box (a time door), the box's door into the hall stays shut and it says "This minute holds no more of
//    you."; that go goes on with the player in the box, and the plate that forgets is what is left. Nothing ends.
//  * THE FIGURE. At a post's first tic, if no real self (the player alive in the hall, or an earlier self whose
//    record still runs, not pale) stands on its spot, a figure of the player (AjarCrewFigure, an AjarGhost drawn
//    with the translation AjarLater: the player's green turned to a pale steel blue) stands on the middle of the
//    spot, facing the post's way, until the post's last tic, and then is gone. At the act's second it does the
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
//  * THE WAY ON is open in a go once every post of the room is paid in it (so every post's time is past); once
//    the room is over, left by it, it stays open. Come up to while shut it says why, once each time: how many
//    posts are "still held by somebody you have still to be" (held by figures), else how many were left.
//  * THE PLATE THAT FORGETS forgets the goes as everywhere and puts the player back where the room was first
//    come into (as in a room with a credit gate, pdox.zs), the box's door open again, go 1 of the limit.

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

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	int First() { return args[1] * 35; }
	int Last() { return args[2] * 35; }         // the first tic after it
	int ActTic() { return args[4] * 35; }
	double FloorHere() { return level.PointInSector(pos.xy).floorplane.ZAtPoint(pos.xy); }
	bool On(Actor a) { return a && a.health > 0 && (a.pos.xy - pos.xy).Length() <= REACH && abs(a.pos.z - FloorHere()) <= FEET; }
}

// The player's later self at a post (the header): drawn as an earlier self, in a tint of its own.
class AjarCrewFigure : AjarGhost
{
	States { Spawn: PLAY A -1; Stop; }
}

// The way on of a manned room: open by the posts (the header).
class AjarCrewWay : AjarShutter
{
	override bool Wants()
	{
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		return th && th.CrewWayOpen(args[0]);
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
	// (the tests)
	int crewRefusals, crewWayRefusals, crewLeftSaid, crewFigures, crewActs, crewMimes, crewSeenTic, crewTouched;
	string crewWayLine;

	void CrewKnow()
	{
		if (crewKnown) return;
		crewKnown = true;
		let it = ThinkerIterator.Create("AjarCrewRoom");
		AjarCrewRoom r;
		while (r = AjarCrewRoom(it.Next())) crewRooms.Push(r);
		// the posts in the order of their times (a room's post 1 is its earliest), whatever the thinkers' order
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
		crewEntryState = 0;
		crewLimit = crewGo = 0;
		let r = CrewRoom(fight);
		if (!r) return;
		CrewReset(fight);
		crewLimit = r.args[1];
		crewGo = 1;
		CrewKeepEntry(players[consoleplayer].mo, true);
		let h = Doors();
		if (crewLimit && h) Say(h.said .. String.Format("\nThis minute holds %s of you, no more. This is go 1 of %d.", CrewNum(crewLimit), crewLimit));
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
		CrewReset(fight);
		crewGo = takes.Size();
		let h = Doors();
		if (!crewLimit || !h) return;
		string s = h.said, n = String.Format("Go %d", crewGo), of = String.Format("Go %d of %d", crewGo, crewLimit);
		s.Replace(n .. ".", of .. ".");
		s.Replace(n .. ":", of .. ":");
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
		crewGo = 1;
		if (crewFull) { crewFull = false; GoesDoors(true); }
		if (back || crewEntryState != 2 || !mo) return back;
		Vector3 was = mo.pos;
		mo.SetOrigin(crewEntry, false);
		if (!mo.TestMobjLocation())
		{
			mo.SetOrigin(was, false);
			if (CrewTesting()) Console.Printf("AJARTEST info crew anew: the place of first entry is not free");
			return false;
		}
		mo.angle = crewEntryA;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		at = 0;
		if (CrewTesting()) Console.Printf("AJARTEST info crew anew: back at (%d,%d) where room %d was first come into", mo.pos.x, mo.pos.y, fight);
		return true;
	}

	// EndGoes: the room is over.
	void CrewEnd()
	{
		if (!CrewRoom(fight)) return;
		CrewReset(fight);
		crewLimit = crewGo = 0;
		crewFull = false;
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
			if (p.fig) p.fig.frame = ot < p.pose ? 4 : 0;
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
		if (!w) return;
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
			if (won.Find(k) < won.Size()) return true;          // the room is over: left by it
			if (!goes || fight != k || phase != LIVE || paradox || !takes.Size()) return false;
			for (int i = 0; i < crewPosts.Size(); i++)
				if (crewPosts[i] && crewPosts[i].args[0] == k && crewPosts[i].state != CREW_PAID) return false;
			return true;
		}
		return false;
	}

	// (the tests) post n (from 1) of the map
	AjarPost CrewPost(int n) { CrewKnow(); return n >= 1 && n <= crewPosts.Size() ? crewPosts[n - 1] : null; }
}
