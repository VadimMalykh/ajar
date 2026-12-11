// The four-times lab's checks (map ROUND, tools/map_round.py; then.zs AfterOpen, OldOpenWords, ClearOfLine; leak.zs
// RegionTime). MAP=ROUND MODE=n tools/smoke.sh. NOW's coordinates; THEN y + 4096, BEFORE y + 8192, AFTER y - 4096.
// The street y 0..256: R0 x 0..512, R1 528..1040, R2 1056..1568, R3 1584..2096, gateways between (y 64..192). Frames
// in its north wall: a 101 (x 400..464), b 102 (912..976), c 103 (1488..1552). Rooms north of it (y 400..656): X1
// x 96..416 (floor 48), X2 624..944 (96), X3 1152..1472 (144); far sides RED 201, BLUE 202, GREEN 203 in their north
// walls, home frames h1 104, h2 105, h3 106 in their south walls. Ids: NOW n, THEN n + 20, BEFORE n + 40, AFTER n + 60.
// The bus's doorways at R0's south wall: 151 NOW / 251 AFTER (x 64..128), 152 NOW / 252 THEN (192..256), 153 THEN /
// 253 BEFORE (320..384), each behind a squeeze at y 0. Regions AFTER: R1 1, R2 2, R3 3, X1 4, X2 5, X3 6 (sources);
// the gateway into R1, R2, R3 is the sector at x 512..528, 1040..1056, 1568..1584 (tags 41..43).
//   1 the start; 2 the whole walk, six door actions, the bus, the goal, the level left; 3 refusals; 4 a stretch taken
//   again (BLUE re-hung into a THEN) and freed, nobody crushed; 5 monsters: an X1 imp through RED's old self into R0,
//   nobody left in a wall; 6 views (screenshots, cfg).

class RoundTest : EventHandler
{
	const OFF = 4096;
	const AY = -4096;
	const WALKKEY = 0x1900;
	int tic, step, stepTic, mode;
	int checks, fails;
	bool finished;
	AjarHandler h;
	AjarThenHandler th;
	AjarLeakHandler lk;
	AjarDoor red, blue, green;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "ROUND"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done()
	{
		if (finished) return;
		finished = true;
		Console.Printf("AJARTEST roundDone=1 checks=%d failed=%d", checks, fails);
	}

	// --- the steps: each runs until it says it is over (Next); T() its tics so far ---------------------------------
	int T() { return tic - stepTic; }
	void Next() { step++; stepTic = tic + 1; Keys(); walking = false; wx.Clear(); wy.Clear(); wi = 0; }
	// the step is over once `ok` holds (passed) or after `limit` tics (failed)
	bool Upto(bool ok, int limit, string what, string info = "")
	{
		if (!ok && T() < limit) return false;
		Check(what, ok, info .. String.Format(" (%d tics)", T()));
		Next();
		return true;
	}

