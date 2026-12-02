// The paradox lab's checks (map PDOX, tools/map_pdox.py; pdox.zs; PLAN.md, "The
// paradox lab (built 2026-11-30)" and "The paradox lab after Vadim's first
// play (2026-12-01)"). MAP=PDOX MODE=n tools/smoke.sh, n:
//  1  views for screenshots: room 1 NOW and THEN, the doorway and the lever by it,
//     the cause thrown; room 2 (tools/smoke_PDOX_1.cfg shoots in the middle of each,
//     about 55 + 80 n).
//  3  the walk-through, on foot where the timing is what the rule is about: room 1 in
//     two goes (go 1 THEN to the lever by the doorway, throws at LEVER; go 2 sees its
//     earlier self through the doorway, crosses P before the throw, waits at G, and
//     NOW moves at that tic), on into room 2 in two goes: go 1 is refused before 0:10,
//     passes on credit after, lingers (nothing more owed), is refused at the way on;
//     go 2 walks from the box to the plate, holds the gate for its earlier self, steps
//     off once that self is through (no paradox), and leaves by the way on.
//  4  room 1, Vadim's first play turned round: go 1 waits and crosses P late (from
//     ot 250); go 2 walks to the lever and throws it at ot 150: the universe ends
//     when go 1's self reaches P.
//  5  room 1: an earlier self's throw mimed (the cause not as it found it), and nothing
//     more of it in that go; the plate that forgets puts the cause back and forgets.
//  6  room 1: touching an earlier self THEN is the paradox.
//  7  room 2: go 2 comes up to the gate from the far side before 0:10 (refused) and
//     after (it opens; its passage is owed, the waiting not), comes back through it on
//     credit, and is off the plate at go 1's owed tics: no end (2026-12-02, "a moment
//     nobody held stays owed"); the gate opens for go 1's self as it did in its go, the
//     line names that moment, and the way on stays shut to go 2. Go 3 waits in the box,
//     stands on the plate through go 1's and go 2's owed tics, and leaves by the way on.
//  8  room 2: the way on shut to the go in debt; the plate that forgets puts the player
//     back on the near side owing nothing, where the way on is reached only on credit
//     again; then go 2 walks to the plate and holds the gate for go 1's self while go 3
//     waits off it; go 3 leaves by the way on.
// THEN is NOW + (0, 4096). Room 1: N y 0..512, P x 192..320 over the trench y
// 512..832, F y 832..1152, G x 224..288 at y 1152; the doorway (frame 101, 121
// THEN) in N's east wall at y 192..256, the lever THEN on that wall at y 264..328;
// the box west (x -400..-208); THEN's time door at (0, 4096 + 672). Cause 31.
// Room 2 (floor -64): A2 x 128..704, the credit gate at x 704..720 (tag 601; not
// before 0:10), B2 x 720..1360, its plate at (1136, 1296), the way on at x
// 1360..1376 (tag 602), the time door at (1040, 1232), the box south (x
// 944..1136, y 880..1072).

