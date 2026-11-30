// MAP25's theatre THEN, YELLOW and the machine hall's key (tools/map_opendoor_theatre.py; PLAN.md "MAP25, second
// version, part A: YELLOW's trip to the theatre (2026-11-30)", "MAP25: the porter's door and the stage" and, what stands
// now, "MAP25: the theatre without notices (2026-11-30)"). The theatre is a part of MAP03 at MAP03's coordinates +
// (DX, 0), reached THEN from the porter's lodge by the porter's door: a turnstile (a squeeze: empty hands only), the
// goods lobby, and in it the Institute's test portal A, one way, down into the theatre's lighting booth.
// No notice explains anything. THEN the machine hall's doors are locked (ledger25.zs AjarLedgerSay); their key lies on
// the theatre's stage. The booth is shut (its door does not open THEN), YELLOW leans in it beside its frame 145, the
// theatre's only frame: the only way out is YELLOW hung there and walked through to the gods; from the gods down to
// the stalls, the stage and the key, and home by the office room's portal B, one way, to the goods lobby.
//   AjarHallKey (20237): the machine hall's key, a room key of its own (on the HUD as the room keys are)
//   AjarTheatre (20236): args[0] 0, the watcher: says what the turnstile does with a door in hand (StileTick), and
//     says once that YELLOW hangs in the booth; 1, the bolt's voice: the booth's door from the gods (Thing_Activate
//     from its line there), "Bolted on the far side."; 2, the lock's: the same door from inside, "Locked."
//   AjarTheatreTrip: MAP25 MODE=9 (tools/smoke_MAP25_9.cfg), the trip by script, each stage checked (Run); its
//     part from THEN's lodge to home again (Trip) is MODE=1's step 5b too (map25.zs WayThrough)

