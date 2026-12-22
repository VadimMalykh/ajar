// MAP26's start, Entryway's first hall with the lying frame (tools/entry26.py; onside.zs S5, S6; PLAN.md, "MAP26: the start in
// Entryway's hall, the lying frame"): its tests, by the player's own moves, as SIDEE's (onsidetest3.zs) at MAP26's places.
//   MAP=MAP26 MODE=n TIMEOUT=900 tools/smoke.sh   (EXTRA="+vid_preferbackend 2": GLES, Vadim's renderer)
//   14  the start (id's place, facing north, empty hands), the megasphere seen from it; off the ledge into the hall; id's
//       monsters there by the skill; the hatch: shut it holds him, a zombie and a shot, no monster opens it, it does not open
//       under somebody, USE at its edge opens it, once; the zombies seen in T (alive, moved, killed in U, their clip; shots at
//       a twin; he is let go as a target; back in U they stand where T showed them; one on the rim when he comes out); the
//       secret counted once; then with no monster: into the hole walking, running, eyes up and down, at a slant, stepped in
//       from the side (P once, exact; lands in T unharmed, not stuck); the rim; the way back's eight cases; two round trips;
//       T's ends, its north wall under the corridor's mouth, the slope at its other end and back to the frame; the megasphere
//       not taken upright (walking, running, strafing, thrown, from the floor and the stair), taken in T out of the tray,
//       gone from U; the tray no trap; taken in U, gone from T; from the hall on foot into Underhalls' room 7 and back; GREEN
//       carried from Underhalls' hall into Entryway's, into the hole, T and back, 8 USEs in each place put it down nowhere;
//       Underhalls' monsters and flyers awake in room 7, 30 s: none crosses into the passage or the hall
//   15  pictures (tools/smoke_MAP26_15.cfg, a screenshot at 50 + 70 n), pairs for tools/onside_compare.py
// Places in U are given in the turn's local frame, (x, y) -> (-y, x) (AjarSideTurn.L: the hall's east is its north), as
// SIDEE's tests have them, and brought into the map by W, WA; T's are the map's, x less user_dx the local one.
class AjarEntry26Test : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const SIDEKEY = 0x2800;
	const EX = 640; const EY = -64;         // Entryway's coordinates to the level's (entry26.E_D)
	const LEDGE = 56.0;
	const FLOOR = 8.0;
	const FX = -1040.0;                     // the hole's middle (the local x: the level's y 1040)
	const MX = 843.0; const MY = 1198.0;    // the megasphere's place in the niche (the level's; entry26.SHELF)
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarSideTurn t;
	AjarHandler h;
	AjarDoor green;
	AjarSideHatch hatch;
	AjarSideLobbyHandler lh;
	Vector3 W(Vector3 l) { return t.LI(l); }
	double WA(double a) { return t.LAI(a); }
	// the floor under his middle (what the engine stands him on where a script puts him)
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	double TZ(double x, double y) { return FloorAt((t.user_dx + x, y)); }

	bool Testing() { int m = CVar.GetCVar("ajar_autotest").GetInt(); return (m == 14 || m == 15) && level.mapname ~== "MAP26"; }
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
	int PieceOf(Actor a) { return a.CurSector.GetUDMFInt('user_piece'); }
	string Where(Actor a)
	{
		if (!a) return "gone";
		string place = t.InT(a.pos) ? "T" : InTFrame(a) ? "frameT" : t.InU(a.pos) ? "U" : PieceOf(a) == 7 ? "corridor or passage" : String.Format("piece %d", PieceOf(a));
		return String.Format("%s (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d armour %d", place, a.pos.x, a.pos.y, a.pos.z,
			a.angle, a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health, a.CountInv("BasicArmor"));
	}

	// --- the player's controls (as side22test.zs), and a walk by corners -------------------------------------------------
	int fwd, side;
	uint btn;
	void Keys(int f = 0, int sd = 0) { fwd = f; side = sd; }
	void Drive(PlayerPawn mo)
	{
		let pl = mo.player;
		pl.cmd.forwardmove = fwd;
		pl.cmd.sidemove = side;
		pl.cmd.buttons = btn;
		if (fwd || side) mo.HandleMovement();
		if (btn) mo.CheckUse();
		btn = 0;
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
		Keys();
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
	double TY(double yt) { return t.user_oy + t.K() * yt; }

	int landTic;
	Vector3 landAt;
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
	void FrameIn(PlayerPawn mo, string name, Vector3 start, double a, double pitch, int key, int tap = 0)
	{
		if (At())
		{
			Vector3 at = W(start);
			Put(mo, (at.xy, FloorAt(at.xy)), WA(a), pitch);
			insWas = s.frameIns; fbWas = s.frameBacks; seen = false; landTic = 0;
			Keys(key);
			caseTic = tic;
		}
		if (Seg(160))
		{
			if (tap && !seen) Keys(tt % tap == 0 && mo.pos.z > -4 ? key : 0);
			if (!seen && s.frameIns == insWas + 1)
			{
				seen = true;
				Keys();
				Vector3 want = t.FrameT(t.L(s.preEye));
				Info(String.Format("%s: moved %d tics after the start; before (U): eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
					.. " speed " .. V3(s.preVel) .. "; after (T): eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
				Check(name .. "Moved", InTFrame(mo), "in the standing frame's recess in T: " .. Where(mo));
				Check(name .. "EyeKept", (s.postEye - want).Length() < 0.01, "eye " .. V3(s.postEye) .. ", P of it " .. V3(want));
				Vector3 fu = AjarSide.SFwd(t.LA(s.preAngle), s.prePitch), uu = AjarSide.SUp(t.LA(s.preAngle), s.prePitch, s.preRoll);
				Vector3 ft = AjarSide.SFwd(s.postAngle, s.postPitch), ut = AjarSide.SUp(s.postAngle, s.postPitch, s.postRoll);
				double ef = (ft - t.BackD(fu)).Length(), eu = (ut - t.BackD(uu)).Length();
				Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("forward off by %.4f, up by %.4f", ef, eu));
				Check(name .. "SpeedTurned", (s.postVel - t.BackV(t.LV(s.preVel))).Length() < 0.01 && s.postVel.y > 1, "before " .. V3(s.preVel) .. ", after " .. V3(s.postVel));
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
		// not stuck: a short step along T's floor, his speed then taken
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
		if (At()) { Vector3 at = W((FX, t.user_fy1 - 8, 0)); Put(mo, (at.xy, FloorAt(at.xy)), WA(90), 30); insWas = s.frameIns; landAt = mo.pos; }
		if (Seg(35) && tt == 34)
			Check("rimHolds", s.frameIns == insWas && (mo.pos.xy - landAt.xy).Length() < 0.01 && mo.pos.z > FLOOR - 0.01,
				"standing 8 short of the hole's west end (his box over it by 8): " .. Where(mo));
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
			Vector3 want = t.LI(t.FrameU(s.preEye));
			Info(String.Format("%s: back %d tics after the start; before (T): eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
				.. " speed " .. V3(s.preVel) .. "; after (U): eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
			Check(name .. "Once", s.frameBackTic == level.maptime - 1 && s.spans == spansWas + 1, String.Format("the move %d tics ago, spans %d (were %d)", level.maptime - s.frameBackTic, s.spans, spansWas));
			Check(name .. "InTheHole", t.InFrameU(t.L2(mo.pos.xy)), Where(mo));
			Check(name .. "EyeKept", (s.postEye - want).Length() < 0.01, "eye " .. V3(s.postEye) .. ", P's inverse of it " .. V3(want));
			Vector3 fu = AjarSide.SFwd(s.preAngle, s.prePitch), uu = AjarSide.SUp(s.preAngle, s.prePitch, s.preRoll);
			Vector3 ft = AjarSide.SFwd(t.LA(s.postAngle), s.postPitch), ut = AjarSide.SUp(t.LA(s.postAngle), s.postPitch, s.postRoll);
			double ef = (ft - t.TurnD(fu)).Length(), eu = (ut - t.TurnD(uu)).Length();
			Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("forward off by %.4f, up by %.4f", ef, eu));
			Check(name .. "SpeedTurned", (t.LV(s.postVel) - t.TurnV(s.preVel)).Length() < 0.01 && s.postVel.z > 0, "before " .. V3(s.preVel) .. ", after " .. V3(s.postVel));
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
				Vector3 rim = W((wx, RIM_Y(), 0));
				rim.z = FloorAt(rim.xy) + (name == "backOntoAZombie" ? 8 : 0);       // (as high as the stair's step under his box)
				Check(name .. "AtTheWestRim", (mo.pos - rim).Length() < 0.01 && t.InU(mo.pos),
					String.Format("%d tics after the move; want ", level.maptime - s.frameBackTic) .. V3(rim) .. ": " .. Where(mo));
				Check(name .. "FacingAwayFromTheBackWall", abs(Actor.DeltaAngle(mo.angle, WA(AjarSide.SPAN_FACE))) < 0.01 && abs(mo.pitch) < 0.01 && abs(mo.roll) < 0.01
					&& abs(mo.player.viewz - mo.pos.z - mo.ViewHeight) < 0.01, String.Format("viewz %.2f; ", mo.player.viewz) .. Where(mo));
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
		if (Seg(14) && tt == 13)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check(name .. "NotStuck", (mo.pos - landAt).Length() > 8 && mo.pos.z > FLOOR - 0.01 && s.frameIns == insWas,
				"walked west from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void BackSpan(PlayerPawn mo, string name, double x, double a, int key, double pitch = 0, double turn = 0)
	{
		if (At())
		{
			Put(mo, TP(x, TY(FLOOR) + 60, TZ(x, TY(FLOOR) + 60)), a, pitch);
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
			mo.angle = WA(90); mo.pitch = 0;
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
		if (At()) { mo.angle = WA(270); mo.pitch = 0; insWas = s.frameIns; fbWas = s.frameBacks; minZ = FLOOR; landAt = mo.pos; Keys(WALKKEY); }
		if (Seg(30))
		{
			minZ = min(minZ, mo.pos.z);
			if (tt == 29)
			{
				Keys();
				mo.vel.xy = (0, 0);
				Check("walkOnWest", landAt.x - mo.pos.x > 100 && minZ > FLOOR - 0.01 && s.frameIns == insWas && s.frameBacks == fbWas
					&& t.InU(mo.pos) && mo.health == 100, String.Format("from %s, lowest feet %.2f: ", V3(landAt), minZ) .. Where(mo));
			}
		}
	}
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
			s.TurnView(t, t.L(eye), (0, 0, 0), t.LA(a), p, 0);
			View(mo, what .. " turned", s.rEye, s.rView.x, s.rView.y, s.rView.z);
			Pair(what, n, n + 1);
		}
	}
	void FramePair(PlayerPawn mo, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (U, in the hole just over the move's plane)", W(eye), WA(a), p); }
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
			View(mo, what .. ": the tic of the move (U, in the hole)", W(s.rEye), WA(s.rView.x), s.rView.y, s.rView.z);
			Pair("back: " .. what, n, n + 1);
		}
	}
	// === MODE 14 =======================================================================================================
	// from id's start by his own keys: north off the ledge, a drop of 48 into the hall; nothing turns
	void StartAndLedge(PlayerPawn mo)
	{
		if (At())
		{
			Check("startAtIdsPlace", (mo.pos - (EX - 96, EY + 784, LEDGE)).Length() < 0.01 && abs(Actor.DeltaAngle(mo.angle, 90)) < 0.01 && PieceOf(mo) == 7
				&& !h.carried && mo.health == 100, Where(mo));
			Vector2 d = (MX, MY) - mo.pos.xy;
			Check("theMegasphereIsSeenFromTheStart", s.shelfU && s.shelfT && s.shelfPit && s.shelfBack && mo.CheckSight(s.shelfU) && abs(Actor.DeltaAngle(mo.angle, VectorAngle(d.x, d.y))) < 40,
				String.Format("%.1f off his way of looking", Actor.DeltaAngle(mo.angle, VectorAngle(d.x, d.y))));
			insWas = s.frameIns; seen = false; landTic = 0;
			Keys(WALKKEY);
		}
		if (Seg(60))
		{
			if (!landTic && mo.pos.y > EY + 848 && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
			{
				landTic = tic;
				Keys();
				mo.vel.xy = (0, 0);
			}
			if (tt == 59) Check("offTheLedgeIntoTheHall", landTic > 0 && s.moves == 0 && s.frameIns == insWas && t.InU(mo.pos) && abs(mo.pos.z - FLOOR) < 0.01
				&& mo.health == 100 && abs(mo.roll) < 0.01, Where(mo));
		}
		// no way back up (48): run at the ledge's face
		if (At()) { Put(mo, (544, EY + 880, FLOOR), 270); Keys(RUNKEY); }
		if (Seg(30) && tt == 29) { Keys(); Check("theLedgeIsNotClimbed", mo.pos.y > EY + 832 && abs(mo.pos.z - FLOOR) < 0.01, Where(mo)); }
	}

	// --- the hatch and the company ---------------------------------------------------------------------------------------
	Actor zAlive, zDead, zRim;
	int secretsWas, hpWas, companyN;
	Vector3 shown;
	int BoxCount(bool alive)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && (a.health > 0) == alive && lh.lobby.InU(a.pos) && PieceOf(a) == 7) n++;
		return n;
	}
	AjarSideTwin TwinOf(Actor a)
	{
		for (int i = 0; i < lh.twins.Size(); i++) if (lh.twins[i] && lh.twins[i].src == a) return lh.twins[i];
		return null;
	}
	string TwinSaid(Actor a)
	{
		let tw = TwinOf(a);
		return Where(a) .. (tw ? "; its twin " .. V3(tw.pos) .. ", its place in T " .. V3(lh.lobby.Turned(a.pos)) : "; no twin");
	}
	bool TwinRight(Actor a)
	{
		let tw = TwinOf(a);
		return tw && (tw.pos - lh.lobby.Turned(a.pos)).Length() < 0.01 && tw.sprite == a.sprite && tw.frame == a.frame && !tw.bSolid && !tw.bShootable;
	}
	// where a shot from the eye at (x, y) toward the hatch's middle ends
	double ShotZ(PlayerPawn mo)
	{
		FLineTraceData d;
		Vector3 eye = (mo.pos.xy, mo.player.viewz);
		Vector3 v = (hatch.pos.xy, FLOOR) - eye;
		mo.LineTrace(VectorAngle(v.x, v.y), 400, -atan2(v.z, v.xy.Length()), 0, eye.z - mo.pos.z, 0, 0, d);
		return d.HitLocation.z;
	}
	void HatchWork(PlayerPawn mo)
	{
		if (At())
		{
			secretsWas = level.found_secrets;
			int byskill = G_SkillPropertyInt(SKILLP_SpawnFilter), n = BoxCount(true);
			Check("idsMonstersInTheHall", n == (byskill <= 2 ? 2 : byskill == 4 ? 5 : 6) && lh.twins.Size() == n, String.Format("%d alive (skill's filter %d), %d twins", n, byskill, lh.twins.Size()));
			Check("theHatchIsShut", !hatch.open && level.total_secrets > 0, String.Format("secrets in the level %d", level.total_secrets));
			Put(mo, (hatch.pos.xy, FLOOR), 90);
			insWas = s.frameIns;
		}
		if (Seg(35) && tt == 34) Check("theShutHatchHoldsHim", abs(mo.pos.z - FLOOR) < 0.01 && s.frameIns == insWas, Where(mo));
		if (At()) { Put(mo, (650, 1040, FloorAt((650, 1040))), 0); zRim = Actor.Spawn("ZombieMan", (hatch.pos.xy, FLOOR + 4)); }
		if (Seg(35) && tt == 34)
		{
			Check("theShutHatchHoldsAZombie", zRim && abs(zRim.pos.z - FLOOR) < 0.01, Where(zRim));
			double z = ShotZ(mo);
			zRim.bShootable = false;
			z = min(z, ShotZ(mo));
			zRim.bShootable = true;
			Check("theShutHatchStopsAShot", abs(z - FLOOR) < 0.5, String.Format("it ends at z %.2f", z));
			bool any = false;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special == Thing_Activate && l.args[0] == hatch.tid) any = any || l.Activate(zRim, 0, SPAC_Use) || l.Activate(zRim, 0, SPAC_MUse);
			}
			Check("noMonsterOpensIt", !any && !hatch.open);
			btn = BT_USE;
		}
		if (Seg(4) && tt == 3)
		{
			Check("notUnderSomebody", !hatch.open && hatch.refusals == 1, String.Format("refused %d", hatch.refusals));
			zRim.Destroy();
			Put(mo, (hatch.pos.xy, FLOOR), 0);
		}
		if (At()) btn = BT_USE;
		if (Seg(4) && tt == 3) { Check("notFromUponIt", !hatch.open); Put(mo, (650, 1040, FloorAt((650, 1040))), 0); }
		if (At()) btn = BT_USE;
		if (Seg(4) && tt == 3)
		{
			Sector lf = level.PointInSector((770, 986));
			Check("useAtItsEdgeOpensIt", hatch.open && lf.floorplane.ZatPoint(lf.centerspot) == FLOOR + 4, String.Format("the leaf's top %.0f; ", lf.floorplane.ZatPoint(lf.centerspot)) .. Where(mo));
			Check("openAShotGoesIn", ShotZ(mo) < FLOOR - 1, String.Format("it ends at z %.2f", ShotZ(mo)));
			btn = BT_USE;
		}
		if (Seg(4) && tt == 3) Check("onceAndForGood", hatch.open && level.found_secrets == secretsWas, Where(mo));
	}
	// the zombies of the hall seen in T: one alive, one killed in U before
	void Company(PlayerPawn mo)
	{
		if (At())
		{
			let it = ThinkerIterator.Create("ZombieMan");
			Actor a;
			while (a = Actor(it.Next())) if (t.InU(a.pos) && a.health > 0) { if (!zDead) zDead = a; else if (!zAlive) zAlive = a; }
			zDead.DamageMobj(null, null, 1000, 'None');
			companyN = lh.twins.Size();
		}
		if (Seg(60) && tt == 59) Check("theDeadOneLies", zDead && zDead.health <= 0 && TwinRight(zDead) && lh.pu.Size() == 1, String.Format("%d pick-ups paired; ", lh.pu.Size()) .. TwinSaid(zDead));
		FrameIn(mo, "withZombies", (FX, t.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At())
		{
			Check("theSecretIsCounted", level.found_secrets == secretsWas + 1 && hatch.found, String.Format("%d (was %d) of %d", level.found_secrets, secretsWas, level.total_secrets));
			Check("theLivingOneIsSeenInT", zAlive && zAlive.health > 0 && TwinRight(zAlive) && t.InT(TwinOf(zAlive).pos), TwinSaid(zAlive));
			Check("theBodyIsSeenInT", zDead.health <= 0 && TwinRight(zDead) && zDead.vel.Length() == 0, TwinSaid(zDead));
			Check("theClipIsInTToo", lh.pt.Size() == 1 && lh.pt[0] && t.InT(lh.pt[0].pos), lh.pt.Size() ? Where(lh.pt[0]) : "none");
			// awake, walking, with him as its target
			mo.player.cheats &= ~CF_NOTARGET;
			hpWas = zAlive.health;
			shown = zAlive.pos;
			zAlive.target = mo;
			zAlive.SetState(zAlive.SeeState);
			insAt = 0;
		}
		if (Seg(105))
		{
			// (its own twin ticks after it: read here, before the handlers' tic, they agree)
			if (!TwinRight(zAlive)) insAt++;
			if (tt == 3)
			{
				Check("itLetsHimGo", zAlive.target != mo && lh.quieted > 0, String.Format("quieted %d", lh.quieted));
				zAlive.SetState(zAlive.SeeState);
				zAlive.target = zDead;              // (a walk: after the body)
			}
			if (tt == 40)
			{
				let tw = TwinOf(zAlive);
				Vector3 eye = (mo.pos.xy, mo.player.viewz), d = tw.feet + tw.upDir * 30 - eye;
				mo.angle = VectorAngle(d.x, d.y);
				mo.pitch = -atan2(d.z, d.xy.Length());
				for (int k = 0; k < 5; k++) mo.LineAttack(mo.angle, 2048, mo.pitch, 20, 'Hitscan', "BulletPuff");
			}
			if (tt == 104)
			{
				mo.pitch = 0;
				mo.player.cheats |= CF_NOTARGET;
				Check("shotsInTHurtNothingOfU", zAlive.health == hpWas, String.Format("its health %d (was %d)", zAlive.health, hpWas));
				Check("nothingOfUHurtsHimInT", mo.health == 100, Where(mo));
				Check("itsTwinFollows", insAt == 0, String.Format("off its place or picture on %d of 105 tics; it moved %.0f; ", insAt, (zAlive.pos - shown).Length()) .. TwinSaid(zAlive));
				zAlive.target = null;
				zAlive.SetState(zAlive.SpawnState);
				shown = lh.lobby.Back(TwinOf(zAlive).pos);
			}
		}
		BackSpan(mo, "backToTheZombies", FX, 270, WALKKEY);
		if (At()) Check("itStandsWhereTShowedIt", zAlive && zAlive.health > 0 && (zAlive.pos - shown).Length() < 0.01, "shown at " .. V3(shown) .. ", it is " .. Where(zAlive));
		// one stands where he comes out of the hole
		FrameIn(mo, "withZombies2", (FX, t.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) { Vector3 at = W((FX, RIM_Y(), 0)); at.z = FloorAt(at.xy); zAlive.SetOrigin(at, false); }
		BackSpan(mo, "backOntoAZombie", FX, 270, WALKKEY);
		if (At())
		{
			Check("theSecretIsCountedOnce", level.found_secrets == secretsWas + 1);
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster && PieceOf(a) == 7) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
			for (int i = 0; i < lh.pu.Size(); i++) if (lh.pu[i]) lh.pu[i].Destroy();
		}
		if (Seg(4) && tt == 3) Check("goneFromUGoneFromT", lh.twins.Size() == 0 && lh.pu.Size() == 0, String.Format("%d twins, %d pairs", lh.twins.Size(), lh.pu.Size()));
	}

	// --- the megasphere ---
	void Bare(PlayerPawn mo) { mo.TakeInventory("BasicArmor", 999); mo.A_SetHealth(100); }
	int Megas()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Megasphere");
		Actor a;
		while (a = Actor(it.Next())) if (a is "AjarSideShelfMega" || a is "AjarSideShelfMegaT") n++;
		return n;
	}
	int runTook;
	string runWhere;
	double topZ;
	// upright, from (x, y) facing a, keys held (and thrown at `fling` that way): never taken
	void Reach(PlayerPawn mo, string name, double x, double y, double a, int f, int sd, int tics = 45, int flip = 0, double fling = 0)
	{
		if (At())
		{
			if (!s.shelfU || !s.shelfT) s.PlaceShelf(t);
			Bare(mo);
			Put(mo, (x, y, FloorAt((x, y))), a);
			mo.FindFloorCeiling();
			if (fling > 0) mo.vel.xy = Actor.AngleToVector(a, fling);
			Keys(f, sd);
			runTook = -1; topZ = 0;
		}
		if (Seg(tics))
		{
			if (flip && tt > 0 && tt % flip == 0) side = -side;
			topZ = max(topZ, mo.pos.z);
			if (runTook < 0 && (!s.shelfU || mo.CountInv("BasicArmor"))) { runTook = tt; runWhere = Where(mo); }
			if (tt == tics - 1)
			{
				Keys();
				mo.vel.xy = (0, 0);
				Check(name, runTook < 0 && s.shelfU && s.shelfT, String.Format("his feet up to %.0f; ", topZ)
					.. (runTook < 0 ? "untouched; at the end " .. Where(mo) : String.Format("taken %d tics in, at ", runTook) .. runWhere));
			}
		}
	}
	void Mega(PlayerPawn mo)
	{
		Reach(mo, "reachWalkUnderIt", 800, 1180, 0, WALKKEY, 0);
		Reach(mo, "reachRunUnderIt", 790, 1186, 5, RUNKEY, 0);
		Reach(mo, "reachRunFromTheStairsTop", 590, 1192, 0, RUNKEY, 0);
		Reach(mo, "reachStrafeRunFromTheTop", 590, 1194, -38.66, RUNKEY, -SIDEKEY);
		Reach(mo, "reachRunFromTheSouth", 830, 1090, 100, RUNKEY, 0);
		Reach(mo, "reachSlideAlongTheWall", 810, 1180, 0, RUNKEY, SIDEKEY, 60, 9);
		Reach(mo, "reachFlung30", 780, 1186, 0, 0, 0, 30, 0, 29.9);
		Reach(mo, "reachFlung30FromTheTop", 600, 1192, 0, 0, 0, 30, 0, 29.9);
		double tx = t.user_shelftx, ty = t.user_shelfty;
		if (At()) { Bare(mo); Put(mo, TP(FX, TY(FLOOR) + 130, TZ(FX, TY(FLOOR) + 130)), 180); WalkTo(tx, ty); }
		if (Seg(60)) { Walk(mo); if (tt == 59) { Keys(); Check("takenInTAndGoneFromU", Megas() == 0 && !s.shelfPit && !s.shelfBack && !s.shelfU && !s.shelfT && mo.CountInv("BasicArmor") == 200 && mo.health == 200 && t.InT(mo.pos), Where(mo)); } }
		static const string side3[] = { "South", "Out", "North", "In" };
		for (int k = 0; k < 4; k++)
		{
			if (At()) { Put(mo, (tx + 6, TY(168), FloorAt((tx + 6, TY(168)))), 90 * k); mo.FindFloorCeiling(); }     // (his whole box in the tray)
			if (Seg(4) && tt == 3) { landAt = mo.pos; Keys(WALKKEY); }
			if (Seg(16) && tt == 15)
			{
				Keys();
				// (north of the tray T's side wall, U's north wall, is 5 away: he stays)
				Check("outOfTheTray" .. side3[k], landAt.z < t.user_shelffz - 18 && t.InT(mo.pos) && (k == 2 || mo.pos.z > landAt.z + 10), "from " .. V3(landAt) .. " to " .. Where(mo));
			}
		}
		// the other way about (by the script's touch: no foot reaches it): taken in U, gone from T
		if (At()) { Bare(mo); s.PlaceShelf(t); if (s.shelfU) s.shelfU.Touch(mo); }
		if (Seg(3) && tt == 2) Check("takenInUAndGoneFromT", Megas() == 0 && !s.shelfPit && mo.CountInv("BasicArmor") == 200, Where(mo));
		if (At()) { Bare(mo); s.PlaceShelf(t); }
	}

	// --- T's floor: to its ends, under the green corridor's mouth, up the slope at U's south end ---
	void TGo(PlayerPawn mo, string name, double x, double y, double a, int key, double fling = 0, int sd = 0)
	{
		if (At())
		{
			Put(mo, TP(x, y, TZ(x, y)), a);
			mo.FindFloorCeiling();
			if (fling > 0) mo.vel.xy = Actor.AngleToVector(a, fling);
			insWas = s.frameIns; fbWas = s.frameBacks; minZ = 1000; maxZ = -1000; seen = true;
			Keys(key, sd);
		}
		if (Seg(100))
		{
			if (sd && tt > 0 && tt % 20 == 0) side = -side;
			minZ = min(minZ, mo.pos.z);
			maxZ = max(maxZ, mo.pos.z);
			if (!t.InT(mo.pos)) seen = false;
			if (tt == 99)
			{
				Keys();
				mo.vel.xy = (0, 0);
				Check(name, seen && s.frameIns == insWas && s.frameBacks == fbWas && minZ > -0.01 && maxZ < 125 && mo.health >= 100,
					String.Format("feet %.2f..%.2f: ", minZ, maxZ) .. Where(mo));
			}
		}
	}
	void TFloor(PlayerPawn mo)
	{
		double my = TY(92);
		TGo(mo, "tOut", FX, my, 90, WALKKEY);
		TGo(mo, "tNorthUnderTheMouth", FX, my, 180, RUNKEY, 0, SIDEKEY);
		TGo(mo, "tNorthFlung", -1130, my, 180, RUNKEY, 29.9);
		TGo(mo, "tSouthUpTheSlope", FX, my, 0, WALKKEY);
		TGo(mo, "tSouthUpTheSlopeRun", FX, my, 0, RUNKEY, 0, SIDEKEY);
		TGo(mo, "tSouthUpTheSlopeFlung", -880, my, 0, RUNKEY, 29.9);
		TGo(mo, "tSouthByTheLedgesFace", -880, TY(FLOOR) + 20, 0, RUNKEY, 29.9);
		// from the slope's top back to the frame on foot
		if (At()) { Put(mo, TP(-790, my, TZ(-790, my)), 180); StartBack(mo); WalkTo(t.user_dx + FX, TY(FLOOR) + 70); caseTic = 0; }
		if (Seg(200))
		{
			Walk(mo);
			if (!walking && !caseTic) { caseTic = tt; mo.angle = 270; Keys(WALKKEY); }
			if (WatchBack(mo, "fromTheSlope")) Keys();
			if (tt == 199) Check("fromTheSlopeBackThroughTheFrame", spanEnded, Where(mo));
		}
	}

	// --- walks by corners -------------------------------------------------------------------------------------------------
	Vector2 goal;
	bool walking;
	void WalkTo(double x, double y) { goal = (x, y); walking = true; }
	void Walk(PlayerPawn mo)
	{
		if (!walking) return;
		Vector2 d = goal - mo.pos.xy;
		if (d.Length() < 8) { walking = false; Keys(); mo.vel.xy = (0, 0); return; }
		mo.angle = VectorAngle(d.x, d.y);
		Keys(WALKKEY);
	}
	// from the hole's south rim to Underhalls' room 7, and on to GREEN's place in its hall
	static const double RX[] = { 800, 660, 576, 576, 576, 576, 992, 992, 1424, 1424, 1520, 1600, 1680, 1680, 1600 };
	static const double RY[] = { 985, 985, 880, 1160, 1300, 1536, 1536, 1664, 1664, 1616, 1608, 1580, 1560, 1440, 1420 };
	const ROOM7 = 11;
	int ri;
	void Route(PlayerPawn mo, string name, int from, int to, int piece, AjarDoor carried = null)
	{
		int dir = to > from ? 1 : -1;
		if (At())
		{
			Put(mo, (RX[from], RY[from], level.PointInSector((RX[from], RY[from])).floorplane.ZatPoint((RX[from], RY[from]))), 0);
			ri = from; maxStep = 0; lastPos = mo.pos; walking = false; caseTic = 0;
		}
		if (Seg(420))
		{
			maxStep = max(maxStep, (mo.pos.xy - lastPos.xy).Length());
			lastPos = mo.pos;
			if (!walking && ri != to) { ri += dir; WalkTo(RX[ri], RY[ri]); }
			if (!walking && ri == to && !caseTic) caseTic = tt;
			Walk(mo);
			if (tt == 419)
			{
				Keys();
				Check(name, !walking && ri == to && PieceOf(mo) == piece && maxStep < 17 && mo.health > 0 && h.carried == carried,
					String.Format("there after %d tics, the longest step %.2f, corner %d; ", caseTic, maxStep, ri) .. Where(mo));
				walking = false;
			}
		}
	}
	// 8 USEs, 45 degrees apart, where he stands: the door stays in his hands
	void Use8(PlayerPawn mo, string name)
	{
		if (At()) { landAt = mo.pos; caseTic = 0; }
		if (Seg(48))
		{
			if (tt % 6 == 0) { mo.angle = 45 * (tt / 6); btn = BT_USE; }
			if (h.carried == green) caseTic++;
			if (tt == 47) Check(name, h.carried == green && caseTic == 48, String.Format("in his hands %d of 48 tics; ", caseTic) .. Where(mo));
		}
	}
	void Carry(PlayerPawn mo)
	{
		if (At())
		{
			let it = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(it.Next())) if (d.args[1] == 3) green = d;
			Put(mo, (green.pos.x, green.pos.y - 40, green.pos.z), 90);
			mo.FindFloorCeiling();
		}
		if (At()) btn = BT_USE;
		if (Seg(4) && tt == 3)
		{
			if (h.carried != green) { Info("GREEN not taken by USE there; by its own Used"); green.Used(mo); }
			Check("greenTakenInUnderhalls", h.carried == green && PieceOf(mo) == 3, Where(mo));
		}
		Route(mo, "greenCarriedIntoTheHall", RX.Size() - 1, 0, 7, green);
		Use8(mo, "greenNotPutDownInTheHall");
		FrameIn(mo, "greenIn", (FX, t.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("greenStillInHisHandsInT", h.carried == green, Where(mo));
		Use8(mo, "greenNotPutDownInT");
		BackSpan(mo, "greenBack", FX, 270, WALKKEY);
		if (At()) Check("greenStillInHisHandsInTheHall", h.carried == green && t.InU(mo.pos), Where(mo));
		if (At()) Put(mo, (992, 1536, 56), 0);
		Use8(mo, "greenNotPutDownInTheCorridor");
		if (At()) Put(mo, (1424, 1640, 0), 0);
		Use8(mo, "greenNotPutDownInThePassage");
	}

	// --- Underhalls' monsters awake, 30 s: none crosses the opening or line 302 ---
	Array<Actor> awake;
	int intruders, atMouth;
	string intruderSaid;
	void Monsters(PlayerPawn mo)
	{
		if (At())
		{
			mo.player.cheats &= ~CF_NOTARGET;
			mo.player.cheats |= CF_GODMODE;
			Put(mo, (1432, 1660, 0), 315);
			static const string kinds[] = { "DoomImp", "Demon", "HellKnight", "Cacodemon", "LostSoul", "ZombieMan", "DoomImp", "Demon", "LostSoul" };
			for (int k = 0; k < 9; k++)
			{
				class<Actor> kind = kinds[k];
				let a = Actor.Spawn(kind, (1520 + 42 * k, k % 2 ? 1560 : 1605, 0));
				if (a) awake.Push(a);
			}
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && PieceOf(a) == 3)
			{
				if (awake.Find(a) == awake.Size()) awake.Push(a);
				a.target = mo;
				if (a.SeeState) a.SetState(a.SeeState);
			}
			Info(String.Format("%d monsters awake in Underhalls", awake.Size()));
		}
		if (Seg(1050))
		{
			// in the passage's foot, seen from room 7; from 10 s on up the stair, in the green corridor, in the hall
			if (tt == 350) Put(mo, (1200, 1664, 40), 0);
			if (tt == 525) Put(mo, (992, 1536, 56), 0);
			if (tt == 700) Put(mo, (576, 900, 8), 90);
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0) continue;
				if (PieceOf(a) == 7) { intruders++; intruderSaid = a.GetClassName() .. " " .. Where(a); }
				if (a.pos.x < 1456 + 64 && a.pos.y > 1512 && a.pos.y < 1640 && PieceOf(a) == 3) atMouth++;
			}
			if (tt == 1049)
			{
				int alive = 0;
				for (int k = 0; k < awake.Size(); k++) if (awake[k] && awake[k].health > 0) alive++;
				Check("noMonsterInThePassageOrTheHall", intruders == 0 && atMouth > 0 && alive > 4,
					String.Format("30 s; %d of %d alive at the end; within 64 of the opening on %d monster-tics; in the passage or beyond %d %s", alive, awake.Size(), atMouth, intruders, intruderSaid));
			}
		}
	}

	void Mode14(PlayerPawn mo)
	{
		StartAndLedge(mo);
		HatchWork(mo);
		Company(mo);
		double ys = t.user_fy1;
		FrameIn(mo, "westWalk", (FX, ys - 40, 0), 90, 0, WALKKEY);
		FrameIn(mo, "westRun", (FX, ys - 60, 0), 90, 0, RUNKEY);
		FrameIn(mo, "westEyesUp20", (FX, ys - 40, 0), 90, -20, WALKKEY);
		FrameIn(mo, "westEyesDown20", (FX, ys - 40, 0), 90, 20, WALKKEY);
		FrameIn(mo, "westEyesDown90", (FX, ys - 40, 0), 90, 90, WALKKEY);
		// at a slant of 30, down the stair
		FrameIn(mo, "slant30", (FX - 66, ys - 45, 0), 60, 0, WALKKEY);
		// stepped in from the north side (the key a tic in 6), and over the folded leaf from the south
		FrameIn(mo, "northStepIn", (FX - 38, ys + 100, 0), 0, 0, WALKKEY, 6);
		FrameIn(mo, "northStepInEyesDown20", (FX - 38, ys + 100, 0), 0, 20, WALKKEY, 6);
		FrameIn(mo, "overTheLeaf", (FX + 50, ys + 110, 0), 180, 0, WALKKEY, 6);
		Rim(mo);
		BackSpan(mo, "backWalk", FX, 270, WALKKEY);
		BackSpan(mo, "backRun", FX, 270, RUNKEY);
		BackSpan(mo, "backWalkEyesUp20", FX, 270, WALKKEY, -20);
		BackSpan(mo, "backWalkEyesDown20", FX, 270, WALKKEY, 20);
		BackSpan(mo, "backRunEyesUp20", FX, 270, RUNKEY, -20);
		BackSpan(mo, "backRunEyesDown20", FX, 270, RUNKEY, 20);
		BackSpan(mo, "backWalkSlant20", FX - 14, 290, WALKKEY, 0, 5);
		BackSpan(mo, "backRunSlant20", FX - 14, 290, RUNKEY, 0, 5);
		if (At()) { Vector3 at = W((FX, RIM_Y(), 0)); Put(mo, (at.xy, FloorAt(at.xy)), WA(270)); }
		RoundTrip(mo, "roundTrip1");
		RoundTrip(mo, "roundTrip2");
		WalkOn(mo);
		TFloor(mo);
		Mega(mo);
		Route(mo, "fromTheHallToRoom7", 0, ROOM7, 3);
		Route(mo, "fromRoom7BackIntoTheHall", ROOM7, 0, 7);
		Carry(mo);
		Monsters(mo);
		if (At()) Done("entry26");
	}

	// === MODE 15: pictures ===============================================================================================
	Vector3 TE(double x, double y, double up = 41) { return TP(x, y, TZ(x, y) + up); }
	void ViewTo(PlayerPawn mo, string what, Vector3 eye, Vector3 to)
	{
		Vector3 d = to - eye;
		View(mo, what, eye, VectorAngle(d.x, d.y), -atan2(level.pixelstretch * d.z, d.xy.Length()) );
	}
	void Mode15(PlayerPawn mo)
	{
		double zm = t.user_fzm + 0.01, ez = FLOOR + 41, ys = t.user_fy1, ly = TY(FLOOR) + 120;
		if (ViewAt(0)) { vn = 0; View(mo, "the start's first sight: the hall, the niche, the hatch", (544, 720, LEDGE + 41), 90, 0); }
		if (ViewAt(1)) { vn = 1; View(mo, "U: from the hall's floor before the ledge, toward the niche", (590, 830, ez), 55, 0); }
		if (ViewAt(2)) { vn = 2; View(mo, "U: the hatch shut, from its west end, where he would stand", (640, 1040, FloorAt((640, 1040)) + 41), 0, 30); }
		if (ViewAt(3)) { vn = 3; View(mo, "U: the hatch shut, from beside it (north), looking down", (740, 1100, ez), 250, 45); }
		if (ViewAt(4)) { vn = 4; View(mo, "U: the hatch shut, the ring pull from close by", (672, 1040, FloorAt((672, 1040)) + 41), 0, 60); }
		if (tic == 20 + 70 * 5 - 5) hatch.Activate(mo);
		if (ViewAt(5)) { vn = 5; View(mo, "U: the hatch open, from where he opened it", (640, 1040, FloorAt((640, 1040)) + 41), 0, 30); }
		if (ViewAt(6)) { vn = 6; View(mo, "U: the hatch open, the leaf beside it, from the north", (740, 1100, ez), 260, 40); }
		if (ViewAt(7)) { vn = 7; View(mo, "U: the pit straight down from over the hole", W((FX, ys + 62, ez)), WA(90), 89); }
		FramePair(mo, 8, "eyes down, facing the wall", (FX, ys + 77, zm), 90, 90);
		FramePair(mo, 10, "eyes level, facing the wall", (FX, ys + 77, zm), 90, 0);
		FramePair(mo, 12, "facing the wall, eyes down 45, near the west end", (FX, ys + 42, zm), 90, 45);
		static const string dir[] = { "U's south", "out into the room (T's +y: U's up)", "U's north (the tray)", "at the wall, the frame" };
		for (int d = 0; d < 4; d++) if (ViewAt(14 + d)) { vn = 14 + d; View(mo, "T just out of the frame, looking " .. dir[d], TE(FX, TY(FLOOR) + 40), 90 * d, 0); }
		if (ViewAt(18)) { vn = 18; View(mo, "T: from where he lands, the tray with the megasphere beside his way", TE(FX, ly), 152, 12); }
		if (ViewAt(19)) { vn = 19; View(mo, "T: the tray from close by, looking down", TE(-1125, TY(140)), 160, 35); }
		if (ViewAt(20)) { vn = 20; ViewTo(mo, "T: the green corridor's mouth, high in the side wall", TE(-960, TY(120)), TP(-1216, TY(92), 266)); }
		if (ViewAt(21)) { vn = 21; View(mo, "T: looking up the hall", TE(FX, ly), 90, -70); }
		if (ViewAt(22)) { vn = 22; View(mo, "T: turned round, the standing frame in T's wall, the leaf beside it", TE(FX, ly + 60), 270, 0); }
		BackPair(mo, 23, "walking into the standing frame, eyes level", TP(FX, t.FramePlaneT() + 0.01, 90), 270, 0);
		BackPair(mo, 25, "into the standing frame, eyes down 30", TP(FX - 6, t.FramePlaneT() + 0.01, 110), 270, 30);
		if (ViewAt(27)) { vn = 27; Vector3 at = W((FX, RIM_Y(), 0)); View(mo, "U: where the way back leaves him, facing west", (at.xy, FloorAt(at.xy) + 41), WA(270), 0); }
		if (ViewAt(28)) { vn = 28; View(mo, "U: the open hatch and the niche from the stair", (610, 1080, FloorAt((610, 1080)) + 41), 15, 5); }
		TurnPair(mo, 29, "the niche, from the hall and in T", (700, 1140, 97), 20, -10);
		TurnPair(mo, 31, "the green corridor's mouth, from the hall and in T", (576, 1000, 97), 90, 0);
		if (ViewAt(33)) { vn = 33; View(mo, "U: the zombies on the stair", (790, 960, 97), 150, 0); }
		if (ViewAt(34)) { vn = 34; ViewTo(mo, "T: the same moment, the zombies on T's wall", TE(-960, TY(120)), lh.lobby.Turned((560, 1110, 56))); }
		TurnPair(mo, 35, "the zombies, from the hall and in T", (790, 960, 97), 150, 0);
		if (tic == 20 + 70 * 37 - 60)
		{
			let it = ThinkerIterator.Create("ZombieMan");
			Actor a;
			while (a = Actor(it.Next())) if (t.InU(a.pos) && a.health > 0) { a.DamageMobj(null, null, 1000, 'None'); break; }
		}
		TurnPair(mo, 37, "one killed, from the hall and in T", (790, 960, 97), 150, 0);
		if (ViewAt(39)) { vn = 39; View(mo, "the opening from the passage, into room 7", (1432, 1612, 41), 340, 0); }
		if (ViewAt(40)) { vn = 40; View(mo, "the opening from inside room 7", (1640, 1570, 41), 170, 0); }
		if (ViewAt(41)) { vn = 41; View(mo, "the pit itself (nobody stands there): its niche, the megasphere's picture", W(t.Pit(t.L((700, 1190, 90)))), 180, 45); }
		if (tic == 20 + 70 * 42 - 5) { if (s.shelfT) s.shelfT.Touch(mo); }
		if (ViewAt(42)) { vn = 42; View(mo, "the megasphere taken: the niche in U, empty", (700, 1140, 97), 20, -10); }
		if (ViewAt(43)) { vn = 43; View(mo, "the megasphere taken: the tray in T, empty", TE(FX, ly), 152, 12); }
		if (ViewAt(44)) Done("entry26Pictures");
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
			it = ThinkerIterator.Create("AjarSideHatch");
			hatch = AjarSideHatch(it.Next());
			lh = AjarSideLobbyHandler.Get();
			mo.player.cheats |= CF_NOTARGET;
			Check("turn", t && s && h && hatch && lh && lh.lobby, String.Format("turn %d side %d", t != null, s != null));
			if (!t || !s || !h || !hatch || !lh || !lh.lobby) { Done("entry26"); return; }
			Info("start " .. Where(mo));
		}
		cur = 2;
		if (mode == 14) Mode14(mo);
		else Mode15(mo);
		if (holding) Apply(mo);
		Drive(mo);
	}
}
