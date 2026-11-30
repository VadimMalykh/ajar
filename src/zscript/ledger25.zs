// MAP25's machine hall and the ledger at the brass frame (tools/map_opendoor_machine.py; PLAN.md, "MAP25, second
// version, part B: the experiment, and the ledger at the brass frame (2026-11-30)"; the model: tools/puzzle25.py,
// MACHINE and step_e). Two things of the map: AjarLedger (20250, one, in the machine hall NOW) and AjarLedgerSay
// (20251, what the hall's doors say). Nothing here acts in a level without an AjarLedger: AjarHandler.UseFrame asks
// AjarLedger.Refuses first, and AjarAmbush cause 68 waits for AjarLedger.Arrived (ajar.zs), both false without one.
//
// The ledger: what the player borrowed and owes back before the way out takes BLUE.
//   debt 1  the key, to the Theatre's lighting booth (MAP03's key 3, held from the start): paid while the key hangs
//           on the booth's key board and the YELLOW door in its frame, the only way in (theatre25.zs AjarTheatre.Paid;
//           PLAN.md "MAP25: the porter's door and the stage"); YELLOW taken down again (the booth is got back into
//           through its far side in the gods), it is owed again until YELLOW hangs there again;
//   debt 2  the clocked door, to the machine: paid once it hangs in the machine's frame (150 NOW, 170 THEN), where
//           it stays for good ("The machine holds it.").
// While anything is owed the brass frame (117) does not take BLUE and says what is ("Still owed: ..."). The hall's
// doors THEN (GATE_TAG) are shut while debt 1 is unpaid and the experiment not run ("No experiment while a loan is
// out."), and open while it is paid; once the experiment is run they stay open (GateWanted: else, YELLOW taken down
// after it, the hall THEN would be a dead end behind the clocked door in the machine; the model: puzzle25 State.gate).
// The clocked door hung in the machine runs it (MAP21's way: the hall THEN brightens, its sound) and says so; the
// first time the player stands in the hall NOW the last fight comes (its AjarAmbush things, cause 68).
class AjarLedger : Actor
{
	const MACHINE = 150;               // the machine's frame NOW (+ 20 THEN): puzzle25.MACHINE
	const BRASS = 117;                 // the night room's brass frame (puzzle25.BRASS)
	const BLUE = 2;
	const BOLT_TAG = 2500;             // the hall's door NOW, in the passage, bolted on the hall's side (ajarmap.bolted)
	const GATE_TAG = 2501;             // its doors THEN
	const LIGHT_TAG = 2502;            // the hall THEN: brighter while the machine runs
	const DIM = 176; const BRIGHT = 240;
	const GATE_UP = 124;               // THEN's doors open: their ceiling over their floor (the passage is 128 high)
	// the hall NOW (map_opendoor_machine: O and SIZE)
	const HX0 = 640; const HY0 = 1408; const HX1 = 1664; const HY1 = 2176;
	const EXPERIMENT = "EXPERIMENT 1.\nThe clocked door opens onto this very frame,\nforty years after.";

	bool held;                         // debt 2 paid: the clocked door is the machine's
	bool stoodIn;                      // the player has stood in the hall NOW (the fight comes)
	bool gateOpen;
	int heldAt, arrivedAt, gateAt;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static AjarLedger Get() { return AjarLedger(ThinkerIterator.Create("AjarLedger").Next()); }

	// debt 1: the theatre's key (theatre25.zs): paid while it hangs in the lighting booth and YELLOW in its frame 145
	static bool TheatrePaid() { return AjarTheatre.Paid(); }

	// the hall's doors THEN: open while the theatre's loan is paid, and for good once the experiment is run
	static bool GateWanted() { let l = Get(); return TheatrePaid() || (l && l.held); }

	static int Owed()
	{
		let l = Get();
		if (!l) return 0;
		return (TheatrePaid() ? 0 : 1) + (l.held ? 0 : 1);
	}

	static string OwedText()
	{
		let l = Get();
		string s = "Still owed:";
		if (!TheatrePaid()) s = s .. "\nthe key, to the Theatre's lighting booth";
		if (l && !l.held) s = s .. "\nthe clocked door, to the machine";
		return s;
	}

