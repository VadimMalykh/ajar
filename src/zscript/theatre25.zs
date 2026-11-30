// MAP25's theatre THEN and its key (tools/map_opendoor_theatre.py; PLAN.md "MAP25, second version, part A: YELLOW's
// trip to the theatre (2026-11-30)" and "MAP25: the porter's door and the stage (2026-11-30)"). The theatre is a part
// of MAP03 at MAP03's coordinates + (DX, 0), reached THEN from the porter's lodge by the porter's door: a turnstile (a
// squeeze: empty hands only), the goods lobby where YELLOW leans, a doorway to the theatre's foyer.
// The debt is the key: in MAP03 every player takes key 3 from the bolted lighting booth; what is taken NOW is owed to
// THEN. The player holds it from the level's first tic (AjarTheatreKey, on the HUD as the room keys are), leaves it
// on the booth's key board and hangs YELLOW in the booth's frame (145): Paid(), which ledger25.zs AjarLedger.TheatrePaid
// asks. Taken down again, YELLOW owes the debt again until it hangs there again (the key stays on its board for good).
//   AjarTheatre (20236): args[0] 0, the watcher: gives the key and says so, says what the turnstile does with a door
//     in hand (TurnstileTick), what the booth says once the key or YELLOW is left there, and lights the signal panel
//     by the machine hall's doors THEN (line id args[2]... see PANEL_ID); 1, the bolt's voice: the booth's door seen
//     from the gods (Thing_Activate from its line there), "Bolted on the far side." while its leaf (sector tag
//     args[1]) is shut; 2, the key board's hook (Thing_Activate from the board's line, id args[1])
//   AjarTheatreTrip: MAP25 MODE=9 (tools/smoke_MAP25_9.cfg), the trip by script, each stage checked (Run); its
//     part from THEN's lodge to home again (Trip) is MODE=1's step 5b too (map25.zs WayThrough)

class AjarTheatreKey : Key       // MAP03's key 3, the theatre's own: it opens no lock (lockdefs.txt names it nowhere)
{
	Default
	{
		Inventory.PickupMessage "";
		Inventory.Icon "AJKI3";
		+INVENTORY.UNDROPPABLE
		+INVENTORY.UNTOSSABLE
	}
	States { Spawn: AJK3 A -1; Stop; }
}

class AjarTheatre : Actor
{
	const BOOTH = 145;          // the booth's frame (map_opendoor_theatre.FRAMES)
	const YELLOW_C = 4;        // YELLOW's colour
	const DX = 10240;           // the theatre: MAP03 + (DX, 0)
	const OFF = 6144;           // THEN is NOW + (OFF, 0)
	const PANEL_ID = 949;       // map_opendoor_theatre.PANEL_ID: the signal panel's line THEN
	const BOOTH_TAG = 945;
	// the turnstile (NOW's coordinates; THEN + OFF): its line, its gap
	const STILE_X = -80; const GAP_Y0 = -7224; const GAP_Y1 = -7176;
	static const string PANEL_TEX[] = { "AJ6TL0", "AJ6TL1", "AJ6TL2", "AJ6TL3" };
	const START_SAID = "In your pocket: a key from the theatre's lighting booth.\nYou never gave it back.";
	const HOOKED_SAID = "The key hangs where you will find it.";
	bool paidSaid, given, hungSaid, boltSaid, startDone;
	int seenAt, hungAt;
	string lastSaid;            // (the watcher) what the handler said last, and when it changed
	int lastSaidAt;
	bool keyLeft;               // (the hook) the key hangs on it, for good
	int panelShown;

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

	// The key hangs on the booth's key board.
	static bool Hooked() { let k = Of(2); return k && k.keyLeft; }

	// The debt is paid: the key on the board, YELLOW in the booth's frame (the only way in, forty years on).
	static bool Paid() { return Hooked() && YellowHung(); }

	static bool Said() { let w = Of(0); return w && w.paidSaid; }
	static bool StartSaid() { let w = Of(0); return w && w.startDone; }
	// the signal panel's picture now (AJ6TL0..3: bit 0 the key's lamp green, bit 1 the clocked door's)
	static string PanelTex()
	{
		let it = level.CreateLineIdIterator(PANEL_ID);
		int i = it.Next();
		return i >= 0 ? TexMan.GetName(level.lines[i].sidedef[Line.front].GetTexture(Side.mid)) : "none";
	}

