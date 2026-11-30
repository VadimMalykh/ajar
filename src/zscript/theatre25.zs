// MAP25's theatre THEN (tools/map_opendoor_theatre.py; PLAN.md "MAP25, second version, part A: YELLOW's trip to the
// theatre (2026-11-30)"): a part of MAP03 at MAP03's coordinates + (DX, 0), reached from the hall's front door THEN
// by line 6 (a doorway between the bus at the Institute's stop and the same bus at the theatre's, squeezes at both
// ends: empty hands only). YELLOW leans in the foyer; the debt is paid while it hangs in the booth's frame (145):
// ledger25.zs AjarLedger.TheatrePaid asks YellowHung (taken down again, the loan is owed again until it hangs there
// again; the machine hall's doors THEN shut again unless the experiment is run).
//   AjarTheatre (20236): args[0] 0, the watcher: says so the first time YELLOW hangs there, and "No doors on the bus."
//     at either of line 6's mouths with a door in hand (BusTick); 1, the bolt's voice: the
//     booth's door seen from the gods (Thing_Activate from its line there), "Bolted on the far side." while its leaf
//     (sector tag args[1]) is shut
//   AjarTheatreTrip: MAP25 MODE=9 (tools/smoke_MAP25_9.cfg), the trip by script, each stage checked (Run); its
//     part from THEN's hall to home again (Trip) is MODE=1's step 5b too (map25.zs WayThrough)

class AjarTheatre : Actor
{
	const BOOTH = 145;          // the booth's frame (map_opendoor_theatre.FRAMES)
	const YELLOW_C = 4;        // YELLOW's colour
	const DX = 10240;           // the theatre: MAP03 + (DX, 0)
	bool paid;                  // (the watcher) said
	int seenAt;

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

	// The debt is paid: YELLOW hangs in the lighting booth's frame.
	static bool YellowHung()
	{
		let h = Handler();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		return f && f.door && !f.door.IsOld() && f.door.Colour() == YELLOW_C;
	}

	static bool Said()
	{
		let it = ThinkerIterator.Create("AjarTheatre");
		AjarTheatre a;
		while (a = AjarTheatre(it.Next())) if (a.args[0] == 0) return a.paid;
		return false;
	}

	// The tour (map25.zs Views): YELLOW hung in the booth's frame, where it stays.
	static void TourHang()
	{
		let h = Handler();
		AjarDoor y = Yellow();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		if (h && y && f && !f.door && !y.frame) h.Hang(y, f);
	}

	// Line 6's door at both stops (map_opendoor_theatre: bus slot 2): the middle of its mouth, and the way to the
	// pavement from it. The squeeze stops a carried door there; its own words (ajar.zs Squeeze) need the engine's
	// BlockingLine, which a player walking straight in does not leave, so the bus says it here.
	static const double BUS_X[] = { 4896, 9984 };
	static const double BUS_Y[] = { -7888, 2064 };
	static const double BUS_OUT[] = { 1, -1 };
	int busSaid;

	void BusTick()
	{
		let h = Handler();
		PlayerPawn mo = players[consoleplayer].mo;
		if (!h || !mo || !h.carried || level.maptime - busSaid < 105 && busSaid) return;
		for (int i = 0; i < 2; i++)
		{
			double d = (mo.pos.y - BUS_Y[i]) * BUS_OUT[i];
			if (abs(mo.pos.x - BUS_X[i]) > 40 || d < 0 || d > mo.radius + 8) continue;
			busSaid = level.maptime;
			h.Say("No doors on the bus.\nThe " .. h.carried.Label() .. " door would have to stay behind.");
		}
	}

	override void Tick()
	{
		Super.Tick();
		if (args[0] == 0) BusTick();
		if (args[0] != 0 || paid || level.maptime % 5) return;
		if (!YellowHung()) { seenAt = 0; return; }
		if (!seenAt) { seenAt = level.maptime; return; }
		if (level.maptime - seenAt < 35) return;           // (after what hanging it says)
		paid = true;
		let h = Handler();
		if (h) h.Say("The YELLOW door hangs in the lighting booth.\nForty years from now somebody will wonder who hung it.");
	}

	override void Activate(Actor activator)
	{
		if (args[0] != 1) return;
		let it = level.CreateSectorTagIterator(args[1]);
		int i = it.Next();
		if (i >= 0)
		{
			Sector s = level.sectors[i];
			if (s.ceilingplane.ZAtPoint(s.centerspot) > s.floorplane.ZAtPoint(s.centerspot) + 8) return;   // open
		}
		let h = Handler();
		if (h) h.Say("Bolted on the far side.");
	}
}

// MAP25 MODE=9: the trip. THEN by the clocked door in 101; the bus at the Institute's stop refuses the clocked door
// carried THEN (hung back in 121); out of the hall's front door, line 6 to the theatre; YELLOW from the foyer (and
// the bus will not take it); up the lighting man's stair, along the bridge, the catwalk, the drop into the booth (and
// no way back up); YELLOW into 145: the message, the loan paid (the machine hall's doors THEN open); YELLOW taken down
// again: owed again, the doors shut; hung again; out through it into the gods; the booth's door bolted from there,
// opened from inside and shut by itself; the drop to the stalls; home by line 6. NOW the hall's front door is shut.
class AjarTheatreTrip play
{
	const DX = 10240;           // AjarTheatre.DX
	const BOOTH_CLOSE = 105;
	const OFF = 6144;           // OpenDoorTest.OFF

