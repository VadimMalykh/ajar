// MAP17 "Made to Order" (tools/map_dispatch.py): the goods dispatch. The
// hopper, the checkers and their lamps, and the smoke tests. The crate and
// the stations that stamp it are the belt lab's (belt.zs).

// The hopper (20096): it issues a crate onto the belt it stands on, one on
// the line at a time: the first at once, the next AGAIN tics after the last
// is gone. It takes a crate back (gone in a puff) when it has stood still
// for STILL tics: not moved on along the line (east: all belts run east) by
// more than ON (pressed against someone it creeps a unit or two), at an
// empty frame or held behind someone; or when it has not moved on by FAR in
// STILL + LATE tics: rocking in a doorway that sends it back against a belt
// (each time through it gains or loses a little, so ON is not enough); when it has more than MOST stamps (a ring);
// or when it is off the line (args[0], args[1], args[2]: the tags of the line's
// sectors: the belts, the bay's scale, the returns room's chutes where they run north; along those, north is on as
// east is). That is all a reject is. args[3] 1: the returns hopper (the returns room, PLAN.md "MAP17: the returns
// room, as built"): its crates are returned ones (AjarCrate.returned), which the press's checker and the kiln's
// scale read for their returned orders.
// It issues none while the player or a monster stands under the chute or in
// the store's mouth behind it (GUARD: the box from BACK behind the hopper to
// AHEAD before it, SIDE either side of the belt's middle): the wait starts
// again once they are gone. (The store behind the hopper is reached by
// walking up the belt against it, MAP17's third secret.)
class AjarHopper : Actor
{
	const STILL = 350;
	const AGAIN = 70;
	const MOST = 6;
	const ON = 8;
	const FAR = 64;
	const LATE = 35;
	const BACK = 64;
	const AHEAD = 64;
	const SIDE = 48;
	AjarCrate crate;
	Array<int> line, chutes;
	int wait, issued, takenBack, issuedAt, takenAt, markTic, farTic;
	int heldAt, holds;
	Vector2 takenFrom;          // where the last was taken back
	int crateCame;              // the tic the crate last came into another sector          // the last tic someone in the way held the next crate back, and how many tics in all
	double progress, mark, farMark;
	Vector2 last;
	string why;                 // why the last was taken back
	string stampsTaken;         // ... and its stamps
	bool paused;                // (the smoke tests: no more crates)

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOSECTOR
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		for (int k = 0; k < 3; k++)
		{
			if (!args[k]) continue;
			let it = level.CreateSectorTagIterator(args[k]);
			int i;
			while ((i = it.Next()) >= 0) { line.Push(i); if (k == 2) chutes.Push(i); }
		}
	}

	bool OnLine(Actor a) { return a && line.Find(a.CurSector.Index()) < line.Size(); }
	static bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0; }

	// The stores (PLAN.md, "MAP17: the line delivers"): the STORES lever in the hall (Thing_Activate on the hopper,
	// once) stops the crates and has the hopper drop STORES onto the belt under the chute, one every EVERY tics (the
	// first FIRST after the pull), each facing east; the monsters asleep and deaf (bAmbush: only seeing the player
	// wakes them). The crate on the line when it is pulled goes its way under the rules below. Once the last is out
	// from under the chute (clear of the guard's box), crates again, AGAIN tics later. The guard holds a drop as it
	// holds a crate: not while the player or a living monster is under the chute.
	static const class<Actor> STORES[] = { "Medikit", "DoomImp", "ShellBox", "ShotgunGuy", "Stimpack", "ExplosiveBarrel",
		"Demon", "RocketBox", "DoomImp", "ClipBox" };
	const FIRST = 35;
	const EVERY = 50;
	bool pulled;                // the lever was pulled
	int pulledAt, storesWait, dropped, storesDoneAt;
	Array<Actor> delivered;        // what was dropped, in order (the tests read it)
	Array<int> droppedAt;

	override void Activate(Actor activator)
	{
		if (pulled) return;
		pulled = true;
		pulledAt = level.maptime;
		storesWait = FIRST;
		if (Testing()) Console.Printf("AJARTEST info the STORES lever pulled at t=%d, %s", level.maptime,
			crate ? String.Format("a crate on the line at (%.1f,%.1f)", crate.pos.x, crate.pos.y) : "no crate on the line");
	}

	bool Delivering() { return pulled && !storesDoneAt; }

	// What a delivered monster drops when the press kills it (PLAN.md, "Four small owed items", 2026-12-09): the
	// sergeant's shotgun. Doom tosses a drop aside, and in about 1 run of 4 it came down over a curb of the press
	// hall's belt and stayed there. So once one of the stores dies under the press or in its hatch, what it drops in
	// the next WATCH tics is set down on the belt's middle (the press's y) at the x where it died, at rest: it rides
	// to the bay with the rest. Only the stores' monsters, only under the press: every other drop is Doom's.
	const WATCH = 70;
	Array<Actor> dead;             // the stores' monsters that died, while their drop is watched for
	Array<int> deadAt;
	Array<double> deadX;           // where each died, if under the press (else -1: its drop is left as Doom leaves it)
	Array<Actor> setDown;          // what was set down on the belt (once each)

	void MindTheDrops()
	{
		AjarBeltPress press = AjarBeltPress.Find();
		if (!press) return;
		for (int k = 0; k < delivered.Size(); k++)
		{
			Actor a = delivered[k];
			if (!a || !a.bIsMonster || a.health > 0 || dead.Find(a) < dead.Size()) continue;
			dead.Push(a); deadAt.Push(level.maptime);
			bool under = abs(a.pos.x - press.pos.x) < 96 && abs(a.pos.y - press.pos.y) < 48;
			deadX.Push(under ? a.pos.x : -1);
		}
		for (int k = 0; k < dead.Size(); k++)
		{
			Actor a = dead[k];
			if (!a || deadX[k] < 0 || level.maptime - deadAt[k] > WATCH) continue;
			let it = BlockThingsIterator.CreateFromPos(a.pos.x, a.pos.y, a.pos.z, 128, 96, false);
			while (it.Next())
			{
				let g = Inventory(it.thing);
				// (the stores' own supplies count as dropped too, being spawned in play: not theirs to move)
				if (!g || !g.bDropped || g.Owner || setDown.Find(g) < setDown.Size() || delivered.Find(g) < delivered.Size()) continue;
				Vector2 at = (deadX[k], press.pos.y);
				Sector s = level.PointInSector(at);
				g.SetOrigin((at, s.floorplane.ZatPoint(at)), false);
				g.vel = (0, 0, 0);
				setDown.Push(g);
				if (Testing()) Console.Printf("AJARTEST info the press killed a %s: its %s set down on the belt's middle at (%.1f,%.1f,%.1f) t=%d",
					a.GetClassName(), g.GetClassName(), g.pos.x, g.pos.y, g.pos.z, level.maptime);
			}
		}
	}

	void Deliver()
	{
		if (dropped >= STORES.Size())
		{
			// the last is out from under the chute (or gone): crates again
			Actor last = delivered.Size() ? delivered[delivered.Size() - 1] : null;
			if (last && !last.bDestroyed && last.pos.x - last.radius < pos.x + AHEAD && abs(last.pos.y - pos.y) < SIDE) return;
			storesDoneAt = level.maptime;
			wait = AGAIN;
			if (Testing()) Console.Printf("AJARTEST info the stores all out from under the chute at t=%d: crates again", level.maptime);
			return;
		}
		if (storesWait > 0) { storesWait--; return; }
		if (InTheWay()) return;
		Sector s = level.PointInSector(pos.xy);
		let a = Actor.Spawn(STORES[dropped], (pos.xy, s.floorplane.ZatPoint(pos.xy)), ALLOW_REPLACE);
		if (!a) return;
		if (!a.TestMobjLocation()) { a.ClearCounters(); a.Destroy(); return; }     // something stands there: next tic
		a.angle = 0;
		if (a.bIsMonster) a.bAmbush = true;
		delivered.Push(a);
		droppedAt.Push(level.maptime);
		dropped++;
		storesWait = EVERY - 1;
		if (Testing()) Console.Printf("AJARTEST info the stores: %d %s dropped t=%d", dropped, a.GetClassName(), level.maptime);
	}

	override void Tick()
	{
		if (crate && crate.bDestroyed) crate = null;
		if (Delivering()) Deliver();
		if (pulled) MindTheDrops();
		if (!crate)
		{
			if (paused || Delivering()) return;
			if (InTheWay()) { wait = AGAIN; heldAt = level.maptime; holds++; return; }
			if (wait > 0) { wait--; return; }
			Issue();
			return;
		}
		Vector2 step = crate.pos.xy - last;
		last = crate.pos.xy;
		bool chute = chutes.Find(crate.CurSector.Index()) < chutes.Size();    // (running north: north is the way along)
		if (step.Length() < 64) progress += chute ? step.y : step.x;   // (a step through a door is no way along)
		if (progress > mark + ON) { mark = progress; markTic = level.maptime; }
		if (progress > farMark + FAR) { farMark = progress; farTic = level.maptime; }
		string w = "";
		if (crate.stamps.Size() > MOST) w = "stamps";
		else if (!OnLine(crate)) w = "off";
		else if (level.maptime - markTic >= STILL) w = "still";
		else if (level.maptime - farTic >= STILL + LATE) w = "rocking";
		if (w != "") TakeBack(w);
	}

	// the player or a living monster under the chute or in the store's mouth
	bool InTheWay()
	{
		let it = BlockThingsIterator.CreateFromPos(pos.x, pos.y, pos.z, 64, BACK + AHEAD, false);
		while (it.Next())
		{
			Actor a = it.thing;
			if (!a || !(a.player || a.bIsMonster) || a.health <= 0) continue;
			if (a.pos.x + a.radius > pos.x - BACK && a.pos.x - a.radius < pos.x + AHEAD && abs(a.pos.y - pos.y) < SIDE + a.radius)
				return true;
		}
		return false;
	}

	// its crate came into another sector (AjarCrate.Tick): off the line, it goes now
	void Arrived()
	{
		crateCame = level.maptime;
		if (crate && !crate.bDestroyed && !OnLine(crate)) TakeBack("off");
	}

	void Issue()
	{
		Sector s = level.PointInSector(pos.xy);
		Vector3 at = (pos.xy, s.floorplane.ZatPoint(pos.xy));
		let c = AjarCrate(Spawn("AjarCrate", at, ALLOW_REPLACE));
		if (!c) return;
		if (!c.TestMobjLocation()) { c.Destroy(); return; }      // someone stands under the hopper: next tic
		crate = c;
		c.returned = args[3] == 1;
		issued++;
		issuedAt = level.maptime;
		last = c.pos.xy;
		progress = mark = farMark = 0;
		markTic = farTic = level.maptime;
		if (Testing()) Console.Printf("AJARTEST crateIssued n=%d t=%d", issued, level.maptime);
	}

	void TakeBack(string w)
	{
		why = w;
		takenFrom = crate.pos.xy;
		stampsTaken = crate.StampList();
		takenBack++;
		takenAt = level.maptime;
		Spawn("ItemFog", crate.pos, ALLOW_REPLACE);
		crate.A_StartSound("misc/spawn", CHAN_AUTO, CHANF_DEFAULT, 0.6);
		if (Testing())
			Console.Printf("AJARTEST crateTakenBack why=%s stamps=%s at (%.1f,%.1f) t=%d issued t=%d", w, stampsTaken,
				crate.pos.x, crate.pos.y, level.maptime, issuedAt);
		crate.Destroy();
		crate = null;
		wait = AGAIN;
	}
}

// A checker (20097): a stretch of belt or a scale (the sector it stands in)
// that reads the stamps of a crate coming onto it (AjarCrate.Tick). args[0]:
// the order it wants, as digits (13 is RED then GREEN), and args[1] the tag
// it opens (Door_Open) when a crate comes stamped exactly so; args[2] and
// args[3] a second order and what that opens (the bay's hidden one), or 0;
// args[4] which it is (1 the press's checker, 2 the kiln's scale, 3 the
// bay's), plus ten times the tag a crate with no stamps at all opens (the
// bay's blank one; none if 0). Filled, an order stays filled; a checker
// whose orders are filled says nothing more. Until then a crate that matches
// none is refused: its lamp (AjarCheckLamp) flashes red, a clunk, and a line
// saying what it wanted and what came, or, once only hidden orders are left,
// that it has no order for that. It does not stop the crate: refusing is all
// it does.
// The press's checker and the kiln's scale (Which() 1, 2) have a returned
// order as their second (args[2]; args[3] 0): PLAN.md, "MAP17: the returns
// room, as built". Only a returned crate (AjarCrate.returned, from the
// returns hopper) fills it, and they read one again each time it comes round
// with more stamps (AjarCrate.Tick). Once its own order is filled such a
// checker reads only returned crates; one whose stamps begin either checker's
// returned order still waiting is on its way and passes unremarked, any other
// is refused ("... for returns"; the returned order's lamp flashes). What a
// returned order opens is the AjarOrderGates' (the shutter on the bay's order
// and a returned one; the cabinet on both returned).
class AjarChecker : Actor
{
	Sector home;
	bool filled, filled2, filled3;
	int refusedAt, filledAt, filledAt2, filledAt3, reads, refusals;
	int retRefusedAt, retRefusals, onTheirWay;     // (the returned order's)
	string lastRead, lastSaid;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOSECTOR
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		home = level.PointInSector(pos.xy);
	}

	static string Colour(int c) { return c == 1 ? "RED" : c == 2 ? "BLUE" : c == 3 ? "GREEN" : String.Format("%d", c); }

	static string Wanted(int code)
	{
		string s = "";
		for (; code > 0; code /= 10) s = Colour(code % 10) .. (s.Length() ? ", " .. s : "");
		return s;
	}

	static string Came(AjarCrate c)
	{
		if (!c.stamps.Size()) return "unstamped";
		string s = "";
		for (int i = 0; i < c.stamps.Size(); i++) s = s .. (i ? ", " : "") .. Colour(c.stamps[i]);
		return s;
	}

	// the stamps as the digits of an order; -1 if they cannot be one
	static int Code(AjarCrate c)
	{
		if (c.stamps.Size() > 6) return -1;
		int code = 0;
		for (int i = 0; i < c.stamps.Size(); i++)
		{
			if (c.stamps[i] < 1 || c.stamps[i] > 9) return -1;
			code = code * 10 + c.stamps[i];
		}
		return code;
	}

	int Which() { return args[4] % 10; }
	int BlankTag() { return args[4] / 10; }
	string Name() { return Which() == 1 ? "The press's checker" : Which() == 2 ? "The kiln's scale" : "The bay's scale"; }
	bool Done() { return filled && (!args[2] || filled2) && (!BlankTag() || filled3); }
	bool HasReturns() { return Which() != 3 && args[2]; }

	// do the stamps begin a returned order still waiting, this checker's or the other's?
	static bool OnItsWay(AjarCrate c)
	{
		let it = ThinkerIterator.Create("AjarChecker");
		AjarChecker k;
		while (k = AjarChecker(it.Next()))
		{
			if (!k.HasReturns() || k.filled2) continue;
			int want = k.args[2], n = 0;
			for (int w = want; w > 0; w /= 10) n++;
			if (c.stamps.Size() >= n) continue;
			int head = want;
			for (int i = c.stamps.Size(); i < n; i++) head /= 10;
			if (head == Code(c) || !c.stamps.Size()) return true;
		}
		return false;
	}

	void Say(string msg)
	{
		lastSaid = msg;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(msg);
	}

	void Open(int tag) { if (tag) level.ExecuteSpecial(11 /* Door_Open */, null, null, false, tag, Which() == 3 ? 16 : 32); }

	void Read(AjarCrate c)
	{
		if (Done()) return;
		if (HasReturns() && filled && !c.returned) return;      // (its own order filled: only returned crates now)
		reads++;
		lastRead = c.StampList();
		int code = Code(c);
		string result;
		if (!filled && code == args[0])
		{
			filled = true;
			filledAt = level.maptime;
			Open(args[1]);
			c.A_StartSound("switches/exitbutn", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NONE);
			static const string opens[] = { "", "The steel door from the hall slides open.",
				"The steel door to the dispatch wing slides open,\nand in the hall the RETURNS plate goes up.", "" };
			string then = Which() == 3 ? AjarOrderGate.Update() : opens[clamp(Which(), 0, 3)];
			if (Which() == 3 && then == "") then = "The BAY lamp by the shutter lights. The shutter waits for returns.";
			Say(String.Format("%s passes the crate: %s, as ordered.\n%s", Name(), Wanted(args[0]), then));
			result = "filled";
		}
		else if (HasReturns() && !filled2 && c.returned && code == args[2])
		{
			filled2 = true;
			filledAt2 = level.maptime;
			c.A_StartSound("switches/exitbutn", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NONE);
			string then = AjarOrderGate.Update();
			if (then == "") then = "The RETURNS lamp by the shutter lights.";
			Say(String.Format("%s passes the returned crate: %s, as wanted.\n%s", Name(), Wanted(args[2]), then));
			result = "filled2";
		}
		else if (HasReturns() && c.returned && OnItsWay(c))
		{
			onTheirWay++;
			result = "onItsWay";
		}
		else if (HasReturns() && filled)
		{
			retRefusedAt = level.maptime;
			retRefusals++;
			c.A_StartSound("plats/pt1_stop", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NORM);
			Say(String.Format("%s wants %s for returns. This one came %s.", Name(), Wanted(args[2]), Came(c)));
			result = "refusedReturn";
		}
		else if (Which() == 3 && args[2] && !filled2 && code == args[2])
		{
			filled2 = true;
			filledAt2 = level.maptime;
			Open(args[3]);
			c.A_StartSound("misc/secret", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NONE);
			Say(String.Format("%s passes the crate: %s.\nNobody ordered that here, but a panel south of the shutter slides open.", Name(), Wanted(args[2])));
			result = "filled2";
		}
		else if (BlankTag() && !filled3 && !c.stamps.Size())
		{
			filled3 = true;
			filledAt3 = level.maptime;
			Open(BlankTag());
			c.A_StartSound("misc/secret", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NONE);
			Say(String.Format("%s passes the crate: unstamped.\nNobody ordered a blank one, but a panel north of the shutter slides open.", Name()));
			result = "filled3";
		}
		else
		{
			refusedAt = level.maptime;
			refusals++;
			c.A_StartSound("plats/pt1_stop", CHAN_AUTO, CHANF_DEFAULT, 1, ATTN_NORM);
			if (!filled) Say(String.Format("%s wants %s. This one came %s.", Name(), Wanted(args[0]), Came(c)));
			else if (!c.stamps.Size()) Say(String.Format("%s has no order for an unstamped crate.", Name()));
			else Say(String.Format("%s has no order for a crate stamped %s.", Name(), Came(c)));
			result = "refused";
		}
		if (AjarHopper.Testing())
			Console.Printf("AJARTEST checker=%d read=%s result=%s t=%d", Which(), lastRead.Length() ? lastRead : "-", result, level.maptime);
	}
}