	// The tour (map25.zs Views) and MODE=10: the key left and YELLOW hung in the booth's frame, where they stay.
	static void TourHang()
	{
		let h = Handler();
		AjarDoor y = Yellow();
		AjarFrame f = h ? h.FindFrame(BOOTH) : null;
		if (h && y && f && !f.door && !y.frame) h.Hang(y, f);
		let k = Of(2);
		if (k && !k.keyLeft) k.Hook(players[consoleplayer].mo, false);
	}

	// the hook: the key left there, its picture with the key on it
	void Hook(Actor mo, bool say)
	{
		keyLeft = true;
		if (mo) mo.TakeInventory("AjarTheatreKey", 1);
		let it = level.CreateLineIdIterator(args[1]);
		int i;
		while ((i = it.Next()) >= 0) level.lines[i].sidedef[Line.front].SetTexture(Side.mid, TexMan.CheckForTexture("AJ6TK1", TexMan.Type_Any));
		if (say) { let h = Handler(); if (h) h.Say(HOOKED_SAID); }
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the key left on the booth's board at t=%d; keys held: %s", level.maptime, AjarStatusBar.KeyIcons(mo));
	}

	// The turnstile at the Institute's end (the squeeze stops a carried door there; its own words, ajar.zs Squeeze,
	// need the engine's BlockingLine, which a player walking straight in does not leave, so the watcher says it here):
	// from the lodge's side "No doors through the turnstile.", from the lobby's with YELLOW where it goes.
	int stileSaid;
	void TurnstileTick()
	{
		let h = Handler();
		PlayerPawn mo = players[consoleplayer].mo;
		if (!h || !mo || !h.carried || level.maptime - stileSaid < 105 && stileSaid) return;
		double x = mo.pos.x - (OFF + STILE_X);
		if (abs(x) > mo.radius + 8 || mo.pos.y < GAP_Y0 - 8 || mo.pos.y > GAP_Y1 + 8) return;
		stileSaid = level.maptime;
		if (x < 0) h.Say("No doors through the turnstile.\nThe " .. h.carried.Label() .. " door would have to stay behind.");
		else h.Say("The " .. h.carried.Label() .. " door goes to the theatre, not to the Institute.");
	}

	static bool InGods(Actor mo) { return mo.pos.x > DX - 448 && mo.pos.x < DX && mo.pos.y > 128 && mo.pos.y < 768 && mo.pos.z < 300; }
	static bool BoothShut()
	{
		let it = level.CreateSectorTagIterator(BOOTH_TAG);
		int i = it.Next();
		if (i < 0) return false;
		Sector s = level.sectors[i];
		return s.ceilingplane.ZAtPoint(s.centerspot) <= s.floorplane.ZAtPoint(s.centerspot) + 8;
	}

	void Watch()
	{
		let h = Handler();
		PlayerPawn mo = players[consoleplayer].mo;
		if (!h || !mo) return;
		// the key in the pocket from the first tic (until it is left on its board)
		if (!given) { given = true; if (!Hooked() && !mo.FindInventory("AjarTheatreKey")) mo.GiveInventory("AjarTheatreKey", 1); }
		// at the start, once nothing else has been said for three seconds (the handler's first words, a test's)
		if (h.said != lastSaid) { lastSaid = h.said; lastSaidAt = level.maptime; }
		if (!startDone && level.maptime - lastSaidAt >= 105) { startDone = true; if (!Hooked()) h.Say(START_SAID); }
		TurnstileTick();
		if (level.maptime % 5) return;
		// the signal panel by the machine hall's doors THEN: the key's lamp, the clocked door's
		let l = AjarLedger.Get();
		int bits = (Paid() ? 1 : 0) | (l && l.held ? 2 : 0);
		if (bits != panelShown || level.maptime < 10)
		{
			panelShown = bits;
			let it = level.CreateLineIdIterator(PANEL_ID);
			int i;
			while ((i = it.Next()) >= 0) level.lines[i].sidedef[Line.front].SetTexture(Side.mid, TexMan.CheckForTexture(PANEL_TEX[bits], TexMan.Type_Any));
		}
		// the key left and the player out of the booth by its door, shut behind them, YELLOW not hung there: once
		if (!boltSaid && Hooked() && !YellowHung() && InGods(mo) && BoothShut())
		{
			boltSaid = true;
			h.Say("The booth is bolted from inside. Nobody will ever get in for the key.\nUnless a door hangs in there.");
		}
		// YELLOW in 145 without the key left: once, a second after it is hung
		if (YellowHung() && !Hooked() && !hungSaid)
		{
			if (!hungAt) hungAt = level.maptime;
			else if (level.maptime - hungAt >= 35) { hungSaid = true; h.Say("The YELLOW door hangs in the lighting booth.\nThe key is still in your pocket."); }
		}
		else hungAt = 0;
		// first paid
		if (paidSaid) return;
		if (!Paid()) { seenAt = 0; return; }
		if (!seenAt) { seenAt = level.maptime; return; }
		if (level.maptime - seenAt < 35) return;           // (after what hanging or hooking it says)
		paidSaid = true;
		h.Say("The key is in the booth, and the YELLOW door is the only way in.\nForty years from now you will come for it.");
	}

