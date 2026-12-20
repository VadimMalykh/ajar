// The side lab, step 2's tests (map SIDE2: tools/map_side2.py; the move onside.zs; PLAN.md, "The side lab, step 2").
//   MAP=SIDE2 MODE=n tools/smoke.sh (TIMEOUT 600 for the picture mode)
//   1  way A by the player's own moves: through the open door walking and running, at 30 degrees, eyes 20 up and down
//      (eye, view and speed carried, lands unharmed, not stuck); the way back through the floor's frame (walking onto it,
//      and eyes down); the rolled way: into the plain copy through its lying opening, and back; the stretched one;
//      the bath way in T (53.3 high, its sill 40 up): from T's floor, and held at its sill 56 and 52 tall
//   2  pictures (tools/smoke_SIDE2_2.cfg, a screenshot at 50 + 70 n; the automap ones toggled by the cfg): the tic
//      before and after the move from one eye (pairs for tools/onside_compare.py), the walk's and the run's three frames,
//      T from his standing eye, the rolled copies through their openings, the automaps
//   (1 and 2 turn way A on for themselves, AjarSide.wayATest: in play U is an ordinary room since the lying frame)
//   3  the lying frame (PLAN.md, "The side lab: the lying frame, in and back"): through the usual door nothing turns; into
//      the hole from its south end and its west side, walking, running, at 30 degrees, eyes level, 20 up, 20 and 90
//      down (eye, view and speed carried by P out of the standing frame in T's wall; lands unharmed, not stuck); the
//      rim; runs across and along it (facts); the way back (PLAN.md, "The side lab: the way back by the same frame"):
//      into the standing frame walking and running, eyes level, 20 up, 20 down, at a slant of 20: P's inverse that tic
//      exact, then the span (S6) sets him south of the hole facing the door, his keys held through it; 70 tics later
//      still there, not stuck; turning on the spot; the round trip twice running (north from the rim he drops in
//      again); walking on south he leaves by the door; the niche's stimpack out of reach in U (from the bed's head),
//      not taken by the drops into T, walked to and taken in T, then gone in U; BLUE's way to hall 2 afterwards
//   4  its pictures (tools/smoke_SIDE2_4.cfg): U with the frame in its floor, at the rim, the pairs at the move in and
//      back (tools/onside_compare.py), T just out of the frame four ways, into the standing frame, U after coming up,
//      the span (start, middle, end), from the south rim turned round to the hole, up at the niche in U, the tray in T
// Hall A: the room door x 96..160 at y 288 (its mouth line 150), the room x 0..256, y 304..560; BLUE in the back frame
// 102 (x 16..80); T at x 2048, y 0. Hall R: y -1400..-1272; the rolled copies' openings at x 704..812 (plain) and
// 1024..1153.6 (stretched).