	static bool Arrived() { let l = Get(); return l && l.stoodIn; }

	// AjarHandler.UseFrame asks this first: the machine's frame holding the clocked door; the brass frame with BLUE
	// in hand while anything is owed (the stone over the brass frame, the leak's, comes before: it covers the frame)
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user)
	{
		if (!f) return false;
		let l = Get();
		if (!l) return false;
		int id = f.args[0];
		if ((id == MACHINE || id == MACHINE + 20) && f.door && f.door.IsClocked())
		{
			h.Say("The machine holds it.");
			if (user) user.A_StartSound("*usefail", CHAN_AUTO);
			return true;
		}
		if (id == BRASS && h.carried && !h.carried.IsClocked() && h.carried.Colour() == BLUE && Owed() > 0)
		{
			h.Say(OwedText());
			if (user) user.A_StartSound("*usefail", CHAN_AUTO);
			return true;
		}
		return false;
	}

	static bool InHall(Vector2 p) { return p.x > HX0 && p.x < HX1 && p.y > HY0 && p.y < HY1; }

	bool InMachine()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return false;
		for (int k = 0; k < 2; k++)
		{
			AjarFrame f = h.FindFrame(MACHINE + 20 * k);
			if (f && f.door && f.door.IsClocked()) return true;
		}
		return false;
	}

	void Run()
	{
		let si = level.CreateSectorTagIterator(LIGHT_TAG);
		int s;
		while ((s = si.Next()) >= 0) level.sectors[s].SetLightLevel(BRIGHT);
		S_StartSound("weapons/bfgf", CHAN_AUTO, CHANF_UI, 1, ATTN_NONE);
		S_StartSound("plats/pt1_strt", CHAN_AUTO, CHANF_UI, 0.6, ATTN_NONE);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the machine runs at t=%d", level.maptime);
	}

	override void Tick()
	{
		Super.Tick();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		if (!held && InMachine())
		{
			held = true;
			heldAt = level.maptime;
			Run();
			h.Say(EXPERIMENT);
		}
		if (!stoodIn && held)
		{
			for (int i = 0; i < MAXPLAYERS; i++)
			{
				if (!playeringame[i] || !players[i].mo || !InHall(players[i].mo.pos.xy)) continue;
				stoodIn = true;
				arrivedAt = level.maptime;
				if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the machine hall NOW first stood in at t=%d", level.maptime);
				break;
			}
		}
		// THEN's doors: open while the theatre's loan is paid (at once if it is at the start) or the experiment is
		// run; shut again (Doom's door's way down, no crushing) if YELLOW is taken down before it
		bool want = GateWanted();
		if (want != gateOpen)
		{
			gateOpen = want;
			gateAt = level.maptime;
			if (level.maptime > 2 && want) S_StartSound("doors/dr1_open", CHAN_AUTO, CHANF_UI, 0.8, ATTN_NONE);
			else if (level.maptime > 2) S_StartSound("doors/dr1_clos", CHAN_AUTO, CHANF_UI, 0.8, ATTN_NONE);
		}
		let si = level.CreateSectorTagIterator(GATE_TAG);
		int s;
		while ((s = si.Next()) >= 0)
		{
			Sector sec = level.sectors[s];
			double fz = sec.floorplane.ZAtPoint(sec.centerspot), cz = sec.ceilingplane.ZAtPoint(sec.centerspot);
			double goal = gateOpen ? fz + GATE_UP : fz;
			if (abs(cz - goal) < 0.01) continue;
			sec.MoveCeiling(gateAt <= 2 ? 256 : 4, sec.ceilingplane.PointToDist(sec.centerspot, goal), -1, gateOpen ? 1 : -1, false);
		}
	}
}

