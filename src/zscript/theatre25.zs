// MAP25's theatre THEN, YELLOW and the machine hall's key (tools/map_opendoor_theatre.py; PLAN.md "MAP25, second
// version, part A: YELLOW's trip to the theatre (2026-11-30)", "MAP25: the theatre without notices" and, what stands
// now, "MAP25: the field trials room and the crew's job (2026-11-30)"). The theatre is a part of MAP03 at MAP03's
// coordinates + (DX, 0), reached THEN from the porter's lodge by the porter's door: a turnstile (a squeeze: empty hands
// only), the Institute's field trials room, and in its row of test doorways the theatre's, portal A, the only one
// switched on, one way, down into the theatre's lighting booth. No notice explains anything. THEN the machine hall's
// doors are locked (ledger25.zs AjarLedgerSay); their key is signed out from the porter's key board (its empty hook
// carries a card with the masks) and lies on the fitting crew's toolbox in the booth. The booth is shut (its door does
// not open THEN), YELLOW leans in it beside its new frame 145, the theatre's only frame: the only way out is YELLOW
// hung there and walked through to the gods; from the gods down to the stalls, and home by the office room's portal
// B, one way, to the trials room.
//   AjarHallKey (20237): the machine hall's key, a room key of its own (on the HUD as the room keys are); no gravity:
//     it lies on the toolbox's lid (its thing's height)
//   AjarTheatre (20236): args[0] 0, the watcher: says what the turnstile does with a door in hand (StileTick); 1, the
//     bolt's voice: the booth's door from the gods (Thing_Activate from its line there), "Bolted on the far side.";
//     2, the lock's: the same door from inside, "Locked." Nothing is said when YELLOW is hung.
//   AjarTrialsProp (20238), AjarTrialsLeaf (20239, a wall sprite), AjarTrialsLamp (20240, lit): the trials room's and
//     the booth's things, scenery only (sprite AJQT, args[0] its frame: map_opendoor_theatre.PROPS)
//   AjarTheatreTrip: MAP25 MODE=9 (tools/smoke_MAP25_9.cfg), the trip by script, each stage checked (Run); its
//     part from THEN's lodge to home again (Trip) is MODE=1's step 5b too (map25.zs WayThrough)

class AjarHallKey : AjarKey      // the machine hall's key: lock plate on its doors THEN (ledger25.zs AjarLedgerSay 2)
{
	Default
	{
		Inventory.PickupMessage "The machine hall's key.";
		Inventory.Icon "AJKIH";
		Scale 1.5;
		+NOGRAVITY
	}
	States { Spawn: AJKH A -1 Bright; Stop; }
}

class AjarTheatre : Actor
{
	const BOOTH = 145;          // the booth's frame (map_opendoor_theatre.FRAMES)
	const YELLOW_C = 4;        // YELLOW's colour
	const DX = 10240;           // the theatre: MAP03 + (DX, 0)
	const OFF = 6144;           // THEN is NOW + (OFF, 0)
	// the turnstile (NOW's coordinates; THEN + OFF): its line, its gap
	const STILE_X = -80; const GAP_Y0 = -7224; const GAP_Y1 = -7176;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +DONTSPLASH
		Radius 1;
		Height 1;
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	static AjarHandler Handler() { return AjarHandler(EventHandler.Find("AjarHandler")); }