class OnSide2Test : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const RY2 = -1272;
	const RP_MID = 758.0;           // the plain copy's opening's middle (704 + 108 / 2)
	const RS_MID = 1088.8;          // the stretched copy's (1024 + 1.2 * 108 / 2)
	const RP_FLOOR = -96.0;         // the rolled copies' floors (U's east wall), as built
	const RS_FLOOR = -80.0;
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarHandler h;
	AjarSideTurn t;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "SIDE2"; }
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
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string m) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info %s", m); }
	void Done(string what)
	{
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails);
		finished = true;
		s.hold = false;
	}
	string V3(Vector3 v) { return String.Format("(%.2f,%.2f,%.2f)", v.x, v.y, v.z); }
	string Where(Actor a)
	{
		if (!a) return "gone";
		string place = "?";
		if (t.InT(a.pos)) place = "T";
		else if (t.InU(a.pos)) place = "U";
		else if (a.pos.y > 160 && a.pos.y < 288 && a.pos.x > -208 && a.pos.x < 464) place = "hallA";
		else if (a.pos.y > 1000 && a.pos.y < 1320 && a.pos.x > -64 && a.pos.x < 320) place = "hall2";
		else if (a.pos.y > -1400 && a.pos.y < RY2) place = "hallR";
		else if (a.pos.y >= RY2 && a.pos.y < -1000 && a.pos.x > 700 && a.pos.x < 820) place = "RP";
		else if (a.pos.y >= RY2 && a.pos.y < -1000 && a.pos.x > 1020 && a.pos.x < 1160) place = "RS";
		return String.Format("%s (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d", place, a.pos.x, a.pos.y, a.pos.z,
			a.angle, a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health);
	}

	// the room door open, and kept open (as Door_Raise leaves it while he passes; a test does not wait for it)
	void DoorOpen()
	{
		Sector d = level.PointInSector((128, 296));
		double c = d.ceilingplane.ZatPoint((128, 296));
		if (c < 107.9) d.MoveCeiling(200, d.ceilingplane.PointToDist((128, 296), 108), -1, 1, false);
	}

	// --- the player's controls (as onsidetest.zs) ---------------------------------------------------------------------
	int fwd;
	double turnPitch;
	void Keys(int f = 0) { fwd = f; }
	void Drive(PlayerPawn mo)
	{
		let pl = mo.player;
		pl.cmd.forwardmove = fwd;
		pl.cmd.sidemove = 0;
		pl.cmd.buttons = 0;
		if (fwd) mo.HandleMovement();
		if (turnPitch)
		{
			pl.cmd.pitch = int(-turnPitch * 65536 / 360);
			mo.CheckPitch();
			pl.cmd.pitch = 0;
			turnPitch = 0;
		}
	}
	bool holding;
	Vector3 hEye;
	double hA, hP, hR;
	void Hold(PlayerPawn mo, Vector3 eye, double a, double p, double r = 0)
	{
		holding = true;
		hEye = eye; hA = a; hP = p; hR = r;
		s.hold = true;
		Keys();
		Apply(mo);
	}
	void Apply(PlayerPawn mo)
	{
		mo.SetOrigin(hEye - (0, 0, mo.player.viewheight), false);
		mo.vel = (0, 0, 0);
		mo.player.vel = (0, 0);
		mo.angle = hA; mo.pitch = hP; mo.roll = hR;
		mo.player.viewz = hEye.z;
		mo.ClearInterpolation();
	}
	void Free(PlayerPawn mo) { holding = false; s.hold = false; mo.roll = 0; }
	void Put(PlayerPawn mo, Vector3 at, double a, double p = 0)
	{
		Free(mo);
		s.rollLeft = 0;
		if (s.spanLeft > 0)
		{
			s.spanLeft = 0;
			mo.bNoGravity = s.spanGravity;
			mo.player.cheats &= ~CF_TOTALLYFROZEN;
		}
		mo.SetOrigin(at, false);
		mo.angle = a; mo.pitch = p; mo.roll = 0;
		mo.vel = (0, 0, 0);
		mo.player.vel = (0, 0);
		mo.ClearInterpolation();
		mo.A_SetHealth(100);
	}
	// a stand in hall A, `back` from the door's mouth (128, 288) along angle a
	void Approach(PlayerPawn mo, double a, double pitch, double back)
	{
		Vector2 at = (128, 288) - Actor.AngleToVector(a) * back;
		Put(mo, (at.x, at.y, 0), a, pitch);
	}
	double TY(double yt) { return t.user_oy + t.K() * yt; }
	Vector3 TFloor(double x, double yt) { return (t.user_dx + x, TY(yt), 0); }

	// === MODE 1 ======================================================================================================
	int movesWas, backsWas, landTic, caseTic;
	void Fall(PlayerPawn mo, string name, double a, double pitch, int key, double back)
	{
		if (At())
		{
			DoorOpen();
			Approach(mo, a, pitch, back);
			movesWas = s.moves; landTic = 0;
			Keys(key);
			caseTic = tic;
		}
		if (Seg(150))
		{
			DoorOpen();
			if (s.moves == movesWas + 1 && s.moveTic == level.maptime - 1 && tt < 149)
			{
				s.TurnView(t, s.preEye, s.preVel, s.preAngle, s.prePitch, s.preRoll);
				Vector3 want = s.rEye;
				Check(name .. "Moved", t.InT(mo.pos), Where(mo) .. "; before: eye " .. V3(s.preEye) .. String.Format(" a%.1f p%.1f", s.preAngle, s.prePitch));
				Check(name .. "EyeKept", (s.postEye - want).Length() < 0.01, "eye " .. V3(s.postEye) .. ", the turned " .. V3(want));
				Vector3 fu = AjarSide.SFwd(s.preAngle, s.prePitch), uu = AjarSide.SUp(s.preAngle, s.prePitch, s.preRoll);
				Vector3 ft = AjarSide.SFwd(s.postAngle, s.postPitch), ut = AjarSide.SUp(s.postAngle, s.postPitch, s.postRoll);
				double ef = (ft - t.TurnD(fu)).Length(), eu = (ut - t.TurnD(uu)).Length();
				Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("after a%.1f p%.1f r%.1f; forward off by %.4f, up by %.4f", s.postAngle, s.postPitch, s.postRoll, ef, eu));
				Check(name .. "SpeedTurned", (s.postVel - t.TurnV(s.preVel)).Length() < 0.01 && s.postVel.z < -1, "before " .. V3(s.preVel) .. ", after " .. V3(s.postVel));
				Keys();
			}
			if (!landTic && s.moves == movesWas + 1 && t.InT(mo.pos) && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
			{
				landTic = level.maptime;
				Check(name .. "Landed", landTic - s.moveTic < 70, String.Format("%d tics after the move, ", landTic - s.moveTic) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
			}
			if (tt == 149)
			{
				Check(name .. "Fell", s.moves == movesWas + 1 && landTic > 0, String.Format("moves %d (were %d), landed %d; ", s.moves, movesWas, landTic) .. Where(mo));
				Check(name .. "Unrolled", abs(mo.roll) < 0.01, String.Format("roll %.2f", mo.roll));
				// not stuck: a step east moves him
				Info(name .. " landed at " .. Where(mo));
				Keys();
			}
		}
		if (At()) { mo.angle = 0; Keys(WALKKEY); caseTic = tic; landAt = mo.pos; }
		if (Seg(12) && tt == 11)
		{
			Keys();
			Check(name .. "NotStuck", (mo.pos.xy - landAt.xy).Length() > 8, "from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	Vector3 landAt;

	// the way back: from the lid east of the floor's frame, walking west onto the hole (he stops over it)
	void Back(PlayerPawn mo, string name, double pitch)
	{
		if (At())
		{
			Put(mo, TFloor(130, 48), 180, 0);
			backsWas = s.backs;
			Keys(WALKKEY);
			caseTic = tic;
		}
		if (Seg(110))
		{
			if (fwd && mo.pos.x <= t.user_dx + 48)
			{
				Keys();
				mo.vel.xy = (0, 0);
				if (pitch > 80) { mo.angle = 90; mo.pitch = 90; }
			}
			if (s.backs == backsWas + 1 && s.backTic == level.maptime - 1)
			{
				Check(name .. "CameOut", mo.pos.y > 1000 && mo.pos.y < 1100 && mo.pos.x > 16 && mo.pos.x < 80,
					String.Format("%d tics; ", s.backTic - caseTic) .. Where(mo) .. "; in T: eye " .. V3(s.preEye) .. " speed " .. V3(s.preVel));
				if (pitch > 80)
					Check(name .. "UprightAtOnce", abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.5 && abs(Actor.DeltaAngle(mo.angle, 90)) < 0.5, Where(mo));
				Check(name .. "WalksOutAtItsFallingSpeed", abs(mo.vel.y + t.K() * s.preVel.z) < 0.01 && mo.vel.y > 4, "speed " .. V3(mo.vel) .. " from " .. V3(s.preVel));
			}
			if (tt == 109)
			{
				Check(name .. "Back", s.backs == backsWas + 1, Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
				Check(name .. "NotStuck", mo.pos.y > 1040, Where(mo));
				Check(name .. "Upright", abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.5, Where(mo));
			}
		}
	}

	// the rolled way: from hall R walking north into a copy's lying opening, then back south
	void Rolled(PlayerPawn mo, string name, double mid, double floor, bool passes)
	{
		if (At()) { Put(mo, (mid, RY2 - 80, 0), 90); Keys(WALKKEY); }
		if (Seg(80) && tt == 79)
		{
			Keys();
			if (passes)
			{
				Check(name .. "WalksIn", mo.pos.y > RY2 + 24 && abs(mo.pos.z - floor) < 0.5, Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
			}
			else
				Check(name .. "StoppedAtTheOpening", mo.pos.y < RY2 - 15 && mo.pos.y > RY2 - 17, Where(mo) .. String.Format(" (the opening %.1f high: U's 64 wide frame by 1 / %.1f; he is %.0f tall)", 64 / 1.2, 1.2, mo.height));
			Info(name .. " in: " .. Where(mo));
		}
		if (At()) { mo.angle = 270; Keys(WALKKEY); }
		if (Seg(80) && tt == 79)
		{
			Keys();
			if (passes) Info(name .. String.Format(" out (south): %s; ", mo.pos.y < RY2 ? "came out" : "stays in") .. Where(mo));
			if (passes) Check(name .. "CannotClimbOut", mo.pos.y > RY2 && abs(mo.pos.z - floor) < 0.5, "the opening's foot 96 over his feet: " .. Where(mo));
		}
	}

	// the bath way in T, tried in the engine (step 2 had it "by the numbers"): U's way to the bath, 64 wide in the west
	// wall (x 0, y 448..512, 128 high), is in T an opening in T's west wall (x user_dx) whose sill is 40 over T's floor
	// (U's y 512 -> (560 - 512) / 1.2) and which is 64 / 1.2 = 53.3 high. (1) He walks west at it on T's floor. (2) He
	// is held at its sill (no gravity: Doom's player cannot steer in the air) and moved west 4 a tic by the engine's own
	// move (TryMove), 56 tall; (3) the same 52 tall, the control: the opening lets a body through that fits it. (Pushed
	// by a speed instead, the 52 tall one stuck at the wall as well, 2026-12-20: not looked into; TryMove is the rule.)
	int bathStop;
	const BATH_SILL = 40.0;
	const BATH_TOP = 93.333;
	// what the engine has at a point: the sector's floor and ceiling and its solid 3D floors (bottom..top)
	string Column(Vector2 at)
	{
		Sector sc = level.PointInSector(at);
		string r = String.Format("(%.1f,%.1f): sector %d %.2f..%.2f", at.x, at.y, sc.Index(), sc.floorplane.ZatPoint(at), sc.ceilingplane.ZatPoint(at));
		for (int k = 0; k < sc.Get3DFloorCount(); k++)
		{
			F3DFloor ff = sc.Get3DFloor(k);
			if (!(ff.flags & F3DFloor.FF_EXISTS) || !(ff.flags & F3DFloor.FF_SOLID)) continue;
			r = r .. String.Format(", solid %.2f..%.2f", ff.bottom.ZatPoint(at), ff.top.ZatPoint(at));
		}
		return r;
	}
	void BathWay(PlayerPawn mo)
	{
		double wx = t.user_dx;
		double y = TY(64);
		// (the floor frame's hole lies in front of the way, x user_hx1..hx2 over the same y: he stands where his box
		// still touches the floor's 16 between the wall and the hole)
		if (At())
		{
			Info("bath way in T: " .. Column((wx + 8, y)) .. "; " .. Column((wx - 8, y)) .. "; " .. Column((wx - 24, y)));
			Put(mo, (wx + 20, y, 0), 180);
			Keys(WALKKEY);
		}
		if (Seg(40) && tt == 39)
		{
			Keys();
			Check("bathWayFromTheFloor", mo.pos.x > wx + mo.radius - 0.5 && mo.pos.z < 0.5,
				String.Format("the sill %.1f over his feet (a step is 24): ", BATH_SILL) .. Where(mo));
		}
		for (int k = 0; k < 2; k++)
		{
			double hgt = k == 0 ? 56 : 52;
			if (At())
			{
				Put(mo, (wx + 40, y, BATH_SILL + 0.5), 180);
				mo.bNoGravity = true;
				mo.height = hgt;
				bathStop = -1;
			}
			if (Seg(40))
			{
				mo.vel = (0, 0, 0);
				mo.height = hgt;
				bool moved = mo.TryMove((mo.pos.x - 4, y), 0);
				if (!moved && bathStop < 0) bathStop = tt;
				if (tt == 2) Info(String.Format("bath way, %.0f tall (height %.1f), before it: floorz %.2f ceilingz %.2f; ", hgt, mo.height, mo.floorz, mo.ceilingz) .. Where(mo));
				if (tt == 30)
				{
					string bl = "none";
					if (mo.BlockingLine) bl = String.Format("line %d (%.0f,%.0f)-(%.0f,%.0f) flags %x", mo.BlockingLine.Index(), mo.BlockingLine.v1.p.x, mo.BlockingLine.v1.p.y, mo.BlockingLine.v2.p.x, mo.BlockingLine.v2.p.y, mo.BlockingLine.flags);
					string bm = mo.BlockingMobj ? mo.BlockingMobj.GetClassName() .. " " .. V3(mo.BlockingMobj.pos) : "none";
					Info(String.Format("bath way, %.0f tall: TryMove 4 west a tic, first refused at tic %d (-1: never); height %.1f, fits at x %.0f: %d, x %.0f: %d, x %.0f: %d; blocked by %s, %s; ", hgt, bathStop, mo.height, wx + 12, mo.CheckPosition((wx + 12, y)), wx + 4, mo.CheckPosition((wx + 4, y)), wx - 8, mo.CheckPosition((wx - 8, y)), bl, bm) .. Where(mo));
				}
				if (tt == 39)
				{
					mo.vel = (0, 0, 0);
					if (k == 0)
						Check("bathWayStopsHim", mo.pos.x > wx + mo.radius - 0.5, String.Format("56 tall at the sill, moved west 40 tics (the opening %.1f high): ", BATH_TOP - BATH_SILL) .. Where(mo));
					else
						Check("bathWayLetsA52Through", mo.pos.x < wx - mo.radius, String.Format("52 tall, the control: floorz %.2f ceilingz %.2f; ", mo.floorz, mo.ceilingz) .. Where(mo));
					mo.bNoGravity = false;
					mo.height = mo.Default.height;
				}
			}
		}
	}

	void Mode1(PlayerPawn mo)
	{
		Fall(mo, "straightWalk", 90, 0, WALKKEY, 120);
		Fall(mo, "straightRun", 90, 0, RUNKEY, 120);
		Fall(mo, "slant30", 60, 0, WALKKEY, 120);
		Fall(mo, "eyesUp20", 90, -20, WALKKEY, 120);
		Fall(mo, "eyesDown20", 90, 20, WALKKEY, 120);
		if (At()) Check("startOpen", s.FrameOf(t) && s.FrameOf(t).door && t.shown == 1, "the back frame");
		Back(mo, "backLevel", 0);
		Back(mo, "backEyesDown", 90);
		Rolled(mo, "rolledPlain", RP_MID, RP_FLOOR, true);
		Rolled(mo, "rolledStretched", RS_MID, RS_FLOOR, false);
		BathWay(mo);
		if (At()) Done("side2");
	}

	// === MODE 2: pictures ============================================================================================
	int vn;
	void View(PlayerPawn mo, string what, Vector3 eye, double a, double p, double r = 0)
	{
		Info(String.Format("view %d: %s; eye %s a%.2f p%.2f r%.2f", vn, what, V3(eye), a, p, r));
		Hold(mo, eye, a, p, r);
	}
	bool ViewAt(int n) { return tic == 20 + 70 * n; }
	void Pair(string what, int a, int b) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST pair %s %d %d", what, a, b); }
	void TurnPair(PlayerPawn mo, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. " upright", eye, a, p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.TurnView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. " turned", s.rEye, s.rView.x, s.rView.y, s.rView.z);
			Pair(what, n, n + 1);
		}
	}
	double wX[6], wY[6], wZ[6], wA[6], wP[6], wR[6];
	double hX[4], hY[4], hZ[4], hA4[4], hP4[4], hR4[4];
	void Keep(int k, Vector3 e, double a, double p, double r) { wX[k] = e.x; wY[k] = e.y; wZ[k] = e.z; wA[k] = a; wP[k] = p; wR[k] = r; }
	Vector3 WEye(int k) { return (wX[k], wY[k], wZ[k]); }
	void Walked(PlayerPawn mo, int k, int key)
	{
		if (At()) { DoorOpen(); Approach(mo, 90, 0, 120); movesWas = s.moves; Keys(key); }
		if (Seg(100))
		{
			DoorOpen();
			if (s.moves == movesWas + 1 && s.moveTic == level.maptime - 1)
			{
				int o = (level.maptime - 2) % 4;
				Keep(k * 3, (hX[o], hY[o], hZ[o]), hA4[o], hP4[o], hR4[o]);
				Keep(k * 3 + 1, s.preEye, s.preAngle, s.prePitch, s.preRoll);
				Keep(k * 3 + 2, (mo.pos.x, mo.pos.y, mo.player.viewz), mo.angle, mo.pitch, mo.roll);
				Info(String.Format("walk %d: frames k-1 %s, k %s, k+1 %s", k, V3(WEye(k * 3)), V3(WEye(k * 3 + 1)), V3(WEye(k * 3 + 2))));
				Keys();
			}
		}
	}
	const W0 = 4;
	void Mode2(PlayerPawn mo)
	{
		DoorOpen();
		if (tic < 20 + 70 * W0)
		{
			Walked(mo, 0, WALKKEY);
			Walked(mo, 1, RUNKEY);
			return;
		}
		Vector3 cr = (128, 306, 41);
		if (ViewAt(W0)) { vn = W0; View(mo, "hall A: the room through its open door", (128, 200, 41), 90, 0); }
		TurnPair(mo, W0 + 1, "straight", cr, 90, 0);
		TurnPair(mo, W0 + 3, "slant30", (120, 306, 41), 60, 0);
		TurnPair(mo, W0 + 5, "eyesUp20", cr, 90, -20);
		TurnPair(mo, W0 + 7, "eyesDown20", cr, 90, 20);
		TurnPair(mo, W0 + 9, "toward the bath", (112, 306, 41), 125, 5);
		for (int k = 0; k < 2; k++)
		{
			string kind = k ? "run" : "walk";
			for (int f = 0; f < 3; f++)
			{
				int n = W0 + 11 + k * 3 + f;
				if (ViewAt(n))
				{
					vn = n;
					static const string fr[] = { "k-1 (two tics before the move)", "k (the tic before the move)", "k+1 (the tic of the move)" };
					View(mo, kind .. " frame " .. fr[f], WEye(k * 3 + f), wA[k * 3 + f], wP[k * 3 + f], wR[k * 3 + f]);
				}
			}
			if (ViewAt(W0 + 11 + k * 3 + 2))
			{
				Pair(kind .. " ordinary tic (k-1 to k)", W0 + 11 + k * 3, W0 + 12 + k * 3);
				Pair(kind .. " the move's tic (k to k+1)", W0 + 12 + k * 3, W0 + 13 + k * 3);
			}
		}
		// T from his standing eye where he lands (under the ceiling's door, on the lid by the floor's frame)
		int n = W0 + 17;
		Vector3 st = TFloor(128, 41) + (0, 0, 41);
		static const string dir[] = { "east (along the turn's axis: the bath's side behind him)", "north (U's up: toward the ceiling of U)", "west (the bath)", "south (U's floor: the bed, the table and lamp stand out of it)" };
		for (int d = 0; d < 4; d++) if (ViewAt(n + d)) { vn = n + d; View(mo, "T from his standing eye, looking " .. dir[d], st, 90 * d, -10); }
		if (ViewAt(n + 4)) { vn = n + 4; View(mo, "T: up at the door he fell from (the ceiling)", st, 90, -89); }
		if (ViewAt(n + 5)) { vn = n + 5; View(mo, "T: down into the floor's frame (BLUE hung: open, its leaf lying beside it), from beside it", TFloor(140, 48) + (0, 0, 41), 180, 55); }
		if (ViewAt(n + 6)) { vn = n + 6; View(mo, "U: the room from the door, his eye (the upright one of the pair)", (128, 306, 41), 90, 0); }
		// the rolled copies through their lying openings, from hall R
		if (ViewAt(n + 7)) { vn = n + 7; View(mo, "rolled plain (k 1): through its lying opening from hall R", (RP_MID, RY2 - 90, 41), 90, 12); }
		if (ViewAt(n + 8)) { vn = n + 8; View(mo, "rolled stretched (k 1.2): through its lying opening from hall R", (RS_MID, RY2 - 90, 41), 90, 12); }
		if (ViewAt(n + 9)) { vn = n + 9; View(mo, "rolled plain: inside, from its floor", (RP_MID, RY2 + 120, RP_FLOOR + 41), 90, -15); }
		if (ViewAt(n + 10)) { vn = n + 10; View(mo, "rolled stretched: inside, from its floor", (RS_MID, RY2 + 120, RS_FLOOR + 41), 90, -15); }
		// the automaps (the cfg toggles the map for these three)
		if (ViewAt(n + 11)) { vn = n + 11; View(mo, "automap: T (the guest room turned)", st, 90, 0); }
		if (ViewAt(n + 12)) { vn = n + 12; View(mo, "automap: rolled plain", (RP_MID, RY2 + 120, RP_FLOOR + 41), 90, 0); }
		if (ViewAt(n + 13)) { vn = n + 13; View(mo, "automap: rolled stretched", (RS_MID, RY2 + 120, RS_FLOOR + 41), 90, 0); }
		if (ViewAt(n + 14)) { vn = n + 14; View(mo, "automap: U (the room upright)", (128, 420, 41), 90, 0); }
		if (ViewAt(n + 15)) Done("side2Pictures");
	}

	// === MODE 3: the lying frame =====================================================================================
	// T's points: x as in U (T is at user_dx), y and z T's own
	Vector3 TP(double x, double y, double z) { return (t.user_dx + x, y, z); }
	int insWas, fbWas;
	bool seen;
	double maxStep, minZ, maxEyeU;
	Vector3 lastPos;
	string Eye3(Vector3 e, double a, double p, double r) { return V3(e) .. String.Format(" a%.2f p%.2f r%.2f", a, p, r); }
	bool InTFrame(Actor a)
	{
		return a.pos.x > t.user_fx1 + t.user_dx && a.pos.x < t.user_fx2 + t.user_dx && a.pos.y > t.FramePlaneT() && a.pos.y < t.user_oy + 1;
	}
	void DoorWalk(PlayerPawn mo)
	{
		if (At())
		{
			DoorOpen();
			Approach(mo, 90, 0, 120);
			movesWas = s.moves; insWas = s.frameIns;
			Keys(WALKKEY);
			lastPos = mo.pos; maxStep = 0; seen = false;
		}
		if (Seg(70))
		{
			DoorOpen();
			maxStep = max(maxStep, (mo.pos.xy - lastPos.xy).Length());
			lastPos = mo.pos;
			if (!seen && mo.pos.y > 328)
			{
				seen = true;
				Keys();
				Check("doorTurnsNothing", s.moves == movesWas && s.frameIns == insWas && t.InU(mo.pos) && abs(mo.pos.z) < 0.01
					&& abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.01, String.Format("%d tics; ", tt) .. Where(mo));
				Check("doorNoJump", maxStep <= 8.5, String.Format("the most he moved in a tic %.2f (walking: 8.33 at most)", maxStep));
				mo.vel = (0, 0, 0);
			}
			if (tt == 69) Check("doorWalkedIn", seen, Where(mo));
		}
	}
	void FrameIn(PlayerPawn mo, string name, Vector3 start, double a, double pitch, int key, int tap = 0)
	{
		if (At())
		{
			Put(mo, start, a, pitch);
			insWas = s.frameIns; fbWas = s.frameBacks; seen = false; landTic = 0;
			Keys(key);
			caseTic = tic;
		}
		if (Seg(160))
		{
			if (tap && !seen) Keys(tt % tap == 0 && mo.pos.z > -0.5 ? key : 0);
			if (!seen && s.frameIns == insWas + 1)
			{
				seen = true;
				Keys();
				Vector3 want = t.FrameT(s.preEye);
				Info(String.Format("%s: moved %d tics after the start; before (U): eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
					.. " speed " .. V3(s.preVel) .. "; after (T): eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
				Check(name .. "Moved", InTFrame(mo), "in the standing frame's recess in T: " .. Where(mo));
				Check(name .. "EyeKept", (s.postEye - want).Length() < 0.01, "eye " .. V3(s.postEye) .. ", P of it " .. V3(want));
				Vector3 fu = AjarSide.SFwd(s.preAngle, s.prePitch), uu = AjarSide.SUp(s.preAngle, s.prePitch, s.preRoll);
				Vector3 ft = AjarSide.SFwd(s.postAngle, s.postPitch), ut = AjarSide.SUp(s.postAngle, s.postPitch, s.postRoll);
				double ef = (ft - t.BackD(fu)).Length(), eu = (ut - t.BackD(uu)).Length();
				Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("forward off by %.4f, up by %.4f", ef, eu));
				Check(name .. "SpeedTurned", (s.postVel - t.BackV(s.preVel)).Length() < 0.01 && s.postVel.y > 1, "before " .. V3(s.preVel) .. ", after " .. V3(s.postVel));
			}
			if (seen && !landTic && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
			{
				landTic = level.maptime;
				Check(name .. "Landed", landTic - s.frameInTic < 70, String.Format("%d tics after the move, on floorz %.2f: ", landTic - s.frameInTic, mo.floorz) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
			}
			if (tt == 159)
			{
				Keys();
				Check(name .. "Once", s.frameIns == insWas + 1 && s.frameBacks == fbWas && landTic > 0, String.Format("ins %d (were %d), backs %d (were %d), landed %d; ", s.frameIns, insWas, s.frameBacks, fbWas, landTic) .. Where(mo));
				Check(name .. "Unrolled", abs(mo.roll) < 0.01, String.Format("roll %.2f", mo.roll));
				Check(name .. "StimpackLeft", s.shelfT != null, "the niche's stimpack in T, after the drop");
				Info(name .. " landed at " .. Where(mo));
			}
		}
		// not stuck: a short step west, his speed then taken (east lies the niche's tray, west BLUE's hole)
		if (At()) { mo.angle = 180; mo.pitch = 0; Keys(WALKKEY); landAt = mo.pos; }
		if (Seg(8) && tt == 7)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check(name .. "NotStuck", (mo.pos.xy - landAt.xy).Length() > 8, "from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void Rim(PlayerPawn mo)
	{
		if (At()) { Put(mo, (136, t.user_fy1 - 8, 0), 90, 30); insWas = s.frameIns; landAt = mo.pos; }
		if (Seg(35) && tt == 34)
			Check("rimHolds", s.frameIns == insWas && abs(mo.pos.z) < 0.01 && (mo.pos - landAt).Length() < 0.01,
				"standing 8 short of the hole's south end (his box over it by 8): " .. Where(mo));
	}
	void Across(PlayerPawn mo, string name, Vector3 start, double a, int tics, int key = RUNKEY)
	{
		if (At()) { Put(mo, start, a); insWas = s.frameIns; minZ = 0; Keys(key); }
		if (Seg(tics))
		{
			minZ = min(minZ, mo.pos.z);
			if (s.frameIns != insWas) Keys();
			if (tt == tics - 1)
			{
				Keys();
				Info(String.Format("%s (a fact): %s; lowest feet %.2f; ", name, s.frameIns != insWas ? "dropped into the frame and was moved into T" :
					minZ < -0.01 ? "dipped but was carried over" : "carried over without dropping", minZ) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
				// (a fact: a run that drops in at a slant keeps its sideways speed in T and may carry him onto the
				// niche's tray; the stimpack is put back for the checks after)
				Info(String.Format("%s: the niche's stimpack %s; ", name, s.shelfT ? "left" : "taken") .. Where(mo));
				if (!s.shelfT) s.PlaceShelf(t);
			}
		}
	}
	// the way back (S6): from T's floor (x as in U, 60 out from the wall) into the standing frame at angle a, eyes p, the
	// key held through the span; P's inverse exact on its tic; the span's end south of the hole, facing the door; then
	// 70 tics standing there, and a step west (not stuck, not dropped)
	double RIM_Y() { return t.user_fy1 - AjarSide.SPAN_RIM; }
	bool spanSeen, spanEnded, spanXY;
	int spansWas, insAt;
	string spanSaid;
	// the checks of the move's tic and the span's; true on the tic after the span's end
	bool WatchBack(PlayerPawn mo, string name)
	{
		if (!seen && s.frameBacks == fbWas + 1)
		{
			seen = true;
			Vector3 want = t.FrameU(s.preEye);
			Info(String.Format("%s: back %d tics after the start; before (T): eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
				.. " speed " .. V3(s.preVel) .. "; after (U): eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
			Check(name .. "Once", s.frameBackTic == level.maptime - 1 && s.spans == spansWas + 1, String.Format("the move %d tics ago, spans %d (were %d)", level.maptime - s.frameBackTic, s.spans, spansWas));
			Check(name .. "InTheHole", t.InFrameU(mo.pos.xy), Where(mo));
			Check(name .. "EyeKept", (s.postEye - want).Length() < 0.01, "eye " .. V3(s.postEye) .. ", P's inverse of it " .. V3(want));
			Vector3 fu = AjarSide.SFwd(s.preAngle, s.prePitch), uu = AjarSide.SUp(s.preAngle, s.prePitch, s.preRoll);
			Vector3 ft = AjarSide.SFwd(s.postAngle, s.postPitch), ut = AjarSide.SUp(s.postAngle, s.postPitch, s.postRoll);
			double ef = (ft - t.TurnD(fu)).Length(), eu = (ut - t.TurnD(uu)).Length();
			Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("forward off by %.4f, up by %.4f", ef, eu));
			Check(name .. "SpeedTurned", (s.postVel - t.TurnV(s.preVel)).Length() < 0.01 && s.postVel.z > 0, "before " .. V3(s.preVel) .. ", after " .. V3(s.postVel));
			spanXY = true; spanSaid = "";
			insAt = s.frameIns;
			return false;
		}
		if (seen && !spanEnded)
		{
			// (this handler runs before AjarSide's in a tic: he is where the span put him last tic (spanPos), moved by the
			// engine's tic, in which the test's keys were held)
			if (s.spanLeft < AjarSide.SPAN_TICS && (s.spanLeft > 0 || s.spanEndTic == level.maptime - 1)
				&& (mo.pos.xy - s.spanPos.xy).Length() > 0.01 && spanXY)
			{
				spanXY = false;
				spanSaid = String.Format("at span tic %d: ", AjarSide.SPAN_TICS - s.spanLeft) .. V3(mo.pos) .. " where it set " .. V3(s.spanPos);
			}
			if (s.spanLeft == 0 && s.spanEndTic == level.maptime - 1)
			{
				spanEnded = true;
				Keys();
				double wx = clamp(s.preEye.x - t.user_dx, t.user_fx1 + 16, t.user_fx2 - 16);
				Check(name .. "KeysDidNotMoveHim", spanXY, spanSaid);
				Check(name .. "NoMoveInDuringSpan", s.frameIns == insAt, String.Format("ins %d (were %d)", s.frameIns, insAt));
				Check(name .. "AtTheSouthRim", abs(mo.pos.x - wx) < 0.01 && abs(mo.pos.y - RIM_Y()) < 0.01 && abs(mo.pos.z) < 0.01 && t.InU(mo.pos),
					String.Format("%d tics after the move; want (%.2f,%.2f,0): ", level.maptime - s.frameBackTic, wx, RIM_Y()) .. Where(mo));
				Check(name .. "FacingTheDoor", abs(Actor.DeltaAngle(mo.angle, AjarSide.SPAN_FACE)) < 0.01 && abs(mo.pitch) < 0.01 && abs(mo.roll) < 0.01
					&& abs(mo.player.viewz - mo.ViewHeight) < 0.01, String.Format("viewz %.2f; ", mo.player.viewz) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
				Check(name .. "Unfrozen", !(mo.player.cheats & CF_TOTALLYFROZEN) && mo.bNoGravity == mo.Default.bNoGravity, String.Format("cheats %x", mo.player.cheats));
				return true;
			}
		}
		return false;
	}
	void StartBack(PlayerPawn mo)
	{
		fbWas = s.frameBacks; insWas = s.frameIns; spansWas = s.spans; seen = false; spanEnded = false;
		caseTic = tic;
	}
	// 70 tics standing (keys off), then (turn > 0) turning on the spot that many degrees a tic for 72 tics, then a step
	// west: not stuck, not dropped
	void Stand(PlayerPawn mo, string name, double turn = 0)
	{
		if (At()) { landAt = mo.pos; Keys(); insWas = s.frameIns; fbWas = s.frameBacks; }
		if (Seg(70) && tt == 69)
			Check(name .. "StillThere", (mo.pos - landAt).Length() < 0.01 && s.frameIns == insWas && s.frameBacks == fbWas && mo.health == 100,
				"70 tics later: " .. Where(mo));
		if (turn > 0)
		{
			if (Seg(72))
			{
				mo.angle += turn;
				if (tt == 71)
					Check(name .. "TurnedOnTheSpot", (mo.pos - landAt).Length() < 0.01 && s.frameIns == insWas,
						String.Format("turned %.0f: ", 72 * turn) .. Where(mo));
			}
		}
		if (At()) { mo.angle = 180; mo.pitch = 0; Keys(WALKKEY); }
		if (Seg(20) && tt == 19)
		{
			Keys();
			Check(name .. "NotStuck", (mo.pos - landAt).Length() > 8 && abs(mo.pos.z) < 0.01 && s.frameIns == insWas,
				"walked west from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void BackSpan(PlayerPawn mo, string name, double x, double a, int key, double pitch = 0, double turn = 0)
	{
		if (At())
		{
			Put(mo, TP(x, 60, 0), a, pitch);
			StartBack(mo);
			Keys(key);
		}
		if (Seg(150))
		{
			WatchBack(mo, name);
			if (tt == 149) Check(name .. "Done", spanEnded, Where(mo));
		}
		Stand(mo, name, turn);
	}
	// from the south rim, turned round and walking north: he drops into the hole and is moved into T (by the move in,
	// once); then turned to the standing frame and walked into it: back at the rim
	void RoundTrip(PlayerPawn mo, string name)
	{
		if (At())
		{
			mo.angle = 90; mo.pitch = 0;
			insWas = s.frameIns; fbWas = s.frameBacks; seen = false; landTic = 0;
			Keys(WALKKEY);
			caseTic = tic;
		}
		if (Seg(120))
		{
			if (!seen && s.frameIns == insWas + 1)
			{
				seen = true;
				Keys();
				Check(name .. "DroppedIn", InTFrame(mo) && s.frameBacks == fbWas, String.Format("%d tics after leaving the rim: ", tic - caseTic) .. Where(mo));
			}
			if (seen && !landTic && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0) landTic = level.maptime;
			if (tt == 119)
				Check(name .. "InT", seen && landTic > 0 && t.InT(mo.pos) && mo.health == 100 && s.frameIns == insWas + 1, Where(mo));
		}
		if (At())
		{
			// turned to the frame (T's south wall), its x kept
			mo.angle = 270; mo.pitch = 0;
			StartBack(mo);
			Keys(WALKKEY);
		}
		if (Seg(150))
		{
			WatchBack(mo, name .. "Back");
			if (tt == 149) Check(name .. "BackDone", spanEnded, Where(mo));
		}
	}
	// from the rim where the span left him, walking on south (steered to the door's middle) out into hall A
	Vector2 wayPt[5];
	int wpAt;
	double lowest;
	void WalkOut(PlayerPawn mo)
	{
		if (At())
		{
			wayPt[0] = (128, 320); wayPt[1] = (128, 230); wpAt = 0;
			insWas = s.frameIns; lowest = 0;
			Keys(WALKKEY);
		}
		if (Seg(220))
		{
			DoorOpen();
			lowest = min(lowest, mo.pos.z);
			if (wpAt < 2)
			{
				Vector2 d = wayPt[wpAt] - mo.pos.xy;
				if (d.Length() < 10) { wpAt++; if (wpAt < 2) d = wayPt[wpAt] - mo.pos.xy; }
				if (wpAt < 2) mo.angle = VectorAngle(d.x, d.y);
				else { Keys(); mo.vel.xy = (0, 0); }
			}
			if (tt == 219)
			{
				Keys();
				Check("walkOutByTheDoor", wpAt == 2 && mo.pos.y < 288 && mo.pos.y > 160 && s.frameIns == insWas && lowest > -0.01 && mo.health == 100,
					String.Format("waypoints %d of 2, lowest feet %.2f: ", wpAt, lowest) .. Where(mo));
			}
		}
	}
	// the niche's stimpack: out of reach in U (under it on the bed's head, the highest he stands there, 70 tics, health
	// 50); in T, left by the drops (FrameIn), walked to and taken (health 50); then gone in U
	void ShelfU(PlayerPawn mo)
	{
		if (At())
		{
			s.PlaceShelf(t);
			Put(mo, (t.user_shelfx, 530, 24), 90);         // on the bed's pillow (y 512..536, 24 high)
			mo.FindFloorCeiling();                          // (SetOrigin takes the floor under his middle only)
			mo.A_SetHealth(50);
		}
		if (Seg(70) && tt == 69)
		{
			Check("shelfOutOfReachInU", s.shelfU && s.shelfT && mo.health == 50 && abs(mo.pos.z - 24) < 0.01,
				String.Format("the stimpack at %s, he under it: ", s.shelfU ? V3(s.shelfU.pos) : "gone") .. Where(mo));
			// the lamp's top (44, x 174..186, y 518..530): the highest he stands near it, at its corner toward the niche
			Put(mo, (201.5, 544, 44), 90);
			mo.FindFloorCeiling();
			mo.A_SetHealth(50);
		}
		if (Seg(70) && tt == 69)
		{
			Check("shelfOutOfReachFromTheLamp", s.shelfU && s.shelfT && mo.health == 50 && abs(mo.pos.z - 44) < 0.01,
				String.Format("the stimpack at %s: ", s.shelfU ? V3(s.shelfU.pos) : "gone") .. Where(mo));
			mo.A_SetHealth(100);
		}
	}
	void ShelfT(PlayerPawn mo)
	{
		if (At())
		{
			Check("shelfLeftByTheDrops", s.shelfT && s.shelfU, String.Format("ins %d, backs %d", s.frameIns, s.frameBacks));
			if (!s.shelfT) s.PlaceShelf(t);
			Info("the stimpack in U " .. V3(s.shelfU.pos) .. ", in T " .. V3(s.shelfT.pos));
			// (T is 134.4 deep, U's 112 high: the stimpack lies 28 from T's north wall; walked over from the west)
			Put(mo, (s.shelfT.pos.x - 70, s.shelfT.pos.y, 0), 0);
			mo.A_SetHealth(50);
			Keys(WALKKEY);
		}
		if (Seg(14) && tt == 13)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check("shelfTakenInT", !s.shelfT && mo.health > 50, Where(mo));
		}
		if (At()) Check("shelfThenGoneInU", !s.shelfU, s.shelfU ? "still there " .. V3(s.shelfU.pos) : "gone");
		if (At()) mo.A_SetHealth(100);
	}
	void Mode3(PlayerPawn mo)
	{
		ShelfU(mo);
		DoorWalk(mo);
		double ys = t.user_fy1;
		FrameIn(mo, "southWalk", (136, ys - 40, 0), 90, 0, WALKKEY);
		FrameIn(mo, "southRun", (136, ys - 60, 0), 90, 0, RUNKEY);
		FrameIn(mo, "southEyesUp20", (136, ys - 40, 0), 90, -20, WALKKEY);
		FrameIn(mo, "southEyesDown20", (136, ys - 40, 0), 90, 20, WALKKEY);
		FrameIn(mo, "southEyesDown90", (136, ys - 40, 0), 90, 90, WALKKEY);
		FrameIn(mo, "slant30", (70, 333, 0), 60, 0, WALKKEY);
		// from the west side: walked or run straight across he is carried over (the facts below); stepped in (the key
		// a tic in 6, as a player edges in) he drops
		FrameIn(mo, "westStepIn", (98, 470, 0), 0, 0, WALKKEY, 6);
		FrameIn(mo, "westStepInEyesDown20", (98, 470, 0), 0, 20, WALKKEY, 6);
		FrameIn(mo, "westStepInEyesUp20", (98, 470, 0), 0, -20, WALKKEY, 6);
		Rim(mo);
		Across(mo, "walkAcrossThe64", (60, 470, 0), 0, 40, WALKKEY);
		Across(mo, "runAcrossThe64", (60, 470, 0), 0, 25);
		Across(mo, "runAt30", (60, 333, 0), 60, 30);
		Across(mo, "runAlongThe153", (136, ys - 60, 0), 90, 40);
		BackSpan(mo, "backWalk", 136, 270, WALKKEY);
		BackSpan(mo, "backRun", 136, 270, RUNKEY);
		BackSpan(mo, "backWalkEyesUp20", 136, 270, WALKKEY, -20);
		BackSpan(mo, "backWalkEyesDown20", 136, 270, WALKKEY, 20);
		BackSpan(mo, "backRunEyesUp20", 136, 270, RUNKEY, -20);
		BackSpan(mo, "backRunEyesDown20", 136, 270, RUNKEY, 20);
		BackSpan(mo, "backWalkSlant20", 150, 250, WALKKEY, 0, 5);
		BackSpan(mo, "backRunSlant20", 150, 250, RUNKEY, 0, 5);
		if (At()) Put(mo, (136, RIM_Y(), 0), 270);
		RoundTrip(mo, "roundTrip1");
		RoundTrip(mo, "roundTrip2");
		WalkOut(mo);
		ShelfT(mo);
		Back(mo, "afterBlueWay", 90);
		if (At()) Done("side2Frame");
	}

	// === MODE 4: the lying frame's pictures ==========================================================================
	void FramePair(PlayerPawn mo, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (U, in the hole just over the move's plane)", eye, a, p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.FrameView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. ": the tic of the move (T, out of the standing frame)", s.rEye, s.rView.x, s.rView.y, s.rView.z);
			Pair("in: " .. what, n, n + 1);
		}
	}
	void BackPair(PlayerPawn mo, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (T, in the standing frame just short of its plane)", eye, a, p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.FrameBackView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. ": the tic of the move (U, in the hole)", s.rEye, s.rView.x, s.rView.y, s.rView.z);
			Pair("back: " .. what, n, n + 1);
		}
	}
	void Mode4(PlayerPawn mo)
	{
		double zm = t.user_fzm + 0.01;
		DoorOpen();     // the room's door open, as the copies have it
		if (ViewAt(0)) { vn = 0; View(mo, "U from the usual door: the frame lying in its floor", (128, 306, 41), 90, 12); }
		if (ViewAt(1)) { vn = 1; View(mo, "U: at the rim, its south end, looking down into it", (136, t.user_fy1 - 18, 41), 90, 60); }
		if (ViewAt(2)) { vn = 2; View(mo, "U: at the rim, its west side, looking down into it", (84, 470, 41), 0, 55); }
		if (ViewAt(3)) { vn = 3; View(mo, "U: from the south-east, the bed beside it", (200, 360, 41), 135, 40); }
		FramePair(mo, 4, "eyes down, facing north", (136, 470, zm), 90, 90);
		FramePair(mo, 6, "eyes level, facing north", (136, 470, zm), 90, 0);
		FramePair(mo, 8, "from the west side, eyes down 60", (136, 467, zm), 0, 60);
		FramePair(mo, 10, "facing north, eyes down 45, near the south end", (136, 430, zm), 90, 45);
		Vector3 st = TP(136, 40, 41);
		static const string dir[] = { "east", "out into the room (T's +y)", "west", "at the wall, the frame" };
		for (int d = 0; d < 4; d++) if (ViewAt(12 + d)) { vn = 12 + d; View(mo, "T just out of the frame, looking " .. dir[d], st, 90 * d, -5); }
		if (ViewAt(16)) { vn = 16; View(mo, "T: turned round, looking into the standing frame", TP(136, 110, 70), 270, 8); }
		BackPair(mo, 17, "walking into the standing frame, eyes level", TP(136, t.FramePlaneT() + 0.01, 70), 270, 0);
		BackPair(mo, 19, "into the standing frame, eyes down 30", TP(130, t.FramePlaneT() + 0.01, 90), 270, 30);
		if (ViewAt(21)) { vn = 21; View(mo, "U after coming up: from the hole at his height, looking north", (136, 470, 8), 90, 0); }
		if (ViewAt(22)) { vn = 22; View(mo, "U: the pit straight down from over the hole", (136, 455, 41), 90, 89); }
		// the span (S6) after the move back walking in eyes level (BackPair 17): its first tic, its middle, its end
		static const string spanSay[] = { "first tic", "middle", "end: standing south of the hole, facing the door" };
		for (int k = 0; k < 3; k++) if (ViewAt(23 + k))
		{
			vn = 23 + k;
			int at = k == 0 ? 1 : k == 1 ? AjarSide.SPAN_TICS / 2 : AjarSide.SPAN_TICS;
			s.FrameBackView(t, TP(136, t.FramePlaneT() - 0.01, 64.33), (0, 0, 0), 270, 0, 0);
			s.SpanSetup(t, s.rEye, s.rView.x, s.rView.y, s.rView.z, mo.ViewHeight);
			Vector3 e, v;
			[e, v] = s.SpanPose(at);
			View(mo, String.Format("the span back, tic %d of %d (%s)", at, AjarSide.SPAN_TICS, spanSay[k]), e, v.x, v.y, v.z);
		}
		if (ViewAt(26)) { vn = 26; View(mo, "U: at the south rim, turned round to the hole (the back wall beyond)", (136, RIM_Y(), 41), 90, 15); }
		if (ViewAt(27)) { vn = 27; View(mo, "U: up at the niche over the bed's head and its stimpack", (176, 440, 41), 66, -22); }
		if (ViewAt(28))
		{
			vn = 28;
			Vector3 st = s.shelfT ? s.shelfT.pos : (0, 0, 0);
			View(mo, "T: the niche's stimpack at his feet, in its tray in the floor (from the west)", (st.x - 100, st.y, 41), 0, 28);
		}
		if (ViewAt(29)) Done("side2FramePictures");
	}

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			s = AjarSide.Get();
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let it = ThinkerIterator.Create("AjarSideTurn");
			t = AjarSideTurn(it.Next());
			mo.player.cheats |= CF_NOTARGET;
			Check("turn", t && s, String.Format("turn %d side %d", t != null, s != null));
			if (!t || !s) { Done("side2"); return; }
			s.wayATest = mode == 1 || mode == 2;
			Info("start " .. Where(mo));
		}
		cur = 2;
		if (mode == 1) Mode1(mo);
		else if (mode == 2) Mode2(mo);
		else if (mode == 3) Mode3(mo);
		else if (mode == 4) Mode4(mo);
		if (holding) Apply(mo);
		Drive(mo);
		int o = level.maptime % 4;
		hX[o] = mo.pos.x; hY[o] = mo.pos.y; hZ[o] = mo.player.viewz; hA4[o] = mo.angle; hP4[o] = mo.pitch; hR4[o] = mo.roll;
	}
}
