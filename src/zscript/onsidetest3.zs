// The side lab, step 2's tests for map SIDEE: Entryway's first hall on its side (tools/map_sidee.py, in the classic
// package; the turn tools/onside_slope.py; the move onside.zs; PLAN.md, "The side lab, step 2" and "The side lab: the
// lying frame in Entryway's hall").
//   MAP=SIDEE MODE=n tools/smoke.sh (TIMEOUT 400 for the picture modes, 600 for MODE 3)
//   1  way A by the player's own moves: out of the throat onto the ledge walking and running, at 15 degrees, eyes 20 up
//      and down (eye, view and speed carried, lands unharmed on T's floor, U's north wall, not stuck)
//   2  pictures (tools/smoke_SIDEE_2.cfg, a screenshot at 50 + 70 n; the automap ones toggled by the cfg): the hall from
//      the throat; the tic before and after the move from one eye (pairs for tools/onside_compare.py); T from his
//      standing eye; the automaps
//   (1 and 2 turn way A on for themselves, AjarSide.wayATest: in play U is an ordinary room since the lying frame)
//   3  the lying frame (as SIDE2 MODE 3 and MAP22 MODE 18): onto the ledge and off it into the hall nothing turns; into
//      the hole from its south end walking, running, eyes level, 20 up, 20 and 90 down, at a slant of 30, stepped in from
//      its east side (P once, exact; lands unharmed in T, not stuck); the rim holds; the way back's eight cases (P's
//      inverse exact, the span to the south rim facing south, keys held do not move him, standing, turning, walking on);
//      the round trip twice; walking on south from the rim; from T no way out but the frame (walks four ways, line 21's
//      place a floor)
//   4  its pictures (tools/smoke_SIDEE_4.cfg): the hall from the ledge with the hole, the hole from its rim and its side,
//      the pairs at the move in and back (tools/onside_compare.py), T just out of the frame four ways, after the drop,
//      up the hall, into the standing frame, U after coming up, the span (start, middle, end), the rim turned round
// The throat x -128..-64, y 576..704 (floor 56: the start ledge's); U the box x -384..256, y 704..1280 (the hall's floor
// 8); T at x 2048; the lying frame x -320..-256, y 1098.4..1252 (T's wall is U's floor: y 9.6).