	override void Tick()
	{
		Super.Tick();
		if (args[0] == 0) Watch();
	}

	override void Activate(Actor activator)
	{
		let h = Handler();
		if (args[0] == 2)                                   // the key board's hook
		{
			if (keyLeft) { if (h) h.Say(HOOKED_SAID); return; }
			if (activator && activator.FindInventory("AjarTheatreKey")) Hook(activator, true);
			else if (h) h.Say("A hook for a key.");
			return;
		}
		if (args[0] != 1) return;
		let it = level.CreateSectorTagIterator(args[1]);
		int i = it.Next();
		if (i >= 0)
		{
			Sector s = level.sectors[i];
			if (s.ceilingplane.ZAtPoint(s.centerspot) > s.floorplane.ZAtPoint(s.centerspot) + 8) return;   // open
		}
		if (h) h.Say("Bolted on the far side.");
	}
}

// MAP25 MODE=9: the trip. At the start the key in the pocket (and on the HUD); NOW the lodge's service door is shut
// wall. THEN by the clocked door in 101; the turnstile refuses the clocked door carried THEN (hung back in 121). Then
// Trip(again): the turnstile with empty hands, YELLOW from the goods lobby (the turnstile will not take it back), the
// porter's doorway to the foyer, the stalls, the steps over the pit, the stage, round the north masking leg to the
// pass door, the wing stair, the flies, the
// bridge, the catwalk's drop into the booth (and no way back up). MODE=9 (again) leaves the key first and goes out by
// the booth's door with YELLOW: "Nobody will ever get in", not paid; the door shuts itself, bolted from the gods; back
// on the catwalk, the drop, YELLOW into 145: paid; taken down again: owed; hung again. MODE=1 (not again) hangs YELLOW
// first: "still in your pocket", not paid; then the key: paid. Out through YELLOW into the gods, their drop to the
// stalls, the foyer, the porter's door, the turnstile, home in the lodge.
class AjarTheatreTrip play
{
	const DX = 10240;           // AjarTheatre.DX
	const BOOTH_CLOSE = 105;
	const OFF = 6144;           // OpenDoorTest.OFF
	const OWED_BOTH = "Still owed:\nthe key, to the Theatre's lighting booth\nthe clocked door, to the machine";

	static double X(double x) { return x + DX; }
	static bool Inside(Actor mo, double x1, double y1, double x2, double y2)
	{
		return mo.pos.x > X(x1) && mo.pos.x < X(x2) && mo.pos.y > y1 && mo.pos.y < y2;
	}
	static double LeafTop(OpenDoorTest t) { return t.CZ(X(-456), 448); }
	static bool HasKey(Actor mo) { return mo.FindInventory("AjarTheatreKey") != null; }
	static bool OnHud(Actor mo) { return AjarStatusBar.KeyIcons(mo).IndexOf("AJKI3") >= 0; }