	static double X(double x) { return x + DX; }
	static bool Inside(Actor mo, double x1, double y1, double x2, double y2)
	{
		return mo.pos.x > X(x1) && mo.pos.x < X(x2) && mo.pos.y > y1 && mo.pos.y < y2;
	}
	static double LeafTop(OpenDoorTest t) { return t.CZ(X(-456), 448); }

	static void Run(OpenDoorTest t, Actor mo)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		if (t.At())
		{
			t.Check("thTheatreThen", t.th.when.InThen((X(0), 1300)) && t.FZ(X(-500), 1500) == 0 && t.FZ(X(-224), 448) == 224
				&& t.FZ(X(600), -48) == 288 && t.FZ(X(1200), -48) == 288,
				String.Format("foyer %.0f gods %.0f bridge %.0f head %.0f", t.FZ(X(-500), 1500), t.FZ(X(-224), 448), t.FZ(X(600), -48), t.FZ(X(1200), -48)));
			t.Check("thYellowLeans", y && !y.frame && !y.carried && booth && !booth.door && !AjarTheatre.YellowHung()
				&& t.F(141) && t.F(144), y ? String.Format("YELLOW at (%.0f,%.0f)", y.pos.x, y.pos.y) : "no YELLOW");
			t.Pose(mo, -1200, -7400, 270);                   // NOW: the hall's front door
			t.WalkTo(-1200, -7560);
		}
		if (t.End(60))
		{
			t.Keys();
			t.Check("thHallDoorShutNow", !t.InThen(mo) && mo.pos.y > -7440, t.Where(mo));
			t.clocked.Used(mo);                               // THEN by the clocked door, as MODE=1
			t.Pose(mo, -1552, -7408, 270);
			t.PressUse(mo);
		}
		if (t.At()) { t.Check("thClockedIn101", t.clocked.frame == t.F(101), t.Said()); t.ToThen(mo); }
		// the bus at the Institute's stop refuses a carried door too: the clocked door down THEN from 121, out of the
		// front door to the bus's door; then back into 121
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF - 1552, -7408, 270); t.PressUse(mo); }
		if (t.End(5)) { t.Check("thClockedCarriedThen", t.h.carried == t.clocked && t.InThen(mo), t.Said()); t.Pose(mo, OFF - 1200, -7380, 270); t.WalkTo(OFF - 1200, -7620); }
		if (t.End(70)) { t.Keys(); t.Into(mo, OFF - 1584 + 336, -7800, 270); }
		if (t.End(45))
		{
			t.Keys();
			t.Check("thNoDoorOnTheBusHome", t.InThen(mo) && mo.pos.y > -7888 && mo.pos.y < -7456 && t.h.carried == t.clocked
				&& t.Said().IndexOf("No doors on the bus") >= 0, t.Where(mo) .. " " .. t.Said());
			t.Pose(mo, OFF - 1552, -7408, 270);
			t.PressUse(mo);
		}
		if (t.At()) t.Check("thClockedBackIn121", !t.h.carried && t.clocked.frame && t.shadow.frame, t.Said());
		Trip(t, mo, true);
		if (t.At()) t.Done();
	}

	// THEN's hall to home again: out of the front door, line 6, YELLOW from the foyer up into the booth, hung in 145,
	// out into the gods, down, home by line 6 (begins with a wait of 30 after the step into THEN). `again`: YELLOW
	// taken down again in the booth and hung again (the loan owed again meanwhile), the booth's door looked at.
	static void Trip(OpenDoorTest t, Actor mo, bool again)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF - 1200, -7380, 270); t.WalkTo(OFF - 1200, -7620); }
		if (t.End(70)) { t.Keys(); t.Check("thOutOfTheFrontDoorThen", t.InThen(mo) && mo.pos.y < -7456 && mo.pos.y > -7840, t.Where(mo)); t.Into(mo, OFF - 1584 + 336, -7800, 270); }
		// line 6: the bus's door at the Institute's stop is the same door at the theatre's
		if (t.End(45)) { t.Keys(); t.Check("thByLine6ToTheTheatre", Inside(mo, -592, 1696, 208, 2064), t.Where(mo)); t.WalkTo(X(128), 1900); }
		if (t.End(50)) t.WalkTo(X(128), 1560);
		if (t.End(60)) { t.Keys(); t.Check("thInTheFoyer", Inside(mo, -640, 1024, 240, 1680), t.Where(mo)); t.Pose(mo, X(-528), 1596, 90); y.Used(mo); }
		if (t.At()) t.Check("thCarryingYellow", t.h.carried == y, t.Said());
		// no door rides the bus
		if (t.At()) t.Into(mo, X(-592 + 336), 1990, 90);
		if (t.End(45))
		{
			t.Keys();
			t.Check("thNoDoorOnTheBus", Inside(mo, -592, 1696, 208, 2064) && t.h.carried == y && t.Said().IndexOf("No doors on the bus") >= 0,
				t.Where(mo) .. " " .. t.Said());
			t.Pose(mo, X(128), 960, 270);
			t.WalkTo(X(128), 800);
		}
		// the stalls, the pit, the lighting man's stair
		if (t.End(40)) t.WalkTo(X(1100), 704);
		if (t.End(150)) t.WalkTo(X(1200), 704);
		if (t.End(30)) { t.Check("thAtTheStairsFoot", Inside(mo, 1168, 640, 1232, 736) && mo.pos.z == -48, t.Where(mo)); t.WalkTo(X(1200), -48); }
		if (t.End(260)) { t.Check("thUpTheStair", Inside(mo, 1152, -96, 1232, 0) && mo.pos.z == 288 && t.h.carried == y, t.Where(mo)); t.WalkTo(X(-400), -48); }
		if (t.End(260)) { t.Check("thAlongTheBridge", Inside(mo, -560, -96, 0, 128) && mo.pos.z == 288, t.Where(mo)); t.WalkTo(X(-528), -48); }
		if (t.End(30)) t.WalkTo(X(-528), 380);
		if (t.End(80)) { t.Keys(); t.Check("thDropIntoTheBooth", Inside(mo, -720, 320, -464, 576) && mo.pos.z == 224 && t.h.carried == y, t.Where(mo)); t.Into(mo, X(-528), 290, 270); }
		if (t.End(30)) { t.Keys(); t.Check("thNoWayBackUp", mo.pos.y > 256 && mo.pos.z == 224, t.Where(mo)); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
		// YELLOW in the booth's frame: the message
		if (t.At()) t.Check("thYellowHung", y.frame == booth && AjarTheatre.YellowHung(), t.Said());
		if (t.End(80))
		{
			t.Check("thTheMessage", AjarTheatre.Said() && t.Said().IndexOf("Forty years") >= 0, t.Said());
			t.Check("thLoanPaid", AjarLedger.TheatrePaid() && AjarLedger.Owed() == 1 && t.GateOpen(),
				String.Format("owed %d; the machine hall's doors THEN %.0f", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		}
		// taken down again: the loan owed again, the machine hall's doors THEN shut again (no experiment run); hung again
		if (again && t.At()) y.Used(mo);
		if (again && t.End(60))
		{
			t.Check("thTakenDownOwedAgain", t.h.carried == y && !AjarTheatre.YellowHung() && AjarLedger.Owed() == 2 && !t.GateOpen()
				&& AjarLedger.OwedText() == "Still owed:\na door, to the Theatre's lighting booth (line 6)\nthe clocked door, to the machine",
				String.Format("owed %d; the doors THEN %.0f; ", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)) .. AjarLedger.OwedText());
			t.Pose(mo, X(-680), 448, 180);
			t.PressUse(mo);
		}
		if (again && t.End(60))
			t.Check("thHungAgainPaid", y.frame == booth && AjarTheatre.YellowHung() && AjarLedger.Owed() == 1 && t.GateOpen(),
				String.Format("owed %d; the doors THEN %.0f", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		if (t.At()) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutIntoTheGods", Inside(mo, -448, 128, 0, 768) && mo.pos.z == 224 && !t.h.carried, t.Where(mo)); }
		// the booth's door: bolted from the gods; from inside it opens and shuts itself
		if (again && t.At()) { t.Pose(mo, X(-424), 448, 180); t.PressUse(mo); }
		if (again && t.End(30)) { t.Check("thBoltedFromTheGods", t.Said() == "Bolted on the far side." && LeafTop(t) < 230, t.Said() .. String.Format(" leaf %.0f", LeafTop(t))); t.Pose(mo, X(-500), 448, 0); t.PressUse(mo); }
		if (again && t.End(60)) t.Check("thOpensFromInside", LeafTop(t) > 224 + 56, String.Format("leaf %.0f", LeafTop(t)));
		if (again && t.End(BOOTH_CLOSE + 100)) t.Check("thShutsItself", LeafTop(t) < 230, String.Format("leaf %.0f", LeafTop(t)));
		// down from the gods to the stalls, home by line 6
		if (t.At()) { t.Pose(mo, X(-120), 448, 0); t.WalkTo(X(200), 448); }
		if (t.End(80)) { t.Keys(); t.Check("thDropToTheStalls", Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, t.Where(mo)); t.Pose(mo, X(128), 1400, 90); t.WalkTo(X(128), 1900); }
		if (t.End(110)) { t.Keys(); t.Into(mo, X(-592 + 336), 1990, 90); }
		if (t.End(45))
		{
			t.Keys();
			t.Check("thHomeByLine6", t.InThen(mo) && mo.pos.x > OFF - 1584 && mo.pos.x < OFF - 784 && mo.pos.y > -7888 && mo.pos.y < -7456 && AjarTheatre.YellowHung(), t.Where(mo));
		}
	}
}
