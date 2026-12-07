// The night lab's checks (map NIGHT, tools/map_night.py; night.zs; PLAN.md, "The night lab (built 2026-12-06)").
// MAP=NIGHT MODE=n tools/smoke.sh. THEN is NOW + (0, 4096). The stop's shutters (NOW coordinates, the shutter's
// middle): LINE 4 (160, 652), LINE N4 (480, 652), THE DOOR (800, 652, frame 101 / 121 behind it); the dispatcher's:
// LINE 7 (-1312, 652), LINE 9 (-928, 652), LINE N2 (-544, 652). The deck x 1792..1984, y 192..320; the ravine floor
// -128; the culvert's teleport at y -288.
//   1 the stop's clock: the winder, every line's shutter through the day, a door behind a shutter, what stands under
//     a shutter coming down (points 1, 2)
//   2 stop and start: NOW follows at once; monsters NOW at a line that opens and one that shuts (point 3)
//   3 the master: three stops on one clock (point 4)
//   4 the bridge: the gate, crossing NOW, the clocked door in 122, the lever by a real USE, the fall with monsters
//     on NOW's deck and a cacodemon over the ravine, for good, the ravine's way out, an old door on the near bank
//     (points 7 to 10)
//   5 the stand and the chained wicket (points 11, 12)
//   6 views (tools/smoke_NIGHT_6.cfg shoots at about 50 + 70 n)
//   7 the fall seen through the clocked door (tools/smoke_NIGHT_7.cfg shoots fast while the deck goes down)

