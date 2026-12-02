// The found door (PLAN.md, "The fourth secret level: the paradox department",
// item 5 "The case is a door", and "The found door lab (FOUND; built
// 2026-12-01)"; the map FOUND, tools/map_found.py; the tests foundtest.zs,
// MAP=FOUND MODE=1, 3..7 tools/smoke.sh). A room of goes in two times
// (plate.zs, then.zs, pdox.zs) with old doors on (ajarthen.Times(old=True)):
// NOW the player finds a colour door hanging that nobody has hung yet. Taken,
// it is owed: it must be hung THEN in the same frame, which is how it came to
// be hanging there to be found. The old door rule (then.zs) runs the other way
// round here: the old door comes first. Every rule here is switched on by this
// file's own things only; a map without them is as it was.
//
// Map contract:
//  * AjarFoundDoor thing (20290): args[0] the line id NOW of a frame F whose
//    colour door (RED .. PINK) hangs there from the start (ajarmap.door(frame=));
//    that door is the found door D. F's twin THEN is args[0] + THEN_ID. D's far
//    side is built at both times (ajarthen.Times.far): the booth X. args[1] the
//    sector tag of the way on that keeps D's contract (AjarFoundWay); args[2]
//    the room of goes' fight number it is in. Where it stands makes no
//    difference.
//  * AjarFoundWay thing (20291): a shutter (shut.zs, AjarShutter: the same
//    args, ajartime.shutter) that is the room's way on, open by the contract
//    (below); it points (its angle) to the side that leads out of the room.
//
// The rules (R1 .. R5 of the lab's brief):
//  * R1, A FOUND DOOR. D hangs NOW at the start in F although nobody hung it
//    THEN. While it hangs there as it was found (not taken in this go) its
//    past is not settled, and it flickers (2026-12-02, PLAN.md "The found door
//    flickers"): by the level's tic, through a table of holds (OldLook), it wears in turn
//    the forty-year look of the old doors (their flaking AJQn, glow 40, the far
//    side's surround aged with it: AgeFar "Q") and its own plain look (AJDn,
//    glow 80, the surround young), old the larger share. It is no old door
//    (AjarDoor.IsOld is false): USE takes it as any door. Taken, carried or
//    hung anywhere it is the plain door, steady; its old door in F NOW is
//    steadily forty years old. The first taking of it as found in a go, by the
//    player, says "This door was found hanging.\nNobody has hung it yet."
//  * R2, OLD DOORS HOLD INSIDE A ROOM OF GOES (nothing new in code: then.zs and
//    plate.zs as they are). D hung in F THEN makes, at once, its old door in F
//    NOW (OldHang; F NOW is free, D was taken from it), which opens onto X NOW
//    and is "Rusted to its frame.". The old door is not one of the goes' doors
//    (DoorBegin knows only the doors there at the room's first entry): it comes
//    and goes with D's hanging THEN, which is. So at the start of every go
//    FirstDoors puts D back in F NOW (DoorSet: Unhang of F THEN, whose
//    OldUnhang takes the old door away; then Hang in F NOW), and an earlier
//    self's taking and hanging, done again at their tics (GhostDoors), make
//    the old door again at the tic they made it before. The player's hanging
//    of D in F THEN says, once a go, "Forty years on it still hangs there: the
//    door you found."
//  * R3, A DOOR CARRIED THROUGH THE NAILED CLOCKED DOORWAY in a room of goes:
//    nothing new (a carried door is in the player's hands wherever they walk;
//    an earlier self's is in dHold, and its record is where it walked, THEN or
//    NOW).
//  * R4, THE CONTRACT WAY (AjarFoundWay). The way on opens to the player who
//    comes up to it (alive, within APPROACH of its face, either side, before
//    its width) only while D hangs in F THEN (so its old door hangs in F NOW).
//    Otherwise it stays shut and says, once a go, "The green door back there
//    was found hanging.\nSomebody has yet to hang it there, forty years ago."
//    (D's colour, in lower case; 2026-12-02: it was "The door back there ...
//    Somebody has yet to hang it.", and before 2026-12-01 "The door you came
//    by ..."). Once the room is left by it (the room won) it stays open.
//  MAP34 (tools/map_borrowed.py, room 6) is this lab's room again
//  (map_found.found_room), fight 6, with ids of its own.
//  * R5, AN EARLIER SELF CANNOT HAVE WALKED THROUGH A WALL. Each tic, for each
//    earlier self whose record runs: if its place at the tic just played and
//    at the one before lie one by F (within NEAR of the frame's thing, which
//    stands in F's recess) and one by X's mouth (within NEAR of the middle of
//    D's far-side line at the same time), it went through F between them, at
//    that time (NOW or THEN, by which copy of F and X). X is sealed (the
//    generator asserts it), so nothing else takes a body between the two. If
//    no door that opens onto X at that time hangs in F at that time just then
//    (neither D nor its old door: the frame's door's far side, args[0], is X's
//    line at that time), the universe ends where the self is (EndUniverse,
//    apart). D or its old door both count: a self that walked through D NOW
//    may in a later go walk through D's old door.
//  * No line the player reads says "credit", "debt" or "paradox".