	static AjarDoor Yellow()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.args[1] == YELLOW_C && !d.IsOld()) return d;
		return null;
	}

	static AjarTheatre Of(int kind)
	{
		let it = ThinkerIterator.Create("AjarTheatre");
		AjarTheatre a;
		while (a = AjarTheatre(it.Next())) if (a.args[0] == kind) return a;
		return null;
	}

	// YELLOW hangs in the lighting booth's frame.
	static bool YellowHung()
	{
		let h = Handler();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		return f && f.door && !f.door.IsOld() && f.door.Colour() == YELLOW_C;
	}

	// YELLOW leans where it was put, in the booth (not taken yet).
	static bool Leaning() { AjarDoor y = Yellow(); return y && !y.frame && !y.carried; }

	// The machine hall's key where it lies (on the toolbox in the booth), or null once taken.
	static Inventory HallKeyThing()
	{
		let it = ThinkerIterator.Create("AjarHallKey");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.owner) return k;
		return null;
	}

	// The tour (map25.zs Views) and MODE=10: YELLOW hung in the booth's frame, where it stays, and the machine hall's
	// key in the player's hands (its thing gone from the toolbox).
	static void TourHang()
	{
		let h = Handler();
		AjarDoor y = Yellow();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		if (h && y && f && !f.door && !y.frame && !y.carried) h.Hang(y, f);
		PlayerPawn mo = players[consoleplayer].mo;
		if (mo && !mo.FindInventory("AjarHallKey"))
		{
			let it = ThinkerIterator.Create("AjarHallKey");
			Inventory k;
			while (k = Inventory(it.Next())) if (!k.owner) k.Destroy();
			mo.GiveInventory("AjarHallKey", 1);
		}
	}

	// The turnstile at the Institute's end (the squeeze stops a carried door there; its own words, ajar.zs Squeeze,
	// need the engine's BlockingLine, which a player walking straight in does not leave, so the watcher says it here).
	int stileSaid;
	void StileTick(AjarHandler h, PlayerPawn mo)
	{
		if (!h.carried || level.maptime - stileSaid < 105 && stileSaid) return;
		double x = mo.pos.x - (OFF + STILE_X);
		if (abs(x) > mo.radius + 8 || mo.pos.y < GAP_Y0 - 8 || mo.pos.y > GAP_Y1 + 8) return;
		stileSaid = level.maptime;
		h.Say("No doors through the turnstile.\nThe " .. h.carried.Label() .. " door would have to stay behind.");
	}

	static bool InGods(Actor mo) { return mo.pos.x > DX - 448 && mo.pos.x < DX && mo.pos.y > 128 && mo.pos.y < 768 && mo.pos.z < 300 && mo.pos.z > 200; }
	static bool InBooth(Actor mo) { return mo.pos.x > DX - 720 && mo.pos.x < DX - 464 && mo.pos.y > 320 && mo.pos.y < 576 && mo.pos.z < 300 && mo.pos.z > 200; }

	void Watch()
	{
		let h = Handler();
		PlayerPawn mo = players[consoleplayer].mo;
		if (!h || !mo) return;
		StileTick(h, mo);
	}

	override void Tick()
	{
		Super.Tick();
		if (args[0] == 0) Watch();
	}

	override void Activate(Actor activator)
	{
		let h = Handler();
		if (!h || args[0] < 1) return;
		h.Say(args[0] == 1 ? "Bolted on the far side." : "Locked.");
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}

// The trials room's and the booth's things (map_opendoor_theatre.py PROPS): scenery only, not solid, not shot, no
// special; args[0] the frame of AJQT (tools/gfx_theatre25.py draws them).
class AjarTrialsProp : Actor
{
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+NOGRAVITY
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
	}
	States { Spawn: AJQT A -1; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 25);
	}
}

class AjarTrialsLeaf : AjarTrialsProp      // a door leaf waiting on the rack: the leaf's picture, flat to its angle
{
	Default { +WALLSPRITE }
}

class AjarTrialsLamp : AjarTrialsProp      // the model's lamp at the theatre: lit (args[0] 8, its own frame I)
{
	States { Spawn: AJQT I -1 Bright; Stop; }
}