// What opens on more than one order (20730; PLAN.md, "MAP17: the returns room, as built"): args[0] the tag it opens
// (Door_Open), args[1] on what: 1 the bay's order and a returned one, either (the shutter); 2 both returned orders
// (the cabinet in the returns room). Checked when an order is filled (Update, by the checker, so that what it says
// says what opened) and every tic after (a game loaded).
class AjarOrderGate : Actor
{
	bool opened;
	int openedAt;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOSECTOR
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	bool Due()
	{
		AjarChecker press, kiln, bay;
		let it = ThinkerIterator.Create("AjarChecker");
		AjarChecker k;
		while (k = AjarChecker(it.Next()))
		{
			if (k.Which() == 1) press = k;
			else if (k.Which() == 2) kiln = k;
			else if (k.Which() == 3) bay = k;
		}
		bool r1 = press && press.filled2, r2 = kiln && kiln.filled2;
		if (args[1] == 1) return bay && bay.filled && (r1 || r2);
		if (args[1] == 2) return r1 && r2;
		return false;
	}

	string Open()
	{
		if (opened || !Due()) return "";
		opened = true;
		openedAt = level.maptime;
		level.ExecuteSpecial(11 /* Door_Open */, null, null, false, args[0], 16);
		if (AjarHopper.Testing()) Console.Printf("AJARTEST gateOpened tag=%d kind=%d t=%d", args[0], args[1], level.maptime);
		return args[1] == 1 ? "The shutter in the bay rolls up: the way out." : "In the returns room a cabinet opens.";
	}

	// every gate that is due opens now; what they open, a line each
	static string Update()
	{
		string s = "";
		let it = ThinkerIterator.Create("AjarOrderGate");
		AjarOrderGate g;
		while (g = AjarOrderGate(it.Next()))
		{
			string w = g.Open();
			if (w != "") s = s .. (s != "" ? "\n" : "") .. w;
		}
		return s;
	}

	static bool Opens(int tag)
	{
		let it = ThinkerIterator.Create("AjarOrderGate");
		AjarOrderGate g;
		while (g = AjarOrderGate(it.Next())) if (g.opened && g.args[0] == tag) return true;
		return false;
	}

	override void Tick()
	{
		if (!opened) Open();
	}
}

// A checker's lamp (20098), on its notice board: args[0] the checker's thing
// id. Dark; flashing red for four seconds after a refusal; green once its
// order (the first, for the bay) is filled. args[1], the returns room's (PLAN.md, "MAP17: the returns room, as
// built"): 1 red until the checker's order is filled, then green (the RETURNS plate's lamp in the hall, on the kiln's
// scale: the plate rises with steel door B); 2 the checker's returned order: green once filled, flashing red after a
// returned crate is refused; 3 green once a returned order is filled, either (args[0] 0: by the shutter, RETURNS);
// 4 green once the checker's order is filled, else dark (by the shutter, BAY).
class AjarCheckLamp : Actor
{
	AjarChecker c;
	int shown;

	Default
	{
		Radius 6;
		Height 24;
		+NOBLOCKMAP +DONTTHRUST +NOTELEPORT
	}
	States
	{
	Spawn:
		AJQL A -1;
		Stop;
	Lit:                        // only so that these are loaded
		AJQL BC -1 Bright;
		Stop;
	}

	override void Tick()
	{
		Super.Tick();
		if (!c && args[0])
		{
			let it = level.CreateActorIterator(args[0], "AjarChecker");
			c = AjarChecker(it.Next());
		}
		int f = 0;
		int mode = args[1];
		if (mode == 1) f = c && c.filled ? 2 : 1;
		else if (mode == 2)
		{
			if (c && c.filled2) f = 2;
			else if (c && c.retRefusedAt && level.maptime - c.retRefusedAt < 140 && (level.maptime - c.retRefusedAt) % 16 < 10) f = 1;
		}
		else if (mode == 3)
		{
			let it = ThinkerIterator.Create("AjarChecker");
			AjarChecker k;
			while (k = AjarChecker(it.Next())) if (k.HasReturns() && k.filled2) f = 2;
		}
		else if (mode == 4) f = c && c.filled ? 2 : 0;
		else if (c && c.filled) f = 2;
		else if (c && c.refusedAt && level.maptime - c.refusedAt < 140 && (level.maptime - c.refusedAt) % 16 < 10) f = 1;
		frame = f;
		bBright = f > 0;
		if (f != shown)
		{
			shown = f;
			if (f) A_AttachLight('lamp', DynamicLight.PointLight, f == 2 ? 0x40FF60 : 0xFF3020, 56, 56, 0, (0, 0, 12));
			else A_RemoveLight('lamp');
		}
	}
}

// The way out (20099), a thing in the middle of the night room: args[0] and
// args[1] half the room's size along x and y (with its two doors' recesses),
// args[2] the brass frame's line id, args[3] the colour of the door whose far
// side is in the room (VIOLET). The brass frame does not take that door
// (ajarmap.way_home(barred=)); the way out has to come round the line.
// For the player a station is a room from its door's far side to its outlet
// frame: the kiln (GREEN, outlet 103) and labelling (BLUE, outlet 104); the
// press is none (its cell is a dead end). The ring is closed when the brass
// frame holds the door of a station whose outlet holds VIOLET, or holds the
// other station's door, whose outlet holds VIOLET. Each time it becomes
// closed it says so. While it is closed, the player coming into the night
// room through either of its doors (out of the brass frame, or out of
// VIOLET's far side: a step through a portal, not a walk) ends the level;
// by the corridor ends nothing, and leaving ends nothing. Nothing is
// nailed: a door of the ring taken down opens it again.
class AjarRing : Actor
{
	const CAUSE = 9;            // ambush cause 40 + CAUSE: the ring closed for the first time
	bool closed, wasIn, exited;
	int closings, closedAt, openedAt;
	Vector2 last;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOSECTOR
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	// the outlet of the station a door opens onto, for the player; 0 if none
	static int Outlet(AjarDoor d)
	{
		if (!d || d.IsPair()) return 0;
		return d.args[1] == 3 ? 103 : d.args[1] == 2 ? 104 : 0;
	}

	bool Closes(AjarHandler h)
	{
		AjarFrame brass = h.FindFrame(args[2]);
		AjarDoor d = brass ? brass.door : null;
		for (int i = 0; i < 2; i++)
		{
			int o = Outlet(d);
			if (!o) return false;
			AjarFrame f = h.FindFrame(o);
			d = f ? f.door : null;
			if (d && !d.IsPair() && d.args[1] == args[3]) return true;
		}
		return false;
	}

	bool InRoom(Vector2 p) { return abs(p.x - pos.x) < args[0] && abs(p.y - pos.y) < args[1]; }

	override void Tick()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h || exited) return;
		bool now = Closes(h);
		if (now != closed)
		{
			closed = now;
			if (now)
			{
				closings++;
				closedAt = level.maptime;
				h.Say("The line runs round through the way out.\nGo round.");
			}
			else openedAt = level.maptime;
			if (AjarHopper.Testing()) Console.Printf("AJARTEST ring%s n=%d t=%d", now ? "Closed" : "Opened", closings, level.maptime);
		}
		Actor mo = players[consoleplayer].mo;
		if (!mo) return;
		bool inside = InRoom(mo.pos.xy);
		if (closed && inside && !wasIn && (mo.pos.xy - last).Length() > 64 && mo.health > 0)
		{
			exited = true;
			if (AjarHopper.Testing())
				Console.Printf("AJARTEST ringOut by=%s at (%.0f,%.0f) t=%d", mo.pos.x > pos.x ? "brass" : "violet", mo.pos.x, mo.pos.y, level.maptime);
			level.ExecuteSpecial(243 /* Exit_Normal */, mo, null, false, 0);
		}
		last = mo.pos.xy;
		wasIn = inside;
	}
}