	static void Run(OpenDoorTest t, Actor mo)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		if (t.At())
		{
			t.Check("thTheatreThen", t.th.when.InThen((X(0), 1300)) && t.FZ(X(-500), 1500) == 0 && t.FZ(X(-224), 448) == 224
				&& t.FZ(X(600), -48) == 288 && t.FZ(X(1500), -96) == 288 && t.FZ(X(1500), 320) == 64 && t.FZ(X(1300), 768) == 64,
				String.Format("foyer %.0f gods %.0f bridge %.0f flies %.0f stage %.0f trap %.0f", t.FZ(X(-500), 1500), t.FZ(X(-224), 448),
				t.FZ(X(600), -48), t.FZ(X(1500), -96), t.FZ(X(1500), 320), t.FZ(X(1300), 768)));
			t.Check("thKeyAtStart", HasKey(mo) && OnHud(mo) && !AjarTheatre.Hooked(), AjarStatusBar.KeyIcons(mo));
			t.Check("thPanelBothRed", AjarTheatre.PanelTex() == "AJ6TL0", AjarTheatre.PanelTex());
			t.Check("thYellowLeansInTheLobby", y && !y.frame && !y.carried && booth && !booth.door && !AjarTheatre.YellowHung()
				&& y.pos.x > OFF - 64 && y.pos.x < OFF + 144 && y.pos.y > -7312 && y.pos.y < -7104 && t.F(141) && t.F(144),
				y ? String.Format("YELLOW at (%.0f,%.0f)", y.pos.x, y.pos.y) : "no YELLOW");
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
		if (t.End(110)) t.Check("thStartLine", AjarTheatre.StartSaid() && t.Said().IndexOf("In your pocket: a key") >= 0, t.Said());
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
		if (t.At()) t.Done();
	}

