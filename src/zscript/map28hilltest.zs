// MAP28, stage 2: the hill's checks (tools/map_return_hill.py; map28hill.zs; night.zs the stop, the line and the deck;
// PLAN.md, "MAP28, stage 2: the hill, as built"). MAP=MAP28 MODE=n tools/smoke.sh. The walk over the hill is MODE 3's
// (map28test.zs, Hill); here:
//   7 the edges: the clock going (NOW's shutter stays down however long), the winder (PORTERS shuts THEN at 5.00, opens
//     again at 22.00), the switch (NOW follows the stopped clock), the locked doors THEN (the house's, the gate, the
//     observatory's) and their words, the banks THEN by scripted runs (both banks, before and after the fall), the east
//     half THEN shut while the deck stands, the east half NOW not a trap, the fall with company on NOW's deck, the lever
//     once, the cave door (shut without the lever, open at both times with it), the store's secret, a monster killed
//     THEN on the hillside (its old corpse NOW on the ground)
//   8 views (tools/smoke_MAP28_8.cfg shoots at 70 n where a view is named)
// NOW's coordinates; THEN y + 4096. Stage 3's modes are 9, 10 and 11 (map28depottest.zs).

class Map28HillTest : EventHandler
{
	const OFF = 4096;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const WAIT = 72;                 // a long cause's move (MOVE_TICS 64) and a little
	int tic, cur, tt;
	int checks, fails;
	bool finished;
	AjarHandler h;
	AjarThenHandler th;
	AjarNight nh;
	AjarDoor clocked, shadow;
	NightClock clock;
	NightFixture winder, stopper;
	NightFelled felled;
	Map28Bolt bolt;
	int viewN;

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (k == 7 || k == 8) && level.mapname ~== "MAP28"; }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done() { if (!finished) Console.Printf("AJARTEST returnDone=1 checks=%d failed=%d", checks, fails); finished = true; }

	// --- the place ---------------------------------------------------------------------------------------------------
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	bool InThen(Actor a) { return TimeOf(a) == AjarThen.T_THEN; }
	AjarFrame F(int id) { return h.FindFrame(id); }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f)%s %s", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.health <= 0 ? " dead" : "", InThen(a) ? "THEN" : "NOW") : "gone"; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	double CeilAt(Vector2 p) { return level.PointInSector(p).ceilingplane.ZatPoint(p); }
	bool Near(double a, double b, double e = 1) { return abs(a - b) <= e; }
	double ShutterCeil(double dy) { return CeilAt((-52, 3152 + dy)); }
	double DeckFloor(double dy) { return FloorAt((160, 2496 + dy)); }
	double CaveDoor(double dy) { return CeilAt((-784, 2600 + dy)) - FloorAt((-784, 2600 + dy)); }
	bool Said(string s) { return h.said.IndexOf(s) >= 0; }
	bool InBox(Actor a, double x1, double y1, double x2, double y2) { return a && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2; }

	// --- the player's controls (as map28test.zs) ------------------------------------------------------------------------
	int fwd;
	void Keys(int f = 0) { fwd = f; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !fwd) return;
		pp.player.cmd.forwardmove = fwd;
		pp.HandleMovement();
	}
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void UseAt(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); h.said = ""; PressUse(mo); }
	void Unhang() { if (clocked.frame) h.carried = h.Unhang(clocked.frame); }
	void HangIn(AjarDoor d, int id)
	{
		if (d == clocked) Unhang();
		let f = F(id);
		if (f) { h.Hang(d, f); h.carried = null; }
	}
	Actor Put(class<Actor> kind, double x, double y, double ang, double z = 0)
	{
		let a = Actor.Spawn(kind, (x, y, FloorAt((x, y)) + z));
		if (a) a.angle = ang;
		return a;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (Testing()) CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		nh = AjarNight.Get();
		if (!th || !th.ready || !nh || !nh.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
			}
			for (int i = 0; i < nh.clocks.Size(); i++) if (nh.clocks[i].tid == 2900) clock = nh.clocks[i];
			for (int i = 0; i < nh.fixtures.Size(); i++)
			{
				if (nh.fixtures[i].tid == 2903) winder = nh.fixtures[i];
				if (nh.fixtures[i].tid == 2904) stopper = nh.fixtures[i];
			}
			felled = NightFelled(th.FindCause(2910));
			bolt = Map28Bolt(th.FindCause(2905));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.player.health = mo.health = 1000;
			Info(String.Format("hill: clock %d winder %d switch %d felled %d bolt %d clocked %d decks %d lines %d", clock != null, winder != null,
				stopper != null, felled != null, bolt != null, clocked != null, nh.decks.Size(), nh.lines.Size()));
		}
		cur = 2;
		if (finished) { Keys(); return; }
		if (mode == 7) Edges(mo);
		else if (mode == 8) Views(mo);
		Drive(mo);
	}

	// === MODE=7: the edges ===========================================================================================
	// a scripted run: from p facing ang, at a run for n tics; where it ends
	void Run(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(RUNKEY); }
	const RUN_TICS = 45;
	static const int SOUTH_X[] = { -700, -400, -150, 64, 300, 560, 760 };     // the south bank (the hillside), y 2400
	static const int NORTH_X[] = { -440, -200, 40, 260, 380 };                 // the north bank (the knoll), y 2592
	int bankFails;
	string bankWhere;
	// the banks THEN, run at from both sides of the ravine at every point: (pass) runs before or after the fall
	void Banks(Actor mo, string pass)
	{
		for (int i = 0; i < SOUTH_X.Size(); i++)
		{
			if (At()) Run(mo, SOUTH_X[i], 2330 + OFF, 90);
			if (Seg(RUN_TICS) && tt == RUN_TICS - 1)
			{
				Keys();
				if (mo.pos.y > 2400 + OFF - 15 || mo.pos.z < -1) { bankFails++; bankWhere = bankWhere .. " " .. Where(mo); }
				else if (mo.pos.y < 2400 + OFF - 17) { bankFails++; bankWhere = bankWhere .. " short of the rail: " .. Where(mo); }
			}
		}
		for (int i = 0; i < NORTH_X.Size(); i++)
		{
			if (At()) Run(mo, NORTH_X[i], 2680 + OFF, 270);
			if (Seg(RUN_TICS) && tt == RUN_TICS - 1)
			{
				Keys();
				if (mo.pos.y < 2592 + OFF + 15 || mo.pos.z < -1) { bankFails++; bankWhere = bankWhere .. " " .. Where(mo); }
				else if (mo.pos.y > 2592 + OFF + 17) { bankFails++; bankWhere = bankWhere .. " short of the rail: " .. Where(mo); }
			}
		}
		// from the ravine's floor, at the foot of each bank: nothing to climb
		for (int i = 0; i < SOUTH_X.Size(); i++)
		{
			if (SOUTH_X[i] > 96 && SOUTH_X[i] < 224) continue;
			if (At()) Run(mo, SOUTH_X[i], 2500 + OFF, 270);
			if (Seg(RUN_TICS) && tt == RUN_TICS - 1) { Keys(); if (mo.pos.z > -100) { bankFails++; bankWhere = bankWhere .. " up " .. Where(mo); } }
		}
		if (At())
		{
			Check("banksThenHold" .. pass, bankFails == 0, String.Format("%d runs of %d failed;%s", bankFails, SOUTH_X.Size() * 2 + NORTH_X.Size(), bankWhere));
			bankFails = 0;
			bankWhere = "";
		}
	}

	Actor imp, demon, knight, caco, deadImp;
	double cacoZ;
	int felledAt;
	void Edges(Actor mo)
	{
		if (Seg(3)) {}
		// the stop at the start: 23.45, going; PORTERS' shutter up THEN, down NOW; the faces 23.45 THEN, 11.45 NOW
		if (At())
		{
			let mi = ThinkerIterator.Create("Actor");          // (the company NOW: these are the edges, not a fight)
			Actor a;
			Array<Actor> gone;
			while (a = Actor(mi.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
			Check("stopAt2345", clock && clock.going && clock.minute == 1425 && clock.frame == nh.Frame(1425) && nh.Frame(1425) == 14
				&& clock.nowSelf && clock.nowSelf.frame == nh.Frame(705) && Near(ShutterCeil(OFF), 96) && Near(ShutterCeil(0), 0),
				String.Format("going %d minute %d frame %d now frame %d; shutter THEN %.0f NOW %.0f", clock && clock.going, clock ? clock.minute : -1,
				clock ? clock.frame : -1, clock && clock.nowSelf ? clock.nowSelf.frame : -1, ShutterCeil(OFF), ShutterCeil(0)));
			// (the level's other lines are the depot's halt, stage 3's: LINE 4, FITTERS, LINE N4; PORTERS is the hill's one)
			int porters = 0;
			NightLine pl;
			for (int i = 0; i < nh.lines.Size(); i++) if (nh.lines[i].frame == 6) { porters++; pl = nh.lines[i]; }
			Check("portersPlate", porters == 1 && pl.pos.x < 1056 && pl.nowSelf && pl.nowSelf.frame == 6,
				String.Format("%d lines, %d of them PORTERS", nh.lines.Size(), porters));
			Pose(mo, -200, 3152 + OFF, 0);
		}
		// the clock going: NOW's shutter stays down however long
		if (Seg(600) && tt == 599) Check("clockGoingNowStaysDown", clock.going && Near(ShutterCeil(0), 0) && Near(ShutterCeil(OFF), 96),
			String.Format("THEN %.0f NOW %.0f after 600 tics", ShutterCeil(OFF), ShutterCeil(0)));
		// the winder (a real USE): on to 5.00, PORTERS shuts THEN; again, on to 22.00, it opens
		if (At()) UseAt(mo, -96, 3040 + OFF, 0);
		if (At()) Check("winderTo500", clock.minute == 300 && clock.going && Said("put on to 5.00") && Said("PORTERS shuts"), h.said);
		if (Seg(WAIT) && tt == WAIT - 1)
			Check("portersShutThen", Near(ShutterCeil(OFF), 0) && Near(ShutterCeil(0), 0) && clock.frame == nh.Frame(300), String.Format("THEN %.0f NOW %.0f", ShutterCeil(OFF), ShutterCeil(0)));
		if (At()) UseAt(mo, -96, 3040 + OFF, 0);
		if (At()) Check("winderTo2200", clock.minute == 1320 && Said("put on to 22.00") && Said("PORTERS opens"), h.said);
		if (Seg(WAIT) && tt == WAIT - 1)
			Check("portersOpenThenAgain", Near(ShutterCeil(OFF), 96) && Near(ShutterCeil(0), 0) && clock.frame == 15, String.Format("THEN %.0f NOW %.0f frame %d", ShutterCeil(OFF), ShutterCeil(0), clock.frame));
		// the switch: stopped at 22.00, NOW shows 22.00 and its shutter goes up; going again, down
		if (At()) UseAt(mo, -96, 3072 + OFF, 0);
		if (Seg(WAIT) && tt == WAIT - 1)
			Check("stoppedNowFollows", !clock.going && Said("stops at 22.00") && Near(ShutterCeil(0), 96) && Near(ShutterCeil(OFF), 96) && clock.nowSelf.frame == 15,
				String.Format("THEN %.0f NOW %.0f; said: %s", ShutterCeil(OFF), ShutterCeil(0), h.said));
		if (At()) UseAt(mo, -96, 3072 + OFF, 0);
		if (Seg(WAIT) && tt == WAIT - 1)
			Check("goingAgainNowDown", clock.going && Near(ShutterCeil(0), 0) && Near(ShutterCeil(OFF), 96), String.Format("THEN %.0f NOW %.0f", ShutterCeil(OFF), ShutterCeil(0)));
		// the locked doors THEN: the house's door to the knoll, the observatory's, the bridge's gate
		if (At()) UseAt(mo, -256, 2990 + OFF, 270);
		if (At()) { Check("houseDoorLockedThen", Said("Locked for the night."), h.said); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("houseDoorHoldsThen", InThen(mo) && mo.pos.y > 2960 + OFF, Where(mo)); }
		if (At()) UseAt(mo, 384, 2040 + OFF, 270);
		if (At()) { Check("observatoryLockedThen", Said("Locked for the night."), h.said); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("observatoryHoldsThen", InThen(mo) && mo.pos.y > 2000 + OFF, Where(mo)); }
		if (At()) UseAt(mo, 160, 2560 + OFF, 90);
		if (At()) { Check("gateLockedThen", Said("Locked for the night."), h.said); Keys(RUNKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("gateHoldsThen", InThen(mo) && mo.pos.y < 2592 + OFF, Where(mo)); }
		// the banks THEN, before the fall
		Banks(mo, "Standing");
		// THEN the east half is shut while the deck stands: from the west half at the deck, from the deck over its parapet
		if (At()) Run(mo, 40, 2496 + OFF, 0);
		if (Seg(40) && tt == 39) { Keys(); Check("deckIsAWallThen", mo.pos.x < 96 && mo.pos.z < -100, Where(mo)); }
		if (At()) Run(mo, 160, 2496 + OFF, 0);
		if (Seg(40) && tt == 39) { Keys(); Check("parapetHoldsThen", mo.pos.x < 224 && Near(mo.pos.z, 0), Where(mo)); }
		if (At()) Run(mo, 160, 2496 + OFF, 180);
		if (Seg(40) && tt == 39) { Keys(); Check("parapetHoldsThenWest", mo.pos.x > 96 && Near(mo.pos.z, 0), Where(mo)); }
		// NOW the east half is no trap: up its rock steps to the hillside while the deck stands
		if (At()) Pose(mo, 480, 2520, 0);
		if (Seg(200))
		{
			Vector2 goal = mo.pos.y > 2470 ? (600, 2432) : mo.pos.x < 765 ? (770, 2432) : (770, 2300);
			Vector2 d = goal - mo.pos.xy;
			mo.angle = VectorAngle(d.x, d.y);
			Keys(WALKKEY);
			if (tt == 199) { Keys(); Check("eastHalfNowNoTrap", !InThen(mo) && mo.pos.y < 2400 && Near(mo.pos.z, 0) && Near(DeckFloor(0), 0), Where(mo)); }
		}
		// company on NOW's deck when it falls: an imp, a demon, a hell knight (held: speed 0); a cacodemon over the ravine
		if (At())
		{
			imp = Put("DoomImp", 124, 2430, 90);                // (apart: bodies put down overlapping hold each other up)
			demon = Put("Demon", 180, 2480, 270);
			knight = Put("HellKnight", 150, 2560, 270);
			caco = Put("Cacodemon", 300, 2500, 180, 64);
			cacoZ = caco.pos.z;
			imp.speed = demon.speed = knight.speed = 0;
			Check("companyOnTheDeckNow", imp && demon && knight && caco && !InThen(imp));
		}
		if (Seg(5)) {}
		// the cave door before the lever: shut at both times, nobody walks in
		if (At()) Check("caveShutBothTimes", Near(CaveDoor(0), 0) && Near(CaveDoor(OFF), 0), String.Format("NOW %.0f THEN %.0f", CaveDoor(0), CaveDoor(OFF)));
		if (At()) Run(mo, -784, 2540 + OFF, 90);
		if (Seg(40) && tt == 39) { Keys(); Check("caveShutThenHolds", mo.pos.y < 2592 + OFF, Where(mo)); }
		if (At()) Run(mo, -784, 2540, 90);
		if (Seg(40) && tt == 39) { Keys(); Check("caveShutNowHolds", mo.pos.y < 2592, Where(mo)); }
		// the bridge's lever, by a real USE THEN (at the stump, beside frame 124)
		if (At()) { UseAt(mo, 64, 2384 + OFF, 180); felledAt = level.maptime; }
		if (At()) Check("leverFells", felled && felled.setting == 1 && Said("goes down"), h.said);
		if (Seg(70) && tt % 10 == 0 && tt < 69) Info(String.Format("t+%d: on NOW's deck %s %s %s", tt, Where(imp), Where(demon), Where(knight)));
		cur -= 70;
		if (Seg(70) && tt == 69)
		{
			Check("bothDecksDown", Near(DeckFloor(OFF), -120) && Near(DeckFloor(0), -120) && Near(FloorAt((100, 2496)), -120) && Near(FloorAt((220, 2496 + OFF)), -120)
				&& TexMan.GetName(level.PointInSector((160, 2496)).GetTexture(Sector.floor)) ~== "AJ28HWK" && nh.falls == 2,
				String.Format("THEN %.1f NOW %.1f falls %d", DeckFloor(OFF), DeckFloor(0), nh.falls));
			bool ok = true;
			string w = "";
			Array<Actor> them;
			them.Push(imp);
			them.Push(demon);
			them.Push(knight);
			for (int i = 0; i < them.Size(); i++)
			{
				let a = them[i];
				w = w .. " " .. Where(a);
				if (!a || a.pos.z > -100 || !a.TestMobjLocation() || !InBox(a, 96 - 32, 2400 - 32, 224 + 32, 2592 + 32)) ok = false;
			}
			Check("deckCompanyInTheRavine", ok, w);
			Check("cacoFliesOn", caco && caco.health > 0 && caco.pos.z > cacoZ - 24, Where(caco));
		}
		if (At()) UseAt(mo, 64, 2384 + OFF, 180);
		if (At()) Check("leverOnce", felled.setting == 1 && felled.refused == 1 && Said("down for good"), h.said);
		// after the fall: the banks THEN still hold; where the deck was he drops into the ravine
		Banks(mo, "Felled");
		if (At()) Run(mo, 160, 2340 + OFF, 90);
		if (Seg(40) && tt == 39) { Keys(); Check("dropsWhereTheDeckWas", InThen(mo) && mo.pos.y > 2400 + OFF && mo.pos.z < -100, Where(mo)); }
		// THEN the east half over the wreck: from the west half
		if (At()) Run(mo, 40, 2496 + OFF, 0);
		if (Seg(40) && tt == 39) { Keys(); Check("overTheWreckThen", mo.pos.x > 224 && mo.pos.z < -100, Where(mo)); }
		// the cave's lever in the transit house THEN: the bolt drawn at both times; once
		if (At()) UseAt(mo, -420, 3120 + OFF, 180);
		if (Seg(WAIT) && tt == WAIT - 1) Check("caveOpenBothTimes", bolt && bolt.setting == 1 && CaveDoor(0) > 90 && CaveDoor(OFF) > 90,
			String.Format("NOW %.0f THEN %.0f", CaveDoor(0), CaveDoor(OFF)));
		if (At()) UseAt(mo, -420, 3120 + OFF, 180);
		if (At()) Check("caveLeverOnce", bolt.setting == 1 && bolt.refused == 1, String.Format("refused %d", bolt.refused));
		if (At()) Run(mo, -784, 2540 + OFF, 90);
		if (Seg(60) && tt == 59) { Keys(); Check("intoTheStoreThen", InThen(mo) && mo.pos.y > 2690 + OFF && level.found_secrets == 1 && level.total_secrets == 3,
			Where(mo) .. String.Format("; secrets %d of %d", level.found_secrets, level.total_secrets)); }
		if (At()) Run(mo, -784, 2540, 90);
		if (Seg(60) && tt == 59) { Keys(); Check("intoTheCaveNow", !InThen(mo) && mo.pos.y > 2690 && level.found_secrets == 1, Where(mo)); }
		// a monster killed THEN on the hillside: its old corpse NOW lies on the hillside's ground
		if (At()) { deadImp = Put("DoomImp", -200, 2150 + OFF, 90); deadImp.DamageMobj(null, null, 100000, 'None', DMG_FORCED); }
		if (Seg(10) && tt == 9)
		{
			AjarThenCorpse c = null;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && th.corpses[i].who == deadImp && th.corpses[i].at == AjarThen.T_NOW) c = th.corpses[i];
			Check("oldCorpseNowOnTheGround", c && Near(c.pos.x, -200, 2) && Near(c.pos.y, 2150, 2) && Near(c.pos.z, FloorAt(c.pos.xy)) && Near(c.pos.z, 0),
				c ? String.Format("(%.1f,%.1f,%.1f)", c.pos.x, c.pos.y, c.pos.z) : "none");
		}
		if (At()) Done();
	}

	// === MODE=8: views (tools/smoke_MAP28_8.cfg shoots at 70 n where a view is named; a slot of its own between) ======
	void View(Actor mo, string what, Vector2 p, double ang, double pitch = 0)
	{
		Pose(mo, p.x, p.y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			View(mo, "the 13th's west doorway: the new lamp by it", (-128 + 300, 3584 + 384 + OFF), 180, 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the covered way THEN, lit, south to the transit house's north door", (-256, 3600 + OFF), 270, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the stop THEN: the clock at 23.45, its winder and switch, PORTERS' bay open, its plate", (-400, 3240 + OFF), 340, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the transit house THEN: the windows onto the knoll, the door locked for the night", (-300, 3160 + OFF), 255, 0);
		if (Seg(69)) {}
		if (At()) { HangIn(clocked, 123); View(mo, "the clocked door in 123: through it, NOW's shutter, down (its back)", (-150, 3152 + OFF), 0, 0); }
		if (Seg(69)) {}
		if (At()) { nh.Work(stopper, mo); Pose(mo, -300, 3100 + OFF, 0); }          // (no view: the shutter NOW goes up)
		if (Seg(69)) {}
		if (At()) View(mo, "the clock stopped: through the leaf in 123, NOW's house (the shutter up)", (-150, 3152 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the transit house NOW, forty years on: the bay, the clock at 23.45", (-300, 3200), 330, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the knoll NOW toward the deck", (-200, 2900), 320, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the deck NOW with its company, from the knoll", (160, 2760), 270, 0);
		if (Seg(69)) {}
		if (At())
		{
			let it = ThinkerIterator.Create("Actor");          // (the deck's company out of the way: seen in the view before)
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster && InBox(a, 0, 2200, 300, 2600)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
			View(mo, "the stump and frame 104 NOW, from the deck's end", (180, 2330), 180, 0);
		}
		if (Seg(69)) {}
		if (At()) { HangIn(clocked, 104); View(mo, "THEN: the leaf in 124, the bridge's lever beside it", (120, 2336 + OFF), 180, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the deck standing THEN, from the ravine's west half: its side, the trestle (new timber)", (-190, 2450 + OFF), 15, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "the deck standing NOW, from the ravine's east half: its side, the trestle (forty years grey)", (420, 2540), 195, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "the fall seen THEN from the hillside (the lever pulled 12 tics after this pose)", (160, 2200 + OFF), 90, 8);
		if (Seg(69) && tt == 12) th.SetCause(felled, 1, mo);
		if (At()) View(mo, "the wreck THEN, the rails along both banks", (160, 2380 + OFF), 90, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "the wreck NOW, forty years in the ravine", (160, 2380), 90, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "the south bank THEN, railed, east to the gap where the deck was", (-300, 2370 + OFF), 10, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the east half NOW: its rock steps up to the hillside", (380, 2540), 340, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the west steps THEN, up to the hillside", (-560, 2470 + OFF), 170, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the cave door THEN, bolted", (-784, 2480 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) { th.SetCause(bolt, 1, mo); Pose(mo, -300, 3100 + OFF, 0); }      // (no view: the bolt drawn)
		if (Seg(69)) {}
		if (At()) View(mo, "the cave door THEN, open: the porters' store", (-784, 2480 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the porters' store THEN: the shelves and the supplies", (-784, 2630 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the cave NOW, forty years on", (-784, 2630), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the cave door NOW, open", (-784, 2480), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road's mouth THEN, at the ravine's east end", (600, 2496 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN, one tunnel on past x 1056 to the drop into the back lane", (830, 2496 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the wreck THEN from the ravine's west half: the bridge down, the way across it, the lamps", (-120, 2480 + OFF), 0, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "the stream THEN from the wreck's east side: out of the pool, along the north side to the portal", (236, 2470 + OFF), 8, 2);
		if (Seg(69)) {}
		if (At()) View(mo, "the portal THEN, close: the dressed stone round the mouth, the plate DEPOT, the lamp", (620, 2480 + OFF), 0, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from its mouth: the walkway, the stream along the north wall, the fittings", (812, 2470 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from its middle, east to the drop", (1130, 2470 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from its middle, west to the ravine", (1130, 2470 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the squeeze stair's top squeeze THEN, from the walkway", (1208, 2496 + OFF), 270, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from above the drop, back west", (1424, 2470 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the wreck NOW from the ravine's floor: the old deck's planks, rotten", (330, 2440), 165, 12);
		if (Seg(69)) {}
		if (At()) View(mo, "the east steps NOW, rock, up to the hillside", (470, 2585), 318, -6);
		if (Seg(69)) {}
		if (At()) { Unhang(); h.carried = null; View(mo, "the hillside THEN: the observatory's back, its windows lit, its door under the porch", (650, 2330 + OFF), 215, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the hillside NOW: the observatory's back by day, its door nailed up", (650, 2330), 215, 0);
		if (Seg(69)) {}
		if (At()) Done();
	}
}