// What the hall's doors say, by USE: args[0] 1 the door NOW from the passage while it is bolted ("Bolted on the far
// side."), 2 the doors THEN while they are shut: the theatre's loan out, the experiment not run ("No experiment
// while a loan is out.").
class AjarLedgerSay : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static bool BoltShut()
	{
		let si = level.CreateSectorTagIterator(AjarLedger.BOLT_TAG);
		int s = si.Next();
		if (s < 0) return false;
		Sector sec = level.sectors[s];
		return sec.ceilingplane.ZAtPoint(sec.centerspot) <= sec.floorplane.ZAtPoint(sec.centerspot) + 1;
	}

	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		string msg = "";
		if (args[0] == 1 && BoltShut()) msg = "Bolted on the far side.";
		if (args[0] == 2 && !AjarLedger.GateWanted()) msg = "No experiment while a loan is out.";
		if (msg == "") return;
		h.Say(msg);
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}

// --- the checks (src/zscript/map25.zs, OpenDoorTest): MODE=1's experiment (Experiment, between steps 6 and 7, as
// puzzle25.steps plays it), MODE=10 the ledger and the machine (LedgerTest), the tour's views of the hall
// (MachineViews, after the other views of MODE=5) ----------------------------------------------------------------------
extend class OpenDoorTest
{
	const MH_FLOOR = 56;
	// the machine's frame: in front of its mouth (local (512, 300)), facing it
	const MX = 1152; const MY = 1690;
	// the hall's door: the passage's side, the corridor's
	const DOOR_Y = 1792;

	bool BoltShut() { return AjarLedgerSay.BoltShut(); }
	bool GateOpen() { return CZ(OFF + 424, DOOR_Y) > MH_FLOOR + 100; }
	bool InHallNow(Actor mo) { return AjarLedger.InHall(mo.pos.xy) && !InThen(mo); }
	// through the clocked door in the machine: NOW to THEN, THEN to NOW
	void MachineThen(Actor mo) { Into(mo, MX, MY, 90); }
	void MachineNow(Actor mo) { Into(mo, OFF + MX, MY, 90); }

	// the last fight: each ambusher of cause 68 found at the start and the tic it came (the autotest takes it away
	// at once: ajar.zs AmbushTick prints "AJARTEST ambusher=... cause=68" for each)
	Array<AjarAmbush> fightAmb;
	Array<int> fightAfter, fightCame;
	bool fightSeen;
	int fightLate;
	void FightWatch()
	{
		let lg = AjarLedger.Get();
		if (!fightSeen)
		{
			fightSeen = true;
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next())) if (a.args[0] == 68) { fightAmb.Push(a); fightAfter.Push(a.args[2]); fightCame.Push(-1); }
			Info(String.Format("the last fight: %d ambushers on this skill", fightAmb.Size()));
		}
		if (!lg || !lg.stoodIn) return;
		for (int k = 0; k < fightAmb.Size(); k++)
		{
			if (fightCame[k] >= 0 || fightAmb[k]) continue;            // (a destroyed one reads as null)
			int dt = level.maptime - lg.arrivedAt;
			fightCame[k] = dt;
			int lo = 35 * fightAfter[k] + 10, hi = 35 * fightAfter[k] + 75;
			if (dt < lo || dt > hi) fightLate++;
			Info(String.Format("the last fight: one of wave %d s came %.1f s after the hall was first stood in", fightAfter[k], dt / 35.0));
		}
	}
	int FightCome() { int n = 0; for (int k = 0; k < fightCame.Size(); k++) if (fightCame[k] >= 0) n++; return n; }
	string FightWaves()
	{
		static const int AFTER[] = { 0, 3, 7, 12 };
		string s = "";
		for (int w = 0; w < 4; w++)
		{
			int n = 0;
			for (int k = 0; k < fightAfter.Size(); k++) if (fightAfter[k] == AFTER[w] && fightCame[k] >= 0) n++;
			s = s .. String.Format("%s%d at %d s", w ? ", " : "", n, AFTER[w]);
		}
		return s .. String.Format("; %d out of time", fightLate);
	}

	// === MODE=1, step E: the experiment (puzzle25.step_e), BLUE in hand ==========================================
	void Experiment(Actor mo)
	{
		FightWatch();
		let lg = AjarLedger.Get();
		// BLUE waits in H's frame 106 NOW (a door is put down only by hanging it)
		if (At()) { Check("sEOwedBefore", lg && AjarLedger.Owed() == 1 && !lg.held && BoltShut() && GateOpen()); Pose(mo, -110, -568, 180); PressUse(mo); }
		if (End(5)) { Check("sEBlueIn106", blue.frame == F(106) && !h.carried, Said()); ToThen(mo); }
		// THEN the clocked door down from 121, along the spine THEN, through the hall's doors (the loan paid) to the machine
		if (End(30)) { Keys(); Check("sEThen", InThen(mo), Where(mo)); Pose(mo, OFF - 1552, -7408, 270); PressUse(mo); }
		if (End(5)) { Check("sEClockedDownThen", h.carried == clocked && !F(121).door && !F(101).door, Said()); Pose(mo, OFF + 330, DOOR_Y, 0); WalkTo(OFF + 760, DOOR_Y); }
		if (End(170)) { Check("sEThroughTheDoorsThen", InThen(mo) && mo.pos.x > OFF + 700, Where(mo)); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(35))
		{
			Check("sEHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(150) && !h.carried, Said());
			Check("sEMachineRuns", lg.held && Light(OFF + 1152, 1472) == AjarLedger.BRIGHT && Said() == AjarLedger.EXPERIMENT, String.Format("light %d; %s", Light(OFF + 1152, 1472), Said()));
			Check("sENothingOwed", AjarLedger.Owed() == 0);
			MachineNow(mo);
		}
		// NOW through it: the hall, the last fight
		if (End(30)) { Keys(); Check("sEInTheHallNow", InHallNow(mo) && RegionAt(mo) == SRC && lg.stoodIn, Where(mo)); }
		if (End(560)) Check("sETheLastFight", fightAmb.Size() > 0 && FightCome() == fightAmb.Size() && !fightLate, FightWaves());
		// the hall's door to the passage, drawn from inside; BLUE down again from 106
		if (At()) { Pose(mo, 470, DOOR_Y, 180); PressUse(mo); }
		if (End(70)) { Check("sEDoorDrawn", !BoltShut(), String.Format("leaf %.0f", CZ(424, DOOR_Y))); Pose(mo, -110, -568, 180); PressUse(mo); }
		if (End(5)) Check("sEBlueAgain", h.carried == blue && clocked.frame == F(170), Said());
	}

	// === MODE=10: the ledger and the machine ======================================================================
	void LedgerTest(Actor mo)
	{
		FightWatch();
		let lg = AjarLedger.Get();
		if (At())
		{
			Check("lgStart", lg && AjarLedger.Owed() == 2 && !lg.held && !lg.stoodIn, String.Format("owed %d", AjarLedger.Owed()));
			Check("lgGateShutThen", !GateOpen(), String.Format("THEN's doors %.0f", CZ(OFF + 424, DOOR_Y)));
			Check("lgBoltShut", BoltShut(), String.Format("leaf %.0f", CZ(424, DOOR_Y)));
			Check("lgHallEmpty", !CountMonstersIn(), "monsters standing in the hall NOW");
			Pose(mo, 380, DOOR_Y, 0);
			PressUse(mo);
		}
		if (End(10)) { Check("lgBoltedFromThePassage", Said() == "Bolted on the far side." && BoltShut(), Said()); Pose(mo, OFF + 380, DOOR_Y, 0); PressUse(mo); }
		if (End(10)) Check("lgDoorsThenRefuse", Said() == "No experiment while a loan is out." && !GateOpen(), Said());    // (the theatre's loan out)
		// BLUE at the brass frame, DN shut THEN: refused while anything is owed, saying what: both debts
		if (At()) Door(88, 0);
		if (End(150)) { Check("lgNightUntaken", !Taken(NIGHT) && CZ(480, 2144) >= 215.5, Taking()); Pose(mo, 652, 20, 90); blue.Used(mo); }
		if (At()) { Check("lgCarryingBlue", h.carried == blue, Said()); Pose(mo, 470, 2144, 0); PressUse(mo); }
		if (End(10)) Check("lgBlueRefusedBoth", !blue.frame && h.carried == blue && Said() == "Still owed:\nthe key, to the Theatre's lighting booth\nthe clocked door, to the machine", Said());
		// the theatre's loan paid by script (MODE=9 makes the trip): the key left on the booth's board, YELLOW hung in
		// the booth's frame; THEN's doors open, the signal panel's key lamp green
		if (At()) { Check("lgPanelBothRed", AjarTheatre.PanelTex() == "AJ6TL0", AjarTheatre.PanelTex()); AjarTheatre.TourHang(); }
		if (End(60))
		{
			Check("lgLoanPaid", AjarTheatre.Paid() && AjarTheatre.Hooked() && !mo.FindInventory("AjarTheatreKey") && AjarLedger.Owed() == 1 && GateOpen()
				&& AjarTheatre.PanelTex() == "AJ6TL1", String.Format("owed %d; THEN's doors %.0f; panel ", AjarLedger.Owed(), CZ(OFF + 424, DOOR_Y)) .. AjarTheatre.PanelTex());
			Pose(mo, OFF + 380, DOOR_Y, 0);
			PressUse(mo);
		}
		if (End(10)) Check("lgDoorsThenSayNothing", Said() != "No experiment while a loan is out." && Said().IndexOf("Forty years") >= 0, Said());   // (open, silent)
		// BLUE again: refused while the clocked door is owed
		if (At()) { Pose(mo, 470, 2144, 0); PressUse(mo); }
		if (End(10))
		{
			Check("lgBlueRefused", !blue.frame && h.carried == blue && Said() == "Still owed:\nthe clocked door, to the machine", Said());
			h.DropDoor(blue, mo);
			h.carried = null;
		}
		// the clocked door into 101, THEN, down again, carried THEN to the machine
		if (At()) { clocked.Used(mo); Pose(mo, -1552, -7408, 270); PressUse(mo); }
		if (At()) { Check("lgClockedIn101", clocked.frame == F(101), Said()); ToThen(mo); }
		if (End(30)) { Keys(); Pose(mo, OFF - 1552, -7408, 270); PressUse(mo); }
		if (End(5)) { Check("lgClockedCarriedThen", h.carried == clocked && InThen(mo), Said()); Pose(mo, OFF + MX, MY, 90); PressUse(mo); }
		if (End(35))
		{
			Check("lgHungInTheMachine", clocked.frame == F(170) && shadow.frame == F(150), Said());
			Check("lgMachineRuns", lg.held && Light(OFF + 1152, 1472) == AjarLedger.BRIGHT && Said() == AjarLedger.EXPERIMENT, String.Format("light %d; %s", Light(OFF + 1152, 1472), Said()));
			Check("lgNothingOwed", AjarLedger.Owed() == 0);
			PressUse(mo);
		}
		if (End(10)) Check("lgPanelBothGreen", AjarTheatre.PanelTex() == "AJ6TL3", AjarTheatre.PanelTex());     // (the signal panel THEN)
		if (End(5)) { Check("lgMachineHoldsItThen", clocked.frame == F(170) && !h.carried && Said() == "The machine holds it.", Said()); clocked.Used(mo); }
		if (End(5)) Check("lgNotTakenByHandThen", clocked.frame == F(170) && !h.carried, Said());
		// through it: the hall NOW, the last fight in four waves
		if (At()) MachineNow(mo);
		if (End(30)) { Keys(); Check("lgThroughToNow", InHallNow(mo) && lg.stoodIn, Where(mo)); }
		if (End(560)) Check("lgTheLastFight", fightAmb.Size() > 0 && FightCome() == fightAmb.Size() && !fightLate, FightWaves());
		if (At()) { Pose(mo, MX, MY, 90); PressUse(mo); }
		if (End(5)) Check("lgMachineHoldsItNow", clocked.frame == F(170) && !h.carried && Said() == "The machine holds it.", Said());
		// and back: through it THEN, and NOW again
		if (At()) MachineThen(mo);
		if (End(30)) { Keys(); Check("lgThroughToThen", InThen(mo) && AjarLedger.InHall(mo.pos.xy - (OFF, 0)), Where(mo)); MachineNow(mo); }
		if (End(30)) { Keys(); Check("lgBackNow", InHallNow(mo), Where(mo)); }
		// the hall's door: drawn from the corridor, open for good; the passage says nothing more
		if (At()) { Pose(mo, 470, DOOR_Y, 180); PressUse(mo); }
		if (End(80)) { Check("lgBoltDrawn", !BoltShut(), String.Format("leaf %.0f", CZ(424, DOOR_Y))); WalkTo(350, DOOR_Y); }
		if (End(100)) { Check("lgOutInThePassage", RegionAt(mo) == SRC && mo.pos.x < 416 && !InThen(mo), Where(mo)); Pose(mo, 380, DOOR_Y, 0); PressUse(mo); }
		if (End(150)) Check("lgOpenForGood", !BoltShut(), String.Format("leaf %.0f", CZ(424, DOOR_Y)));
		// nothing owed: BLUE hangs in the brass frame, the level ends
		if (At()) { Pose(mo, 400, 2144, 0); blue.Used(mo); }
		if (At()) { Check("lgBlueAgain", h.carried == blue, Said()); Pose(mo, 470, 2144, 0); PressUse(mo); }
		if (End(10)) { Check("lgBlueInBrass", blue.frame == F(117), Said()); Done(); Keys(WALKKEY); }
	}
	int CountMonstersIn()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && AjarLedger.InHall(a.pos.xy)) n++;
		return n;
	}

	// === MODE=5: the tour's views of the machine hall, after the others (view numbers go on from theirs) ========
	// (x, y, angle, pitch, state: 0 THEN, 1 NOW untaken); before HANG the frame is empty, from it on the clocked door
	// hangs in 170 (and its shadow in 150) and the machine runs
	static const double MVIEWS[] = {
		6820, 1792, 5, 0, 0,              // the hall THEN from its doorway: quiet, nobody
		7296, 1460, 90, -4, 0,            // the frame THEN, empty: the machine from the desk
		6474, 1792, 0, 0, 0,              // the hall's doors THEN from the passage (the loan paid: open)
		330, 1792, 0, 0, 1,               // the hall's door NOW from the passage: bolted on the far side
		600, 1792, 180, 0, 1,             // ... and from the corridor, the bolt side
		700, 1460, 35, 0, 1,              // the hall NOW from inside: Doom's, the machine dead, nobody
		416, 2110, 90, 0, 1,              // the LOANS plate by the brass frame (the night room untaken)
		7296, 1460, 90, -4, 0,            // the frame THEN with the clocked door hung: the machine running
		7296, 1650, 90, 0, 0,             // through the door from THEN: the hall NOW
		1152, 1460, 90, -4, 1             // the hall NOW, the door in the machine
	};
	const MHANG = 7;
	void MachineViews(Actor mo, int j, int before)
	{
		int n = MVIEWS.Size() / 5;
		if (j >= n)
		{
			if (j == n) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", before + n);
			return;
		}
		if (j == MHANG && !clocked.frame)
		{
			if (h.carried) { h.DropDoor(h.carried, mo); h.carried = null; }
			clocked.Used(mo);
			h.UseFrame(F(170), mo);
		}
		Console.MidPrint(smallfont, "");
		int st = int(MVIEWS[j * 5 + 4]);
		TourState(st, 0);
		double x = MVIEWS[j * 5], y = MVIEWS[j * 5 + 1];
		if (!tourCam) tourCam = AjarTourCam25(Actor.Spawn("AjarTourCam25", (x, y, 0)));
		tourCam.SetOrigin((x, y, FloorAt((x, y)) + 41), false);
		tourCam.angle = MVIEWS[j * 5 + 2];
		tourCam.pitch = MVIEWS[j * 5 + 3];
		tourCam.ClearInterpolation();
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=machine %d %s (%d,%d) %d; %s", before + j, j,
			stateNames[st], int(x), int(y), int(MVIEWS[j * 5 + 2]), Taking());
	}
}