class AjarFoundDoor : Actor
{
	const THEN_ID = 20;             // a frame's line id THEN: its NOW twin's + THEN_ID (ajarthen.THEN_ID)
	const NEAR = 64;                // a self's place this near F's thing and X's mouth: one side of the passage each
	const APPROACH = 96;            // the player within this of the way on's face has come up to it

	AjarDoor door;                  // the found door
	AjarFrame fNow, fThen;
	int farNow, farThen;            // X's far-side line NOW and THEN
	Vector2 xNow, xThen;            // the middles of those lines
	bool known;
	bool asFound;                   // D hangs in F NOW as it was found, not taken in this go
	AjarGoLog goLog;                // the go that is on (a new log: a new go)
	bool takenSaid, hungSaid, waySaid, hadIt;
	string aged;                    // the surround of X's mouth NOW as last aged ("Q" or "")
	bool wasOld;                    // D's old door hung in F NOW at the last Look
	// (the tests) what was said and seen
	int takenSays, hungSays, waySays, walls, wallGo, wallAt;
	int oldAt;                      // the go's tic at which D's old door last came into F NOW (-1: not in this go)

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static AjarFoundDoor Of(int way)
	{
		let it = ThinkerIterator.Create("AjarFoundDoor");
		AjarFoundDoor f;
		while (f = AjarFoundDoor(it.Next())) if (!way || f.args[1] == way) return f;
		return null;
	}

	AjarHandler Doors() { return AjarHandler(EventHandler.Find("AjarHandler")); }
	AjarTimeHandler Th() { return AjarTimeHandler(EventHandler.Find("AjarTimeHandler")); }

