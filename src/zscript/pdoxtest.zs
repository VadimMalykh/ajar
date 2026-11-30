// The paradox lab's checks (map PDOX, tools/map_pdox.py; pdox.zs; PLAN.md, "The
// paradox lab (built 2026-11-30)"). MAP=PDOX MODE=n tools/smoke.sh, n:
//  1  views for screenshots: room 1 NOW and THEN, the doorway, the cause thrown; room 2
//     (tools/smoke_PDOX_1.cfg shoots in the middle of each, about 55 + 80 n).
//  3  the walk-through: room 1 in two goes (go 1 THEN throws the lever at 120; go 2
//     crosses P before it, sees its earlier self THEN through the doorway, waits at G,
//     and NOW moves at that tic), on into room 2 in two goes on credit, out.
//  4  room 1: go 2 throws the lever while go 1's self is on P: the universe ends.
//  5  room 1: an earlier self's throw mimed (the cause not as it found it), and nothing
//     more of it in that go; the plate that forgets puts the cause back and forgets.
//  6  room 1: touching an earlier self THEN is the paradox.
//  7  room 2: go 2 comes up to the credit gate from the far side (it opens on credit,
//     owed the same), then is off the plate at go 1's first owed tic: the universe ends.
//  8  room 2: the way on shut to the go in debt; the plate that forgets forgets the
//     debt and puts the player back on the near side, where the way on is reached only
//     on credit again; then go 2's self pays go 1's debt on the plate while go 3 waits
//     off it, and go 3 leaves by the way on.
// THEN is NOW + (0, 4096). Room 1: N y 0..512, P x 192..320 over the trench y
// 512..832, F y 832..1152, G x 224..288 at y 1152; the doorway (frame 101, 121
// THEN) in N's east wall at y 192..256; the box west (x -400..-208); THEN's time
// door at (0, 4096 + 672). Cause 31. Room 2 (floor -64): A2 x 128..704, the
// credit gate at x 704..720 (tag 601), B2 x 720..1360, its plate at (1232, 1296),
// the way on at x 1360..1376 (tag 602), the time door at (1040, 1232), the box
// south (x 944..1136, y 880..1072).

