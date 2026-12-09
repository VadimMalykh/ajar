// The specimen lab's checks (map SPEC, tools/map_spec.py; spec.zs; PLAN.md, "The specimen lab (built 2026-12-08)").
// MAP=SPEC MODE=n tools/smoke.sh, n:
//  1  views for the write-up (a screenshot each, the cfg's): H from the start with the creature in its cell and W1;
//     the creature firing, from beside P1; K NOW with the clocked doorway; K THEN with the tank and the valve; the
//     cell starved, its bones and F beyond; W1's bait spot (its floor patch) with W1 beyond.
//  3  the two-go solution: go 1 baits W1 (stands on the spot, steps behind P1 once a rocket is in the air), goes
//     through into K, through the fixed clocked doorway to K THEN, shuts the valve at T1 (sealed in K: W1 whole),
//     opens it at T2 (W1 open again), leaves by K THEN's time door. Go 2 comes out of the box unseen, waits by
//     time door 1, walks through the cell between T1 and T2, stands at W2's bait spot in F; when go 1's record
//     ends the creature wakes and fires at it; it steps aside, W2 opens, out.
//  4  three goes: go 1 the bait (it waits in K NOW, then leaves by its time door), go 2 the valve (through W1,
//     opened again by the rocket played again), go 3 the walk and W2.
//  5  the valve too early: go 1 baits W1 and waits behind P1 before going through; go 2 goes through W1 first and
//     shuts the valve before go 1's self is through: the universe ends where it meets the whole shutter.
//  6  how surely the bait works: ten runs of the bait at W1 from the start (each after the plate that forgets,
//     real health; the covered way to HIDE1, there until nothing is in the air, then out onto the spot), then ten at W2 (the player at its spot in F, the creature after them); for each, opened or
//     not within 30 seconds, when, and the health it cost.
//  9  as 6, the bait wary: on the spot it steps aside once any rocket of the creature's is in the air, also one
//     fired at the player while they walked to the spot (6: only one fired at them while they stand there).
//  7  the cell watch (an addition): go 2 stands in the cell between T1 and T2; go 3 goes into K before T1 and
//     opens the valve again while go 2's self is in the cell: the universe ends.
//  8  the rules one by one in go 1 and 2: the fist only, starved (kept aside, bones, mouths open, its words), fed
//     again (the player in the cell put clear, whole, asleep, mouths shut, its words), W1 opened only by a rocket
//     of the creature's (not a plain rocket at W2), whole at once at the throw to starved (the player in it put
//     clear), open again at fed; at go 2's start W1 whole, the megasphere there again, the creature played.
// 10 its eyes all round (LOOKALLAROUND): as 3, but go 2 waits in F beside the cell's mouth, out of its sight, until
//     go 1's record has ended (it wakes and sees nobody); then walks to W2's spot, behind the creature: it is seen
//     and fired at, the bait opens W2, out.
// THEN is NOW + (0, 4096). H x 0..768, y 0..896; the cell x 336..432, y 896..992 (the creature at (384,944));
// F x 128..640, y 992..1632; W1 x 768..784, y 192..384 (tag 4211); W2 x 288..480, y 1632..1648 (tag 4212); K
// x 784..1040, y 160..416, the doorway in its east wall at y 320..384, its time door (880..944, 416), THEN's at
// (880..944, 4096 + 416), the valve THEN on its south wall (944..1008, 4096 + 160), cause 41; time door 1 (0,
// 704..768), the box west (x -400..-208); F's time door (128, 1248..1312).

class SpecTest : EventHandler
{
	const OFF = 4096;
	const DEBUG = 0;            // 1: the bait's state and the player's speed every second
	const FOOT = 10;            // on foot
	const STEP = 12;            // a step aside
	const LATER = 150;          // the valve shut this long after its turner reaches it (T1); opened again 300 later
	const AGAIN = 300;
	const TRIAL_TICS = 30 * 35;      // MODE 6: a run of the bait has 30 seconds
	int tic, checks, fails;
	bool summed;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause cause;
	AjarSpecCell keeper;
	AjarBlast w1, w2;
	int legKey, legNow, legAt;
	// the bait
	int bState, bFired, bQuiet, bSide;
	bool wary;
	// along the way
	int atValve, opened1, w2At, paradoxSeen, cellAt;
	bool unseen, through, wokeSeen, sawStarved, sawFed;
	// MODE 6
	int trial, t0, hp0, trialFired, wp, wq;
	Array<int> resW, resOpen, resCost, resKilled;
	// MODE 10
	int lateFrom, seenAt;
	double faceAng;

