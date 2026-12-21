// The lobby on its side: the checks (tools/map_side3.py, onside_lobby.py; the moves onside.zs S5..S7, the things
// onsidelobby.zs; PLAN.md, "The lobby on its side: the design agreed, and the lab").
//   MAP=SIDE3 MODE=1 TIMEOUT=900 tools/smoke.sh     the frames, the ledge, the rail, the rounds, the door carried, the things
//   MAP=SIDE3 MODE=2 TIMEOUT=600 tools/smoke.sh     pictures (tools/smoke_SIDE3_2.cfg, a screenshot at 50 + 70 n)
// The lab's places (map coordinates, MAP02's): U the lobby x 0..512, y 0..448, the gallery y 448..576 (floor 112), the
// rail along y 448 (its gap x 224..288); A lying in the lobby's floor x 352..416, y 266.4..420; B standing in the back
// wall x 96..160, z 112..240, its recess to y 633.6 (copy B beyond). T: U's floor its wall at y TOY (3600), x as U's;
// the ledge z 106.67 over y TOY..TOY + 134.4, the rail on to TOY + 172.8 (but over the gap), T's floor z 0 from the
// ledge's face to TOY + 403.2; A in T's wall x 352..416, z 130..258 (its move caps his speed out of the wall: user_vcap); B in T's floor x 96..160, y TOY + 134.4 ..
// TOY + 288. tA the AjarSideTurn of A (yaw 0, the map's frame), tB of B (yaw 180: its local frame, tB.L).

class OnSideLobbyTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const TOY = 3600;
	const LEDGE = 106.6667;
	const K = 1.2;
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarSideLobbyHandler lh;
	AjarHandler h;
	AjarSideTurn tA, tB;
	AjarDoor red;

	bool Testing()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		return (m == 1 || m == 2) && level.mapname ~== "SIDE3";
	}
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
		if (s) s.hold = false;
	}
	string V3(Vector3 v) { return String.Format("(%.2f,%.2f,%.2f)", v.x, v.y, v.z); }

	// --- the places ---------------------------------------------------------------------------------------------------
	bool InU(Vector3 p) { return p.x > 0 && p.x < 512 && p.y > 0 && p.y < 640; }
	bool OnGallery(Vector3 p) { return InU(p) && p.y > 448 && abs(p.z - 112) < 0.01; }
	bool InT(Vector3 p) { return p.x > -800 && p.x < 1250 && p.y > TOY - 520 && p.y < TOY + 520; }
	bool OnLedge(Vector3 p) { return p.x > 0 && p.x < 512 && p.y > TOY && p.y < TOY + 134.4 + 38.4 && abs(p.z - LEDGE) < 0.01; }
	bool OnTFloor(Vector3 p) { return p.x > 0 && p.x < 512 && p.y > TOY + 134.4 && p.y < TOY + 403.2 && abs(p.z) < 0.01; }
	// in T's own room (not in one of its openings: the west hall's mouth, the upstairs hall's, the doorway overhead)
	bool InTRoom(Vector3 p) { return p.x >= 0 && p.x <= 512 && p.y >= TOY - 80 && p.y <= TOY + 403.2 && p.z < 230; }
	string Where(Actor a)
	{
		if (!a) return "gone";
		string place = InU(a.pos) ? "U" : InT(a.pos) ? "T" : "?";
		return String.Format("%s (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d", place, a.pos.x, a.pos.y, a.pos.z,
			a.angle, a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health);
	}
	bool Carrying() { return h.carried != null && h.carried == red; }

	// --- the player's controls (side22test.zs's) ------------------------------------------------------------------------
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
	void PressUse(PlayerPawn mo)
	{
		mo.player.cmd.buttons = BT_USE;
		mo.CheckUse();
		mo.player.cmd.buttons = 0;
	}

	// === the moves ======================================================================================================
	int insWas, fbWas, landTic, caseTic, spansWas, insAt;
	bool seen, spanEnded, spanXY;
	double maxStep, minZ, maxZ;
	Vector3 lastPos, landAt;
	string spanSaid;
	bool outOfRoom;                 // (any tic in T outside T's own room: an opening entered)
	string outSaid;
	void WatchRoom(PlayerPawn mo)
	{
		if (InT(mo.pos) && !InTRoom(mo.pos) && !outOfRoom) { outOfRoom = true; outSaid = String.Format("tic %d: ", tic) .. Where(mo); }
	}
	string Eye3(Vector3 e, double a, double p, double r) { return V3(e) .. String.Format(" a%.2f p%.2f r%.2f", a, p, r); }
	// the move's exactness in t's local frame: P (or its inverse) of the eye, the view turned, the speed turned
	void MoveExact(AjarSideTurn t, string name, bool back)
	{
		Vector3 pe = t.L(s.preEye), qe = t.L(s.postEye);
		Vector3 want = back ? t.FrameU(pe) : t.FrameT(pe);
		Check(name .. "EyeKept", (qe - want).Length() < 0.01, "eye (local) " .. V3(qe) .. ", P" .. (back ? "'s inverse" : "") .. " of it " .. V3(want));
		Vector3 fu = AjarSide.SFwd(t.LA(s.preAngle), s.prePitch), uu = AjarSide.SUp(t.LA(s.preAngle), s.prePitch, s.preRoll);
		Vector3 ft = AjarSide.SFwd(t.LA(s.postAngle), s.postPitch), ut = AjarSide.SUp(t.LA(s.postAngle), s.postPitch, s.postRoll);
		double ef = (ft - (back ? t.TurnD(fu) : t.BackD(fu))).Length(), eu = (ut - (back ? t.TurnD(uu) : t.BackD(uu))).Length();
		Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("forward off by %.4f, up by %.4f", ef, eu));
		Vector3 pv = t.LV(s.preVel), qv = t.LV(s.postVel);
		Vector3 wv = back ? t.TurnV(pv) : t.CapOut(t.BackV(pv));
		Check(name .. "SpeedTurned", (qv - wv).Length() < 0.01 && (back ? qv.z > 0 : qv.y > 1), "before " .. V3(pv) .. ", after " .. V3(qv) .. " (local)");
	}
	// in the standing frame's recess, just come out: A's in T's wall, B's in the back wall
	bool InStanding(AjarSideTurn t, Actor a)
	{
		Vector2 l = t.L2(a.pos.xy);
		return l.x > t.user_fx1 + t.user_dx && l.x < t.user_fx2 + t.user_dx && l.y > t.FramePlaneT() - 1 && l.y < t.user_oy + 1;
	}
	// into a lying frame from `start` (t's local frame), facing local a, eyes `pitch`, with `key` (tap: in steps): the
	// move once, exact, then where he lands (B: on the gallery, A: on the ledge), unharmed, not stuck
	void FrameIn(PlayerPawn mo, AjarSideTurn t, string name, Vector3 start, double a, double pitch, int key, int tap = 0)
	{
		bool isB = t == tB;
		if (At())
		{
			Put(mo, t.L(start), t.LA(a), pitch);
			insWas = s.frameIns; fbWas = s.frameBacks; seen = false; landTic = 0;
			Keys(key);
			caseTic = tic;
		}
		if (Seg(160))
		{
			WatchRoom(mo);
			if (tap && !seen) Keys(tt % tap == 0 && abs(mo.pos.z - mo.floorz) < 0.5 ? key : 0);
			if (!seen && s.frameIns == insWas + 1)
			{
				seen = true;
				Keys();
				Info(String.Format("%s: moved %d tics after the start; before: eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
					.. " speed " .. V3(s.preVel) .. "; after: eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
				Check(name .. "Moved", InStanding(t, mo), "in the standing frame's recess: " .. Where(mo));
				MoveExact(t, name, false);
			}
			if (seen && !landTic && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0 && (isB || mo.vel.xy.Length() < 0.001))
			{
				landTic = level.maptime;
				bool ok = isB ? OnGallery(mo.pos) && mo.pos.y > 448 + 16 - 0.01 : OnLedge(mo.pos) && mo.pos.y <= TOY + 96;
				if (!isB) Info(String.Format("%s: carried off the sill %d tics so far", name, lh.pushed));
				Check(name .. (isB ? "Landed" : "AtRestOnTheLedge"), landTic - s.frameInTic < (isB ? 70 : 105) && ok, String.Format("%d tics after the move, on floorz %.2f %s: ",
					landTic - s.frameInTic, mo.floorz, isB ? "(the gallery)" : "(the ledge, within 96 of T's wall)") .. Where(mo));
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
		// not stuck: a short step along the wall (east), his speed then taken
		if (At()) { mo.angle = 0; mo.pitch = 0; Keys(WALKKEY); landAt = mo.pos; }
		if (Seg(8) && tt == 7)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check(name .. "NotStuck", (mo.pos.xy - landAt.xy).Length() > 8 && (isB ? OnGallery(mo.pos) : OnLedge(mo.pos)), "from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	// the way back (S6) into t's standing frame: P's inverse exact on its tic, the span to the rim (A: in U's floor,
	// south of the hole; B: in T's floor, beyond the hole's far end), facing away from the hole
	bool WatchBack(PlayerPawn mo, AjarSideTurn t, string name)
	{
		if (!seen && s.frameBacks == fbWas + 1)
		{
			seen = true;
			Info(String.Format("%s: back %d tics after the start; before: eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
				.. " speed " .. V3(s.preVel) .. "; after: eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
			Check(name .. "Once", s.frameBackTic == level.maptime - 1 && s.spans == spansWas + 1, String.Format("the move %d tics ago, spans %d (were %d)", level.maptime - s.frameBackTic, s.spans, spansWas));
			Check(name .. "InTheHole", t.InFrameU(t.L2(mo.pos.xy)), Where(mo));
			MoveExact(t, name, true);
			spanXY = true; spanSaid = "";
			insAt = s.frameIns;
			return false;
		}
		if (seen && !spanEnded)
		{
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
				Vector3 pe = t.L(s.preEye);
				double wx = clamp(pe.x - t.user_dx, t.user_fx1 + 16, t.user_fx2 - 16);
				Vector3 l = t.L(mo.pos);
				Check(name .. "KeysDidNotMoveHim", spanXY, spanSaid);
				Check(name .. "NoMoveInDuringSpan", s.frameIns == insAt, String.Format("ins %d (were %d)", s.frameIns, insAt));
				Check(name .. "AtTheRim", abs(l.x - wx) < 0.01 && abs(l.y - (t.user_fy1 - AjarSide.SPAN_RIM)) < 0.01 && abs(mo.pos.z) < 0.01
					&& (t == tB ? OnTFloor(mo.pos) : InU(mo.pos)),
					String.Format("%d tics after the move; want local (%.2f,%.2f,0): ", level.maptime - s.frameBackTic, wx, t.user_fy1 - AjarSide.SPAN_RIM) .. Where(mo));
				Check(name .. "FacingAway", abs(Actor.DeltaAngle(mo.angle, t.LA(AjarSide.SPAN_FACE))) < 0.01 && abs(mo.pitch) < 0.01 && abs(mo.roll) < 0.01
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
	// then 70 tics standing, a turn on the spot, a step on away from the hole
	void Stand(PlayerPawn mo, AjarSideTurn t, string name, double turn = 0)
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
		if (At()) { mo.angle = t.LA(AjarSide.SPAN_FACE); mo.pitch = 0; Keys(WALKKEY); }
		if (Seg(20) && tt == 19)
		{
			Keys();
			Check(name .. "NotStuck", (mo.pos - landAt).Length() > 8 && abs(mo.pos.z - landAt.z) < 0.01 && s.frameIns == insWas,
				"walked on away from the hole from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void BackSpan(PlayerPawn mo, AjarSideTurn t, string name, Vector3 start, double a, int key, double pitch = 0, double turn = 0)
	{
		if (At())
		{
			Put(mo, start, a, pitch);
			StartBack(mo);
			Keys(key);
		}
		if (Seg(150))
		{
			WatchRoom(mo);
			WatchBack(mo, t, name);
			if (tt == 149) Check(name .. "Done", spanEnded, Where(mo));
		}
		Stand(mo, t, name, turn);
	}

	// --- the ledge, the rail, the gap ---------------------------------------------------------------------------------
	// walked from `start` facing a for n tics: he ends at `endZ` unharmed, never lower, never higher than he started;
	// `over`: a y he must pass while still at the start's height (the rail holds him there)
	void Walk(PlayerPawn mo, string name, Vector3 start, double a, int n, int key, double endZ, double over = 0)
	{
		if (At()) { Put(mo, start, a); minZ = 1e9; maxZ = -1e9; seen = over == 0; insWas = s.frameIns; fbWas = s.frameBacks; Keys(key); }
		if (Seg(n))
		{
			WatchRoom(mo);
			minZ = min(minZ, mo.pos.z);
			maxZ = max(maxZ, mo.pos.z);
			// (-1: off the gallery; he stops where he lands: what follows on the lobby's floor is not the gap's)
			if (endZ < -0.5 && fwd && mo.pos.z < 56 && mo.pos.z <= mo.floorz + 0.01) { Keys(); mo.vel.xy = (0, 0); }
			if (over && !seen && mo.pos.y > over && abs(mo.pos.z - start.z) < 0.01) seen = true;
			if (tt == n - 1)
			{
				Keys();
				bool either = endZ < -0.5;      // (-1: the gallery or the lobby's floor, never lower)
				if (either) endZ = mo.pos.z > 56 ? 112 : 0;
				Check(name, abs(mo.pos.z - endZ) < 0.01 && minZ > (either ? 0 : endZ) - 0.01 && maxZ < start.z + 0.01 && seen && mo.health == 100
					&& s.frameIns == insWas && s.frameBacks == fbWas,
					String.Format("lowest %.2f, highest %.2f%s: ", minZ, maxZ, over ? String.Format(", held at %.1f past y %.1f: %d", start.z, over, seen) : "") .. Where(mo));
			}
		}
	}

	// a run off the gap aslant into A (the session's decision, 2026-12-21: A is a hole in the floor, who runs into it goes
	// through it as by any other entry): a move into T; the run key let go at once (hold 0) or held `hold` tics more, he
	// is carried from the sill onto the ledge and comes to rest there within 96 of T's wall; then he walks back through A
	int holdAt;
	void GapIntoA(PlayerPawn mo, string name, Vector3 start, double a, int hold)
	{
		if (At()) { Put(mo, start, a); insWas = s.frameIns; seen = false; landTic = 0; holdAt = 0; Keys(RUNKEY); }
		if (Seg(400))
		{
			if (!seen && s.frameIns == insWas + 1)
			{
				seen = true;
				holdAt = tic + hold;
				Check(name .. "Moved", InStanding(tA, mo), Where(mo));
			}
			if (seen && tic >= holdAt && fwd) Keys();
			if (seen && !fwd && !landTic && tic > holdAt + 1 && mo.pos.z <= mo.floorz + 0.01 && mo.vel.xy.Length() < 0.001)
			{
				landTic = tic;
				Check(name .. "AtRestOnTheLedge", OnLedge(mo.pos) && mo.pos.y <= TOY + 96, String.Format("%d tics after the move, %d after the keys let go: ",
					level.maptime - s.frameInTic, tic - holdAt) .. Where(mo));
			}
			if (tt == 399 && !landTic) Check(name .. "AtRestOnTheLedge", false, String.Format("moved %d; never at rest: ", seen) .. Where(mo));
		}
		// back through A: he faces T's wall and walks in
		if (At())
		{
			Vector2 d = ((tA.user_fx1 + tA.user_fx2) / 2 - mo.pos.x, TOY - 40 - mo.pos.y);
			mo.angle = VectorAngle(d.x, d.y); mo.pitch = 0;
			fbWas = s.frameBacks; spanEnded = false;
			Keys(WALKKEY);
		}
		if (Seg(220))
		{
			if (!spanEnded && s.frameBacks == fbWas + 1 && s.spanLeft == 0 && s.spanEndTic == level.maptime - 1)
			{
				spanEnded = true;
				Keys();
				Check(name .. "ThenBackThroughA", InU(mo.pos) && abs(mo.pos.z) < 0.01 && mo.health == 100, Where(mo));
			}
			if (tt == 219 && !spanEnded) Check(name .. "ThenBackThroughA", false, String.Format("backs %d (were %d): ", s.frameBacks, fbWas) .. Where(mo));
		}
	}

	// --- a round: the lobby, A, the ledge, the gap, B, the gallery, the gap -----------------------------------------------
	int stage, stageTic;
	void Steer(PlayerPawn mo, Vector2 at, int key = WALKKEY)
	{
		Vector2 d = at - mo.pos.xy;
		mo.angle = VectorAngle(d.x, d.y);
		mo.pitch = 0;
		Keys(key);
	}
	void Round(PlayerPawn mo, string name, bool put)
	{
		if (At())
		{
			if (put) Put(mo, (384, 200, 0), 90);
			stage = 0; stageTic = tic;
			insWas = s.frameIns; fbWas = s.frameBacks;
			Keys(WALKKEY);
		}
		if (Seg(900))
		{
			WatchRoom(mo);
			mo.A_SetHealth(100);
			if (stage == 0)                                 // to A's south end
			{
				Steer(mo, (384, 220));
				if ((mo.pos.xy - (384, 220)).Length() < 8) { stage = 10; mo.vel.xy = (0, 0); }
			}
			else if (stage == 10)                           // north into A
			{
				Steer(mo, (384, 500));
				if (s.frameIns == insWas + 1) { stage = 1; stageTic = tic; Keys(); }
			}
			else if (stage == 1)                            // at rest on the ledge: along it to the gap
			{
				if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0 && mo.vel.xy.Length() < 0.001 && OnLedge(mo.pos)) stage = 8;
			}
			else if (stage == 8)
			{
				Steer(mo, (256, TOY + 80));
				if ((mo.pos.xy - (256, TOY + 80)).Length() < 8) { stage = 9; Keys(); mo.vel.xy = (0, 0); }
			}
			else if (stage == 9)                            // off at the gap
			{
				if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
				{
					if (OnTFloor(mo.pos)) { stage = 2; stageTic = tic; Check(name .. "OffTheLedgeAtTheGap", true, Where(mo)); }
					else Steer(mo, (256, TOY + 300));
				}
			}
			else if (stage == 2)                            // over to beyond B's far end
			{
				Steer(mo, (128, TOY + 340));
				if ((mo.pos.xy - (128, TOY + 340)).Length() < 8) { stage = 3; stageTic = tic; insWas = s.frameIns; }
			}
			else if (stage == 3)                            // into B toward the ledge
			{
				Steer(mo, (128, TOY));
				if (s.frameIns == insWas + 1) { stage = 4; stageTic = tic; Keys(); }
			}
			else if (stage == 4)                            // out on the gallery: to the gap
			{
				if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
				{
					if (OnGallery(mo.pos) && (mo.pos.xy - (256, 500)).Length() > 8) Steer(mo, (256, 500));
					else { stage = 5; stageTic = tic; Check(name .. "OutOnTheGallery", OnGallery(mo.pos), Where(mo)); }
				}
			}
			else if (stage == 5)                            // down through the gap
			{
				Steer(mo, (256, 300));
				if (InU(mo.pos) && abs(mo.pos.z) < 0.01 && mo.pos.y < 440) { stage = 6; stageTic = tic; Keys(); }
			}
			if (stage == 6 && mo.pos.z <= mo.floorz + 0.01)
			{
				Check(name, s.frameIns == insWas + 1 && mo.health == 100, String.Format("%d tics; ", tt) .. Where(mo));
				stage = 7;
			}
			if (tt == 899 && stage != 7) Check(name, false, String.Format("stuck at stage %d (%d tics in it): ", stage, tic - stageTic) .. Where(mo));
		}
	}

	// --- the door carried through both frames -------------------------------------------------------------------------
	void UseAround(PlayerPawn mo, string name)
	{
		int took = 0;
		for (int k = 0; k < 8; k++)
		{
			mo.angle = 45 * k;
			mo.pitch = k % 2 ? 60 : 0;
			PressUse(mo);
			if (!Carrying()) took++;
		}
		mo.pitch = 0;
		Check(name, took == 0 && Carrying(), String.Format("%d presses of USE took it; %s", took, h.carried ? h.carried.Label() : "empty hands") .. "; " .. Where(mo));
	}
	void Carry(PlayerPawn mo)
	{
		if (At())
		{
			Put(mo, (176 + 40, -200, 0), 180);
			PressUse(mo);
		}
		if (At()) Check("carryTookTheDoor", Carrying(), h.said);
		FrameIn(mo, tA, "carryA", ((tA.user_fx1 + tA.user_fx2) / 2, tA.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("carryStillInHandsOnTheLedge", Carrying() && InT(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceOnTheLedge");
		BackSpan(mo, tA, "carryABack", ((tA.user_fx1 + tA.user_fx2) / 2, TOY + 60, LEDGE), 270, WALKKEY);
		if (At()) Check("carryStillInHandsBackInU", Carrying() && InU(mo.pos), Where(mo));
		FrameIn(mo, tB, "carryB", (128, tB.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("carryStillInHandsOnTheGallery", Carrying() && OnGallery(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceOnTheGallery");
		BackSpan(mo, tB, "carryBBack", (128, 576 - 60, 112), 90, WALKKEY);
		if (At()) Check("carryStillInHandsOnTFloor", Carrying() && OnTFloor(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceOnTFloor");
		Walk(mo, "carryDownTheGap", (256, 540, 112), 270, 40, WALKKEY, 0);
		if (At()) Check("carryStillInHandsAtTheEnd", Carrying(), Where(mo));
	}

	// === MODE 1 =========================================================================================================
	Actor imp, body, baron;
	AjarSideTwin impTwin;
	int twinOff, frameOff, impSteps, missiles;
	double twinErr;
	Inventory keyU;
	AjarSideTwin TwinOf(Actor a)
	{
		for (int i = 0; i < lh.twins.Size(); i++) if (lh.twins[i] && lh.twins[i].src == a) return lh.twins[i];
		return null;
	}
	Inventory PairOf(Inventory u)
	{
		for (int i = 0; i < lh.pu.Size(); i++) if (lh.pu[i] == u) return lh.pt[i];
		return null;
	}
	void Mode1(PlayerPawn mo)
	{
		// into the lobby on foot: nothing turns
		if (At()) { Put(mo, (256, -100, 0), 90); insWas = s.frameIns; Keys(WALKKEY); lastPos = mo.pos; maxStep = 0; seen = false; }
		if (Seg(60))
		{
			maxStep = max(maxStep, (mo.pos.xy - lastPos.xy).Length());
			lastPos = mo.pos;
			if (!seen && mo.pos.y > 100)
			{
				seen = true;
				Keys();
				mo.vel = (0, 0, 0);
				Check("lobbyTurnsNothing", s.frameIns == insWas && InU(mo.pos) && abs(mo.pos.z) < 0.01 && abs(mo.roll) < 0.01
					&& maxStep <= 8.5, String.Format("%d tics, the most in a tic %.2f; ", tt, maxStep) .. Where(mo));
			}
			if (tt == 59) Check("lobbyWalkedIn", seen, Where(mo));
		}
		// A from its south end
		double ys = tA.user_fy1, ax = (tA.user_fx1 + tA.user_fx2) / 2;
		FrameIn(mo, tA, "aWalk", (ax, ys - 40, 0), 90, 0, WALKKEY);
		FrameIn(mo, tA, "aRun", (ax, ys - 60, 0), 90, 0, RUNKEY);
		FrameIn(mo, tA, "aEyesUp20", (ax, ys - 40, 0), 90, -20, WALKKEY);
		FrameIn(mo, tA, "aEyesDown20", (ax, ys - 40, 0), 90, 20, WALKKEY);
		FrameIn(mo, tA, "aEyesDown90", (ax, ys - 40, 0), 90, 90, WALKKEY);
		FrameIn(mo, tA, "aRunEyesDown90", (ax, ys - 60, 0), 90, 90, RUNKEY);
		FrameIn(mo, tA, "aRunEyesUp20", (ax, ys - 60, 0), 90, -20, RUNKEY);
		FrameIn(mo, tA, "aSlant30", (ax + 84, ys - 45.4, 0), 120, 0, WALKKEY);
		FrameIn(mo, tA, "aSlant30West", (ax - 84, ys - 45.4, 0), 60, 0, WALKKEY);
		FrameIn(mo, tA, "aSideStepIn", (ax + 50, ys + 91.6, 0), 180, 0, WALKKEY, 6);
		FrameIn(mo, tA, "aSideStepInEyesDown20", (ax + 50, ys + 91.6, 0), 180, 20, WALKKEY, 6);
		FrameIn(mo, tA, "aSideStepInRun", (ax - 50, ys + 91.6, 0), 0, 0, RUNKEY, 6);
		// back through A from the ledge (the lab's eight cases)
		Vector3 lp = (ax, TOY + 60, LEDGE);
		BackSpan(mo, tA, "aBackWalk", lp, 270, WALKKEY);
		BackSpan(mo, tA, "aBackRun", lp, 270, RUNKEY);
		BackSpan(mo, tA, "aBackWalkEyesUp20", lp, 270, WALKKEY, -20);
		BackSpan(mo, tA, "aBackWalkEyesDown20", lp, 270, WALKKEY, 20);
		BackSpan(mo, tA, "aBackRunEyesUp20", lp, 270, RUNKEY, -20);
		BackSpan(mo, tA, "aBackRunEyesDown20", lp, 270, RUNKEY, 20);
		BackSpan(mo, tA, "aBackWalkSlant20", (ax - 16, TOY + 60, LEDGE), 290, WALKKEY, 0, 5);
		BackSpan(mo, tA, "aBackRunSlant20", (ax - 16, TOY + 60, LEDGE), 290, RUNKEY, 0, 5);
		// the ledge, the rail, the gap
		Walk(mo, "offTheLedgeAtTheGap", (256, TOY + 60, LEDGE), 90, 60, WALKKEY, 0);
		Walk(mo, "offTheLedgeAtTheGapRun", (256, TOY + 60, LEDGE), 90, 40, RUNKEY, 0);
		Walk(mo, "railHoldsHimThenOff", (400, TOY + 60, LEDGE), 90, 60, WALKKEY, 0, TOY + 134.4 + 16);
		Walk(mo, "railHoldsHimThenOffRun", (60, TOY + 60, LEDGE), 90, 40, RUNKEY, 0, TOY + 134.4 + 16);
		Walk(mo, "ledgeNotClimbedWalk", (400, TOY + 260, 0), 270, 60, WALKKEY, 0);
		Walk(mo, "ledgeNotClimbedRun", (400, TOY + 300, 0), 270, 60, RUNKEY, 0);
		Walk(mo, "ledgeNotClimbedAtTheGap", (256, TOY + 300, 0), 270, 60, RUNKEY, 0);
		Walk(mo, "ledgeNotClimbedBesideB", (200, TOY + 300, 0), 270, 60, RUNKEY, 0);
		// B lying in T's floor (local frame: entered from its far end fy1, toward the ledge)
		double yb = tB.user_fy1;
		double bx = (tB.user_fx1 + tB.user_fx2) / 2;
		FrameIn(mo, tB, "bWalk", (bx, yb - 40, 0), 90, 0, WALKKEY);
		FrameIn(mo, tB, "bRun", (bx, yb - 60, 0), 90, 0, RUNKEY);
		FrameIn(mo, tB, "bEyesUp20", (bx, yb - 40, 0), 90, -20, WALKKEY);
		FrameIn(mo, tB, "bEyesDown20", (bx, yb - 40, 0), 90, 20, WALKKEY);
		FrameIn(mo, tB, "bEyesDown90", (bx, yb - 40, 0), 90, 90, WALKKEY);
		FrameIn(mo, tB, "bSlant30", (bx + 84, yb - 45.4, 0), 120, 0, WALKKEY);
		FrameIn(mo, tB, "bSideStepIn", (bx + 50, yb + 91.6, 0), 180, 0, WALKKEY, 6);
		FrameIn(mo, tB, "bRunEyesDown90", (bx, yb - 60, 0), 90, 90, RUNKEY);
		// back through B from the gallery
		Vector3 gp = (128, 576 - 60, 112);
		BackSpan(mo, tB, "bBackWalk", gp, 90, WALKKEY);
		BackSpan(mo, tB, "bBackRun", gp, 90, RUNKEY);
		BackSpan(mo, tB, "bBackWalkEyesUp20", gp, 90, WALKKEY, -20);
		BackSpan(mo, tB, "bBackWalkEyesDown20", gp, 90, WALKKEY, 20);
		BackSpan(mo, tB, "bBackRunEyesUp20", gp, 90, RUNKEY, -20);
		BackSpan(mo, tB, "bBackRunEyesDown20", gp, 90, RUNKEY, 20);
		BackSpan(mo, tB, "bBackWalkSlant20", (112, 576 - 60, 112), 70, WALKKEY, 0, 5);
		BackSpan(mo, tB, "bBackRunSlant20", (112, 576 - 60, 112), 70, RUNKEY, 0, 5);
		// down through the gap
		Walk(mo, "downTheGap", (256, 540, 112), 270, 60, WALKKEY, 0);
		Walk(mo, "downTheGapRun", (256, 540, 112), 270, 40, RUNKEY, 0);
		// nothing on the gallery or at the gap lets him fall into A: the rail over A holds him; off the gap aslant toward
		// A, walking and running, he lands on the lobby's floor
		Walk(mo, "railOverAHoldsHim", (384, 540, 112), 270, 40, RUNKEY, 112);
		Walk(mo, "railOverAHoldsHimWalk", (384, 540, 112), 270, 50, WALKKEY, 112);
		for (int g = 0; g < 6; g++)
		{
			double ga = 270 + 10 + 10 * g;
			double gx = 272 - 24 * cos(ga), gy = 448 - 24 * sin(ga);
			Vector3 gs = (gx, gy, 112);
			int gd = 10 + 10 * g;
			string nr = String.Format("gapAslant%dRunNotIntoA", gd), nw = String.Format("gapAslant%dWalkNotIntoA", gd);
			if (gd == 50) { GapIntoA(mo, "gapAslant50RunIntoA", gs, ga, 0); GapIntoA(mo, "gapAslant50RunIntoAHeld3s", gs, ga, 105); }
			else Walk(mo, nr, gs, ga, 60, RUNKEY, -1.0);
			Walk(mo, nw, gs, ga, 70, WALKKEY, -1.0);
		}
		// the whole round twice
		Round(mo, "round1", true);
		Round(mo, "round2", false);
		if (At()) Check("noOpeningOfTEntered", !outOfRoom, outOfRoom ? outSaid : "every tic in T in its own room");
		Carry(mo);
		Things(mo);
		if (At()) Done("side3");
	}

	// the things: twins and pairs
	void Things(PlayerPawn mo)
	{
		if (At())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (a.GetClass() == "DoomImp" && a.health > 0 && InU(a.pos)) imp = a;
				if (a is "DeadDoomImp" && InU(a.pos)) body = a;
			}
			Check("thingsInU", imp && body, String.Format("imp %d body %d", imp != null, body != null));
			Check("thingsHaveTwins", imp && TwinOf(imp) && body && TwinOf(body), String.Format("twins %d (made %d), pairs %d", lh.twins.Size(), lh.madeTwins, lh.pu.Size()));
			int fixedN = 0;
			for (int i = 0; i < lh.twins.Size(); i++) if (lh.twins[i] && lh.twins[i].fixed) fixedN++;
			Check("fixedThingsHaveTwins", fixedN >= 6, String.Format("%d fixed things twinned", fixedN));
			if (body)
			{
				let bt = TwinOf(body);
				Vector3 want = lh.lobby.Turned(body.pos);
				Check("bodyTwinAtItsPlace", bt && (bt.pos - want).Length() < 0.01 && bt.sprite == body.sprite && bt.frame == body.frame,
					bt ? V3(bt.pos) .. " want " .. V3(want) : "none");
			}
			// the imp wakes, he in U by the doorway, unhurt
			mo.player.cheats |= CF_GODMODE;
			mo.player.cheats &= ~CF_NOTARGET;
			Put(mo, (256, 40, 0), 90);
			if (imp) { imp.target = mo; imp.SetState(imp.SeeState); }
			twinOff = frameOff = impSteps = 0; twinErr = 0;
			lastPos = imp ? imp.pos : (0, 0, 0);
		}
		if (Seg(140))
		{
			mo.A_SetHealth(100);
			impTwin = imp ? TwinOf(imp) : null;
			if (imp && impTwin)
			{
				double e = (impTwin.pos - lh.lobby.Turned(imp.pos)).Length();
				twinErr = max(twinErr, e);
				if (e > 0.01) twinOff++;
				if (impTwin.sprite != imp.sprite || impTwin.frame != imp.frame) frameOff++;
				if ((imp.pos.xy - lastPos.xy).Length() > 0.01) impSteps++;
				lastPos = imp.pos;
			}
			if (tt == 139)
				Check("impTwinFollows", imp && impTwin && twinOff == 0 && frameOff == 0 && impSteps > 10,
					String.Format("140 tics: the twin off its place %d (most %.3f), its picture off %d; the imp moved in %d tics; imp ", twinOff, twinErr, frameOff, impSteps) .. Where(imp));
		}
		// from T: nothing of U targets him, no shot of his hurts a monster of U
		if (At())
		{
			Put(mo, (300, TOY + 300, 0), 90);
			missiles = 0;
			if (imp) imp.target = mo;
		}
		if (Seg(140))
		{
			mo.A_SetHealth(100);
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bMissile && a.target && a.target.bIsMonster && InU(a.target.pos) && a.GetAge() <= 1) missiles++;
			if (tt == 10 && imp && TwinOf(imp))
			{
				let tw = TwinOf(imp);
				int hp = imp.health;
				Vector3 eye = (mo.pos.xy, mo.player.viewz);
				Vector3 d = tw.feet - eye;
				mo.angle = VectorAngle(d.x, d.y);
				mo.pitch = -atan2(d.z, d.xy.Length());
				for (int k = 0; k < 5; k++) mo.LineAttack(mo.angle, 2048, mo.pitch, 20, 'Hitscan', "BulletPuff");
				Check("shotsInTHurtNothingOfU", imp.health == hp, String.Format("the imp's health %d (was %d)", imp.health, hp));
			}
			if (tt == 139)
				Check("nothingOfUTargetsHim", (!imp || imp.target != mo) && missiles == 0, String.Format("imp's target %s, missiles from U %d, quieted %d",
					imp && imp.target ? imp.target.GetClassName() : 'none', missiles, lh.quieted));
		}
		// the imp killed in U: its twin dies with it
		if (At()) { Put(mo, (256, 40, 0), 90); if (imp) imp.DamageMobj(null, null, 1000, 'None'); frameOff = 0; }
		if (Seg(70))
		{
			impTwin = imp ? TwinOf(imp) : null;
			if (imp && impTwin && (impTwin.sprite != imp.sprite || impTwin.frame != imp.frame)) frameOff++;
			if (tt == 69)
				Check("impTwinDies", imp && imp.health <= 0 && impTwin && frameOff == 0 && (impTwin.pos - lh.lobby.Turned(imp.pos)).Length() < 0.01,
					String.Format("pictures off %d; ", frameOff) .. (impTwin ? "twin " .. V3(impTwin.pos) : "no twin"));
		}
		// a baron made on the gallery after the map began has a twin; killed, a key falls where it dies: its pair
		if (At()) baron = Actor.Spawn("BaronOfHell", (300, 548, 112));
		if (At()) Check("baronHasATwin", baron && TwinOf(baron) && TwinOf(baron).sprite == baron.sprite, baron ? Where(baron) : "none");
		if (At())
		{
			if (baron) baron.DamageMobj(null, null, 10000, 'None');
			keyU = Inventory(Actor.Spawn("AjarKey1", (baron ? baron.pos.xy : (300, 548), 112 + 32)));
			if (keyU) keyU.vel = (0, 0, 5);
		}
		if (Seg(70) && tt == 69)
		{
			let kt = keyU ? PairOf(keyU) : null;
			Check("droppedKeyHasAPair", keyU && kt && OnGallery(keyU.pos) && (kt.pos - lh.PairPlace(keyU)).Length() < 0.01,
				keyU ? "key " .. V3(keyU.pos) .. (kt ? " pair " .. V3(kt.pos) : " no pair") : "no key");
			// taken in T: he walks to it along T's floor below the ledge's face
			if (kt) Put(mo, (kt.pos.x + 60, TOY + 134.4 + 17, 0), 180);
			Info("the key's pair in T " .. (kt ? V3(kt.pos) : "none") .. ", he " .. Where(mo));
			Keys(WALKKEY);
		}
		if (Seg(25) && tt == 24)
		{
			Keys();
			Check("keyTakenInTGoneInU", mo.CountInv("AjarKey1") > 0 && !keyU, String.Format("he has %d; the key in U %s", mo.CountInv("AjarKey1"), keyU ? V3(keyU.pos) : "gone"));
			mo.TakeInventory("AjarKey1", 1);
			keyU = Inventory(Actor.Spawn("AjarKey1", (330, 500, 150)));
			if (keyU) keyU.vel = (0, 0, 3);
		}
		if (Seg(50) && tt == 49)
		{
			Check("secondKeyHasAPair", keyU && PairOf(keyU), keyU ? V3(keyU.pos) : "no key");
			if (keyU) Put(mo, (keyU.pos.x + 60, keyU.pos.y, 112), 180);
			Keys(WALKKEY);
		}
		if (Seg(25) && tt == 24)
		{
			Keys();
			int left = 0;
			let it = ThinkerIterator.Create("AjarKey1");
			Actor a;
			while (a = Actor(it.Next())) if (!Inventory(a).Owner) left++;
			Check("keyTakenInUGoneInT", mo.CountInv("AjarKey1") > 0 && left == 0, String.Format("he has %d; keys left lying %d", mo.CountInv("AjarKey1"), left));
		}
		// the stimpack on the gallery: its pair on the ledge's face near T's floor, taken there
		if (At())
		{
			Inventory su = null, st = null;
			for (int i = 0; i < lh.pu.Size(); i++) if (lh.pu[i] is "Stimpack") { su = lh.pu[i]; st = lh.pt[i]; }
			Check("stimpackHasAPair", su && st && st.pos.z < 30, st ? "U " .. V3(su.pos) .. " T " .. V3(st.pos) : "none");
			if (st) Put(mo, (st.pos.x + 60, TOY + 134.4 + 17, 0), 180);
			mo.A_SetHealth(50);
			Keys(WALKKEY);
		}
		if (Seg(25) && tt == 24)
		{
			Keys();
			int left = 0;
			let it = ThinkerIterator.Create("Stimpack");
			Actor a;
			while (a = Actor(it.Next())) if (!Inventory(a).Owner) left++;
			Check("stimpackTakenInTGoneInU", mo.health > 50 && left == 0, String.Format("health %d, stimpacks left %d", mo.health, left));
			mo.player.cheats &= ~CF_GODMODE;
		}
	}

	// === MODE 2: pictures ===============================================================================================
	int vn;
	void View(PlayerPawn mo, string what, Vector3 eye, double a, double p, double r = 0)
	{
		Info(String.Format("view %d: %s; eye %s a%.2f p%.2f r%.2f", vn, what, V3(eye), a, p, r));
		Hold(mo, eye, a, p, r);
	}
	void ViewTo(PlayerPawn mo, string what, Vector3 eye, Vector3 at)
	{
		Vector3 d = at - eye;
		View(mo, what, eye, VectorAngle(d.x, d.y), -atan2(d.z, d.xy.Length()));
	}
	bool ViewAt(int n) { return tic == 20 + 70 * n; }
	void Pair(string what, int a, int b) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST pair %s %d %d", what, a, b); }
	// the tic before a move (eye in t's local frame) and the tic of it
	void FramePair(PlayerPawn mo, AjarSideTurn t, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (in the hole just over the move's plane)", t.L(eye), t.LA(a), p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.FrameView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. ": the tic of the move (out of the standing frame)", t.L(s.rEye), t.LA(s.rView.x), s.rView.y, s.rView.z);
			Pair("in: " .. what, n, n + 1);
		}
	}
	void BackPair(PlayerPawn mo, AjarSideTurn t, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (in the standing frame just short of its plane)", t.L(eye), t.LA(a), p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.FrameBackView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. ": the tic of the move (in the lying frame)", t.L(s.rEye), t.LA(s.rView.x), s.rView.y, s.rView.z);
			Pair("back: " .. what, n, n + 1);
		}
	}
	// t's standing frame, in its local frame: x, the plane's y + dy, z
	Vector3 SL(AjarSideTurn t, double x, double dy, double z) { return (t.user_dx + x, t.FramePlaneT() + dy, z); }
	void Mode2(PlayerPawn mo)
	{
		double zm = tA.user_fzm + 0.01;
		double ay = (tA.user_fy1 + tA.user_fy2) / 2, by = (tB.user_fy1 + tB.user_fy2) / 2, bx = (tB.user_fx1 + tB.user_fx2) / 2;
		if (tic == 2) { let it = ThinkerIterator.Create("DoomImp"); imp = Actor(it.Next()); if (imp) imp.bDormant = true; }
		if (ViewAt(0)) { vn = 0; View(mo, "the lobby from its doorway: A lying in the carpet, B standing in the gallery's back wall", (256, 8, 41), 90, -4); }
		double ax = (tA.user_fx1 + tA.user_fx2) / 2;
		if (ViewAt(1)) { vn = 1; View(mo, "A from its rim, its south end", (ax, tA.user_fy1 - 18, 41), 90, 60); }
		if (ViewAt(2)) { vn = 2; View(mo, "the ledge just after stepping out of A: the rail lying flat ahead, T's floor below", (ax, TOY + 40, LEDGE + 41), 90, 10); }
		if (ViewAt(3)) { vn = 3; ViewTo(mo, "T from its floor looking up: the ledge, A in the wall, the lobby's floor a wall", (300, TOY + 380, 41), (ax, TOY, 200)); }
		if (ViewAt(4)) { vn = 4; View(mo, "B lying in T's floor, from beyond its far end", (128, TOY + 340, 41), 270, 40); }
		if (ViewAt(5)) { vn = 5; View(mo, "the gallery just after coming out of B, looking over the rail", (128, 560, 112 + 41), 270, 10); }
		if (ViewAt(6)) { vn = 6; View(mo, "B from the gallery", (128, 470, 112 + 41), 90, 0); }
		if (ViewAt(7)) { vn = 7; ViewTo(mo, "the imp and the body seen from U", (300, 40, 41), (250, 250, 20)); }
		if (ViewAt(8)) { vn = 8; ViewTo(mo, "their twins from T (the imp high on T's wall, the body by A)", (300, TOY + 380, 41), (260, TOY + 20, 260)); }
		if (ViewAt(9)) { vn = 9; ViewTo(mo, "the stimpack's pair on the ledge's face, from T's floor", (440, TOY + 300, 41), (400, TOY + 140, 20)); }
		if (ViewAt(10)) { vn = 10; ViewTo(mo, "the rail from the ledge (the lobby's side)", (60, TOY + 90, LEDGE + 41), (200, TOY + 150, LEDGE)); }
		if (ViewAt(11)) { vn = 11; ViewTo(mo, "the rail from T's floor (the gallery's side), from below", (60, TOY + 230, 41), (200, TOY + 150, LEDGE)); }
		if (ViewAt(12)) { vn = 12; View(mo, "the lobby from the gallery: A in the carpet below", (400, 470, 112 + 41), 270, 20); }
		if (ViewAt(13)) { vn = 13; ViewTo(mo, "B from the lobby's floor, over the key board", (128, 300, 41), (128, 576, 176)); }
		FramePair(mo, tA, 14, "A in, eyes down, facing north", (ax, ay, zm), 90, 90);
		FramePair(mo, tA, 16, "A in, eyes level, facing north", (ax, ay, zm), 90, 0);
		BackPair(mo, tA, 18, "A back, walking into the frame on the ledge, eyes level", SL(tA, ax, 0.01, tA.user_fzs + 50), 270, 0);
		FramePair(mo, tB, 20, "B down, eyes down, toward the ledge", (bx, by, zm), 90, 90);
		FramePair(mo, tB, 22, "B down, eyes level, toward the ledge", (bx, by, zm), 90, 0);
		BackPair(mo, tB, 24, "B back, walking into the frame on the gallery, eyes level", SL(tB, bx, 0.01, tB.user_fzs + 50), 270, 0);
		if (ViewAt(26)) { vn = 26; ViewTo(mo, "T: the west hall's mouth overhead, from the ledge", (60, TOY + 60, LEDGE + 41), (0, TOY + 70, 300)); }
		if (ViewAt(27)) { vn = 27; ViewTo(mo, "T: the upstairs hall's mouth, from the ledge", (450, TOY + 120, LEDGE + 41), (512, TOY + 240, 290)); }
		if (ViewAt(28)) { vn = 28; View(mo, "T: the doorway overhead, from T's floor", (256, TOY + 100, 41), 90, -80); }
		if (ViewAt(29)) Done("side3Pictures");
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
			lh = AjarSideLobbyHandler.Get();
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let it = ThinkerIterator.Create("AjarSideTurn");
			AjarSideTurn t;
			while (t = AjarSideTurn(it.Next())) { if (t.user_yaw == 180) tB = t; else tA = t; }
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.Colour() == 1) red = d;
			Check("side3Numbers", tA && tB && s && lh && lh.lobby && tA.HasFrame() && tB.HasFrame() && red,
				String.Format("A %d B %d side %d lobby %d red %d", tA != null, tB != null, s != null, lh != null && lh.lobby != null, red != null));
			if (!tA || !tB || !s || !lh || !lh.lobby) { Done("side3"); return; }
			mo.player.cheats |= CF_NOTARGET;
			Info("start " .. Where(mo));
			if (mode == 1) Info(String.Format("A: fx %.1f..%.1f fy %.1f..%.1f fzs %.2f oy %.1f; B: fx %.1f..%.1f fy %.1f..%.1f fzs %.2f oy %.1f cx2 %.1f cy2 %.1f",
				tA.user_fx1, tA.user_fx2, tA.user_fy1, tA.user_fy2, tA.user_fzs, tA.user_oy, tB.user_fx1, tB.user_fx2, tB.user_fy1, tB.user_fy2, tB.user_fzs, tB.user_oy, tB.user_cx2, tB.user_cy2));
		}
		cur = 2;
		if (mode == 1) Mode1(mo);
		else if (mode == 2) Mode2(mo);
		if (holding) Apply(mo);
		Drive(mo);
	}
}