// MAP25 MODE=9: the trip. At the start nothing extra on the HUD, YELLOW leaning in the booth, one frame in the
// theatre (the booth's), nothing nailed up, no picture of a door, no notice anywhere; the machine hall's key on the
// crew's toolbox in the booth, none on the stage; the trials room: its row of six test doorways, portal A lit, the
// others dark, four leaves on the rack and none of them a door (no AjarDoor in the room), the model's one lit lamp;
// NOW the lodge's wall where the porter's door is THEN shut. THEN by the clocked door in 101; the machine hall's doors
// refuse without the key; the turnstile refuses the clocked door carried THEN (hung back in 121); the porter's key
// board: USE on it does nothing. Then Trip(first): the turnstile with empty hands; in the trials room the dark
// doorways do not let the player through, nor the rack's rail, nor the model's table; portal A down into the booth, no
// way back up to it, the booth's door "Locked.", the key taken from the toolbox, YELLOW taken and hung in 145, nothing
// said; out through it into the gods, the booth's door bolted from there; the gods' drop, the stalls, the foyer, the
// office's door, portal B into the trials room: set down on the room's floor before the arrivals gate's pane, facing
// the room; portal B one way (the office's end a portal onto the gate's mouth, the mouth none of its own), the pane
// stops the player walking into it, USE on it says and does nothing; across the room, the turnstile, home (the stage
// not visited). Then the machine hall's doors open with the key, and stay open. A second trip: portal A again, YELLOW
// taken down (no way out with it: the door locked, the sill too high), hung again, out through it.
class AjarTheatreTrip play
{
	const DX = 10240;           // AjarTheatre.DX
	const OFF = 6144;           // OpenDoorTest.OFF
	const LOCKED = "Locked. The plate shows the machine hall's key.";
	const KEY_X = -520; const KEY_Y = 404; const KEY_Z = 12;     // map_opendoor_theatre.HALL_KEY_AT, HALL_KEY_Z
	// the trials room (NOW's coordinates: THEN + OFF), map_opendoor_theatre.TRIALS; its row of doorways at ROW_Y, the
	// k-th centred at 64 + 128 k (the theatre's, portal A, k = 2); portal B's end in the east wall
	const TX0 = -80; const TY0 = -7648; const TX1 = 848; const TY1 = -7008;
	const ROW_Y = -7008;
	const RACK_Y = -7584; const TABLE_Y1 = -7232;
	// the arrivals gate (map_opendoor_theatre.GATE, GATE_DEEP, GATE_ID): its mouth on the east wall, the pane behind it
	const GATE_Y0 = -7360; const GATE_Y1 = -7296; const GATE_DEEP = 24; const GATE_ID = 152; const OFFICE_B = 252;

	static double X(double x) { return x + DX; }
	static bool Inside(Actor mo, double x1, double y1, double x2, double y2)
	{
		return mo.pos.x > X(x1) && mo.pos.x < X(x2) && mo.pos.y > y1 && mo.pos.y < y2;
	}
	static bool HasKey(Actor mo) { return mo.FindInventory("AjarHallKey") != null; }
	static bool InTrials(OpenDoorTest t, Actor mo)
	{
		return t.InThen(mo) && mo.pos.x > OFF + TX0 && mo.pos.x < OFF + TX1 && mo.pos.y > TY0 && mo.pos.y < TY1 && mo.pos.z < 1;
	}
	static double LeafTop(OpenDoorTest t) { return t.CZ(X(-456), 448); }
	static double RowX(int k) { return OFF + 64 + 128 * k; }

