// The found door lab's checks (map FOUND, tools/map_found.py; found.zs; PLAN.md,
// "The found door lab (FOUND; built 2026-12-01)" and "The found door: the way on
// is a gate, its lever in the booth THEN (2026-12-02)"). MAP=FOUND MODE=n
// tools/smoke.sh, n:
//  1  views for screenshots (tools/smoke_FOUND_1.cfg shoots in the middle of each,
//     about 55 + 80 n): A NOW with D found in F; F NOW with its old door after D
//     is hung THEN; A THEN with D hung; X NOW (P, the seized lever, the window); at
//     the seized lever NOW as one uses it (the lever and, through the window, the
//     shut gate); B THEN towards the window; at the lever THEN as one uses it, the
//     gate before the throw, moving, and open; at the seized lever NOW after the
//     throw (the gate as the past left it: open); B NOW, the gate open.
//  3  the walk, order one. Go 1: through D at F NOW into X, tries the seized lever,
//     on P a long while (S open), out by X's time door. Go 2: waits until the earlier
//     self has gone through D; takes D (R1's line), carries it through the clocked
//     doorway (R3), hangs it in F THEN (R2's line; the old door in F NOW), goes
//     through it into X THEN, throws the lever (THEN's gate moves, NOW's is open at
//     once), comes back, tries USE at D THEN (it stays: R6's line), back NOW, finds
//     the old door rusted, through S while the earlier self stands on P, through W,
//     out. W shut while S is held and the lever not thrown; no universe ended. The
//     look (2026-12-04, a plain door): as found, D is plain at every tic watched in
//     go 1 and again at go 2's start (AJD3, glow 80, the surround young); carried, D
//     is plain and hidden; hung THEN, D stays plain and its old door NOW stays forty
//     years old, its surround aged.
//  4  order two, three goes. Go 1: takes D, hangs it THEN, through it to the lever,
//     throws it, out by X THEN's time door. Go 2: the doors are put back; the earlier
//     self does it all again for real (the old door at the tic it came before, the
//     throw at its tic); go 2 waits for the old door, goes through it onto P, stays,
//     out. Go 3: through S held by go 2's self, through W opened by go 1's, out.
//  5  the wall. Go 1 waits, then walks through D into X. Go 2 takes D first and
//     carries it off: the universe ends (R5) at the tic the self passes F.
//  6  alone: one body through D, on P (S opens), off it, runs back: S is shut before
//     the body can be at it. Then it hangs D THEN, goes through it to the lever and
//     throws it (W open at once NOW, moving THEN), throws it again (W shut again),
//     and again (open); USE at D THEN: it stays; back NOW to S: B is never reached.
//     Go 2 begins with the doors and the lever put back; so does the plate that forgets.
//  7  the lever not thrown: order one's go 1; go 2 through S, held, to W: W is shut and
//     holds the body back; nothing ends.
//  8  the wall THEN: go 1 hangs D THEN and walks THEN through it into X THEN; go 2
//     takes D NOW first (the self's taking is mimed): the universe ends when the
//     self walks through the empty F THEN.
// On foot (8 a tic, running 16 where said); every take, hang and throw by a real USE
// (the engine's CheckUse). THEN is NOW + (0, 4096). A 0..512 by 0..512; F (102, 122
// THEN) in A's west wall at y 384..448; the clocked doorway (101, 121) in its east
// wall at y 192..256; S x 224..288 at y 512..528; B y 528..1040, W (the gate, cause 33,
// sector tag 622) in its west wall at x -16..0, y 768..896, straight across from the
// window, the way on behind it west, north and east (x -144..-16, then y 1056..1184)
// to the exit; X 528..784 by 528..1040, its mouth (D's far side) in its south wall at
// x 624..688, P at (600, 900), the window in the wall x 512..528 at y 768..896, the
// lever right beside it on X's face, y 704..768 (stand at (568, 784), facing 211, the
// lever's north end; NOW the seized lever, thing 6033), X's time door at the north
// end of its east wall, y 960..1024; time door 3 in B's west wall at y 592..656; the
// box west of A (its door at x -208, y 224..288).