extend class AjarHandler
{
	// ajarmap.ambush's cause 40 + a tag: the order whose checker opens that tag
	// is filled; 40 + AjarRing.CAUSE: the way out's ring has been closed
	bool CheckerOpened(int tag)
	{
		if (tag == AjarRing.CAUSE)
		{
			let r = AjarRing(ThinkerIterator.Create("AjarRing").Next());
			return r && r.closings > 0;
		}
		if (AjarOrderGate.Opens(tag)) return true;          // (the shutter, the cabinet: on more than one order)
		let it = ThinkerIterator.Create("AjarChecker");
		AjarChecker k;
		while (k = AjarChecker(it.Next()))
			if ((k.filled && k.args[1] == tag) || (k.filled2 && k.args[3] == tag) || (k.filled3 && k.BlankTag() == tag)) return true;
		return false;
	}

	// the hall's hopper (thing id 170), the returns room's (174)
	AjarHopper Hopper() { return AjarHopper(level.CreateActorIterator(170, "AjarHopper").Next()); }
	AjarHopper ReturnsHopper() { return AjarHopper(level.CreateActorIterator(174, "AjarHopper").Next()); }
	AjarOrderGate Gate(int tag)
	{
		let it = ThinkerIterator.Create("AjarOrderGate");
		AjarOrderGate g;
		while (g = AjarOrderGate(it.Next())) if (g.args[0] == tag) return g;
		return null;
	}

	AjarChecker Checker(int which)
	{
		let it = ThinkerIterator.Create("AjarChecker");
		AjarChecker k;
		while (k = AjarChecker(it.Next())) if (k.Which() == which) return k;
		return null;
	}

	AjarRing Ring() { return AjarRing(ThinkerIterator.Create("AjarRing").Next()); }

	// --- the smoke tests: MAP=MAP17 MODE=1..5 tools/smoke.sh ---------------------
	// The scripts go in steps: each waits for what it needs (a crate to come
	// somewhere, a door to open) and then goes on. The player is god-moded
	// and unseen; Doom's monsters are gone (mode 1 by the walkthrough's rule,
	// the others by the script).
	int mtoStep, mtoAt;          // the step, and the tic it began
	int mtoFails;
	AjarCrate mtoCrate;
	Actor mtoBlock;
	double mtoX, mtoY;
	int mtoT1, mtoT2, mtoN;
	string mtoS;
	bool mtoFlag, mtoFlag2;

	int mtoAgain, mtoNotHome;      // (MODE=20) a step walked once more
	void MtoNext(int t) { mtoStep++; mtoAt = t; mtoAgain = 0; }
	int MtoIn(int t) { return t - mtoAt; }
	// a step that waits for `ok`, at most `limit` tics: true when it goes on
	bool MtoWait(int t, string what, bool ok, int limit)
	{
		if (!ok && MtoIn(t) < limit) return false;
		Check(what, ok);
		if (!ok) Console.Printf("AJARTEST info %s: gave up after %d tics", what, MtoIn(t));
		MtoNext(t);
		return true;
	}

	// where the player (or anything) is
	bool InHall(Actor a) { return InBox(a, 0, 0, 640, 512); }
	bool InPressHall(Actor a) { return InBox(a, 768, 0, 1600, 512) && !InCell(a); }
	bool InCell(Actor a) { return InBox(a, 768, 160, 992, 352); }
	bool InKiln(Actor a) { return InBox(a, 768, -448, 1600, -64); }
	bool InLabel(Actor a) { return InBox(a, 768, 576, 1600, 960); }
	bool InWing(Actor a) { return InBox(a, 1728, -448, 2176, 960); }
	bool InBay(Actor a) { return InBox(a, 1728, 0, 2176, 128); }
	bool InNight(Actor a) { return InBox(a, 2352, 128, 2704, 384); }
	bool InStore(Actor a) { return InBox(a, -208, 160, -16, 352); }
	bool InCloset2(Actor a) { return InBox(a, 2192, 128, 2288, 320); }

	// what a lamp of the dispatcher's boards (line id) shows now
	string LampTex(int id) { Line l = FindLine(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : ""; }
	int AmbushersCame(int cause) { return ambushShown[cause] + ambushHid[cause]; }
	const RING_SAID = "The line runs round through the way out.\nGo round.";

	// a walk: posed at x, y facing ang (on a step's first tic), then forward
	// for `tics`; true a few tics after
	bool MtoWalk(Actor mo, int t, double x, double y, double ang, int tics)
	{
		int k = MtoIn(t);
		if (k == 1) { Pose(mo, x, y, 0, ang); mtoNotHome = AjarFoughtWalk.On() ? AjarFoughtWalk.Get().notHome : 0; }
		if (k > 1 && k <= tics + 1) mo.vel.xy = (cos(mo.angle), sin(mo.angle)) * 8;
		// (MODE=20: the crates come as the fights let them, and one may lie in the doorway or come through it at him: not half
		// the way gone, or not back on his line after a step aside: once more, as a player would)
		if (k == tics + 5 && AjarFoughtWalk.On() && mtoAgain < 6 && ((mo.pos.xy - (x, y)).Length() < tics * 4 || AjarFoughtWalk.Get().notHome != mtoNotHome))
		{
			mtoAgain++;
			string near = "";
			let bi = BlockThingsIterator.Create(mo, 96);
			while (bi.Next()) if (bi.thing != mo && bi.thing.bSolid && mo.Distance2D(bi.thing) < 96) near.AppendFormat(" %s (%.0f,%.0f)", bi.thing.GetClassName(), bi.thing.pos.x, bi.thing.pos.y);
			Console.Printf("AJARTEST info step %d: stopped at (%.0f,%.0f) after %.0f of %d by %s; near:%s: again", mtoStep, mo.pos.x, mo.pos.y, (mo.pos.xy - (x, y)).Length(), tics * 8,
				mo.BlockingMobj ? String.Format("%s", mo.BlockingMobj.GetClassName()) : "nobody", near);
			// (off the belt for two seconds, where the walk stands before the frames, so that a crate goes by)
			if (abs(y) == 256 || y == 768) Pose(mo, x, y == 256 ? 180 : y + 76, 0, ang);
			mtoAt = t + 70;
			return false;
		}
		return k == tics + 5;
	}

	AjarDoor Leaf(int n) { return LabLeaf(8, n); }

	void TakeDoor(Actor mo, AjarDoor d) { if (!carried) d.Used(mo); }
	// posed by a leaning door where it leans now, 20 behind its face (BLUE: in the dispatch wing at (1800, 650) in the
	// plain package, in the canteen in the classic package's wing: map17wing.zs), facing as the walks have it
	void PoseByDoor(Actor mo, AjarDoor d) { Pose(mo, d.pos.x - 20 * cos(d.angle), d.pos.y - 20 * sin(d.angle), d.pos.z, d.angle + 180); }

	// Every monster and ambush gone (the modes other than the walk-through).
	void MtoClearOut()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); }
		it = ThinkerIterator.Create("AjarAmbush");
		while (a = Actor(it.Next())) a.Destroy();
	}

	void MadeToOrderScript(Actor mo, int t, int mode)
	{
		// MODE=20: the walk of mode 1 fought (foughtwalk.zs): the monsters in, no god mode; while the hand holds the
		// walk its clock stands
		bool fought = AjarFoughtWalk.On();
		if (fought)
		{
			mode = 1;
			AjarFoughtWalk.Get().area = MtoArea(mo);
			if (AjarFoughtWalk.Get().Holds(PlayerPawn(mo), MtoPlace(mo))) { mtoAt++; MtoWatchBay(t); return; }
		}
		if (t == 1 && !fought)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			if (mode != 1) MtoClearOut();
			if (mode != 5) Check("theFirstCrateIsIssued", Hopper() && Hopper().issued == 1 && Hopper().crate != null);
		}
		if (mode == 1) MtoWalkthrough(mo, t);
		else if (mode == 2) MtoSecret(mo, t);
		else if (mode == 3) MtoRules(mo, t);
		else if (mode == 4) MtoWalkOut(mo, t);
		else if (mode == 5) MtoViews(mo, t);
		else if (mode == 6) MtoLook(mo, t);
		else if (mode >= 7 && mode <= 10) MtoDelivers(mo, t, mode);     // the line delivers (below)
		else if (mode == 11) MtoSeen(mo, t);                            // each sealed frame seen before it is reached
		else if (mode >= 13 && mode <= 19) MtoReturns(mo, t, mode);     // the returns room (map17returns.zs)
	}

	// (MODE=20) where he is, for the fought walk's table: the walk's step and the room
	string MtoPlace(Actor mo)
	{
		string r = InHall(mo) ? "the hall" : InPressHall(mo) ? "the press hall" : InCell(mo) ? "the press's cell" : InKiln(mo) ? "the kiln" : InLabel(mo) ? "labelling" : InWing(mo) ? "the dispatch wing"
			: InNight(mo) ? "the night room" : InReturns(mo) ? "the returns room" : InStore(mo) ? "the store" : "between rooms";
		return String.Format("step %d, %s", mtoStep, r);
	}

	// (MODE=20) the part of the level he is in, for the table's comparison of the runs
	string MtoArea(Actor mo)
	{
		double x = mo.pos.x, y = mo.pos.y;
		return InHall(mo) ? "the hall" : InPressHall(mo) || InCell(mo) ? "the press hall" : InKiln(mo) ? "the kiln" : InLabel(mo) ? "labelling" : InReturns(mo) ? "the returns room" : InStore(mo) ? "the store"
			: y >= 960 && x < 2176 ? "the canteen and gallery" : InWing(mo) ? "the dispatch wing" : x >= 2176 ? "the corridor and the night room"
			: InBox(mo, 640, 352, 768, 512) ? "steel door A" : InBox(mo, 1600, 352, 1728, 512) ? "steel door B" : "between rooms";
	}

	// watch for a crate in the bay that came by the Pair, with its stamps (MODE=20: also while he fights; the belts run on)
	void MtoWatchBay(int t)
	{
		AjarHopper h = Hopper(), rh = ReturnsHopper();
		for (int i = 0; i < 2; i++)
		{
			AjarHopper hp = i ? rh : h;
			if (hp && hp.crate && InBay(hp.crate) && !mtoFlag && hp.crate.stamps.Size() == 3)
			{
				mtoFlag = true;
				mtoFlag2 = hp.crate.returned;
				Console.Printf("AJARTEST info a crate in the bay at t=%d, (%.1f,%.1f), stamps %s, %s", t, hp.crate.pos.x, hp.crate.pos.y,
					hp.crate.StampList(), hp.crate.returned ? "returned" : "the hall's");
			}
		}
	}

	// MODE=1: the level by the solver's solution (tools/build.py prints it),
	// with real crates: each order is filled by a crate a hopper issued. Since
	// the returns room (PLAN.md, "MAP17: the returns room, as built"): RED in
	// 101, GREEN in 102 (doors A and B, and the RETURNS plate); RED moved to
	// 103; into the returns room by the squeeze, BLANK cut at 106 and hung in
	// 108: a returned crate comes onto the kiln's scale GREEN, RED, GREEN (its
	// returned order); BLUE in 103 for RED, RED in 104, the TEAL leaves in 105
	// and 102 for GREEN: a returned crate fills the bay's order (GREEN, BLUE,
	// RED, by 108 without GREEN anywhere), and the shutter, on the two,
	// rolls up. GREEN is carried into the night room; there the script hangs
	// it in 101 by hand, which is where the walk before the returns room had
	// it, and goes on with the way out as before (MtoWayOut).
	void MtoWalkthrough(Actor mo, int t)
	{
		AjarChecker press = Checker(1), kiln = Checker(2), bay = Checker(3);
		AjarHopper h = Hopper(), rh = ReturnsHopper();
		AjarDoor red = DoorOf(1), green = DoorOf(3), blue = DoorOf(2), la = Leaf(0), lb = Leaf(1), bl = BlankDoor();
		MtoWatchBay(t);
		switch (mtoStep)
		{
		case 0:     // pick up RED, hang RED in 101
			if (MtoIn(t) == 5) { Pose(mo, 600, 180, 0, 0); TakeDoor(mo, red); FindFrame(101).Activate(mo); }
			if (MtoIn(t) == 6) { Check("redIn101", red.frame == FindFrame(101) && !carried); MtoNext(t); }
			break;
		case 1:     // a crate comes to the press stamped RED: steel door A opens
			if (MtoWait(t, "order1Filled", press.filled, 1200))
			{
				Check("order1ReadRed", press.lastRead == "1");
				Console.Printf("AJARTEST info order 1 filled at t=%d", t);
			}
			break;
		case 2:
			if (MtoWait(t, "doorAOpens", TagOpen(1), 140)) Check("doorBStillShut", !TagOpen(2) && PlateTop() < 1);
			break;
		case 3:     // walk to the press hall by door A
			if (MtoWalk(mo, t, 600, 432, 0, 30)) { Check("throughDoorA", InPressHall(mo)); MtoNext(t); }
			break;
		case 4:     // pick up GREEN, hang GREEN in 102
			if (MtoIn(t) == 1) { TakeDoor(mo, green); Pose(mo, 1560, 180, 0, 0); FindFrame(102).Activate(mo); }
			if (MtoIn(t) == 2) { Check("greenIn102", green.frame == FindFrame(102) && !carried); MtoNext(t); }
			break;
		case 5:     // a crate onto the kiln's scale stamped RED, GREEN: steel door B opens, and the RETURNS plate
			if (MtoWait(t, "order2Filled", kiln.filled, 1600))
			{
				Check("order2ReadRedGreen", kiln.lastRead == "1,3");
				Console.Printf("AJARTEST info order 2 filled at t=%d; the kiln's scale said: %s", t, kiln.lastSaid);
				Check("order2SaysThePlate", kiln.lastSaid.IndexOf("the RETURNS plate goes up") >= 0);
			}
			break;
		case 6:
			if (MtoWait(t, "doorBOpens", TagOpen(2) && PlateTop() >= 56, 140))
				Console.Printf("AJARTEST info the RETURNS plate up to %.0f", PlateTop());
			break;
		case 7:     // back to the hall by door A; RED down from 101
			if (MtoWalk(mo, t, 800, 432, 180, 30)) { Check("backInTheHall", InHall(mo)); MtoNext(t); }
			break;
		case 8:
			if (MtoIn(t) == 1) { Pose(mo, 600, 180, 0, 0); FindFrame(101).Activate(mo); Check("redDownFrom101", carried == red && !red.frame); MtoNext(t); }
			break;
		case 9:     // to the press hall, through GREEN to the kiln, RED into 103, back through GREEN against the belt
			if (MtoWalk(mo, t, 600, 432, 0, 30)) { Check("toThePressHallWithRed", InPressHall(mo) && carried == red); MtoNext(t); }
			break;
		case 10:
			if (MtoWalk(mo, t, 1540, 256, 0, 20)) { Check("throughGreenWithRed", InKiln(mo) && carried == red); MtoNext(t); }
			break;
		case 11:
			if (MtoIn(t) == 1) { Pose(mo, 1560, -180, 0, 0); FindFrame(103).Activate(mo); Check("redIn103", red.frame == FindFrame(103) && !carried); MtoNext(t); }
			break;
		case 12:
			if (MtoWalk(mo, t, 820, -256, 180, 25)) { Check("outOfTheKilnByGreen", InPressHall(mo)); MtoNext(t); }
			break;
		case 13:    // to the hall, and by the squeeze behind the RETURNS plate into the returns room
			if (MtoWalk(mo, t, 800, 432, 180, 30)) { Check("backInTheHall2", InHall(mo) && !carried); MtoNext(t); }
			break;
		case 14:
			if (MtoWalk(mo, t, 368, 60, 270, 14)) { Check("byTheSqueezeIntoTheReturnsRoom", InReturns(mo)); MtoNext(t); }
			break;
		case 15:    // BLANK, cut at 106, hung in 108
			if (MtoIn(t) == 1) { Pose(mo, 220, -240, 0, 180); TakeDoor(mo, bl); Check("tookBlank", bl && carried == bl && AjarBlank.Uncut(bl)); }
			if (MtoIn(t) == 3) { Pose(mo, 590, -416, 0, 300); FindFrame(106).Activate(mo); }
			if (MtoIn(t) == 5) Check("blankCutAt106", bl.args[0] == 106 && carried == bl && !FindFrame(106));
			if (MtoIn(t) == 7) { Pose(mo, 176, -416, 0, 135); FindFrame(108).Activate(mo); }
			if (MtoIn(t) == 9) { Check("blankHungIn108", bl.frame == FindFrame(108) && !carried); MtoNext(t); }
			break;
		case 16:    // a returned crate: 106, BLANK, 108, the kiln's chute; GREEN; 103 RED; RED; 102 GREEN; GREEN: GRG
			if (MtoWait(t, "returnedOrderKFilled", kiln.filled2, 3000))
			{
				Check("returnedOrderKReadGRG", kiln.lastRead == "3,1,3");
				Console.Printf("AJARTEST info the kiln's returned order filled at t=%d; said: %s", t, kiln.lastSaid);
				Check("returnedOrderKSaysTheLamp", kiln.lastSaid.IndexOf("RETURNS lamp by the shutter lights") >= 0 && !TagOpen(3) && !TagOpen(6));
			}
			break;
		case 17:    // out by the squeeze, to the wing by both steel doors
			if (MtoWalk(mo, t, 368, -60, 90, 14)) { Check("outByTheSqueeze", InHall(mo)); MtoNext(t); }
			break;
		case 18:
			if (MtoWalk(mo, t, 600, 432, 0, 30)) { Check("hallToPressHall", InPressHall(mo)); MtoNext(t); }
			break;
		case 19:
			if (MtoWalk(mo, t, 1560, 432, 0, 30)) { Check("throughDoorB", InWing(mo)); MtoNext(t); }
			break;
		case 20:    // BLUE; back to the press hall, through GREEN to the kiln; BLUE into 103 for RED
			if (MtoIn(t) == 1) { PoseByDoor(mo, blue); TakeDoor(mo, blue); Check("tookBlue", carried == blue); MtoNext(t); }
			break;
		case 21:
			if (MtoWalk(mo, t, 1760, 432, 180, 30)) { Check("backToThePressHall", InPressHall(mo)); MtoNext(t); }
			break;
		case 22:
			if (MtoWalk(mo, t, 1540, 256, 0, 20)) { Check("throughGreenToTheKiln", InKiln(mo) && carried == blue); MtoNext(t); }
			break;
		case 23:
			if (MtoIn(t) == 1) { Pose(mo, 1560, -180, 0, 0); FindFrame(103).Activate(mo); Check("blueSwappedForRedIn103", blue.frame == FindFrame(103) && carried == red); MtoNext(t); }
			break;
		case 24:    // through BLUE to labelling, RED into 104; back through BLUE and GREEN, against the belts
			if (MtoWalk(mo, t, 1540, -256, 0, 20)) { Check("throughBlueToLabelling", InLabel(mo) && carried == red); MtoNext(t); }
			break;
		case 25:
			if (MtoIn(t) == 1) { Pose(mo, 1560, 840, 0, 0); FindFrame(104).Activate(mo); Check("redIn104", red.frame == FindFrame(104) && !carried); MtoNext(t); }
			break;
		case 26:
			if (MtoWalk(mo, t, 820, 768, 180, 25)) { Check("backThroughBlueToTheKiln", InKiln(mo)); MtoNext(t); }
			break;
		case 27:
			if (MtoWalk(mo, t, 820, -256, 180, 25)) { Check("backThroughGreenToThePressHall", InPressHall(mo)); MtoNext(t); }
			break;
		case 28:    // to the wing: a leaf into 105, the other taken
			if (MtoWalk(mo, t, 1560, 432, 0, 30)) { Check("pressHallToWing", InWing(mo)); MtoNext(t); }
			break;
		case 29:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 1780, 870, 0, 180);
				TakeDoor(mo, lb);
				Pose(mo, 1760, 160, 0, 180);
				FindFrame(105).Activate(mo);
				Pose(mo, 1780, 760, 0, 180);
				TakeDoor(mo, la);
				Check("leafIn105OtherTaken", lb.frame == FindFrame(105) && carried == la);
				MtoNext(t);
			}
			break;
		case 30:    // back to the press hall: the leaf into 102 for GREEN
			if (MtoWalk(mo, t, 1760, 432, 180, 30))
			{
				Pose(mo, 1560, 180, 0, 0);
				FindFrame(102).Activate(mo);
				Check("leafSwappedIntoFor102", la.frame == FindFrame(102) && carried == green && la.args[0] == 105 && lb.args[0] == 102);
				MtoNext(t);
			}
			break;
		case 31:    // to the wing with GREEN: a returned crate fills the bay's order (by 108, BLUE, RED, the Pair)
			if (MtoWalk(mo, t, 1560, 432, 0, 30)) { Check("toTheWingWithGreen", InWing(mo) && carried == green); MtoNext(t); }
			break;
		case 32:
			if (MtoIn(t) == 1) Pose(mo, 1840, 230, 0, 280);
			if (MtoWait(t, "order3Filled", bay.filled, 4000))
			{
				Check("order3ReadGreenBlueRed", bay.lastRead == "3,2,1");
				Check("thePairCarriedAReturnedCrateIntoTheBay", mtoFlag && mtoFlag2);
				Check("thePanelStaysShut", !bay.filled2 && !TagOpen(4));
				Console.Printf("AJARTEST info order 3 filled at t=%d; said: %s", t, bay.lastSaid);
				Check("order3SaysTheShutter", bay.lastSaid.IndexOf("The shutter in the bay rolls up") >= 0);
			}
			break;
		case 33:
			MtoWait(t, "shutterUp", TagOpen(3), 200);
			break;
		case 34:    // out by the shutter, to the night room
			if (MtoWalk(mo, t, 2120, 64, 0, 20)) { Check("throughTheShutter", mo.pos.x > 2192); MtoNext(t); }
			break;
		case 35:
			if (MtoWalk(mo, t, 2528, 64, 90, 12)) { Check("intoTheNightRoom", InNight(mo) && carried == green); MtoNext(t); }
			break;
		case 36:    // GREEN into 101 by hand: the arrangement the way out's checks begin from
			if (MtoIn(t) == 1)
			{
				BeltHang(mo, green, 101);
				Check("greenIn101ByHand", green.frame == FindFrame(101) && !carried);
				MtoNext(t);
			}
			break;
		default:
			MtoWayOut(mo, t);
			break;
		}
	}

	// the RETURNS plate's ceiling over the floor (it rises with steel door B)
	double PlateTop() { Sector s = level.PointInSector((368, -8)); return s.ceilingplane.ZatPoint((368, -8)) - s.floorplane.ZatPoint((368, -8)); }
	bool InReturns(Actor a) { return InBox(a, 128, -544, 624, -32); }

	// MODE=1 from the night room on: the way out round the line. First what
	// is refused or closes nothing, by script hands (BeltHang) where walking
	// adds nothing; then the solver's route, walked: VIOLET into 103 from the
	// kiln, GREEN into the brass frame; the corridor in; a door of the ring
	// taken down and in by a door; closed again, and round it.
	void MtoWayOut(Actor mo, int t)
	{
		AjarRing ring = Ring();
		AjarFrame brass = FindFrame(190);
		AjarDoor red = DoorOf(1), green = DoorOf(3), blue = DoorOf(2), violet = DoorOf(5), la = Leaf(0), lb = Leaf(1);
		switch (mtoStep)
		{
		case 37:    // VIOLET, leaning in the night room
			if (MtoIn(t) == 1)
			{
				Pose(mo, 2528, 320, 0, 90);
				TakeDoor(mo, violet);
				Check("tookViolet", carried == violet && !ring.closed);
				MtoNext(t);
			}
			break;
		case 38:    // VIOLET tried in the brass frame: refused
			if (MtoIn(t) == 1)
			{
				Pose(mo, 2660, 256, 0, 0);
				brass.Activate(mo);
				Console.Printf("AJARTEST info the brass frame said: %s", said);
				Check("violetRefusedInBrass", !brass.door && carried == violet &&
					said == "The way out will not open onto itself here.\nIt has to come round the line.");
				MtoNext(t);
			}
			break;
		case 39:    // RED in the brass frame and VIOLET in 102: no ring
			if (MtoIn(t) == 1)
			{
				BeltHang(mo, violet, 102);
				BeltHang(mo, red, 190);
				Pose(mo, 2600, 256, 0, 0);
			}
			if (MtoIn(t) == 12)
			{
				Check("redInBrassVioletIn102", brass.door == red && FindFrame(102).door == violet && !carried);
				Console.Printf("AJARTEST info the boards: 102 %s, the brass frame %s", LampTex(702), LampTex(790));
				Check("boardsShowVioletAndBrass", LampTex(702) == "AJRP5" && LampTex(790) == "AJRX1");
				Check("redAndVioletIn102CloseNothing", !ring.closed && ring.closings == 0);
				MtoNext(t);
			}
			break;
		case 40:    // through RED from the brass frame into the press's cell, and back against its belt
			if (MtoWalk(mo, t, 2600, 256, 0, 25)) { Check("throughRedFromBrassToTheCell", InCell(mo)); MtoNext(t); }
			break;
		case 41:
			if (MtoWalk(mo, t, 850, 256, 180, 40)) { Check("backInByTheBrassFrameNothingEnds", InNight(mo) && !ring.exited); MtoNext(t); }
			break;
		case 42:    // all back as the solver has it, VIOLET in hand
			if (MtoIn(t) == 1)
			{
				BeltTake(mo, 190);
				BeltHang(mo, red, 104);
				BeltHang(mo, la, 102);
				Pose(mo, 2528, 320, 0, 90);
				TakeDoor(mo, violet);
				Check("asTheSolverHasIt", green.frame == FindFrame(101) && la.frame == FindFrame(102) && blue.frame == FindFrame(103) &&
					red.frame == FindFrame(104) && lb.frame == FindFrame(105) && !brass.door && carried == violet);
				MtoNext(t);
			}
			break;
		case 43:    // by the corridor to the wing, the press hall, the hall
			if (MtoWalk(mo, t, 2528, 200, 270, 20)) MtoNext(t);
			break;
		case 44:
			if (MtoWalk(mo, t, 2400, 64, 180, 40)) { Check("backToTheWing", InWing(mo)); MtoNext(t); }
			break;
		case 45:
			if (MtoWalk(mo, t, 1760, 432, 180, 30)) MtoNext(t);
			break;
		case 46:
			if (MtoWalk(mo, t, 800, 432, 180, 30)) { Check("backToTheHall", InHall(mo) && carried == violet); MtoNext(t); }
			break;
		case 47:    // through GREEN to the kiln; swap BLUE for VIOLET in 103
			if (MtoWalk(mo, t, 560, 256, 0, 20)) { Check("throughGreenWithViolet", InKiln(mo) && carried == violet); MtoNext(t); }
			break;
		case 48:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 1560, -180, 0, 0);
				FindFrame(103).Activate(mo);
				Check("violetIn103", violet.frame == FindFrame(103) && carried == blue && !ring.closed);
				MtoNext(t);
			}
			break;
		case 49:    // out through GREEN against the belt; swap GREEN for BLUE in 101
			if (MtoWalk(mo, t, 820, -256, 180, 25)) { Check("outOfTheKilnByGreen2", InHall(mo)); MtoNext(t); }
			break;
		case 50:
			if (MtoIn(t) == 1)
			{
				Pose(mo, 600, 180, 0, 0);
				FindFrame(101).Activate(mo);
				Check("blueSwappedForGreenIn101", blue.frame == FindFrame(101) && carried == green);
				MtoNext(t);
			}
			break;
		case 51:    // to the night room with GREEN
			if (MtoWalk(mo, t, 600, 432, 0, 30)) MtoNext(t);
			break;
		case 52:
			if (MtoWalk(mo, t, 1560, 432, 0, 30)) MtoNext(t);
			break;
		case 53:
			if (MtoWalk(mo, t, 2120, 64, 0, 40)) MtoNext(t);
			break;
		case 54:
			if (MtoWalk(mo, t, 2528, 64, 90, 12)) { Check("intoTheNightRoomWithGreen", InNight(mo) && carried == green); MtoNext(t); }
			break;
		case 55:    // GREEN into the brass frame: the ring is closed (GREEN, the kiln, 103 VIOLET)
			if (MtoIn(t) == 1) { Pose(mo, 2660, 256, 0, 0); brass.Activate(mo); }
			if (MtoIn(t) == 4)
			{
				Console.Printf("AJARTEST info said: %s", said);
				Check("ringClosed", brass.door == green && ring.closed && ring.closings == 1 && said == RING_SAID);
				MtoNext(t);
			}
			break;
		case 56:    // out to the corridor and in again by it: nothing ends
			if (MtoWalk(mo, t, 2528, 200, 270, 15)) { Check("outToTheCorridor", !InNight(mo) && mo.pos.y < 128); MtoNext(t); }
			break;
		case 57:
			if (MtoWalk(mo, t, 2528, 80, 90, 15)) { Check("inByTheCorridorEndsNothing", InNight(mo) && !ring.exited); MtoNext(t); }
			break;
		case 58:    // GREEN taken down: the ring is open
			if (MtoIn(t) == 1) { Pose(mo, 2660, 256, 0, 0); brass.Activate(mo); }
			if (MtoIn(t) == 4) { Check("ringOpened", !ring.closed && carried == green && ring.openedAt > ring.closedAt); MtoNext(t); }
			break;
		case 59:    // into VIOLET's far side: the kiln at 103; back through 103: in by a door, and nothing ends
			if (MtoWalk(mo, t, 2440, 256, 180, 15)) { Check("throughVioletToTheKiln", InKiln(mo)); MtoNext(t); }
			break;
		case 60:
			if (MtoWalk(mo, t, 1540, -256, 0, 20)) { Check("inByVioletOpenEndsNothing", InNight(mo) && !ring.exited); MtoNext(t); }
			break;
		case 61:    // closed again
			if (MtoIn(t) == 1) { Pose(mo, 2660, 256, 0, 0); brass.Activate(mo); }
			if (MtoIn(t) == 4)
			{
				Check("closedAgain", brass.door == green && ring.closed && ring.closings == 2 && !carried);
				Console.Printf("AJARTEST info ambushers: VIOLET taken %d, the ring closed %d", AmbushersCame(15), AmbushersCame(49));
				Check("violetsCompanyCame", AmbushersCame(15) == 3);
				Check("theRingsCompanyCame", AmbushersCame(49) == 6);
				MtoNext(t);
			}
			break;
		case 62:    // round it: into the brass frame, GREEN's far side in the kiln...
			if (MtoWalk(mo, t, 2600, 256, 0, 20)) { Check("throughGreenFromBrassToTheKiln", InKiln(mo) && mo.pos.x < 1000); MtoNext(t); }
			break;
		case 63:    // ... round the tunnel, and out through VIOLET in 103: in by a door, the ring closed
			if (MtoWalk(mo, t, 900, -140, 0, 60)) MtoNext(t);
			break;
		case 64:
			if (MtoWalk(mo, t, 1540, -256, 0, 30)) { Check("stillHere", false); MtoNext(t); }
			break;
		}
	}

	// MODE=2: the hidden order from a fresh start, as the solver finds it
	// (orders 1 and 2 first, for the steel doors).
	void MtoSecret(Actor mo, int t)
	{
		AjarChecker press = Checker(1), kiln = Checker(2), bay = Checker(3);
		AjarDoor red = DoorOf(1), green = DoorOf(3), blue = DoorOf(2), la = Leaf(0), lb = Leaf(1);
		MtoNoneInTheStore(t);
		if (t < 800) { MtoStore(mo, t); return; }
		switch (mtoStep)
		{
		case 0:
			if (t == 800) { Pose(mo, 600, 180, 0, 0); TakeDoor(mo, red); FindFrame(101).Activate(mo); MtoNext(t); }
			break;
		case 1:
			MtoWait(t, "order1FilledDoorAOpen", press.filled && TagOpen(1), 1300);
			break;
		case 2:
			if (MtoWalk(mo, t, 600, 432, 0, 30)) { TakeDoor(mo, green); Pose(mo, 1560, 180, 0, 0); FindFrame(102).Activate(mo); MtoNext(t); }
			break;
		case 3:
			MtoWait(t, "order2FilledDoorBOpen", kiln.filled && TagOpen(2), 1700);
			break;
		case 4:     // BLUE from the wing, to the hall: swap RED for BLUE in 101
			if (MtoWalk(mo, t, 1560, 432, 0, 40)) { PoseByDoor(mo, blue); TakeDoor(mo, blue); MtoNext(t); }
			break;
		case 5:
			if (MtoWalk(mo, t, 1760, 432, 180, 30)) MtoNext(t);
			break;
		case 6:
			if (MtoWalk(mo, t, 800, 432, 180, 30))
			{
				Pose(mo, 600, 180, 0, 0);
				FindFrame(101).Activate(mo);
				Check("blueSwappedForRedIn101", blue.frame == FindFrame(101) && carried == red);
				MtoNext(t);
			}
			break;
		case 7:     // through BLUE to labelling, RED in 104, back through BLUE to the hall
			if (MtoWalk(mo, t, 560, 256, 0, 20)) { Check("throughBlueToLabelling", InLabel(mo)); Pose(mo, 1560, 840, 0, 0); FindFrame(104).Activate(mo); MtoNext(t); }
			break;
		case 8:
			if (MtoWalk(mo, t, 820, 768, 180, 25)) { Check("backThroughBlueToTheHall", InHall(mo)); MtoNext(t); }
			break;
		case 9:     // a leaf: from the wing, through GREEN into the kiln, into 103
			if (MtoWalk(mo, t, 600, 432, 0, 30)) MtoNext(t);
			break;
		case 10:
			if (MtoWalk(mo, t, 1560, 432, 0, 30)) { Pose(mo, 1780, 760, 0, 180); TakeDoor(mo, la); MtoNext(t); }
			break;
		case 11:
			if (MtoWalk(mo, t, 1760, 432, 180, 30)) MtoNext(t);
			break;
		case 12:
			if (MtoWalk(mo, t, 1540, 256, 0, 20)) { Check("throughGreenToTheKiln", InKiln(mo)); Pose(mo, 1560, -180, 0, 0); FindFrame(103).Activate(mo); MtoNext(t); }
			break;
		case 13:
			if (MtoWalk(mo, t, 820, -256, 180, 25)) { Check("outOfTheKilnByGreen", InPressHall(mo)); MtoNext(t); }
			break;
		case 14:    // the other leaf into 105
			if (MtoWalk(mo, t, 1560, 432, 0, 30))
			{
				Pose(mo, 1780, 870, 0, 180);
				TakeDoor(mo, lb);
				Pose(mo, 1760, 160, 0, 180);
				FindFrame(105).Activate(mo);
				Check("leavesIn103And105", la.frame == FindFrame(103) && lb.frame == FindFrame(105) && la.args[0] == 105);
				MtoNext(t);
			}
			break;
		case 15:    // the hidden order: the panel opens; the shutter does not
			if (MtoWait(t, "hiddenOrderFilled", bay.filled2, 2000))
			{
				Check("hiddenReadBlueRedGreen", bay.lastRead == "2,1,3");
				Check("theShutterStaysShut", !bay.filled && !TagOpen(3));
			}
			break;
		case 16:
			MtoWait(t, "panelOpens", TagOpen(4), 200);
			break;
		case 17:
			if (MtoWalk(mo, t, 2120, -96, 0, 20)) MtoNext(t);
			break;
		case 18:
			MtoWait(t, "secretFound", level.found_secrets == 2 && level.total_secrets == 3, 60);     // (the store, then this)
			break;
		case 19:    // and the bay answers what comes next as it should: the main order is still open
			if (MtoWait(t, "theBayStillAnswers", bay.refusals > 0 && bay.lastSaid.IndexOf("wants GREEN, BLUE, RED") >= 0, 1600))
				Console.Printf("AJARTEST info the bay said: %s", bay.lastSaid);
			break;
		case 20:    // the blank crate: a leaf in 101 (from 103), its twin still in 105; the player in the bay
			if (MtoIn(t) == 1)
			{
				BeltTake(mo, 103);
				BeltHang(mo, la, 101);
				Pose(mo, 1840, 230, 0, 280);
				Check("leavesIn101And105", la.frame == FindFrame(101) && lb.frame == FindFrame(105) && la.args[0] == 105);
				MtoNext(t);
			}
			break;
		case 21:
			if (MtoWait(t, "blankOrderFilled", bay.filled3, 1500))
			{
				Console.Printf("AJARTEST info the bay said: %s", bay.lastSaid);
				Check("blankReadUnstamped", bay.lastRead == "" && bay.lastSaid.IndexOf("panel north of the shutter") >= 0);
				Check("theShutterStaysShut2", !bay.filled && !TagOpen(3));
			}
			break;
		case 22:
			MtoWait(t, "panel2Opens", TagOpen(5), 200);
			break;
		case 23:    // into the closet behind it
			if (MtoWalk(mo, t, 2120, 224, 0, 20)) MtoNext(t);
			break;
		case 24:
			MtoWait(t, "secondSecretFound", InCloset2(mo) && level.found_secrets == 3, 60);
			break;
		case 25:    // all three; and the bay, with only its main order left, still asks for it
			if (MtoIn(t) == 1)
			{
				Console.Printf("AJARTEST info secrets %d of %d", level.found_secrets, level.total_secrets);
				Check("secretsThreeOfThree", level.found_secrets == 3 && level.total_secrets == 3);
				mtoN = bay.refusals;
			}
			if (MtoIn(t) > 1 && MtoWait(t, "theBayAsksForItsOrder", bay.refusals > mtoN && bay.lastSaid.IndexOf("wants GREEN, BLUE, RED") >= 0, 1600))
			{
				Console.Printf("AJARTEST info the bay said: %s", bay.lastSaid);
				Check("noCrateEverInTheStore", mtoFails == 0);
			}
			break;
		}
	}

	// no crate ever comes into the store behind the hopper (MODE=2 and 3)
	void MtoNoneInTheStore(int t)
	{
		let it = ThinkerIterator.Create("AjarCrate");
		Actor c;
		while (c = Actor(it.Next()))
			if (c.pos.x < 0) { mtoFails++; Console.Printf("AJARTEST info a crate behind the hopper at (%.1f,%.1f) t=%d", c.pos.x, c.pos.y, t); }
	}

	// MODE=2, before the orders: the store behind the hopper, by the player's
	// own walking up the belt against it (tools/smoke_MAP17_2.cfg holds
	// +forward down from about t=60, cl_run 0); then the hopper's guard: no
	// crate while the player, or a monster, is under the chute, and the wait
	// starts again once they are gone.
	void MtoStore(Actor mo, int t)
	{
		AjarHopper h = Hopper();
		if (t == 2) { h.paused = true; if (h.crate) h.crate.Destroy(); }
		// on the hall's belt facing the chute, held there until the key is down
		if (t >= 20 && !walkFrom)
		{
			if (mo.player.cmd.forwardmove > 0) { walkFrom = t; Console.Printf("AJARTEST info the key is down at t=%d", t); }
			else Pose(mo, 300, 256, 0, 180);
		}
		if (walkFrom && !mtoT1 && mo.pos.x < 96) { mtoT1 = t; Console.Printf("AJARTEST info under the chute at t=%d: 204 against the belt in %d tics (%.2f a tic)", t, t - walkFrom, 204. / (t - walkFrom)); }
		if (walkFrom && !mtoT2 && InStore(mo))
		{
			mtoT2 = t;
			Console.Printf("AJARTEST info in the store at t=%d (%.1f,%.1f), secrets %d", t, mo.pos.x, mo.pos.y, level.found_secrets);
		}
		if (t == 280)
		{
			Check("walkedUpTheBeltIntoTheStore", mtoT1 > 0 && mtoT2 > 0 && InStore(mo));
			Check("theStoreIsASecret", level.found_secrets == 1);
			Check("noCrateWhileWalking", h.issued == 1);
			h.paused = false;                     // no crate on the line; and the player under the chute
		}
		if (t >= 280 && t < 420) Pose(mo, 64, 256, 0, 180);
		if (t == 419) { Check("noCrateWithThePlayerUnderTheChute", h.issued == 1 && !h.crate && h.holds >= 135); mtoN = h.holds; }
		if (t == 420) { Pose(mo, 300, 120, 0, 90); mtoX = level.maptime; }
		if (t == 420 + 75)
		{
			Console.Printf("AJARTEST info the player gone at %d, the next issued %d tics later", int(mtoX), h.issuedAt - int(mtoX));
			Check("issuedTwoSecondsAfterThePlayerWent", h.issued == 2 && h.issuedAt - mtoX >= 70 && h.issuedAt - mtoX <= 72);
			h.TakeBack("script");
			mtoBlock = Actor.Spawn("ZombieMan", (64, 256, 0));
			mtoBlock.angle = 0;
		}
		if (t > 495 && t < 640 && mtoBlock) mtoBlock.SetOrigin((64, 256, 0), false);
		if (t == 639) Check("noCrateWithAMonsterUnderTheChute", h.issued == 2 && !h.crate);
		if (t == 640) { mtoBlock.ClearCounters(); mtoBlock.Destroy(); mtoX = level.maptime; }
		if (t == 640 + 75)
		{
			Console.Printf("AJARTEST info the zombie gone at %d, the next issued %d tics later", int(mtoX), h.issuedAt - int(mtoX));
			Check("issuedTwoSecondsAfterTheMonsterWent", h.issued == 3 && h.issuedAt - mtoX >= 70 && h.issuedAt - mtoX <= 72);
		}
	}

	// MODE=3: the rules. Doors by hand (BeltHang, BeltTake: belt.zs).
	// mtoRest: when the hopper's crate came to rest (below); mtoPasses: its jumps through doors
	int mtoRest, mtoPasses;
	Vector2 mtoLastPos, mtoRestPos;
	AjarCrate mtoLastCrate;
	bool mtoHung;
	void MtoRules(Actor mo, int t)
	{
		AjarChecker press = Checker(1), kiln = Checker(2), bay = Checker(3);
		AjarHopper h = Hopper();
		AjarDoor red = DoorOf(1), green = DoorOf(3), blue = DoorOf(2), la = Leaf(0), lb = Leaf(1);
		AjarCrate c = h.crate;
		if (c && !level.IsPointInLevel(c.pos)) { mtoFails++; Console.Printf("AJARTEST info a crate outside the map at t=%d", t); }
		// mtoRest: the last tic the crate was 8 or more from where it was then (it creeps a unit or two when pressed)
		if (c != mtoLastCrate) { mtoLastCrate = c; mtoRest = t; if (c) { mtoLastPos = c.pos.xy; mtoRestPos = c.pos.xy; } }
		else if (c)
		{
			if ((c.pos.xy - mtoLastPos).Length() > 500) mtoPasses++;     // through a door
			mtoLastPos = c.pos.xy;
			if ((c.pos.xy - mtoRestPos).Length() >= 8) { mtoRest = t; mtoRestPos = c.pos.xy; }
		}
		bool still = c && t - mtoRest > 10;
		MtoNoneInTheStore(t);
		switch (mtoStep)
		{
		case 0:     // GREEN in 101: the crate goes to the kiln stamped GREEN only
			if (MtoIn(t) == 4) { BeltHang(mo, green, 101); Pose(mo, 300, 100, 0, 90); MtoNext(t); }
			break;
		case 1:
			if (MtoWait(t, "kilnRefusesGreen", kiln.refusals > 0, 900))
			{
				Console.Printf("AJARTEST info the kiln's scale said: %s", kiln.lastSaid);
				Check("refusalSaysWhatCame", kiln.lastSaid == "The kiln's scale wants RED, GREEN. This one came GREEN.");
				Check("refusedNotFilled", !kiln.filled && !TagOpen(2));
				mtoN = h.takenBack;
				mtoT1 = 0;
			}
			break;
		case 2:     // it comes to rest at 103, empty; ten seconds still, and it is taken back
			if (still) mtoT1 = mtoRest;
			if (MtoWait(t, "takenBackAt103", h.takenBack > mtoN, 800))
			{
				Console.Printf("AJARTEST info came to rest at (%.1f,%.1f) at t=%d, taken back at t=%d (why %s): %d tics", mtoLastPos.x, mtoLastPos.y, mtoT1, h.takenAt, h.why, h.takenAt - mtoT1);
				Check("takenBackAfterTenSeconds", h.why == "still" && h.stampsTaken == "3" && mtoT1 && abs(h.takenAt - mtoT1 - 350) <= 3);
			}
			break;
		case 3:
			if (MtoWait(t, "nextIssued", h.issuedAt > h.takenAt, 100))
			{
				Check("nextTwoSecondsAfter", h.issuedAt - h.takenAt == 70 || h.issuedAt - h.takenAt == 71);
				mtoHung = false;
			}
			break;
		case 4:     // the next comes to rest at 103 too; BLUE hung there 100 tics later: it goes on, stamps kept
			if (still && t == mtoRest + 100 && !mtoHung)
			{
				mtoHung = true;
				mtoN = h.takenBack;
				BeltHang(mo, blue, 103);
				Pose(mo, 300, 100, 0, 90);
				Console.Printf("AJARTEST info BLUE hung in 103 at t=%d, the crate waiting at (%.1f,%.1f) since t=%d", t, c.pos.x, c.pos.y, mtoRest);
			}
			if (MtoWait(t, "waitingCrateGoesOn", mtoHung && c && InLabel(c) && c.stamps.Size() == 2, 1200))
			{
				Check("keptItsStamps", c.StampList() == "3,2" && h.takenBack == mtoN);
				Console.Printf("AJARTEST info in labelling at t=%d with %s", t, c.StampList());
			}
			break;
		case 5:     // RED in 101; the player rides into the cell and is held at the press
			if (MtoIn(t) == 1)
			{
				MtoPressHalt(true);           // (the press halted, up, while someone is held at its hatch: steps 5 to 8)
				BeltTake(mo, 101); BeltTake(mo, 103);
				BeltHang(mo, red, 101);
				if (c) { h.TakeBack("script"); }
				Pose(mo, 400, 256, 0, 0);
			}
			if (MtoIn(t) == 150) { Check("playerHeldAtThePress", InCell(mo) && mo.pos.x > 960); mtoN = h.takenBack; mtoT1 = 0; MtoNext(t); }
			break;
		case 6:     // a crate comes up behind the player and stops; ten seconds, and it is taken back
			if (still && InCell(c) && !mtoT1)
			{
				mtoT1 = mtoRest;
				double gap = mo.pos.x - c.pos.x - mo.radius - c.radius;
				Console.Printf("AJARTEST info a crate stopped behind the player at t=%d: crate x %.1f, player x %.1f, between them %.1f", t, c.pos.x, mo.pos.x, gap);
				Check("crateStopsBehindThePlayer", gap > -1 && gap < 3);
			}
			if (MtoWait(t, "takenBackBehindThePlayer", h.takenBack > mtoN, 900))
				Check("afterTenSecondsStill", h.why == "still" && mtoT1 && abs(h.takenAt - mtoT1 - 350) <= 3);
			break;
		case 7:     // the player steps off onto the cell's floor: the next goes on through the press to its checker
			if (MtoIn(t) == 1) { Pose(mo, 900, 190, 0, 90); mtoN = h.takenBack; mtoT1 = 0; }
			if (MtoWait(t, "nextGoesThroughThePress", press.filled, 700))
				Check("throughOnceThePlayerIsGone", h.takenBack == mtoN && press.lastRead == "1");
			break;
		case 8:     // a zombie stands at the press: the same
			if (MtoIn(t) == 1)
			{
				if (c) h.TakeBack("script");
				mtoBlock = Actor.Spawn("ZombieMan", (970, 256, 0));
				mtoBlock.angle = 0;
				Pose(mo, 300, 100, 0, 90);
				mtoN = h.takenBack;
				mtoT1 = 0;
			}
			if (still && InCell(c) && !mtoT1 && MtoIn(t) > 1)
			{
				mtoT1 = mtoRest;
				double gap = mtoBlock.pos.x - c.pos.x - mtoBlock.radius - c.radius;
				Console.Printf("AJARTEST info a crate stopped behind the zombie at t=%d: crate x %.1f, zombie x %.1f, between them %.1f", t, c.pos.x, mtoBlock.pos.x, gap);
				Check("crateStopsBehindAMonster", gap > -1 && gap < 3);
			}
			if (MtoIn(t) > 1 && MtoWait(t, "takenBackBehindAMonster", h.takenBack > mtoN, 1200))
			{
				Check("afterTenSecondsStillToo", h.why == "still" && mtoT1 && abs(h.takenAt - mtoT1 - 350) <= 3);
				Check("monsterLeftWhereItWas", mtoBlock && mtoBlock.health > 0 && InCell(mtoBlock));
				mtoBlock.ClearCounters();
				mtoBlock.Destroy();
			}
			break;
		case 9:     // a TEAL leaf in 101, its twin in 102: through 101, out of 102 against the belt, back in...
			if (MtoIn(t) == 1)
			{
				MtoPressHalt(false);          // (the press runs again)
				BeltTake(mo, 101);
				BeltHang(mo, la, 101);
				BeltHang(mo, lb, 102);
				Check("leavesIn101And102", la.args[0] == 102 && lb.args[0] == 101);
				if (c) h.TakeBack("script");
				mtoN = h.takenBack;
				mtoPasses = 0;
			}
			if (c && MtoIn(t) > 1 && t % 35 == 0) Console.Printf("AJARTEST info t=%d the crate at (%.2f,%.2f) vel (%.2f,%.2f), %d passes", t, c.pos.x, c.pos.y, c.vel.x, c.vel.y, mtoPasses);
			if (MtoIn(t) > 1 && MtoWait(t, "rockingCrateTakenBack", h.takenBack > mtoN, 1200))
			{
				Console.Printf("AJARTEST info taken back at t=%d (why %s) at (%.1f,%.1f) after %d passes through the doors", h.takenAt, h.why, mtoLastPos.x, mtoLastPos.y, mtoPasses);
				Check("takenBackAsRocking", h.why == "rocking" && mtoPasses >= 2);
			}
			break;
		case 10:
			if (MtoWait(t, "nextIssuedAfterTheRocking", h.issuedAt > h.takenAt, 100))
			{
				BeltTake(mo, 101); BeltTake(mo, 102);
				BeltHang(mo, red, 101); BeltHang(mo, green, 102);
				mtoN = h.takenBack;
				mtoFlag = false;
			}
			break;
		case 11:    // a ring: once a crate is in the kiln, BLUE into 103 and RED from 101 into 104
			if (c && InKiln(c) && !mtoFlag)
			{
				mtoFlag = true;
				BeltTake(mo, 101);
				BeltHang(mo, blue, 103);
				BeltHang(mo, red, 104);
				Console.Printf("AJARTEST info the ring closed at t=%d with the crate in the kiln, stamps %s", t, c.StampList());
			}
			if (MtoWait(t, "ringTakenBack", h.takenBack > mtoN, 3000))
			{
				Console.Printf("AJARTEST info taken back at t=%d (why %s) with %s", h.takenAt, h.why, h.stampsTaken);
				Check("sevenStampsAreTooMany", h.why == "stamps" && h.stampsTaken == "1,3,2,1,3,2,1");
				BeltTake(mo, 104); BeltTake(mo, 103); BeltTake(mo, 102);
				BeltHang(mo, green, 101);
				mtoFlag2 = false;
			}
			break;
		case 12:    // off the line: a crate put down on the hall's floor
			if (c && c.pos.x > 300 && !mtoFlag2) { mtoFlag2 = true; mtoN = h.takenBack; mtoT2 = t; c.SetOrigin((c.pos.x, 120, 0), true); }
			if (mtoFlag2 && (h.takenBack > mtoN || t - mtoT2 > 30))
			{
				Check("offTheLineTakenBack", h.takenBack > mtoN);
				Console.Printf("AJARTEST info put down at t=%d, taken back at t=%d (why %s)", mtoT2, h.takenAt, h.why);
				Check("whyOff", h.why == "off" && h.takenAt - mtoT2 <= 2);
				MtoNext(t);
			}
			else if (MtoIn(t) > 400) { Check("offTheLineTakenBack", false); MtoNext(t); }
			break;
		case 13:
			if (MtoWait(t, "theHopperGoesOn", h.issuedAt > h.takenAt && h.crate != null, 100))
				Check("noneLost", mtoFails == 0);
			break;
		case 14:    // VIOLET in 101: a crate goes through it into the night room, off the line: taken back at once
		case 15:    // a leaf in 101, its twin in the night room's brass frame: the same
		{
			if (MtoIn(t) == 1)
			{
				BeltTake(mo, 101);
				if (mtoStep == 14) BeltHang(mo, DoorOf(5), 101);
				else { BeltHang(mo, la, 101); BeltHang(mo, lb, 190); }
				if (c) h.TakeBack("script");
				mtoN = h.takenBack;
				Pose(mo, 300, 100, 0, 90);
			}
			string by = mtoStep == 14 ? "Violet" : "ALeaf";
			if (MtoIn(t) > 1 && MtoWait(t, "crateThrough" .. by .. "TakenBack", h.takenBack > mtoN, 400))
			{
				Console.Printf("AJARTEST info taken back (why %s) at (%.1f,%.1f) t=%d, came there t=%d", h.why, h.takenFrom.x, h.takenFrom.y, h.takenAt, h.crateCame);
				Check("offInTheNightRoomThrough" .. by, h.why == "off" && h.takenFrom.x > 2352 && h.takenFrom.x < 2704 && h.takenFrom.y > 128 && h.takenFrom.y < 384);
				Check("takenBackTheTicItCameThrough" .. by, h.takenAt == h.crateCame);
			}
			break;
		}
		case 16:    // all as it was, GREEN in 101
			if (MtoIn(t) == 1)
			{
				BeltTake(mo, 101); BeltTake(mo, 190);
				BeltHang(mo, green, 101);
				Check("noRingOfThat", Ring().closings == 0);
			}
			MtoWait(t, "theHopperGoesOnAgain", h.crate != null && h.issuedAt > h.takenAt, 120);
			break;
		case 17:    // and nothing has been left anywhere: one crate, the hopper's
			if (MtoIn(t) == 1)
			{
				int n = 0;
				let it = ThinkerIterator.Create("AjarCrate");
				while (it.Next()) n++;
				Check("oneCrateInTheLevel", n == 1);
				Console.Printf("AJARTEST info %d crates issued, %d taken back", h.issued, h.takenBack);
				MtoNext(t);
			}
			break;
		}
	}

	// MODE=4: in by a door and out again against the belt, walking, by each
	// of the three far sides (RED: the press's cell, GREEN: the kiln, BLUE:
	// labelling). The walking is the player's own: tools/smoke_MAP17_4.cfg
	// holds +forward down (cl_run 0) in each "walk" window; the script only
	// places the player and turns them round. No crates (the hopper stops).
	int walkFrom, walkOut;
	double walkSpeed;
	void MtoWalkOut(Actor mo, int t)
	{
		AjarHopper h = Hopper();
		if (t == 2) { h.paused = true; if (h.crate) h.crate.Destroy(); }
		if (t == 300) MtoPressHalt(true);         // (the press halted, up, while the player is held at its hatch: the cell)
		if (t == 1100) MtoPressHalt(false);
		// on the floor first: how fast does the player walk (no belt)?
		if (t == 60) Pose(mo, 40, 100, 0, 0);
		if (t > 60 && t < 300 && !walkFrom && mo.vel.Length() > 0.5) { walkFrom = t; Console.Printf("AJARTEST info the key is down at t=%d", t); }
		if (walkFrom && t == walkFrom + 20) mtoX = mo.pos.x;     // (at full speed by then; the wall is some 500 off)
		if (walkFrom && t == walkFrom + 50)
		{
			walkSpeed = (mo.pos.x - mtoX) / 30;
			Console.Printf("AJARTEST info walking on the floor: %.2f a tic (vel %.2f)", walkSpeed, mo.vel.Length());
			Check("walkingNotRunning", walkSpeed > 7.5 && walkSpeed < 9);
		}
		static const int colours[] = { 1, 3, 2 };
		static const string rooms[] = { "Cell", "Kiln", "Labelling" };
		int k = (t - 400) / 700, at = (t - 400) % 700;
		if (t < 400 || k > 2) return;
		AjarDoor d = DoorOf(colours[k]);
		bool inRoom = k == 0 ? InCell(mo) : k == 1 ? InKiln(mo) : InLabel(mo);
		if (at == 0)
		{
			BeltTake(mo, 101);
			BeltHang(mo, d, 101);
			Pose(mo, 520, 256, 0, 0);         // standing on the hall's belt: it carries them in
			walkOut = 0;
			mtoFlag = false;
		}
		if (at == 290)
		{
			Console.Printf("AJARTEST info %s: carried in and held at (%.1f,%.1f)", rooms[k], mo.pos.x, mo.pos.y);
			Check("riddenInto" .. rooms[k], inRoom);
			mo.angle = 180;                   // turned round; the key goes down at about 310
			mtoX = mo.pos.x;
		}
		if (at > 290 && at < 680 && inRoom && !mtoFlag && mo.vel.x < -0.5) { mtoFlag = true; mtoT1 = t; mtoX = mo.pos.x; }
		if (at > 290 && mtoFlag && !walkOut && InHall(mo))
		{
			walkOut = t;
			Console.Printf("AJARTEST info %s: walked out into the hall at t=%d, %d tics after starting from x %.1f: %.2f a tic against the belt",
				rooms[k], t, t - mtoT1, mtoX, (mtoX - 768) / (t - mtoT1));
		}
		if (at == 690) Check("walkedOutOf" .. rooms[k], walkOut > 0);
	}

	// MODE=5: views for screenshots (tools/smoke_MAP17_5.cfg shoots every 40
	// tics): the doors hung as for the way out, crates with stamps put down
	// before the camera, the notes, the board, the glass.
	void MtoViews(Actor mo, int t)
	{
		static const double views[] = {
			400, 300, 0, 90, 0,         // 0 the hall's board (GREEN in 101)
			300, 120, 0, 10, 0,         // 1 the hopper's belt and 101, a crate on it
			560, 100, 0, 18, 0,         // 2 through the window: the press's checker, its board and lamp
			1216, 150, 0, 90, -5,       // 3 the press's note, from the south
			900, 300, 0, 180, 0,        // 4 in the cell: the secret's note by RED's far side
			880, 440, 0, 270, 0,        // 5 the cell through its glass, from the north
			1440, 200, 0, 270, 8,       // 6 through the window into the kiln: its scale and note
			900, -380, 0, 0, 0,         // 7 the kiln's tunnel
			900, 660, 0, 15, 0,         // 8 labelling's gantry
			1800, 200, 0, 300, 5,       // 9 the bay: the scale, the shutter and its note, the lamp
			1980, 740, 0, 0, 0,         // 10 the wing's board
			1770, -270, 0, 0, 5,        // 11 crates before the camera: no stamps; R; R,G; G,B,R; B,R,G; five
			1780, -370, 0, 180, 0,      // 12 through the window into the kiln
			1780, 896, 0, 180, 0,       // 13 through the window into labelling
			1250, 100, 0, 180, 0,       // 14 the press hall: the cell, the press and its belt
			2080, 64, 0, 0, 0,          // 15 the bay's note, close
			2528, 140, 0, 90, 0,        // 16 the night room from the way in: VIOLET against the north wall
			2420, 256, 0, 0, 0,         // 17 the brass frame down the room
			2600, 256, 0, 180, 0,       // 18 VIOLET's far side
			1960, -96, 0, 0, 0,         // 19 the panel south of the shutter, its stub
			1960, 224, 0, 0, 0,         // 20 the panel north of the shutter, its stub
			1110, 330, 0, 180, 0,       // 21 the cell's torn note, from the press hall through the glass
			880, 440, 0, 235, 0,        // 22 ... and from north of the cell
			280, 160, 0, 180, 0,        // 23 the blank crate's torn note in the hall
			260, 320, 0, 194, 5,        // 24 the store's mouth, from the hall
			-24, 256, 0, 180, 0,        // 25 in the store
			400, 300, 0, 90, 0,         // 26 the hall's board: VIOLET in 102, GREEN in the brass frame
			1280, 300, 0, 90, 0,        // 27 the press hall's board
			1980, 704, 0, 0, 0,         // 28 the wing's board
			1990, -260, 0, 48, 0,       // 29 the shutter and both stubs from about 250, as Vadim stood (his note of 2026-12-18)
			2110, -96, 0, 0, 0,         // 30 the south panel's stub close: the wall unfaded where its sheet hung
			2110, 224, 0, 0, 0          // 31 the north panel's stub close
		};
		if (t == 2)
		{
			AjarHopper h = Hopper();
			BeltHang(mo, DoorOf(3), 101); BeltHang(mo, DoorOf(2), 103); BeltHang(mo, DoorOf(1), 104);
			BeltHang(mo, Leaf(0), 102); BeltHang(mo, Leaf(1), 105);
			static const int stamps[] = { 0, 1, 13, 321, 213, 32132 };
			for (int i = 0; i < 6; i++)
			{
				let c = AjarCrate(Actor.Spawn("AjarCrate", (1900, -380 + 44 * i, 0)));
				Array<int> digits;
				for (int code = stamps[i]; code > 0; code /= 10) digits.Insert(0, code % 10);
				for (int k = 0; k < digits.Size(); k++) c.stamps.Push(digits[k]);
				c.Bands();
			}
		}
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 26 * 40 - 20) { BeltHang(mo, DoorOf(5), 102); BeltHang(mo, DoorOf(3), 190); }
		int i = t / 40;
		if (i >= views.Size() / 5) return;
		Pose(mo, views[i * 5], views[i * 5 + 1], views[i * 5 + 2], views[i * 5 + 3]);
		mo.pitch = views[i * 5 + 4];
		if (t % 40 == 0)
		{
			AjarHopper h = Hopper();
			Console.Printf("AJARTEST view=%d crate=%s", i, h.crate ? String.Format("(%.0f,%.0f) %s", h.crate.pos.x, h.crate.pos.y, h.crate.StampList()) : "-");
		}
	}

	// MODE=6: the look board's tour (tools/look17.py; tools/board17_shots.sh, tools/smoke_MAP17_6.cfg; run with
	// -nomonsters): the same views in every look, each set at tic 20 + 70 n and shot 25 and 55 tics later. No door
	// is hung, so no view looks through one; the hopper's crates ride as they do.
	void MtoLook(Actor mo, int t)
	{
		static const double views[] = {
			// x, y, angle, pitch
			60, 60, 40, 0,          // 0 the hall from its south-west corner: the hopper, the belt, the board
			600, 470, 220, 0,       // 1 the hall from its north-east corner, back to its south wall
			300, 190, 172, 0,       // 2 the hopper over the belt's head, the store's mouth under it
			-36, 256, 180, 0,       // 3 the store behind the hopper
			800, 470, 335, 0,       // 4 the press hall from the north-west: the cell, the press
			1570, 40, 150, 0,       // 5 the press hall from the south-east, back to the cell
			1120, 345, 205, 0,      // 6 the press, from beside the cell's glass
			820, -420, 20, 0,       // 7 the kiln from the south-west: the tunnel
			1570, -100, 205, 0,     // 8 the kiln from the north-east, back along the belt
			1330, -170, 205, 0,     // 9 the kiln's east mouth, close
			820, 600, 30, 0,        // 10 labelling from the south-west
			1570, 930, 205, 0,      // 11 labelling from the north-east
			960, 700, 15, 0,        // 12 labelling's gantry
			1770, -420, 55, 0,      // 13 the wing from the south-west
			2140, 930, 235, 0,      // 14 the wing from the north-east
			1800, 200, 300, 5,      // 15 the bay: its belt, the scale, the shutter
			2210, 64, 0, 0,         // 16 the way from the shutter to the night room
			2210, -176, 40, 0,      // 17 the closet behind the panel south of the shutter
			352, 196, 270, 0,       // 18 the hall's south wall: GOODS INWARDS, MIND THE BELT (look 4)
			1152, 220, 270, -12,    // 19 the press hall's south wall: DANGER (look 4)
			1216, -360, 270, -25,   // 20 the kiln's south wall: the furnace chart (look 4)
			1216, 872, 90, -25,     // 21 labelling's north wall: the stencil bench (look 4)
			1984, -300, 270, -15,   // 22 the wing's south wall: the weighbridge (look 4)
			1900, -32, 180, -15,    // 23 the bay's west wall: BAY 105 (look 4)
			2224, -128, 0, -8       // 24 the closet south of the shutter: its lockers (look 4)
		};
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		int n = views.Size() / 4;
		for (int i = 0; i < n; i++)
		{
			if (t != 20 + 70 * i) continue;
			Pose(mo, views[i * 4], views[i * 4 + 1], 0, views[i * 4 + 2]);
			mo.pitch = views[i * 4 + 3];
			Console.Printf("AJARTEST view=%d at (%.0f,%.0f) angle %.0f", i, views[i * 4], views[i * 4 + 1], views[i * 4 + 2]);
		}
		if (t == 20 + 70 * n + 30) Console.Printf("AJARTEST mtoLookDone=1 views=%d", n);
	}

	// MODE=11: is each sealed frame seen before it is reached (PLAN.md, "Owed", "four things the outline check could
	// not see"; the design: "Glass lets ... the wing see into the kiln and into labelling, so each sealed frame is
	// seen before it is reached")? Reckoned, not judged by eye: a mark stands in the mouth of the kiln's frame (103)
	// and of labelling's (104), and the player is put on every 16 of the hall, the press hall and the wing (the rooms
	// walked before either is reached) and asked whether he sees it (Doom's own sight: glass does not stop it, a sill
	// does). Then views for screenshots (tools/smoke_MAP17_11.cfg, every 40 tics from 60), no door hung until view 5.
	int MtoSeenFrom(Actor mo, Actor mark, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		for (double x = x1 + 16; x < x2; x += 16)
			for (double y = y1 + 16; y < y2; y += 16)
			{
				if (!level.IsPointInLevel((x, y, 1))) continue;
				Sector s = level.PointInSector((x, y));
				double f = s.floorplane.ZatPoint((x, y));
				if (f > 24 || s.ceilingplane.ZatPoint((x, y)) - f < 56) continue;     // (a rack, a stand, a window's sill: nobody stands there)
				mo.SetOrigin((x, y, f), false);
				if (mo.CheckSight(mark, SF_IGNOREVISIBILITY)) n++;
			}
		return n;
	}
	void MtoSeenFrame(Actor mo, int frame, string room, double y, double lx1, double ly1, double lx2, double ly2)
	{
		// the mark: 4 inside the frame's mouth (the mouth is on x 1600, the recess goes east), at the height of a door's middle
		Actor mark = Actor.Spawn("MapSpot", (1604, y, 48));
		int hall = MtoSeenFrom(mo, mark, 0, 0, 640, 512), press = MtoSeenFrom(mo, mark, 768, 0, 1600, 512);
		int wing = MtoSeenFrom(mo, mark, 1728, -448, 2176, 960), own = MtoSeenFrom(mo, mark, lx1, ly1, lx2, ly2);
		Console.Printf("AJARTEST info frame %d (%s): its mouth is seen from %d places of the hall, %d of the press hall, %d of the wing; from %d of its own room",
			frame, room, hall, press, wing, own);
		Check("frame" .. frame .. "IsSeenInItsOwnRoom", own > 0);                    // (the reckoning itself works)
		Check("frame" .. frame .. "IsSeenBeforeItIsReached", hall + press + wing > 0);
		mark.Destroy();
	}
	void MtoSeen(Actor mo, int t)
	{
		static const double views[] = {
			// x, y, angle, pitch
			1780, 896, 180, 0,      // 0 the wing's window into labelling, straight
			1740, 940, 205, 0,      // 1 the same window from its north jamb, aslant to the south-west
			1900, 768, 180, 0,      // 2 the wing's west wall where 104's back is
			1480, 470, 68, 0,       // 3 the press hall's window onto labelling (2026-12-05), aslant: the belt's end and 104
			1380, 40, 320, 0,       // 4 the press hall's window into the kiln, aslant: 103
			560, 256, 0, 0,         // 5 BLUE hung in 101: through it, down labelling's belt
			1300, 700, 10, 0,       // 6 in labelling: 104 and the window north of it
			1780, -368, 180, 0,     // 7 the wing's window into the kiln, straight
			1536, 420, 90, 0,       // 8 the press hall's window onto labelling, straight
			1300, 330, 60, 0        // 9 the press hall's north wall: the board, GREEN, the window
		};
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 2)
		{
			MtoSeenFrame(mo, 103, "the kiln", -256, 768, -448, 1600, -64);
			MtoSeenFrame(mo, 104, "labelling", 768, 768, 576, 1600, 960);
		}
		int n = views.Size() / 4;
		if (t == 40 + 40 * 5) BeltHang(mo, DoorOf(2), 101);
		if (t == 40 + 40 * 6) BeltTake(mo, 101);
		int i = t / 40 - 1;
		if (i < 0 || i >= n)
		{
			Pose(mo, 300, 400, 0, 0);
			if (t == 40 + 40 * n + 10) Console.Printf("AJARTEST mtoSeenDone=1 views=%d", n);
			return;
		}
		Pose(mo, views[i * 4], views[i * 4 + 1], 0, views[i * 4 + 2]);
		mo.pitch = views[i * 4 + 3];
		if (t % 40 == 0) Console.Printf("AJARTEST view=%d at (%.0f,%.0f) angle %.0f", i, views[i * 4], views[i * 4 + 1], views[i * 4 + 2]);
	}
}