	// where the room stands (MAP34 drives TwoGoes in its own copy of the room: map34.zs, Map34Test): H's south-west
	// corner, how far THEN is from NOW, the room's fight number; the lab's own by default
	Vector2 o;
	double offY;
	int fightNo;
	int pdx0;                   // the paradoxes undone before this room's go 1
	Vector2 P(double x, double y) { return (o.x + x, o.y + y); }
	Vector2 T(double x, double y) { return (o.x + x, o.y + (offY ? offY : OFF) + y); }
	int Fight() { return fightNo ? fightNo : 1; }

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Sum()
	{
		if (summed) return;
		summed = true;
		Info(String.Format("checks %d, failed %d", checks, fails));
	}

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint((x, y)); }
	bool InThen(Actor a) { return a && tn && tn.when && tn.when.InThen(a.pos.xy); }
	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void Stand(Actor mo) { mo.vel.xy = (0, 0); }
	bool To(Actor mo, Vector2 p, double speed = FOOT)
	{
		Vector2 d = p - mo.pos.xy;
		double n = d.Length();
		if (n <= speed) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.vel.xy = d / n * speed;
		return false;
	}
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = th.ot; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = th.ot; }
	void Leg2(Actor mo, int n, int key, Vector2 p) { if (Leg(n, key) && To(mo, p)) Next(); }
	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }
	AjarSpecimen It() { return keeper ? keeper.it : null; }
	bool AtHome() { let a = It(); return a && !a.bInvisible && (a.pos.xy - keeper.home.xy).Length() < 0.5; }
	bool Asleep() { let a = It(); return a && a.InStateSequence(a.CurState, a.SpawnState) && !a.target; }
	int ThrowAt(int go, int k) { return go < th.logs.Size() && k < th.logs[go].cTic.Size() ? th.logs[go].cTic[k] : -1; }

	void Anew(Actor mo)
	{
		let it = ThinkerIterator.Create("AjarAnew");
		AjarAnew w, best;
		while (w = AjarAnew(it.Next())) if (!best || mo.Distance2D(w) < mo.Distance2D(best)) best = w;
		if (best) best.Used(mo);
	}

	bool RocketsUp()
	{
		let it = ThinkerIterator.Create("AjarSpecRocket");
		Actor r;
		while (r = Actor(it.Next())) if (r.bMissile) return true;
		return false;
	}

	// The bait: on foot to the spot and stand; once a rocket of the creature's is in the air, a step aside to
	// `hide`; back on the spot once nothing is in the air and the shutter is still whole. `dodge` (F, no cover):
	// each new rocket while aside, to the other side (hide, hide2). True once the shutter is opened.
	void BaitReset() { bState = 0; bSide = 0; bQuiet = 0; }
	bool Bait(Actor mo, Vector2 spot, Vector2 hide, AjarBlast b, Vector2 hide2, bool dodge = false)
	{
		if (b.blown) { Stand(mo); return true; }
		if (bState == 0) { if (To(mo, spot)) { bState = 1; bFired = keeper.firedRec; } }
		else if (bState == 1)
		{
			Stand(mo);
			// (wary, MODE 9: any rocket in the air, also one fired before the player stood on the spot)
			if (keeper.firedRec > bFired || (wary && RocketsUp())) { bState = 2; bFired = keeper.firedRec; }
		}
		else if (bState == 2) { if (To(mo, bSide ? hide2 : hide, STEP)) { bState = 3; bQuiet = 0; } }
		else
		{
			Stand(mo);
			if (dodge && keeper.firedRec > bFired) { bFired = keeper.firedRec; bSide ^= 1; bState = 2; return false; }
			if (RocketsUp()) bQuiet = 0;
			else if (++bQuiet > 20) bState = 0;
		}
		return false;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "SPEC")) return;
		if (mode == 3 || mode == 4 || mode == 10) Check("levelLeft", e.NextMap ~== "SPEC" && through);
		Sum();
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "SPEC")) return;
		if (level.totaltime > level.maptime + 10) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!Ready()) return;
		int t = tic++;
		if (!th.paradox && mode != 6 && mode != 9) mo.player.cheats |= CF_GODMODE;
		let a = It();
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d) %s go=%d ot=%d at=%d selves=%d cause=%d it=%s(%d,%d)%s W1=%.2f W2=%.2f fired=%d paradox=%d health=%d",
				t, mo.pos.x, InThen(mo) ? mo.pos.y - OFF : mo.pos.y, InThen(mo) ? "THEN" : "NOW", GoNum(), th.ot, th.at, th.GhostsHere(),
				cause.setting, keeper.starved ? "aside" : keeper.played ? "played" : "real", a ? a.pos.x : 0, a ? a.pos.y : 0,
				a && a.target ? "+target" : "", w1.Opened(), w2.Opened(), keeper.firedRec, th.paradoxes, mo.health);
		if (t % 35 == 0 && DEBUG)
			Info(String.Format("debug bState %d side %d vel (%.1f,%.1f) cheats %x solid %d shootable %d leg %d", bState, bSide, mo.vel.x, mo.vel.y, mo.player.cheats, mo.bSolid, mo.bShootable, legNow));
		if (th.paradox && !paradoxSeen) { paradoxSeen = t; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d: %s", t, th.ot, th.takes.Size(), th.paradoxCopy, th.paradoxWhy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3 || mode == 10) TwoGoes(mo, t, mode == 10);
		else if (mode == 4) ThreeGoes(mo, t);
		else if (mode == 5) ValveEarly(mo, t);
		else if (mode == 6 || mode == 9) { wary = mode == 9; Measure(mo, t); }
		else if (mode == 7) CellWatch(mo, t);
		else if (mode == 8) Rules(mo, t);
	}

	// the handlers and the room's actors found (true once all are)
	bool Ready()
	{
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return false;
		if (!cause) cause = tn.FindCause(41);
		if (!keeper) keeper = AjarSpecCell.Keeper();
		if (!w1 || !w2)
		{
			let it = ThinkerIterator.Create("AjarBlast");
			AjarBlast b;
			while (b = AjarBlast(it.Next())) { if (b.args[0] == 4211) w1 = b; if (b.args[0] == 4212) w2 = b; }
		}
		return cause && keeper && w1 && w2;
	}

	// MAP34 (map34.zs, Map34Test): its specimen's two goes, MODE 3's, a tic of them (o, offY, fightNo set first)
	void Drive(PlayerPawn mo)
	{
		if (!Ready()) return;
		int t = tic++;
		if (th.paradox && !paradoxSeen) { paradoxSeen = t; Info(String.Format("the specimen: the universe ended at ot=%d go=%d: %s", th.ot, th.takes.Size(), th.paradoxWhy)); }
		if (t % 35 == 0)
			Console.Printf("AJARTEST spec t=%d pos=(%d,%d) go=%d ot=%d selves=%d cause=%d %s W1=%.2f W2=%.2f fired=%d",
				t, mo.pos.x, mo.pos.y, GoNum(), th.ot, th.GhostsHere(), cause.setting, keeper.starved ? "aside" : keeper.played ? "played" : "real",
				w1.Opened(), w2.Opened(), keeper.firedRec);
		TwoGoes(mo, t);
	}

	// --- pieces of the walks ---------------------------------------------------------------------------------
	bool Begun()
	{
		let mo = players[consoleplayer].mo;
		return th.goes && th.fight == Fight() && cause.setting == 0 && AtHome() && keeper.MouthsShut() && w1.IsShut()
			&& w2.IsShut() && mo.FindInventory("Fist") && !mo.FindInventory("Pistol") && mo.CountInv("Clip") == 0;
	}
	string BegunWhy()
	{
		let mo = players[consoleplayer].mo;
		return String.Format("goes %d fight %d cause %d home %d mouths %d W1 %d W2 %d fist %d pistol %d clip %d", th.goes, th.fight,
			cause.setting, AtHome(), keeper.MouthsShut(), w1.IsShut(), w2.IsShut(), mo.FindInventory("Fist") != null,
			mo.FindInventory("Pistol") != null, mo.CountInv("Clip"));
	}
	// from just before W1 (H) through it into K NOW, to the doorway, through it, to the valve THEN: true there
	bool ToValve(Actor mo, int first, int key)
	{
		if (Leg(first, key) && w1.IsOpen() && To(mo, P(750, 300))) Next();
		Leg2(mo, first + 1, key, P(840, 300));
		Leg2(mo, first + 2, key, P(1000, 352));
		if (Leg(first + 3, key) && (!InThen(mo) ? To(mo, P(1100, 352)) : true)) Next();
		Leg2(mo, first + 4, key, T(1000, 352));
		if (Leg(first + 5, key) && To(mo, T(976, 208))) { mo.angle = 270; Next(); return true; }
		return Leg(first + 6, key);
	}
	// the throws at T1 and T2 (from atValve), with the checks of starved and fed; then out by K THEN's time door
	void Valve(Actor mo, int o, int key, int first, bool checks)
	{
		if (!atValve) return;
		int t1 = atValve + LATER, t2 = t1 + AGAIN;
		if (o == t1) cause.Activate(mo);
		if (o == t1 + 1 && checks)
		{
			let a = It();
			Check("starvedAtT1", cause.setting == 1 && keeper.starved && a && a.bInvisible && !a.bShootable && a.health > 0
				&& keeper.bones && !keeper.MouthsShut(), String.Format("ot %d", o));
			Check("sealedInK", w1.IsShut() && w1.slams == 1 && InThen(mo));
			// the words are said a tic or two before this check: their clock reading is that tic's, which can be the
			// second before this one's
			bool said = false;
			for (int k = 0; k <= 3 && !said; k++)
				said = SaidStarts(String.Format("The valve is shut at %d:%02d of this go.\nIt starved in its tank, forty years ago.", (o - k) / 35 / 60, (o - k) / 35 % 60));
			Check("theValveSaysShut", said, h.said);
		}
		if (o == t2) cause.Activate(mo);
		if (o == t2 + 1 && checks)
		{
			Check("fedAtT2", cause.setting == 0 && !keeper.starved && AtHome() && (keeper.played || Asleep()) && It().health == 4000 && !keeper.bones
				&& keeper.MouthsShut());
			Check("theValveSaysOpen", SaidStarts(String.Format("The valve is open at %d:%02d of this go.\nIt was fed after all.", o / 35 / 60, o / 35 % 60)), h.said);
		}
		if (o == t2 + 10 && checks) Check("w1OpenAgainAtFed", w1.IsOpen(), String.Format("%.2f", w1.Opened()));
		if (o > t2 + 10)
		{
			Leg2(mo, first, key, T(912, 380));
			if (Leg(first + 1, key)) To(mo, T(912, 520));
		}
	}
	// out of the box to time door 1's side (unseen), and there until `until` (an ot)
	void OutOfTheBox(Actor mo, int key)
	{
		if (Leg(0, key) && th.ot >= 3 && To(mo, P(40, 736)))       // (ot 2: the checks that it begins in the box)
		{
			Check(String.Format("go%dOutOfTheBoxUnseen", GoNum()), th.at == 0 && It() && !It().CheckSight(mo) && !It().target,
				String.Format("ot %d", th.ot));
			Next();
		}
	}
	// before the cell's mouth, round P2's north side from the west
	Vector2 ToCell(Actor mo) { if (mo.pos.x - o.x < 230) return P(248, 864); return P(384, 850); }
	// from time door 1's side through the cell into F (the cell open: starved), to W2's spot; true there
	bool TheWalk(Actor mo, int first, int key, int t1, int t2)
	{
		if (Leg(first, key) && keeper.starved && th.ot > t1 && To(mo, ToCell(mo)) && mo.pos.x - o.x > 300) Next();
		if (Leg(first + 1, key) && To(mo, P(384, 1060)))
		{
			Check(String.Format("go%dThroughTheCellBetweenT1andT2", GoNum()), th.ot > t1 && th.ot < t2 && mo.pos.y - o.y > 1000,
				String.Format("ot %d, T1 %d, T2 %d", th.ot, t1, t2));
			Next();
		}
		Leg2(mo, first + 2, key, P(384, 1432));
		return Leg(first + 3, key) || Leg(first + 4, key);
	}
	// at W2's spot: when the record ends the creature wakes and fires; the bait, then out by W2
	void W2Out(Actor mo, int first, int key)
	{
		if (!Leg(first, key)) { if (Leg(first + 1, key) && To(mo, P(384, 1800))) Next(); return; }
		if (keeper.played) { BaitReset(); return; }
		if (!wokeSeen)
		{
			wokeSeen = true;
			Check("wokeAtTheRecordsEndAndSees", keeper.wakes == 1 && It() && It().target == mo, String.Format("ot %d", th.ot));
		}
		if (Bait(mo, P(384, 1432), P(480, 1432), w2, P(288, 1432), true))
		{
			Check("w2OpenedByItsRocket", w2.blown && w2.bursts == 1, String.Format("ot %d", th.ot));
			through = true;
			Next();
		}
	}

	// --- MODE 3 -------------------------------------------------------------------------------------------
	void TwoGoes(PlayerPawn mo, int t, bool late = false)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			if (o == 5) { Check("begun", Begun(), BegunWhy()); pdx0 = th.pdxDone; }     // (MAP34: rooms 2 and 3 undid theirs before)
			if (Leg(0, key) && Bait(mo, P(667, 461), P(728, 516), w1, P(728, 516)))
			{
				Check("w1OpenedByItsRocket", w1.blown && w1.bursts == 1, String.Format("ot %d", o));
				opened1 = o;
				Next();
			}
			if (Leg(1, key) && w1.IsOpen()) Next();
			if (ToValve(mo, 2, key) && !atValve) { atValve = o; Info(String.Format("go 1 at the valve at ot %d", o)); }
			Valve(mo, o, key, 8, true);
		}
		if (g == 2)
		{
			int t1 = ThrowAt(0, 0), t2 = ThrowAt(0, 1);
			if (o == 2) Check("go2Begins", th.at == 1 && cause.setting == 0 && AtHome() && keeper.played && w1.IsShut() && !w1.blown
				&& t1 > 0 && t2 > t1 && th.GhostsHere() == 1, String.Format("at %d cause %d home %d played %d W1 %.2f blown %d t1 %d t2 %d selves %d",
				th.at, cause.setting, AtHome(), keeper.played, w1.Opened(), w1.blown, t1, t2, th.GhostsHere()));
			OutOfTheBox(mo, key);
			if (o == t1 + 2) Check("go1sSelfStarvesIt", keeper.starved && keeper.bones && !keeper.MouthsShut() && th.pdxDone - pdx0 == 1, String.Format("paradoxes undone %d", th.pdxDone - pdx0));
			if (late) LateWalk(mo, key, t1);
			else if (TheWalk(mo, 1, key, t1, t2)) W2Out(mo, 4, key);
			if (o == t2 + 2) Check("go1sSelfFeedsIt", !keeper.starved && AtHome() && keeper.MouthsShut() && keeper.played && th.pdxDone - pdx0 == 2, String.Format("paradoxes undone %d", th.pdxDone - pdx0));
		}
	}

	// --- MODE 10: through the cell, beside its south mouth until the record has ended, then behind it to W2's spot
	void LateWalk(PlayerPawn mo, int key, int t1)
	{
		int o = th.ot;
		let a = It();
		if (Leg(1, key) && keeper.starved && o > t1 && To(mo, ToCell(mo)) && mo.pos.x > 300) Next();
		Leg2(mo, 2, key, (384, 1060));
		Leg2(mo, 3, key, (176, 1024));          // beside the mouth: the cell's wall between it and the creature
		if (Leg(4, key) && !keeper.played && keeper.wakes == 1 && keeper.n > keeper.wokeAt + 70)
		{
			faceAng = a.angle;
			Check("lateItWokeAndSeesNobody", !a.target && Asleep() && !a.CheckSight(mo) && !keeper.starved,
				String.Format("ot %d, the record ended at %d, it faces %.0f", o, keeper.wokeAt, faceAng));
			lateFrom = o;
			BaitReset();
			Next();
		}
		if (Leg(5, key))
		{
			if (!seenAt && a.target == mo)
			{
				seenAt = o;
				double toMe = (a.AngleTo(mo) - faceAng) % 360;
				if (toMe < 0) toMe += 360;
				if (toMe > 180) toMe = 360 - toMe;
				Check("lateSeenFromBehind", toMe > 90 && o - lateFrom < 140 && mo.pos.y > 1000,
					String.Format("ot %d, %d after it stepped out, at (%d,%d), %.0f off its facing", o, o - lateFrom, mo.pos.x, mo.pos.y, toMe));
			}
			if (!seenAt && o == lateFrom + 210) Check("lateSeenFromBehind", false, "not seen within 6 s");
			if (seenAt && Bait(mo, (384, 1432), (480, 1432), w2, (288, 1432), true))
			{
				Check("lateW2OpenedByItsRocket", w2.blown && w2.bursts == 1, String.Format("ot %d", o));
				through = true;
				Next();
			}
			else if (!seenAt) To(mo, (384, 1432));
		}
		if (Leg(6, key)) To(mo, (384, 1800));
	}

	// --- MODE 1: views ---------------------------------------------------------------------------------------
	const NVIEWS = 6;
	bool Set(int n) { return tic == 10 + 70 * n; }
	void View(PlayerPawn mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n)
		{
			Go(mo, x, y, ang);
			mo.pitch = pitch;
			Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, InThen(mo) ? y - OFF : y, ang));
		}
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1 && !th.paradox);
	}
	void Views(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_NOTARGET;
		// (AjarHandler.WorldLoaded clears the monsters in MODE 1 on a map it does not name: the creature is put back)
		if (t == 0 && !It())
		{
			let c = Actor.Spawn("AjarSpecimen", (384, 944, 0));
			c.angle = 270;
			c.ChangeTid(42);
			keeper.ready = false;
		}
		let a = It();
		if (t == 2) Check("viewsTheCreatureBack", a && (a.pos.xy - (384, 944)).Length() < 1);
		if (!a) return;
		if (t < 12 && a && !keeper.played) { a.target = null; a.SetState(a.SpawnState); }
		View(mo, 0, 230, 40, 45, "H from the start: the creature in its cell, W1 to the right, P1 and P2");
		if (tic == 20 + 70 * 1 + 4) { a.target = mo; a.SetState(a.MissileState); }
		if (tic == 20 + 70 * 1 + 40) { a.target = null; a.SetState(a.SpawnState); }
		View(mo, 1, 620, 520, VectorAngle(384 - 620, 944 - 520), "the creature fires, from beside P1");
		View(mo, 2, 820, 300, 10, "K NOW: the clocked doorway in its east wall");
		if (Set(3)) Go(mo, 1000, OFF + 392, 225);
		View(mo, 3, 1000, OFF + 392, 232, "K THEN: the tank with the creature, the valve on the south wall");
		if (Set(4)) { Go(mo, 976, OFF + 208, 270); cause.Activate(mo); }
		View(mo, 4, 384, 780, 90, "the cell starved: its bones, F beyond through the open mouths");
		if (Set(5)) cause.Activate(mo);
		View(mo, 5, 600, 560, 300, "W1's bait spot: its floor patch, W1 beyond it on the creature's line", 10);
		if (tic == 30 + 70 * NVIEWS) Sum();      // (before the cfg quits)
	}

	// --- MODE 4 -------------------------------------------------------------------------------------------
	void ThreeGoes(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			if (o == 5) Check("begun", Begun(), BegunWhy());
			if (Leg(0, key) && Bait(mo, (667, 461), (728, 516), w1, (728, 516))) { opened1 = o; Next(); }
			if (Leg(1, key) && w1.IsOpen() && To(mo, (750, 300))) Next();
			Leg2(mo, 2, key, (840, 300));
			Leg2(mo, 3, key, (1000, 200));
			if (Leg(4, key) && o > 1400) Next();
			Leg2(mo, 5, key, (912, 380));
			if (Leg(6, key)) To(mo, (912, 520));
		}
		if (g == 2)
		{
			if (o == 2) Check("go2Begins", keeper.played && w1.IsShut() && th.GhostsHere() == 1);
			OutOfTheBox(mo, key);
			AjarGhost e = Self(0);
			if (Leg(1, key) && w1.blown && e && e.pos.x > 800 && To(mo, (740, 300)))
			{
				Check("w1OpenedAgainByThePlayedRocket", w1.blown && w1.bursts == 2 && keeper.replayed > 0, String.Format("ot %d (go 1: %d)", o, opened1));
				Next();
			}
			if (ToValve(mo, 2, key) && !atValve) atValve = o;
			Valve(mo, o, key, 8, true);
		}
		if (g == 3)
		{
			int t1 = ThrowAt(1, 0), t2 = ThrowAt(1, 1);
			if (o == 2) Check("go3Begins", keeper.played && th.GhostsHere() == 2 && t1 > 0 && t2 > t1 && keeper.demo.len > t2);
			OutOfTheBox(mo, key);
			if (o == t1 + 2) Check("go2sSelfStarvesIt", keeper.starved && !keeper.MouthsShut());
			if (TheWalk(mo, 1, key, t1, t2)) W2Out(mo, 4, key);
		}
	}

	// --- MODE 5 -------------------------------------------------------------------------------------------
	void ValveEarly(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			if (Leg(0, key) && Bait(mo, (667, 461), (728, 516), w1, (728, 516))) { opened1 = o; Next(); }
			if (Leg(1, key) && o > opened1 + 400) Next();
			if (Leg(2, key) && To(mo, (750, 300))) Next();
			Leg2(mo, 3, key, (840, 300));
			Leg2(mo, 4, key, (912, 380));
			if (Leg(5, key)) To(mo, (912, 520));
		}
		if (g == 2)
		{
			OutOfTheBox(mo, key);
			if (Leg(1, key) && w1.blown && To(mo, (740, 120))) Next();
			if (Leg(2, key) && w1.IsOpen() && To(mo, (750, 220))) Next();
			Leg2(mo, 3, key, (840, 240));
			Leg2(mo, 4, key, (1000, 352));
			if (Leg(5, key) && (!InThen(mo) ? To(mo, (1100, 352)) : true)) Next();
			Leg2(mo, 6, key, (1000, OFF + 352));
			if (Leg(7, key) && To(mo, (976, OFF + 208)))
			{
				AjarGhost e = Self(0);
				Check("go1sSelfNotYetThrough", e && e.pos.x < 760 && !th.paradox, e ? String.Format("self at (%d,%d)", e.pos.x, e.pos.y) : "");
				cause.Activate(mo);
				atValve = o;
				Next();
			}
			if (atValve && o == atValve + 1) Check("w1WholeAtTheThrow", w1.IsShut() && keeper.starved, String.Format("ot %d", o));
		}
		if (t == 6000 || (paradoxSeen && t == paradoxSeen + 40))
		{
			Check("theUniverseEnds", th.paradox && th.paradoxCopy == 1 && th.paradoxWhy.IndexOf("no way through") >= 0 && GoNum() == 2,
				th.paradoxWhy);
			Sum();
		}
	}

	// --- MODE 6 -------------------------------------------------------------------------------------------
	void Measure(PlayerPawn mo, int t)
	{
		if (trial >= 20 || th.paradox) return;
		bool atW2 = trial >= 10;
		AjarBlast b = atW2 ? w2 : w1;
		if (!t0)
		{
			if (t < 10 || !th.goes) return;
			if (trial) Anew(mo);
			t0 = -1;
			return;
		}
		if (t0 < 0)
		{
			mo.A_SetHealth(100);
			let ar = mo.FindInventory("BasicArmor");
			if (ar) ar.Amount = 0;
			if (atW2)
			{
				Go(mo, 384, 1432, 90);
				let a = It();
				a.target = mo;
				a.SetState(a.SeeState);
			}
			else Go(mo, 88, 64, 90);
			t0 = t; hp0 = mo.health; trialFired = keeper.firedRec;
			BaitReset();
			wp = atW2 ? WAY_N + 1 : 0; wq = 0;
			return;
		}
		bool killed = GoNum() > 1;
		bool done = false;
		Vector2 spot = (667, 461), hide = (728, 516);
		if (atW2) { spot = (384, 1432); hide = (480, 1432); }
		// W1: the covered way to P1's hiding place (tools/map_spec.py --way), there until nothing is in the air
		if (!killed && wp < WAY_N) { if (To(mo, Way(wp))) wp++; }
		else if (!killed && wp == WAY_N) { Stand(mo); if (RocketsUp()) wq = 0; else if (++wq > 20) wp++; }
		else if (!killed && Bait(mo, spot, hide, b, (288, 1432), atW2))
		{
			// W1: opened is the end of it; W2: on foot into the opening
			done = !atW2 || To(mo, (384, 1625), STEP) || mo.pos.y > 1615;
		}
		if (done || killed || t - t0 > TRIAL_TICS)
		{
			int cost = killed ? hp0 : hp0 - mo.health;
			resW.Push(atW2 ? 2 : 1); resOpen.Push(done ? t - t0 : -1); resCost.Push(cost); resKilled.Push(killed ? 1 : 0);
			Info(String.Format("bait W%d run %d: %s, health %d (rockets fired %d)", atW2 ? 2 : 1, trial % 10 + 1,
				done ? String.Format("%s at %.1f s", atW2 ? "opened and through" : "opened", (t - t0) / 35.) : killed ? "killed" : "not opened in 30 s",
				killed ? -hp0 : -cost, keeper.firedRec - trialFired));
			trial++;
			t0 = 0;
			Stand(mo);
			if (trial == 20) Summary();
		}
	}
	// MODE 6 and 9 at W1: the covered way from the start (88,64) to HIDE1 (728,516) (tools/map_spec.py --way): up the
	// west side in P2's shadow, round P2, along the north wall past the cell's mouth, down the east wall behind P1
	const WAY_N = 9;
	Vector2 Way(int i)
	{
		static const double X[] = { 80, 240, 240, 270, 304, 544, 752, 744, 728 };
		static const double Y[] = { 320, 480, 760, 864, 880, 880, 672, 540, 516 };
		return (X[i], Y[i]);
	}
	void Summary()
	{
		for (int w = 1; w <= 2; w++)
		{
			int n = 0, ok = 0, cost = 0, worst = 0, killed = 0, tsum = 0, tmax = 0;
			for (int i = 0; i < resW.Size(); i++)
			{
				if (resW[i] != w) continue;
				n++;
				if (resOpen[i] >= 0) { ok++; tsum += resOpen[i]; tmax = max(tmax, resOpen[i]); }
				cost += resCost[i]; worst = max(worst, resCost[i]); killed += resKilled[i];
			}
			Info(String.Format("bait W%d: %d of %d within 30 s (mean %.1f s, longest %.1f s), health lost mean %.1f, worst %d, killed %d",
				w, ok, n, ok ? tsum / 35. / ok : 0., tmax / 35., n ? double(cost) / n : 0., worst, killed));
			Check(String.Format("baitW%dMeasured", w), n == 10);
		}
		Sum();
	}

	// --- MODE 7 -------------------------------------------------------------------------------------------
	void CellWatch(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			if (Leg(0, key) && Bait(mo, (667, 461), (728, 516), w1, (728, 516))) { opened1 = o; Next(); }
			if (Leg(1, key) && w1.IsOpen()) Next();
			if (ToValve(mo, 2, key) && !atValve) atValve = o;
			Valve(mo, o, key, 8, false);
		}
		if (g == 2)
		{
			int t1 = ThrowAt(0, 0), t2 = ThrowAt(0, 1);
			OutOfTheBox(mo, key);
			Leg2(mo, 1, key, (40, 620));            // (out of go 3's way from the box)
			if (Leg(2, key) && keeper.starved && o > t1 && To(mo, ToCell(mo)) && mo.pos.x > 300) Next();
			if (Leg(3, key) && To(mo, (384, 944))) { cellAt = o; Next(); }
			if (Leg(4, key) && o > t1 + 150) Next();
			Leg2(mo, 5, key, (384, 1060));
			Leg2(mo, 6, key, (150, 1280));
			if (Leg(7, key)) To(mo, (40, 1280));
		}
		if (g == 3)
		{
			int t1 = ThrowAt(0, 0);
			AjarGhost e = Self(0), e2 = Self(1);
			// (out of the box once W1 is open and go 1's self through it)
			if (Leg(0, key) && w1.blown && e && e.pos.x > 800 && To(mo, (40, 736))) Next();
			Leg2(mo, 1, key, (740, 300));
			if (Leg(2, key) && w1.IsOpen() && To(mo, (750, 300))) Next();
			Leg2(mo, 3, key, (840, 300));
			if (Leg(4, key) && e && InThen(e) && th.ot > legAt + 35 && To(mo, (1000, 352))) Next();
			if (Leg(5, key) && (!InThen(mo) ? To(mo, (1100, 352)) : true)) Next();
			Leg2(mo, 6, key, (1000, OFF + 380));    // (round the tank's north side, clear of go 1's self at the valve)
			Leg2(mo, 7, key, (840, OFF + 380));
			Leg2(mo, 8, key, (840, OFF + 220));
			if (Leg(9, key) && o > t1 && cause.setting == 1 && e2 && keeper.InCell(e2.pos.xy))
			{
				Check("go3InKBeforeT1", InThen(mo) && !th.paradox, String.Format("ot %d T1 %d", o, t1));
				cause.Activate(mo);
				Next();
			}
		}
		if (t == 7000 || (paradoxSeen && t == paradoxSeen + 40))
		{
			Check("theUniverseEndsAtTheCell", th.paradox && keeper.cellEnds == 1 && th.paradoxCopy == 2 && GoNum() == 3
				&& th.paradoxWhy.IndexOf("the creature stood") >= 0, th.paradoxWhy);
			Sum();
		}
	}

	// --- MODE 8 -------------------------------------------------------------------------------------------
	void Rules(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot;
		if (g == 1)
		{
			if (o == 5) Check("begunFistOnly", Begun() && keeper.haveSphere, BegunWhy());
			if (o == 10) { Go(mo, 976, OFF + 208, 270); cause.Activate(mo); }
			if (o == 11)
			{
				let a = It();
				Check("starvedKeptAsideNotKilled", keeper.starved && a && a.bInvisible && !a.bSolid && !a.bShootable && a.health > 0
					&& (a.pos.xy - keeper.Limbo()).Length() < 1);
				Check("bonesAndMouthsOpen", keeper.bones && (keeper.bones.pos.xy - keeper.home.xy).Length() < 1 && !keeper.MouthsShut());
				Check("theValveSaysShut", SaidStarts("The valve is shut at 0:00 of this go.\nIt starved in its tank, forty years ago."), h.said);
			}
			if (o == 20) Go(mo, 384, 920, 90);
			if (o == 22) Check("intoTheCellWhileStarved", keeper.InCell(mo.pos.xy));
			if (o == 25) cause.Activate(mo);
			if (o == 26)
			{
				Check("fedPutsThePlayerClear", mo.pos.y <= 896 - 16 - 0.5 && keeper.putClear == 1, String.Format("(%d,%d)", mo.pos.x, mo.pos.y));
				Check("fedWholeAtHome", AtHome() && It().health == 4000 && !keeper.bones && keeper.MouthsShut());
				Check("fedItSeesThePlayerAtOnce", It().target == mo);
				Check("theValveSaysOpen", SaidStarts("The valve is open at 0:00 of this go.\nIt was fed after all."), h.said);
			}
			if (o == 28) Go(mo, 600, 100, 90);
			if (o == 30)
			{
				// a plain rocket on W2's face: nothing
				let r = Actor.Spawn("Rocket", (384, 1560, 32));
				r.target = mo; r.vel = (0, 20, 0);
				// the creature's rocket on W1's face
				let s = Actor.Spawn("AjarSpecRocket", (690, 288, 32));
				s.target = It(); s.vel = (20, 0, 0);
			}
			if (o == 45)
			{
				Check("aPlainRocketOpensNothing", w2.IsShut() && !w2.blown && w2.bursts == 0);
				Check("itsRocketOpensW1Fast", w1.IsOpen() && w1.blown && w1.bursts == 1, String.Format("%.2f", w1.Opened()));
			}
			if (o == 50) Go(mo, 776, 288, 0);
			if (o == 52) cause.Activate(mo);
			if (o == 53) Check("starvedW1WholeAtOncePlayerClear", w1.IsShut() && w1.slams == 1 && mo.pos.x <= 768 - 16 - 0.5,
				String.Format("%.2f (%d,%d)", w1.Opened(), mo.pos.x, mo.pos.y));
			if (o == 60) cause.Activate(mo);
			if (o == 70) Check("fedW1OpenAgain", w1.IsOpen() && keeper.feeds == 2);
			if (o == 75) Go(mo, 96, 740, 90);
			if (o > 75 && o < 80) To(mo, (96, 800));
			if (o == 80)
			{
				let si = ThinkerIterator.Create("AjarSpecSphere");
				Check("megasphereTaken", !si.Next() && mo.health == 200);
				Go(mo, 912, 380, 90);
			}
			if (o > 80) To(mo, (912, 520));
		}
		if (g == 2)
		{
			if (o == 3)
			{
				let si = ThinkerIterator.Create("AjarSpecSphere");
				Actor s = Actor(si.Next());
				Check("go2W1WholeAgain", w1.IsShut() && !w1.blown && w2.IsShut());
				Check("go2MegasphereThereAgain", s && (s.pos.xy - keeper.sphereAt.xy).Length() < 1 && !s.bCountItem);
				Check("go2CreaturePlayedAtHome", keeper.played && AtHome() && cause.setting == 0 && keeper.demo && keeper.demo.len > 70);
				Sum();
			}
		}
	}
}