class AjarHallKey : AjarKey      // the machine hall's key: lock plate on its doors THEN (ledger25.zs AjarLedgerSay 2)
{
	Default
	{
		Inventory.PickupMessage "The machine hall's key.";
		Inventory.Icon "AJKIH";
		Scale 1.5;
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
	const HUNG_SAID = "The YELLOW door hangs in the lighting booth.\nForty years from now somebody will wonder who hung it.";
	bool hungSaid;
	int hungAt;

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

	static bool Said() { let w = Of(0); return w && w.hungSaid; }

	// The tour (map25.zs Views) and MODE=10: YELLOW hung in the booth's frame, where it stays, and the machine hall's
	// key in the player's hands (its thing gone from the stage).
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
		// YELLOW in 145: once, a second after it is first hung there (after what hanging it says)
		if (hungSaid) return;
		if (!YellowHung()) { hungAt = 0; return; }
		if (!hungAt) { hungAt = level.maptime; return; }
		if (level.maptime - hungAt < 35) return;
		hungSaid = true;
		h.Say(HUNG_SAID);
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

// MAP25 MODE=9: the trip. At the start nothing extra on the HUD, YELLOW leaning in the booth, one frame in the
// theatre (the booth's), nothing nailed up, no picture of a door, no notice anywhere; NOW the lodge's wall where the
// porter's door is THEN shut. THEN by the clocked door in 101; the machine hall's doors refuse without the key; the
// turnstile refuses the clocked door carried THEN (hung back in 121). Then Trip(first): the turnstile with empty
// hands, portal A down into the booth, no way back up to it, the booth's door "Locked.", YELLOW taken and hung in
// 145, the line; out through it into the gods, the booth's door bolted from there; the key seen from the gods, lit;
// the gods' drop, the steps over the pit, the stage, the key; back down, the foyer, the office's door, portal B into
// the goods lobby, no way back up to it, the turnstile, home. Then the machine hall's doors open with the key, and
// stay open. A second trip: portal A again, YELLOW taken down (no way out with it: the door locked, the sill too
// high), hung again, out through it.
class AjarTheatreTrip play
{
	const DX = 10240;           // AjarTheatre.DX
	const OFF = 6144;           // OpenDoorTest.OFF
	const LOCKED = "Locked. The plate shows the machine hall's key.";
	const KEY_X = 1424; const KEY_Y = 320;      // map_opendoor_theatre.HALL_KEY_AT

	static double X(double x) { return x + DX; }
	static bool Inside(Actor mo, double x1, double y1, double x2, double y2)
	{
		return mo.pos.x > X(x1) && mo.pos.x < X(x2) && mo.pos.y > y1 && mo.pos.y < y2;
	}
	static bool HasKey(Actor mo) { return mo.FindInventory("AjarHallKey") != null; }
	static bool InLobby(OpenDoorTest t, Actor mo)
	{
		return t.InThen(mo) && mo.pos.x > OFF - 64 && mo.pos.x < OFF + 144 && mo.pos.y > -7312 && mo.pos.y < -7104 && mo.pos.z < 8;
	}
	static double LeafTop(OpenDoorTest t) { return t.CZ(X(-456), 448); }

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
						if (n.IndexOf(names[k]) == 0) return String.Format("line %d (%.0f,%.0f) %s", i, l.v1.p.x, l.v1.p.y, n);
				}
			}
		}
		return "";
	}
	// the key on the stage seen from (x, y) in the gods: a line of sight from the eye to it, unbroken
	static string KeySeen(Actor mo, OpenDoorTest t, double x, double y)
	{
		t.Pose(mo, X(x), y, 0);
		double ez = mo.pos.z + 41;
		Vector3 to = (X(KEY_X), KEY_Y, t.FZ(X(KEY_X), KEY_Y) + 10);
		Vector2 d = to.xy - mo.pos.xy;
		FLineTraceData data;
		bool hit = mo.LineTrace(VectorAngle(d.x, d.y), d.Length(), -atan2(to.z - ez, d.Length()), TRF_THRUACTORS, 41, 0, 0, data);
		if (hit && data.Distance < d.Length() - 24) return String.Format(" from (%.0f,%.0f): hit at (%.0f,%.0f,%.0f)", x, y, data.HitLocation.x - DX, data.HitLocation.y, data.HitLocation.z);
		return "";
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
			t.Check("thKeyLit", t.Light(X(KEY_X), KEY_Y) >= 240 && t.Light(X(1300), 600) <= 140 && t.Light(X(1700), 800) <= 140,
				String.Format("the key's pool %d, the stage %d %d", t.Light(X(KEY_X), KEY_Y), t.Light(X(1300), 600), t.Light(X(1700), 800)));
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
		Trip(t, mo, true);
		// home with the key: the machine hall's doors THEN open, and stay open
		if (t.At()) { t.Keys(); t.Pose(mo, OFF + 380, OpenDoorTest.DOOR_Y, 0); t.PressUse(mo); }
		if (t.End(60)) t.Check("thDoorsOpenWithTheKey", t.GateOpen() && t.Said() != LOCKED && HasKey(mo), t.Said() .. String.Format("; the doors THEN %.0f", t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		if (t.End(250)) t.Check("thDoorsStayOpen", t.GateOpen(), String.Format("the doors THEN %.0f", t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		// a second trip: portal A again; YELLOW taken down: no way out with it; hung again, out through it
		if (t.At()) { t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80)) { t.Keys(); t.Into(mo, OFF + 100, -7200, 0); }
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

	// THEN's lodge to home again (begins with a wait of 30). `again` (MODE=9): no way back up to portal A, the booth's
	// door from inside and from the gods, the key seen from the gods, no way back up to portal B.
	static void Trip(OpenDoorTest t, Actor mo, bool again)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		// the porter's door: the turnstile with empty hands, the goods lobby, portal A down into the booth
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80))
		{
			t.Keys();
			t.Check("thThroughTheTurnstile", InLobby(t, mo) && !t.h.carried && !HasKey(mo), t.Where(mo));
			t.Into(mo, OFF + 100, -7200, 0);
		}
		if (t.End(60)) { t.Keys(); t.Check("thDownIntoTheBooth", AjarTheatre.InBooth(mo) && mo.pos.z == 224 && AjarTheatre.Leaning(), t.Where(mo)); }
		if (again)
		{
			// the sill: no way back up to portal A
			if (t.At()) { t.Pose(mo, X(-576), 520, 90); t.WalkTo(X(-576), 700); }
			if (t.End(50)) { t.Keys(); t.Check("thNoWayBackUp", AjarTheatre.InBooth(mo) && mo.pos.y > 520 && mo.pos.z == 224, t.Where(mo)); }
			// the booth's door from inside: locked
			if (t.At()) { t.Pose(mo, X(-490), 448, 0); t.PressUse(mo); }
			if (t.End(10)) t.Check("thBoothDoorLocked", t.Said() == "Locked." && LeafTop(t) <= 224 && AjarTheatre.InBooth(mo), t.Said());
		}
		// YELLOW taken, into 145: the line
		if (t.At()) y.Used(mo);
		if (t.End(3)) { t.Check("thCarryingYellow", t.h.carried == y && !AjarTheatre.Leaning(), t.Said()); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
		if (t.At()) t.Check("thYellowHung", y.frame == booth && AjarTheatre.YellowHung() && !t.h.carried, t.Said());
		if (t.End(80)) t.Check("thHungLine", AjarTheatre.Said() && t.Said() == AjarTheatre.HUNG_SAID, t.Said());
		// through YELLOW into the gods
		if (t.At()) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutIntoTheGods", AjarTheatre.InGods(mo) && !t.h.carried, t.Where(mo)); }
		if (again)
		{
			if (t.At()) { t.Pose(mo, X(-424), 448, 180); t.PressUse(mo); }
			if (t.End(10)) t.Check("thBoltedFromTheGods", t.Said() == "Bolted on the far side." && LeafTop(t) <= 224, t.Said());
			if (t.At())
			{
				string s = KeySeen(mo, t, -100, 448) .. KeySeen(mo, t, -200, 300) .. KeySeen(mo, t, -50, 600);
				t.Check("thKeySeenFromTheGods", s == "", s);
			}
		}
		// the gods' drop to the stalls; the steps over the pit, the stage, the key
		if (t.At()) { t.Keys(); t.Pose(mo, X(-120), 448, 0); t.WalkTo(X(200), 448); }
		if (t.End(80)) { t.Keys(); t.Check("thDropToTheStalls", Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, t.Where(mo)); t.WalkTo(X(1000), 448); }
		if (t.End(200)) t.WalkTo(X(1240), 448);
		if (t.End(60)) { t.Check("thUpTheStepsOntoTheStage", Inside(mo, 1152, 0, 1792, 640) && mo.pos.z == 64 && !HasKey(mo), t.Where(mo)); t.WalkTo(X(KEY_X), KEY_Y); }
		if (t.End(80))
		{
			t.Keys();
			t.Check("thHallKeyTaken", HasKey(mo) && AjarStatusBar.KeyIcons(mo) == "AJKIH " && AjarTheatre.YellowHung(), t.Where(mo) .. " " .. AjarStatusBar.KeyIcons(mo));
			t.WalkTo(X(1240), 448);
		}
		// back down the steps, the stalls, the foyer, the office's door, portal B, the goods lobby, the turnstile, home
		if (t.End(80)) t.WalkTo(X(1000), 448);
		if (t.End(60)) t.WalkTo(X(240), 448);
		if (t.End(200)) t.WalkTo(X(128), 860);
		if (t.End(140)) t.WalkTo(X(128), 1200);
		if (t.End(100)) t.WalkTo(X(-256), 1600);
		if (t.End(160)) t.WalkTo(X(-256), 1820);
		if (t.End(60))
		{
			t.Keys();
			t.Check("thIntoTheOfficeRoom", Inside(mo, -384, 1696, -128, 1968) && AjarTheatre.YellowHung(), t.Where(mo));
			t.Into(mo, X(-256), 1930, 90);
		}
		if (t.End(60)) { t.Keys(); t.Check("thPortalBToTheLobby", InLobby(t, mo), t.Where(mo)); }
		if (again)
		{
			if (t.At()) { t.Pose(mo, OFF + 80, -7150, 90); t.WalkTo(OFF + 80, -7000); }
			if (t.End(50)) { t.Keys(); t.Check("thNoWayBackToTheTheatre", InLobby(t, mo), t.Where(mo)); }
		}
		if (t.At()) { t.Keys(); t.Pose(mo, OFF + 20, -7200, 180); t.WalkTo(OFF - 260, -7200); }
		if (t.End(100))
		{
			t.Keys();
			t.Check("thHomeByThePortersDoor", t.InThen(mo) && mo.pos.x > OFF - 544 && mo.pos.x < OFF - 160 && mo.pos.y > -7248 && mo.pos.y < -6864
				&& HasKey(mo) && AjarTheatre.YellowHung(), t.Where(mo));
		}
	}
}