// --- MAP17: the line delivers (PLAN.md, "MAP17: the line delivers"): the press over the cell's belt (AjarBeltPress,
// belt.zs, running from the start) and the STORES lever (AjarHopper.Activate). MAP=MAP17 MODE=7..10 tools/smoke.sh:
//   7  RED in 101 (the press), GREEN in 102, a TEAL leaf in 103 and its twin in 105 (on to the bay's scale);
//   8  GREEN in 101 (the kiln's 40-high tunnel), a leaf in 103 and its twin in 105;
//   9  nothing in 101 (all stands at the empty frame); the lever pulled with a crate on the line; the lever a second
//      time; then the player in front of some of them and behind others, not notarget;
//   10 BLUE in 101 (labelling's 72-high gantry), nothing in 104.
// Each thing the hopper drops (and what a monster drops) is watched every tic. The player is god-moded and notarget,
// out of the stores' sight (labelling, or the kiln in MODE 10: no door they ride through looks onto it).
class AjarStoreWatch : Object
{
	Actor a;
	string name;
	int n;                      // 1..10: its place in the stores; 0 what a monster dropped
	bool monster, barrel;
	int putOn, hurt, died, woke, stirred, offBelt, explodeAt, atHatch, lastMove;
	int side;                   // (MODE 9) the player in front of it 1, behind it -1
	double t1, t2, vIn, ceilUnder, prevX;     // (MODE 7, the crates by hand)
	bool eastAtDrop, asleepAtDrop, inOrder;
	string wokeBy;
	Vector3 deathPos, explodePos, restPos, wokePos;
}

