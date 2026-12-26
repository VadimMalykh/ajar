// MAP28, stage 2: the hill's checks (tools/map_return_hill.py; map28hill.zs; night.zs the stop, the line and the deck;
// PLAN.md, "MAP28, stage 2: the hill, as built"). MAP=MAP28 MODE=n tools/smoke.sh. The walk over the hill is MODE 3's
// (map28test.zs, Hill); here:
//   7 the edges: the clock going (NOW's shutter stays down however long), no winder at the stop (2026-12-08), the switch
//     (NOW follows the stopped clock; its words name PORTERS), the leaf's words at a line whose other time is shut
//     (PORTERS NOW, FITTERS THEN), the locked doors THEN (the house's, the gate, the
//     observatory's) and their words, the banks THEN by scripted runs (both banks, before and after the fall), the east
//     half THEN shut while the deck stands, the east half NOW not a trap, the barrier THEN (its words, it holds), the
//     house's door to the knoll NOW (out empty-handed, shut behind him, opened from the knoll), the blasting box (the
//     plunger down, the charges at THEN's deck, the fall with company on NOW's deck, no harm at the box, once), the cave
//     door (shut without the lever, open at both times with it; its words THEN and NOW), the store's secret, a monster
//     killed THEN on the hillside (its old corpse NOW on the ground)
//   8 views (tools/smoke_MAP28_8.cfg shoots at 70 n where a view is named)
//   90 the hill's pictures paired with MAP07's (tools/board28_pairs.sh)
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
	Map28Blast blast;
	Map28Bolt bolt;
	int viewN;
	Map28Hoist hoist;

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (k == 7 || k == 8 || k == 16 || k == 90) && level.mapname ~== "MAP28"; }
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
	// the cave door's opening: from its floor to the lowest solid 3D floor over it (its leaf; since 2026-12-09 the door's
	// sector is open to the sky over the bank and its leaf a 3D floor whose control sector the bolt moves)
	double CaveDoor(double dy)
	{
		Vector2 p = (-784, 2600 + dy);
		Sector s = level.PointInSector(p);
		double f = s.floorplane.ZAtPoint(p), c = s.ceilingplane.ZAtPoint(p);
		for (int i = 0; i < s.Get3DFloorCount(); i++)
		{
			let ff = s.Get3DFloor(i);
			if (!(ff.flags & F3DFloor.FF_SOLID)) continue;
			double b = ff.bottom.ZAtPoint(p);
			if (b > f - 0.5) c = min(c, b);
		}
		return c - f;
	}
	double KnollDoor() { return CeilAt((-256, 2952)) - FloorAt((-256, 2952)); }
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
			let hi = ThinkerIterator.Create("Map28Hoist");
			hoist = Map28Hoist(hi.Next());
			felled = NightFelled(th.FindCause(2910));
			bolt = Map28Bolt(th.FindCause(2905));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.player.health = mo.health = 1000;
			Info(String.Format("hill: clock %d winder %d switch %d felled %d bolt %d clocked %d decks %d lines %d", clock != null, winder != null,
				stopper != null, felled != null, bolt != null, clocked != null, nh.decks.Size(), nh.lines.Size()));
		}
		cur = 2;
		if (finished) { Keys(); return; }
		StepTick(mo);
		HoistWatch();
		if (mode == 7) Edges(mo);
		else if (mode == 8) Views(mo);
		else if (mode == 16) { GoodsCellar(mo); if (At()) Done(); }
		else if (mode == 90) Pairs28(mo);
		Drive(mo);
	}

	// === MODE=7: the edges ===========================================================================================
	// a scripted run: from p facing ang, at a run for n tics; where it ends
	void Run(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(RUNKEY); }
	const RUN_TICS = 45;
	static const int SOUTH_X[] = { -700, -400, -150, 76, 300, 560, 760 };     // the south bank (the hillside), y 2400
	// (76 on the porch beside frame 124: the porch plain since 2026-12-09, the box on the hillside x 88..112, y 2132..2156)
	static const int NORTH_X[] = { -440, -200, 40, 260, 380 };                 // the north bank (the knoll), y 2592
	int offRuns, offFails;           // Court(): the runs off the court's steps
	string offWhere;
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

	// Vadim's notes of 2026-12-09 (tools/map_return_hill.py court(), garden(), BOX, BOARD_AT): MAP07's court in place of
	// the garden wall, walked into from the hillside; the steps climbed at both times (2026-12-25) up to the gate at their
	// head (y 1728, on the landing's 160), which holds and says its words from the top step (THEN locked for the night, NOW
	// rusted shut); a run off the steps' open side from every step, five headings, at both times, ends on the court's or
	// the hillside's ground; the rail beside the first step holds; the stile's door says its words (THEN locked, NOW nailed
	// shut) and holds; the blasting box at its new place (THEN live, its cable to the deck; NOW rusted, its words; the
	// porch plain); NOW the barrier's notice fallen at the deck's south end, where the barrier stands THEN (two wall
	// sprites back to back, its face to the hillside), nothing at the knoll end at either time, and nothing THEN
	const BOX_X = 100;               // where he pushes the box: at its north side (the box x 88..112, y 2132..2156)
	const BOX_Y = 2180;
	Map28Board Board(int kind)
	{
		let it = ThinkerIterator.Create("Map28Board");
		Map28Board b;
		while (b = Map28Board(it.Next())) if (b.args[0] == kind) return b;
		return null;
	}
	string Tex(Vector2 p) { return TexMan.GetName(level.PointInSector(p).GetTexture(Sector.floor)); }
	void Court(Actor mo)
	{
		// into the court from the hillside, at both times
		if (At()) Pose(mo, -700, 2120 + OFF, 270);
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39) { Keys(); Check("intoTheCourtThen", InThen(mo) && InBox(mo, -992, 1696 + OFF, -400, 2000 + OFF) && Near(mo.pos.z, 0), Where(mo)); }
		if (At()) Pose(mo, -700, 2120, 270);
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39) { Keys(); Check("intoTheCourtNow", !InThen(mo) && InBox(mo, -992, 1696, -400, 2000) && Near(mo.pos.z, 0), Where(mo)); }
		// up the steps at a run from the court, held by the gate at their head on the top step; its words from there
		if (At()) Run(mo, -432, 2030 + OFF, 270);
		if (Seg(60) && tt == 59) { Keys(); Check("stepsGateHoldsThen", InThen(mo) && InBox(mo, -448, 1728 + OFF + 15, -416, 1760 + OFF) && Near(mo.pos.z, 160), Where(mo)); h.said = ""; PressUse(mo); }
		if (At()) Check("stepsGateLockedThen", h.said == "Locked for the night.", h.said);
		if (At()) Run(mo, -432, 2030, 270);
		if (Seg(60) && tt == 59) { Keys(); Check("stepsGateHoldsNow", !InThen(mo) && InBox(mo, -448, 1728 + 15, -416, 1760) && Near(mo.pos.z, 160), Where(mo)); h.said = ""; PressUse(mo); }
		if (At()) Check("stepsGateRustedNow", h.said == "The gate is rusted shut.", h.said);
		for (int k = 0; k < 2; k++)
		{
			double o = k ? 0 : OFF;
			if (At()) { offRuns = 0; offFails = 0; offWhere = ""; }
			for (int i = 0; i < 8; i++) for (int a = 0; a < 5; a++)
			{
				if (At()) Run(mo, -432, 1968 - 32 * i + o, 140 + 20 * a);
				if (Seg(RUN_TICS) && tt == RUN_TICS - 1)
				{
					Keys();
					offRuns++;
					// the ground he could reach before: the court and the hillside north of it, at 0 (their box's walls); or
					// still on the steps at a step's own height (the first one's rail holds him)
					if (InBox(mo, -464, 1728 + o, -400, 1984 + o) && Near(mo.pos.z, FloorAt(mo.pos.xy))) continue;
					if (InThen(mo) == (k == 0) && InBox(mo, -992 + 15, 1696 + o + 15, -400, 2400 + o) && Near(mo.pos.z, 0) && !InBox(mo, -480, 1696 + o, -400, 1984 + o)) continue;
					offFails++;
					offWhere = offWhere .. String.Format(" step %d at %d: %s;", i + 1, 140 + 20 * a, Where(mo));
				}
			}
			if (At()) Check(k ? "offTheStepsNow" : "offTheStepsThen", offRuns == 40 && offFails == 0, String.Format("%d runs%s", offRuns, offWhere));
		}
		// beside the first step (20 up, the only one stepped onto from the court): MAP07's rail
		if (At()) Run(mo, -540, 1968, 0);
		if (Seg(30) && tt == 29) { Keys(); Check("stepsSideHolds", mo.pos.x < -464 - 15 && Near(mo.pos.z, 0), Where(mo)); }
		// the stile's door in the west wall: its words at each time; nobody goes into its recess
		if (At()) UseAt(mo, -960, 1824 + OFF, 180);
		if (At()) { Check("stileLockedThen", h.said == "Locked for the night.", h.said); Run(mo, -940, 1824 + OFF, 180); }
		if (Seg(30) && tt == 29) { Keys(); Check("stileHoldsThen", InThen(mo) && mo.pos.x > -992 + 15, Where(mo)); }
		if (At()) UseAt(mo, -960, 1824, 180);
		if (At()) { Check("stileNailedNow", h.said == "The door is nailed shut.", h.said); Run(mo, -940, 1824, 180); }
		if (Seg(30) && tt == 29) { Keys(); Check("stileHoldsNow", !InThen(mo) && mo.pos.x > -992 + 15, Where(mo)); }
		// the blasting box at its new place: THEN its top and its cable to the deck's corner, the porch plain; NOW the
		// same box rusted, no cable, no plunger NOW, its words
		if (At())
		{
			let fb = Map28Blast(felled);
			Actor pl = null;
			if (fb) pl = fb.plunger;
			Check("boxAtItsPlace", Near(FloorAt((100, 2144 + OFF)), 20) && Tex((100, 2144 + OFF)) ~== "AJ28HBT" && Tex((100, 2300 + OFF)) ~== "AJ28HWR"
				&& Tex((100, 2396 + OFF)) ~== "AJ28HWR" && Near(FloorAt((44, 2384 + OFF)), 0) && Tex((44, 2384 + OFF)) ~== "AJGRASS"
				&& Near(FloorAt((100, 2144)), 20) && Tex((100, 2144)) ~== "AJ28HBU" && !(Tex((100, 2300)) ~== "AJ28HWR")
				&& pl && InThen(pl) && Near(pl.pos.x, 100) && Near(pl.pos.y, 2144 + OFF) && Near(pl.pos.z, 20),
				String.Format("THEN top %.0f %s, cable %s %s, porch %.0f %s; NOW top %.0f %s, cable? %s; plunger %s", FloorAt((100, 2144 + OFF)),
				Tex((100, 2144 + OFF)), Tex((100, 2300 + OFF)), Tex((100, 2396 + OFF)), FloorAt((44, 2384 + OFF)), Tex((44, 2384 + OFF)),
				FloorAt((100, 2144)), Tex((100, 2144)), Tex((100, 2300)), Where(pl)));
		}
		if (At()) UseAt(mo, BOX_X, BOX_Y, 270);
		if (At())
		{
			int pls = 0;
			let pi = ThinkerIterator.Create("Map28Plunger");
			Actor p;
			while (p = Actor(pi.Next())) if (!InThen(p)) pls++;
			Check("boxRustedNow", h.said == "The blasting box is rusted through." && pls == 0 && !Map28Blast(felled).pushed,
				String.Format("plungers NOW %d; said: %s", pls, h.said));
			Run(mo, BOX_X, BOX_Y, 270);
		}
		if (Seg(20) && tt == 19) { Keys(); Check("boxIsABodyNow", mo.pos.y > 2156 + 15 && Near(mo.pos.z, 0), Where(mo)); }
		// the notice at one end, both times (Vadim, 2026-12-09: "Still demolition sign on the wrong side of the bridge in
		// the future."): NOW its board fallen at the deck's south end beside a post of THEN's barrier (its line's east or
		// west end), on the hillside (south of y 2400), its face to the south; no board north of the deck's knoll end
		// (y 2592) at either time, none THEN at all
		if (At())
		{
			Map28Board c = Board(0), d = Board(1);
			bool south = c && d;
			for (int k = 0; k < 2 && south; k++)
			{
				Map28Board bb = k ? d : c;
				double ex = min(abs(bb.pos.x - 104), abs(bb.pos.x - 216));
				if (InThen(bb) || bb.bInvisible || ex > 80 || bb.pos.y >= 2400 || bb.pos.y < 2400 - 40) south = false;
			}
			Check("boardAtTheSouthEnd", south && c.frame == 0 && d.frame == 1 && Near(c.angle, 270) && Near(d.angle, 90) && c.pos.y < d.pos.y,
				String.Format("NOW face %s angle %.0f frame %d; back %s angle %.0f frame %d", Where(c), c ? c.angle : -1, c ? c.frame : -1,
				Where(d), d ? d.angle : -1, d ? d.frame : -1));
			int north = 0, nThen = 0, nAll = 0;
			let it = ThinkerIterator.Create("Map28Board");
			Map28Board b;
			while (b = Map28Board(it.Next()))
			{
				nAll++;
				if (InThen(b)) nThen++;
				if (b.pos.y - (InThen(b) ? OFF : 0) > 2592) north++;
			}
			Check("noBoardAtTheKnollEnd", north == 0 && nThen == 0 && nAll == 2, String.Format("%d boards: %d north of 2592, %d THEN", nAll, north, nThen));
		}
	}

	Actor imp, demon, knight, caco, deadImp;
	int leafSays0;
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
		// no winder at the stop (Vadim, 2026-12-08: NOW's shutter follows only a stopped clock; the works halt keeps its
		// winder, MODE 10 winds it): the stop switch alone, centred under the clock
		if (At()) Check("noWinderAtTheStop", !winder && stopper && Near(stopper.pos.y, 3056 + OFF, 1), String.Format("winder %d, switch at y %.0f", winder != null, stopper ? stopper.pos.y : 0));
		// the switch (a real USE): stopped at 23.45, NOW shows 23.45 and its shutter goes up; going again, down; each time
		// the words say what it does to PORTERS forty years on
		if (At()) UseAt(mo, -96, 3056 + OFF, 0);
		if (Seg(WAIT) && tt == WAIT - 1)
			Check("stoppedNowFollows", !clock.going && h.said == "The clock stops at 23.45.\nForty years on, it still shows 23.45: PORTERS opens there."
				&& Near(ShutterCeil(0), 96) && Near(ShutterCeil(OFF), 96) && clock.nowSelf.frame == nh.Frame(1425),
				String.Format("THEN %.0f NOW %.0f; said: %s", ShutterCeil(OFF), ShutterCeil(0), h.said));
		if (At()) UseAt(mo, -96, 3056 + OFF, 0);
		if (Seg(WAIT) && tt == WAIT - 1)
			Check("goingAgainNowDown", clock.going && h.said == "The clock goes again.\nForty years on, it stands at 11.45: PORTERS shuts there."
				&& Near(ShutterCeil(0), 0) && Near(ShutterCeil(OFF), 96), String.Format("THEN %.0f NOW %.0f; said: %s", ShutterCeil(OFF), ShutterCeil(0), h.said));
		// at the leaf THEN, NOW's shutter down: he is told why the walk stops there (not more than once in 140 tics)
		if (At()) { HangIn(clocked, 123); Pose(mo, -96, 3152 + OFF, 0); h.said = ""; leafSays0 = nh.leafSays; Keys(WALKKEY); }
		if (Seg(40) && tt == 39)
		{
			Keys();
			Check("leafSaysPortersShutNow", InThen(mo) && mo.pos.x > -48 && h.said == "Forty years on, PORTERS is shut:\nthe clock there stands at 11.45." && nh.leafSays == leafSays0 + 1,
				Where(mo) .. String.Format("; said %d times: %s", nh.leafSays - leafSays0, h.said));
		}
		// the other way round, from NOW into a shut THEN: the works halt's FITTERS, up NOW (11.45), down THEN (23.45)
		if (At()) Pose(mo, 2190, 3376, 0);                   // (away from 123's leaf: the words come at most once in 140
		if (Seg(140)) {}                                     // tics, and standing there THEN they would come again)
		if (At()) { HangIn(clocked, 105); Pose(mo, 2190, 3376, 0); h.said = ""; leafSays0 = nh.leafSays; Keys(WALKKEY); }
		if (Seg(40) && tt == 39)
		{
			Keys();
			Check("leafSaysFittersShutThen", !InThen(mo) && mo.pos.x > 2240 && h.said == "Forty years back, FITTERS is shut:\nthe clock there stands at 23.45." && nh.leafSays == leafSays0 + 1,
				Where(mo) .. String.Format("; said %d times: %s", nh.leafSays - leafSays0, h.said));
			Unhang();
			h.carried = null;
		}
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
		// the barrier across the deck's south end THEN (2026-12-08): its words, and it holds him on the hillside
		if (At()) UseAt(mo, 160, 2370 + OFF, 90);
		if (At()) { Check("barrierCondemnedThen", h.said == "The footbridge is condemned.\nIt is wired to be blown on the 16th.", h.said); Run(mo, 160, 2330 + OFF, 90); }
		if (Seg(40) && tt == 39) { Keys(); Check("barrierHoldsThen", InThen(mo) && mo.pos.y < 2400 + OFF && Near(mo.pos.z, 0), Where(mo)); }
		// the house's door to the knoll NOW (2026-12-08: MAP07's locks shut him out): out with empty hands while the
		// clocked door hangs in 103, the door shuts behind him, a USE from the knoll opens it, he is back in the house
		if (At()) { HangIn(clocked, 103); h.carried = null; UseAt(mo, -256, 2990, 270); Keys(WALKKEY); }
		if (Seg(60) && tt == 59) { Keys(); Check("outOnTheKnollNowEmptyHanded", !InThen(mo) && mo.pos.y < 2944 - 16 && !h.carried && clocked.frame == F(103), Where(mo)); }
		if (At()) Pose(mo, -256, 2900, 90);                  // (on the knoll, before the door)
		if (Seg(200) && tt == 199) Check("knollDoorShutBehindHim", KnollDoor() < 1, String.Format("its opening %.0f", KnollDoor()));
		if (At()) { mo.angle = 90; h.said = ""; PressUse(mo); }
		if (Seg(40) && tt == 39) Check("knollDoorOpensFromTheKnoll", KnollDoor() > 64 && h.said == "", String.Format("its opening %.0f; said: %s", KnollDoor(), h.said));
		if (At()) Keys(WALKKEY);
		if (Seg(50) && tt == 49) { Keys(); Check("backInTheHouseNow", !InThen(mo) && InBox(mo, -448, 2960, -64, 3280), Where(mo)); Unhang(); h.carried = null; }
		Court(mo);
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
		// the blasting box, by a real USE THEN (on the hillside south of the deck's west parapet since Vadim's note of
		// 2026-12-09; it stood on the porch beside frame 124): the plunger goes down, half a second on the charges go off
		// along THEN's deck, with the first both decks go and the barrier with them; he stands at the box's north side
		// on its cable, without god mode: no harm
		if (At())
		{
			blast = Map28Blast(felled);
			mo.player.cheats &= ~CF_GODMODE;
			mo.player.health = mo.health = 100;
			UseAt(mo, BOX_X, BOX_Y + OFF, 270);
			felledAt = level.maptime;
		}
		if (At()) Check("plungerDown", blast && blast.pushed && blast.setting == 0 && blast.plunger && blast.plunger.frame == 1 && h.said == "",
			String.Format("blast %d pushed %d setting %d plunger frame %d; said: %s", blast != null, blast && blast.pushed, blast ? blast.setting : -1,
			blast && blast.plunger ? blast.plunger.frame : -1, h.said));
		if (Seg(20) && tt == 19)
		{
			int booms = 0, boomsThen = 0;
			let bi = ThinkerIterator.Create("Map28Boom");
			Actor b;
			while (b = Actor(bi.Next())) { booms++; if (InThen(b) && b.pos.x > 90 && b.pos.x < 230 && b.pos.y >= 2400 + OFF && b.pos.y <= 2592 + OFF) boomsThen++; }
			Line bl = blast.barrier;
			Check("blastFells", blast.setting == 1 && h.said == "The bridge goes down.\nForty years on, it is long gone." && booms > 0 && booms == boomsThen
				&& bl && !(bl.flags & Line.ML_BLOCKING) && !bl.sidedef[0].GetTexture(Side.mid).IsValid() && !bl.sidedef[1].GetTexture(Side.mid).IsValid() && !bl.special,
				String.Format("setting %d fired at +%d; %d explosions, %d at THEN's deck; barrier blocking %d special %d; said: %s", blast.setting,
				blast.firedAt - felledAt, booms, boomsThen, bl && (bl.flags & Line.ML_BLOCKING), bl ? bl.special : -1, h.said));
			// what was blown away on the 13th does not lie there forty years on: NOW's fallen notice goes with the barrier
			Map28Board c = Board(0), d = Board(1);
			Check("boardGoesWithTheBridge", (!c || c.bInvisible) && (!d || d.bInvisible) && blast.setting == 1,
				String.Format("NOW face %s %s, back %s %s", Where(c), c && c.bInvisible ? "hidden" : "shown", Where(d), d && d.bInvisible ? "hidden" : "shown"));
		}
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
				if (!a || a.pos.z > -96 || !a.TestMobjLocation() || !InBox(a, 96 - 32, 2400 - 32, 224 + 32, 2592 + 32)) ok = false;
			}
			Check("deckCompanyInTheRavine", ok, w);
			Check("cacoFliesOn", caco && caco.health > 0 && caco.pos.z > cacoZ - 24, Where(caco));
		}
		if (At())
		{
			Check("noHarmAtTheBox", mo.health == 100 && blast.shots == 6 && InBox(mo, BOX_X - 6, BOX_Y - 6 + OFF, BOX_X + 6, BOX_Y + 6 + OFF),
				String.Format("health %d, %d charges; %s", mo.health, blast.shots, Where(mo)));
			mo.player.cheats |= CF_GODMODE;
			mo.player.health = mo.health = 1000;
		}
		if (At()) UseAt(mo, BOX_X, BOX_Y + OFF, 270);
		if (At()) Check("plungerOnce", blast.setting == 1 && blast.refused == 1 && blast.shots == 6
			&& h.said == "The charges are spent.\nNothing raises the bridge again.", h.said);
		// after the fall: the banks THEN still hold; where the deck was he drops into the ravine
		Banks(mo, "Felled");
		if (At()) Run(mo, 160, 2340 + OFF, 90);         // (through where the barrier stood)
		if (Seg(40) && tt == 39) { Keys(); Check("dropsWhereTheDeckWas", InThen(mo) && mo.pos.y > 2400 + OFF && mo.pos.z < -100, Where(mo)); }
		// THEN the east half over the wreck: from the west half
		if (At()) Run(mo, 40, 2496 + OFF, 0);
		if (Seg(40) && tt == 39) { Keys(); Check("overTheWreckThen", mo.pos.x > 224 && mo.pos.z < -100, Where(mo)); }
		// the cave's lever in the transit house THEN: the bolt drawn at both times; once
		if (At()) UseAt(mo, -420, 3120, 180);            // NOW first: rusted solid, nothing moves
		if (At()) Check("caveLeverRustedNow", h.said == "The lever is rusted solid." && bolt && bolt.setting == 0, h.said);
		if (At()) UseAt(mo, -420, 3120 + OFF, 180);
		if (Seg(WAIT) && tt == WAIT - 1) Check("caveOpenBothTimes", bolt && bolt.setting == 1 && CaveDoor(0) > 90 && CaveDoor(OFF) > 90
			&& h.said == "A bolt is drawn, somewhere below.\nThe porters' store, down in the ravine.",
			String.Format("NOW %.0f THEN %.0f; said: %s", CaveDoor(0), CaveDoor(OFF), h.said));
		if (At()) UseAt(mo, -420, 3120 + OFF, 180);
		if (At()) Check("caveLeverOnce", bolt.setting == 1 && bolt.refused == 1 && h.said == "The bolt is drawn already.", String.Format("refused %d; said: %s", bolt.refused, h.said));
		if (At()) Run(mo, -784, 2540 + OFF, 90);
		if (Seg(60) && tt == 59) { Keys(); Check("intoTheStoreThen", InThen(mo) && mo.pos.y > 2690 + OFF && level.found_secrets == 1 && level.total_secrets == 2,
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
		GoodsCellar(mo);
		if (At()) Done();
	}

	// === the goods cellar on the low road (tools/map_return_hill.py cellar(); map28hill.zs Map28Hoist): MODE 7's last part;
	// MODE 16 alone. The car THEN (frame 129) and its wreck NOW (109) are one tag: they rise and sink as one. NOW's coordinates
	// (THEN y + 4096): the landing x 944..1056, y 2960..3136 (and x 784..944 south of the shaft), the sill x 880..944, y
	// 3040..3104 (a 3D floor at -144..-128 over the car's home bay), the car's mouth x 880, its recess x 864..880; the cellar
	// floor -256; the gate across the road at y 3208 (x 1056..1152); NOW the fall x 944..1056, y 3008..3248 (north, down)
	const CAR_TOP = -128;
	const CAR_HOME = -256;
	const DWELL = 280;
	const GATE_Y = 3208;
	double CarAt(double dy) { return FloorAt((872, 3072 + dy)); }
	bool CarAtBoth(double z) { return Near(CarAt(OFF), z) && Near(CarAt(0), z); }
	void PoseZ(Actor mo, double x, double y, double z, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, z), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	// a walk through a hung door: forward until the walk jumps (he has come out of the other frame), then still
	Vector2 crossFrom;
	bool crossing, crossed;
	void StepThrough(Actor mo) { crossFrom = mo.pos.xy; crossing = true; crossed = false; Keys(WALKKEY); }
	void StepTick(Actor mo)
	{
		if (!crossing) return;
		if ((mo.pos.xy - crossFrom).Length() > 40) { crossing = false; crossed = true; Keys(); mo.vel = (0, 0, 0); return; }
		crossFrom = mo.pos.xy;
	}
	// a walk toward p (each tic of a segment): still within 10 of it
	void Go(Actor mo, Vector2 p)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < 10) { Keys(); mo.vel.xy = (0, 0); return; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.pitch = 0;
		Keys(d.Length() < 40 ? 0x0a00 : WALKKEY);
	}
	// the hoist's moves, watched every tic: when it last came to stand at the landing and when it last left it
	int carUpAt, carLeftAt, hoistState;
	void HoistWatch()
	{
		if (!hoist) return;
		int st = hoist.Up() ? 1 : hoist.Home() ? 2 : 0;
		if (st == 1 && hoistState != 1) carUpAt = tic;
		if (st != 1 && hoistState == 1) carLeftAt = tic;
		hoistState = st;
	}
	string FrameName(AjarFrame f) { return !f ? "-" : f == F(129) ? "129" : f == F(109) ? "109" : "another"; }
	string Car()
	{
		return String.Format("car THEN %.0f NOW %.0f, moving %d; frames 129 at %.0f, 109 at %.0f; C in %s at %.0f, its shadow in %s at %.0f; carried %s",
			CarAt(OFF), CarAt(0), hoist && hoist.Moving(), F(129) ? F(129).pos.z : -999, F(109) ? F(109).pos.z : -999, FrameName(clocked.frame),
			clocked.pos.z, FrameName(shadow.frame), shadow.pos.z, h.carried ? h.carried.Label() : "-");
	}
	bool OnSill(Actor a, double dy) { return InBox(a, 880 - 17, 3040 + dy, 944, 3104 + dy) && Near(a.pos.z, CAR_TOP); }
	Actor cellarImp;
	void GoodsCellar(Actor mo)
	{
		if (At())
		{
			Info("the goods cellar: " .. Car());
			Check("hoistAtHomeAtTheStart", hoist && hoist.Home() && CarAtBoth(CAR_HOME) && F(129) && F(109) && Near(F(129).pos.z, CAR_HOME)
				&& Near(F(109).pos.z, CAR_HOME), Car());
			if (clocked.frame) Unhang();
			h.carried = clocked;
			// NOW's company in the cellar and on the fall out of the way (the checks are of the hoist, not a fight; MODE 8
			// shows them, MODE 3 kills them as the walk does the hill's)
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster && InBox(a, 600, 2950, 1160, 3460)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
			Info(String.Format("the goods cellar: NOW's company there taken out by script (%d)", gone.Size()));
		}
		// THEN no way from the landing down to the cellar, the car at home: off the sill west (the car's mouth shut), north
		// (the way under the sill: its roof is the sill's underside), from the window strip (the grille), beside the sill
		// (the shaft's edge)
		if (At()) { PoseZ(mo, 920, 3072 + OFF, CAR_TOP, 180); Keys(RUNKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("sillWestCarHome", InThen(mo) && OnSill(mo, OFF) && mo.pos.x > 880 + 14, Where(mo)); }
		if (At()) { PoseZ(mo, 912, 3072 + OFF, CAR_TOP, 90); Keys(RUNKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("sillNorthIsAWall", InThen(mo) && OnSill(mo, OFF) && mo.pos.y < 3104 - 14 + OFF, Where(mo)); }
		if (At()) { PoseZ(mo, 832, 2980 + OFF, CAR_TOP, 90); Keys(RUNKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("windowGrilleHolds", InThen(mo) && Near(mo.pos.z, CAR_TOP) && mo.pos.y < 3016 - 14 + OFF, Where(mo)); }
		if (At()) { PoseZ(mo, 912, 3028 + OFF, CAR_TOP, 180); Keys(RUNKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("shaftEdgeHoldsCarHome", InThen(mo) && Near(mo.pos.z, CAR_TOP) && mo.pos.x > 880 + 14, Where(mo)); }
		// hands do not reach down to the car at home from the sill: neither hang the door in hand nor take one down
		if (At()) { PoseZ(mo, 900, 3072 + OFF, CAR_TOP, 180); h.said = ""; PressUse(mo); }
		if (At()) Check("noHangingIntoTheCarBelow", h.carried == clocked && !clocked.frame, Car() .. "; said: " .. h.said);
		if (At()) { HangIn(clocked, 129); PoseZ(mo, 900, 3072 + OFF, CAR_TOP, 180); h.said = ""; PressUse(mo); }
		if (At()) { Check("noTakingFromTheCarBelow", !h.carried && clocked.frame == F(129), Car() .. "; said: " .. h.said); Unhang(); }
		// the call: up to the landing, refused while it moves, "here" while it stands there
		if (At()) { UseAt(mo, 992, 3110 + OFF, 90); Check("hoistCalled", hoist.calls == 1 && hoist.Moving(), Car()); }
		if (Seg(10) && tt == 9) { UseAt(mo, 992, 3110 + OFF, 90); Check("callRefusedWhileItMoves", hoist.refused == 1 && h.said == Map28Hoist.ON_ITS_WAY && hoist.Moving(), h.said); }
		if (Seg(140) && tt == 139) Check("carUpBothTimes", hoist.Up() && CarAtBoth(CAR_TOP) && Near(F(129).pos.z, CAR_TOP) && Near(F(109).pos.z, CAR_TOP), Car());
		if (At()) { UseAt(mo, 992, 3110 + OFF, 90); Check("callAtTheLandingSaysHere", hoist.refused == 2 && h.said == Map28Hoist.HERE && hoist.Up(), h.said); }
		// the car up, its frame empty: a wall to walk into; beside it the shaft's edge
		if (At()) { PoseZ(mo, 920, 3072 + OFF, CAR_TOP, 180); Keys(RUNKEY); }
		if (Seg(25) && tt == 24) { Keys(); Check("emptyFrameStopsHim", InThen(mo) && Near(mo.pos.z, CAR_TOP) && mo.pos.x > 864 + 14, Where(mo)); }
		if (At()) { PoseZ(mo, 912, 3028 + OFF, CAR_TOP, 180); Keys(RUNKEY); }
		if (Seg(25) && tt == 24) { Keys(); Check("shaftEdgeHoldsCarUp", InThen(mo) && Near(mo.pos.z, CAR_TOP) && mo.pos.x > 880 + 14, Where(mo)); }
		// the clocked door hung in the car from the landing (a real press), through to NOW's sill and back
		if (At()) { PoseZ(mo, 904, 3072 + OFF, CAR_TOP, 180); h.said = ""; PressUse(mo); }
		if (At()) Check("clockedHungInTheCar", clocked.frame == F(129) && shadow.frame == F(109) && !h.carried && Near(clocked.pos.z, CAR_TOP), Car() .. "; said: " .. h.said);
		if (At()) { PoseZ(mo, 920, 3072 + OFF, CAR_TOP, 180); StepThrough(mo); }
		if (Seg(40) && tt == 39) { Check("throughTheCarAtTheTopIntoNow", crossed && !InThen(mo) && Near(mo.pos.z, CAR_TOP) && InBox(mo, 864, 3040, 944, 3104), Where(mo)); crossing = false; Keys(); }
		if (At()) { PoseZ(mo, 920, 3072, CAR_TOP, 180); StepThrough(mo); }
		if (Seg(40) && tt == 39) { Check("backThroughTheWreckAtTheTop", crossed && InThen(mo) && Near(mo.pos.z, CAR_TOP) && InBox(mo, 864, 3040 + OFF, 944, 3104 + OFF), Where(mo)); crossing = false; Keys(); }
		// the dwell: the car goes home by itself, the leaf in it, at both times
		if (At()) PoseZ(mo, 1000, 3060 + OFF, CAR_TOP, 180);
		if (Seg(400) && tt == 399)
			Check("homeAfterTheDwellWithTheLeaf", hoist.Home() && CarAtBoth(CAR_HOME) && carLeftAt > carUpAt && abs(carLeftAt - carUpAt - DWELL) <= 3
				&& clocked.frame == F(129) && shadow.frame == F(109) && Near(clocked.pos.z, CAR_HOME) && Near(shadow.pos.z, CAR_HOME) && hoist.sentHome == 1,
				Car() .. String.Format("; stood %d tics", carLeftAt - carUpAt));
		// at home: through it from THEN's cellar (under the sill) into NOW's, and back
		if (At()) { PoseZ(mo, 920, 3072 + OFF, CAR_HOME, 180); StepThrough(mo); }
		if (Seg(40) && tt == 39) { Check("throughTheCarAtHomeIntoNowsCellar", crossed && !InThen(mo) && Near(mo.pos.z, CAR_HOME) && InBox(mo, 864, 3040, 944, 3104), Where(mo)); crossing = false; Keys(); }
		if (At()) { PoseZ(mo, 920, 3072, CAR_HOME, 180); StepThrough(mo); }
		if (Seg(40) && tt == 39) { Check("backAtHomeIntoThenCellar", crossed && InThen(mo) && Near(mo.pos.z, CAR_HOME) && InBox(mo, 864, 3040 + OFF, 944, 3104 + OFF), Where(mo)); crossing = false; Keys(); }
		// from the cellar, hands do not reach up to the car at the landing
		if (At()) { PoseZ(mo, 1000, 3250 + OFF, CAR_HOME, 0); hoist.Send(CAR_TOP); }
		if (Seg(140) && tt == 139) { PoseZ(mo, 900, 3072 + OFF, CAR_HOME, 180); h.said = ""; PressUse(mo); }
		if (At()) Check("noTakingFromTheCarAbove", hoist.Up() && !h.carried && clocked.frame == F(129), Car() .. "; said: " .. h.said);
		// stepping into the car's mouth as it leaves: no harm, he is somewhere he can stand
		if (At()) { PoseZ(mo, 900, 3072 + OFF, CAR_TOP, 180); hoist.Send(CAR_HOME); Keys(WALKKEY); }
		if (Seg(60) && tt == 59)
		{
			Keys();
			Check("steppingInAsItLeavesDoesNoHarm", mo.health > 0 && mo.TestMobjLocation() && (Near(mo.pos.z, CAR_TOP, 2) || mo.pos.z <= CAR_TOP),
				Where(mo) .. "; " .. Car());
			PoseZ(mo, 1000, 3250 + OFF, CAR_HOME, 0);
		}
		if (Seg(160) && tt == 159) Check("homeAgainAfterTheStep", hoist.Home() && CarAtBoth(CAR_HOME), Car());
		// it does not set off home while anybody stands in its mouth (at either time), and goes once he steps back
		if (At()) { Unhang(); hoist.Send(CAR_TOP); }
		if (Seg(140) && tt == 139) PoseZ(mo, 886, 3072, CAR_TOP, 180);
		if (Seg(DWELL + 60) && tt == DWELL + 59) { Check("waitsWhileHeStandsInItsMouth", hoist.Up() && CarAtBoth(CAR_TOP), Where(mo) .. "; " .. Car()); PoseZ(mo, 930, 3072, CAR_TOP, 180); }
		if (Seg(20) && tt == 19) Check("goesOnceTheMouthIsClear", hoist.Moving() && hoist.sentHome == 2, Car());
		if (Seg(140) && tt == 139) Check("homeWithTheWreckTogether", hoist.Home() && CarAtBoth(CAR_HOME), Car());
		// NOW on the sill's stub when the wreck sinks: he stays there; the wreck at the top, C taken down NOW, down the fall
		// with it, hung in the wreck at home, through it into THEN's cellar, C taken down there
		if (At()) { HangIn(clocked, 129); hoist.Send(CAR_TOP); }
		if (Seg(140) && tt == 139) { PoseZ(mo, 920, 3072, CAR_TOP, 0); hoist.Send(CAR_HOME); }
		if (Seg(150) && tt == 149) Check("onTheStubWhenTheWreckSinks", !InThen(mo) && OnSill(mo, 0) && hoist.Home(), Where(mo) .. "; " .. Car());
		if (At()) hoist.Send(CAR_TOP);
		if (Seg(140) && tt == 139) { PoseZ(mo, 904, 3072, CAR_TOP, 180); h.said = ""; PressUse(mo); }
		if (At()) Check("clockedDownFromTheWreckNow", h.carried == clocked && !clocked.frame && !shadow.frame, Car() .. "; said: " .. h.said);
		if (At()) hoist.Send(CAR_HOME);
		if (Seg(30)) Go(mo, (912, 3024));
		if (Seg(40)) Go(mo, (1000, 3028));
		if (Seg(90)) Go(mo, (1000, 3236));
		if (Seg(30)) Go(mo, (1000, 3290));
		if (Seg(50)) Go(mo, (912, 3200));
		if (Seg(40)) Go(mo, (912, 3128));
		if (Seg(40)) Go(mo, (912, 3072));
		if (At()) Check("downTheFallWithTheDoor", !InThen(mo) && Near(mo.pos.z, CAR_HOME) && InBox(mo, 880, 3040, 944, 3104) && h.carried == clocked && hoist.Home(),
			Where(mo) .. "; " .. Car());
		if (At()) { mo.angle = 180; h.said = ""; PressUse(mo); }
		if (At()) Check("hungInTheWreckAtHome", clocked.frame == F(109) && shadow.frame == F(129) && !h.carried, Car() .. "; said: " .. h.said);
		if (At()) { PoseZ(mo, 920, 3072, CAR_HOME, 180); StepThrough(mo); }
		if (Seg(40) && tt == 39) { Check("throughTheWreckIntoThenCellar", crossed && InThen(mo) && Near(mo.pos.z, CAR_HOME), Where(mo)); crossing = false; Keys(); }
		if (At()) { PoseZ(mo, 904, 3072 + OFF, CAR_HOME, 180); h.said = ""; PressUse(mo); }
		if (At()) Check("clockedDownInTheCellarThen", h.carried == clocked && !clocked.frame && !shadow.frame, Car() .. "; said: " .. h.said);
		// the gate across the road: it holds from both sides, the channel too, and says so
		if (At()) { Pose(mo, 1120, 3150 + OFF, 90); Keys(RUNKEY); }
		if (Seg(35) && tt == 34) { Keys(); Check("gateHoldsFromTheSouth", InThen(mo) && mo.pos.y < GATE_Y - 14 + OFF, Where(mo)); }
		if (At()) { Pose(mo, 1070, 3150 + OFF, 90); Keys(RUNKEY); }
		if (Seg(35) && tt == 34) { Keys(); Check("gateHoldsOverTheChannel", InThen(mo) && mo.pos.y < GATE_Y - 14 + OFF, Where(mo)); }
		if (At()) { Pose(mo, 1120, 3290 + OFF, 270); Keys(RUNKEY); }
		if (Seg(35) && tt == 34) { Keys(); Check("gateHoldsFromTheNorth", InThen(mo) && mo.pos.y > GATE_Y + 14 + OFF, Where(mo)); }
		if (At()) UseAt(mo, 1120, GATE_Y - 30 + OFF, 90);
		if (At()) Check("gateLockedFromTheSouth", h.said == "Locked for the night.", h.said);
		if (At()) UseAt(mo, 1120, GATE_Y + 30 + OFF, 270);
		if (At()) Check("gateLockedFromTheNorth", h.said == "Locked for the night.", h.said);
		// the ramp: from the cellar up into the road north of the gate with the door
		if (At()) PoseZ(mo, 992, 3170 + OFF, CAR_HOME, 90);
		if (Seg(70)) Go(mo, (992, 3400 + OFF));
		if (Seg(40)) Go(mo, (1120, 3400 + OFF));
		if (At()) Check("upTheRampIntoTheRoad", InThen(mo) && Near(mo.pos.z, CAR_TOP) && InBox(mo, 1088, GATE_Y + OFF, 1152, 3568 + OFF) && h.carried == clocked, Where(mo));
		// an imp NOW comes through the leaf at home into THEN's cellar
		if (At())
		{
			HangIn(clocked, 129);
			mo.player.cheats &= ~CF_NOTARGET;
			PoseZ(mo, 940, 3180 + OFF, CAR_HOME, 270);
			cellarImp = Put("DoomImp", 900, 3072, 0);
			if (cellarImp) { cellarImp.target = mo; cellarImp.SetState(cellarImp.SeeState); }
		}
		if (Seg(350) && tt == 349)
		{
			Check("impNowComesThroughTheLeaf", cellarImp && InThen(cellarImp), Where(cellarImp) .. "; " .. Car());
			mo.player.cheats |= CF_NOTARGET;
			if (cellarImp) { cellarImp.ClearCounters(); cellarImp.Destroy(); }
		}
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
		if (At()) View(mo, "the stop THEN: the clock at 23.45, its stop switch, PORTERS' bay open, its plate", (-400, 3240 + OFF), 340, 0);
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
		if (At()) { HangIn(clocked, 104); View(mo, "THEN: the leaf in 124, the blasting box on the hillside, its cable, the barrier with the notice", (260, 2060 + OFF), 128, 6); }
		if (Seg(69)) {}
		if (At()) View(mo, "THEN: the blasting box close, its plunger up, the cable off to the deck", (150, 2060 + OFF), 121, 14);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN: the barrier across the deck's south end, the notice", (160, 2330 + OFF), 90, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN: the trestle from under the deck's west side, the charges on the bents, the cable", (44, 2470 + OFF), 20, -24);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: the trestle forty years on, the charges rusted, the cable slack", (44, 2470), 20, -24);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: the deck's knoll end from the knoll: bare (no board)", (240, 2720), 285, 6);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: the deck's knoll end from the old deck: bare, the way onto the knoll", (160, 2470), 50, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: the barrier's notice fallen at the deck's south end, from the hillside where THEN's is read", (160, 2330), 70, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: from the old deck back south: the board's back beside the deck's mouth, the way clear", (160, 2500), 290, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN: the deck's knoll end from its south end: bare, the gate", (160, 2420 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the deck standing THEN, from the ravine's west half: its side, the trestle (new timber)", (-190, 2450 + OFF), 15, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "the deck standing NOW, from the ravine's east half: its side, the trestle (forty years grey)", (420, 2540), 195, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "the charges going off THEN, seen from the hillside (the plunger pushed 48 tics after this pose)", (160, 2220 + OFF), 90, 8);
		if (Seg(69) && tt == 48) felled.Activate(mo);
		if (At()) View(mo, "the barrier gone, the bridge going down", (160, 2220 + OFF), 90, 8);
		if (Seg(69)) {}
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
		if (At()) View(mo, "the low road THEN, one tunnel on past x 1056 to its bend (x 1152)", (830, 2496 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the wreck THEN from the ravine's west half: the bridge down, the way across it, the lamps", (-120, 2480 + OFF), 0, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "the stream THEN from the wreck's east side: out of the pool, along the north side to the portal", (236, 2470 + OFF), 8, 2);
		if (Seg(69)) {}
		if (At()) View(mo, "the portal THEN, close: the dressed stone round the mouth, the plate DEPOT, the lamp", (620, 2480 + OFF), 0, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from its mouth: the walkway, the stream along the north wall, the fittings", (812, 2470 + OFF), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN at its bend: up the north leg", (1120, 2480 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from its bend, west to the ravine", (1120, 2480 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the squeeze stair's top squeeze THEN, from the walkway", (1208, 3520 + OFF), 270, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the low road THEN from above the drop, back west to the bend", (1424, 3494 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the wreck NOW from the ravine's floor: the old deck's planks, rotten", (330, 2440), 165, 12);
		if (Seg(69)) {}
		if (At()) View(mo, "the east steps NOW, rock, up to the hillside", (470, 2585), 318, -6);
		if (Seg(69)) {}
		if (At()) { Unhang(); h.carried = null; View(mo, "the hillside THEN: the observatory's back, its windows lit, its door under the porch", (650, 2330 + OFF), 215, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the hillside NOW: the observatory's back by day, its door nailed up", (650, 2330), 215, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN: the blasting box after the blast, its plunger down", (150, 2060 + OFF), 121, 14);
		if (Seg(69)) {}
		// the west end (Vadim's image1, 2026-12-08: the garden wall a flat sheet, the west horizon a floating block)
		if (At()) View(mo, "west end 1 NOW: from the west steps, west-south-west", (-860, 2432), 190, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 2 NOW: from the west steps, north-west", (-860, 2432), 150, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 3 NOW: from the ravine's floor, south-west", (-680, 2520), 215, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 4 NOW: from the ravine's floor, west", (-640, 2500), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 5 NOW: from the hillside, the garden wall, south-west", (-560, 2300), 210, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 6 NOW: from the knoll's west end, the ravine's north-west corner", (-440, 2680), 200, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 7 NOW: from the top of the west steps, south along the hillside's west edge", (-976, 2440), 270, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 8 NOW: from the knoll's west end, south-west (Vadim's image1)", (-420, 2660), 220, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 9 NOW: from the knoll's middle, west-south-west", (-250, 2760), 205, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 10 NOW: from the ravine's floor, north at the shelf and the cave's porch", (-600, 2470), 100, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 11 NOW: from the hillside, north-west at the ravine's corner", (-700, 2300), 125, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 12 NOW: from the hillside's middle, west", (-300, 2250), 175, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 13 NOW: from the deck, west along the ravine", (160, 2500), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 14 NOW: from the knoll's west rim, south over the ravine", (-470, 2700), 260, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 1 THEN: from the west steps, west-south-west", (-860, 2432 + OFF), 190, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 3 THEN: from the ravine's floor, south-west", (-680, 2520 + OFF), 215, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 5 THEN: from the hillside, the garden wall, south-west", (-560, 2300 + OFF), 210, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 8 THEN: from the knoll's west end, south-west", (-420, 2660 + OFF), 220, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "west end 11 THEN: from the hillside, north-west at the ravine's corner", (-700, 2300 + OFF), 125, 0);
		if (Seg(69)) {}
		// Vadim's notes of 2026-12-09 (map_return_hill.py court(), garden(), wood_west(), BOX, BOARD_AT): the court, its gate and
		// the stile's door, his image4, 5 and 6 spots, the building over the knoll's wood from the hillside's west part,
		// the knoll end THEN (bare), the box at its new place (by now the bridge is down and the plunger pushed)
		if (At()) View(mo, "notes 12-09 court NOW from the hillside: the steps behind their gate, the roof's edge, the stile's door", (-600, 2330), 250, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 court THEN from the hillside", (-600, 2330 + OFF), 250, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 court NOW inside, to the steps and the gate", (-640, 2080), 330, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 court THEN inside, to the steps and the gate", (-640, 2080 + OFF), 330, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "the court's steps from their foot NOW, the gate at their head (rusted)", (-432, 2070), 270, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "the court's steps from their foot THEN, the gate at their head", (-432, 2070 + OFF), 270, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the stile's door NOW (nailed up)", (-840, 1824), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the stile's door THEN", (-840, 1824 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 court NOW to the roof's edge and its rail", (-760, 1980), 285, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 image5's spot NOW", (-250, 2380), 215, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 image4's spot NOW (the corner)", (-420, 2660), 220, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 image4's spot THEN", (-420, 2660 + OFF), 220, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 image6's spot THEN, the building over the knoll's wood", (-850, 2380 + OFF), 62, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 image6's spot NOW", (-850, 2380), 62, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 hillside west 1 THEN to the building", (-960, 2060 + OFF), 55, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 hillside west 2 THEN to the building", (-720, 2220 + OFF), 68, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 hillside west 3 THEN to the building", (-960, 2320 + OFF), 48, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 hillside middle THEN to the building", (-560, 2300 + OFF), 75, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the west steps' top THEN to the building", (-976, 2432 + OFF), 40, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the ravine's floor THEN to the building", (-560, 2480 + OFF), 70, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the court THEN to the building", (-800, 1900 + OFF), 62, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the hillside's far west THEN to the east horizon", (-960, 2200 + OFF), 5, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the hillside's far west NOW to the east horizon", (-960, 2200), 5, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the knoll end THEN from across the ravine, the bridge down: bare, the gate", (330, 2370 + OFF), 105, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the bridge's south end THEN after the blast: the barrier gone, the knoll end bare", (160, 2330 + OFF), 80, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "the bridge's south end NOW after the blast: no board", (160, 2330), 70, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the box THEN from the leaf in 124: its cable to the deck", (56, 2336 + OFF), 285, 6);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the box NOW from the leaf in 104: rusted, no handle", (56, 2336), 285, 6);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the box close THEN", (100, 2210 + OFF), 270, 28);
		if (Seg(69)) {}
		if (At()) View(mo, "notes 12-09 the box close NOW", (100, 2210), 270, 28);
		// the goods cellar (2026-12-10): the landing, the hoist, the gate, the fall, the cellar, the ramp
		if (Seg(69)) {}
		if (At()) { Unhang(); h.carried = null; View(mo, "cellar THEN: the landing from the road, the gate beyond, the hoist's mouth (the car below: the shaft gate)", (1120, 2990 + OFF), 135, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the call button and the notice (GOODS HOIST, RETURNS TO THE CELLAR, NO RIDING)", (992, 3060 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the gate across the road from the south, the channel under it", (1112, 3120 + OFF), 90, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: through the grille down the shaft, the car at home", (832, 2984 + OFF), 90, 40);
		if (Seg(69)) {}
		if (At()) { hoist.Send(CAR_TOP); Pose(mo, 1000, 2990 + OFF, 180); }      // (no view: the car comes up)
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the car coming up, seen through the grille", (832, 2984 + OFF), 90, 20);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the car up at the landing, its empty frame (129), barred sides", (976, 3072 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) { HangIn(clocked, 129); View(mo, "cellar THEN: the clocked door hung in the car: NOW's stub through it", (960, 3072 + OFF), 180, 0); }
		if (Seg(69)) {}
		if (At()) { PoseZ(mo, 912, 3072, CAR_TOP, 180); Info(String.Format("view %d: %s", viewN++, "cellar NOW: the wreck at the top from its stub, the leaf in 109")); }
		if (Seg(69)) {}
		if (At()) { PoseZ(mo, 912, 3030, CAR_TOP - 2, 45, 12); Info(String.Format("view %d: %s", viewN++, "cellar NOW: the fallen landing from the stub's end, down the slabs to the cellar, the daylight")); }
		if (Seg(69)) {}
		if (At()) { hoist.Send(CAR_HOME); View(mo, "cellar NOW: the cellar and its company from the fall's foot", (1000, 3228), 200, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "cellar NOW: the racks and crates forty years on, the lamp", (930, 3300), 190, 0);
		if (Seg(69)) {}
		if (At()) { PoseZ(mo, 924, 3072, CAR_HOME, 180); Info(String.Format("view %d: %s", viewN++, "cellar NOW: the wreck at home from under the sill, the door's shadow in 109")); }
		if (Seg(69)) {}
		if (At()) View(mo, "cellar NOW: the ramp choked", (992, 3300), 90, 0);
		if (Seg(69)) {}
		if (At()) { PoseZ(mo, 924, 3072 + OFF, CAR_HOME, 180); Info(String.Format("view %d: %s", viewN++, "cellar THEN: the car at home from under the sill, the leaf in 129")); }
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the cellar from the access: racks, crates, the lamp", (912, 3170 + OFF), 200, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the cellar from the west, to the access and the ramp's foot", (760, 3250 + OFF), 10, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the ramp from its foot", (992, 3164 + OFF), 90, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the ramp's head, the road past the gate", (992, 3420 + OFF), 20, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN: the gate from the north, locked for the night", (1112, 3300 + OFF), 270, 0);
		if (Seg(69)) {}
		if (At())
		{
			let it = ThinkerIterator.Create("Actor");          // (the company at the foot out of the way: seen in views 107, 108)
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster && InBox(a, 944, 3170, 1056, 3344)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
			PoseZ(mo, 1000, 3300, -256, 270, -24);
			Info(String.Format("view %d: %s", viewN++, "cellar NOW: the fall from its foot, up the slabs to the break in the roof"));
		}
		if (Seg(69)) {}
		if (At()) { Unhang(); h.carried = null; PoseZ(mo, 936, 3150 + OFF, CAR_HOME, 230); Info(String.Format("view %d: %s", viewN++, "cellar THEN: the car at home from the cellar's side (under the sill), lit")); }
		if (Seg(69)) {}
		if (At()) { HangIn(clocked, 129); hoist.Send(CAR_TOP); Pose(mo, 1000, 2990 + OFF, 180); }      // (no view: the car comes up)
		if (Seg(69)) {}
		if (At()) View(mo, "cellar THEN (the car up): through the leaf in 129 from the landing, NOW's fall and the cellar below", (950, 3072 + OFF), 180, 8);
		if (Seg(69)) {}
		// from the top of the court's steps (2026-12-25), the leaf out of the way: through the gate to the roof, round to the north
		for (int k = 0; k < 2; k++) for (int n = 0; n < 5; n++)
		{
			if (At()) { if (k + n == 0) { Unhang(); h.carried = null; } View(mo, String.Format("the court's steps, from the top step %s, at %d", k ? "THEN" : "NOW", 270 - 45 * n), (-432, 1744 + (k ? OFF : 0)), 270 - 45 * n, 0); }
			if (Seg(69)) {}
		}
		if (At()) Done();
	}

	// === MODE=90 ====================================================================================================
	// The hill's paired pictures (tools/board28_pairs.sh; MODE 90 here and on MAP07, map07test.zs): the same ten spots, NOW's coordinates, in both maps: 0 to 4
	// the court's west wall, 5 to 9 the building behind the knoll. x, y, angle, pitch; keep it the same as map07test.zs's
	static const double PAIRS[] = { -600, 2330, 231, 0,   -620, 1850, 180, 0,   -432, 2030, 205, 0,   -432, 1744, 180, 0,   -432, 1744, 225, 0,
	                                250, 2640, 150, 0,   -850, 2380, 62, 0,   -300, 2370, 90, 0,   160, 2330, 90, 0,   -800, 1900, 62, 0 };
	void Pair(Actor mo, int i, double dy, string what)
	{
		Vector2 p = (PAIRS[i * 4], PAIRS[i * 4 + 1] + dy);
		View(mo, String.Format("pair %s_%d %s", i < 5 ? "court" : "knoll", i % 5 + 1, what), p, PAIRS[i * 4 + 2], PAIRS[i * 4 + 3]);
		Info(String.Format("spot (%d,%d) floor %d light %d", p.x, p.y, FloorAt(p), level.PointInSector(p).lightlevel));
	}
	// The bridge blown first: in MAP07 it lies in the ravine. The 13th from all ten spots, then the knoll's five by day
	void Pairs28(Actor mo)
	{
		if (Seg(15)) {}
		// (he stands on the 13th at once: the company that comes after him, -nomonsters or not, and its words are gone by the first view)
		if (At()) { mo.bInvisible = true; felled.Activate(mo); Pose(mo, PAIRS[0], PAIRS[1] + OFF, PAIRS[2]); }
		if (Seg(208)) {}
		if (At())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
			Info(String.Format("pairs: %d monsters taken away", gone.Size()));
		}
		for (int i = 0; i < 15; i++)
		{
			if (At()) Pair(mo, i < 10 ? i : i - 5, i < 10 ? OFF : 0, i < 10 ? "map28" : "map28day");
			if (Seg(69)) {}
		}
		if (At()) Done();
	}
}