class NightTest : EventHandler
{
	const OFF = 4096;
	const WALKKEY = 0x1900;
	const WAIT = 72;           // a shutter's move (then.zs MOVE_TICS 64) and a little
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarThenHandler th;
	AjarNight nh;
	AjarDoor clocked, shadow, red, blue;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "NIGHT"; }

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

	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	bool InThen(Actor mo) { return th.when.InThen(mo.pos.xy); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, InThen(mo) ? "THEN" : "NOW"); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double FZ(double x, double y) { Sector s = SectorAt(x, y); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	bool Near(double a, double b) { return abs(a - b) < 0.05; }

	// --- the night lab's own --------------------------------------------------------------------------------------
	NightClock Clock(int tid) { for (int i = 0; i < nh.clocks.Size(); i++) if (nh.clocks[i].tid == tid) return nh.clocks[i]; return null; }
	NightFixture Fixture(int clockTid, int kind) { for (int i = 0; i < nh.fixtures.Size(); i++) if (nh.fixtures[i].args[0] == clockTid && nh.fixtures[i].args[1] == kind) return nh.fixtures[i]; return null; }
	NightLine LineOf(int plate) { for (int i = 0; i < nh.lines.Size(); i++) if (nh.lines[i].user_plate == plate) return nh.lines[i]; return null; }
	static const int SHUT_X[] = { 160, 480, 800, -1312, -928, -544 };
	double ShutterCeil(int plate, bool then) { return CZ(SHUT_X[plate], 652 + (then ? OFF : 0)); }
	// a line's shutters at both times are where its hours put them: up (96) in service, down (0) out of it
	bool ShuttersRight(int plate, out string info)
	{
		let l = LineOf(plate);
		int ht = nh.HourThen(l.clock), hn = nh.HourNow(l.clock);
		bool wt = l.InService(ht), wn = l.InService(hn);
		double ct = ShutterCeil(plate, true), cn = ShutterCeil(plate, false);
		info = String.Format("%s THEN %s %s (ceiling %.0f), NOW %s %s (ceiling %.0f)", AjarNight.PLATES[plate], AjarNight.HM(ht),
			wt ? "runs" : "does not run", ct, AjarNight.HM(hn), wn ? "runs" : "does not run", cn);
		return Near(ct, wt ? 96 : 0) && Near(cn, wn ? 96 : 0);
	}
	void CheckShutters(string what, int from, int to)
	{
		bool all = true;
		string infos = "";
		for (int p = from; p <= to; p++)
		{
			string info;
			if (!ShuttersRight(p, info)) all = false;
			infos = infos .. (infos != "" ? "; " : "") .. info;
		}
		Check(what, all, infos);
	}
	Actor Monster(class<Actor> cls, double x, double y, double z = 0, double ang = 0)
	{
		let a = Actor.Spawn(cls, (x, y, z != 0 ? z : FloorAt((x, y))));
		if (a) { a.angle = ang; a.ClearInterpolation(); }
		return a;
	}
	void Chase(Actor a, Actor target) { if (a && a.health > 0) { a.bDormant = false; a.speed = a.Default.speed; a.target = target; a.SetState(a.SeeState); } }
	string Mon(Actor a) { return a ? String.Format("%s (%.0f,%.0f,%.0f)%s", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.health <= 0 ? " dead" : "") : "gone"; }

	// --- the player's controls: keys "held" for this tic, as thentest.zs does -------------------------------------
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; Keys(); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void Unhang() { if (clocked.frame) { h.carried = h.Unhang(clocked.frame); } }
	void HangIn(AjarDoor d, int id)
	{
		if (d == clocked) Unhang();
		else if (d.frame) h.Unhang(d.frame);
		let f = F(id);
		if (f) { h.Hang(d, f); h.carried = null; }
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
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
			}
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			// the map's own company for play: ajar.zs clears it at load in MODE=1 only (on a map other than TEST); the
			// tests make their own
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster) { a.ClearCounters(); a.Destroy(); }
			Info(String.Format("clocked %d shadow %d red %d blue %d; hours %d", clocked != null, shadow != null, red != null, blue != null, nh.hours.Size()));
		}
		cur = 2;
		if (mode == 1) Lines(mo);
		else if (mode == 2) StopStart(mo);
		else if (mode == 3) Master(mo);
		else if (mode == 4) Bridge(mo);
		else if (mode == 5) StandMode(mo);
		else if (mode == 6) Views(mo);
		else if (mode == 7) FallViews(mo);
		Drive(mo);
		if (mode < 6 && tic == cur + 2) Console.Printf("AJARTEST nightDone=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=1: the stop's clock, its winder and its lines (points 1, 2) ==========================================
	int sounds0;
	Actor imp;
	void Lines(Actor mo)
	{
		let c = Clock(2850);
		if (At())
		{
			Check("startsAt040Going", c.minute == 40 && c.going && c.sprite == Actor.GetSpriteIndex('AJNG') && c.frame == nh.Frame(40)
				&& c.nowSelf.frame == nh.Frame(705) && !c.hand.bInvisible, String.Format("minute %d going %d frame %d now frame %d", c.minute, c.going, c.frame, c.nowSelf.frame));
			CheckShutters("stopShuttersAtStart", 0, 2);
			Check("plates", LineOf(0).frame == 0 && LineOf(1).frame == 1 && LineOf(2).frame == 2 && LineOf(1).nowSelf && LineOf(1).nowSelf.sprite == Actor.GetSpriteIndex('AJNQ'));
			Check("lineN4OpenThenShutNow", Near(ShutterCeil(1, true), 96) && Near(ShutterCeil(1, false), 0));
			Check("line4ShutThenOpenNow", Near(ShutterCeil(0, true), 0) && Near(ShutterCeil(0, false), 96));
		}
		// LINE 4 shut THEN is a wall: walking at it from the street THEN goes nowhere
		if (At()) { Pose(mo, 160, OFF + 560, 90); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("shutLineIsAWall", InThen(mo) && mo.pos.y < OFF + 648 && mo.pos.y > OFF + 600, Where(mo)); }
		// the winder by a real USE: on to 4.30 (LINE N4's last bus)
		if (At()) { sounds0 = nh.shutterSounds; Pose(mo, 304, OFF + 600, 90); PressUse(mo); }
		if (At()) Check("winderPutsOnTo430", c.minute == 270 && nh.winds == 1 && h.said.IndexOf("put on to 4.30") >= 0 && h.said.IndexOf("LINE N4 shuts") >= 0, h.said);
		if (Seg(WAIT) && tt == WAIT - 1)
		{
			CheckShutters("at430", 0, 2);
			Check("handsFollow", c.frame == nh.Frame(270) && c.nowSelf.frame == nh.Frame(705), String.Format("frame %d", c.frame));
			Check("shutterSounded", nh.shutterSounds == sounds0 + 1, String.Format("%d", nh.shutterSounds - sounds0));
		}
		// on to 5.30: LINE 4 opens THEN; through it to the near bank
		if (At()) PressUse(mo);
		if (Seg(WAIT) && tt == WAIT - 1) CheckShutters("at530", 0, 2);
		if (At()) { Pose(mo, 160, OFF + 560, 90); Keys(WALKKEY); }
		if (Seg(50) && tt == 49) { Keys(); Check("throughLine4ToTheNearBank", InThen(mo) && mo.pos.x > 1280 && mo.pos.x < 1600 && mo.pos.y > OFF + 64 && mo.pos.y < OFF + 448, Where(mo)); }
		// on to 6.00: THE DOOR opens THEN; the clocked door hung in 121 behind it joins the stop THEN and NOW
		if (At()) { Pose(mo, 304, OFF + 600, 90); PressUse(mo); }
		if (Seg(WAIT) && tt == WAIT - 1) CheckShutters("at600", 0, 2);
		if (At()) { clocked.Used(mo); Pose(mo, 800, OFF + 600, 90); PressUse(mo); }
		if (At()) Check("hungBehindTheDoorsShutter", clocked.frame == F(121) && shadow.frame == F(101), h.said);
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39) { Keys(); Check("throughTheDoorIntoNow", !InThen(mo) && mo.pos.y < 640 && abs(mo.pos.x - 800) < 6, Where(mo)); }
		// on to 20.00: THE DOOR's shutter THEN comes down. From NOW through 101: THEN's shutter is in the way, and the
		// walk stops at the portal (there is no room THEN behind the shutter): the player stays NOW
		if (At()) { Pose(mo, 304, OFF + 600, 90); PressUse(mo); }
		if (Seg(WAIT) && tt == WAIT - 1) CheckShutters("at2000", 0, 2);
		if (At()) { Pose(mo, 800, 600, 90); Keys(WALKKEY); }
		if (Seg(60) && tt == 59)
		{
			Keys();
			Check("shutShutterStopsTheDoor", !InThen(mo) && mo.pos.y > 640 && mo.pos.y < 720, Where(mo) .. " (in 101's recess NOW)");
		}
		if (At()) { mo.angle = 270; Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("backOutNow", !InThen(mo) && mo.pos.y < 640, Where(mo)); }
		if (At()) { Pose(mo, 800, OFF + 600, 90); Unhang(); h.carried = null; h.DropDoor(clocked, mo); clocked.SetOrigin((624, OFF + 200, 0), false); }
		// the shutter coming down on someone: the player under LINE 4's at 23.10 (the winder used for him), then out
		if (At()) { Pose(mo, 160, OFF + 652, 90); nh.Work(Fixture(2850, 0), mo); }
		if (Seg(WAIT) && tt == WAIT - 1) Check("shutterWaitsForThePlayer", Near(ShutterCeil(0, true), 96) && Near(mo.pos.z, 0) && mo.health > 0,
			String.Format("ceiling %.0f; %s", ShutterCeil(0, true), Where(mo)));
		if (At()) Pose(mo, 160, OFF + 560, 90);
		if (Seg(WAIT) && tt == WAIT - 1) Check("thenItComesDown", Near(ShutterCeil(0, true), 0), String.Format("ceiling %.0f", ShutterCeil(0, true)));
		// on to 23.30 (LINE N4 opens THEN)
		if (At()) nh.Work(Fixture(2850, 0), mo);
		if (Seg(WAIT) && tt == WAIT - 1) CheckShutters("at2330", 0, 2);
		// an imp under THEN's N4 shutter as it comes down: on round to 4.30 (0.40 is no line's hour: the winder
		// passes it), the seventh USE
		if (At()) { imp = Monster("DoomImp", 480, OFF + 652, 0, 270); nh.Work(Fixture(2850, 0), mo); }
		if (Seg(WAIT) && tt == WAIT - 1)
		{
			Check("roundTo430InSevenUses", c.minute == 270 && nh.winds == 7, String.Format("%s, %d winds", AjarNight.HM(c.minute), nh.winds));
			Check("shutterWaitsForAnImp", Near(ShutterCeil(1, true), 96) && imp.health > 0, Mon(imp) .. String.Format(" ceiling %.0f", ShutterCeil(1, true)));
		}
		if (At()) imp.Destroy();
		if (Seg(WAIT) && tt == WAIT - 1) Check("andComesDownAfter", Near(ShutterCeil(1, true), 0), String.Format("ceiling %.0f", ShutterCeil(1, true)));
	}

	// === MODE=2: stop and start (point 3) ============================================================================
	Actor comer, keeper, astray;
	double comerY0;
	void StopStart(Actor mo)
	{
		let c = Clock(2850);
		// a monster NOW in the night end behind LINE N4 (shut NOW), one NOW on the near bank behind LINE 4 (open NOW);
		// the player NOW in the street. Then the clock is stopped THEN at 0.40: NOW shows 0.40 at once
		if (At())
		{
			Pose(mo, 480, 420, 90);
			comer = Monster("DoomImp", 480, 1000, 0, 270);         // in line with LINE N4's doorway
			astray = Monster("DoomImp", 320, 1000, 0, 270);        // not in line with it (a finding: Info only)
			Chase(astray, mo);
			keeper = Monster("DoomImp", 1380, 256, 0, 180);
			Chase(comer, mo);              // (the bank's imp waits: LINE 4 is open NOW until the clock stops)
			comerY0 = comer.pos.y;
		}
		if (Seg(70) && tt == 69)
		{
			Info("before: the night end's imp " .. Mon(comer) .. ", the bank's imp " .. Mon(keeper));
			Check("n4HoldsTheImpOff", comer.pos.y > 648, Mon(comer) .. " (in the night end, or in N4's recess behind NOW's shutter)");
		}
		// the switch by a real USE THEN (the player there a tic, then back NOW)
		if (At()) { Pose(mo, 336, OFF + 600, 90); PressUse(mo); }
		if (At())
		{
			Check("switchStops", !c.going && nh.toggles == 1 && h.said.IndexOf("stops at 0.40") >= 0 && h.said.IndexOf("still shows 0.40") >= 0, h.said);
			Check("stoppedLooks", c.sprite == Actor.GetSpriteIndex('AJNS') && c.hand.bInvisible && c.nowSelf.frame == nh.Frame(40) && Fixture(2850, 1).frame == 1,
				String.Format("now frame %d (0.40 is %d)", c.nowSelf.frame, nh.Frame(40)));
			Check("nowCausesAtOnce", LineOf(1).causeNow.setting == 1 && LineOf(0).causeNow.setting == 0 && LineOf(2).causeNow.setting == 0);
			Pose(mo, 480, 420, 90);
			Chase(comer, mo); Chase(keeper, mo); Chase(astray, mo);
		}
		if (Seg(WAIT) && tt == WAIT - 1) CheckShutters("stoppedAt040", 0, 2);
		if (Seg(420) && tt == 419)     // (420: the imp has 360 to walk and stops to throw; 140 was at the edge of its speed)
		{
			Info("after: the night end's imp " .. Mon(comer) .. ", the bank's imp " .. Mon(keeper) .. ", the imp not in line " .. Mon(astray));
			Check("impWalksTheOpenedLine", comer.pos.y < 640, Mon(comer));
			Check("line4ShutHoldsTheOther", keeper.pos.x > 1280 && keeper.pos.x < 1792, Mon(keeper));
		}
		if (At()) { comer.Destroy(); keeper.Destroy(); astray.Destroy(); }
		// wound while stopped: on to 4.30, and NOW shows 4.30 (LINE N4 shuts NOW too)
		if (At()) { Pose(mo, 304, OFF + 600, 90); PressUse(mo); }
		if (Seg(WAIT) && tt == WAIT - 1)
		{
			Check("woundWhileStopped", c.minute == 270 && !c.going && c.nowSelf.frame == nh.Frame(270), h.said);
			CheckShutters("stoppedAt430", 0, 2);
		}
		// started again: NOW 11.45 at once
		if (At()) { Pose(mo, 336, OFF + 600, 90); PressUse(mo); }
		if (At()) Check("switchStarts", c.going && h.said.IndexOf("goes again") >= 0 && c.nowSelf.frame == nh.Frame(705) && !c.hand.bInvisible, h.said);
		if (Seg(WAIT) && tt == WAIT - 1) CheckShutters("goingAgain", 0, 2);
		// NOW's fixtures are dead: USE at the winder NOW does nothing
		if (At()) { Pose(mo, 304, 600, 90); PressUse(mo); }
		if (At()) Check("nowWinderDead", c.minute == 270 && nh.winds == 1, String.Format("minute %d winds %d", c.minute, nh.winds));
	}

	// === MODE=3: the master (point 4) ================================================================================
	void Master(Actor mo)
	{
		let m = Clock(2860);
		if (At())
		{
			bool driven = true;
			for (int k = 2862; k <= 2864; k++) if (Clock(k).driver != m) driven = false;
			Check("threeOnTheMaster", driven && m.IsMaster() && !Fixture(2862, 0) && Fixture(2860, 0) && Fixture(2860, 1));
			CheckShutters("masterAtStart", 3, 5);
		}
		// one USE of the master's winder steps all three, round the day (7 states; 0.40, the start, is no line's hour: the
		// seventh USE goes on round to 4.50)
		for (int n = 0; n < 7; n++)
		{
			if (At()) { Pose(mo, -1008, OFF + 30, 270); PressUse(mo); }
			if (Seg(WAIT) && tt == WAIT - 1)
			{
				CheckShutters(String.Format("masterStep%d", n + 1), 3, 5);
				bool same = true;
				for (int k = 2862; k <= 2864; k++) if (Clock(k).frame != m.frame || Clock(k).nowSelf.frame != nh.Frame(705)) same = false;
				Check(String.Format("slavesShowIt%d", n + 1), same, AjarNight.HM(m.minute) .. ": " .. h.said);
			}
		}
		if (At()) Check("masterRoundTheDay", m.minute == 290 && nh.winds == 7, String.Format("%d", m.minute));
		// stopped at 4.50: all three NOW show 4.50 (and their lines NOW follow: all three shut)
		if (At()) { Pose(mo, -912, OFF + 30, 270); PressUse(mo); }
		if (Seg(WAIT) && tt == WAIT - 1)
		{
			bool shown = true;
			for (int k = 2862; k <= 2864; k++) if (Clock(k).nowSelf.frame != nh.Frame(290) || Clock(k).sprite != Actor.GetSpriteIndex('AJNS')) shown = false;
			Check("masterStoppedShowsNow", !m.going && shown && h.said.IndexOf("The master clock stops at 4.50") >= 0, h.said);
			CheckShutters("masterStopped", 3, 5);
		}
		// the stop's own clock is not on the master
		if (At()) Check("stopClockApart", Clock(2850).going && Clock(2850).minute == 40);
	}

	// === MODE=4: the bridge (points 7 to 10) =========================================================================
	Array<Actor> onDeck;
	Actor caco;
	NightFelled felled;
	double cacoZ;
	int fellAt;
	void Bridge(Actor mo)
	{
		if (!felled) felled = NightFelled(th.FindCause(2890));
		if (At())
		{
			Check("bridgeStands", Near(FZ(1888, 256), 0) && Near(FZ(1888, OFF + 256), 0) && felled.setting == 0, String.Format("%.1f %.1f", FZ(1888, 256), FZ(1888, OFF + 256)));
			Check("gateThenShut", Near(CZ(1784, OFF + 256), 0) && Near(CZ(1784, 256), 128));
		}
		// the gate THEN: locked for the night, and it holds
		if (At()) { Pose(mo, 1750, OFF + 256, 0); PressUse(mo); }
		if (At()) Check("gateLocked", h.said.IndexOf("ocked") >= 0, h.said);
		if (At()) Keys(WALKKEY);
		if (Seg(30) && tt == 29) { Keys(); Check("gateHolds", InThen(mo) && mo.pos.x < 1776, Where(mo)); }
		// NOW the deck stands: across it into the far tower
		if (At()) { Pose(mo, 1700, 256, 0); WalkTo(2080, 256); }
		if (Seg(80) && tt == 79) Check("crossedNow", !InThen(mo) && mo.pos.x > 2000, Where(mo));
		// RED hung THEN on the near bank, in 123 (an old self NOW in 103: on to RED's far side NOW, on the far bank)
		if (At()) { red.Used(mo); Pose(mo, 1696, OFF + 330, 90); PressUse(mo); }
		if (At()) Check("redHungThenIn123", red.frame == F(123) && F(103).door && F(103).door.IsOld(), h.said);
		// the clocked door hung THEN in 122 (the far tower), the lever beside it
		if (At()) { clocked.Used(mo); Pose(mo, 2120, OFF + 256, 0); PressUse(mo); }
		if (At()) Check("clockedIn122", clocked.frame == F(122) && shadow.frame == F(102), h.said);
		// company on NOW's deck: three imps, a demon and a knight; a cacodemon in the air over the ravine
		if (At())
		{
			onDeck.Clear();
			onDeck.Push(Monster("DoomImp", 1814, 224, 0, 0));
			onDeck.Push(Monster("DoomImp", 1814, 288, 0, 0));
			onDeck.Push(Monster("DoomImp", 1858, 256, 0, 0));
			onDeck.Push(Monster("Demon", 1912, 280, 0, 0));
			onDeck.Push(Monster("HellKnight", 1958, 225, 0, 180));
			caco = Monster("Cacodemon", 1888, 560, 64, 270);
			cacoZ = caco.pos.z;
			// held still until the deck goes (awake, even dormant, they go for the player THEN through the clocked door in
			// 122 and leave the deck before the lever is pulled: a finding, PLAN.md); speed 0, they still fall
			bool all = true;
			for (int i = 0; i < onDeck.Size(); i++) if (!onDeck[i]) all = false; else onDeck[i].speed = 0;
			Check("companyOnTheDeck", all && caco != null);
		}
		if (Seg(10) && tt % 3 == 0) Info("before the lever: " .. Mon(onDeck[4]) .. " " .. Mon(onDeck[3]) .. String.Format(" dormant %d", onDeck[4].bDormant));
		// the lever by a real USE (facing east, at its middle)
		if (At()) { Pose(mo, 2130, OFF + 336, 0); PressUse(mo); fellAt = level.maptime; }
		if (At()) Check("leverFells", felled.setting == 1 && h.said.IndexOf("goes down") >= 0, h.said);
		if (Seg(60))
		{
			if (tt % 4 == 0 || tt < 3)
				Info(String.Format("t+%d: deck THEN %.1f NOW %.1f; ", level.maptime - fellAt, FZ(1888, OFF + 256), FZ(1888, 256)) .. Mon(onDeck[4]) .. " " .. Mon(onDeck[3]) .. " " .. Mon(onDeck[0]));
			if (tt == 59)
			{
				Check("deckThenDown", Near(FZ(1888, OFF + 256), -120) && Near(FZ(1888, OFF + 196), -120), String.Format("%.1f, parapet %.1f", FZ(1888, OFF + 256), FZ(1888, OFF + 196)));
				Check("deckNowDown", Near(FZ(1888, 256), -120) && TexMan.GetName(SectorAt(1888, 256).GetTexture(Sector.floor)) ~== "GRASS2", String.Format("%.1f", FZ(1888, 256)));
				Check("fellInTime", nh.decks[0].landedAt - nh.decks[0].startedAt < 40 && nh.falls == 2, String.Format("%d tics", nh.decks[0].landedAt - nh.decks[0].startedAt));
				bool down = true;
				string where = "";
				for (int i = 0; i < onDeck.Size(); i++)
				{
					if (onDeck[i].pos.z > -100) down = false;
					where = where .. " " .. Mon(onDeck[i]);
				}
				Check("companyWentDown", down, where);
				Check("cacoFliesOn", caco.pos.z > cacoZ - 24 && caco.health > 0, Mon(caco));
			}
		}
		// for good: the lever again does nothing
		if (At()) { Pose(mo, 2130, OFF + 336, 0); PressUse(mo); }
		if (At()) Check("leverForGood", felled.setting == 1 && felled.refused == 1 && h.said.IndexOf("down for good") >= 0, h.said);
		// the company in the ravine chases the player on the near bank NOW: nothing climbs out
		if (At())
		{
			Pose(mo, 1700, 600, 0);
			for (int i = 0; i < onDeck.Size(); i++) Chase(onDeck[i], mo);
		}
		if (Seg(210) && tt == 209)
		{
			bool held = true;
			string where = "";
			for (int i = 0; i < onDeck.Size(); i++)
			{
				let a = onDeck[i];
				if (a.health > 0 && (a.pos.x < 1792 || a.pos.x > 1984 || a.pos.z > -60)) held = false;
				where = where .. " " .. Mon(a);
			}
			Check("nothingClimbsOut", held, where);
		}
		if (At()) for (int i = 0; i < onDeck.Size(); i++) if (onDeck[i]) onDeck[i].Destroy();
		// NOW no way over: off the bank's edge the player falls into the ravine
		if (At()) { Pose(mo, 1760, 600, 0); Keys(WALKKEY); }
		if (Seg(50) && tt == 49) { Keys(); Check("fellInNow", !InThen(mo) && mo.pos.x > 1792 && mo.pos.z < -100, Where(mo)); }
		// the ravine's way out at both times: south to the culvert, out on the near bank
		if (At()) WalkTo(1888, -310);
		if (Seg(170)) { if (walking && (mo.pos.xy - (1440, -64)).Length() < 8) { walking = false; Keys(); } if (tt == 169) Check("outOfTheRavineNow", !InThen(mo) && (mo.pos.xy - (1440, -64)).Length() < 40, Where(mo)); }
		if (At()) { Pose(mo, 1888, OFF + 400, 270); WalkTo(1888, OFF - 310); }
		if (Seg(200)) { if (walking && (mo.pos.xy - (1440, OFF - 64)).Length() < 8) { walking = false; Keys(); } if (tt == 199) Check("outOfTheRavineThen", InThen(mo) && (mo.pos.xy - (1440, OFF - 64)).Length() < 40, Where(mo)); }
		// the walls hold: from the ravine floor west into the near bank's wall
		if (At()) { Pose(mo, 1840, 640, 180); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("ravineWallHolds", mo.pos.x > 1792 && mo.pos.z < -100, Where(mo)); }
		// what joins the banks NOW now is RED's old self in 103, hung THEN: through it onto the far bank NOW
		if (At()) { Pose(mo, 1696, 330, 90); Keys(WALKKEY); }
		if (Seg(50) && tt == 49) { Keys(); Check("oldRedJoinsTheBanksNow", !InThen(mo) && mo.pos.x > 1984 && mo.pos.y < 128 && mo.pos.y > -256, Where(mo)); }
	}

	// === MODE=5: the stand and the chained wicket (points 11, 12) ===================================================
	NightStand stand;
	void StandMode(Actor mo)
	{
		if (!stand) stand = nh.stands[0];
		if (At()) Check("blueOnTheStand", stand.door == blue && !blue.carried && !blue.frame && (blue.pos.xy - stand.pos.xy).Length() < 1);
		// a real USE at BLUE on the stand: taken
		if (At()) { Pose(mo, 2752, OFF + 170, 90); PressUse(mo); }
		if (At()) Check("takenOffTheStand", h.carried == blue && stand.door == null && stand.takes == 1, h.said);
		// the hands elsewhere are as they were: carrying, another leaning door is refused (RED, on the near bank)
		if (At()) red.Used(mo);
		if (At()) Check("oneDoorOnly", h.carried == blue && !red.carried && h.said == "You can only carry one door.", h.said);
		// at the empty stand with empty hands: what it is
		if (At()) HangIn(blue, 125);
		if (At()) { Pose(mo, 2752, OFF + 170, 90); PressUse(mo); }
		if (At()) Check("emptyStandSays", stand.emptyUses == 1 && h.said.IndexOf("stand") >= 0 && h.carried == null, h.said);
		// the clocked door leaned on it: it joins nothing (both leaves out of every frame), and nothing walks through it
		if (At()) { clocked.Used(mo); Pose(mo, 2752, OFF + 170, 90); PressUse(mo); }
		if (At()) Check("clockedOnTheStand", stand.door == clocked && h.carried == null && !clocked.frame && !shadow.frame && !clocked.bInvisible
			&& shadow.bInvisible && (clocked.pos.xy - stand.pos.xy).Length() < 1 && clocked.angle == stand.angle && stand.leans == 1, h.said);
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39) { Keys(); Check("nothingWalksThroughIt", InThen(mo) && mo.pos.y < OFF + 232, Where(mo)); }
		// a colour door carried to the full stand: swapped
		if (At()) { Pose(mo, 2752, OFF + 170, 90); red.Used(mo); }
		if (At()) Check("redInHand", h.carried == red, h.said);
		if (At()) PressUse(mo);
		if (At()) Check("swapAtTheStand", stand.door == red && h.carried == clocked && stand.swaps == 1 && !red.carried && (red.pos.xy - stand.pos.xy).Length() < 1, h.said);
		// RED on the stand opens nothing: its far sides stay shut
		if (At()) { Line l1 = h.FindLine(201), l2 = h.FindLine(221); Check("redOnStandOpensNothing", l1 && l2 && (l1.flags & Line.ML_BLOCKING) && (l2.flags & Line.ML_BLOCKING), String.Format("red args[0] %d", red.args[0])); }
		// the wicket: with a door in the hands it holds
		if (At()) { Pose(mo, 3040, OFF - 72, 0); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("wicketHoldsADoor", mo.pos.x < 3072, Where(mo) .. " carrying " .. (h.carried ? h.carried.Label() : "-")); }
		// swap again (RED back in the hands); RED hung in 105 (125 holds BLUE), and through the wicket empty-handed
		if (At()) { Pose(mo, 2752, OFF + 170, 90); PressUse(mo); }
		if (At()) Check("swapBack", stand.door == clocked && h.carried == red && stand.swaps == 2, h.said);
		if (At()) { h.Hang(red, F(105)); h.carried = null; }
		if (At()) Check("emptyHands", h.carried == null && red.frame == F(105));
		if (At()) { Pose(mo, 3040, OFF - 72, 0); Keys(WALKKEY); }
		if (Seg(50) && tt == 49) { Keys(); Check("throughTheWicketEmpty", mo.pos.x > 3088 && InThen(mo), Where(mo)); }
		// monsters ignore a door on a stand: an imp walks about the yard and nothing of it changes
		if (At())
		{
			Pose(mo, 2752, OFF + 100, 90);
			imp = Monster("DoomImp", 2650, OFF + 200, 0, 0);
			Chase(imp, mo);
		}
		if (Seg(70) && tt == 69) { Check("monsterLeavesItBe", stand.door == clocked && (clocked.pos.xy - stand.pos.xy).Length() < 1 && !clocked.carried, Mon(imp)); imp.Destroy(); }
		// and taken again
		if (At()) { Pose(mo, 2752, OFF + 170, 90); PressUse(mo); }
		if (At()) Check("takenAgain", h.carried == clocked && stand.door == null && stand.takes == 2, h.said);
	}

	// === MODE=6: views (tools/smoke_NIGHT_6.cfg) =====================================================================
	int viewN;
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void OffStand(AjarDoor d)
	{
		if (nh.stands[0].door == d) nh.stands[0].door = null;
		d.SetOrigin((2620, OFF + 100, 0), false);
	}
	// The shots (tools/smoke_NIGHT_6.cfg) at about tic 70, 140, 280, 350, 490, 560, 630, 700, 770, 901, 971, 1042,
	// 1113, 1185, 1255: some 52 tics into each view.
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) mo.player.mo.bInvisible = true;
		// 0: the stop THEN at night, the shutters down but N4's, the clock going
		if (At()) View(mo, "the stop THEN at 0.40: LINE 4 and THE DOOR shut, LINE N4 open, the clock going", 480, OFF + 300, 90);
		if (Seg(69)) {}
		// 1: the clock close
		if (At()) View(mo, "the stop's clock THEN, close", 320, OFF + 560, 90, -22);
		if (Seg(69)) {}
		// 2: put on to the first bus (5.30): LINE 4 open
		if (At()) { nh.Work(Fixture(2850, 0), mo); nh.Work(Fixture(2850, 0), mo); }
		if (Seg(69)) {}                // (the shutter goes up)
		if (At()) View(mo, "put on to 5.30, the first bus: LINE 4 open, LINE N4 shut", 480, OFF + 300, 90);
		if (Seg(69)) {}
		// 3: the same stop NOW at 11.45
		if (At()) View(mo, "the stop NOW at 11.45: LINE 4 and THE DOOR open, LINE N4 shut", 480, 300, 90);
		if (Seg(69)) {}
		// 4, 5: the stopped clock NOW among clocks at 11.45: the stop's clock wound on to 23.30 and stopped there THEN;
		// the dispatcher's going (11.45 NOW)
		if (At()) { for (int k = 0; k < 4; k++) nh.Work(Fixture(2850, 0), mo); nh.Work(Fixture(2850, 1), mo); }
		if (Seg(69)) {}
		if (At()) View(mo, "the stop NOW, its clock stopped THEN at 23.30: LINE N4 open, LINE 4 and THE DOOR shut", 480, 300, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW: the stop's clock stopped at 23.30 (right) among the dispatcher's at 11.45 (left)", -150, 100, 90, -6);
		if (Seg(69)) {}
		// 6..8: the bridge THEN from the near bank, NOW, the deck THEN from the far tower
		if (At()) View(mo, "the bridge THEN from the near bank, the gate in its tower", 1776, OFF + 760, -78, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the bridge NOW from the near bank", 1776, 760, -78, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the deck THEN, from the far tower", 2140, OFF + 256, 180);
		if (Seg(69)) {}
		// 9, 10: felled: the gap after, both times
		if (At()) th.SetCause(th.FindCause(2890), 1, mo);
		if (Seg(60)) {}
		if (At()) View(mo, "the gap THEN after", 1776, OFF + 760, -78, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "the gap NOW after (the deck in the ravine)", 1776, 760, -78, 10);
		if (Seg(69)) {}
		// 11..14: the stand empty, with the clocked door, with BLUE, beside the wicket
		if (At()) OffStand(blue);
		if (At()) View(mo, "the stand empty, the wicket right", 2700, OFF - 120, 50);
		if (Seg(69)) {}
		if (At()) { clocked.Used(mo); nh.UseStand(nh.stands[0], mo); }
		if (At()) View(mo, "the stand with the clocked door", 2752, OFF + 60, 90);
		if (Seg(69)) {}
		if (At()) { h.carried = null; OffStand(clocked); clocked.SetOrigin((624, OFF + 200, 0), false); blue.Used(mo); }
		if (At()) nh.UseStand(nh.stands[0], mo);
		if (At()) View(mo, "the stand with BLUE", 2752, OFF + 60, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the stand and the chained wicket, the yard at night", 2620, OFF - 200, 40);
		if (Seg(69)) {}
		if (At()) Console.Printf("AJARTEST nightViews=1");
	}

	// === MODE=7: the fall through the clocked door (tools/smoke_NIGHT_7.cfg) ======================================
	Array<Actor> company;
	void FallViews(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.player.mo.bInvisible = true;
			HangIn(clocked, 122);
			company.Push(Monster("DoomImp", 1814, 224, 0, 0));
			company.Push(Monster("DoomImp", 1814, 288, 0, 0));
			company.Push(Monster("DoomImp", 1858, 256, 0, 0));
			company.Push(Monster("Demon", 1912, 280, 0, 0));
			company.Push(Monster("HellKnight", 1958, 225, 0, 180));
			Monster("Cacodemon", 1888, 560, 64, 270);
			for (int i = 0; i < company.Size(); i++) company[i].speed = 0;     // held on the deck (MODE=4: awake, they come for the door)
		}
		// 0: THEN, at the lever, the clocked door in 122 beside it showing NOW's tower and deck
		if (At()) View(mo, "THEN at the lever: through the clocked door in 122, NOW's deck with its company", 2030, OFF + 262, 8, 4);
		if (Seg(69)) {}
		// the lever pulled; shots every 6 tics (the cfg)
		if (At()) { Info(String.Format("lever at t=%d", level.maptime)); th.SetCause(th.FindCause(2890), 1, mo); }
		if (Seg(90)) {}
		if (At()) View(mo, "after: through the clocked door, NOW's gap", 2030, OFF + 262, 8, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "after: NOW, from the far tower's mouth down into the gap: the wreck and its company", 2008, 256, 180, 32);
		if (Seg(69)) {}
		if (At()) Console.Printf("AJARTEST nightViews=1");
	}
}