	bool Know()
	{
		if (known) return door != null;
		let h = Doors();
		if (!h) return false;
		known = true;
		fNow = h.FindFrame(args[0]);
		fThen = h.FindFrame(args[0] + THEN_ID);
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[2] == args[0] && !d.IsOld() && !d.IsShadow() && !d.IsPair()) { door = d; break; }
		if (!door || !fNow || !fThen) { door = null; return false; }
		farNow = door.ownFar ? door.ownFar : door.args[0];
		farThen = farNow + THEN_ID;
		Line a = h.FindLine(farNow), b = h.FindLine(farThen);
		if (a) xNow = (a.v1.p + a.v2.p) / 2;
		if (b) xThen = (b.v1.p + b.v2.p) / 2;
		asFound = door.frame == fNow;
		oldAt = -1;
		return true;
	}

	bool InRoom(AjarTimeHandler th) { return th && th.goes && th.fight == args[2]; }
	// D's contract is kept: it hangs in F THEN
	bool Kept() { return door && fThen && door.frame == fThen; }
	// D's old door hangs in F NOW
	bool OldNow() { return fNow && fNow.door && fNow.door.IsOld() && fNow.door.oldOf == door; }

	override void Tick()
	{
		Super.Tick();
		if (!Know()) return;
		let h = Doors();
		let th = Th();
		if (!h || !th) return;
		bool inRoom = InRoom(th);
		// a new go (or every go forgotten): its lines may be said again, and D is as found if it hangs in F NOW
		AjarGoLog lg = inRoom && th.logs.Size() ? th.logs[th.logs.Size() - 1] : null;
		if (lg != goLog)
		{
			goLog = lg;
			takenSaid = hungSaid = waySaid = hadIt = false;
			asFound = door.frame == fNow;
			oldAt = -1;
		}
		bool was = asFound;
		if (door.frame != fNow) asFound = false;
		bool holds = h.carried == door;
		// R1: the first taking of it as found in a go
		if (holds && !hadIt && was && !takenSaid)
		{
			takenSaid = true;
			takenSays++;
			h.Say("This door was found hanging.\nNobody has hung it yet.");
		}
		// R2: the player has hung it THEN, in F's twin
		if (!holds && hadIt && Kept() && !hungSaid)
		{
			hungSaid = true;
			hungSays++;
			h.Say("Forty years on it still hangs there: the door you found.");
		}
		hadIt = holds;
		if (OldNow()) { if (oldAt < 0 && inRoom) oldAt = th.ot - 1; }
		else oldAt = -1;
		Look(h);
		if (inRoom && !th.paradox) WallWatch(th);
		if (inRoom && !th.paradox) WayTell(h, th);
	}

	// R1: as found it flickers between the plain door's look and the forty-year look (its past is not settled), and
	// the surround of X's mouth NOW with it; its old door, once there, is old and so is the surround, steadily
	const CYCLE = 128;              // the sum of the holds (OldLook)

	// the look the found door wears at the level's tic t while it hangs as found: forty years old (true) or plain
	static bool OldLook(int t)
	{
		// the holds, in tics: old first, then plain, and so on; 90 of the 128 old
		static const int holds[] = { 30, 10, 12, 6, 40, 14, 8, 8 };
		int k = t % CYCLE;
		for (int i = 0; i < 8; i++)
		{
			if (k < holds[i]) return !(i & 1);
			k -= holds[i];
		}
		return true;
	}

	bool Flickers() { return asFound && door.frame == fNow && !door.bInvisible; }

	void Look(AjarHandler h)
	{
		static const name fifty[] = { 'AJQ1', 'AJQ1', 'AJQ2', 'AJQ3', 'AJQ4', 'AJQ5', 'AJQ6' };
		static const name plain[] = { 'AJD1', 'AJD1', 'AJD2', 'AJD3', 'AJD4', 'AJD5', 'AJD6' };
		int c = clamp(door.Colour(), 1, 6);
		bool flick = Flickers();
		bool old = flick && OldLook(level.maptime);
		int oldSpr = GetSpriteIndex(fifty[c]), plainSpr = GetSpriteIndex(plain[c]);
		if (old)
		{
			if (door.sprite != oldSpr || door.glowR != 40)
			{
				door.sprite = oldSpr;
				door.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[c], 40, 40, 0, (0, 0, 56));
				door.glowR = 40;
			}
		}
		else if (door.sprite == oldSpr)
		{
			// the plain look again (the flicker's other half, or no longer as found): as any hung door shows, or, carried
			// (hidden), only its sprite
			if (door.frame && !door.bInvisible) door.Show();
			else door.sprite = plainSpr;
		}
		// the surround: then.zs ages it with the old door (OldHang "Q") and makes it young again when the old door goes
		// (OldUnhang ""); what it last did is what the surround is
		bool on = OldNow();
		if (on != wasOld) { wasOld = on; aged = on ? "Q" : ""; }
		string age = old || on ? "Q" : "";
		if (age != aged) { aged = age; h.AgeFar(farNow, c, age); }
	}

	// R5: an earlier self that went through F while no door onto X hung there
	int Through(Vector2 a, Vector2 b)
	{
		for (int w = 0; w < 2; w++)
		{
			Vector2 fp = (w ? fThen : fNow).pos.xy, xp = w ? xThen : xNow;
			bool af = (a - fp).Length() < NEAR, bf = (b - fp).Length() < NEAR;
			bool ax = (a - xp).Length() < NEAR, bx = (b - xp).Length() < NEAR;
			if ((af && bx) || (ax && bf)) return w;
		}
		return -1;
	}

	void WallWatch(AjarTimeHandler th)
	{
		int j = th.ot - 1;              // the tic of the record the earlier selves were just put at (GoesTick)
		for (int i = 0; i < th.takes.Size() - 1 && i < th.ghosts.Size(); i++)
		{
			AjarTake t = th.takes[i];
			if (!th.ghosts[i] || j < 1 || j >= t.x.Size()) continue;
			int w = Through((t.x[j - 1], t.y[j - 1]), (t.x[j], t.y[j]));
			if (w < 0) continue;
			AjarFrame f = w ? fThen : fNow;
			int far = w ? farThen : farNow;
			if (f.door && f.door.args[0] == far) continue;     // D, or its old door: it opens onto X
			walls++; wallGo = i + 1; wallAt = j;
			if (CVar.GetCVar("ajar_autotest").GetInt())
				Console.Printf("AJARTEST info found wall: go %d's self through frame %d at ot %d, %s", i + 1, f.args[0], j,
					f.door ? "another door there" : "nothing there");
			let mo = PlayerPawn(players[consoleplayer].mo);
			if (mo) th.EndUniverse(mo, i, "You changed the past, and your earlier self walked through a door\nthat was not there. This timeline cannot be.", true);
			return;
		}
	}

	// R4: the way on
	AjarFoundWay Way()
	{
		let it = ThinkerIterator.Create("AjarFoundWay");
		AjarFoundWay w;
		while (w = AjarFoundWay(it.Next())) if (w.args[0] == args[1]) return w;
		return null;
	}

	static bool Before(AjarShutter w, Actor a, double reach)
	{
		w.Know();
		Vector2 d = AngleToVector(w.angle), n = (-d.y, d.x), r = a.pos.xy - w.pos.xy;
		bool alongX = abs(d.x) > abs(d.y);
		double half = (alongX ? w.y2 - w.y1 : w.x2 - w.x1) / 2, thick = (alongX ? w.x2 - w.x1 : w.y2 - w.y1) / 2;
		return a.health > 0 && abs(r dot n) <= half + 8 && abs(r dot d) <= thick + reach;
	}

	bool WayOpen(AjarShutter w)
	{
		let th = Th();
		if (!th || !Know()) return false;
		if (th.won.Find(args[2]) < th.won.Size()) return true;      // the room is over: left by it
		let mo = players[consoleplayer].mo;
		return InRoom(th) && !th.paradox && mo && Before(w, mo, APPROACH) && Kept();
	}

	void WayTell(AjarHandler h, AjarTimeHandler th)
	{
		let w = Way();
		let mo = players[consoleplayer].mo;
		if (!w || !mo || waySaid || Kept() || !Before(w, mo, APPROACH)) return;
		waySaid = true;
		waySays++;
		h.Say(String.Format("The %s door back there was found hanging.\nSomebody has yet to hang it there, forty years ago.", door.Label().MakeLower()));
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info found way refused at ot %d (go %d)", th.ot, th.takes.Size());
	}
}

// The way on of a room with a found door: open by its contract (AjarFoundDoor, R4).
class AjarFoundWay : AjarShutter
{
	override bool Wants()
	{
		let fd = AjarFoundDoor.Of(args[0]);
		return fd && fd.WayOpen(self);
	}
}
