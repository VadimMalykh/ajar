// The side lab, step 2's tests (map SIDE2: tools/map_side2.py; the move onside.zs; PLAN.md, "The side lab, step 2").
//   MAP=SIDE2 MODE=n tools/smoke.sh (TIMEOUT 600 for the picture mode)
//   1  way A by the player's own moves: through the open door walking and running, at 30 degrees, eyes 20 up and down
//      (eye, view and speed carried, lands unharmed, not stuck); the way back through the floor's frame (walking onto it,
//      and eyes down); the rolled way: into the plain copy through its lying opening, and back; the stretched one;
//      the bath way in T (53.3 high, its sill 40 up): from T's floor, and held at its sill 56 and 52 tall
//   2  pictures (tools/smoke_SIDE2_2.cfg, a screenshot at 50 + 70 n; the automap ones toggled by the cfg): the tic
//      before and after the move from one eye (pairs for tools/onside_compare.py), the walk's and the run's three frames,
//      T from his standing eye, the rolled copies through their openings, the automaps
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
			Info("start " .. Where(mo));
		}
		cur = 2;
		if (mode == 1) Mode1(mo);
		else if (mode == 2) Mode2(mo);
		if (holding) Apply(mo);
		Drive(mo);
		int o = level.maptime % 4;
		hX[o] = mo.pos.x; hY[o] = mo.pos.y; hZ[o] = mo.player.viewz; hA4[o] = mo.angle; hP4[o] = mo.pitch; hR4[o] = mo.roll;
	}
}