class OnSide3Test : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const MOUTH_X = -96.0;
	const MOUTH_Y = 704.0;
	const LEDGE = 56.0;
	const FLOOR = 8.0;              // the hall's floor (the lying frame's rim)
	const FX = -288.0;              // the lying frame's middle (x)
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarSideTurn t;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "SIDEE"; }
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
		else if (InTFrame(a)) place = "frameT";
		else if (t.InU(a.pos)) place = "U";
		else if (a.pos.y < MOUTH_Y && a.pos.x > -224 && a.pos.x < 32) place = "corridor";
		return String.Format("%s (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d", place, a.pos.x, a.pos.y, a.pos.z,
			a.angle, a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health);
	}

	// --- the player's controls (as onsidetest2.zs) --------------------------------------------------------------------
	int fwd;
	void Keys(int f = 0) { fwd = f; }
	void Drive(PlayerPawn mo)
	{
		let pl = mo.player;
		pl.cmd.forwardmove = fwd;
		pl.cmd.sidemove = 0;
		pl.cmd.buttons = 0;
		if (fwd) mo.HandleMovement();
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
	// a stand in the throat, `back` from its mouth (Entryway's line 1) along angle a
	void Approach(PlayerPawn mo, double a, double pitch, double back)
	{
		Vector2 at = (MOUTH_X, MOUTH_Y) - Actor.AngleToVector(a) * back;
		Put(mo, (at.x, at.y, LEDGE), a, pitch);
	}
	double TY(double yt) { return t.user_oy + t.K() * yt; }

	// === MODE 1 ======================================================================================================
	int movesWas, landTic;
	Vector3 landAt;
	void Fall(PlayerPawn mo, string name, double a, double pitch, int key, double back)
	{
		if (At())
		{
			Approach(mo, a, pitch, back);
			movesWas = s.moves; landTic = 0;
			Keys(key);
		}
		if (Seg(150))
		{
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
				Check(name .. "Landed", landTic - s.moveTic < 90, String.Format("%d tics after the move, ", landTic - s.moveTic) .. Where(mo));
				Check(name .. "OnTheNorthWall", abs(mo.pos.z) < 0.5, "T's floor is U's wall at y 1280 (z 0): " .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
			}
			if (tt == 149)
			{
				Check(name .. "Fell", s.moves == movesWas + 1 && landTic > 0, String.Format("moves %d (were %d), landed %d; ", s.moves, movesWas, landTic) .. Where(mo));
				Check(name .. "Unrolled", abs(mo.roll) < 0.01, String.Format("roll %.2f", mo.roll));
				Info(name .. " landed at " .. Where(mo));
				Keys();
			}
		}
		if (At()) { mo.angle = 0; Keys(WALKKEY); landAt = mo.pos; }
		if (Seg(12) && tt == 11)
		{
			Keys();
			Check(name .. "NotStuck", (mo.pos.xy - landAt.xy).Length() > 8, "from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}

	void Mode1(PlayerPawn mo)
	{
		Fall(mo, "straightWalk", 90, 0, WALKKEY, 100);
		Fall(mo, "straightRun", 90, 0, RUNKEY, 100);
		Fall(mo, "slant15", 75, 0, WALKKEY, 60);
		Fall(mo, "eyesUp20", 90, -20, WALKKEY, 100);
		Fall(mo, "eyesDown20", 90, 20, WALKKEY, 100);
		if (At()) Done("sideE");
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
	void Mode2(PlayerPawn mo)
	{
		double ez = LEDGE + 41;
		Vector3 cr = (MOUTH_X, MOUTH_Y + 2, ez);
		if (ViewAt(0)) { vn = 0; View(mo, "U: the hall from the throat (the way in)", (MOUTH_X, 640, ez), 90, 0); }
		TurnPair(mo, 1, "straight", cr, 90, 0);
		TurnPair(mo, 3, "eyesUp20", cr, 90, -20);
		TurnPair(mo, 5, "eyesDown20", cr, 90, 20);
		TurnPair(mo, 7, "slant20 (toward the west pillar)", cr, 110, 5);
		TurnPair(mo, 9, "from the ledge's edge, down at the stair", (-64, 820, ez), 80, 12);
		// T from his standing eye where he lands (U's north wall, where the corridor 52 was)
		Vector3 st = (t.user_dx + MOUTH_X, TY(ez), 41);
		static const string dir[] = { "east (along the turn's axis)", "north (U's up: toward the hall's ceiling)", "west", "south (U's floor: the stair and the ledge stand out of it)" };
		for (int d = 0; d < 4; d++) if (ViewAt(11 + d)) { vn = 11 + d; View(mo, "T from his standing eye, looking " .. dir[d], st, 90 * d, -10); }
		if (ViewAt(15)) { vn = 15; View(mo, "T: up at the throat he fell from (the ceiling)", st, 90, -89); }
		if (ViewAt(16)) { vn = 16; View(mo, "T: from above the stair's top, down along it", (t.user_dx - 64, TY(160), 300), 270, 60); }
		if (ViewAt(17)) { vn = 17; View(mo, "automap: T (the hall turned)", st, 90, 0); }
		if (ViewAt(18)) { vn = 18; View(mo, "automap: U (the hall upright)", (MOUTH_X, 1000, ez), 90, 0); }
		if (ViewAt(19)) Done("sideEPictures");
	}

	// === MODE 3: the lying frame (as onsidetest2.zs MODE 3) ============================================================
	// T's points: x as in U (T is at user_dx), y and z T's own
	Vector3 TP(double x, double y, double z) { return (t.user_dx + x, y, z); }
	int insWas, fbWas, caseTic;
	bool seen;
	double maxStep, minZ, maxZ;
	Vector3 lastPos;
	string Eye3(Vector3 e, double a, double p, double r) { return V3(e) .. String.Format(" a%.2f p%.2f r%.2f", a, p, r); }
	// in the standing frame's recess in T: from its plane to T's wall (U's floor, T y 9.6)
	bool InTFrame(Actor a)
	{
		return a.pos.x > t.user_fx1 + t.user_dx && a.pos.x < t.user_fx2 + t.user_dx && a.pos.y > t.FramePlaneT() && a.pos.y < TY(FLOOR) + 1;
	}
	// onto the ledge out of the throat, and on north off it into the hall (a drop of 48): nothing turns
	void LedgeWalk(PlayerPawn mo)
	{
		if (At())
		{
			Approach(mo, 90, 0, 100);
			movesWas = s.moves; insWas = s.frameIns;
			Keys(WALKKEY);
			lastPos = mo.pos; maxStep = 0; seen = false; landTic = 0;
		}
		if (Seg(100))
		{
			maxStep = max(maxStep, (mo.pos.xy - lastPos.xy).Length());
			lastPos = mo.pos;
			if (!seen && mo.pos.y > MOUTH_Y + 24)
			{
				seen = true;
				Check("ledgeTurnsNothing", s.moves == movesWas && s.frameIns == insWas && t.InU(mo.pos) && abs(mo.pos.z - LEDGE) < 0.01
					&& abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.01, String.Format("%d tics; ", tt) .. Where(mo));
				Check("ledgeNoJump", maxStep <= 8.5, String.Format("the most he moved in a tic %.2f (walking: 8.33 at most)", maxStep));
			}
			if (seen && !landTic && mo.pos.y > 848 && mo.pos.z < LEDGE - 8 && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
			{
				landTic = level.maptime;
				Keys();
				mo.vel.xy = (0, 0);
				Check("offTheLedgeTurnsNothing", s.moves == movesWas && s.frameIns == insWas && t.InU(mo.pos) && abs(mo.pos.z - FLOOR) < 0.01
					&& mo.health == 100 && abs(mo.roll) < 0.01, "dropped 48 into the hall: " .. Where(mo));
			}
			if (tt == 99) Check("ledgeWalkedOffIntoTheHall", seen && landTic > 0, Where(mo));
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
			if (tap && !seen) Keys(tt % tap == 0 && mo.pos.z > FLOOR - 0.5 ? key : 0);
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
				Check(name .. "Landed", landTic - s.frameInTic < 70 && t.InT(mo.pos), String.Format("%d tics after the move, on floorz %.2f: ", landTic - s.frameInTic, mo.floorz) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
			}
			if (tt == 159)
			{
				Keys();
				Check(name .. "Once", s.frameIns == insWas + 1 && s.frameBacks == fbWas && landTic > 0, String.Format("ins %d (were %d), backs %d (were %d), landed %d; ", s.frameIns, insWas, s.frameBacks, fbWas, landTic) .. Where(mo));
				Check(name .. "Unrolled", abs(mo.roll) < 0.01, String.Format("roll %.2f", mo.roll));
				Info(name .. " landed at " .. Where(mo));
			}
		}
		// not stuck: a short step east (west the hall's slanting west wall is a steep slope in T), his speed then taken
		if (At()) { mo.angle = 0; mo.pitch = 0; Keys(WALKKEY); landAt = mo.pos; }
		if (Seg(8) && tt == 7)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check(name .. "NotStuck", (mo.pos.xy - landAt.xy).Length() > 8, "from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void Rim(PlayerPawn mo)
	{
		if (At()) { Put(mo, (FX, t.user_fy1 - 8, FLOOR), 90, 30); insWas = s.frameIns; landAt = mo.pos; }
		if (Seg(35) && tt == 34)
			Check("rimHolds", s.frameIns == insWas && abs(mo.pos.z - FLOOR) < 0.01 && (mo.pos - landAt).Length() < 0.01,
				"standing 8 short of the hole's south end (his box over it by 8): " .. Where(mo));
	}
	// the way back (S6): from T's floor (x as in U, 60 out from T's wall) into the standing frame at angle a, eyes p, the
	// key held through the span; P's inverse exact on its tic; the span's end south of the hole, facing south; then 70
	// tics standing there, and a step west (not stuck, not dropped)
	double RIM_Y() { return t.user_fy1 - AjarSide.SPAN_RIM; }
	bool spanSeen, spanEnded, spanXY;
	int spansWas, insAt;
	string spanSaid;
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
				Check(name .. "AtTheSouthRim", abs(mo.pos.x - wx) < 0.01 && abs(mo.pos.y - RIM_Y()) < 0.01 && abs(mo.pos.z - FLOOR) < 0.01 && t.InU(mo.pos),
					String.Format("%d tics after the move; want (%.2f,%.2f,%.0f): ", level.maptime - s.frameBackTic, wx, RIM_Y(), FLOOR) .. Where(mo));
				Check(name .. "FacingAwayFromTheBackWall", abs(Actor.DeltaAngle(mo.angle, AjarSide.SPAN_FACE)) < 0.01 && abs(mo.pitch) < 0.01 && abs(mo.roll) < 0.01
					&& abs(mo.player.viewz - FLOOR - mo.ViewHeight) < 0.01, String.Format("viewz %.2f; ", mo.player.viewz) .. Where(mo));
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
			mo.vel.xy = (0, 0);
			Check(name .. "NotStuck", (mo.pos - landAt).Length() > 8 && abs(mo.pos.z - FLOOR) < 0.01 && s.frameIns == insWas,
				"walked west from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void BackSpan(PlayerPawn mo, string name, double x, double a, int key, double pitch = 0, double turn = 0)
	{
		if (At())
		{
			Put(mo, TP(x, TY(FLOOR) + 60, 0), a, pitch);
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
			// turned to the frame (T's wall), its x kept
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
	// from the rim where the span left him, walking on south (away from the back wall): his feet never under the floor,
	// no move
	void WalkOn(PlayerPawn mo)
	{
		if (At()) { mo.angle = 270; mo.pitch = 0; insWas = s.frameIns; fbWas = s.frameBacks; minZ = FLOOR; landAt = mo.pos; Keys(WALKKEY); }
		if (Seg(30))
		{
			minZ = min(minZ, mo.pos.z);
			if (tt == 29)
			{
				Keys();
				mo.vel.xy = (0, 0);
				Check("walkOnSouth", landAt.y - mo.pos.y > 100 && minZ > FLOOR - 0.01 && s.frameIns == insWas && s.frameBacks == fbWas
					&& t.InU(mo.pos) && mo.health == 100, String.Format("from %s, lowest feet %.2f: ", V3(landAt), minZ) .. Where(mo));
			}
		}
	}
	// from T no way out but the frame: walks on T's floor four ways (east over line 21's place, out from T's wall, west
	// to the slanting west wall, toward T's wall off the frame onto the stair's body), each 140 tics: he stays in T, on
	// its floor or what stands on it, no move
	bool onLine21;
	double line21Z;
	void TWalk(PlayerPawn mo, string name, Vector3 start, double a)
	{
		if (At())
		{
			Put(mo, start, a);
			insWas = s.frameIns; fbWas = s.frameBacks; minZ = 1000; maxZ = -1000; seen = true;
			onLine21 = false; line21Z = 1000;
			Keys(WALKKEY);
		}
		if (Seg(140))
		{
			minZ = min(minZ, mo.pos.z);
			maxZ = max(maxZ, mo.pos.z);
			if (!t.InT(mo.pos)) seen = false;
			// line 21 (x -128..0 at U's y 1280: where the green corridor was, walled) lies in T's floor
			if (mo.pos.x > t.user_dx - 128 + 16 && mo.pos.x < t.user_dx - 16 && mo.pos.y > TY(56) + 16)
			{
				onLine21 = true;
				line21Z = min(line21Z, mo.floorz);
			}
			if (tt == 139)
			{
				Keys();
				mo.vel.xy = (0, 0);
				Check(name .. "StaysInT", seen && s.frameIns == insWas && s.frameBacks == fbWas && minZ > -0.01 && maxZ < 60 && mo.health == 100,
					String.Format("feet %.2f..%.2f: ", minZ, maxZ) .. Where(mo));
				if (a == 0) Check("line21IsFloorInT", onLine21 && abs(line21Z) < 0.01, String.Format("walked over it %d, its floor %.2f", onLine21, line21Z));
			}
		}
	}
	void Mode3(PlayerPawn mo)
	{
		LedgeWalk(mo);
		double ys = t.user_fy1;
		FrameIn(mo, "southWalk", (FX, ys - 40, FLOOR), 90, 0, WALKKEY);
		FrameIn(mo, "southRun", (FX, ys - 60, FLOOR), 90, 0, RUNKEY);
		FrameIn(mo, "southEyesUp20", (FX, ys - 40, FLOOR), 90, -20, WALKKEY);
		FrameIn(mo, "southEyesDown20", (FX, ys - 40, FLOOR), 90, 20, WALKKEY);
		FrameIn(mo, "southEyesDown90", (FX, ys - 40, FLOOR), 90, 90, WALKKEY);
		// at a slant of 30 from the south-east (west of the hole the slanting west wall leaves no room for it)
		FrameIn(mo, "slant30", (-222, 1053, FLOOR), 120, 0, WALKKEY);
		// stepped in from the east side (the key a tic in 6, as a player edges in; west of it is the slanting wall)
		FrameIn(mo, "eastStepIn", (-250, 1175, FLOOR), 180, 0, WALKKEY, 6);
		FrameIn(mo, "eastStepInEyesDown20", (-250, 1175, FLOOR), 180, 20, WALKKEY, 6);
		FrameIn(mo, "eastStepInEyesUp20", (-250, 1175, FLOOR), 180, -20, WALKKEY, 6);
		Rim(mo);
		BackSpan(mo, "backWalk", FX, 270, WALKKEY);
		BackSpan(mo, "backRun", FX, 270, RUNKEY);
		BackSpan(mo, "backWalkEyesUp20", FX, 270, WALKKEY, -20);
		BackSpan(mo, "backWalkEyesDown20", FX, 270, WALKKEY, 20);
		BackSpan(mo, "backRunEyesUp20", FX, 270, RUNKEY, -20);
		BackSpan(mo, "backRunEyesDown20", FX, 270, RUNKEY, 20);
		BackSpan(mo, "backWalkSlant20", FX + 14, 250, WALKKEY, 0, 5);
		BackSpan(mo, "backRunSlant20", FX + 14, 250, RUNKEY, 0, 5);
		if (At()) Put(mo, (FX, RIM_Y(), FLOOR), 270);
		RoundTrip(mo, "roundTrip1");
		RoundTrip(mo, "roundTrip2");
		WalkOn(mo);
		TWalk(mo, "tEast", TP(FX, 120, 0), 0);
		TWalk(mo, "tOut", TP(FX, 120, 0), 90);
		TWalk(mo, "tWest", TP(FX, 120, 0), 180);
		TWalk(mo, "tToTheWall", TP(-150, 120, 0), 270);
		if (At()) Done("sideEFrame");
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
		double zm = t.user_fzm + 0.01, ez = FLOOR + 41;
		if (ViewAt(0)) { vn = 0; View(mo, "U: the hall from the ledge's east end, the frame lying in its floor by the stair", (40, 824, LEDGE + 41), 133, 10); }
		if (ViewAt(1)) { vn = 1; View(mo, "U: at the rim, its south end, looking down into it", (FX, t.user_fy1 - 18, ez), 90, 60); }
		if (ViewAt(2)) { vn = 2; View(mo, "U: at the rim, its east side, looking down into it", (-238, 1175, ez), 180, 55); }
		if (ViewAt(3)) { vn = 3; View(mo, "U: the pit straight down from over the hole", (FX, 1160, ez), 90, 89); }
		FramePair(mo, 4, "eyes down, facing north", (FX, 1175, zm), 90, 90);
		FramePair(mo, 6, "eyes level, facing north", (FX, 1175, zm), 90, 0);
		FramePair(mo, 8, "facing north, eyes down 45, near the south end", (FX, 1140, zm), 90, 45);
		Vector3 st = TP(FX, TY(FLOOR) + 30, 41);
		static const string dir[] = { "east", "out into the room (T's +y: U's up)", "west", "at the wall, the frame" };
		for (int d = 0; d < 4; d++) if (ViewAt(10 + d)) { vn = 10 + d; View(mo, "T just out of the frame, looking " .. dir[d], st, 90 * d, -5); }
		if (ViewAt(14)) { vn = 14; View(mo, "T just after the drop: where he lands, the standing frame behind him", TP(FX, 130, 41), 90, 5); }
		if (ViewAt(15)) { vn = 15; View(mo, "T: looking up the hall (T's +z: the ledge and the throat at the top)", TP(FX, 130, 41), 90, -75); }
		if (ViewAt(16)) { vn = 16; View(mo, "T: turned round, the standing frame in T's wall", TP(FX, 120, 70), 270, 8); }
		BackPair(mo, 17, "walking into the standing frame, eyes level", TP(FX, t.FramePlaneT() + 0.01, 70), 270, 0);
		BackPair(mo, 19, "into the standing frame, eyes down 30", TP(FX - 6, t.FramePlaneT() + 0.01, 90), 270, 30);
		if (ViewAt(21)) { vn = 21; View(mo, "U after coming up: from the hole at his height, looking north", (FX, 1175, FLOOR + 8), 90, 0); }
		// the span (S6) after the move back walking in eyes level (BackPair 17): its first tic, its middle, its end
		static const string spanSay[] = { "first tic", "middle", "end: standing south of the hole, facing south" };
		for (int k = 0; k < 3; k++) if (ViewAt(22 + k))
		{
			vn = 22 + k;
			int at = k == 0 ? 1 : k == 1 ? AjarSide.SPAN_TICS / 2 : AjarSide.SPAN_TICS;
			s.FrameBackView(t, TP(FX, t.FramePlaneT() - 0.01, 64.33), (0, 0, 0), 270, 0, 0);
			s.SpanSetup(t, s.rEye, s.rView.x, s.rView.y, s.rView.z, mo.ViewHeight);
			Vector3 e, v;
			[e, v] = s.SpanPose(at);
			View(mo, String.Format("the span back, tic %d of %d (%s)", at, AjarSide.SPAN_TICS, spanSay[k]), e, v.x, v.y, v.z);
		}
		if (ViewAt(25)) { vn = 25; View(mo, "U: at the south rim, turned round to the hole (the north wall beyond)", (FX, RIM_Y(), ez), 90, 15); }
		if (ViewAt(26)) Done("sideEFramePictures");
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
			let it = ThinkerIterator.Create("AjarSideTurn");
			t = AjarSideTurn(it.Next());
			mo.player.cheats |= CF_NOTARGET;
			Check("turn", t && s, String.Format("turn %d side %d", t != null, s != null));
			if (!t || !s) { Done("sideE"); return; }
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
	}
}