class FoundTest : EventHandler
{
	const OFF = 4096;
	const FOOT = 8;
	const RUN = 16;
	const CAUSE = 33;           // the gate's cause, and its seized lever's thing NOW
	const SEIZED = 6033;
	int tic, checks, fails;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarFoundDoor fd;
	AjarShutter s;
	AjarPlate p;
	AjarThenCause wc;
	int hold;
	double holdA;
	int legKey, legNow, legAt;
	int pdxSeen, pdxAt;
	bool summed, said2, wasOut, leaving;
	int outLeg;
	// what was seen along the way
	int inX1, onP1, onP2, takeOt, hangOt, throwOt, oldAt1, offAt, shutAt, maxY, startOt;
	bool shutBefore, carriedNow, carriedThen, noWall, anewDone, wShutSeen;
	// the look (found.zs, R1): per go, the tics D hangs as found and looks plain, forty years old or neither; while
	// carried, the tics and those not plain; while it hangs THEN with its old door NOW, the tics and those not steady
	int lkGo, lkOld, lkPlain, lkBad, carriedTics, carriedBad, steadyTics, steadyBad;
	const STEADY = 128;         // hung THEN with its old door NOW, at least this many tics watched

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }
	string Stay() { return "It will hang here for forty years.\nYou have already found it."; }      // R6's line

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Sum() { if (summed) return; summed = true; Info(String.Format("checks %d, failed %d", checks, fails)); }

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZAtPoint(s.centerspot); }
	bool InThen(Actor a) { return a && tn && tn.when && tn.when.InThen(a.pos.xy); }
	// in X (or its mouth's recess, or its time door's), at either time
	bool InX(Actor a) { return a && a.pos.x > 520 && a.pos.y - (InThen(a) ? OFF : 0) > 456; }

	// the gate W: how open (its ceiling over its floor), NOW or THEN
	const USEANG = 211;         // the way one faces to use the lever from its stand (568, 784): the gate in the same look
	double GateH(bool atThen) { double y = 832 + (atThen ? OFF : 0); return CZ(-8, y) - FZ(-8, y); }
	bool GateOpen(bool atThen) { return GateH(atThen) >= 127; }
	bool GateShut(bool atThen) { return GateH(atThen) <= 1; }
	string GateState() { return String.Format("cause %d, W NOW %d THEN %d", wc ? wc.setting : -1, GateH(false), GateH(true)); }
	// the seized lever NOW: the picture its line shows
	string SeizedTex()
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 130 && l.args[0] == SEIZED && l.sidedef[0]) return TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
		}
		return "none";
	}
	int SeizedUses()
	{
		let it = level.CreateActorIterator(SEIZED, "AjarThenSeized");
		let a = AjarThenSeized(it.Next());
		return a ? a.uses : -1;
	}

	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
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

	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	AjarDoor D() { return fd.door; }
	AjarFrame FNow() { return fd.fNow; }
	AjarFrame FThen() { return fd.fThen; }
	int OldCount()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.IsOld()) n++;
		return n;
	}
	// D hangs in F NOW as found, a plain door as any hung one (AJD3, glow 80, the surround of X's mouth young)
	bool AsFound() { return fd.asFound && D().frame == FNow() && LookOf(D(), true) == 0 && !D().IsOld() && !D().bInvisible; }
	// the surround of X's mouth NOW: "Q" (forty years), "" (young), or what else its colour's wall is
	string SurroundAge()
	{
		Line l = h.FindLine(fd.farNow);
		string base = String.Format("AJTR%d", D().Colour());
		for (int k = 0; l && k < 2; k++)
		{
			Sector sc = k ? l.backsector : l.frontsector;
			for (int i = 0; sc && i < sc.lines.Size(); i++)
				for (int sd = 0; sd < 2; sd++)
				{
					Side side = sc.lines[i].sidedef[sd];
					for (int part = Side.top; side && part <= Side.bottom; part++)
					{
						string n = TexMan.GetName(side.GetTexture(part));
						if (n.Left(base.Length()) ~== base) return n.Mid(base.Length());
					}
				}
		}
		return "?";
	}
	// a shown door's look: 1 forty years old (AJQ3, glow 40), 0 plain (AJD3, glow 80), -1 neither; `around`: the
	// surround of X's mouth NOW goes with it
	int LookOf(AjarDoor d, bool around)
	{
		if (!d || d.bInvisible) return -1;
		string a = around ? SurroundAge() : "";
		if (d.sprite == Actor.GetSpriteIndex('AJQ3') && d.glowR == 40 && (!around || a ~== "Q")) return 1;
		if (d.sprite == Actor.GetSpriteIndex('AJD3') && d.glowR == 80 && (!around || a == "")) return 0;
		return -1;
	}
	string LookState()
	{
		return String.Format("plain %d old %d neither %d; now %d (sprite %s glow %d surround '%s')", lkPlain, lkOld, lkBad,
			LookOf(D(), true), D().sprite == Actor.GetSpriteIndex('AJQ3') ? "AJQ3" : D().sprite == Actor.GetSpriteIndex('AJD3') ? "AJD3" : "other",
			D().glowR, SurroundAge());
	}
	// each tic, before the mode's walk
	void LookWatch()
	{
		int g = GoNum();
		if (g != lkGo) { lkGo = g; lkOld = lkPlain = lkBad = 0; }
		if (th.ot >= 1 && fd.asFound && D().frame == FNow())
		{
			int l = LookOf(D(), true);
			if (l == 1) lkOld++;
			else if (l == 0) lkPlain++;
			else lkBad++;
		}
		if (h.carried == D())
		{
			carriedTics++;
			if (D().sprite != Actor.GetSpriteIndex('AJD3') || !D().bInvisible || D().glowR) carriedBad++;
		}
		if (D().frame == FThen() && fd.OldNow())
		{
			steadyTics++;
			AjarDoor o = FNow().door;
			if (D().sprite != Actor.GetSpriteIndex('AJD3') || D().glowR != 80 || D().bInvisible || LookOf(o, true) != 1) steadyBad++;
		}
	}
	// as found, plain at every tic watched in this go (at least n of them), never anything else
	bool PlainSteady(int n) { return lkPlain >= n && !lkOld && !lkBad; }
	// D hung in F THEN, its old door in F NOW opening onto X NOW, D onto X THEN
	bool HungThen()
	{
		AjarDoor o = FNow().door;
		return D().frame == FThen() && fd.Kept() && fd.OldNow() && o.args[0] == fd.farNow && D().args[0] == fd.farThen && o.oldYears == 40
			&& h.FindLine(fd.farNow) && !(h.FindLine(fd.farNow).flags & Line.ML_BLOCKING);
	}
	bool Nailed()
	{
		AjarFrame f = h.FindFrame(101), g = h.FindFrame(121);
		return f && g && f.door && g.door && f.door.nailer && g.door.nailer && f.door.IsClocked() && g.door.IsClocked();
	}
	int DoorIndex() { return th.dDoor.Find(D()); }
	// the go-1 log's tic at which D was hung in F THEN (-1: not)
	int LoggedHang(int i)
	{
		if (i >= th.logs.Size()) return -1;
		AjarGoLog lg = th.logs[i];
		for (int e = 0; e < lg.tic.Size(); e++) if (th.dDoor[lg.door[e]] == D() && lg.frm[e] == FThen()) return lg.tic[e];
		return -1;
	}
	int LoggedTake(int i)
	{
		if (i >= th.logs.Size()) return -1;
		AjarGoLog lg = th.logs[i];
		for (int e = 0; e < lg.tic.Size(); e++) if (th.dDoor[lg.door[e]] == D() && lg.car[e] && lg.fFrm[e] == FNow()) return lg.tic[e];
		return -1;
	}
	// go i's (from 0) first throw of the gate's lever (-1: none)
	int LoggedThrow(int i)
	{
		if (i >= th.logs.Size()) return -1;
		AjarGoLog lg = th.logs[i];
		for (int e = 0; e < lg.cTic.Size(); e++) if (lg.cTid[e] == CAUSE) return lg.cTic[e];
		return -1;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "FOUND")) return;
		if (mode == 3 || mode == 4) Check("levelLeft", e.NextMap ~== "FOUND" && th && th.won.Find(1) < th.won.Size() && said2);
		Sum();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // the next level is not to take the test up
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "FOUND")) return;
		if (level.totaltime > level.maptime + 10) return;
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return;
		if (!fd) fd = AjarFoundDoor.Of(0);
		if (!fd || !fd.Know()) return;
		if (!wc) wc = tn.FindCause(CAUSE);
		if (!s)
		{
			let it = ThinkerIterator.Create("AjarShutter");
			AjarShutter a;
			while (a = AjarShutter(it.Next())) if (a.args[0] == 621) s = a;
			let pi = ThinkerIterator.Create("AjarPlate");
			p = AjarPlate(pi.Next());
		}
		if (!wc || !s || !p) return;
		int t = tic++;
		if (!th.paradox) mo.player.cheats |= CF_GODMODE;
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) %s go=%d ot=%d at=%d selves=%d D=%s old=%d kept=%d S=%.2f %s P=%d carried=%s paradox=%d health=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, InThen(mo) ? "THEN" : "NOW", GoNum(), th.ot, th.at, th.GhostsHere(),
				D().frame ? String.Format("in %d", D().frame.args[0]) : D().carried ? "carried" : "leaning", OldCount(), fd.Kept(),
				s.Opened(), GateState(), p.pressed, h.carried ? h.carried.Label() : "-", th.paradoxes, mo.health);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d", t, th.ot, th.takes.Size(), th.paradoxCopy)); }
		if (!InThen(mo) && mo.pos.x < 512) maxY = max(maxY, int(mo.pos.y));        // (NOW, west of X: how far north into B or past W)
		LookWatch();
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Walk3(mo, t);
		else if (mode == 4) OrderTwo(mo, t);
		else if (mode == 5) Wall(mo, t);
		else if (mode == 6) Alone(mo, t);
		else if (mode == 7) NotThrown(mo, t);
		else if (mode == 8) WallThen(mo, t);
	}

	// --- legs used by several modes ------------------------------------------------------------------
	// out through W (open) by the way behind it: west, north, east, and north into the lab's exit
	void OutByW(Actor mo)
	{
		Vector2 q = (256, 1300);
		if (outLeg == 0) q = (-80, 832);
		else if (outLeg == 1) q = (-80, 1120);
		else if (outLeg == 2) q = (256, 1120);
		if (To(mo, q) && outLeg < 3) outLeg++;
	}
	// through F (D or its old door) into X, at the player's time; true once there
	bool IntoX(Actor mo) { if (InX(mo)) { Stand(mo); return true; } To(mo, (-60, 416 + (InThen(mo) ? OFF : 0))); return false; }
	// out of X by D's mouth into A (by F), at the player's time; true once there
	bool OutOfX(Actor mo, double speed = FOOT) { if (!InX(mo)) { Stand(mo); return true; } To(mo, (656, 500 + (InThen(mo) ? OFF : 0)), speed); return false; }
	// through the clocked doorway, NOW to THEN or THEN to NOW
	bool ToThen(Actor mo) { if (InThen(mo)) { Stand(mo); return true; } To(mo, (600, 224)); return false; }
	bool ToNow(Actor mo) { if (!InThen(mo)) { Stand(mo); return true; } To(mo, (600, OFF + 224)); return false; }
	// X's time door (4 NOW, 5 THEN): to before it, then into it
	void OutByXDoor(Actor mo, int n, int key, bool atThen)
	{
		double dy = atThen ? OFF : 0;
		Leg2(mo, n, key, (740, dy + 992));
		if (Leg(n + 1, key)) To(mo, (840, dy + 992));
	}

	// go 1 of order one (MODE 3, 5, 7): through D into X, on P until `till`, out by X's time door. `wait`: it
	// stands at the start until then. `seized`: on the way to P it tries the seized lever NOW.
	void OrderOneGo1(PlayerPawn mo, int key, int wait, int till, bool seized = false)
	{
		int o = th.ot;
		if (Leg(0, key) && o >= wait && To(mo, (40, 416))) Next();
		if (Leg(1, key) && IntoX(mo)) { inX1 = o; Info(String.Format("go 1 into X at ot %d", o)); Next(); }
		if (Leg(2, key) && (!seized || To(mo, (568, 784))))
		{
			if (seized)
			{
				mo.angle = USEANG;
				PressUse(mo);
			}
			Next();
		}
		if (Leg(3, key) && (!seized || Since() == 2))
		{
			if (seized)
				Check("seizedLeverNow", Said() == "Seized with rust. It has not moved in years." && SeizedUses() == 1 && SeizedTex() == "AJ34RU"
					&& !wc.setting && GateShut(false), String.Format("said \"%s\", %s, the lever %s", Said(), GateState(), SeizedTex()));
			Next();
		}
		if (Leg(4, key) && To(mo, (600, 900))) { onP1 = o; Next(); }
		if (Leg(5, key) && Since() == 15)
		{
			Check("go1OnPHoldsS", p.pressed && s.IsOpen() && !th.paradox, String.Format("ot %d S %.2f", o, s.Opened()));
			Next();
		}
		if (Leg(6, key) && o >= till) Next();
		OutByXDoor(mo, 7, key, false);      // into X's time door: the box, a new go
	}

	// a later go out of the box into A (by time door 1), when `ready`
	void OutOfBox(PlayerPawn mo, int key, int n, bool ready)
	{
		if (th.ot == 3) Go(mo, -240, 256, 0);
		if (Leg(n, key) && ready && th.ot > 3 && To(mo, (60, 256))) Next();
	}

	// ======================================================================================
	// MODE 3: the walk, order one
	void Walk3(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			if (o == 3)
				Check("begun", th.goes && th.fight == 1 && Nailed() && AsFound() && !FThen().door && !OldCount() && s.IsShut() && GateShut(false)
					&& GateShut(true) && !wc.setting && SeizedTex() == "AJ34RU" && !fd.Kept() && th.pdxClock,
					String.Format("D %d asFound %d look %d; %s", D().frame ? D().frame.args[0] : 0, fd.asFound, LookOf(D(), false), GateState()));
			if (o == 140) Check("foundPlainSteady", AsFound() && PlainSteady(130), LookState());
			OrderOneGo1(mo, key, 0, 1000, true);
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				Check("doorsAsFoundAtGo2", D().frame == FNow() && !FThen().door && !OldCount() && fd.asFound && th.at == 1 && th.GhostsHere() == 1
					&& s.IsShut() && GateShut(false) && !wc.setting && !h.carried);
				shutBefore = true;
			}
			if (o == 4) Check("foundLookAgain", AsFound());
			if (o == 50) Check("foundPlainAgainAtGo2", AsFound() && PlainSteady(45), LookState());
			if (o == inX1 + 2) Check("selfThroughDNoWall", e && InX(e) && !th.paradox && !fd.walls, e ? String.Format("self at (%d,%d)", e.pos.x, e.pos.y) : "no self");
			// the way on stays shut while S is held and the lever not thrown
			if (o == onP1 + 20)
				Check("wShutWhileSHeldLeverNot", s.IsOpen() && p.pressed && e && InX(e) && !wc.setting && GateShut(false) && GateShut(true), GateState());
			if (shutBefore && !wc.setting && !GateShut(false)) shutBefore = false;
			OutOfBox(mo, key, 0, e && InX(e));
			if (Leg(1, key) && To(mo, (40, 416))) { startOt = o; Next(); }
			if (Leg(2, key))
			{
				mo.angle = 180;
				PressUse(mo);
				takeOt = o;
				Next();
			}
			if (Leg(3, key) && Since() == 2)
			{
				Check("r1TakenAsAnyDoor", h.carried == D() && !D().frame && !FNow().door && fd.takenSays == 1
					&& Said() == "This door was found hanging.\nNobody has hung it yet.", String.Format("said \"%s\"", Said()));
				Next();
			}
			Leg2(mo, 4, key, (440, 224));
			if (Leg(5, key) && ToThen(mo)) { carriedThen = h.carried == D(); Info(String.Format("go 2 THEN with D at ot %d", o)); Next(); }
			Leg2(mo, 6, key, (40, OFF + 416));
			if (Leg(7, key))
			{
				Check("carriedPlain",carriedTics > 30 && !carriedBad && h.carried == D(), String.Format("carried %d tics, %d not plain", carriedTics, carriedBad));
				mo.angle = 180;
				PressUse(mo);
				hangOt = o;
				Next();
			}
			if (Leg(8, key) && Since() == 2)
			{
				Check("r3CarriedThroughTheDoorway", carriedThen && InThen(mo));
				Check("r2HungThenOldDoorNow", HungThen() && !h.carried && fd.hungSays == 1
					&& Said() == "Forty years on it still hangs there: the door you found.", String.Format("said \"%s\"", Said()));
				Next();
			}
			// through D THEN into X THEN, to the lever
			if (Leg(9, key) && IntoX(mo)) { Check("intoXThenByD", InThen(mo) && InX(mo) && D().frame == FThen() && !th.paradox); Next(); }
			Leg2(mo, 10, key, (568, OFF + 784));
			if (Leg(11, key))
			{
				Check("wShutUntilTheThrow", shutBefore && GateShut(false) && GateShut(true) && !wc.setting, GateState());
				mo.angle = USEANG;
				PressUse(mo);
				throwOt = o;
				Next();
			}
			if (Leg(12, key) && Since() == 2)
			{
				double hT = GateH(true);
				Check("leverThrownNowOpenAtOnceThenMoving", wc.setting == 1 && GateOpen(false) && hT > 0 && hT < 64 && SeizedTex() == "AJ34RUN"
					&& Said().IndexOf(String.Format("The lever is thrown at %d:%02d of this go.", throwOt / 35 / 60, throwOt / 35 % 60)) == 0,
					String.Format("%s; said \"%s\"; the seized lever %s", GateState(), Said(), SeizedTex()));
				Next();
			}
			if (Leg(13, key) && Since() == 70)      // watching it through the window
			{
				Check("gateThenOpenAfterItsTravel", GateOpen(true) && GateOpen(false), GateState());
				Next();
			}
			// back out by D THEN; USE at it: it stays
			if (Leg(14, key) && OutOfX(mo)) { Check("outOfXThenByD", InThen(mo) && !InX(mo) && mo.pos.x < 100); Next(); }
			Leg2(mo, 15, key, (40, OFF + 416));
			if (Leg(16, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(17, key) && Since() == 2)
			{
				Check("r6FoundDoorStaysThen", HungThen() && !h.carried && fd.staysSays == 1 && Said() == Stay(), String.Format("said \"%s\"", Said()));
				Next();
			}
			Leg2(mo, 18, key, (440, OFF + 224));
			if (Leg(19, key) && ToNow(mo)) Next();
			Leg2(mo, 20, key, (40, 416));
			if (Leg(21, key))
			{
				mo.angle = 180;
				PressUse(mo);
				Next();
			}
			if (Leg(22, key) && Since() == 2)
			{
				Check("r2OldDoorRusted", Said() == "Rusted to its frame." && !h.carried && fd.OldNow() && D().frame == FThen() && LookOf(FNow().door, true) == 1,
					String.Format("said \"%s\"", Said()));
				Next();
			}
			Leg2(mo, 23, key, (256, 470));
			if (Leg(24, key))
			{
				Check("sHeldByTheEarlierSelf", s.IsOpen() && p.pressed && e && InX(e) && !p.On(mo), String.Format("ot %d", o));
				Info(String.Format("go 2 at S at ot %d: %d tics from its start (out of the box at ot 4), %d from the self's going through D; the self on P from ot %d to 1000",
					o, o - 4, o - inX1, onP1));
				Next();
			}
			Leg2(mo, 25, key, (256, 700));
			Leg2(mo, 26, key, (40, 832));
			if (Leg(27, key) && Since() == 5)
			{
				Check("wayOpenByTheLever", GateOpen(false) && wc.setting == 1 && fd.Kept() && !th.paradox && !fd.walls, GateState());
				Check("hungThenSteady", steadyTics >= STEADY && !steadyBad, String.Format("%d tics hung THEN, %d not steady", steadyTics, steadyBad));
				Next();
			}
			if (Leg(28, key)) leaving = true;
		}
		if (leaving) OutByW(mo);
		if (!th.goes && t > 50 && !said2 && mo.pos.x < -20)
		{
			said2 = true;
			Check("roomLeftByW", th.won.Find(1) < th.won.Size() && wc.setting == 1 && GateOpen(false) && !th.paradox && GoNum() == 0 && !fd.walls);
		}
	}

	// ======================================================================================
	// MODE 4: order two, three goes
	void OrderTwo(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			Leg2(mo, 0, key, (40, 416));
			if (Leg(1, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(2, key) && Since() == 2)
			{
				Check("go1TakesD", h.carried == D() && fd.takenSays == 1 && Said() == "This door was found hanging.\nNobody has hung it yet.");
				Next();
			}
			Leg2(mo, 3, key, (440, 224));
			if (Leg(4, key) && ToThen(mo)) Next();
			Leg2(mo, 5, key, (40, OFF + 416));
			if (Leg(6, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(7, key) && Since() == 2)
			{
				oldAt1 = fd.oldAt;
				Check("go1HungThen", HungThen() && fd.hungSays == 1 && oldAt1 >= 0 && abs(oldAt1 - LoggedHang(0)) <= 1, String.Format("old door at ot %d, logged %d", oldAt1, LoggedHang(0)));
				Next();
			}
			if (Leg(8, key) && IntoX(mo)) { inX1 = o; Next(); }
			Leg2(mo, 9, key, (568, OFF + 784));
			if (Leg(10, key)) { mo.angle = USEANG; PressUse(mo); throwOt = o; Next(); }
			if (Leg(11, key) && Since() == 2)
			{
				Check("go1ThrowsTheLever", wc.setting == 1 && GateOpen(false) && InThen(mo), GateState());
				Next();
			}
			if (Leg(12, key) && Since() == 70) Next();
			OutByXDoor(mo, 13, key, true);       // X THEN's time door: go 2
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			int di = DoorIndex(), take = LoggedTake(0), hang = LoggedHang(0), thr = LoggedThrow(0);
			if (o == 2)
			{
				Check("doorsAndLeverPutBack", D().frame == FNow() && !FThen().door && !OldCount() && fd.asFound && fd.oldAt < 0 && th.GhostsHere() == 1
					&& !wc.setting && GateShut(false) && GateShut(true) && take > 0 && hang > take && thr > hang,
					String.Format("logged take %d hang %d throw %d; %s", take, hang, thr, GateState()));
				noWall = true;
			}
			if (e && di >= 0 && th.dHold[di] == 0 && D().carried)
			{
				if (InThen(e)) carriedThen = true;
				else carriedNow = true;
			}
			if (o == take + 1)
				Check("selfTakesDForReal", D().carried && !D().frame && !FNow().door && di >= 0 && th.dHold[di] == 0 && !h.carried && e && !InThen(e)
					&& fd.takenSays == 1, String.Format("ot %d", o));       // (said once, in go 1: not for the self)
			if (o == hang - 1) Check("notYetHungThen", !FThen().door && !OldCount() && D().carried);
			// (the old door's tic is the record's: go 1's USE by the test came after that tic's GoWatch, so its log, which
			// the self follows, has it a tic later than go 1 saw it)
			if (o == hang + 2)
				Check("selfHangsDThenAtItsTic", HungThen() && fd.oldAt == hang && carriedNow && carriedThen && e && InThen(e) && fd.hungSays == 1,
					String.Format("old door at ot %d, logged %d, in go 1 seen at %d", fd.oldAt, hang, oldAt1));
			if (th.paradox || fd.walls) noWall = false;
			if (o == inX1 + 2) Check("selfThroughDThenNoWall", e && InX(e) && InThen(e) && noWall, e ? String.Format("self at (%d,%d)", e.pos.x, e.pos.y) : "no self");
			if (o == thr - 1) Check("notYetThrown", !wc.setting && GateShut(false), GateState());
			if (o == thr + 2) Check("selfThrowsAtItsTic", wc.setting == 1 && GateOpen(false) && th.pdxDone == 1 && !th.pdxMimes, GateState());
			// go 2: waits for the old door NOW, goes through it onto P
			OutOfBox(mo, key, 0, fd.OldNow());
			Leg2(mo, 1, key, (40, 416));
			if (Leg(2, key) && IntoX(mo))
			{
				Check("go2ThroughTheOldDoor", fd.OldNow() && InX(mo) && !InThen(mo) && noWall, String.Format("ot %d", o));
				Next();
			}
			if (Leg(3, key) && To(mo, (600, 900))) { onP2 = o; Next(); }
			if (Leg(4, key) && Since() == 15) { Check("go2OnPHoldsS", p.pressed && s.IsOpen()); Next(); }
			if (Leg(5, key) && o >= 700) Next();
			OutByXDoor(mo, 6, key, false);       // go 3
		}
		if (g == 3)
		{
			AjarGhost e1 = Self(0), e2 = Self(1);
			if (o == 2)
				Check("go3TwoSelves", th.GhostsHere() == 2 && D().frame == FNow() && !wc.setting && GateShut(false) && LoggedThrow(0) > 0 && LoggedThrow(1) < 0);
			if (th.paradox || fd.walls) noWall = false;
			OutOfBox(mo, key, 0, o >= onP2 + 10 && wc.setting == 1);
			Leg2(mo, 1, key, (256, 470));
			if (Leg(2, key))
			{
				Check("sHeldByGo2sSelf", s.IsOpen() && p.pressed && e2 && InX(e2) && !InThen(e2) && fd.OldNow() && noWall, String.Format("ot %d", o));
				Next();
			}
			Leg2(mo, 3, key, (256, 700));
			Leg2(mo, 4, key, (40, 832));
			if (Leg(5, key) && Since() == 5)
			{
				Check("wayOpenByGo1sSelf", GateOpen(false) && wc.setting == 1 && fd.Kept() && !th.paradox && !fd.walls && th.pdxDone >= 1, GateState());
				Next();
			}
			if (Leg(6, key)) leaving = true;
		}
		if (leaving) OutByW(mo);
		if (!th.goes && t > 50 && !said2 && mo.pos.x < -20)
		{
			said2 = true;
			Check("roomLeftByW", th.won.Find(1) < th.won.Size() && wc.setting == 1 && !th.paradox && !fd.walls);
		}
	}

	// ======================================================================================
	// MODE 5: the wall
	void Wall(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (th.paradox)
		{
			Stand(mo);
			if (t == pdxSeen + 5)
			{
				Check("r5SelfThroughAnEmptyFrameEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && fd.walls == 1 && fd.wallGo == 1
					&& abs(fd.wallAt - inX1) <= 1 && pdxAt == fd.wallAt + 1 && mo.health <= 0 && h.carried == D() && !FNow().door
					&& th.paradoxWhy == "You changed the past, and your earlier self walked through a door\nthat was not there. This timeline cannot be."
					&& th.paradoxAt.x > 520,
					String.Format("wall at ot %d (go 1 into X at %d), ended at %d, at (%d,%d)", fd.wallAt, inX1, pdxAt, th.paradoxAt.x, th.paradoxAt.y));
				Sum();
			}
			return;
		}
		if (g == 1) OrderOneGo1(mo, key, 100, 400);
		if (g == 2)
		{
			AjarGhost e = Self(0);
			OutOfBox(mo, key, 0, true);
			Leg2(mo, 1, key, (40, 416));
			if (Leg(2, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(3, key) && Since() == 2)
			{
				Check("takenBeforeTheSelfCame", h.carried == D() && !FNow().door && e && !InX(e) && o < inX1 - 30, String.Format("ot %d, the self into X at %d", o, inX1));
				Next();
			}
			Leg2(mo, 4, key, (440, 470));
			if (o == inX1 + 20) { Check("r5SelfThroughAnEmptyFrameEndsIt", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 6: alone
	void Alone(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 2 || anewDone) { AnewAfterAlone(mo); return; }
		if (g != 1) return;
		if (o == 3) Check("begun", AsFound() && s.IsShut() && !wc.setting && GateShut(false));
		Leg2(mo, 0, key, (40, 416));
		if (Leg(1, key) && IntoX(mo)) Next();
		Leg2(mo, 2, key, (600, 900));
		if (Leg(3, key) && Since() == 15)
		{
			Check("onPSOpens", p.pressed && s.IsOpen());
			offAt = o;
			shutAt = -1;
			Next();
		}
		if (offAt && shutAt < 0 && s.IsShut()) shutAt = o;
		if (Leg(4, key) && OutOfX(mo, RUN)) Next();
		if (Leg(5, key) && To(mo, (256, 490), RUN))
		{
			Check("sShutBeforeTheBodyCouldBeThere", shutAt > 0 && shutAt <= offAt + 14 && o > shutAt && s.IsShut(),
				String.Format("off P at ot %d, S shut at %d, at S at %d", offAt, shutAt, o));
			Next();
		}
		if (Leg(6, key)) { mo.vel.xy = (0, FOOT); if (Since() == 40) { Check("sHoldsTheBodyBack", mo.pos.y < 512 && s.IsShut(), String.Format("y %d", mo.pos.y)); Next(); } }
		// D hung THEN alone, and through it to the lever
		Leg2(mo, 7, key, (40, 416));
		if (Leg(8, key)) { mo.angle = 180; PressUse(mo); Next(); }
		Leg2(mo, 9, key, (440, 224));
		if (Leg(10, key) && ToThen(mo)) Next();
		Leg2(mo, 11, key, (40, OFF + 416));
		if (Leg(12, key)) { mo.angle = 180; PressUse(mo); Next(); }
		if (Leg(13, key) && Since() == 2) { Check("hungThenAlone", HungThen()); Next(); }
		if (Leg(14, key) && IntoX(mo)) Next();
		Leg2(mo, 15, key, (568, OFF + 784));
		if (Leg(16, key)) { mo.angle = USEANG; PressUse(mo); Next(); }
		if (Leg(17, key) && Since() == 2)
		{
			Check("leverOpensW", wc.setting == 1 && GateOpen(false) && GateH(true) > 0 && GateH(true) < 64, GateState());
			Next();
		}
		if (Leg(18, key) && Since() == 70) { Check("wThenOpen", GateOpen(true)); mo.angle = USEANG; PressUse(mo); Next(); }
		if (Leg(19, key) && Since() == 2)
		{
			Check("leverThrownTwiceWShutAgain", !wc.setting && GateShut(false) && GateH(true) > 64 && GateH(true) < 128 && SeizedTex() == "AJ34RU", GateState());
			Next();
		}
		if (Leg(20, key) && Since() == 70) { Check("wThenShutAgain", GateShut(true) && GateShut(false)); mo.angle = USEANG; PressUse(mo); Next(); }
		if (Leg(21, key) && Since() == 70) { Check("thrownAThirdTimeOpen", wc.setting == 1 && GateOpen(false) && GateOpen(true), GateState()); Next(); }
		if (Leg(22, key) && OutOfX(mo)) Next();
		Leg2(mo, 23, key, (40, OFF + 416));
		if (Leg(24, key)) { mo.angle = 180; PressUse(mo); Next(); }
		if (Leg(25, key) && Since() == 2)
		{
			Check("r6FoundDoorStaysAlone", HungThen() && !h.carried && fd.staysSays == 1 && Said() == Stay(), String.Format("said \"%s\"", Said()));
			Next();
		}
		Leg2(mo, 26, key, (440, OFF + 224));
		if (Leg(27, key) && ToNow(mo)) Next();
		Leg2(mo, 28, key, (256, 490));
		if (Leg(29, key))
		{
			mo.vel.xy = (0, FOOT);
			if (Since() == 40)
			{
				Check("farSideNotReachedWithWOpen", mo.pos.y < 512 && maxY < 528 && s.IsShut() && GateOpen(false) && wc.setting == 1 && fd.Kept() && !th.paradox && !p.pressed,
					String.Format("y %d, the most %d; %s", mo.pos.y, maxY, GateState()));
				Next();
			}
		}
		Leg2(mo, 30, key, (60, 256));
		if (Leg(31, key)) To(mo, (-120, 256));        // into time door 1: the box, go 2
	}

	// MODE 6, after: go 2 begins with the doors and the lever put back (D found in F NOW, no old door, W shut); the
	// plate that forgets does the same and leaves nobody else
	void AnewAfterAlone(PlayerPawn mo)
	{
		int o = th.ot;
		if (o == 2 && !anewDone)
			Check("go2DoorsAndLeverPutBack", D().frame == FNow() && !FThen().door && !OldCount() && fd.asFound && !fd.Kept() && th.GhostsHere() == 1 && !h.carried
				&& !wc.setting && GateShut(false) && GateShut(true) && SeizedTex() == "AJ34RU", GateState());
		if (o == 4 && !anewDone)
		{
			Go(mo, -370, 256, 180);
			let it = ThinkerIterator.Create("AjarAnew");
			AjarAnew a = AjarAnew(it.Next());
			if (a) a.Used(mo);
			anewDone = true;
		}
		if (anewDone) Stand(mo);
		if (anewDone && o == 3 && GoNum() == 1)
		{
			Check("anewDoorsAsFound", D().frame == FNow() && !FThen().door && !OldCount() && AsFound() && !th.GhostsHere() && th.takes.Size() == 1
				&& !wc.setting && GateShut(false)
				&& Said() == "Every go is forgotten. Nobody else is here,\nand the doors are as when you first came in.", String.Format("said \"%s\"", Said()));
			Sum();
		}
	}

	// ======================================================================================
	// MODE 7: the lever not thrown. Order one's go 1 holds S; go 2 goes through S to W, which stays shut.
	void NotThrown(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1) OrderOneGo1(mo, key, 0, 600);
		if (g == 2)
		{
			AjarGhost e = Self(0);
			OutOfBox(mo, key, 0, o >= onP1 + 10);
			Leg2(mo, 1, key, (256, 470));
			if (Leg(2, key)) { Check("sHeldBySelf", s.IsOpen() && p.pressed); Next(); }
			Leg2(mo, 3, key, (256, 700));
			Leg2(mo, 4, key, (40, 832));
			if (Leg(5, key) && Since() == 5)
			{
				Check("wShutLeverNotThrownSHeld", GateShut(false) && !wc.setting && s.IsOpen() && p.pressed && !fd.Kept() && Said().IndexOf("found hanging") < 0,
					String.Format("%s; said \"%s\"", GateState(), Said()));
				Next();
			}
			if (Leg(6, key))
			{
				mo.vel.xy = (-FOOT, 0);
				if (Since() == 30)
				{
					Check("wHoldsTheBodyBack", mo.pos.x > 0 && GateShut(false) && !th.paradox && !fd.walls && D().frame == FNow(), String.Format("x %d", mo.pos.x));
					Sum();
					Next();
				}
			}
		}
	}

	// ======================================================================================
	// MODE 8: the wall THEN. Go 1 waits, takes D, hangs it THEN and walks THEN through it into X THEN, out by X
	// THEN's time door. Go 2 takes D NOW first: the self's taking is mimed, so it never hangs D THEN, and the
	// universe ends when the self walks through the empty F THEN.
	void WallThen(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (th.paradox)
		{
			Stand(mo);
			if (t == pdxSeen + 5)
			{
				Check("r5ThenSelfThroughAnEmptyFrameEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && fd.walls == 1 && fd.wallGo == 1
					&& abs(fd.wallAt - inX1) <= 1 && !FThen().door && h.carried == D() && th.logs[0].broken.Size() == 1 && th.paradoxAt.y > OFF
					&& th.paradoxWhy == "You changed the past, and your earlier self walked through a door\nthat was not there. This timeline cannot be.",
					String.Format("wall at ot %d (go 1 into X THEN at %d), at (%d,%d)", fd.wallAt, inX1, th.paradoxAt.x, th.paradoxAt.y));
				Sum();
			}
			return;
		}
		if (g == 1)
		{
			if (Leg(0, key) && o >= 60 && To(mo, (40, 416))) Next();
			if (Leg(1, key)) { mo.angle = 180; PressUse(mo); Next(); }
			Leg2(mo, 2, key, (440, 224));
			if (Leg(3, key) && ToThen(mo)) Next();
			Leg2(mo, 4, key, (40, OFF + 416));
			if (Leg(5, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(6, key) && Since() == 2) { Check("go1HungThen", HungThen()); Next(); }
			if (Leg(7, key) && IntoX(mo)) { inX1 = o; Check("go1IntoXThen", InThen(mo) && D().frame == FThen()); Next(); }
			OutByXDoor(mo, 8, key, true);      // X THEN's time door
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			OutOfBox(mo, key, 0, true);
			Leg2(mo, 1, key, (40, 416));
			if (Leg(2, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(3, key) && Since() == 2)
			{
				Check("takenFirst", h.carried == D() && o < LoggedTake(0), String.Format("ot %d, go 1 took it at %d", o, LoggedTake(0)));
				Next();
			}
			Leg2(mo, 4, key, (440, 470));
			if (o == LoggedTake(0) + 2) Check("selfsTakingMimed", h.carried == D() && th.logs[0].broken.Size() == 1 && !th.paradox);
			if (o == inX1 + 20) { Check("r5ThenSelfThroughAnEmptyFrameEndsIt", false, "no end"); Sum(); }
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
		View(mo, t, 0, 220, 300, 152, "A NOW: D found in F (west wall), S to the right");
		if (t >= 20 && t < 90) Info(String.Format("view 0 t=%d maptime %d: D's look %d (glow %d, surround '%s')", t, level.maptime, LookOf(D(), true), D().glowR, SurroundAge()));
		if (t == 20 + 80 * 1 - 5)
		{
			AjarDoor d = h.Unhang(FNow());
			h.Hang(d, FThen());
			Info(String.Format("D hung THEN: old door NOW %d", fd.OldNow()));
		}
		View(mo, t, 1, 220, 300, 152, "F NOW after D is hung THEN: its old door");
		View(mo, t, 2, 220, OFF + 300, 152, "A THEN: D hung in F");
		View(mo, t, 3, 640, 1010, 250, "X NOW: P near, the window right, the seized lever beside it");
		View(mo, t, 4, 568, 784, USEANG, "at the seized lever NOW as one uses it: the lever, and the shut gate through the window");
		View(mo, t, 5, 300, OFF + 700, 30, "B THEN towards the window: X THEN beyond the bars");
		View(mo, t, 6, 568, OFF + 784, USEANG, "at the lever THEN as one uses it: the lever and the gate, before the throw");
		if (t == 20 + 80 * 7)
		{
			// the throw, by a real USE at the lever, facing as at it
			Go(mo, 568, OFF + 784, USEANG);
			PressUse(mo);
			Info(String.Format("thrown: %s", GateState()));
		}
		View(mo, t, 7, 568, OFF + 784, USEANG, "at the lever THEN as one uses it: the gate moving (about 35 tics after the throw)");
		View(mo, t, 8, 568, OFF + 784, USEANG, "at the lever THEN as one uses it: the gate open");
		View(mo, t, 9, 568, 784, USEANG, "at the seized lever NOW after the throw: the gate as the past left it, open");
		View(mo, t, 10, 300, 832, 180, "B NOW after the throw: W open in the west wall, bright");
		if (t == 20 + 80 * 10 + 50) Sum();
	}
}
