// MAP34 "Borrowed Time", the fourth secret level (tools/map_borrowed.py; PLAN.md,
// "MAP34 "Borrowed Time", the fourth secret level: the first version, as
// decided (2026-12-01)" and "MAP34 "Borrowed Time": the first playable version").
// Its rules are the paradox lab's (pdox.zs, with two credit gates in one room);
// here only room 1's line, and the tests.
//
// MAP=MAP34 MODE=n tools/smoke.sh, n:
//  1  views (tools/smoke_MAP34_1.cfg shoots in the middle of each, about 55 + 80 n).
//  3  the walk-through, on foot: room 1 (the bars stop the walk; the shot through
//     the doorway THEN opens the wall), room 2 in two goes (the lab's room 1),
//     room 3 in two goes (go 1 throws the lever twice THEN; go 2 crosses bridge 1
//     before the first throw, bridge 2 between them, bridge 3 after), room 4 in two
//     goes (the lab's room 2), room 5 in two goes (go 1 through C1 after 0:10, waits
//     in the middle room, through C2, out by the time door; go 2 holds C1's plate,
//     runs to C2's and holds it, and leaves by the way on), the level left.
//  4  room 3: go 1 crosses bridge 1 late; go 2 throws the lever before it has: the
//     universe ends when go 1's self reaches bridge 1.
//  5  room 3: one body alone: over bridge 1, the lever, back over bridge 2 to
//     island 2, and no further (bridge 3 is down; north of island 2 is trench 3).
//  6  room 5 rushed: go 1 straight through both gates; go 2 holds C1's plate and
//     runs for C2's: it is not there in time, and the universe ends at go 1's
//     passage of C2.
// THEN is NOW + (0, 8192). Room 1 (floor 64): H1 x 0..512, y -704..-192, the
// barred doorway (frame 101, 121 THEN) in its east wall at y -320..-256, the
// target THEN at (12, -288), the wall (tag 10) at y -192..-176, cause 30. Room 2
// (floor 0): the lab's room 1 at (0, 0), cause 31, doorway 102. Room 3 (floor
// -64): the near side y 1296..1616, trench 1 to 1936 (bridge 1 x 192..320),
// island 1 to 2256, trench 2 to 2576, island 2 to 2896, trench 3 to 3216, the far
// side to 3536, the passage to 3664; the doorway 103 in island 1's east wall at y
// 2064..2128, the lever THEN on that wall at y 2136..2200; cause 32; the box west
// (x -400..-208, y 1360..1552). Room 4 (floor -128): the lab's room 2 moved 2368
// north (the gate 601 at x 704, its plate (1136, 3664), the way on 602 at x
// 1360..1376, the box y 3248..3440). Room 5 (floor -192): the near side x
// 1600..1920, C1 (611) at x 1920..1936, the middle to 2448, C2 (612) to 2464, the
// far side x 2464..2784, y 2544..4976, the time door at (2784, 3760), C1's plate
// (2744, 2640), C2's (2744, 4880), the way on (613) at y 4976..4992, x
// 2592..2656; the exit at y 5120.

class Map34Handler : EventHandler
{
	bool said;
	AjarThenCause wall;

	override void WorldTick()
	{
		if (said || !(level.mapname ~== "MAP34")) return;
		let tn = AjarThenHandler.Get();
		if (!tn) return;
		if (!wall) wall = tn.FindCause(30);
		if (!wall || wall.setting != 1) return;
		said = true;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say("You changed the past. The wall was never built.");
	}
}