class PdoxTest : EventHandler
{
	const OFF = 4096;
	const LEVER = 120;          // go 1's throw in MODE 3
	int tic, checks, fails, step;
	bool done, said1, said2, said3;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause cause;
	AjarCreditGate gate;
	AjarCreditWay way;
	// a view held still (MODE 1)
	int hold;
	double holdA;
	// what was seen along the way
	bool passPressed, paidAll, selfThrough, wasPaid, selfOnPlate, mineOff;
	int pdxSeen, pdxAt;
	int doneBefore;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZAtPoint(s.centerspot); }
	double PFloor() { return FZ(256, 672); }
	double GCeil() { return CZ(256, 1160); }
	bool InThen(Actor a) { return a && tn && tn.when && tn.when.InThen(a.pos.xy); }

	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void Walk(Actor mo, Vector2 v) { mo.vel.xy = v; }
	void Ahead(Actor mo, double speed) { mo.vel.xy = Actor.AngleToVector(mo.angle, speed); }

	int Room() { return th.goes ? th.fight : 0; }
	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }

	bool Nailed()
	{
		AjarFrame f = h.FindFrame(101), g = h.FindFrame(121);
		return f && g && f.door && g.door && f.door.nailer && g.door.nailer && f.door.IsClocked() && g.door.IsClocked();
	}

	void Anew(Actor mo)
	{
		let it = ThinkerIterator.Create("AjarAnew");
		AjarAnew w, best;
		while (w = AjarAnew(it.Next())) if (!best || mo.Distance2D(w) < mo.Distance2D(best)) best = w;
		if (best) best.Used(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "PDOX")) return;
		if (mode == 3 || mode == 8) Check("levelLeft", e.NextMap ~== "PDOX" && th && th.won.Find(2) < th.won.Size());
		Info(String.Format("checks %d, failed %d", checks, fails));
		CVar.FindCVar("ajar_autotest").SetInt(0);       // the next level is not to take the test up
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "PDOX")) return;
		if (level.totaltime > level.maptime + 10) return;
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return;
		if (!cause) cause = tn.FindCause(31);
		if (!gate) gate = th.PdoxGate(601);
		if (!way)
		{
			let it = ThinkerIterator.Create("AjarCreditWay");
			way = AjarCreditWay(it.Next());
		}
		int t = tic++;
		if (!th.paradox) mo.player.cheats |= CF_GODMODE;
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) %s room=%d go=%d ot=%d at=%d selves=%d cause=%d P=%d G=%d gate=%.2f way=%.2f owed=%d..%d paradox=%d health=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, InThen(mo) ? "THEN" : "NOW", Room(), GoNum(), th.ot, th.at, th.GhostsHere(),
				cause ? cause.setting : -1, PFloor(), GCeil(), gate ? gate.Opened() : -1, way ? way.Opened() : -1,
				th.PdoxOwedFirst(0), th.PdoxOwedLast(0), th.paradoxes, mo.health);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d", t, th.ot, th.takes.Size(), th.paradoxCopy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Walkthrough(mo, t);
		else if (mode == 4) LeverEarly(mo, t);
		else if (mode == 5) Mime(mo, t);
		else if (mode == 6) TouchThen(mo, t);
		else if (mode == 7) Unpaid(mo, t);
		else if (mode == 8) Refused(mo, t);
	}

	// --- go 1 of room 1 in the walk-through and in MODE 5 and 6: into THEN by the doorway ---------------
	void ThroughTheDoorway(Actor mo, int o, int from, double stopX = 380)
	{
		if (o == from) Go(mo, 470, 224, 0);
		if (o > from && o < from + 40)
		{
			if (!InThen(mo) || mo.pos.x > stopX) Ahead(mo, 8);
			else mo.vel = (0, 0, 0);
		}
	}

	// out of the box of room 1 into N, by time door 1
	void OutOfBox1(Actor mo, int o)
	{
		if (o == 3) Go(mo, -240, 256, 0);
		if (o > 3 && o <= 14) Walk(mo, (8, 0));
	}

	// out of the box of room 2 into B2
	void OutOfBox2(Actor mo, int o)
	{
		if (o == 3) Go(mo, 1040, 1040, 90);
		if (o > 3 && o <= 14) Walk(mo, (0, 8));
	}

	// room 2's go 1: through on credit (from A2 at `wait`), and nothing else
	void OnCredit(Actor mo, int o, int wait)
	{
		if (o == 5) Go(mo, 400, 1392, 0);
		if (o >= wait && o <= wait + 50) Walk(mo, (8, 0));
		if (mo.pos.x > 690 && mo.pos.x < 735 && th.PdoxPlateNow(601, mo)) passPressed = true;
	}

	// ======================================================================================
	// MODE 3: the walk-through
	void Walkthrough(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot;
		// --- room 1, go 1: THEN, the lever at LEVER, out by THEN's time door
		if (r == 1 && g == 1)
		{
			if (o == 5) Check("begun", th.fight == 1 && cause && cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && Nailed() && th.at == 0);
			ThroughTheDoorway(mo, o, 6);
			if (o == 46) Check("go1WentThen", InThen(mo) && mo.pos.x < 400 && mo.pos.x > 300, String.Format("(%d,%d)", mo.pos.x, mo.pos.y));
			if (o == 70) Go(mo, 360, OFF + 1110, 90);
			if (o == LEVER) cause.Activate(mo);
			if (o == LEVER + 1) Check("go1Threw", cause.setting == 1 && th.logs[0].cTic.Size() == 1 && th.logs[0].cTic[0] == LEVER
				&& th.logs[0].cFound[0] == 0 && th.logs[0].cMade[0] == 1);
			if (o == LEVER + 30) Check("nowFollowsGo1", PFloor() < -24 && GCeil() > 40, String.Format("P %d G %d", PFloor(), GCeil()));
			if (o == LEVER + 32) Go(mo, 60, OFF + 672, 180);
			if (o > LEVER + 32 && o < LEVER + 60) Walk(mo, (-8, 0));
		}
		// --- room 1, go 2: across P before the throw, wait at G, through it when it opens
		if (r == 1 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2) Check("causeBackAtGo2", th.at == 1 && cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && th.GhostsHere() == 1
				&& th.logs[0].cTic.Size() == 1, String.Format("setting %d P %d G %d", cause.setting, PFloor(), GCeil()));
			OutOfBox1(mo, o);
			if (o == 16) Go(mo, 200, 224, 0);
			if (o == 38)
			{
				AjarTake tk = th.takes[0];
				int j = o - 1;
				bool played = e && InThen(e) && j < tk.x.Size() && abs(e.pos.x - tk.x[j]) < 0.01 && abs(e.pos.y - tk.y[j]) < 0.01;
				Check("earlierSelfPlayedThen", played && !InThen(mo), e ? String.Format("self at (%d,%d)", e.pos.x, e.pos.y) : "no self");
				FLineTraceData ld;
				mo.LineTrace(0, 1200, 0, 0, 32, data: ld);
				Check("earlierSelfSeenThroughTheDoorway", e && ld.HitType == TRACE_HitActor && ld.HitActor == e,
					String.Format("hit %d at (%d,%d)", ld.HitType, ld.HitLocation.x, ld.HitLocation.y));
			}
			if (o == 44) Go(mo, 256, 470, 90);
			if (o > 44 && o <= 84) Walk(mo, (0, 12));
			if (o == 86) Check("go2CrossedFirst", mo.pos.y > 840 && abs(mo.pos.z) < 1 && cause.setting == 0 && e && InThen(e),
				String.Format("(%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			if (o == 88) Go(mo, 256, 1100, 90);
			if (o == LEVER) Check("asItWasBeforeTheTic", cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && !th.pdxDone);
			if (o == LEVER + 1) Check("earlierSelfThrowsAtItsTic", cause.setting == 1 && th.pdxDone == 1 && !th.pdxMimes && e && InThen(e));
			if (o == LEVER + 2) Check("nowMovesAtThatTic", PFloor() < 0 && PFloor() > -8 && GCeil() > 0 && GCeil() < 10,
				String.Format("P %.1f G %.1f", PFloor(), GCeil()));
			if (o == LEVER + 70) Check("gateOpenBridgeGone", GCeil() >= 127 && PFloor() <= -95 && !th.paradox && mo.pos.y > 1000);
			if (o == LEVER + 71) Go(mo, 256, 1120, 90);
			if (o > LEVER + 71) Walk(mo, (0, 8));
		}
		// --- out of room 1 into room 2
		if (r == 2 && !said1)
		{
			said1 = true;
			Check("room1OverRoom2Begun", th.won.Find(1) < th.won.Size() && g == 1 && mo.pos.y > 1296 && !th.paradox);
		}
		// --- room 2, go 1: through on credit; the way on shut to it; out by the time door
		if (r == 2 && g == 1)
		{
			// nothing owed yet, so the way on stands open (it shuts once this go goes on credit)
			if (o == 3) Check("room2Begun", gate && way && gate.IsShut() && th.PdoxWayOpen(602) && !th.PdoxPlateNow(601, mo) && th.PdoxOwedFirst(0) < 0);
			OnCredit(mo, o, 60);
			if (o == 112) Check("throughWithThePlateEmpty", mo.pos.x > 760 && !passPressed && th.PdoxOwedFirst(0) >= 60,
				String.Format("x %d owed from %d", mo.pos.x, th.PdoxOwedFirst(0)));
			if (o == 135)
			{
				int a = th.PdoxOwedFirst(0), b = th.PdoxOwedLast(0), n = th.logs[0].owed.Size();
				Check("shutBehindDebtKept", gate.IsShut() && !th.pdxOnCredit && n == b - a + 1 && n >= 12 && n <= 60, String.Format("owed %d..%d (%d)", a, b, n));
			}
			if (o == 200) Go(mo, 1300, 1392, 0);
			if (o > 200 && o <= 230) Walk(mo, (8, 0));
			if (o == 232) Check("wayOnShutToTheGoInDebt", way.IsShut() && mo.pos.x < 1360 && mo.pos.x > 1320 && !th.PdoxWayOpen(602),
				String.Format("x %d", mo.pos.x));
			if (o == 240) Go(mo, 1040, 1290, 270);
			if (o > 240 && o < 262) Walk(mo, (0, -8));
		}
		// --- room 2, go 2: on the plate while the earlier self comes through on credit; out by the way on
		if (r == 2 && g == 2)
		{
			int last = th.PdoxOwedLast(0), first = th.PdoxOwedFirst(0);
			AjarGhost e = Self(0);
			if (o == 2) Check("debtKeptAtGo2", th.at == 1 && th.GhostsHere() == 1 && first > 0 && gate.IsShut() && way.IsShut());
			OutOfBox2(mo, o);
			if (o == 16) { Go(mo, 1232, 1296, 90); paidAll = true; }
			if (o >= first && o <= last && !th.PdoxPlateNow(601, mo)) paidAll = false;
			if (e && e.pos.x > 760 && o <= last + 2) selfThrough = true;
			if (o == last) Check("wayShutWhileOwed", !th.PdoxWayOpen(602) && way.IsShut());
			if (o == last + 2) Check("wayOpensWhenPaid", th.PdoxWayOpen(602) && paidAll && selfThrough && !th.paradox);
			if (o == last + 16) { Check("paidAndThrough", paidAll && selfThrough && way.IsOpen() && !th.paradox); Go(mo, 1300, 1392, 0); }
			if (o > last + 16) Walk(mo, (8, 0));
		}
		if (r == 0 && said1 && !said2 && mo.pos.x > 1376)
		{
			said2 = true;
			Check("room2OverByTheWayOn", th.won.Find(2) < th.won.Size() && !th.goes && !th.paradox);
		}
		if (said2) Walk(mo, (8, 0));
	}

	// ======================================================================================
	// MODE 4: go 1 crosses P and leaves by F's time door; go 2 throws the lever before that self has crossed
	void LeverEarly(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("leverBeforeTheSelfCrossedEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& th.paradoxAt.x > 192 && th.paradoxAt.x < 320 && th.paradoxAt.y > 512 && th.paradoxAt.y < 832
					&& PFloor() < -24 && mo.health <= 0 && th.paradoxWhy.IndexOf("floor") >= 0,
					String.Format("at (%d,%d) P %d why \"%s\"", th.paradoxAt.x, th.paradoxAt.y, PFloor(), th.paradoxWhy));
			return;
		}
		if (r == 1 && g == 1)
		{
			if (o == 3) Go(mo, 256, 470, 90);
			if (o > 3 && o <= 75) Walk(mo, (0, 6));          // on P from about ot 10 to 63
			if (o == 77) Go(mo, 60, 992, 180);
			if (o > 77 && o < 100) Walk(mo, (-8, 0));
		}
		if (r == 1 && g == 2)
		{
			OutOfBox1(mo, o);
			ThroughTheDoorway(mo, o, 15, 600);
			if (o == 25) Check("go2Then", InThen(mo));
			if (o == 26) Go(mo, 416, OFF + 1110, 90);
			if (o == 27) { AjarGhost e = Self(0); Info(String.Format("the throw at ot %d, go 1's self at (%d,%d)", o, e ? e.pos.x : 0, e ? e.pos.y : 0)); cause.Activate(mo); }
			if (o == 90) Check("leverBeforeTheSelfCrossedEndsIt", false, "no end");
		}
	}

	// ======================================================================================
	// MODE 5: a throw mimed and nothing more of it; the plate that forgets
	void Mime(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot;
		if (step == 0 && r == 1 && g == 1)
		{
			ThroughTheDoorway(mo, o, 6);
			if (o == 30) Go(mo, 360, OFF + 1110, 90);
			if (o == 60 || o == 100) cause.Activate(mo);
			if (o == 101) Check("go1ThrewTwice", th.logs[0].cTic.Size() == 2 && cause.setting == 0);
			if (o == 110) Go(mo, 60, OFF + 672, 180);
			if (o > 110 && o < 140) Walk(mo, (-8, 0));
		}
		if (step == 0 && r == 1 && g == 2)
		{
			OutOfBox1(mo, o);
			ThroughTheDoorway(mo, o, 32, 600);
			if (o == 44) Go(mo, 470, OFF + 1110, 90);
			if (o == 50) cause.Activate(mo);
			if (o == 51) Check("go2ThrewFirst", cause.setting == 1);
			if (o == 61) Check("mimedNotDone", cause.setting == 1 && th.logs[0].cBroken.Size() == 1 && th.pdxMimes == 1 && th.pdxDone == 0,
				String.Format("setting %d mimes %d done %d", cause.setting, th.pdxMimes, th.pdxDone));
			if (o == 101) Check("nothingMoreInThisGo", cause.setting == 1 && th.pdxMimes == 1 && th.pdxDone == 0);
			if (o == 140) Go(mo, 60, OFF + 672, 180);
			if (o > 140 && o < 170) Walk(mo, (-8, 0));
		}
		if (step == 0 && r == 1 && g == 3)
		{
			if (o == 2) Check("backAtGo3", cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && th.GhostsHere() == 2);
			if (o == 55) Check("anEarlierSelfThrowsWhileIWait", cause.setting == 1 && PFloor() < 0, String.Format("done %d mimes %d", th.pdxDone, th.pdxMimes));
			if (o == 70) { doneBefore = th.pdxDone; Anew(mo); step = 1; }
		}
		if (step == 1 && r == 1 && g == 1)
		{
			if (o == 1) Check("anewPutsTheCauseBack", cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && !th.GhostsHere() && th.takes.Size() == 1
				&& th.logs.Size() == 1 && !th.logs[0].cTic.Size() && th.at == 1, String.Format("setting %d P %d G %d", cause.setting, PFloor(), GCeil()));
			if (o == 120) { Check("anewForgotTheThrows", cause.setting == 0 && th.pdxDone == doneBefore && PFloor() == 0); step = 2; }
		}
	}

	// ======================================================================================
	// MODE 6: touching an earlier self THEN
	void TouchThen(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("touchThenIsTheParadox", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo) && mo.health <= 0
					&& th.paradoxWhy == "" && th.paradoxAt.y > OFF, String.Format("at (%d,%d) ot %d", th.paradoxAt.x, th.paradoxAt.y, pdxAt));
			return;
		}
		if (r == 1 && g == 1)
		{
			ThroughTheDoorway(mo, o, 6, 600);
			if (o == 30) Go(mo, 300, OFF + 400, 90);
			if (o == 150) Go(mo, 60, OFF + 672, 180);
			if (o > 150 && o < 180) Walk(mo, (-8, 0));
		}
		if (r == 1 && g == 2)
		{
			OutOfBox1(mo, o);
			ThroughTheDoorway(mo, o, 33, 600);
			if (o == 45) Check("parted", th.parted.Size() > 0 && th.parted[0] && !th.paradox && InThen(mo));
			if (o == 46) Go(mo, 300, OFF + 300, 90);
			if (o > 46 && o < 100) Walk(mo, (0, 4));
			if (o == 100) Check("touchThenIsTheParadox", false, "no end");
		}
	}

	// ======================================================================================
	// MODE 7: room 2's debt not paid
	void Unpaid(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("unpaidDebtEndsItAtTheFirstOwedTic", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && pdxAt == th.PdoxOwedFirst(0)
					&& th.paradoxWhy.IndexOf("credit") >= 0 && mo.health <= 0 && !th.PdoxPlateNow(601, mo),
					String.Format("ot %d, owed from %d", pdxAt, th.PdoxOwedFirst(0)));
			return;
		}
		if (r == 1 && t == 3) Go(mo, 400, 1392, 0);
		if (r == 2 && g == 1)
		{
			OnCredit(mo, o, 60);
			if (o == 150) Go(mo, 1040, 1290, 270);
			if (o > 150 && o < 172) Walk(mo, (0, -8));
		}
		if (r == 2 && g == 2)
		{
			OutOfBox2(mo, o);
			// up to the credit gate from the far side: it opens on credit, and those tics are owed the same
			if (o == 16) Go(mo, 790, 1392, 180);
			if (o == 40) Check("farSideOpensOnCredit", th.pdxOnCredit && gate.Opened() > 0.5 && th.logs[1].owed.Size() > 0 && th.logs[1].owed[0] <= 18,
				String.Format("open %.2f owed from %d", gate.Opened(), th.PdoxOwedFirst(1)));
			if (o == 42) Go(mo, 1100, 1450, 180);
			if (o == 75)
			{
				int a = th.PdoxOwedFirst(1), b = th.PdoxOwedLast(1), n = th.logs[1].owed.Size();
				Check("farSideShutBehindDebtKept", gate.IsShut() && !th.pdxOnCredit && n == b - a + 1 && b >= 42 && b < 75,
					String.Format("owed %d..%d (%d)", a, b, n));
			}
			if (o == th.PdoxOwedFirst(0) + 5) Check("unpaidDebtEndsItAtTheFirstOwedTic", false, "no end");
		}
	}

	// ======================================================================================
	// MODE 8: the way on shut to the go in debt; the plate that forgets forgets the debt and puts the
	// player back on the near side; an earlier self pays the debt; out by the way on
	void Refused(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot;
		if (r == 1 && t == 3) Go(mo, 400, 1392, 0);         // room 2 first come into at (400, 1392), facing east
		if (step == 0 && r == 2 && g == 1)
		{
			OnCredit(mo, o, 60);
			if (o == 140) Go(mo, 1300, 1392, 0);
			if (o > 140 && o <= 200) Walk(mo, (8, 0));
			if (o == 202) Check("wayOnShutToTheGoInDebt", way.IsShut() && mo.pos.x < 1360 && mo.pos.x > 1320 && !th.PdoxWayOpen(602)
				&& o > th.PdoxOwedLast(0) + 60, String.Format("x %d owed %d..%d", mo.pos.x, th.PdoxOwedFirst(0), th.PdoxOwedLast(0)));
			if (o == 210) Go(mo, 1040, 1290, 270);
			if (o > 210 && o < 232) Walk(mo, (0, -8));
		}
		if (step == 0 && r == 2 && g == 2)
		{
			if (o == 2) Check("debtKeptAtGo2", th.PdoxOwedFirst(0) > 0 && th.GhostsHere() == 1);
			if (o == 3) { Anew(mo); step = 1; return; }      // (the blocks below are for the goes after it)
		}
		// --- after the plate that forgets: go 1 again, from the near side
		if (step == 1 && r == 2 && g == 1)
		{
			if (o == 1) Check("anewPutsYouBackOnTheNearSide", th.logs.Size() == 1 && !th.logs[0].owed.Size() && !th.GhostsHere() && th.at == 0
				&& abs(mo.pos.x - 400) < 1 && abs(mo.pos.y - 1392) < 1 && abs(Actor.deltaangle(mo.angle, 0)) < 1 && gate.IsShut() && th.PdoxWayOpen(602),
				String.Format("at (%d,%d) angle %d", mo.pos.x, mo.pos.y, mo.angle));
			// the way on stands open (nothing owed), but behind the gate, which opens to this go only on credit
			if (o == 50) Check("nearSideShutOffFromTheWayOn", mo.pos.x < 704 - 16 && gate.IsShut() && th.PdoxWayOpen(602) && !th.pdxOnCredit && !th.paradox,
				String.Format("x %d", mo.pos.x));
			if (o >= 60 && o <= 110) Walk(mo, (8, 0));          // to the way on: through the gate, on credit again
			if (mo.pos.x > 690 && mo.pos.x < 735 && th.PdoxPlateNow(601, mo)) passPressed = true;
			if (o == 112) Check("onlyOnCreditAgain", mo.pos.x > 760 && !passPressed && th.PdoxOwedFirst(0) >= 60, String.Format("x %d owed from %d", mo.pos.x, th.PdoxOwedFirst(0)));
			if (o == 140) Go(mo, 1300, 1392, 0);
			if (o > 140 && o <= 200) Walk(mo, (8, 0));
			if (o == 202) Check("wayOnShutAgain", way.IsShut() && mo.pos.x < 1360 && mo.pos.x > 1320 && !th.PdoxWayOpen(602),
				String.Format("x %d owed %d..%d", mo.pos.x, th.PdoxOwedFirst(0), th.PdoxOwedLast(0)));
			if (o == 210) Go(mo, 1040, 1290, 270);
			if (o > 210 && o < 232) Walk(mo, (0, -8));
		}
		// --- go 2: on the plate through go 1's owed tics, then out by the time door
		if (step == 1 && r == 2 && g == 2)
		{
			int last = th.PdoxOwedLast(0);
			if (last < 0) return;
			OutOfBox2(mo, o);
			if (o == 16) Go(mo, 1232, 1296, 90);
			if (o == last + 4) Go(mo, 1040, 1290, 270);
			if (o > last + 4 && o < last + 26) Walk(mo, (0, -8));
		}
		// --- go 3: off the plate, away from both selves; go 2's self pays; out by the way on
		if (step == 1 && r == 2 && g == 3)
		{
			int first = th.PdoxOwedFirst(0), last = th.PdoxOwedLast(0);
			if (last < 0) return;
			AjarGhost e1 = Self(0), e2 = Self(1);
			OutOfBox2(mo, o);
			if (o == 16) { Go(mo, 1100, 1500, 180); selfOnPlate = mineOff = true; }
			if (o >= first && o <= last)
			{
				Vector2 pl = (1232, 1296);
				if (!th.PdoxPlateNow(601, mo) || !e2 || (e2.pos.xy - pl).Length() > 40) selfOnPlate = false;
				if ((mo.pos.xy - pl).Length() < 100) mineOff = false;
			}
			if (e1 && e1.pos.x > 760 && o <= last + 2) selfThrough = true;
			if (o == last) Check("wayShutWhileOwedToGo3", !th.PdoxWayOpen(602));
			if (o == last + 2) Check("anEarlierSelfPaysTheDebt", selfOnPlate && mineOff && selfThrough && th.PdoxWayOpen(602) && !th.paradox
				&& !th.logs[1].owed.Size() && !th.logs[2].owed.Size(), String.Format("owed %d..%d, me at (%d,%d)", first, last, mo.pos.x, mo.pos.y));
			if (o == 240) Go(mo, 1300, 1392, 0);
			if (o > 240) Walk(mo, (8, 0));
		}
		if (r == 0 && step == 1 && !said2 && mo.pos.x > 1376)
		{
			said2 = true;
			Check("room2OverByTheWayOn", th.won.Find(2) < th.won.Size() && !th.goes && !th.paradox && GoNum() == 0);
		}
		if (said2) Walk(mo, (8, 0));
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
		View(mo, t, 0, 256, 40, 90, "room 1 NOW from N: P over the trench, F, G shut");
		View(mo, t, 1, 256, 1120, 270, "room 1 NOW from F, back across P");
		View(mo, t, 2, 256, OFF + 40, 90, "room 1 THEN, whole: the lever on the north wall");
		View(mo, t, 3, 200, 224, 0, "room 1 NOW: the fixed clocked doorway, THEN through it");
		if (t == 20 + 80 * 4 - 70) cause.Activate(mo);
		View(mo, t, 4, 256, 40, 90, "room 1 NOW with the cause thrown: P down, G open");
		View(mo, t, 5, 300, 1392, 0, "room 2 from A2: the credit gate");
		View(mo, t, 6, 780, 1460, -20, "room 2's far side: the plate, the way on, the time door");
	}
}