	// how many of the level's frames stand in the theatre
	static int TheatreFrames()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarFrame");
		Actor f;
		while (f = Actor(it.Next())) if (f.pos.x > DX - 1500) n++;
		return n;
	}
	// a line wearing a texture whose name begins with one of `names` (the theatre's lines alone with `theatre`)
	static string LineWith(Array<String> names, bool theatre)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (theatre && l.v1.p.x < DX - 1500) continue;
			for (int s = 0; s < 2; s++)
			{
				Side sd = l.sidedef[s];
				if (!sd) continue;
				for (int part = 0; part < 3; part++)
				{
					string n = TexMan.GetName(sd.GetTexture(part));
					for (int k = 0; k < names.Size(); k++)
						if (n.IndexOf(names[k]) == 0) return String.Format("line %d (%.0f,%.0f) %s special %d", i, l.v1.p.x, l.v1.p.y, n, l.special);
				}
			}
		}
		return "";
	}
	// what stands in the trials room: n things of `cls` (THEN)
	static int InRoom(OpenDoorTest t, class<Actor> cls)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next()))
			if (a.pos.x > OFF + TX0 && a.pos.x < OFF + TX1 + 64 && a.pos.y > TY0 && a.pos.y < TY1 + 64) n++;
		return n;
	}
	// the rack's leaves' frames, a bit each (J..M: 9..12)
	static int Leaves()
	{
		int s = 0;
		let it = ThinkerIterator.Create("AjarTrialsLeaf");
		Actor a;
		while (a = Actor(it.Next())) s |= 1 << a.frame;
		return s;
	}
	// doors in the trials room that a player could take (not the two doorways' fixed leaves: args[3] 1)
	static int LooseDoors(OpenDoorTest t)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
			if (d.args[3] != 1 && d.pos.x > OFF + TX0 && d.pos.x < OFF + TX1 + 64 && d.pos.y > TY0 && d.pos.y < TY1 + 64) n++;
		return n;
	}

	static void Run(OpenDoorTest t, Actor mo)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		if (t.At())
		{
			t.Check("thTheatreThen", t.th.when.InThen((X(0), 1300)) && t.FZ(X(-500), 1500) == 0 && t.FZ(X(-600), 448) == 224
				&& t.FZ(X(-224), 448) == 224 && t.FZ(X(1500), 320) == 64 && t.FZ(X(1300), 768) == 64 && t.FZ(X(-256), 1880) == 0
				&& t.CZ(X(-600), 448) == 400,
				String.Format("foyer %.0f booth %.0f..%.0f gods %.0f stage %.0f trap %.0f office %.0f", t.FZ(X(-500), 1500), t.FZ(X(-600), 448),
				t.CZ(X(-600), 448), t.FZ(X(-224), 448), t.FZ(X(1500), 320), t.FZ(X(1300), 768), t.FZ(X(-256), 1880)));
			t.Check("thNothingOnTheHud", AjarStatusBar.KeyIcons(mo) == "" && !HasKey(mo), AjarStatusBar.KeyIcons(mo));
			t.Check("thYellowInTheBooth", y && AjarTheatre.Leaning() && booth && !booth.door && AjarTheatre.InBooth(y),
				y ? String.Format("YELLOW at (%.0f,%.0f)", y.pos.x - DX, y.pos.y) : "no YELLOW");
			t.Check("thOneFrame", booth && !t.F(141) && !t.F(144) && TheatreFrames() == 1, String.Format("frames in the theatre %d", TheatreFrames()));
			t.Check("thBoothDoorShut", LeafTop(t) <= 224, String.Format("leaf %.0f", LeafTop(t)));
			Array<String> old;
			old.Push("AJNB"); old.Push("AJ3P"); old.Push("AJPA"); old.Push("AJPB");
			string s = LineWith(old, true);
			t.Check("thNothingNailedNoPictures", s == "", s);
			Array<String> gone;
			gone.Push("AJ6TB"); gone.Push("AJ6TP"); gone.Push("AJ6TY"); gone.Push("AJ6TF"); gone.Push("AJ6TW"); gone.Push("AJ6TK");
			gone.Push("AJ6TM"); gone.Push("AJ6TL"); gone.Push("AJ6TU"); gone.Push("AJ6TD"); gone.Push("AJ6TA"); gone.Push("AJ6TC");
			gone.Push("AJ6TV");
			s = LineWith(gone, false);
			t.Check("thNoNoticesNoSigns", s == "", s);
			// the key: on the crew's toolbox in the booth, none on the stage; the stage's ghost light its own pool
			Inventory k = AjarTheatre.HallKeyThing();
			t.Check("thKeyOnTheToolbox", k && AjarTheatre.InBooth(k) && abs(k.pos.x - X(KEY_X)) < 1 && abs(k.pos.y - KEY_Y) < 1
				&& abs(k.pos.z - (224 + KEY_Z)) < 1,
				k ? String.Format("the key at (%.0f,%.0f,%.0f)", k.pos.x - DX, k.pos.y, k.pos.z) : "no key");
			t.Check("thNoKeyOnTheStage", t.Light(X(1472), 320) >= 180 && t.Light(X(1300), 600) <= 140,
				String.Format("the ghost light's pool %d, the stage %d", t.Light(X(1472), 320), t.Light(X(1300), 600)));
			// the trials room: portal A lit, the others dark; the rack's four leaves are no doors; the model's one lit lamp
			t.Check("thTrialsRoom", t.Light(RowX(2), ROW_Y + 8) >= 232 && t.Light(RowX(1), ROW_Y + 8) <= 120 && t.Light(RowX(0), ROW_Y + 8) <= 120
				&& LooseDoors(t) == 0 && InRoom(t, "AjarTrialsLeaf") == 4 && Leaves() == 0x1E00 && InRoom(t, "AjarTrialsLamp") == 1
				&& t.CZ(RowX(0), ROW_Y + 8) == 96,
				String.Format("lights A %d dark %d %d; loose doors %d, leaves %d (frames %x), lit lamps %d", t.Light(RowX(2), ROW_Y + 8),
				t.Light(RowX(1), ROW_Y + 8), t.Light(RowX(0), ROW_Y + 8), LooseDoors(t), InRoom(t, "AjarTrialsLeaf"), Leaves(),
				InRoom(t, "AjarTrialsLamp")));
			Array<String> board;
			board.Push("AJ6QK");
			s = LineWith(board, false);
			t.Check("thKeyBoardThen", s.IndexOf("-7248") > 0 && s.IndexOf("special 0") > 0, s);
			t.Pose(mo, -260, -7200, 0);                       // NOW: the lodge's east wall where the door is THEN
			t.WalkTo(-40, -7200);
		}
		if (t.End(60))
		{
			t.Keys();
			t.Check("thLodgeDoorShutNow", !t.InThen(mo) && mo.pos.x < -160 && mo.pos.x > -200, t.Where(mo));
			t.clocked.Used(mo);                               // THEN by the clocked door, as MODE=1
			t.Pose(mo, -1552, -7408, 270);
			t.PressUse(mo);
		}
		if (t.At()) { t.Check("thClockedIn101", t.clocked.frame == t.F(101), t.Said()); t.ToThen(mo); }
		// the machine hall's doors THEN: locked, the key not had
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF + 380, OpenDoorTest.DOOR_Y, 0); t.PressUse(mo); }
		if (t.End(10)) t.Check("thDoorsThenLocked", t.Said() == LOCKED && !t.GateOpen() && AjarLedger.Owed() == 1, t.Said());
		// the turnstile refuses a carried door: the clocked door down THEN from 121, in the lodge, into the gap; back
		if (t.At()) { t.Keys(); t.Pose(mo, OFF - 1552, -7408, 270); t.PressUse(mo); }
		if (t.End(5)) { t.Check("thClockedCarriedThen", t.h.carried == t.clocked && t.InThen(mo), t.Said()); t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(70))
		{
			t.Keys();
			t.Check("thNoDoorThroughTheTurnstile", t.InThen(mo) && mo.pos.x < OFF - 80 && mo.pos.x > OFF - 160 && t.h.carried == t.clocked
				&& t.Said().IndexOf("No doors through the turnstile") >= 0, t.Where(mo) .. " " .. t.Said());
			t.Pose(mo, OFF - 1552, -7408, 270);
			t.PressUse(mo);
		}
		if (t.At()) t.Check("thClockedBackIn121", !t.h.carried && t.clocked.frame && t.shadow.frame, t.Said());
		// the porter's key board THEN: USE does nothing
		if (t.At()) { t.Pose(mo, OFF - 288, -7208, 270); t.h.said = ""; t.PressUse(mo); }
		if (t.End(10)) t.Check("thKeyBoardUseNothing", t.Said() == "" && !t.h.carried && !HasKey(mo) && t.InThen(mo), t.Said() .. " " .. t.Where(mo));
		Trip(t, mo, true);
		// home with the key: the machine hall's doors THEN open, and stay open
		if (t.At()) { t.Keys(); t.Pose(mo, OFF + 380, OpenDoorTest.DOOR_Y, 0); t.PressUse(mo); }
		if (t.End(60)) t.Check("thDoorsOpenWithTheKey", t.GateOpen() && t.Said() != LOCKED && HasKey(mo), t.Said() .. String.Format("; the doors THEN %.0f", t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		if (t.End(250)) t.Check("thDoorsStayOpen", t.GateOpen(), String.Format("the doors THEN %.0f", t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		// a second trip: portal A again; YELLOW taken down: no way out with it; hung again, out through it
		if (t.At()) { t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80)) { t.Keys(); t.Into(mo, RowX(2), ROW_Y - 52, 90); }
		if (t.End(60)) { t.Keys(); t.Check("thBoothAgain", AjarTheatre.InBooth(mo) && AjarTheatre.YellowHung(), t.Where(mo)); y.Used(mo); }
		if (t.End(5))
		{
			t.Check("thTakenDownAgain", t.h.carried == y && !AjarTheatre.YellowHung(), t.Said());
			t.Pose(mo, X(-490), 448, 0);
			t.PressUse(mo);
		}
		if (t.End(10)) { t.Check("thDoorLockedWithYellow", t.Said() == "Locked." && LeafTop(t) <= 224 && t.h.carried == y, t.Said()); t.Pose(mo, X(-576), 520, 90); t.WalkTo(X(-576), 700); }
		if (t.End(50)) { t.Keys(); t.Check("thNoWayOutWithYellow", AjarTheatre.InBooth(mo) && t.h.carried == y, t.Where(mo)); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
		if (t.At()) t.Check("thHungAgain", y.frame == booth && !t.h.carried, t.Said());
		if (t.End(5)) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutAgain", AjarTheatre.InGods(mo) && !t.h.carried && AjarTheatre.YellowHung(), t.Where(mo)); t.Done(); }
	}

	// THEN's lodge to home again (begins with a wait of 30). `again` (MODE=9): in the trials room the dark doorways,
	// the rack and the table stop the player; no way back up to portal A, the booth's door from inside and from the
	// gods; portal B one way, the arrivals gate's pane not walked into, USE on it nothing.
	static void Trip(OpenDoorTest t, Actor mo, bool again)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		// the porter's door: the turnstile with empty hands, the trials room
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80)) { t.Keys(); t.Check("thThroughTheTurnstile", InTrials(t, mo) && !t.h.carried && !HasKey(mo), t.Where(mo)); }
		if (again)
		{
			// each dark doorway of the row: walked into, it lets nobody through (the theatre's is k = 2)
			for (int k = 0; k < 6; k++)
			{
				if (k == 2) continue;
				if (t.At()) t.Into(mo, RowX(k), ROW_Y - 60, 90);
				if (t.End(40)) { t.Keys(); t.Check(String.Format("thDarkDoorway%d", k), InTrials(t, mo) && mo.pos.y < ROW_Y - 8 && mo.pos.y > ROW_Y - 40, t.Where(mo)); }
			}
			// the rack: its rail stops the player, USE there takes nothing
			if (t.At()) t.Into(mo, OFF + 352, RACK_Y + 90, 270);
			if (t.End(50)) { t.Keys(); t.PressUse(mo); }
			if (t.At()) t.Check("thRackNotTaken", InTrials(t, mo) && mo.pos.y > RACK_Y && mo.pos.y < RACK_Y + 40 && !t.h.carried && InRoom(t, "AjarTrialsLeaf") == 4, t.Where(mo));
			// the model's table: not stood on
			if (t.At()) t.Into(mo, OFF + 384, TABLE_Y1 + 40, 270);
			if (t.End(40)) { t.Keys(); t.Check("thTableNotStoodOn", InTrials(t, mo) && mo.pos.y > TABLE_Y1 && mo.pos.z == 0, t.Where(mo)); }
		}
		// portal A, the row's theatre doorway: down into the booth
		if (t.At()) t.Into(mo, RowX(2), ROW_Y - 52, 90);
		if (t.End(60)) { t.Keys(); t.Check("thDownIntoTheBooth", AjarTheatre.InBooth(mo) && mo.pos.z == 224 && AjarTheatre.Leaning() && !HasKey(mo), t.Where(mo)); }
		if (again)
		{
			// the sill: no way back up to portal A
			if (t.At()) { t.Pose(mo, X(-576), 520, 90); t.WalkTo(X(-576), 700); }
			if (t.End(50)) { t.Keys(); t.Check("thNoWayBackUp", AjarTheatre.InBooth(mo) && mo.pos.y > 520 && mo.pos.z == 224, t.Where(mo)); }
			// the booth's door from inside: locked
			if (t.At()) { t.Pose(mo, X(-490), 448, 0); t.PressUse(mo); }
			if (t.End(10)) t.Check("thBoothDoorLocked", t.Said() == "Locked." && LeafTop(t) <= 224 && AjarTheatre.InBooth(mo), t.Said());
		}
		// the key from the crew's toolbox
		if (t.At()) { t.Pose(mo, X(-576), 520, 270); t.WalkTo(X(KEY_X), KEY_Y + 10); }
		if (t.End(60))
		{
			t.Keys();
			t.Check("thHallKeyTaken", HasKey(mo) && AjarStatusBar.KeyIcons(mo) == "AJKIH " && AjarTheatre.InBooth(mo) && !AjarTheatre.HallKeyThing()
				&& AjarTheatre.Leaning(), t.Where(mo) .. " " .. AjarStatusBar.KeyIcons(mo));
			t.h.said = "";
		}
		// YELLOW taken, into 145: nothing is said
		if (t.At()) y.Used(mo);
		if (t.End(3)) { t.Check("thCarryingYellow", t.h.carried == y && !AjarTheatre.Leaning(), t.Said()); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
		if (t.At()) t.Check("thYellowHung", y.frame == booth && AjarTheatre.YellowHung() && !t.h.carried, t.Said());
		if (t.End(80)) t.Check("thNothingSaidOnHanging", t.Said().IndexOf("lighting booth") < 0 && t.Said().IndexOf("Forty years") < 0, t.Said());
		// through YELLOW into the gods
		if (t.At()) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutIntoTheGods", AjarTheatre.InGods(mo) && !t.h.carried && HasKey(mo), t.Where(mo)); }
		if (again)
		{
			if (t.At()) { t.Pose(mo, X(-424), 448, 180); t.PressUse(mo); }
			if (t.End(10)) t.Check("thBoltedFromTheGods", t.Said() == "Bolted on the far side." && LeafTop(t) <= 224, t.Said());
		}
		// the gods' drop to the stalls; the foyer, the office's door, portal B (the stage not on the way)
		if (t.At()) { t.Keys(); t.Pose(mo, X(-120), 448, 0); t.WalkTo(X(200), 448); }
		if (t.End(80)) { t.Keys(); t.Check("thDropToTheStalls", Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, t.Where(mo)); t.WalkTo(X(240), 448); }
		if (t.End(40)) t.WalkTo(X(128), 860);
		if (t.End(140)) t.WalkTo(X(128), 1200);
		if (t.End(100)) t.WalkTo(X(-256), 1600);
		if (t.End(160)) t.WalkTo(X(-256), 1820);
		if (t.End(60))
		{
			t.Keys();
			t.Check("thIntoTheOfficeRoom", Inside(mo, -384, 1696, -128, 1968) && AjarTheatre.YellowHung(), t.Where(mo));
			t.Into(mo, X(-256), 1930, 90);
		}
		// portal B: the first tic in the trials room the player stops where he came out (the walk would carry him on)
		for (int k = 0; k < 60; k++) if (t.At() && t.fwd && InTrials(t, mo)) { t.Keys(); mo.vel = (0, 0, 0); }
		if (t.End(5))
		{
			t.Check("thPortalBToTheGate", InTrials(t, mo) && mo.pos.x > OFF + TX1 - GATE_DEEP && mo.pos.y > GATE_Y0 && mo.pos.y < GATE_Y1
				&& mo.pos.z == 0 && abs(Actor.DeltaAngle(mo.angle, 180)) < 1 && !t.fwd, t.Where(mo));
		}
		if (again)
		{
			// one way: the office's end a portal onto the gate's mouth, the mouth no portal (the pane's view shows nothing)
			Line b = t.h.FindLine(OFFICE_B);
			Line g = t.h.FindLine(GATE_ID);
			if (t.At()) t.Check("thPortalBOneWay", b && g && b.isLinePortal() && b.getPortalDestination() == g && !g.isLinePortal()
				&& !g.special && !(g.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING)),
				String.Format("252 portal %d dest %d; 152 portal %d special %d flags %x", b && b.isLinePortal(), b && b.getPortalDestination() ? b.getPortalDestination().Index() : -1,
				g && g.isLinePortal(), g ? g.special : -1, g ? g.flags : -1));
			// the pane: walked into, it stops the player in the gate's opening; USE on it says and does nothing
			if (t.At()) { t.Pose(mo, OFF + 780, -7328, 0); t.Keys(OpenDoorTest.WALKKEY); }
			if (t.End(60))
			{
				t.Keys();
				t.Check("thPaneStops", t.InThen(mo) && mo.pos.x > OFF + TX1 - 8 && mo.pos.x <= OFF + TX1 + GATE_DEEP - mo.radius + 0.5
					&& mo.pos.y > GATE_Y0 && mo.pos.y < GATE_Y1 && mo.pos.z == 0, t.Where(mo));
				t.h.said = "";
				t.PressUse(mo);
			}
			if (t.End(10)) t.Check("thPaneUseNothing", t.Said() == "" && !t.h.carried && HasKey(mo) && t.InThen(mo) && mo.pos.x < OFF + TX1 + GATE_DEEP,
				t.Said() .. " " .. t.Where(mo));
		}
		// away from the gate (look 1's rails either side of it), across the room north of the model, the turnstile, home
		if (t.At()) { t.Keys(); t.WalkTo(OFF + 700, -7328); }
		if (t.End(60)) t.WalkTo(OFF + 700, -7180);
		if (t.End(80)) t.WalkTo(OFF + 20, -7200);
		if (t.End(220)) { t.Check("thAcrossTheTrialsRoom", InTrials(t, mo) && mo.pos.x < OFF + 40, t.Where(mo)); t.WalkTo(OFF - 260, -7200); }
		if (t.End(100))
		{
			t.Keys();
			t.Check("thHomeByThePortersDoor", t.InThen(mo) && mo.pos.x > OFF - 544 && mo.pos.x < OFF - 160 && mo.pos.y > -7248 && mo.pos.y < -6864
				&& HasKey(mo) && AjarTheatre.YellowHung(), t.Where(mo));
		}
	}

	// MAP25 MODE=12: the arrivals gate's look board (tools/smoke_MAP25_12.cfg: a shot every 35 tics, two a view, the
	// later kept; run with -nomonsters, the build's look AJAR_ARRIVALS). THEN; x, y (NOW's for the trials room, THEN =
	// + OFF; the theatre's absolute), angle, pitch: 1 the gate from the turnstile across the room; 2 the gate close,
	// 200 off and to one side; 3 the room, the row and the gate in one view; 4 from the office in the theatre through
	// portal B into the trials room; 5 just arrived, the pane at one's back, into the room.
	static void GateViews(OpenDoorTest t, Actor mo)
	{
		static const double GATE_VIEWS[] = {
			6104, -7200, -8, 0,          // OFF - 40
			6796, -7268, -17, 0,         // OFF + 652
			6164, -7610, 38, 0,          // OFF + 20
			9984, 1800, 90, 0,           // DX - 256 (the office room)
			6980, -7328, 180, 0          // OFF + 836
		};
		if (t.tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (t.tic == 18) Console.MidPrint(smallfont, "");
		if (t.tic < 20 || (t.tic - 20) % 70) return;
		int i = (t.tic - 20) / 70;
		if (i * 4 >= GATE_VIEWS.Size())
		{
			if (i * 4 == GATE_VIEWS.Size()) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST gate views over: %d", i);
			return;
		}
		double vx = GATE_VIEWS[i * 4];
		double vy = GATE_VIEWS[i * 4 + 1];
		let it = ThinkerIterator.Create("AjarTourCam25");
		Actor cam = Actor(it.Next());
		if (!cam) cam = Actor.Spawn("AjarTourCam25", (vx, vy, 0));
		cam.SetOrigin((vx, vy, t.FloorAt((vx, vy)) + 41), false);
		cam.angle = GATE_VIEWS[i * 4 + 2];
		cam.pitch = GATE_VIEWS[i * 4 + 3];
		cam.ClearInterpolation();
		mo.player.camera = cam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d (%d,%d) %d", i + 1, int(vx), int(vy), int(cam.angle));
	}
}