class Map34Test : EventHandler
{
	const OFF = 8192;
	const FOOT = 8;             // on foot: a walk
	const RUN = 16;             // running
	const NOT_BEFORE = 350;     // the credit gates' 0:10 (room 4's, room 5's C1)
	const LEVER2 = 240;         // room 2: go 1's throw
	const T1 = 280;             // room 3: go 1's two throws
	const T2 = 455;
	const WAIT5 = 640;          // room 5: go 1 sets out from the middle room for C2
	const RUN_PLATES = 140;     // room 5: from one plate to the other, running (2240 at 16 a tic)
	int tic, checks, fails, step, stage;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause c1, c2, c3;
	AjarCreditGate g4, g51, g52;
	AjarCreditWay w4, w5;
	int hold;
	double holdA;
	int legKey, legNow, legAt;
	bool seen, paid1, paid2, selfThrough;
	int pdxSeen, pdxAt, doneAt, refusalsAt, owedAt;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	// the last line of a mode that does not leave the level (it ends in the paradox, or stands still)
	bool summed;
	void Sum() { if (summed) return; summed = true; Info(String.Format("checks %d, failed %d", checks, fails)); }

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZAtPoint(s.centerspot); }
	double WallTop() { return CZ(256, -184); }
	double Bridge(int n) { return FZ(256, 1776 + (n - 1) * 640); }
	bool InThen(Actor a) { return a && tn && tn.when && tn.when.InThen(a.pos.xy); }

	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	// On foot towards p: true (and standing) once there. Through a portal: a p beyond it.
	bool To(Actor mo, Vector2 p, double speed = FOOT)
	{
		Vector2 d = p - mo.pos.xy;
		double n = d.Length();
		if (n <= speed) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.vel.xy = d / n * speed;
		return false;
	}
	// the legs of this go's walk (by the test's own tic): Leg(n) while leg n is the one; Next() on to the next
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = tic; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = tic; }
	void Leg2(Actor mo, int n, int key, Vector2 p, double speed = FOOT) { if (Leg(n, key) && To(mo, p, speed)) Next(); }
	int Since() { return tic - legAt; }

	// a real USE: the engine's own, looking where the player looks
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}

	int Room() { return th.goes ? th.fight : 0; }
	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }
	bool Plate(int tag, Actor mo) { return th.PdoxPlateNow(tag, mo); }

	bool Nailed(int a, int b)
	{
		AjarFrame f = h.FindFrame(a), g = h.FindFrame(b);
		return f && g && f.door && g.door && f.door.nailer && g.door.nailer && f.door.IsClocked() && g.door.IsClocked();
	}

	AjarCreditGate Gate(int tag) { return th.PdoxGate(tag); }
	AjarCreditWay Way(int tag)
	{
		let it = ThinkerIterator.Create("AjarCreditWay");
		AjarCreditWay w;
		while (w = AjarCreditWay(it.Next())) if (w.args[0] == tag) return w;
		return null;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "MAP34")) return;
		if (mode == 3) Check("levelLeft", e.NextMap ~== "MAP34" && th && th.won.Find(5) < th.won.Size() && stage == 2);
		Sum();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // the next level is not to take the test up
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "MAP34")) return;
		if (level.totaltime > level.maptime + 10) return;
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return;
		if (!c1) c1 = tn.FindCause(30);
		if (!c2) c2 = tn.FindCause(31);
		if (!c3) c3 = tn.FindCause(32);
		if (!g4) { g4 = Gate(601); g51 = Gate(611); g52 = Gate(612); w4 = Way(602); w5 = Way(613); }
		int t = tic++;
		if (!th.paradox) mo.player.cheats |= CF_GODMODE;
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) %s room=%d go=%d ot=%d at=%d selves=%d causes=%d,%d,%d wall=%d bridges=%d,%d,%d owed=%d..%d paradox=%d health=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, InThen(mo) ? "THEN" : "NOW", Room(), GoNum(), th.ot, th.at, th.GhostsHere(),
				c1 ? c1.setting : -1, c2 ? c2.setting : -1, c3 ? c3.setting : -1, WallTop(), Bridge(1), Bridge(2), Bridge(3),
				th.PdoxOwedFirst(0), th.PdoxOwedLast(0), th.paradoxes, mo.health);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d", t, th.ot, th.takes.Size(), th.paradoxCopy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Walkthrough(mo, t);
		else if (mode == 4) EarlyThrow(mo, t);
		else if (mode == 5) Alone(mo, t);
		else if (mode == 6) Rushed(mo, t);
	}

	// ======================================================================================
	// MODE 3: the walk-through
	void Walkthrough(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (th.paradox)
		{
			if (t == pdxSeen) Check("noParadoxOnTheWay", false, String.Format("room %d go %d ot %d why \"%s\"", r, g, o, th.paradoxWhy));
			return;
		}
		// --- room 1: the bars, the shot, the wall
		if (stage == 0)
		{
			if (t == 5) Check("room1Begun", c1 && c1.setting == 0 && WallTop() < 64.5 && Nailed(101, 121) && !th.goes,
				String.Format("cause %d wall %d", c1 ? c1.setting : -1, WallTop()));
			if (t < 6) return;
			Leg2(mo, 0, 1, (128, -660));
			Leg2(mo, 1, 1, (400, -288));
			if (Leg(2, 1))
			{
				mo.angle = 0;
				if (Since() < 40) mo.vel.xy = (FOOT, 0);
				else
				{
					Check("barsStopTheWalk", mo.pos.x <= 512 - 16 + 0.5 && mo.pos.x > 470 && !InThen(mo) && c1.setting == 0,
						String.Format("at (%d,%d)", mo.pos.x, mo.pos.y));
					Next();
				}
			}
			if (Leg(3, 1))
			{
				mo.vel.xy = (0, 0);
				mo.angle = 0; mo.pitch = 0;
				FLineTraceData ld;
				mo.LineTrace(0, 2000, 0, 0, 32, data: ld);
				Check("targetSeenThroughTheBars", ld.HitType == TRACE_HitActor && ld.HitActor is "AjarThenTarget" && InThen(ld.HitActor),
					String.Format("hit type %d %s at (%d,%d)", ld.HitType, ld.HitActor ? ld.HitActor.GetClassName() : 'none', ld.HitActor ? ld.HitActor.pos.x : 0, ld.HitActor ? ld.HitActor.pos.y : 0));
				mo.LineAttack(0, 4096, 0, 10, 'Hitscan', "BulletPuff");
				Next();
			}
			if (Leg(4, 1) && Since() == 3)
			{
				Check("theShotChangesThePast", c1.setting == 1 && Said() == "You changed the past. The wall was never built.", Said());
				Next();
			}
			if (Leg(5, 1) && Since() == 80)
			{
				Check("theWallWasNeverBuilt", WallTop() >= 64 + 120 && !th.goes, String.Format("wall top %d", WallTop()));
				Next();
			}
			Leg2(mo, 6, 1, (256, -240));
			if (Leg(7, 1)) To(mo, (256, 120));
			if (r == 2)
			{
				stage = 1;
				Check("room2BegunPastTheDrop", g == 1 && mo.pos.y >= 16 && mo.pos.y < 64, String.Format("y %d", mo.pos.y));
			}
			return;
		}
		// --- room 2, go 1: THEN through the doorway to the lever, thrown by USE at LEVER2; out by THEN's time door
		if (r == 2 && g == 1)
		{
			if (o == 5) Check("room2Begun", c2.setting == 0 && FZ(256, 672) == 0 && CZ(256, 1160) == 0 && Nailed(102, 122));
			Leg2(mo, 0, key, (440, 224));
			if (Leg(1, key) && (!InThen(mo) ? To(mo, (600, 224)) : true)) Next();
			Leg2(mo, 2, key, (440, OFF + 224));
			if (Leg(3, key) && To(mo, (480, OFF + 296)))
			{
				Check("r2go1AtTheLeverOnFoot", o < LEVER2 - 60, String.Format("ot %d", o));
				mo.angle = 0;
				Next();
			}
			if (o == LEVER2) { mo.angle = 0; PressUse(mo); }
			if (o == LEVER2 + 1) Check("r2go1ThrewByUse", c2.setting == 1 && th.logs[0].cTic.Size() == 1 && th.logs[0].cTic[0] == LEVER2
				&& SaidStarts("The lever is thrown at 0:06 of this go."), Said());
			if (o > LEVER2 + 32 && Leg(4, key) && To(mo, (-40, OFF + 672))) Next();
		}
		// --- room 2, go 2: out of the box; the earlier self seen through the doorway; across P before the throw
		if (r == 2 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2) { doneAt = th.pdxDone; Check("r2backAtGo2", th.at == 1 && c2.setting == 0 && FZ(256, 672) == 0 && CZ(256, 1160) == 0 && th.GhostsHere() == 1); }
			if (o >= 3) Leg2(mo, 0, key, (100, 224));
			if (Leg(1, key))
			{
				mo.angle = 0;
				FLineTraceData ld;
				mo.LineTrace(0, 1200, 0, 0, 32, data: ld);
				if (e && ld.HitType == TRACE_HitActor && ld.HitActor == e && InThen(e)) seen = true;
				if (o == 70) { Check("r2earlierSelfSeenThroughTheDoorway", seen); Next(); }
			}
			Leg2(mo, 2, key, (256, 470));
			if (Leg(3, key) && To(mo, (256, 1100)))
			{
				Check("r2go2CrossedBeforeTheThrow", o < LEVER2 && abs(mo.pos.z) < 1 && c2.setting == 0, String.Format("ot %d", o));
				Next();
			}
			if (o == LEVER2 + 1) Check("r2earlierSelfThrows", c2.setting == 1 && th.pdxDone == doneAt + 1);
			if (o == LEVER2 + 70) Check("r2gateOpenBridgeGone", CZ(256, 1160) >= 127 && FZ(256, 672) <= -95 && mo.pos.y > 1000);
			if (o > LEVER2 + 71 && Leg(4, key)) To(mo, (256, 1420));
		}
		// --- room 3, go 1: over bridge 1, THEN through the doorway, the lever by USE at T1 and T2, out THEN
		if (r == 3 && g == 1)
		{
			if (o == 5) Check("room3Begun", th.won.Find(2) < th.won.Size() && c3.setting == 0 && Bridge(1) == -64 && Bridge(2) == -160 && Bridge(3) == -64
				&& Nailed(103, 123), String.Format("bridges %d %d %d", Bridge(1), Bridge(2), Bridge(3)));
			Leg2(mo, 0, key, (256, 1580));
			Leg2(mo, 1, key, (256, 2000));
			Leg2(mo, 2, key, (440, 2096));
			if (Leg(3, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 4, key, (440, OFF + 2096));
			if (Leg(5, key) && To(mo, (480, OFF + 2168)))
			{
				Check("r3go1AtTheLeverOnFoot", o < T1 - 40 && InThen(mo), String.Format("ot %d", o));
				mo.angle = 0;
				Next();
			}
			if (o == T1 || o == T2) { mo.angle = 0; PressUse(mo); }
			if (o == T1 + 1) Check("r3firstThrowByUse", c3.setting == 1 && SaidStarts("The lever is thrown at 0:08 of this go."), Said());
			if (o == T1 + 70) Check("r3bridgesFollowTheThrow", Bridge(1) <= -159 && Bridge(2) >= -65 && Bridge(3) <= -159,
				String.Format("bridges %d %d %d", Bridge(1), Bridge(2), Bridge(3)));
			if (o == T2 + 1) Check("r3secondThrowPutsItBack", c3.setting == 0 && th.logs[0].cTic.Size() == 2 && SaidStarts("The lever is thrown at 0:13 of this go."), Said());
			if (o > T2 + 2 && Leg(6, key) && To(mo, (-40, OFF + 2096))) Next();
		}
		// --- room 3, go 2: bridge 1 before T1, bridge 2 between the throws, bridge 3 after
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				doneAt = th.pdxDone;
				Check("r3backAtGo2", th.at == 1 && c3.setting == 0 && Bridge(1) == -64 && Bridge(2) == -160 && Bridge(3) == -64 && th.GhostsHere() == 1
					&& th.logs[0].cTic.Size() == 2);
			}
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1560));
			if (Leg(2, key) && o >= 150) Next();                // behind its earlier self, which is THEN by now
			if (Leg(3, key) && To(mo, (256, 2200)))
			{
				Check("r3go2OnIsland1BeforeT1", o < T1 && c3.setting == 0 && abs(mo.pos.z + 64) < 1 && e && InThen(e), String.Format("ot %d", o));
				Next();
			}
			if (o == T1 + 1) Check("r3selfThrowsAtT1", c3.setting == 1 && th.pdxDone == doneAt + 1);
			if (Leg(4, key) && o > T1 && Bridge(2) >= -64.5) Next();
			if (Leg(5, key) && To(mo, (256, 2650)))
			{
				Check("r3go2OnIsland2BeforeT2", o > T1 && o < T2 && c3.setting == 1 && abs(mo.pos.z + 64) < 1, String.Format("ot %d", o));
				Next();
			}
			if (o == T2 + 1) Check("r3selfThrowsAtT2", c3.setting == 0 && th.pdxDone == doneAt + 2 && !th.pdxMimes);
			if (Leg(6, key) && o > T2 && Bridge(3) >= -64.5) Next();
			if (Leg(7, key) && To(mo, (256, 3300)))
			{
				Check("r3go2OnTheFarSide", o > T2 && abs(mo.pos.z + 64) < 1 && !th.paradox, String.Format("ot %d z %d", o, mo.pos.z));
				Next();
			}
			if (Leg(8, key)) To(mo, (256, 3760));
		}
		// --- room 4 (the lab's room 2): go 1 refused, through on credit, refused at the way on, out by the time door
		if (r == 4 && g == 1)
		{
			if (o == 3) Check("room4Begun", th.won.Find(3) < th.won.Size() && g4 && w4 && g4.IsShut() && th.PdoxWayOpen(602) && th.PdoxOwedFirst(0) < 0);
			if (Leg(0, key) && To(mo, (620, 3760))) Next();
			if (Leg(1, key) && Since() == 10)
			{
				Check("r4gateRefusesBeforeTen", g4.IsShut() && Said() == "This gate opens no sooner than 0:10." && th.PdoxOwedFirst(0) < 0, Said());
				Next();
			}
			if (Leg(2, key) && o >= NOT_BEFORE + 5) Next();
			if (Leg(3, key) && To(mo, (790, 3760)))
			{
				int n = th.logs[0].owed.Size();
				Check("r4throughOnCredit", n >= 4 && n <= 9 && th.PdoxOwedFirst(0) >= NOT_BEFORE && SaidStarts("The gate let you through, and nobody held it open."),
					String.Format("owed %d..%d (%d)", th.PdoxOwedFirst(0), th.PdoxOwedLast(0), n));
				Next();
			}
			if (Leg(4, key) && To(mo, (1330, 3760))) Next();
			if (Leg(5, key) && Since() == 5)
			{
				Check("r4wayOnShutToTheGoInDebt", w4.IsShut() && !th.PdoxWayOpen(602) && Said() == "Not yet: the gate has still to be held open for the self who came through it.", Said());
				Next();
			}
			Leg2(mo, 6, key, (1040, 3760));
			Leg2(mo, 7, key, (1040, 3668));
			if (Leg(8, key)) To(mo, (1040, 3518));
		}
		// --- room 4, go 2: from the box to the plate, held for the earlier self, out by the way on to room 5
		if (r == 4 && g == 2)
		{
			int first = th.PdoxOwedFirst(0), last = th.PdoxOwedLast(0);
			AjarGhost e = Self(0);
			if (o == 2) Check("r4debtKeptAtGo2", th.at == 1 && th.GhostsHere() == 1 && first > 0 && g4.IsShut() && w4.IsShut());
			if (o >= 3) Leg2(mo, 0, key, (1040, 3618));
			Leg2(mo, 1, key, (1136, 3664));
			if (Leg(2, key)) { Check("r4go2OnThePlateInTime", Plate(601, mo) && o < first, String.Format("ot %d, owed from %d", o, first)); paid1 = true; Next(); }
			if (o >= first && o <= last && !Plate(601, mo)) paid1 = false;
			if (Leg(3, key) && o > last && e && !g4.Holds(e)) Next();
			Leg2(mo, 4, key, (1136, 3728));
			if (Leg(5, key) && To(mo, (1300, 3760)))
			{
				Check("r4paidTheWayOnOpens", paid1 && th.PdoxWayOpen(602) && !th.paradox);
				Next();
			}
			if (Leg(6, key)) To(mo, (1700, 3760));
		}
		// --- room 5, go 1: C1 after 0:10, a wait in the middle room, C2, out by the time door
		if (r == 5 && g == 1)
		{
			if (o == 3) refusalsAt = th.pdxRefusals;
			if (o == 3) Check("room5Begun", th.won.Find(4) < th.won.Size() && g51 && g52 && w5 && g51.IsShut() && g52.IsShut() && th.PdoxWayOpen(613)
				&& th.PdoxOwedFirst(0) < 0);
			if (Leg(0, key) && To(mo, (1840, 3760))) Next();
			if (Leg(1, key) && Since() == 10)
			{
				Check("r5c1RefusesBeforeTen", g51.IsShut() && Said() == "This gate opens no sooner than 0:10." && th.pdxRefusals == refusalsAt + 1, Said());
				Next();
			}
			if (Leg(2, key) && o >= NOT_BEFORE + 5) Next();
			if (Leg(3, key) && To(mo, (2100, 3760)))
			{
				int n = th.PdoxOwedCount(0, 611);
				Check("r5throughC1OnCredit", n >= 4 && n <= 9 && th.PdoxOwedFirstOf(0, 611) >= NOT_BEFORE && !th.PdoxOwedCount(0, 612)
					&& SaidStarts("The gate let you through, and nobody held it open."), String.Format("owed %d..%d (%d)", th.PdoxOwedFirstOf(0, 611), th.PdoxOwedLastOf(0, 611), n));
				owedAt = th.pdxPassSaid;
				Next();
			}
			if (Leg(4, key) && To(mo, (2300, 3760))) Next();
			if (Leg(5, key) && o >= WAIT5)
			{
				Check("r5waitedInTheMiddleC2Shut", g52.IsShut() && g51.IsShut() && !th.PdoxOwedCount(0, 612));
				Next();
			}
			if (Leg(6, key) && To(mo, (2560, 3760)))
			{
				int n = th.PdoxOwedCount(0, 612);
				Check("r5throughC2OnCreditNoWait", n >= 4 && n <= 9 && th.PdoxOwedFirstOf(0, 612) >= WAIT5 && th.pdxRefusals == refusalsAt + 1 && th.pdxPassSaid == owedAt + 1
					&& th.PdoxOwedFirstOf(0, 612) - th.PdoxOwedLastOf(0, 611) > RUN_PLATES + 12,
					String.Format("C2 owed %d..%d (%d), C1's last %d", th.PdoxOwedFirstOf(0, 612), th.PdoxOwedLastOf(0, 612), n, th.PdoxOwedLastOf(0, 611)));
				Next();
			}
			if (Leg(7, key) && To(mo, (2740, 3760)))
			{
				Check("r5wayOnShutToGo1", w5.IsShut() && !th.PdoxWayOpen(613));
				Next();
			}
			if (Leg(8, key)) To(mo, (2860, 3760));
		}
		// --- room 5, go 2: C1's plate, then running to C2's, both held; out by the way on
		if (r == 5 && g == 2)
		{
			int f1 = th.PdoxOwedFirstOf(0, 611), l1 = th.PdoxOwedLastOf(0, 611), f2 = th.PdoxOwedFirstOf(0, 612), l2 = th.PdoxOwedLastOf(0, 612);
			AjarGhost e = Self(0);
			if (o == 2) Check("r5bothDebtsKeptAtGo2", th.at == 1 && th.GhostsHere() == 1 && f1 > 0 && f2 > l1 && g51.IsShut() && g52.IsShut() && w5.IsShut());
			if (o >= 3) Leg2(mo, 0, key, (2700, 3760));
			Leg2(mo, 1, key, (2744, 2640));
			if (Leg(2, key)) { Check("r5onC1sPlateInTime", Plate(611, mo) && o < f1, String.Format("ot %d, owed from %d", o, f1)); paid1 = true; Next(); }
			if (o >= f1 && o <= l1 && !Plate(611, mo)) paid1 = false;
			if (Leg(3, key) && o > l1 && e && !g51.Holds(e)) Next();
			if (Leg(4, key) && To(mo, (2744, 4880), RUN))
			{
				Check("r5onC2sPlateInTimeRunning", Plate(612, mo) && o < f2 - 12, String.Format("ot %d, owed from %d", o, f2));
				paid2 = true;
				Next();
			}
			if (o >= f2 && o <= l2 && !Plate(612, mo)) paid2 = false;
			if (e && e.pos.x - e.radius > 2464 && o <= l2 + 4) selfThrough = true;
			if (o == l2) Check("r5wayShutWhileOwed", !th.PdoxWayOpen(613));
			if (Leg(5, key) && o > l2 && e && !g52.Holds(e)) Next();
			if (Leg(6, key) && Since() == 4)
			{
				Check("r5oneLaterSelfPaysBoth", paid1 && paid2 && selfThrough && th.PdoxWayOpen(613) && !th.paradox && !th.logs[1].owed.Size(),
					String.Format("paid %d %d through %d", paid1, paid2, selfThrough));
				Next();
			}
			Leg2(mo, 7, key, (2624, 4930));
			if (Leg(8, key)) To(mo, (2624, 5160));
		}
		if (r == 0 && stage == 1 && mo.pos.x > 1300 && mo.pos.x < 1700 && mo.pos.y < 4000) To(mo, (1700, 3760));     // room 4 to room 5: out of every room
		if (r == 0 && stage == 1 && mo.pos.y > 4992)
		{
			stage = 2;
			Check("room5OverByTheWayOn", th.won.Find(5) < th.won.Size() && !th.goes && !th.paradox);
		}
		if (stage == 2) To(mo, (2624, 5160));
	}

	// ======================================================================================
	// MODE 4: room 3: go 1 crosses bridge 1 late; go 2 throws the lever before it has
	void EarlyThrow(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 400, 1400, 90);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("throwBeforeTheSelfCrossedEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16 && th.paradoxAt.y > 1616 - 24 && th.paradoxAt.y < 1700
					&& pdxAt > 300 && Bridge(1) < -150 && mo.health <= 0
					&& th.paradoxWhy.IndexOf("You changed the past") == 0 && th.paradoxWhy.IndexOf("This timeline cannot be.") > 0,
					String.Format("ot %d at (%d,%d) bridge 1 %d why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, Bridge(1), th.paradoxWhy));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 3 && g == 1)
		{
			if (o >= 300 && Leg(0, key) && To(mo, (256, 1580))) Next();
			Leg2(mo, 1, key, (256, 2000));
			Leg2(mo, 2, key, (100, 2096));
			if (Leg(3, key)) To(mo, (-40, 2096));                  // out by island 1's time door
		}
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1580));
			Leg2(mo, 2, key, (256, 2000));
			Leg2(mo, 3, key, (440, 2096));
			if (Leg(4, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 5, key, (440, OFF + 2096));
			if (Leg(6, key) && To(mo, (480, OFF + 2168)))
			{
				mo.angle = 0;
				Check("go2AtTheLeverBeforeTheSelfCrossed", e && e.pos.y < 1600 && o < 250, e ? String.Format("ot %d, go 1's self at (%d,%d)", o, e.pos.x, e.pos.y) : "no self");
				PressUse(mo);
				Next();
			}
			if (Leg(7, key) && Since() == 1) { Check("thrownEarly", c3.setting == 1); Next(); }
			if (o == 600) { Check("throwBeforeTheSelfCrossedEndsIt", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 5: room 3 in one body: no further than island 2
	void Alone(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 256, 1400, 90);
		if (r != 3 || g != 1) return;
		Leg2(mo, 0, key, (256, 2000));
		Leg2(mo, 1, key, (440, 2096));
		if (Leg(2, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
		Leg2(mo, 3, key, (440, OFF + 2096));
		if (Leg(4, key) && To(mo, (480, OFF + 2168))) { mo.angle = 0; PressUse(mo); Next(); }
		if (Leg(5, key) && Since() == 70)
		{
			Check("aloneThrown", c3.setting == 1 && Bridge(1) < -150 && Bridge(2) > -65 && Bridge(3) < -150,
				String.Format("bridges %d %d %d", Bridge(1), Bridge(2), Bridge(3)));
			Next();
		}
		Leg2(mo, 6, key, (440, OFF + 2096));
		if (Leg(7, key) && (InThen(mo) ? To(mo, (600, OFF + 2096)) : true)) Next();     // back through the doorway
		Leg2(mo, 8, key, (256, 2200));
		Leg2(mo, 9, key, (256, 2850));
		if (Leg(10, key))
		{
			Check("aloneOnIsland2", abs(mo.pos.z + 64) < 1 && mo.pos.y > 2576 && Bridge(3) < -150 && !InThen(mo), String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			Next();
		}
		if (Leg(11, key) && (To(mo, (256, 3300)) || Since() >= 150))
		{
			Check("aloneNoFurtherThanIsland2", mo.pos.y < 3216 && mo.pos.z < -150 && c3.setting == 1 && !th.paradox,
				String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			Next();
			Sum();
		}
	}

	// ======================================================================================
	// MODE 6: room 5 rushed: one later self cannot pay both
	void Rushed(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 1700, 3760, 0);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("oneSelfCannotPayBothWhenRushed", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && pdxAt == th.PdoxOwedFirstOf(0, 612)
					&& th.paradoxWhy == "Your earlier self came through the gate at this moment,\nand nobody held it open. This timeline cannot be."
					&& paid1 && !Plate(612, mo) && mo.health <= 0,
					String.Format("ot %d, C2 owed from %d, me at (%d,%d)", pdxAt, th.PdoxOwedFirstOf(0, 612), mo.pos.x, mo.pos.y));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 5 && g == 1)
		{
			if (Leg(0, key) && To(mo, (1840, 3760))) Next();
			if (Leg(1, key) && o >= NOT_BEFORE + 5) Next();
			Leg2(mo, 2, key, (2740, 3760));                      // straight through C1, the middle room and C2
			if (Leg(3, key)) To(mo, (2860, 3760));
		}
		if (r == 5 && g == 2)
		{
			int f1 = th.PdoxOwedFirstOf(0, 611), l1 = th.PdoxOwedLastOf(0, 611), f2 = th.PdoxOwedFirstOf(0, 612);
			AjarGhost e = Self(0);
			if (o == 2) Check("rushedTooLittleTimeBetween", f1 > 0 && f2 > l1 && f2 - l1 < RUN_PLATES, String.Format("C1 owed to %d, C2 from %d", l1, f2));
			if (o >= 3) Leg2(mo, 0, key, (2700, 3760));
			Leg2(mo, 1, key, (2744, 2640));
			if (Leg(2, key)) { Check("rushedOnC1sPlateInTime", Plate(611, mo) && o < f1); paid1 = true; Next(); }
			if (o >= f1 && o <= l1 && !Plate(611, mo)) paid1 = false;
			if (Leg(3, key) && o > l1 && e && !g51.Holds(e)) Next();
			if (Leg(4, key)) To(mo, (2744, 4880), RUN);
			if (f2 > 0 && o == f2 + 5) { Check("oneSelfCannotPayBothWhenRushed", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 1: views. A view every 80 tics from t = 20, held 70; the shot is about 35 into it.
	void View(PlayerPawn mo, int t, int n, double x, double y, double ang, string what)
	{
		if (t == 20 + 80 * n)
		{
			Go(mo, x, y, ang);
			holdA = ang;
			Info(String.Format("view %d: %s t=%d", n, what, t));
		}
		if (t > 20 + 80 * n && t < 90 + 80 * n) { mo.vel = (0, 0, 0); mo.angle = holdA; mo.pitch = 0; }
	}

	void Views(PlayerPawn mo, int t)
	{
		View(mo, t, 0, 128, -740, 60, "room 1 from the way in: the walled way on, the barred doorway at the side");
		View(mo, t, 1, 380, -288, 0, "room 1 at the doorway: the bars, THEN through them, the target");
		View(mo, t, 2, 256, 1340, 90, "room 3 from the near side: the three trenches and bridges");
		View(mo, t, 3, 300, OFF + 1980, 40, "room 3 THEN: the lever by the doorway");
		View(mo, t, 4, 1700, 3760, 0, "room 5's near side: C1");
		View(mo, t, 5, 2100, 3760, 0, "room 5's middle room: C2");
		View(mo, t, 6, 2600, 3700, 270, "room 5's far side to the south: C1's plate on its band");
		View(mo, t, 7, 2600, 3820, 90, "room 5's far side to the north: C2's plate, the way on");
	}
}