	// --- the place -----------------------------------------------------------------------------------------------
	static double Y(int t) { return t == AjarThen.T_THEN ? OFF : t == AjarThen.T_BEFORE ? 2 * OFF : t == AjarThen.T_AFTER ? AY : 0; }
	static int Id(int n, int t) { return n + 20 * AjarThen.IdStep(t); }
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return AjarMapCount.Name(t); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	string Where(Actor mo) { return mo ? String.Format("(%.1f,%.1f,%.1f) %s", mo.pos.x, mo.pos.y, mo.pos.z, TN(TimeOf(mo))) : "none"; }
	// in place p (R0..R3 the street's pieces, 4..6 X1..X3) at time t
	bool InPlace(Actor a, int p, int t)
	{
		static const double x1[] = { 0, 528, 1056, 1584, 96, 624, 1152 };
		static const double x2[] = { 512, 1040, 1568, 2096, 416, 944, 1472 };
		if (!a || TimeOf(a) != t) return false;
		double y = a.pos.y - Y(t);
		bool room = p >= 4;
		return a.pos.x > x1[p] && a.pos.x < x2[p] && (room ? y > 400 && y < 656 : y > 0 && y < 256);
	}
	bool Linked(int a, int b) { return L(a) && L(b) && L(a).getPortalDestination() == L(b); }
	bool Shut(int id) { return L(id) && !L(id).getPortalDestination(); }
	// the gateway into R1, R2, R3 AFTER: its ceiling (0 shut: Doom's wall; 128 open)
	double Gate(int n) { static const double gx[] = { 0, 520, 1048, 1576 }; return CZ(gx[n], 128 + AY); }
	string Gates() { return String.Format("gates AFTER %.0f %.0f %.0f; taken %x", Gate(1), Gate(2), Gate(3), lk.taken); }
	string Old(int id)
	{
		AjarFrame f = F(id);
		AjarDoor d = f ? f.door : null;
		if (!d) return String.Format("%d empty", id);
		return String.Format("%d %s%s %dy onto %d%s", id, d.IsOld() ? "old " : "", d.Label(), d.oldYears, d.args[0], d.oldShut ? " shut" : "");
	}
	bool OldIn(int id, AjarDoor of, int years, int far)
	{
		AjarFrame f = F(id);
		AjarDoor d = f ? f.door : null;
		return d && d.IsOld() && d.oldOf == of && d.oldYears == years && d.args[0] == far && !d.oldShut && Linked(id, far) && Linked(far, id);
	}
	int Tenants(int n, bool away)
	{
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++) if (lk.tenantRegion[i] == n && lk.isAway[i] == away) k++;
		return k;
	}
	string TenantsS() { return String.Format("tenants away R1 %d R2 %d R3 %d X1 %d", Tenants(1, true), Tenants(2, true), Tenants(3, true), Tenants(4, true)); }
	bool Spr(int id, name n) { AjarFrame f = F(id); return f && f.door && f.door.sprite == Actor.GetSpriteIndex(n); }
	string Sprite(int id) { AjarFrame f = F(id); return f && f.door ? String.Format("%d", f.door.sprite) : "-"; }

	// --- the player's controls, as aftertest.zs --------------------------------------------------------------------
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
	// facing frame `id`'s mouth, `back` off its portal line on the room's side
	void Front(Actor mo, int id, double back = 40)
	{
		Line l = L(id);
		AjarFrame f = F(id);
		if (!l || !f) { Info(String.Format("no frame %d", id)); return; }
		Vector2 m = l.v1.p + l.delta / 2;
		Vector2 n = (l.delta.y, -l.delta.x).Unit();
		if ((f.pos.xy - m) dot n < 0) n = -n;     // (the frame thing stands 8 before the portal line, in the recess)
		Pose(mo, m.x + n.x * back, m.y + n.y * back, VectorAngle(-n.x, -n.y));
		Info(String.Format("front of %d: line (%.0f,%.0f)-(%.0f,%.0f), frame at (%.0f,%.0f): %s facing %.0f", id, l.v1.p.x, l.v1.p.y, l.v2.p.x, l.v2.p.y, f.pos.x, f.pos.y, Where(mo), mo.angle));
	}
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	Array<double> wx, wy;
	int wi;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void Go(double x, double y) { wx.Push(x); wy.Push(y); }
	bool Arrived() { return !walking && wi >= wx.Size(); }
	void Through(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(WALKKEY); }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (!walking && wi < wx.Size()) { walkGoal = (wx[wi], wy[wi]); wi++; walking = true; }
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
		h.said = "";
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	Actor Put(class<Actor> kind, double x, double y, double ang, bool still = false)
	{
		let a = Actor.Spawn(kind, (x, y, FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		if (still) a.bAmbush = true;
		return a;
	}
	void Wake(Actor a, Actor mo) { if (a && a.health > 0) { a.target = mo; a.SetState(a.SeeState); } }
	// a door taken down or hung by script, the player wherever he is (the views, the set-ups)
	void UseBy(Actor mo, int id) { h.said = ""; h.UseFrame(F(id), mo); }

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsOld()) continue;
				if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 3) green = d;
			}
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			stepTic = 1;
		}
		if (mode == 1) Start(mo);
		else if (mode == 2) Walk(mo);
		else if (mode == 3) Refusals(mo);
		else if (mode == 4) Again(mo);
		else if (mode == 5) Monsters(mo);
		else if (mode == 6) Views(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing() || !tic || finished) return;
		if (mode == 2) Check("levelLeft", e.NextMap ~== "ROUND" && step == 21, String.Format("next %s, step %d, at tic %d", e.NextMap, step, tic));
		else Check("levelEndedEarly", false, String.Format("at tic %d, step %d", tic, step));
		Done();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // ROUND's next is ROUND: the test is not to start again
	}

	// --- 1: the start ---------------------------------------------------------------------------------------------
	void Start(Actor mo)
	{
		if (step != 0 || T() != 1) return;
		let w = th.when;
		Check("fourTimes", w.Has(AjarThen.T_NOW) && w.Has(AjarThen.T_THEN) && w.Has(AjarThen.T_BEFORE) && w.Has(AjarThen.T_AFTER) && w.AfterOpen() && w.OldDoors(),
			String.Format("args %d %d %d %d %d", w.args[0], w.args[1], w.args[2], w.args[3], w.args[4]));
		Check("timeBySpot", w.TimeOf((100, 100)) == AjarThen.T_NOW && w.TimeOf((100, 100 + OFF)) == AjarThen.T_THEN && w.TimeOf((100, 100 + 2 * OFF)) == AjarThen.T_BEFORE
			&& w.TimeOf((100, 100 + AY)) == AjarThen.T_AFTER, String.Format("%s %s %s %s", TN(w.TimeOf((100, 100))), TN(w.TimeOf((100, 100 + OFF))), TN(w.TimeOf((100, 100 + 2 * OFF))), TN(w.TimeOf((100, 100 + AY)))));
		Check("playerAfterInR0", InPlace(mo, 0, AjarThen.T_AFTER), Where(mo));
		Check("doorsAtStart", red && blue && green && red.frame == F(101) && blue.frame == F(122) && green.frame == F(143) && Linked(101, 201) && Linked(122, 222) && Linked(143, 243),
			String.Format("RED %d BLUE %d GREEN %d", red && red.frame ? red.frame.args[0] : 0, blue && blue.frame ? blue.frame.args[0] : 0, green && green.frame ? green.frame.args[0] : 0));
		// the old selves: RED hung NOW, AFTER only; BLUE hung THEN, NOW and AFTER; GREEN hung BEFORE, THEN, NOW, AFTER
		Check("oldSelvesOpen", OldIn(161, red, 40, 261) && OldIn(102, blue, 40, 202) && OldIn(162, blue, 80, 262) && OldIn(123, green, 10, 223) && OldIn(103, green, 50, 203)
			&& OldIn(163, green, 90, 263), String.Format("%s; %s; %s; %s; %s; %s", Old(161), Old(102), Old(162), Old(123), Old(103), Old(163)));
		Check("noOtherOldSelves", !F(121).door && !F(141).door && !F(142).door && !F(104).door && !F(164).door && !F(165).door && !F(166).door,
			String.Format("%s; %s; %s", Old(121), Old(141), Old(142)));
		Check("oldLeavesByAge", Spr(161, 'AJQ1') && Spr(162, 'AJE2') && Spr(163, 'AJE3') && Spr(123, 'AJO3') && Spr(102, 'AJQ2') && Spr(103, 'AJQ3'),
			String.Format("161 %s, 162 %s, 163 %s, 123 %s (AJQ1 %d, AJE2 %d, AJE3 %d, AJO3 %d)", Sprite(161), Sprite(162), Sprite(163), Sprite(123),
			Actor.GetSpriteIndex('AJQ1'), Actor.GetSpriteIndex('AJE2'), Actor.GetSpriteIndex('AJE3'), Actor.GetSpriteIndex('AJO3')));
		// the bus's line
		Check("busLinked", Linked(151, 251) && Linked(251, 151) && Linked(152, 252) && Linked(252, 152) && Linked(153, 253) && Linked(253, 153));
		Check("busSqueezes", L(500) != null);
		Info(String.Format("LinkedAt NOW-THEN %d, THEN-BEFORE %d, BEFORE-AFTER %d (AFTER-NOW is never counted)", th.LinkedAt(0), th.LinkedAt(1), th.LinkedAt(2)));
		// the leak AFTER
		int nf = lk.frames.Size(), after = 0;
		for (int i = 0; i < nf; i++) if (w.TimeOf(lk.frames[i].pos.xy) == AjarThen.T_AFTER) after++;
		Check("leakFramesAfter", nf == 6 && after == 6, String.Format("%d frames, %d AFTER", nf, after));
		Check("leakAllTaken", lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && lk.IsTaken(4) && lk.IsTaken(5) && lk.IsTaken(6), String.Format("taken %x sources %x", lk.taken, lk.sources));
		Check("gatewaysShut", Gate(1) < 1 && Gate(2) < 1 && Gate(3) < 1, Gates());
		Check("gatewaysOpenAtOtherTimes", CZ(520, 128) == 128 && CZ(1048, 128 + OFF) == 128 && CZ(1576, 128 + 2 * OFF) == 128);
		Check("tenantsHome", lk.tenants.Size() == 13 && Tenants(1, true) + Tenants(2, true) + Tenants(3, true) + Tenants(4, true) + Tenants(5, true) + Tenants(6, true) == 0, TenantsS());
		Sector s = SectorAt(800, 128 + AY);
		Check("stretchLooksDooms", TexMan.GetName(s.GetTexture(Sector.floor)) ~== "FLOOR4_8", TexMan.GetName(s.GetTexture(Sector.floor)));
		// the rooms' ways out BEFORE, THEN and NOW, not AFTER; the open ground BEFORE only
		bool ways = true;
		for (int t = 0; t < 4; t++)
			ways = ways && level.IsPointInLevel((144, 300 + Y(t), 60)) == (t != AjarThen.T_AFTER) && level.IsPointInLevel((1416, 390 + Y(t), 150)) == (t == AjarThen.T_BEFORE);
		Check("waysOutEarlierOpenGroundBefore", ways && FloorAt((144, 300)) == 48 && FloorAt((1416, 390 + 2 * OFF)) == 144);
		Done();
		Next();
	}

	// --- 2: the walk ----------------------------------------------------------------------------------------------
	// the bus: through squeeze and doorway at x, from time t to time u (the other end's squeeze, back into R0)
	void Bus(Actor mo, double x, int t, int u, string what)
	{
		if (T() == 0) { Go(x, 40 + Y(t)); return; }
		if (T() > 0 && Arrived() && !fwd) { Through(mo, x, 40 + Y(t), 270); return; }
		Upto(TimeOf(mo) == u && mo.pos.y - Y(u) > 40, 400, what, Where(mo));
	}
	void Walk(Actor mo)
	{
		switch (step)
		{
		case 0: Bus(mo, 96, AjarThen.T_AFTER, AjarThen.T_NOW, "busAfterToNow"); break;
		case 1:     // 1. RED down, NOW, in a
			if (T() == 0) Go(432, 200);
			else if (Arrived() && T() < 1000) { Front(mo, 101); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("redTaken", h.carried == red && !red.frame && !F(161).door && Shut(161), h.said);
				Check("redTakenFreesR1", !lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && Gate(1) > 127 && Gate(2) < 1 && Tenants(1, true) == 3, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 2:     // to R1, through BLUE's old self (forty years) into X2
			if (T() == 0) { Go(520, 128); Go(944, 216); }
			else if (Arrived() && !fwd) { Front(mo, 102, 30); Keys(WALKKEY); }
			if (T() > 0) Upto(InPlace(mo, 5, AjarThen.T_NOW) && mo.pos.y < 630, 500, "throughBlueOldSelfNowIntoX2", Where(mo));
			break;
		case 3:     // down into X1, before h1
			if (T() == 0) { Go(640, 592); Go(300, 592); Go(256, 440); }
			else Upto(Arrived() && InPlace(mo, 4, AjarThen.T_NOW), 500, "dropIntoX1", Where(mo));
			break;
		case 4:     // 2. RED into h1, NOW
			if (T() == 0) { Front(mo, 104); PressUse(mo); }
			else
			{
				Check("redHome", red.frame == F(104) && !h.carried && Linked(104, 201) && OldIn(164, red, 40, 261), h.said .. "; " .. Old(164));
				Check("redHomeR1StaysFree", !lk.IsTaken(1) && Gate(1) > 127, Gates());
				Next();
			}
			break;
		case 5:     // out of X1 to the street, and the bus to THEN
			if (T() == 0) { Go(144, 440); Go(144, 200); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_NOW), 500, "outOfX1", Where(mo));
			break;
		case 6: Bus(mo, 224, AjarThen.T_NOW, AjarThen.T_THEN, "busNowToThen"); break;
		case 7:     // 3. BLUE down, THEN, in b
			if (T() == 0) { Go(520, 128 + OFF); Go(944, 200 + OFF); }
			else if (Arrived() && T() < 1000) { Front(mo, 122); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("blueTaken", h.carried == blue && !blue.frame && !F(102).door && !F(162).door && Shut(162) && Shut(102), h.said);
				Check("blueTakenFreesR2", !lk.IsTaken(1) && !lk.IsTaken(2) && lk.IsTaken(3) && Gate(2) > 127 && Gate(3) < 1 && Tenants(2, true) == 2, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 8:     // to R2, through GREEN's old self (ten years) into X3
			if (T() == 0) { Go(1048, 128 + OFF); Go(1520, 216 + OFF); }
			else if (Arrived() && !fwd) { Front(mo, 123, 30); Keys(WALKKEY); }
			if (T() > 0) Upto(InPlace(mo, 6, AjarThen.T_THEN) && mo.pos.y - OFF < 630, 500, "throughGreenOldSelfThenIntoX3", Where(mo));
			break;
		case 9:     // down into X2, before h2
			if (T() == 0) { Go(1168, 592 + OFF); Go(800, 592 + OFF); Go(784, 440 + OFF); }
			else Upto(Arrived() && InPlace(mo, 5, AjarThen.T_THEN), 500, "dropIntoX2", Where(mo));
			break;
		case 10:    // 4. BLUE into h2, THEN
			if (T() == 0) { Front(mo, 125); PressUse(mo); }
			else
			{
				Check("blueHome", blue.frame == F(125) && !h.carried && Linked(125, 222) && OldIn(105, blue, 40, 202) && OldIn(165, blue, 80, 262), h.said .. "; " .. Old(105) .. "; " .. Old(165));
				Next();
			}
			break;
		case 11:    // out of X2 to the street, to R0, the bus to BEFORE
			if (T() == 0) { Go(672, 440 + OFF); Go(672, 200 + OFF); Go(560, 128 + OFF); Go(440, 128 + OFF); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_THEN), 500, "outOfX2", Where(mo));
			break;
		case 12: Bus(mo, 352, AjarThen.T_THEN, AjarThen.T_BEFORE, "busThenToBefore"); break;
		case 13:    // 5. GREEN down, BEFORE, in c
			if (T() == 0) { Go(520, 128 + 2 * OFF); Go(1048, 128 + 2 * OFF); Go(1520, 200 + 2 * OFF); }
			else if (Arrived() && T() < 1000) { Front(mo, 143); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("greenTaken", h.carried == green && !green.frame && !F(123).door && !F(103).door && !F(163).door && Shut(163), h.said);
				Check("greenTakenFreesR3", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3) && Gate(3) > 127 && Tenants(3, true) == 2, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 14:    // up the open ground into X3, before h3
			if (T() == 0) { Go(1416, 232 + 2 * OFF); Go(1416, 440 + 2 * OFF); Go(1312, 440 + 2 * OFF); }
			else Upto(Arrived() && InPlace(mo, 6, AjarThen.T_BEFORE), 500, "upTheOpenGround", Where(mo));
			break;
		case 15:    // 6. GREEN into h3, BEFORE
			if (T() == 0) { Front(mo, 146); PressUse(mo); }
			else
			{
				Check("greenHome", green.frame == F(146) && !h.carried && Linked(146, 243) && OldIn(126, green, 10, 223) && OldIn(106, green, 50, 203) && OldIn(166, green, 90, 263),
					h.said .. "; " .. Old(126) .. "; " .. Old(106) .. "; " .. Old(166));
				Next();
			}
			break;
		case 16:    // down the open ground, back to R0
			if (T() == 0) { Go(1416, 440 + 2 * OFF); Go(1416, 220 + 2 * OFF); Go(1048, 128 + 2 * OFF); Go(520, 128 + 2 * OFF); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_BEFORE), 600, "downTheOpenGround", Where(mo));
			break;
		case 17: Bus(mo, 352, AjarThen.T_BEFORE, AjarThen.T_THEN, "busBeforeToThen"); break;
		case 18: Bus(mo, 224, AjarThen.T_THEN, AjarThen.T_NOW, "busThenToNow"); break;
		case 19: Bus(mo, 96, AjarThen.T_NOW, AjarThen.T_AFTER, "busNowToAfter"); break;
		case 20:    // AFTER: the street free, to R3 and the squeeze
			if (T() == 0)
			{
				Check("streetFreeAfter", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3) && Gate(1) > 127 && Gate(2) > 127 && Gate(3) > 127, Gates());
				Go(520, 128 + AY); Go(1048, 128 + AY); Go(1576, 128 + AY); Go(2060, 128 + AY);
			}
			else Upto(Arrived() && InPlace(mo, 3, AjarThen.T_AFTER), 800, "alongTheStreetAfter", Where(mo));
			break;
		case 21:    // the goal: through the squeeze, across the end room's line (WorldUnloaded)
			if (T() == 0) Through(mo, 2060, 128 + AY, 0);
			else if (T() == 300) Check("goalReached", false, Where(mo));
			break;
		}
	}

	// --- 3: refusals ----------------------------------------------------------------------------------------------
	void Refusals(Actor mo)
	{
		switch (step)
		{
		case 0:     // an old self AFTER standing open: rusted, with its years once in a while
			if (T() == 0) { h.oldSaidAt = 0; Front(mo, 162); PressUse(mo); }
			else if (T() == 1)
			{
				Check("rustedEightyYears", h.said == "Rusted to its frame. Eighty years." && F(162).door && F(162).door.IsOld(), h.said);
				PressUse(mo);
			}
			else if (T() == 2)
			{
				Check("rustedQuietBetween", h.said == "Rusted to its frame." && F(162).door, h.said);
				h.oldSaidAt = 0; Front(mo, 161); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("rustedFortyYears", h.said == "Rusted to its frame. Forty years.", h.said);
				h.oldSaidAt = 0; Front(mo, 163); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("rustedNinetyYears", h.said == "Rusted to its frame. Ninety years.", h.said);
				h.oldSaidAt = 0; Front(mo, 102); PressUse(mo);
			}
			else if (T() == 5)
			{
				Check("rustedNowAsEver", h.said == "Rusted to its frame." && F(102).door.IsOld(), h.said);
				h.oldSaidAt = 0; Front(mo, 123); PressUse(mo);
			}
			else if (T() == 6)
			{
				Check("rustedThenAsEver", h.said == "Rusted to its frame." && F(123).door.IsOld(), h.said);
				Next();
			}
			break;
		case 1:     // BLUE in hand (down THEN); a later time's door keeps it out of a THEN and BEFORE
			if (T() == 0) { Front(mo, 122); PressUse(mo); }
			else if (T() == 1) { Check("blueInHand", h.carried == blue, h.said); Front(mo, 121); PressUse(mo); }
			else if (T() == 2)
			{
				Check("laterDoorBlocksThen", h.carried == blue && !F(121).door && h.said.IndexOf("at a later time") >= 0, h.said);
				Front(mo, 141); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("laterDoorBlocksBefore", h.carried == blue && !F(141).door && h.said.IndexOf("at a later time") >= 0, h.said);
				Front(mo, 104); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("h1RefusesBlue", h.carried == blue && !F(104).door && h.said.IndexOf("and no other") >= 0, h.said);
				Through(mo, 224, 40 + OFF, 270);
			}
			else if (T() == 60)
			{
				Check("squeezeStopsBlue", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y - OFF > 0 && h.carried == blue, Where(mo));
				Through(mo, 352, 40 + OFF, 270);
			}
			else if (T() == 120)
			{
				Check("squeezeStopsBlueBus3", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y - OFF > 0 && h.carried == blue, Where(mo));
				Front(mo, 122); PressUse(mo);          // BLUE back
			}
			else if (T() == 121) { Check("blueBack", blue.frame == F(122) && OldIn(162, blue, 80, 262), h.said); Next(); }
			break;
		case 2:     // GREEN in hand (down BEFORE): h1 refuses it; the squeeze stops it
			if (T() == 0) { Front(mo, 143); PressUse(mo); }
			else if (T() == 1) { Check("greenInHand", h.carried == green, h.said); Front(mo, 104); PressUse(mo); }
			else if (T() == 2)
			{
				Check("h1RefusesGreen", h.carried == green && !F(104).door && h.said.IndexOf("and no other") >= 0, h.said);
				Front(mo, 144); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("h1BeforeRefusesGreen", h.carried == green && !F(144).door && h.said.IndexOf("and no other") >= 0, h.said);
				Through(mo, 352, 40 + 2 * OFF, 270);
			}
			else if (T() == 60)
			{
				Check("squeezeStopsGreen", TimeOf(mo) == AjarThen.T_BEFORE && mo.pos.y - 2 * OFF > 0 && h.carried == green, Where(mo));
				Front(mo, 143); PressUse(mo);
			}
			else if (T() == 61) { Check("greenBack", green.frame == F(143) && OldIn(163, green, 90, 263), h.said); Next(); }
			break;
		case 3:     // RED in hand (down NOW): the bus squeeze AFTER stops it too
			if (T() == 0) { Front(mo, 101); PressUse(mo); }
			else if (T() == 1) { Check("redInHand", h.carried == red, h.said); Through(mo, 96, 40, 270); }
			else if (T() == 60)
			{
				Check("squeezeStopsRed", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y > 0 && h.carried == red, Where(mo));
				Front(mo, 101); PressUse(mo);
			}
			else if (T() == 61) { Check("redBack", red.frame == F(101) && OldIn(161, red, 40, 261) && lk.IsTaken(1), h.said); Done(); Next(); }
			break;
		}
	}

	// --- 4: a stretch taken again, and freed; nobody crushed ------------------------------------------------------
	Actor stander;
	int healthWas;
	void Again(Actor mo)
	{
		switch (step)
		{
		case 0:     // RED down (R1 free), BLUE down (R2 free)
			if (T() == 0) { Front(mo, 101); PressUse(mo); }
			else if (T() == 1) { UseBy(mo, 104); Front(mo, 122); PressUse(mo); }     // (RED home in h1 first, by script)
			else if (T() == 2)
			{
				Check("r1r2Free", h.carried == blue && !lk.IsTaken(1) && !lk.IsTaken(2) && Gate(1) > 127 && Gate(2) > 127 && Tenants(1, true) == 3, Gates() .. "; " .. TenantsS());
				// someone standing in R1's gateway AFTER (an imp, still)
				stander = Put("DoomImp", 520, 128 + AY, 0, true);
				stander.Deactivate(null);
				healthWas = stander.health;
				Front(mo, 121); PressUse(mo);       // BLUE into a, THEN: old selves NOW (101) and AFTER (161)
			}
			else if (T() == 3)
			{
				Check("blueIntoAThen", blue.frame == F(121) && OldIn(101, blue, 40, 202) && OldIn(161, blue, 80, 262), h.said .. "; " .. Old(101) .. "; " .. Old(161));
				Check("r1TakenAgain", lk.IsTaken(1) && !lk.IsTaken(2), Gates());
				Sector s = SectorAt(800, 128 + AY);
				Check("r1LooksDoomsAgain", TexMan.GetName(s.GetTexture(Sector.floor)) ~== "FLOOR4_8", TexMan.GetName(s.GetTexture(Sector.floor)));
			}
			else if (T() == 70)
			{
				Check("gateWaitsForTheImp", Gate(1) >= stander.pos.z + stander.height - 0.5 && stander.health == healthWas, String.Format("%s; imp %s health %d", Gates(), Where(stander), stander.health));
				stander.SetOrigin((440, 128 + AY, 0), false);     // it steps out, into R0
			}
			else if (T() == 140)
			{
				Check("gateShutOnceClear", Gate(1) < 1 && stander.health == healthWas, String.Format("%s; imp %s health %d", Gates(), Where(stander), stander.health));
				Check("r1TenantsBack", Tenants(1, true) == 0, TenantsS());
				Front(mo, 121); PressUse(mo);       // BLUE down again: R1 free
			}
			else if (T() == 141)
			{
				Check("r1FreedAgain", h.carried == blue && !lk.IsTaken(1) && Gate(1) > 127 && !F(101).door && !F(161).door && Tenants(1, true) == 3, Gates() .. "; " .. TenantsS());
				Sector s = SectorAt(800, 128 + AY);
				Check("r1StockAgain", !(TexMan.GetName(s.GetTexture(Sector.floor)) ~== "FLOOR4_8"), TexMan.GetName(s.GetTexture(Sector.floor)));
				Check("nobodyCrushed", mo.health > 0 && stander.health == healthWas);
				Done();
				Next();
			}
			break;
		}
	}

	// --- 5: monsters ----------------------------------------------------------------------------------------------
	Actor mover;
	Actor X1Tenant(int k)
	{
		int j = 0;
		for (int i = 0; i < lk.tenants.Size(); i++) if (lk.tenantRegion[i] == 4 && j++ == k) return lk.tenants[i];
		return null;
	}
	void Monsters(Actor mo)
	{
		switch (step)
		{
		case 0:     // an imp of X1 through RED's old self (161 AFTER onto 261) into the square
			if (T() == 0)
			{
				mo.player.cheats &= ~CF_NOTARGET;
				mover = X1Tenant(0);
				mover.SetOrigin((256, 600 + AY, 48), false);
				mover.angle = 90;
				Pose(mo, 432, 60 + AY, 90);
				Wake(mover, mo);
			}
			else
			{
				if (T() % 70 == 0) Info(String.Format("imp %s", Where(mover)));
				Upto(mover && mover.health > 0 && InPlace(mover, 0, AjarThen.T_AFTER), 1400, "x1ImpIntoTheSquare", Where(mover));
			}
			break;
		case 1:     // nobody left in a wall: an X1 tenant across 161 (the line RED's old self opens), a stranger across 261
			if (T() == 0)
			{
				mo.player.cheats |= CF_NOTARGET;
				if (mover) mover.Destroy();
				mover = X1Tenant(1);
				Line l = L(161);
				Vector2 m = l.v1.p + l.delta / 2;
				mover.SetOrigin((m.x, m.y - 4, 0), false);     // its middle on R0's side, across the line
				mover.target = null;
				mover.bAmbush = true;
				mover.Deactivate(null);
				l = L(261);
				m = l.v1.p + l.delta / 2;
				stander = Put("DoomImp", m.x, m.y - 6, 270, true);     // its middle on X1's side
				stander.SetOrigin((m.x, m.y - 6, FloorAt((m.x, m.y - 20))), false);
				stander.Deactivate(null);
				Info(String.Format("tenant %s, stranger %s", Where(mover), Where(stander)));
				Front(mo, 101); PressUse(mo);              // RED down, NOW: 161 and 261 walls again
			}
			else if (T() == 1)
			{
				Line l = L(161);
				Check("tenantSentHomeFromTheLine", h.carried == red && h.sentHomeFromLine == 1 && !Across(mover, L(161)), String.Format("sent %d, set clear %d; tenant %s", h.sentHomeFromLine, h.clearedOfLine, Where(mover)));
				Check("strangerSetClear", h.clearedOfLine >= 1 && !Across(stander, L(261)) && stander.pos.y < L(261).v1.p.y && InPlace(stander, 4, AjarThen.T_AFTER), String.Format("set clear %d; stranger %s", h.clearedOfLine, Where(stander)));
			}
			else if (T() == 70)
			{
				Check("tenantBackHome", mover && InPlace(mover, 4, AjarThen.T_AFTER), Where(mover));
				Done();
				Next();
			}
			break;
		}
	}
	static bool Across(Actor a, Line l)
	{
		if (!a || !l) return false;
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x), rel = a.pos.xy - l.v1.p;
		double along = rel dot dir;
		return along > -a.radius && along < l.delta.Length() + a.radius && abs(rel dot n) < a.radius * (abs(n.x) + abs(n.y));
	}

	// --- 6: views (the cfg's screenshot every 70 tics) ------------------------------------------------------------
	void Views(Actor mo)
	{
		if (T() % 70 != 0) return;
		int v = T() / 70;
		if (v == 0) Pose(mo, 120, 40 + AY, 30);                    // R0 AFTER: a's old self (RED, forty years) and Doom's wall across the gateway
		else if (v == 1) Pose(mo, 432, 190 + AY, 90);              // through RED's old self into X1 AFTER, Doom's
		else if (v == 2) Pose(mo, 880, 120 + AY, 60);              // R1 AFTER: b's old self (BLUE, eighty years)
		else if (v == 3) Pose(mo, 1400, 120 + AY, 50);             // R2 AFTER: c's old self (GREEN, ninety years)
		else if (v == 4) Pose(mo, 690, 430, 50);                    // X2 NOW: the far side (BLUE's old self open onto it), the chain's passage
		else if (v == 5) Pose(mo, 1200, 60 + 2 * OFF, 40);          // BEFORE: the open ground up to X3
		else if (v == 6)                                            // RED home (h1 NOW): R0 AFTER again, the gateway open
		{
			UseBy(mo, 101);
			UseBy(mo, 104);
			Pose(mo, 120, 40 + AY, 30);
		}
		else if (v == 7) Pose(mo, 432, 190 + AY, 90);               // ... a's frame empty
		else if (v == 8) Pose(mo, 256, 470 + AY, 270);              // X1 AFTER: h1's old self (RED, forty years) facing its far side
		else if (v == 9) { Info(String.Format("views: RED %d; %s", red.frame ? red.frame.args[0] : 0, Gates())); Done(); }
	}
}