extend class AjarHandler
{
	Array<AjarStoreWatch> dvW;
	int dvStep, dvBegan, dvPulledT, dvT1, dvN;
	bool dvLit;                 // a checker's lamp lit while no crate had been on the line since the pull
	bool dvCratesOn;            // (from when the test lets crates on again)
	AjarCrate dvCrate;
	Vector2 dvP;

	void MtoPressHalt(bool halt)
	{
		let p = AjarBeltPress.Find();
		if (!p) return;
		if (halt) p.Halt(); else p.Start();
		Console.Printf("AJARTEST info the press %s at t=%d", halt ? "halted" : "started again", level.maptime);
	}

	void DvNext(int t) { dvStep++; dvBegan = t; }
	int DvIn(int t) { return t - dvBegan; }

	string DvRoom(Vector3 p)
	{
		if (p.x >= 0 && p.x <= 640 && p.y >= 0 && p.y <= 512) return "the hall";
		if (p.x >= 768 && p.x <= 992 && p.y >= 160 && p.y <= 352) return p.x + 0 >= 928 ? "the cell, under the press" : "the cell";
		if (p.x > 992 && p.x < 1056 && abs(p.y - 256) < 32) return "the hatch";
		if (p.x >= 768 && p.x <= 1600 && p.y >= 0 && p.y <= 512) return "the press hall";
		if (p.x >= 768 && p.x <= 1600 && p.y >= -448 && p.y <= -64) return p.x < 1024 ? "the kiln, west of the tunnel" : p.x <= 1216 ? "the kiln's tunnel" : "the kiln, east of the tunnel";
		if (p.x >= 768 && p.x <= 1600 && p.y >= 576 && p.y <= 960) return p.x < 1088 ? "labelling, west of the gantry" : p.x <= 1152 ? "labelling, under the gantry" : "labelling, east of the gantry";
		if (p.x >= 1728 && p.x <= 2176 && p.y >= 0 && p.y <= 128) return p.x >= 1856 && p.x <= 2016 ? "the bay's scale" : "the bay";
		if (p.x >= 1728 && p.x <= 2176) return "the wing";
		return "elsewhere";
	}
	string DvWhere(Actor a)
	{
		if (!a) return "gone";
		return String.Format("(%.1f,%.1f,%.1f) in %s%s", a.pos.x, a.pos.y, a.pos.z, DvRoom(a.pos), Hopper().OnLine(a) ? ", on the line" : ", off the line");
	}

	AjarStoreWatch DvWatch(Actor a, int n, int t)
	{
		let w = new("AjarStoreWatch");
		w.a = a; w.n = n; w.putOn = t; w.lastMove = t; w.restPos = a.pos;
		w.name = n .. " " .. a.GetClassName();
		w.inOrder = n > 0 && n <= AjarHopper.STORES.Size() && a.GetClass() == AjarHopper.STORES[n - 1];
		w.monster = a.bIsMonster;
		w.barrel = a is "ExplosiveBarrel";
		w.eastAtDrop = a.angle == 0;
		w.asleepAtDrop = !a.bIsMonster || (!a.target && a.InStateSequence(a.CurState, a.SpawnState) && a.bAmbush);
		dvW.Push(w);
		return w;
	}

	bool DvWatched(Actor a)
	{
		for (int i = 0; i < dvW.Size(); i++) if (dvW[i].a == a) return true;
		return false;
	}

	void DvTick(int t)
	{
		AjarHopper h = Hopper();
		int k = 0;
		for (int i = 0; i < dvW.Size(); i++) if (dvW[i].n > 0) k++;
		for (; k < h.delivered.Size(); k++) if (h.delivered[k]) DvWatch(h.delivered[k], k + 1, t);
		// what a monster dropped (the sergeant's shotgun)
		let ii = ThinkerIterator.Create("Inventory");
		Inventory g;
		while (g = Inventory(ii.Next()))
			if (g.bDropped && !g.Owner && !DvWatched(g))
			{
				let w = DvWatch(g, 0, t);
				w.name = "dropped " .. g.GetClassName();
				Console.Printf("AJARTEST info %s at t=%d %s", w.name, t, DvWhere(g));
			}
		for (int i = 0; i < dvW.Size(); i++)
		{
			let w = dvW[i];
			Actor a = w.a;
			if (!a) continue;
			Vector3 p = a.pos;
			if (!w.hurt && a.health < a.SpawnHealth() && (w.monster || w.barrel)) w.hurt = t;
			if (!w.died && a.health <= 0 && (w.monster || w.barrel)) { w.died = t; w.deathPos = p; }
			if (a.health > 0 && w.monster)
			{
				if (!w.woke && a.target) { w.woke = t; w.wokePos = p; w.wokeBy = a.target.GetClassName(); }
				if (!w.stirred && !a.InStateSequence(a.CurState, a.SpawnState)) w.stirred = t;
			}
			if (a.health > 0 && (w.monster || w.barrel))
			{
				if (!w.atHatch && p.x + a.radius > 928 && p.x < 992 && abs(p.y - 256) < 32 && (p - w.restPos).Length() < 0.01 && t > w.putOn + 5) w.atHatch = t;     // held under the press
				if (!w.offBelt && !h.OnLine(a)) w.offBelt = t;
			}
			if (w.barrel && !w.explodeAt && a.sprite == a.GetSpriteIndex('BEXP') && a.frame == 3) { w.explodeAt = t; w.explodePos = p; }
			if ((p - w.restPos).Length() > 0.001) { w.lastMove = t; w.restPos = p; }
			if ((t - w.putOn) % 70 == 0)
				Console.Printf("AJARTEST info t=%d %s %s health %d%s", t, w.name, DvWhere(a), a.health, w.monster && a.target ? " (awake)" : "");
		}
		// no checker's lamp lights for anything the stores bring
		if (!dvCratesOn)
		{
			let li = ThinkerIterator.Create("AjarCheckLamp");
			Actor l;
			// (the RETURNS plate's lamp, mode 1, is red while steel door B is shut: lit is green)
			while (l = Actor(li.Next())) if ((l.args[1] == 1 ? l.frame == 2 : l.frame != 0) && !dvLit) { dvLit = true; Console.Printf("AJARTEST info a checker's lamp lit at t=%d", t); }
		}
	}

	// every watched thing has not moved for `tics` (or is gone)
	bool DvResting(int t, int tics)
	{
		if (dvW.Size() < 10) return false;
		for (int i = 0; i < dvW.Size(); i++) if (dvW[i].a && t - dvW[i].lastMove < tics) return false;
		return true;
	}

	void DvReport(string part)
	{
		for (int i = 0; i < dvW.Size(); i++)
		{
			let w = dvW[i];
			Console.Printf("AJARTEST info %s: %s put on t=%d (facing east %d, asleep and deaf %d), held under the press %s, first hurt %s, dead %s%s, woke %s, left its spawn state %s, off the line %s%s; rests since t=%d %s",
				part, w.name, w.putOn, w.eastAtDrop, w.asleepAtDrop, w.atHatch ? String.Format("t=%d", w.atHatch) : "never",
				w.hurt ? String.Format("t=%d", w.hurt) : "never", w.died ? String.Format("t=%d", w.died) : "no",
				w.died ? String.Format(" at (%.1f,%.1f) in %s", w.deathPos.x, w.deathPos.y, DvRoom(w.deathPos)) : "",
				w.woke ? String.Format("t=%d at (%.1f,%.1f), its target a %s", w.woke, w.wokePos.x, w.wokePos.y, w.wokeBy) : "never",
				w.stirred ? String.Format("t=%d", w.stirred) : "never", w.offBelt ? String.Format("t=%d", w.offBelt) : "never",
				w.explodeAt ? String.Format(", went off t=%d at (%.1f,%.1f,%.1f) in %s, %.1f past the hatch's west mouth (992)", w.explodeAt, w.explodePos.x, w.explodePos.y, w.explodePos.z, DvRoom(w.explodePos), w.explodePos.x - 992) : "",
				w.lastMove, DvWhere(w.a));
		}
	}

	// the lever, by the player's USE (the line's own special: Thing_Activate on the hopper, once)
	bool DvPull(Actor mo)
	{
		Pose(mo, 24, 352, 0, 180);
		Line l = FindLine(1700);
		bool ok = l && l.Activate(mo, 0, SPAC_Use);
		dvPulledT = level.maptime;
		Console.Printf("AJARTEST info USE on the STORES lever at t=%d: %d; its texture now %s, its special %d", level.maptime, ok, l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "-", l ? l.special : -1);
		return ok;
	}

	// the stores, as dropped: ten, in the order, one every 50 tics, facing east, the monsters asleep and deaf
	void DvStoresChecks()
	{
		AjarHopper h = Hopper();
		bool order = h.dropped == 10 && h.delivered.Size() == 10, gaps = true, east = true, asleep = true;
		string at = "";
		for (int i = 0; i < h.droppedAt.Size(); i++)
		{
			at = at .. (i ? ", " : "") .. (h.droppedAt[i] - dvPulledT);
			if (i && h.droppedAt[i] - h.droppedAt[i - 1] != AjarHopper.EVERY) gaps = false;
		}
		int n = 0;
		for (int i = 0; i < dvW.Size(); i++)
		{
			let w = dvW[i];
			if (!w.n) continue;
			n++;
			if (!w.inOrder) order = false;
			if (!w.eastAtDrop) east = false;
			if (!w.asleepAtDrop) asleep = false;
		}
		Console.Printf("AJARTEST info the stores dropped at %s tics after the pull; all out from under the chute %d after; the first crate after them issued %d after",
			at, h.storesDoneAt - dvPulledT, h.issuedAt - dvPulledT);
		Check("storesTenInOrder", order && n == 10);
		Check("storesOneEvery50", gaps && h.droppedAt.Size() == 10 && h.droppedAt[0] - dvPulledT >= AjarHopper.FIRST && h.droppedAt[0] - dvPulledT <= AjarHopper.FIRST + 1);
		Check("storesFacingEastAsleepDeaf", east && asleep);
	}

	// the stations, checkers and scales took no notice of what the stores brought
	void DvCheckersChecks(string pre)
	{
		bool quiet = true;
		for (int k = 1; k <= 3; k++)
		{
			let c = Checker(k);
			Console.Printf("AJARTEST info %s: %s read %d, refused %d, filled %d %d %d, said \"%s\"", pre, c.Name(), c.reads, c.refusals, c.filled, c.filled2, c.filled3, c.lastSaid);
			if (c.reads || c.refusals || c.filled || c.filled2 || c.filled3) quiet = false;
		}
		Check(pre .. "CheckersTookNoNotice", quiet && !dvLit && !TagOpen(1) && !TagOpen(2) && !TagOpen(3) && !TagOpen(4) && !TagOpen(5));
	}

	bool DvAll(bool monsters, bool barrel, bool supplies, int what)
	{
		// what: 0 alive and never woke, 1 dead, 2 exists
		for (int i = 0; i < dvW.Size(); i++)
		{
			let w = dvW[i];
			if (!w.n) continue;
			bool sup = !w.monster && !w.barrel;
			if (!((monsters && w.monster) || (barrel && w.barrel) || (supplies && sup))) continue;
			if (what == 0 && !(w.a && w.a.health > 0 && !w.woke)) return false;
			if (what == 1 && !w.died) return false;
			if (what == 2 && !w.a) return false;
		}
		return true;
	}

	void MtoDelivers(Actor mo, int t, int mode)
	{
		AjarHopper h = Hopper();
		AjarDoor red = DoorOf(1), green = DoorOf(3), blue = DoorOf(2), la = Leaf(0), lb = Leaf(1);
		if (t < 2) return;
		if (dvPulledT) DvTick(t);
		if (t == 2)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			dvBegan = t;
			if (mode != 9)
			{
				if (h.crate) { h.crate.Destroy(); h.crate = null; }     // the stores from a clear line (MODE 9 pulls with a crate on it)
				if (mode == 7) { BeltHang(mo, red, 101); BeltHang(mo, green, 102); }
				if (mode == 8) BeltHang(mo, green, 101);
				if (mode == 10) BeltHang(mo, blue, 101);
				if (mode == 7 || mode == 8) { BeltHang(mo, la, 103); BeltHang(mo, lb, 105); }
				Check("leverPulled", DvPull(mo) && h.pulled && !h.crate);
				if (mode == 10) Pose(mo, 1300, -400, 0, 90); else Pose(mo, 1400, 900, 0, 270);
				Console.Printf("AJARTEST info 101 %s, 102 %s, 103 %s, 105 %s; the player at %s", FindFrame(101).door ? FindFrame(101).door.Label() : "empty",
					FindFrame(102).door ? FindFrame(102).door.Label() : "empty", FindFrame(103).door ? FindFrame(103).door.Label() : "empty",
					FindFrame(105).door ? FindFrame(105).door.Label() : "empty", DvWhere(mo));
			}
			else Pose(mo, 24, 352, 0, 180);
			DvNext(t);
		}
		if (mode == 7) DvRed(mo, t);
		else if (mode == 8) DvGreen(mo, t);
		else if (mode == 9) DvNothing(mo, t);
		else DvBlue(mo, t);
	}

	// MODE 7: RED in 101: through the press
	void DvRed(Actor mo, int t)
	{
		AjarHopper h = Hopper();
		switch (dvStep)
		{
		case 1:     // the stores go; the first crate after them (taken off again, so that the checkers see only the stores)
			if (h.storesDoneAt && h.crate && h.issuedAt > h.storesDoneAt)
			{
				Console.Printf("AJARTEST info the first crate after the stores issued at t=%d, %d tics after they were all out", h.issuedAt, h.issuedAt - h.storesDoneAt);
				Check("cratesAgainAfterTheStores", h.issuedAt - h.storesDoneAt >= AjarHopper.AGAIN && h.issuedAt - h.storesDoneAt <= AjarHopper.AGAIN + 2);
				h.paused = true;
				h.TakeBack("script");
				DvNext(t);
			}
			else if (DvIn(t) > 1500) { Check("cratesAgainAfterTheStores", false); DvNext(t); }
			break;
		case 2:     // all rests where it comes to (or is gone)
			if (DvResting(t, 70) || DvIn(t) > 2500)
			{
				DvReport("RED");
				DvStoresChecks();
				bool hatch = true, press = true, asleep = true, corpses = true, bay = true;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (!w.monster) continue;
					if (!w.atHatch) hatch = false;
					if (!w.died || w.deathPos.x + w.a.radius < 928 || w.deathPos.x > 992 || abs(w.deathPos.y - 256) > 32) press = false;
					if (w.woke) asleep = false;
					if (!w.a || w.a.pos.x < 1056) corpses = false;
					if (!w.a || !InBay(w.a)) bay = false;
				}
				Check("redMonstersHeldUnderThePress", hatch);
				Check("redMonstersKilledByThePress", press);
				Check("redMonstersKilledAsleep", asleep);
				Check("redCorpsesRideOnPastTheHatch", corpses);
				Check("redCorpsesToTheBay", bay);
				bool gun = false, sup = true, barrel = false;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (!w.n && w.a && w.a is "Shotgun" && InBay(w.a)) gun = true;
					if (w.n && !w.monster && !w.barrel && !(w.a && !Inventory(w.a).Owner && InBay(w.a))) sup = false;
					if (w.barrel)
					{
						barrel = w.died && w.deathPos.x + 10 > 928 && w.deathPos.x < 992 && w.explodeAt > 0;
						Console.Printf("AJARTEST info the barrel: at the hatch t=%d, set off t=%d at (%.1f,%.1f), went off t=%d at (%.1f,%.1f), %.1f past the hatch's west mouth, in %s",
							w.atHatch, w.died, w.deathPos.x, w.deathPos.y, w.explodeAt, w.explodePos.x, w.explodePos.y, w.explodePos.x - 992, DvRoom(w.explodePos));
					}
				}
				Check("redSergeantsGunRidesToTheBay", gun);
				Check("redBarrelSetOffByThePress", barrel);
				Check("redSuppliesArriveCleanInTheBay", sup);
				DvCheckersChecks("red");
				dvCratesOn = true;
				h.paused = false;
				dvN = h.issued;
				DvNext(t);
			}
			break;
		case 3:     // crates again: the next one passes the press and the hatch, and is read
			if (!dvCrate && h.issued > dvN && h.crate) dvCrate = h.crate;
			if (dvCrate && dvCrate.pos.x > 1100 || DvIn(t) > 700)
			{
				bool ok = dvCrate && dvCrate.pos.x > 1100 && dvCrate.StampList() == "1";
				Console.Printf("AJARTEST info the crate after: %s, stamps %s; the press's checker read %d (%s)", dvCrate ? DvWhere(dvCrate) : "none",
					dvCrate ? dvCrate.StampList() : "-", Checker(1).reads, Checker(1).lastRead);
				Check("redCratesPassThePressAgain", ok);
				DvNext(t);
			}
			break;
		case 4:
			if (DvIn(t) == 120)
			{
				Check("redCrateReadAtThePressChecker", Checker(1).reads >= 1 && Checker(1).filled && Checker(1).lastRead == "1");
				h.paused = true;
				if (h.crate) h.TakeBack("script");
				MtoPressHalt(true);
				DvNext(t);
			}
			break;
		case 5:     // MAP17's belt under the press: a crate with the press halted (up), then six 15 tics apart with it running
			if (DvIn(t) == 30) DvPutCrate(t, 0);
			if (DvIn(t) == 200) MtoPressHalt(false);
			if (DvIn(t) >= 210 && DvIn(t) <= 285 && (DvIn(t) - 210) % 15 == 0) DvPutCrate(t, (DvIn(t) - 210) / 15 + 1);
			if (DvIn(t) == 520)
			{
				bool slowed = false, harmed = false, stamps = true, low = false;
				let r0 = dvC[0];
				for (int i = 0; i < dvC.Size(); i++)
				{
					let r = dvC[i];
					AjarCrate c = AjarCrate(r.a);
					double took = r.t2 - r.t1;
					Console.Printf("AJARTEST info the press and crates: crate %d (%s) 850..1100 in %.3f tics, vel.x %.3f over the press's middle, the press's head down to %.2f over it while it was under it; now %s, stamps %s, health %d",
						i, i ? "the press running" : "the press halted", took, r.vIn, r.ceilUnder, c ? DvWhere(c) : "gone", c ? c.StampList() : "-", c ? c.health : -1);
					if (r.t1 < 0 || r.t2 < 0 || abs(took - (r0.t2 - r0.t1)) >= 0.05 || abs(r.vIn - r0.vIn) >= 0.05) slowed = true;
					if (!c || c.health != c.SpawnHealth()) harmed = true;
					if (!c || !c.stamps.Size() || c.stamps[0] != 1) stamps = false;     // (RED first: it may have gone on through GREEN)
					if (i && r.ceilUnder < 40.01) low = true;
				}
				Check("pressCratesNotSlowedAtMap17sSpeed", !slowed && dvC.Size() == 7);
				Check("pressCratesNotHarmed", !harmed);
				Check("pressCratesStamped", stamps);
				Check("pressACratePassedUnderItAtItsLowest", low);
				Console.Printf("AJARTEST info MODE 7 done at t=%d", t);
				DvNext(t);
			}
			break;
		}
		DvCratesTick(t);
	}

	// crates put on the cell's belt by hand (not the hopper's): when each passes x 850 and 1100, its speed over the
	// press's middle, the press's head over it
	Array<AjarStoreWatch> dvC;
	void DvPutCrate(int t, int n)
	{
		let c = Actor.Spawn("AjarCrate", (800, 256, 0));
		let w = new("AjarStoreWatch");
		w.a = c; w.n = n; w.putOn = t; w.t1 = w.t2 = -1; w.ceilUnder = 999; w.prevX = c.pos.x;
		dvC.Push(w);
	}
	void DvCratesTick(int t)
	{
		let p = AjarBeltPress.Find();
		for (int i = 0; i < dvC.Size(); i++)
		{
			let w = dvC[i];
			if (!w.a) continue;
			double x = w.a.pos.x;
			if (w.t1 < 0 && w.prevX < 850 && x >= 850) w.t1 = t - 1 + (850 - w.prevX) / (x - w.prevX);
			if (w.t2 < 0 && w.prevX < 1100 && x >= 1100) w.t2 = t - 1 + (1100 - w.prevX) / (x - w.prevX);
			if (w.prevX < 960 && x >= 960) w.vIn = w.a.vel.x;
			if (x + 16 > 928 && x - 16 < 992 && abs(w.a.pos.y - 256) < 32) w.ceilUnder = min(w.ceilUnder, p.CeilZ());
			w.prevX = x;
		}
	}

	// MODE 8: GREEN in 101: the kiln's tunnel
	void DvGreen(Actor mo, int t)
	{
		AjarHopper h = Hopper();
		switch (dvStep)
		{
		case 1:     // the queue stands; the first crate after the stores stands behind it and is taken back
			if (h.storesDoneAt && h.takenBack > 0 && h.takenAt > h.storesDoneAt && DvResting(t, 35) || DvIn(t) > 3000)
			{
				DvReport("GREEN");
				DvStoresChecks();
				double front = -1;
				bool at = true;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (!(w.monster || w.barrel)) continue;
					if (!w.a || !InKiln(w.a) || w.a.pos.x + w.a.radius > 1024.5 || abs(w.a.pos.y + 256) > 32) at = false;
					else front = max(front, w.a.pos.x + w.a.radius);
				}
				Console.Printf("AJARTEST info the queue's front at x %.1f (the tunnel's mouth 1024)", front);
				Check("greenQueueStandsAtTheTunnel", at && front > 1020);
				Check("greenQueueAsleep", DvAll(true, true, false, 0));
				bool sup = true;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (w.n && !w.monster && !w.barrel && !(w.a && InBay(w.a))) sup = false;
				}
				Check("greenSuppliesRideUnderToTheBay", sup);
				Console.Printf("AJARTEST info the crate behind the queue taken back (why %s) at (%.1f,%.1f) t=%d, issued t=%d, stamps '%s'", h.why, h.takenFrom.x, h.takenFrom.y, h.takenAt, h.issuedAt, h.stampsTaken);
				Check("greenCrateBehindTheQueueTakenBack", h.why == "still" && h.takenFrom.x < 1024 && h.takenFrom.x > 768 && abs(h.takenFrom.y + 256) < 32);
				DvCheckersChecks("green");
				dvCratesOn = true;
				// one shot at the barrel
				for (int i = 0; i < dvW.Size(); i++) if (dvW[i].barrel && dvW[i].a) dvW[i].a.DamageMobj(null, null, 100, 'None');
				DvNext(t);
			}
			break;
		case 2:     // what the barrel did; the rest killed
			if (DvIn(t) == 40)
			{
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (!w.monster) continue;
					Console.Printf("AJARTEST info the barrel's blast: %s %s", w.name, w.a && w.a.health > 0 ? String.Format("alive, health %d", w.a.health) : "killed");
					if (w.a && w.a.health > 0) w.a.DamageMobj(null, null, w.a.health + 100, 'None');
				}
			}
			if (DvIn(t) == 41) { Check("greenQueueKilled", DvAll(true, true, false, 1)); dvN = h.takenBack; dvCrate = null; DvNext(t); }
			break;
		case 3:     // the corpses ride under; a crate passes the tunnel again
			if (h.crate && InKiln(h.crate) && h.crate.pos.x > 1230) dvCrate = h.crate;
			if (dvCrate && DvIn(t) > 200 || DvIn(t) > 1500)
			{
				bool corpses = true;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (w.monster && !(w.a && (w.a.pos.x > 1216 || InBay(w.a)))) corpses = false;
				}
				DvReport("GREEN after");
				Check("greenCorpsesRideUnder", corpses);
				Check("greenCratesPassAgain", dvCrate != null);
				Console.Printf("AJARTEST info a crate through the tunnel %s; the kiln's scale read %d (%s)", dvCrate ? DvWhere(dvCrate) : "none", Checker(2).reads, Checker(2).lastRead);
				Console.Printf("AJARTEST info MODE 8 done at t=%d", t);
				DvNext(t);
			}
			break;
		}
	}

	// MODE 9: nothing in 101: all stands at the empty frame in the hall. The lever pulled with a crate on the line; the
	// lever once only; the player seen from in front.
	void DvNothing(Actor mo, int t)
	{
		AjarHopper h = Hopper();
		Line l = FindLine(1700);
		// at the end, a view of the press from the press hall through the cell's glass (tools/smoke_MAP17_9.cfg shoots
		// four times over one stroke from t=2330)
		if (dvStep >= 6 && t >= 2300 && t < 2500)
		{
			Pose(mo, 900, 60, 0, 70);         // in the press hall south of the cell, looking through its south glass
			mo.pitch = 0;
			if (t % 7 == 0) Console.Printf("AJARTEST info t=%d the view from the press hall: the press's head %.1f over the belt", t, AjarBeltPress.Find().CeilZ());
		}
		switch (dvStep)
		{
		case 1:     // the first crate on the hall's belt: pull
			if (DvIn(t) == 38)
			{
				dvCrate = h.crate;
				Console.Printf("AJARTEST info the crate on the line at the pull: %s", dvCrate ? DvWhere(dvCrate) : "none");
				bool on = dvCrate && InHall(dvCrate) && dvCrate.pos.x > 100 && h.issued == 1;
				bool ok = DvPull(mo);
				Check("leverPulledWithACrateOnTheLine", on && ok && h.pulled && h.crate == dvCrate);
				Pose(mo, 1400, 900, 0, 270);
				DvNext(t);
			}
			break;
		case 2:     // that crate goes its way: to the empty frame, and taken back there by the hopper's own rule
			if (h.takenBack >= 1 || DvIn(t) > 900)
			{
				Console.Printf("AJARTEST info the crate on the line at the pull taken back (why %s) at (%.1f,%.1f) t=%d", h.why, h.takenFrom.x, h.takenFrom.y, h.takenAt);
				Check("theCrateOnTheLineGoesItsWay", h.takenBack == 1 && h.why == "still" && h.takenFrom.x > 590 && abs(h.takenFrom.y - 256) < 32 && h.issued == 1);
				DvNext(t);
			}
			break;
		case 3:     // the stores stand at the frame; a crate after them stands behind and is taken back
			if (h.storesDoneAt && h.takenBack >= 2 && h.takenAt > h.storesDoneAt && DvResting(t, 35) || DvIn(t) > 2500)
			{
				DvReport("nothing in 101");
				DvStoresChecks();
				bool all = true;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (w.n && !(w.a && InHall(w.a) && w.a.pos.x > 300 && abs(w.a.pos.y - 256) < 32)) all = false;
				}
				Check("nothingAllStandAtTheEmptyFrame", all);
				Check("nothingMonstersAsleep", DvAll(true, true, false, 0));
				Console.Printf("AJARTEST info the crate after them taken back (why %s) at (%.1f,%.1f) t=%d, issued t=%d", h.why, h.takenFrom.x, h.takenFrom.y, h.takenAt, h.issuedAt);
				Check("nothingCrateAfterThemTakenBack", h.why == "still" && h.takenFrom.x < 620 && h.takenFrom.x > 100 && abs(h.takenFrom.y - 256) < 32);
				// the lever a second time: nothing
				dvN = h.dropped;
				Pose(mo, 24, 352, 0, 180);
				bool again = l.Activate(mo, 0, SPAC_Use);
				level.ExecuteSpecial(130 /* Thing_Activate */, mo, null, false, 170);
				Console.Printf("AJARTEST info USE on the lever again: %d; its special %d, its texture %s", again, l.special, TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
				mtoX = h.pulledAt;
				Pose(mo, 1400, 900, 0, 270);
				dvT1 = again;
				DvNext(t);
			}
			break;
		case 4:
			if (DvIn(t) == 150)
			{
				Check("leverWorksOnce", !dvT1 && l.special == 0 && h.dropped == dvN && h.dropped == 10 && h.delivered.Size() == 10 && h.pulledAt == mtoX
					&& TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) == "AJICL3N");
				// the player in the hall, south of the belt, east of the last monster: in front of some, behind others
				double lastX = 9999;
				for (int i = 0; i < dvW.Size(); i++) if (dvW[i].monster && dvW[i].a) lastX = min(lastX, dvW[i].a.pos.x);
				dvP = (min(lastX + 120, 600), 120);
				Pose(mo, dvP.x, dvP.y, 0, 90);
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (!w.monster || !w.a) continue;
					double d = Actor.DeltaAngle(w.a.angle, VectorAngle(dvP.x - w.a.pos.x, dvP.y - w.a.pos.y)), dist = (dvP - w.a.pos.xy).Length();
					bool sight = w.a.CheckSight(mo);
					w.side = abs(d) < 85 && sight && dist > 80 ? 1 : abs(d) > 95 && dist > 80 ? -1 : 0;
					Console.Printf("AJARTEST info %s: the player at %.0f degrees from its facing, %.0f away, %s: %s", w.name, d, dist,
						sight ? "in its sight" : "out of its sight", w.side > 0 ? "in front" : w.side < 0 ? "behind" : "neither");
				}
				mo.player.cheats &= ~CF_NOTARGET;
				Console.Printf("AJARTEST info the player put at (%.0f,%.0f), not notarget, at t=%d", dvP.x, dvP.y, t);
				DvNext(t);
			}
			break;
		case 5:
			if (DvIn(t) == 40)
			{
				int front = 0, frontWoke = 0, behind = 0, behindWoke = 0;
				for (int i = 0; i < dvW.Size(); i++)
				{
					let w = dvW[i];
					if (!w.monster || !w.a) continue;
					bool byPlayer = w.woke && w.wokeBy.IndexOf("Player") >= 0;
					Console.Printf("AJARTEST info %s (%s): woke %s", w.name, w.side > 0 ? "the player in front" : w.side < 0 ? "the player behind" : "neither",
						w.woke ? String.Format("t=%d (%d tics after the player came), its target a %s", w.woke, w.woke - dvBegan, w.wokeBy) : "no");
					if (w.side > 0) { front++; if (byPlayer) frontWoke++; }
					if (w.side < 0) { behind++; if (byPlayer) behindWoke++; }
				}
				Check("aMonsterSeeingThePlayerInFrontWakes", front > 0 && frontWoke == front);
				Check("aMonsterWithThePlayerBehindSleeps", behind > 0 && behindWoke == 0);
				for (int i = 0; i < dvW.Size(); i++) if (dvW[i].monster && dvW[i].a && dvW[i].a.health > 0) dvW[i].a.DamageMobj(null, null, dvW[i].a.health + 100, 'None');
				mo.player.cheats |= CF_NOTARGET;
				Console.Printf("AJARTEST info MODE 9 done at t=%d", t);
				DvNext(t);
			}
			break;
		}
	}

	// MODE 10: BLUE in 101: under labelling's gantry, to the empty 104
	void DvBlue(Actor mo, int t)
	{
		AjarHopper h = Hopper();
		if (dvStep != 1) return;
		if (h.storesDoneAt && DvResting(t, 70) || DvIn(t) > 2500)
		{
			DvReport("BLUE");
			DvStoresChecks();
			bool under = true, at = true;
			for (int i = 0; i < dvW.Size(); i++)
			{
				let w = dvW[i];
				if (!w.n) continue;
				if (!(w.a && InLabel(w.a) && w.a.pos.x > 1152)) under = false;
				if (!(w.a && w.a.pos.x > 1300 && w.a.pos.x < 1600 && abs(w.a.pos.y - 768) < 32)) at = false;
			}
			Check("blueAllRideUnderTheGantry", under);
			Check("blueAllStandAtTheEmpty104", at);
			Check("blueMonstersAsleep", DvAll(true, true, false, 0));
			DvCheckersChecks("blue");
			Console.Printf("AJARTEST info MODE 10 done at t=%d", t);
			DvNext(t);
		}
	}
}