	// THEN's lodge to home again (begins with a wait of 30 after the step into THEN). `again`: the other order in
	// the booth (the key first, out by its door), YELLOW taken down again and hung again, the booth's door looked at.
	static void Trip(OpenDoorTest t, Actor mo, bool again)
	{
		AjarDoor y = AjarTheatre.Yellow();
		AjarFrame booth = t.F(AjarTheatre.BOOTH);
		// the porter's door: the turnstile with empty hands, the goods lobby, YELLOW
		if (t.End(30)) { t.Keys(); t.Pose(mo, OFF - 260, -7200, 0); t.WalkTo(OFF + 20, -7200); }
		if (t.End(80))
		{
			t.Keys();
			t.Check("thThroughTheTurnstile", t.InThen(mo) && mo.pos.x > OFF - 64 && mo.pos.x < OFF + 144 && !t.h.carried && HasKey(mo), t.Where(mo));
			t.Pose(mo, OFF + 96, -7220, 270);
			y.Used(mo);
		}
		if (t.At()) t.Check("thCarryingYellow", t.h.carried == y, t.Said());
		// the turnstile will not take YELLOW into the Institute
		if (again && t.At()) { t.Pose(mo, OFF - 30, -7200, 180); t.WalkTo(OFF - 260, -7200); }
		if (again && t.End(50))
		{
			t.Keys();
			t.Check("thTurnstileRefusesYellow", mo.pos.x > OFF - 80 && t.h.carried == y && t.Said().IndexOf("goes to the theatre, not to the Institute") >= 0,
				t.Where(mo) .. " " .. t.Said());
		}
		// the doorway: YELLOW in hand through it, into the foyer
		if (t.At()) t.Into(mo, OFF + 100, -7200, 0);
		if (t.End(45))
		{
			t.Keys();
			t.Check("thByThePortersDoor", Inside(mo, -640, 1024, 240, 1680) && t.h.carried == y, t.Where(mo));
			t.WalkTo(X(128), 1200);
		}
		// the foyer, the stalls, the steps over the pit, the stage
		if (t.End(120)) t.WalkTo(X(128), 860);
		if (t.End(80)) { t.Check("thIntoTheStalls", Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, t.Where(mo)); t.WalkTo(X(240), 448); }
		if (t.End(90)) t.WalkTo(X(1000), 448);
		if (t.End(160)) t.WalkTo(X(1240), 448);
		if (t.End(60)) { t.Check("thUpTheStepsOntoTheStage", Inside(mo, 1152, 0, 1792, 640) && mo.pos.z == 64 && t.h.carried == y, t.Where(mo)); t.WalkTo(X(1620), 672); }
		// round the north masking leg's free end, behind it to the pass door, through it, the passage south
		if (t.End(100)) t.WalkTo(X(1744), 672);
		if (t.End(45)) t.WalkTo(X(1744), 832);
		if (t.End(60)) { t.Check("thBehindTheNorthLeg", Inside(mo, 1696, 704, 1792, 896) && mo.pos.z == 64 && t.h.carried == y, t.Where(mo)); t.WalkTo(X(1840), 832); }
		if (t.End(45)) { t.Check("thThroughThePassDoor", Inside(mo, 1808, 448, 1872, 864) && mo.pos.z == 64, t.Where(mo)); t.WalkTo(X(1840), 460); }
		if (t.End(110)) { t.Check("thAtTheWingStairsFoot", Inside(mo, 1808, 448, 1872, 512) && mo.pos.z == 64, t.Where(mo)); t.WalkTo(X(1840), -32); }
		if (t.End(130)) { t.Check("thUpTheWingStair", Inside(mo, 1792, -64, 1872, 0) && mo.pos.z == 288 && t.h.carried == y, t.Where(mo)); t.WalkTo(X(1700), -40); }
		if (t.End(35)) { t.Check("thIntoTheFlies", Inside(mo, 1152, -192, 1792, 0) && mo.pos.z == 288, t.Where(mo)); t.WalkTo(X(-400), -48); }
		if (t.End(420)) { t.Check("thAlongTheBridge", Inside(mo, -560, -96, 0, 128) && mo.pos.z == 288, t.Where(mo)); t.WalkTo(X(-528), -48); }
		if (t.End(30)) t.WalkTo(X(-528), 380);
		if (t.End(80)) { t.Keys(); t.Check("thDropIntoTheBooth", Inside(mo, -720, 320, -464, 576) && mo.pos.z == 224 && t.h.carried == y, t.Where(mo)); t.Into(mo, X(-528), 290, 270); }
		if (t.End(30)) { t.Keys(); t.Check("thNoWayBackUp", mo.pos.y > 256 && mo.pos.z == 224, t.Where(mo)); }
		if (!again)
		{
			// YELLOW first: not paid, the key still in the pocket; then the key: paid
			if (t.At()) { t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
			if (t.At()) t.Check("thYellowHung", y.frame == booth && AjarTheatre.YellowHung(), t.Said());
			if (t.End(80))
			{
				t.Check("thHungNotPaid", !AjarTheatre.Paid() && t.Said().IndexOf("still in your pocket") >= 0 && AjarLedger.Owed() == 2 && !t.GateOpen()
					&& AjarLedger.OwedText() == OWED_BOTH, t.Said() .. " " .. AjarLedger.OwedText());
				t.Pose(mo, X(-680), 544, 180);
				t.PressUse(mo);
			}
			if (t.End(10)) t.Check("thKeyLeft", AjarTheatre.Hooked() && !HasKey(mo) && !OnHud(mo) && t.Said().IndexOf("where you will find it") >= 0, t.Said());
			if (t.End(80))
				t.Check("thPaid", AjarTheatre.Paid() && AjarTheatre.Said() && t.Said().IndexOf("Forty years") >= 0 && AjarLedger.Owed() == 1 && t.GateOpen(),
					t.Said() .. String.Format("; owed %d; the machine hall's doors THEN %.0f", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		}
		else
		{
			// the key first, out by the booth's door with YELLOW in hand: nobody will ever get in, not paid
			if (t.At()) { t.Pose(mo, X(-680), 544, 180); t.PressUse(mo); }
			if (t.End(10))
				t.Check("thKeyLeftFirst", AjarTheatre.Hooked() && !HasKey(mo) && !OnHud(mo) && !AjarTheatre.Paid() && AjarLedger.Owed() == 2 && !t.GateOpen()
					&& AjarLedger.OwedText() == OWED_BOTH && AjarTheatre.PanelTex() == "AJ6TL0", t.Said() .. " " .. AjarLedger.OwedText() .. " panel " .. AjarTheatre.PanelTex());
			if (t.At()) { t.Pose(mo, X(-500), 448, 0); t.PressUse(mo); }
			if (t.End(30)) { t.Check("thOpensFromInside", LeafTop(t) > 224 + 56, String.Format("leaf %.0f", LeafTop(t))); t.WalkTo(X(-380), 448); }
			if (t.End(BOOTH_CLOSE + 110))
			{
				t.Check("thShutsItself", LeafTop(t) < 230 && AjarTheatre.InGods(mo) && t.h.carried == y, String.Format("leaf %.0f ", LeafTop(t)) .. t.Where(mo));
				t.Check("thNobodyWillGetIn", !AjarTheatre.Paid() && t.Said().IndexOf("Nobody will ever get in") >= 0, t.Said());
				t.Pose(mo, X(-424), 448, 180);
				t.PressUse(mo);
			}
			if (t.End(30)) t.Check("thBoltedFromTheGods", t.Said() == "Bolted on the far side." && LeafTop(t) < 230, t.Said() .. String.Format(" leaf %.0f", LeafTop(t)));
			// (the way round again was walked: back on the catwalk) the drop, YELLOW into 145: paid
			if (t.At()) { t.Pose(mo, X(-528), 200, 90); t.WalkTo(X(-528), 380); }
			if (t.End(60)) { t.Keys(); t.Check("thDropAgain", Inside(mo, -720, 320, -464, 576) && mo.pos.z == 224 && t.h.carried == y, t.Where(mo)); t.Pose(mo, X(-680), 448, 180); t.PressUse(mo); }
			if (t.End(80))
				t.Check("thPaid", y.frame == booth && AjarTheatre.Paid() && AjarTheatre.Said() && t.Said().IndexOf("Forty years") >= 0 && AjarLedger.Owed() == 1 && t.GateOpen()
					&& AjarTheatre.PanelTex() == "AJ6TL1", t.Said() .. String.Format("; owed %d; the machine hall's doors THEN %.0f; panel ", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)) .. AjarTheatre.PanelTex());
			// taken down again: owed again, the machine hall's doors THEN shut again (no experiment run); hung again
			if (t.At()) y.Used(mo);
			if (t.End(60))
			{
				t.Check("thTakenDownOwedAgain", t.h.carried == y && !AjarTheatre.Paid() && AjarTheatre.Hooked() && AjarLedger.Owed() == 2 && !t.GateOpen()
					&& AjarLedger.OwedText() == OWED_BOTH && AjarTheatre.PanelTex() == "AJ6TL0",
					String.Format("owed %d; the doors THEN %.0f; ", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)) .. AjarLedger.OwedText());
				t.Pose(mo, X(-680), 448, 180);
				t.PressUse(mo);
			}
			if (t.End(60))
				t.Check("thHungAgainPaid", y.frame == booth && AjarTheatre.Paid() && AjarLedger.Owed() == 1 && t.GateOpen(),
					String.Format("owed %d; the doors THEN %.0f", AjarLedger.Owed(), t.CZ(OFF + 424, OpenDoorTest.DOOR_Y)));
		}
		// out through YELLOW into the gods; their drop to the stalls; the foyer, the porter's door, home
		if (t.At()) t.Into(mo, X(-700), 448, 180);
		if (t.End(40)) { t.Keys(); t.Check("thOutIntoTheGods", Inside(mo, -448, 128, 0, 768) && mo.pos.z == 224 && !t.h.carried, t.Where(mo)); }
		if (t.At()) { t.Pose(mo, X(-120), 448, 0); t.WalkTo(X(200), 448); }
		if (t.End(80)) { t.Keys(); t.Check("thDropToTheStalls", Inside(mo, 0, 0, 1024, 896) && mo.pos.z == 0, t.Where(mo)); t.WalkTo(X(128), 960); }
		if (t.End(130)) t.WalkTo(X(-96), 1560);
		if (t.End(110)) { t.Keys(); t.Into(mo, X(-96), 1600, 90); }
		if (t.End(45)) { t.Keys(); t.Check("thBackInTheLobby", t.InThen(mo) && mo.pos.x > OFF - 64 && mo.pos.x < OFF + 144 && mo.pos.y > -7312 && mo.pos.y < -7104, t.Where(mo)); t.WalkTo(OFF - 260, -7200); }
		if (t.End(80))
		{
			t.Keys();
			t.Check("thHomeByThePortersDoor", t.InThen(mo) && mo.pos.x > OFF - 544 && mo.pos.x < OFF - 160 && mo.pos.y > -7248 && mo.pos.y < -6864
				&& AjarTheatre.Paid(), t.Where(mo));
		}
	}
}