class PdoxTest : EventHandler
{
	const OFF = 4096;
	const LEVER = 240;          // go 1's throw in MODE 3
	const FOOT = 8;             // on foot: a walk
	const NOT_BEFORE = 350;     // the credit gate's 0:10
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
	// legs of a walk on foot, per go
	int legKey, legNow, legAt;
	// what was seen along the way
	bool passPressed, paidAll, selfThrough, seen, selfOnPlate, mineOff, offPlate;
	int pdxSeen, pdxAt;
	int doneBefore, owedAt, offAt, refusedAt, throwAt;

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
	void Stand(Actor mo) { mo.vel.xy = (0, 0); }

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
	// the legs of this go's walk: Leg(n) while leg n is the one; Next() on to the next
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = th.ot; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = th.ot; }
	// a leg on foot to p: on to the next leg once there
	void Leg2(Actor mo, int n, int key, Vector2 p) { if (Leg(n, key) && To(mo, p)) Next(); }

	int Room() { return th.goes ? th.fight : 0; }
	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }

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

	// the lever's line (THEN) within reach of mo's middle
	bool AtLever(Actor mo) { return InThen(mo) && abs(mo.pos.x - 512) <= 64 && mo.pos.y >= OFF + 264 - 16 && mo.pos.y <= OFF + 328 + 16; }
	// owed tics of go i all one run, n of them, and all while that go's player was in the gate (its record)
	bool PassageOnly(int i)
	{
		if (i >= th.logs.Size() || i >= th.takes.Size()) return false;
		Array<int> ow; ow.Copy(th.logs[i].owed);
		AjarTake tk = th.takes[i];
		for (int j = 0; j < ow.Size(); j++)
		{
			int o = ow[j];
			if (j && ow[j - 1] != o - 1) return false;
			if (o >= tk.x.Size() || abs(tk.x[o] - 712) > 8 + 16 + 0.5) return false;
		}
		return ow.Size() > 0;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "PDOX")) return;
		if (mode == 3 || mode == 7 || mode == 8) Check("levelLeft", e.NextMap ~== "PDOX" && th && th.won.Find(2) < th.won.Size());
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
		else if (mode == 7) Unheld(mo, t);
		else if (mode == 8) Refused(mo, t);
	}

	// --- go 1 of room 1 in MODE 5 and 6: into THEN by the doorway -------------------------------------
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

	// a go of room 2 on foot from where it begins (in the box, by its door) out into B2 and on to p
	void BoxTo(Actor mo, int key, Vector2 p)
	{
		if (th.ot < 3) { Leg(0, key); return; }         // (o 2: the checks that it begins in the box)
		Leg2(mo, 0, key, (1040, 1250));
		Leg2(mo, 1, key, p);
	}

	// ======================================================================================
	// MODE 3: the walk-through
	void Walkthrough(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		// --- room 1, go 1: on foot THEN through the doorway to the lever; the throw at LEVER; out by THEN's time door
		if (r == 1 && g == 1)
		{
			if (o == 5) Check("begun", th.fight == 1 && cause && cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && Nailed() && th.at == 0);
			Leg2(mo, 0, key, (440, 224));
			if (Leg(1, key) && (!InThen(mo) ? To(mo, (600, 224)) : true)) { Info(String.Format("go 1 THEN at ot %d", o)); Next(); }
			Leg2(mo, 2, key, (440, OFF + 224));
			if (Leg(3, key) && To(mo, (480, OFF + 296)))
			{
				Check("go1AtTheLeverOnFoot", AtLever(mo) && o < 100, String.Format("ot %d at (%d,%d)", o, mo.pos.x, mo.pos.y - OFF));
				mo.angle = 0;
				Next();
			}
			if (o == LEVER) cause.Activate(mo);
			if (o == LEVER + 1)
			{
				Check("go1Threw", cause.setting == 1 && th.logs[0].cTic.Size() == 1 && th.logs[0].cTic[0] == LEVER
					&& th.logs[0].cFound[0] == 0 && th.logs[0].cMade[0] == 1);
				Check("theMomentSaid", SaidStarts("The lever is thrown at 0:06 of this go.\nBefore that moment"), Said());
			}
			if (o == LEVER + 30) Check("nowFollowsGo1", PFloor() < -24 && GCeil() > 40, String.Format("P %d G %d", PFloor(), GCeil()));
			if (o > LEVER + 32 && Leg(4, key) && To(mo, (-40, OFF + 672))) Next();
		}
		// --- room 1, go 2: on foot out of the box; the earlier self through the doorway; across P before the throw
		if (r == 1 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2) Check("causeBackAtGo2", th.at == 1 && cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && th.GhostsHere() == 1
				&& th.logs[0].cTic.Size() == 1, String.Format("setting %d P %d G %d", cause.setting, PFloor(), GCeil()));
			if (o >= 3) Leg2(mo, 0, key, (100, 224));       // (o 2: the check that it begins in the box)
			if (Leg(1, key))
			{
				mo.angle = 0;
				FLineTraceData ld;
				mo.LineTrace(0, 1200, 0, 0, 32, data: ld);
				if (e && ld.HitType == TRACE_HitActor && ld.HitActor == e && InThen(e)) seen = true;
				if (o == 55)
				{
					AjarTake tk = th.takes[0];
					int j = o - 1;
					bool played = e && InThen(e) && j < tk.x.Size() && abs(e.pos.x - tk.x[j]) < 0.01 && abs(e.pos.y - tk.y[j]) < 0.01;
					Check("earlierSelfPlayedThen", played && !InThen(mo), e ? String.Format("self at (%d,%d)", e.pos.x, e.pos.y - OFF) : "no self");
				}
				if (o == 70) { Check("earlierSelfSeenThroughTheDoorway", seen); Next(); }
			}
			Leg2(mo, 2, key, (256, 470));
			if (Leg(3, key) && To(mo, (256, 1100)))
			{
				Check("go2CrossedFirstOnFoot", o < LEVER && mo.pos.y > 1000 && abs(mo.pos.z) < 1 && cause.setting == 0 && e && InThen(e),
					String.Format("ot %d (%d,%d,%d)", o, mo.pos.x, mo.pos.y, mo.pos.z));
				Next();
			}
			if (o == LEVER) Check("asItWasBeforeTheTic", cause.setting == 0 && PFloor() == 0 && GCeil() == 0 && !th.pdxDone);
			if (o == LEVER + 1) Check("earlierSelfThrowsAtItsTic", cause.setting == 1 && th.pdxDone == 1 && !th.pdxMimes && e && InThen(e));
			if (o == LEVER + 2) Check("nowMovesAtThatTic", PFloor() < 0 && PFloor() > -8 && GCeil() > 0 && GCeil() < 10,
				String.Format("P %.1f G %.1f", PFloor(), GCeil()));
			if (o == LEVER + 70) Check("gateOpenBridgeGone", GCeil() >= 127 && PFloor() <= -95 && !th.paradox && mo.pos.y > 1000);
			if (o > LEVER + 71 && Leg(4, key)) To(mo, (256, 1420));       // through G, the passage, the drop
		}
		// --- out of room 1 into room 2
		if (r == 2 && !said1)
		{
			said1 = true;
			Check("room1OverRoom2Begun", th.won.Find(1) < th.won.Size() && g == 1 && mo.pos.y > 1296 && !th.paradox);
		}
		// --- room 2, go 1: refused before 0:10; through on credit after; lingers; refused at the way on; out by the time door
		if (r == 2 && g == 1)
		{
			if (o == 3) Check("room2Begun", gate && way && gate.IsShut() && th.PdoxWayOpen(602) && !th.PdoxPlateNow(601, mo) && th.PdoxOwedFirst(0) < 0);
			if (Leg(0, key) && To(mo, (620, 1392))) Next();
			if (Leg(1, key) && o == legAt + 10)
			{
				Check("gateRefusesBeforeTen", gate.IsShut() && !th.pdxOnCredit && th.pdxRefusals == 1 && o < NOT_BEFORE - 100
					&& Said() == "This gate opens no sooner than 0:10." && th.PdoxOwedFirst(0) < 0, String.Format("ot %d said \"%s\"", o, Said()));
				Next();
			}
			if (Leg(2, key) && o >= NOT_BEFORE + 5) Next();
			if (Leg(3, key) && To(mo, (790, 1392)))
			{
				owedAt = th.logs[0].owed.Size();
				Check("throughOnCreditPassageOnly", owedAt >= 4 && owedAt <= 9 && PassageOnly(0) && th.PdoxOwedFirst(0) >= NOT_BEFORE && th.pdxRefusals == 1
					&& th.pdxPassSaid == 1, String.Format("owed %d..%d (%d)", th.PdoxOwedFirst(0), th.PdoxOwedLast(0), owedAt));
				Check("thePassageSaid", SaidStarts("The gate let you through at "), Said());
				Next();
			}
			if (mo.pos.x > 690 && mo.pos.x < 735 && th.PdoxPlateNow(601, mo)) passPressed = true;
			if (Leg(4, key) && o == legAt + 40)
			{
				Check("lingeringAddsNothingOwed", th.logs[0].owed.Size() == owedAt && th.pdxOnCredit && !gate.IsShut() && !passPressed,
					String.Format("owed %d, was %d, gate %.2f", th.logs[0].owed.Size(), owedAt, gate.Opened()));
				Next();
			}
			if (Leg(5, key) && To(mo, (1330, 1392))) Next();
			if (Leg(6, key) && o == legAt + 5)
			{
				Check("wayOnShutToTheGoInDebt", way.IsShut() && !th.PdoxWayOpen(602) && th.pdxWayRefusals == 1
					&& Said() == "Not yet: the gate has still to be held open for the self who came through it.", String.Format("x %d said \"%s\"", mo.pos.x, Said()));
				Next();
			}
			Leg2(mo, 7, key, (1040, 1392));
			Leg2(mo, 8, key, (1040, 1300));
			if (Leg(9, key)) To(mo, (1040, 1150));
		}
		// --- room 2, go 2: on foot to the plate; holds the gate while the earlier self comes through; off; out by the way on
		if (r == 2 && g == 2)
		{
			int last = th.PdoxOwedLast(0), first = th.PdoxOwedFirst(0);
			AjarGhost e = Self(0);
			if (o == 2) Check("debtKeptAtGo2", th.at == 1 && th.GhostsHere() == 1 && first > 0 && gate.IsShut() && way.IsShut());
			BoxTo(mo, key, (1136, 1296));
			if (Leg(2, key))
			{
				Check("onThePlateOnFootInTime", th.PdoxPlateNow(601, mo) && o < 3 * 35 && o < first, String.Format("ot %d", o));
				paidAll = true;
				Next();
			}
			if (o >= first && o <= last && !th.PdoxPlateNow(601, mo)) paidAll = false;
			if (e && e.pos.x > 760) selfThrough = true;
			if (o == last) Check("wayShutWhileOwed", !th.PdoxWayOpen(602) && way.IsShut());
			if (Leg(3, key) && o > last && e && !gate.Holds(e)) { offAt = o; Next(); }
			if (Leg(4, key) && To(mo, (1136, 1360))) Next();
			if (Leg(5, key) && o == offAt + 15)
			{
				Check("steppingOffOnceTheSelfIsThroughIsNoParadox", !th.paradox && !th.PdoxPlateNow(601, mo) && selfThrough && paidAll && offAt <= last + 3,
					String.Format("off at ot %d, owed to %d", offAt, last));
				Check("wayOpensWhenPaid", th.PdoxWayOpen(602) && !th.paradox);
				Next();
			}
			Leg2(mo, 6, key, (1300, 1392));
			if (Leg(7, key)) To(mo, (1420, 1392));
		}
		if (r == 0 && said1 && !said2 && mo.pos.x > 1376)
		{
			said2 = true;
			Check("room2OverByTheWayOn", th.won.Find(2) < th.won.Size() && !th.goes && !th.paradox);
		}
		if (said2) Walk(mo, (8, 0));
	}

	// ======================================================================================
	// MODE 4: go 1 waits and crosses P late; go 2 walks to the lever and throws it earlier: the end when the self reaches P
	void LeverEarly(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("throwBeforeASlowSelfCrossesEndsItAtP", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16 && th.paradoxAt.y > 512 - 24 && th.paradoxAt.y < 560
					&& pdxAt > 250 && pdxAt < 330 && PFloor() < -90 && mo.health <= 0
					&& th.paradoxWhy.IndexOf("You changed the past") == 0 && th.paradoxWhy.IndexOf("This timeline cannot be.") > 0,
					String.Format("ot %d at (%d,%d) P %d why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, PFloor(), th.paradoxWhy));
			return;
		}
		if (r == 1 && g == 1)
		{
			if (o >= 250 && Leg(0, key) && To(mo, (256, 1000))) Next();         // P from about ot 305
			Leg2(mo, 1, key, (-40, 1000));
		}
		if (r == 1 && g == 2)
		{
			AjarGhost e = Self(0);
			Leg2(mo, 0, key, (40, 256));
			Leg2(mo, 1, key, (440, 224));
			if (Leg(2, key) && (!InThen(mo) ? To(mo, (600, 224)) : true)) Next();
			Leg2(mo, 3, key, (440, OFF + 224));
			if (Leg(4, key) && To(mo, (480, OFF + 296)))
			{
				Check("go2AtTheLeverOnFoot", AtLever(mo) && o < 150, String.Format("ot %d", o));
				Next();
			}
			if (o == 150)
			{
				Check("thrownBeforeTheSelfSetOut", AtLever(mo) && e && e.pos.y < 100, e ? String.Format("go 1's self at (%d,%d)", e.pos.x, e.pos.y) : "no self");
				cause.Activate(mo);
			}
			if (o == 400) Check("throwBeforeASlowSelfCrossesEndsItAtP", false, "no end");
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
			if (o == 30) Go(mo, 470, OFF + 330, 0);
			if (o == 60 || o == 100) cause.Activate(mo);
			if (o == 101) Check("go1ThrewTwice", th.logs[0].cTic.Size() == 2 && cause.setting == 0);
			if (o == 110) Go(mo, 60, OFF + 672, 180);
			if (o > 110 && o < 140) Walk(mo, (-8, 0));
		}
		if (step == 0 && r == 1 && g == 2)
		{
			OutOfBox1(mo, o);
			ThroughTheDoorway(mo, o, 32, 600);
			if (o == 44) Go(mo, 470, OFF + 262, 0);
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
			if (o == 70) { doneBefore = th.pdxDone; Anew(mo); step = 1; return; }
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
	// MODE 7: room 2: the gate from the far side (before 0:10 and after); go 1's passage left unheld stays owed;
	// go 3 holds go 1's and go 2's passages and leaves
	string Moment(int ot) { return String.Format("%d:%02d", ot / 35 / 60, ot / 35 % 60); }
	string UnheldLine(int ot)
	{
		return String.Format("At %s the gate let your earlier self through, and again nobody held it open.\nSomebody still must: in a later go, at that moment, stand on its plate.", Moment(ot));
	}
	int heldSeen;
	double openLeast;
	void Unheld(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (th.paradox)
		{
			if (t == pdxSeen + 5) Check("noParadoxWhenAMomentIsUnheld", false, String.Format("ot %d go %d why \"%s\"", pdxAt, th.takes.Size(), th.paradoxWhy));
			return;
		}
		if (r == 1 && t == 3) Go(mo, 400, 1392, 0);
		if (r == 2 && g == 1)
		{
			if (o == 480) Go(mo, 600, 1392, 0);
			if (o >= 500 && Leg(0, key) && To(mo, (790, 1392))) Next();
			Leg2(mo, 1, key, (1040, 1392));
			Leg2(mo, 2, key, (1040, 1300));
			if (Leg(3, key)) To(mo, (1040, 1150));
		}
		// --- go 2: through from the far side and back on credit, off the plate (and away from the selves) at go 1's owed tics
		if (r == 2 && g == 2)
		{
			int first = th.PdoxOwedFirst(0), last = th.PdoxOwedLast(0);
			AjarGhost e = Self(0);
			BoxTo(mo, key, (790, 1392));
			if (Leg(2, key) && o == legAt + 10)
			{
				Check("farSideRefusedBeforeTen", gate.IsShut() && !th.pdxOnCredit && th.pdxRefusals == 1 && Said() == "This gate opens no sooner than 0:10.",
					String.Format("ot %d", o));
				Next();
			}
			if (Leg(3, key) && o == NOT_BEFORE + 10)
			{
				Check("farSideOpensAtTenWaitingNotOwed", th.pdxOnCredit && gate.Opened() > 0.5 && !th.logs[1].owed.Size() && th.pdxRefusals == 1,
					String.Format("open %.2f owed %d", gate.Opened(), th.logs[1].owed.Size()));
				Next();
			}
			Leg2(mo, 4, key, (650, 1392));
			if (Leg(5, key) && To(mo, (560, 1460)))
			{
				int a = th.PdoxOwedFirst(1), b = th.PdoxOwedLast(1), n = th.logs[1].owed.Size();
				Check("farSidePassageOwed", n >= 4 && n <= 12 && PassageOnly(1) && a > NOT_BEFORE + 10, String.Format("owed %d..%d (%d)", a, b, n));
				owedAt = n;
				Next();
			}
			// back through on credit (owed again), well before go 1's self comes
			if (Leg(6, key) && To(mo, (790, 1392)))
			{
				Check("backThroughOnCreditOwedAgain", th.logs[1].owed.Size() > owedAt && th.PdoxOwedLast(1) < first - 40 && !th.pdxUnTic.Size(),
					String.Format("owed %d..%d (%d), go 1's from %d", th.PdoxOwedFirst(1), th.PdoxOwedLast(1), th.logs[1].owed.Size(), first));
				Next();
			}
			Leg2(mo, 7, key, (1250, 1520));
			// go 1's owed tics: nobody on the plate; the gate open for go 1's self all the same
			if (o >= first && o <= last + 3 && e && gate.Holds(e))
			{
				if (!heldSeen || gate.Opened() < openLeast) openLeast = gate.Opened();
				heldSeen++;
			}
			if (o >= first && o <= last && th.PdoxPlateNow(601, mo)) offPlate = false;
			if (o == first - 1) offPlate = !th.PdoxPlateNow(601, mo);
			if (o == first + 1) Check("theUnheldMomentSaid", Said() == UnheldLine(first) && th.pdxUnheldSaid == 1, String.Format("said \"%s\"", Said()));
			if (o == last + 5)
			{
				Check("unheldMomentStaysOwed", !th.paradox && offPlate && heldSeen > 0 && openLeast > 0.5 && th.pdxUnTic.Size() == th.logs[0].owed.Size()
					&& th.pdxUnheldSaid == 1 && mo.health > 0, String.Format("off the plate %d, self in the gate %d tics, the gate at least %.2f open, unheld %d of %d",
					offPlate, heldSeen, openLeast, th.pdxUnTic.Size(), th.logs[0].owed.Size()));
				Check("wayOnShutToGo2", !th.PdoxWayOpen(602) && way.IsShut());
			}
			// back to the time door once go 1's self has gone through it
			if (Leg(8, key) && o > th.takes[0].x.Size() + 5) Next();
			Leg2(mo, 9, key, (1040, 1300));
			if (Leg(10, key)) To(mo, (1040, 1150));
		}
		// --- go 3: waits in the box, then on the plate through every owed tic of go 1 and go 2; out by the way on
		if (r == 2 && g == 3)
		{
			int first = min(th.PdoxOwedFirst(0), th.PdoxOwedFirst(1)), last = max(th.PdoxOwedLast(0), th.PdoxOwedLast(1));
			AjarGhost e1 = Self(0), e2 = Self(1);
			if (o == 2) Check("bothKeptAtGo3", th.GhostsHere() == 2 && th.PdoxOwedFirst(0) > 0 && th.PdoxOwedFirst(1) > 0 && !th.pdxUnTic.Size() && way.IsShut());
			if (Leg(0, key) && To(mo, (1040, 960))) Next();
			if (Leg(1, key) && o >= 40) Next();
			Leg2(mo, 2, key, (1040, 1250));
			if (Leg(3, key) && To(mo, (1136, 1296)))
			{
				Check("go3OnThePlateInTime", th.PdoxPlateNow(601, mo) && o < first, String.Format("ot %d, owed from %d", o, first));
				paidAll = true;
				Next();
			}
			if (o >= first && o <= last && !th.PdoxPlateNow(601, mo)) paidAll = false;
			if (o == last) Check("wayShutWhileOwedToGo3", !th.PdoxWayOpen(602));
			if (Leg(4, key) && o > last && (!e1 || !gate.Holds(e1)) && (!e2 || !gate.Holds(e2))) Next();
			if (Leg(5, key) && o >= last + 4)
			{
				Check("thirdGoHoldsBoth", paidAll && th.PdoxWayOpen(602) && !th.paradox && !th.pdxUnTic.Size() && !th.logs[2].owed.Size() && th.pdxUnheldSaid == 1,
					String.Format("held %d, unheld %d, owed %d", paidAll, th.pdxUnTic.Size(), th.logs[2].owed.Size()));
				Next();
			}
			Leg2(mo, 6, key, (1136, 1360));
			Leg2(mo, 7, key, (1300, 1392));
			if (Leg(8, key)) To(mo, (1420, 1392));
		}
		if (r == 0 && th.won.Find(2) < th.won.Size() && !said2 && mo.pos.x > 1376)
		{
			said2 = true;
			Check("room2OverByTheWayOn", !th.goes && !th.paradox && GoNum() == 0);
		}
		if (said2) Walk(mo, (8, 0));
	}

	// ======================================================================================
	// MODE 8: the way on shut to the go in debt; the plate that forgets; an earlier self pays; out by the way on
	void Refused(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = step * 100 + r * 10 + g;
		if (r == 1 && t == 3) Go(mo, 400, 1392, 0);         // room 2 first come into at (400, 1392), facing east
		// go 1, on foot from where it came in: through on credit, the way on, out by the time door
		if (r == 2 && g == 1)
		{
			if (step == 1 && o == 1) Check("anewPutsYouBackOnTheNearSide", th.logs.Size() == 1 && !th.logs[0].owed.Size() && !th.GhostsHere() && th.at == 0
				&& abs(mo.pos.x - 400) < 1 && abs(mo.pos.y - 1392) < 1 && abs(Actor.deltaangle(mo.angle, 0)) < 1 && gate.IsShut() && th.PdoxWayOpen(602)
				&& Said() == "Every go is forgotten. Nobody else is here, nobody is owed,\nand you are back where you first came in.",
				String.Format("at (%d,%d) angle %d", mo.pos.x, mo.pos.y, mo.angle));
			// the way on stands open (nothing owed), but behind the gate, which opens to this go only on credit
			if (step == 1 && o == 50) Check("nearSideShutOffFromTheWayOn", mo.pos.x < 704 - 16 && gate.IsShut() && th.PdoxWayOpen(602) && !th.pdxOnCredit && !th.paradox,
				String.Format("x %d", mo.pos.x));
			if (o >= 330 && Leg(0, key) && To(mo, (790, 1392)))
			{
				Check(step ? "onlyOnCreditAgain" : "throughOnCredit", PassageOnly(0) && th.PdoxOwedFirst(0) >= NOT_BEFORE,
					String.Format("owed %d..%d", th.PdoxOwedFirst(0), th.PdoxOwedLast(0)));
				Next();
			}
			if (mo.pos.x > 690 && mo.pos.x < 735 && th.PdoxPlateNow(601, mo)) passPressed = true;
			if (Leg(1, key) && To(mo, (1330, 1392))) Next();
			if (Leg(2, key) && o == legAt + 5)
			{
				Check(step ? "wayOnShutAgain" : "wayOnShutToTheGoInDebt", way.IsShut() && !th.PdoxWayOpen(602) && !passPressed
					&& Said() == "Not yet: the gate has still to be held open for the self who came through it.", String.Format("x %d", mo.pos.x));
				Next();
			}
			Leg2(mo, 3, key, (1040, 1392));
			Leg2(mo, 4, key, (1040, 1300));
			if (Leg(5, key)) To(mo, (1040, 1150));
		}
		if (step == 0 && r == 2 && g == 2)
		{
			if (o == 2) Check("debtKeptAtGo2", th.PdoxOwedFirst(0) > 0 && th.GhostsHere() == 1);
			if (o == 3) { Anew(mo); step = 1; return; }      // (the blocks below are for the goes after it)
		}
		// --- go 2: on foot to the plate through go 1's owed tics, off once its self is through, out by the time door
		if (step == 1 && r == 2 && g == 2)
		{
			int last = th.PdoxOwedLast(0);
			if (last < 0) return;
			AjarGhost e = Self(0);
			BoxTo(mo, key, (1136, 1296));
			if (Leg(2, key)) { Check("go2OnThePlateOnFoot", th.PdoxPlateNow(601, mo) && o < 3 * 35, String.Format("ot %d", o)); Next(); }
			if (Leg(3, key) && o > last && e && !gate.Holds(e)) Next();
			Leg2(mo, 4, key, (1136, 1360));
			Leg2(mo, 5, key, (1040, 1300));
			if (Leg(6, key)) To(mo, (1040, 1150));
		}
		// --- go 3: waits in the box, then off the plate, away from both selves; go 2's self pays; out by the way on
		if (step == 1 && r == 2 && g == 3)
		{
			int first = th.PdoxOwedFirst(0), last = th.PdoxOwedLast(0);
			if (last < 0) return;
			AjarGhost e1 = Self(0), e2 = Self(1);
			if (Leg(0, key) && To(mo, (1040, 960))) Next();
			if (Leg(1, key) && o >= 60) Next();
			Leg2(mo, 2, key, (1040, 1250));
			if (Leg(3, key) && To(mo, (1250, 1520))) { selfOnPlate = mineOff = true; Next(); }
			if (o >= first && o <= last)
			{
				Vector2 pl = (1136, 1296);
				if (!th.PdoxPlateNow(601, mo) || !e2 || (e2.pos.xy - pl).Length() > 40) selfOnPlate = false;
				if ((mo.pos.xy - pl).Length() < 100) mineOff = false;
			}
			if (e1 && e1.pos.x - e1.radius > 720 && o <= last + 4) selfThrough = true;       // its body past the gate (a self is played a tic behind its record)
			if (o == last) Check("wayShutWhileOwedToGo3", !th.PdoxWayOpen(602));
			if (o == last + 4) Check("anEarlierSelfPaysTheDebt", selfOnPlate && mineOff && selfThrough && th.PdoxWayOpen(602) && !th.paradox
				&& !th.logs[1].owed.Size() && !th.logs[2].owed.Size(), String.Format("owed %d..%d, me at (%d,%d), self on the plate %d, me off %d, through %d",
				first, last, mo.pos.x, mo.pos.y, selfOnPlate, mineOff, selfThrough));
			if (o >= 600 && Leg(4, key) && To(mo, (1300, 1392))) Next();
			if (Leg(5, key)) To(mo, (1420, 1392));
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
		View(mo, t, 2, 300, OFF + 200, 30, "room 1 THEN: the lever on the east wall by the doorway");
		View(mo, t, 3, 200, 224, 0, "room 1 NOW: the fixed clocked doorway, THEN through it");
		if (t == 20 + 80 * 4 - 70) cause.Activate(mo);
		View(mo, t, 4, 256, 40, 90, "room 1 NOW with the cause thrown: P down, G open");
		View(mo, t, 5, 300, 1392, 0, "room 2 from A2: the credit gate");
		View(mo, t, 6, 780, 1460, -20, "room 2's far side: the plate, the way on, the time door");
	}
}
