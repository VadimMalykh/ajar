// MAP22's lobby on its side THEN: the checks (tools/side22.py lobby, onside_lobby.py; the moves onside.zs S5..S7, the things
// onsidelobby.zs; PLAN.md, "The lobby on its side: the design agreed, and the lab" and "MAP22: the lobby on its side, as
// built"). (The first part of MODE 20 and of MODE 21 was the lab's, SIDE3 MODE 1 and 2, taken out 2026-12-22.)
//   MAP=MAP22 MODE=20 TIMEOUT=1800 tools/smoke.sh   the hatch over A (shut: it holds him, a zombie and a shot; not opened
//                                                   by a monster, from upon it or under somebody; opened by USE at its
//                                                   edge), the secret counted once in T; the frames, the ledge, the rail,
//                                                   the rounds, the clocked door carried through both frames and back, the
//                                                   things; then (Lobby22): the baron after the turn on the gallery, with
//                                                   no key, pressed for 30 s by the player below with the lobby's company
//                                                   and a Cacodemon; the prize on the gallery, not taken from below nor
//                                                   from T's floor, taken on the gallery; out of B with a baron by B's
//                                                   box; no dead end
//   MAP=MAP22 MODE=21 TIMEOUT=900 tools/smoke.sh    pictures (tools/smoke_MAP22_21.cfg, a screenshot at 50 + 70 n)
//   MAP=MAP22 MODE=22 TIMEOUT=600 tools/smoke.sh    the doorway onto the square: its far end in U, in T and in the copies
//                                                   (tools/smoke_MAP22_22.cfg, 12 pictures, the automap, 2 close)
// The places (MAP02's measure; in the map moved by the lobby's (dx, dy), AjarSideLobby user_ux1, user_uy1: U3, U2): U the
// lobby x 0..512, y 0..448, the gallery y 448..576 (floor 112), the rail along y 448 (its gap x 224..288); A lying in
// the lobby's floor x 352..416, y 266.4..420; B standing in the back wall x 96..160, z 112..240, its recess to y 633.6
// (copy B beyond). T (T3, T2: x as U's moved by dx + tdx, y counted from toy): U's floor its wall at y toy, the ledge z 106.67 over y toy..toy + 134.4, the rail on to toy + 172.8 (but over the gap), T's floor z 0 from
// the ledge's face to toy + 403.2; A in T's wall x 352..416, z 130..258 (its move caps his speed out of the wall:
// user_vcap); B in T's floor x 96..160, y toy + 134.4 .. toy + 288. tA the AjarSideTurn of A (yaw 0, the map's frame),
// tB of B (yaw 180: its local frame, tB.L).

class OnSideLobbyTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const LEDGE = 106.6667;
	const K = 1.2;
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarSideLobbyHandler lh;
	AjarHandler h;
	AjarSideTurn tA, tB;
	AjarDoor clocked;               // (the door carried)
	double dx, dy, tdx, toy;        // the places: U moved by (dx, dy) from MAP02's; T's x U's + tdx, U's floor its wall at y toy

	static bool Testing()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		return (m == 20 || m == 21 || m == 22) && level.mapname ~== "MAP22";
	}
	AjarSideHatch hatch;
	Inventory prize;                // the gallery's soulsphere: not to be taken (bSpecial off) but in its own checks
	int secretsWas;
	Vector3 U3(double x, double y, double z) { return (x + dx, y + dy, z); }
	Vector2 U2(double x, double y) { return (x + dx, y + dy); }
	Vector3 T3(double x, double yt, double z) { return (x + dx + tdx, toy + yt, z); }
	Vector2 T2(double x, double yt) { return (x + dx + tdx, toy + yt); }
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
		let done = CVar.FindCVar("ajar_done");
		if (done) done.SetInt(1);               // (the smoke cfg quits on it: smoke_MAP22_20.cfg)
		if (s) s.hold = false;
		Keys();
	}
	string V3(Vector3 v) { return String.Format("(%.2f,%.2f,%.2f)", v.x, v.y, v.z); }

	// --- the places ---------------------------------------------------------------------------------------------------
	bool InU(Vector3 p) { return p.x > dx && p.x < dx + 512 && p.y > dy && p.y < dy + 640; }
	bool OnGallery(Vector3 p) { return InU(p) && p.y > dy + 448 && abs(p.z - 112) < 0.01; }
	bool OnLobbyFloor(Vector3 p) { return InU(p) && p.y < dy + 448 && abs(p.z) < 0.01; }
	double TX(Vector3 p) { return p.x - dx - tdx; }         // x in T, MAP02's measure
	bool InT(Vector3 p) { return TX(p) > -800 && TX(p) < 1250 && p.y > toy - 520 && p.y < toy + 520; }
	bool OnLedge(Vector3 p) { return TX(p) > 0 && TX(p) < 512 && p.y > toy && p.y < toy + 134.4 + 38.4 && abs(p.z - LEDGE) < 0.01; }
	bool OnTFloor(Vector3 p) { return TX(p) > 0 && TX(p) < 512 && p.y > toy + 134.4 && p.y < toy + 403.2 && abs(p.z) < 0.01; }
	// in T's own room (not in one of its openings: the west hall's mouth, the upstairs hall's, the doorway overhead)
	bool InTRoom(Vector3 p) { return TX(p) >= 0 && TX(p) <= 512 && p.y >= toy - 80 && p.y <= toy + 403.2 && p.z < 230; }
	string Where(Actor a)
	{
		if (!a) return "gone";
		string place = InU(a.pos) ? "U" : InT(a.pos) ? "T" : "?";
		return String.Format("%s (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d", place, a.pos.x, a.pos.y, a.pos.z,
			a.angle, a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health);
	}
	bool Carrying() { return h.carried != null && h.carried == clocked; }

	// --- the player's controls (side22test.zs's) ------------------------------------------------------------------------
	int fwd, side;
	void Keys(int f = 0, int sd = 0) { fwd = f; side = sd; }
	void Drive(PlayerPawn mo)
	{
		let pl = mo.player;
		pl.cmd.forwardmove = fwd;
		pl.cmd.sidemove = side;
		pl.cmd.buttons = 0;
		if (fwd || side) mo.HandleMovement();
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
				bool ok = isB ? OnGallery(mo.pos) && mo.pos.y > dy + 448 + 16 - 0.01 : OnLedge(mo.pos) && mo.pos.y <= toy + 96;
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
				Check(name .. "AtRestOnTheLedge", OnLedge(mo.pos) && mo.pos.y <= toy + 96, String.Format("%d tics after the move, %d after the keys let go: ",
					level.maptime - s.frameInTic, tic - holdAt) .. Where(mo));
			}
			if (tt == 399 && !landTic) Check(name .. "AtRestOnTheLedge", false, String.Format("moved %d; never at rest: ", seen) .. Where(mo));
		}
		// back through A: he faces T's wall and walks in
		if (At())
		{
			Vector2 d = ((tA.user_fx1 + tA.user_fx2) / 2 + tdx - mo.pos.x, toy - 40 - mo.pos.y);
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
			if (put) Put(mo, U3(384, 200, 0), 90);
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
				Steer(mo, U2(384, 220));
				if ((mo.pos.xy - U2(384, 220)).Length() < 8) { stage = 10; mo.vel.xy = (0, 0); }
			}
			else if (stage == 10)                           // north into A
			{
				Steer(mo, U2(384, 500));
				if (s.frameIns == insWas + 1) { stage = 1; stageTic = tic; Keys(); }
			}
			else if (stage == 1)                            // at rest on the ledge: along it to the gap
			{
				if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0 && mo.vel.xy.Length() < 0.001 && OnLedge(mo.pos)) stage = 8;
			}
			else if (stage == 8)
			{
				Steer(mo, T2(256, 80));
				if ((mo.pos.xy - T2(256, 80)).Length() < 8) { stage = 9; Keys(); mo.vel.xy = (0, 0); }
			}
			else if (stage == 9)                            // off at the gap
			{
				if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
				{
					if (OnTFloor(mo.pos)) { stage = 2; stageTic = tic; Check(name .. "OffTheLedgeAtTheGap", true, Where(mo)); }
					else Steer(mo, T2(256, 300));
				}
			}
			else if (stage == 2)                            // over to beyond B's far end
			{
				Steer(mo, T2(128, 340));
				if ((mo.pos.xy - T2(128, 340)).Length() < 8) { stage = 3; stageTic = tic; insWas = s.frameIns; }
			}
			else if (stage == 3)                            // into B toward the ledge
			{
				Steer(mo, T2(128, 0));
				if (s.frameIns == insWas + 1) { stage = 4; stageTic = tic; Keys(); }
			}
			else if (stage == 4)                            // out on the gallery: to the gap
			{
				if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
				{
					if (OnGallery(mo.pos) && (mo.pos.xy - U2(256, 500)).Length() > 8) Steer(mo, U2(256, 500));
					else { stage = 5; stageTic = tic; Check(name .. "OutOnTheGallery", OnGallery(mo.pos), Where(mo)); }
				}
			}
			else if (stage == 5)                            // down through the gap
			{
				Steer(mo, U2(256, 300));
				if (InU(mo.pos) && abs(mo.pos.z) < 0.01 && mo.pos.y < dy + 440) { stage = 6; stageTic = tic; Keys(); }
			}
			if (stage == 6 && mo.pos.z <= mo.floorz + 0.01)
			{
				Check(name, s.frameIns == insWas + 1 && mo.health == 100, String.Format("%d tics; ", tt) .. Where(mo));
				stage = 7;
			}
			if (tt == 899 && stage != 7) Check(name, false, String.Format("stuck at stage %d (%d tics in it): ", stage, tic - stageTic) .. Where(mo));
		}
	}

	// --- the clocked door (taken from the fitters' trial frame THEN) carried through both frames, in and back -------------------------------------------------------------------------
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
			Vector2 at = (-192, 12288 + 1064);              // (side22test.zs's Carry: the fitters' trial frame)
			Put(mo, (at, level.PointInSector(at).floorplane.ZatPoint(at)), 90);
			PressUse(mo);
		}
		if (At()) Check("carryTookTheDoor", Carrying(), h.said);
		FrameIn(mo, tA, "carryA", ((tA.user_fx1 + tA.user_fx2) / 2, tA.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("carryStillInHandsOnTheLedge", Carrying() && InT(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceOnTheLedge");
		BackSpan(mo, tA, "carryABack", ((tA.user_fx1 + tA.user_fx2) / 2 + tdx, toy + 60, LEDGE), 270, WALKKEY);
		if (At()) Check("carryStillInHandsBackInU", Carrying() && InU(mo.pos), Where(mo));
		FrameIn(mo, tB, "carryB", ((tB.user_fx1 + tB.user_fx2) / 2, tB.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("carryStillInHandsOnTheGallery", Carrying() && OnGallery(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceOnTheGallery");
		BackSpan(mo, tB, "carryBBack", U3(128, 576 - 60, 112), 90, WALKKEY);
		if (At()) Check("carryStillInHandsOnTFloor", Carrying() && OnTFloor(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceOnTFloor");
		Walk(mo, "carryDownTheGap", U3(256, 540, 112), 270, 40, WALKKEY, 0);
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
		// (from the doorway's mouth, inside its line portal onto the square)
		if (At()) { Put(mo, U3(256, -8, 0), 90); insWas = s.frameIns; Keys(WALKKEY); lastPos = mo.pos; maxStep = 0; seen = false; }
		if (Seg(60))
		{
			maxStep = max(maxStep, (mo.pos.xy - lastPos.xy).Length());
			lastPos = mo.pos;
			if (!seen && mo.pos.y > dy + 100)
			{
				seen = true;
				Keys();
				mo.vel = (0, 0, 0);
				Check("lobbyTurnsNothing", s.frameIns == insWas && InU(mo.pos) && abs(mo.pos.z) < 0.01 && abs(mo.roll) < 0.01
					&& maxStep <= 8.5, String.Format("%d tics, the most in a tic %.2f; ", tt, maxStep) .. Where(mo));
			}
			if (tt == 59) Check("lobbyWalkedIn", seen, Where(mo));
		}
		HatchWork(mo);
		// A from its south end
		double ys = tA.user_fy1, ax = (tA.user_fx1 + tA.user_fx2) / 2;
		FrameIn(mo, tA, "aWalk", (ax, ys - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("theSecretIsCounted", level.found_secrets == secretsWas + 1 && hatch.found, String.Format("%d (was %d) of %d", level.found_secrets, secretsWas, level.total_secrets));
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
		Vector3 lp = (ax + tdx, toy + 60, LEDGE);
		BackSpan(mo, tA, "aBackWalk", lp, 270, WALKKEY);
		BackSpan(mo, tA, "aBackRun", lp, 270, RUNKEY);
		BackSpan(mo, tA, "aBackWalkEyesUp20", lp, 270, WALKKEY, -20);
		BackSpan(mo, tA, "aBackWalkEyesDown20", lp, 270, WALKKEY, 20);
		BackSpan(mo, tA, "aBackRunEyesUp20", lp, 270, RUNKEY, -20);
		BackSpan(mo, tA, "aBackRunEyesDown20", lp, 270, RUNKEY, 20);
		BackSpan(mo, tA, "aBackWalkSlant20", (ax - 16 + tdx, toy + 60, LEDGE), 290, WALKKEY, 0, 5);
		BackSpan(mo, tA, "aBackRunSlant20", (ax - 16 + tdx, toy + 60, LEDGE), 290, RUNKEY, 0, 5);
		// the ledge, the rail, the gap
		Walk(mo, "offTheLedgeAtTheGap", T3(256, 60, LEDGE), 90, 60, WALKKEY, 0);
		Walk(mo, "offTheLedgeAtTheGapRun", T3(256, 60, LEDGE), 90, 40, RUNKEY, 0);
		Walk(mo, "railHoldsHimThenOff", T3(400, 60, LEDGE), 90, 60, WALKKEY, 0, toy + 134.4 + 16);
		Walk(mo, "railHoldsHimThenOffRun", T3(60, 60, LEDGE), 90, 40, RUNKEY, 0, toy + 134.4 + 16);
		Walk(mo, "ledgeNotClimbedWalk", T3(400, 260, 0), 270, 60, WALKKEY, 0);
		Walk(mo, "ledgeNotClimbedRun", T3(400, 300, 0), 270, 60, RUNKEY, 0);
		Walk(mo, "ledgeNotClimbedAtTheGap", T3(256, 300, 0), 270, 60, RUNKEY, 0);
		Walk(mo, "ledgeNotClimbedBesideB", T3(200, 300, 0), 270, 60, RUNKEY, 0);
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
		Vector3 gp = U3(128, 576 - 60, 112);
		BackSpan(mo, tB, "bBackWalk", gp, 90, WALKKEY);
		BackSpan(mo, tB, "bBackRun", gp, 90, RUNKEY);
		BackSpan(mo, tB, "bBackWalkEyesUp20", gp, 90, WALKKEY, -20);
		BackSpan(mo, tB, "bBackWalkEyesDown20", gp, 90, WALKKEY, 20);
		BackSpan(mo, tB, "bBackRunEyesUp20", gp, 90, RUNKEY, -20);
		BackSpan(mo, tB, "bBackRunEyesDown20", gp, 90, RUNKEY, 20);
		BackSpan(mo, tB, "bBackWalkSlant20", U3(112, 576 - 60, 112), 70, WALKKEY, 0, 5);
		BackSpan(mo, tB, "bBackRunSlant20", U3(112, 576 - 60, 112), 70, RUNKEY, 0, 5);
		// down through the gap
		Walk(mo, "downTheGap", U3(256, 540, 112), 270, 60, WALKKEY, 0);
		Walk(mo, "downTheGapRun", U3(256, 540, 112), 270, 40, RUNKEY, 0);
		// nothing on the gallery or at the gap lets him fall into A: the rail over A holds him; off the gap aslant toward
		// A, walking and running, he lands on the lobby's floor
		Walk(mo, "railOverAHoldsHim", U3(384, 540, 112), 270, 40, RUNKEY, 112);
		Walk(mo, "railOverAHoldsHimWalk", U3(384, 540, 112), 270, 50, WALKKEY, 112);
		for (int g = 0; g < 6; g++)
		{
			double ga = 270 + 10 + 10 * g;
			double gx = 272 - 24 * cos(ga), gy = 448 - 24 * sin(ga);
			Vector3 gs = U3(gx, gy, 112);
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
		Lobby22(mo);
		if (At()) Check("theSecretIsCountedOnce", level.found_secrets == secretsWas + 1, String.Format("%d (was %d)", level.found_secrets, secretsWas));
		if (At()) Check("room106sKeyUntouched", s.shelfU && s.shelfT && !mo.CountInv("AjarKey1"));
		if (At()) Done("lobby22");
	}

	// --- the hatch over A (AjarSideHatch), shut at the load ---------------------------------------------------------------
	Actor zRim;
	double ShotZ(PlayerPawn mo)
	{
		FLineTraceData d;
		Vector3 eye = (mo.pos.xy, mo.player.viewz);
		Vector3 v = (hatch.pos.xy, 0) - eye;
		mo.LineTrace(VectorAngle(v.x, v.y), 400, -atan2(v.z, v.xy.Length()), 0, eye.z - mo.pos.z, 0, 0, d);
		return d.HitLocation.z;
	}
	void HatchWork(PlayerPawn mo)
	{
		Vector3 edge = U3(384, 236, 0);
		if (At())
		{
			secretsWas = level.found_secrets;
			insWas = s.frameIns;
			Sector lf = level.PointInSector(U2(440, 340));
			Check("theHatchIsShut", !hatch.open && level.total_secrets == 4 && lf.floorplane.ZatPoint(lf.centerspot) == 0, String.Format("secrets in the level %d", level.total_secrets));
			Put(mo, U3(384, 340, 30), 90);
		}
		if (Seg(35) && tt == 34) Check("theShutHatchHoldsHim", abs(mo.pos.z) < 0.01 && s.frameIns == insWas && InU(mo.pos), Where(mo));
		if (At()) { Put(mo, U3(384, 220, 0), 90); Keys(RUNKEY); }
		if (Seg(20) && tt == 19) { Keys(); mo.vel.xy = (0, 0); Check("theShutHatchIsRunAcross", abs(mo.pos.z) < 0.01 && s.frameIns == insWas && mo.pos.y > dy + 300, Where(mo)); }
		if (At()) { Put(mo, edge, 90); zRim = Actor.Spawn("ZombieMan", U3(384, 340, 4)); }
		if (Seg(35) && tt == 34)
		{
			Check("theShutHatchHoldsAZombie", zRim && abs(zRim.pos.z) < 0.01, Where(zRim));
			double z = ShotZ(mo);
			zRim.bShootable = false;
			z = min(z, ShotZ(mo));
			zRim.bShootable = true;
			Check("theShutHatchStopsAShot", abs(z) < 0.5, String.Format("it ends at z %.2f", z));
			bool any = false;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.special == Thing_Activate && l.args[0] == hatch.tid) any = any || l.Activate(zRim, 0, SPAC_Use) || l.Activate(zRim, 0, SPAC_MUse);
			}
			Check("noMonsterOpensIt", !any && !hatch.open);
			PressUse(mo);
			Check("notUnderSomebody", !hatch.open && hatch.refusals == 1, String.Format("refused %d", hatch.refusals));
			zRim.ClearCounters();
			zRim.Destroy();
			Put(mo, U3(384, 340, 0), 0);
		}
		if (Seg(4) && tt == 3) { PressUse(mo); Check("notFromUponIt", !hatch.open && hatch.refusals == 2, Where(mo)); Put(mo, edge, 90); zRim = Actor.Spawn("ZombieMan", U3(384, 340, 4)); if (zRim) zRim.DamageMobj(null, null, 1000, 'None'); }
		if (Seg(50) && tt == 49) PressUse(mo);
		if (Seg(4) && tt == 3)
		{
			Sector lf = level.PointInSector(U2(440, 340));
			Check("useAtItsEdgeOpensIt", hatch.open && lf.floorplane.ZatPoint(lf.centerspot) == 4, String.Format("the leaf's top %.0f; ", lf.floorplane.ZatPoint(lf.centerspot)) .. Where(mo));
			Check("theLeafsPicture", TexMan.GetName(lf.GetTexture(Sector.floor)) == "AJ2G1B", TexMan.GetName(lf.GetTexture(Sector.floor)));
			Check("theBodyOnItLiesBeside", zRim && zRim.bCorpse && abs(zRim.pos.z) < 0.01 && zRim.pos.x < dx + 352 && zRim.pos.x > dx + 300, Where(zRim));
			if (zRim) zRim.Destroy();
			Check("openAShotGoesIn", ShotZ(mo) < -1, String.Format("it ends at z %.2f", ShotZ(mo)));
			PressUse(mo);
			Check("onceAndForGood", hatch.open && level.found_secrets == secretsWas, Where(mo));
		}
		// the leaf on the floor beside the hole stops nobody: walked over, along it
		if (At()) { Put(mo, U3(440, 230, 0), 90); maxZ = 0; Keys(WALKKEY); }
		if (Seg(50))
		{
			maxZ = max(maxZ, mo.pos.z);
			if (tt == 49) { Keys(); Check("overTheLeaf", maxZ == 4 && abs(mo.pos.z) < 0.01 && mo.pos.y > dy + 425 && s.frameIns == insWas, String.Format("highest %.2f; ", maxZ) .. Where(mo)); }
		}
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
			Put(mo, U3(256, 40, 0), 90);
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
			Put(mo, T3(300, 300, 0), 90);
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
		if (At()) { Put(mo, U3(256, 40, 0), 90); if (imp) imp.DamageMobj(null, null, 1000, 'None'); frameOff = 0; }
		if (Seg(70))
		{
			impTwin = imp ? TwinOf(imp) : null;
			if (imp && impTwin && (impTwin.sprite != imp.sprite || impTwin.frame != imp.frame)) frameOff++;
			if (tt == 69)
				Check("impTwinDies", imp && imp.health <= 0 && impTwin && frameOff == 0 && (impTwin.pos - lh.lobby.Turned(imp.pos)).Length() < 0.01,
					String.Format("pictures off %d; ", frameOff) .. (impTwin ? "twin " .. V3(impTwin.pos) : "no twin"));
		}
		// a baron made on the gallery after the map began has a twin; killed, a key falls where it dies: its pair
		if (At()) baron = Actor.Spawn("BaronOfHell", U3(300, 548, 112));
		if (At()) Check("baronHasATwin", baron && TwinOf(baron) && TwinOf(baron).sprite == baron.sprite, baron ? Where(baron) : "none");
		if (At())
		{
			if (baron) baron.DamageMobj(null, null, 10000, 'None');
			keyU = Inventory(Actor.Spawn("AjarKey1", (baron ? baron.pos.xy : U2(300, 548), 112 + 32)));
			if (keyU) keyU.vel = (0, 0, 5);
		}
		if (Seg(70) && tt == 69)
		{
			let kt = keyU ? PairOf(keyU) : null;
			Check("droppedKeyHasAPair", keyU && kt && OnGallery(keyU.pos) && (kt.pos - lh.PairPlace(keyU)).Length() < 0.01,
				keyU ? "key " .. V3(keyU.pos) .. (kt ? " pair " .. V3(kt.pos) : " no pair") : "no key");
			// taken in T: he walks to it along T's floor below the ledge's face
			if (kt) Put(mo, (kt.pos.x + 60, toy + 134.4 + 17, 0), 180);
			Info("the key's pair in T " .. (kt ? V3(kt.pos) : "none") .. ", he " .. Where(mo));
			Keys(WALKKEY);
		}
		if (Seg(25) && tt == 24)
		{
			Keys();
			Check("keyTakenInTGoneInU", mo.CountInv("AjarKey1") > 0 && !keyU, String.Format("he has %d; the key in U %s", mo.CountInv("AjarKey1"), keyU ? V3(keyU.pos) : "gone"));
			mo.TakeInventory("AjarKey1", 1);
			keyU = Inventory(Actor.Spawn("AjarKey1", U3(330, 500, 150)));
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
			while (a = Actor(it.Next())) if (!Inventory(a).Owner && (InU(a.pos) || InT(a.pos))) left++;
			Check("keyTakenInUGoneInT", mo.CountInv("AjarKey1") > 0 && left == 0, String.Format("he has %d; keys left lying %d", mo.CountInv("AjarKey1"), left));
		}
		// the stimpack on the gallery: its pair on the ledge's face near T's floor, taken there
		if (At())
		{
			Inventory su = null, st = null;
			for (int i = 0; i < lh.pu.Size(); i++) if (lh.pu[i] is "Stimpack") { su = lh.pu[i]; st = lh.pt[i]; }
			Check("stimpackHasAPair", su && st && st.pos.z < 30, st ? "U " .. V3(su.pos) .. " T " .. V3(st.pos) : "none");
			if (st) Put(mo, (st.pos.x + 60, toy + 134.4 + 17, 0), 180);
			mo.A_SetHealth(50);
			Keys(WALKKEY);
		}
		if (Seg(25) && tt == 24)
		{
			Keys();
			int left = 0;
			let it = ThinkerIterator.Create("Stimpack");
			Actor a;
			while (a = Actor(it.Next())) if (!Inventory(a).Owner && (InU(a.pos) || InT(a.pos))) left++;      // (MAP22: its others lie elsewhere)
			Check("stimpackTakenInTGoneInU", mo.health > 50 && left == 0, String.Format("health %d, stimpacks left %d", mo.health, left));
			mo.player.cheats &= ~CF_GODMODE;
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			if (baron) { baron.ClearCounters(); baron.Destroy(); }
		}
	}

	// === MODE 2: pictures ===============================================================================================
	int vn, v0;                     // (v0: the pictures before the numbered ones, the hatch shut)
	void View(PlayerPawn mo, string what, Vector3 eye, double a, double p, double r = 0)
	{
		Info(String.Format("view %d: %s; eye %s a%.2f p%.2f r%.2f", vn + v0, what, V3(eye), a, p, r));
		Hold(mo, eye, a, p, r);
	}
	void ViewTo(PlayerPawn mo, string what, Vector3 eye, Vector3 at)
	{
		Vector3 d = at - eye;
		View(mo, what, eye, VectorAngle(d.x, d.y), -atan2(d.z, d.xy.Length()));
	}
	bool ViewAt(int n) { return tic == 20 + 70 * (n + v0); }
	void Pair(string what, int a, int b) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST pair %s %d %d", what, a + v0, b + v0); }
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
		if (tic == 2)
		{
			Lobby22Things();
			let it = ThinkerIterator.Create("DoomImp");
			imp = Actor(it.Next());
			if (imp) imp.bDormant = true;
		}
		if (ViewAt(-5)) { vn = -5; View(mo, "MAP22: the lobby from its doorway, the hatch shut: the rack with its slip, the prize and B up on the gallery", U3(256, 8, 41), 90, -4); }
		if (ViewAt(-4)) { vn = -4; ViewTo(mo, "MAP22: the hatch shut, from the runner", U3(300, 250, 41), U3(388, 340, 0)); }
		if (ViewAt(-3)) { vn = -3; ViewTo(mo, "MAP22: the hatch shut, its ring pull, from its south end", U3(384, 226, 41), U3(376, 290, 0)); }
		if (ViewAt(-2)) { vn = -2; ViewTo(mo, "MAP22: the key rack from before the desk", U3(110, 384, 41), U3(96, 448, 76)); }
		if (ViewAt(-1)) { vn = -1; View(mo, "MAP22: the prize from the lobby's floor", U3(256, 200, 41), 90, -12); }
		if (tic == 20 + 70 * v0 - 5) hatch.Activate(mo);
		if (ViewAt(0)) { vn = 0; View(mo, "the lobby from its doorway: A lying in the carpet, B standing in the gallery's back wall", U3(256, 8, 41), 90, -4); }
		double ax = (tA.user_fx1 + tA.user_fx2) / 2;
		if (ViewAt(1)) { vn = 1; View(mo, "A from its rim, its south end", (ax, tA.user_fy1 - 18, 41), 90, 60); }
		if (ViewAt(2)) { vn = 2; View(mo, "the ledge just after stepping out of A: the rail lying flat ahead, T's floor below", (ax + tdx, toy + 40, LEDGE + 41), 90, 10); }
		if (ViewAt(3)) { vn = 3; ViewTo(mo, "T from its floor looking up: the ledge, A in the wall, the lobby's floor a wall", T3(300, 380, 41), (ax + tdx, toy, 200)); }
		if (ViewAt(4)) { vn = 4; View(mo, "B lying in T's floor, from beyond its far end", T3(128, 340, 41), 270, 40); }
		if (ViewAt(5)) { vn = 5; View(mo, "the gallery just after coming out of B, looking over the rail", U3(128, 560, 112 + 41), 270, 10); }
		if (ViewAt(6)) { vn = 6; View(mo, "B from the gallery", U3(128, 470, 112 + 41), 90, 0); }
		if (ViewAt(7)) { vn = 7; ViewTo(mo, "the imp and the body seen from U", U3(300, 40, 41), U3(250, 250, 20)); }
		if (ViewAt(8)) { vn = 8; ViewTo(mo, "their twins from T (the imp high on T's wall, the body by A)", T3(300, 380, 41), T3(260, 20, 260)); }
		if (ViewAt(9)) { vn = 9; ViewTo(mo, "the stimpack's pair on the ledge's face, from T's floor", T3(440, 300, 41), T3(400, 140, 20)); }
		if (ViewAt(10)) { vn = 10; ViewTo(mo, "the rail from the ledge (the lobby's side)", T3(60, 90, LEDGE + 41), T3(200, 150, LEDGE)); }
		if (ViewAt(11)) { vn = 11; ViewTo(mo, "the rail from T's floor (the gallery's side), from below", T3(60, 230, 41), T3(200, 150, LEDGE)); }
		if (ViewAt(12)) { vn = 12; View(mo, "the lobby from the gallery: A in the carpet below", U3(400, 470, 112 + 41), 270, 20); }
		if (ViewAt(13)) { vn = 13; ViewTo(mo, "B from the lobby's floor, over the key board", U3(128, 300, 41), U3(128, 576, 176)); }
		FramePair(mo, tA, 14, "A in, eyes down, facing north", (ax, ay, zm), 90, 90);
		FramePair(mo, tA, 16, "A in, eyes level, facing north", (ax, ay, zm), 90, 0);
		BackPair(mo, tA, 18, "A back, walking into the frame on the ledge, eyes level", SL(tA, ax, 0.01, tA.user_fzs + 50), 270, 0);
		FramePair(mo, tB, 20, "B down, eyes down, toward the ledge", (bx, by, zm), 90, 90);
		FramePair(mo, tB, 22, "B down, eyes level, toward the ledge", (bx, by, zm), 90, 0);
		BackPair(mo, tB, 24, "B back, walking into the frame on the gallery, eyes level", SL(tB, bx, 0.01, tB.user_fzs + 50), 270, 0);
		if (ViewAt(26)) { vn = 26; ViewTo(mo, "T: the west hall's mouth overhead, from the ledge", T3(60, 60, LEDGE + 41), T3(0, 70, 300)); }
		if (ViewAt(27)) { vn = 27; ViewTo(mo, "T: the upstairs hall's mouth, from the ledge", T3(450, 120, LEDGE + 41), T3(512, 240, 290)); }
		if (ViewAt(28)) { vn = 28; View(mo, "T: the doorway overhead, from T's floor", T3(256, 100, 41), 90, -80); }
		Views22(mo);
	}

	// === MAP22's lobby THEN (MODE 20 after the lab's checks; MODE 21 after its pictures) ===============================
	// the lab's things, the test's own in MAP22 (nothing lies or stands in its lobby before the turn): an imp on the
	// lobby's floor, an imp's body, a stimpack on the gallery 24 from its back wall
	void Lobby22Things()
	{
		let i1 = Actor.Spawn("DoomImp", U3(400, 150, 0));
		if (i1) i1.angle = 180;
		let i2 = Actor.Spawn("DeadDoomImp", U3(130, 330, 0));
		if (i2) i2.angle = 45;
		// (a body put down by the map is one of the fixed things, twinned at the map's start: so is this one)
		if (i2 && lh && lh.lobby)
		{
			let tw = AjarSideTwin.Make(lh.lobby, i2, true);
			if (tw) { lh.twins.Push(tw); lh.madeTwins++; }
		}
		Actor.Spawn("Stimpack", U3(400, 552, 112));
	}
	Actor FindBaron()
	{
		let it = ThinkerIterator.Create("BaronOfHell");
		Actor a;
		while (a = Actor(it.Next())) if (InU(a.pos) && a.health > 0) return a;
		return null;
	}
	bool Bearer1()
	{
		let it = ThinkerIterator.Create("AjarKeyBearer");
		AjarKeyBearer b;
		while (b = AjarKeyBearer(it.Next())) if (b.key == 1 || b.key == 0) return true;
		return false;
	}
	// (room 106's key, in its niche and in its T, is none of the lobby's)
	bool Of106(Actor k) { return k == s.shelfU || k == s.shelfT; }
	Inventory KeyInU()
	{
		let it = ThinkerIterator.Create("AjarKey1");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.Owner && InU(k.pos)) return k;
		return null;
	}
	int KeysLying()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarKey1");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.Owner && !Of106(k)) n++;
		return n;
	}
	void ClearKeys(PlayerPawn mo)
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("AjarKey1");
		Actor k;
		while (k = Actor(it.Next())) if (!Inventory(k).Owner && !Of106(k)) gone.Push(k);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		mo.TakeInventory("AjarKey1", 1);
	}
	// a monster's box over A's hole (the hole's rim blocks monsters: none may stand in or over it)
	bool OverA(Actor a)
	{
		return a.pos.x + a.radius > tA.user_fx1 && a.pos.x - a.radius < tA.user_fx2 && a.pos.y + a.radius > tA.user_fy1 && a.pos.y - a.radius < tA.user_fy2;
	}
	// in the box before B's mouth (side22.B_BOX: x 64..192, y 448..576), grown by r
	bool InBBox(Vector3 p, double r) { return p.x > dx + 64 - r && p.x < dx + 192 + r && p.y > dy + 448 - r && p.y < dy + 576 + r; }
	bool Overlap(Actor a, Actor b) { return abs(a.pos.x - b.pos.x) < a.radius + b.radius && abs(a.pos.y - b.pos.y) < a.radius + b.radius; }
	Actor KillMe(Actor a) { if (a) { a.ClearCounters(); a.Destroy(); } return null; }
	string Blocked(Actor a)
	{
		if (fits) return "";
		a.TestMobjLocation();
		string s = "; blocked by ";
		if (a.BlockingMobj) s = s .. a.BlockingMobj.GetClassName() .. " at " .. V3(a.BlockingMobj.pos);
		if (a.BlockingLine) s = s .. String.Format(" line %d (%.1f,%.1f)-(%.1f,%.1f) flags %d", a.BlockingLine.Index(), a.BlockingLine.v1.p.x, a.BlockingLine.v1.p.y, a.BlockingLine.v2.p.x, a.BlockingLine.v2.p.y, a.BlockingLine.flags);
		return s;
	}

	Actor baronT, b22, caco;        // (baronT: the turn's)
	Vector3 b22At;
	bool fits;
	Array<Actor> company;
	Array<double> cx, cy;           // where the company stood when pressing began
	int seenAt;
int offGallery, ontoGallery, overAn, under, moved;
	string offSaid, ontoSaid, overSaid;
	void Lobby22(PlayerPawn mo)
	{
		// --- the turn (the times joined, as the clocked door hung in a twinned frame does: then.zs joinedAt): the
		// lobby's company comes and stays (h.keepAmbushers); the rest of the turn's ambushers (the square's waves, the
		// other places') are taken away first, and he waits on the lobby's floor in sight of the gallery
		if (At())
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			ClearKeys(mo);
			Array<Actor> away;
			int kept = 0;
			let ai = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			while (a = Actor(ai.Next())) if (a.args[0] == 64) { if (InU(a.pos)) kept++; else away.Push(a); }
			for (int i = 0; i < away.Size(); i++) away[i].Destroy();
			Info(String.Format("the turn's ambushers: %d in the lobby kept, %d elsewhere taken away", kept, away.Size()));
			Check("lobbyCompanyWaits", kept >= 2 && !Bearer1(), String.Format("%d", kept));
			h.keepAmbushers = true;
			Put(mo, U3(256, 120, 0), 90);
			let th = AjarThenHandler.Get();
			if (th && th.joinedAt < 0) th.joinedAt = level.maptime;
			seen = false;
		}
		if (Seg(400))
		{
			if (!baronT)
			{
				// (the tic he came, his first step made: he walks from then on)
				baronT = FindBaron();
				if (baronT) Check("baronOnTheGalleryAfterTheTurn", OnGallery(baronT.pos) && (baronT.pos.xy - U2(336, 512)).Length() < 8.01 && baronT.health > 0, Where(baronT));
			}
			int left = 0;
			let ai = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			while (a = Actor(ai.Next())) if (a.args[0] == 64 && InU(a.pos)) left++;
			if (!seen && baronT && left == 0)
			{
				seen = true;
				let b = baronT;
				Info(String.Format("the turn's company came in %d tics; the baron %s", tt, Where(b)));
				Check("baronStillOnTheGallery", OnGallery(b.pos) && b.health > 0, Where(b));
				seenAt = tt;
				Check("nothingOfTheTurnInAsHole", true);
				company.Clear();
				let it = ThinkerIterator.Create("Actor");
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && InU(a.pos) && a != b) company.Push(a);
				Info(String.Format("the lobby's company: %d", company.Size()));
				for (int i = 0; i < company.Size(); i++)
				{
					Check(String.Format("companyOnTheFloorNotOverA%d", i), OnLobbyFloor(company[i].pos) && !OverA(company[i]), Where(company[i]));
				}
			}
			if (seen && tt == seenAt + 3 && baronT)
			{
				// (3 tics on: AjarSideLobbyHandler, after this handler, twins what came this tic)
				Check("baronHasATwinInT", TwinOf(baronT) != null, String.Format("twins %d", lh.twins.Size()));
				Check("heCarriesNothing", !Bearer1() && KeysLying() == 0, String.Format("keys lying %d", KeysLying()));
			}
			if (tt == 399 && !seen) Check("baronOnTheGalleryAfterTheTurn", false, String.Format("baron %d, still to come in the lobby %d", baronT != null, left));
		}
		// --- pressed: he stands below, seen and hunted (NOTARGET off; godmode), 525 tics under the gap, then 525 south of
		// A; with the lobby's company and a Cacodemon (a flier, the test's own) going for him. The baron never leaves the
		// gallery; nothing else comes onto it, nor stands in or over A's hole, nor below the lobby's floor
		if (At())
		{
			caco = Actor.Spawn("Cacodemon", U3(128, 200, 60));
			if (caco) company.Push(caco);
			cx.Clear(); cy.Clear();
			for (int i = 0; i < company.Size(); i++) { cx.Push(company[i] ? company[i].pos.x : 0); cy.Push(company[i] ? company[i].pos.y : 0); }
			mo.player.cheats &= ~CF_NOTARGET;
			Put(mo, U3(256, 400, 0), 90);
			if (baronT) { baronT.target = mo; baronT.SetState(baronT.SeeState); }
			for (int i = 0; i < company.Size(); i++) if (company[i]) { company[i].target = mo; company[i].SetState(company[i].SeeState); }
			offGallery = ontoGallery = overAn = under = moved = 0;
			offSaid = ontoSaid = overSaid = "";
			lastPos = baronT ? baronT.pos : (0, 0, 0);
			maxStep = 0;
		}
		if (Seg(1050))
		{
			mo.A_SetHealth(100);
			if (tt == 525) Put(mo, U3(384, 230, 0), 90);
			let b = baronT;
			if (b && b.health > 0)
			{
				if (!OnGallery(b.pos) || b.pos.y - b.radius < dy + 448 - 0.01) { offGallery++; if (offSaid == "") offSaid = String.Format("tic %d: ", tt) .. Where(b); }
				maxStep = max(maxStep, (b.pos.xy - lastPos.xy).Length());
				lastPos = b.pos;
			}
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0 || a == b || !InU(a.pos) && !(abs(a.pos.x - dx - 256) < 600 && abs(a.pos.y - dy - 288) < 600)) continue;
				if (a.pos.y + a.radius > dy + 448 + 0.01) { ontoGallery++; if (ontoSaid == "") ontoSaid = String.Format("tic %d: %s ", tt, a.GetClassName()) .. Where(a); }
				if (OverA(a)) { overAn++; if (overSaid == "") overSaid = String.Format("tic %d: %s ", tt, a.GetClassName()) .. Where(a); }
				if (a.pos.z < -0.01) under++;
			}
			if (tt == 1049)
			{
				int alive = 0, far = 0;
				for (int i = 0; i < company.Size(); i++)
					if (company[i] && company[i].health > 0) { alive++; if ((company[i].pos.xy - (cx[i], cy[i])).Length() > 64) far++; }
				Info(String.Format("pressed 1050 tics: the company %d alive of %d, %d moved more than 64; the baron moved at most %.1f a tic, now ", alive, company.Size(), far, maxStep) .. (b ? Where(b) : "gone"));
				Check("baronNeverLeftTheGallery30s", b && b.health > 0 && offGallery == 0, offSaid != "" ? offSaid : (b ? Where(b) : "no baron"));
				Check("noneOfTheLobbyOntoTheGallery30s", ontoGallery == 0, ontoSaid);
				Check("noneInOrOverAsHole30s", overAn == 0 && under == 0, overSaid .. String.Format(" (under the floor %d)", under));
				// (moved more than 64, or killed: the baron's fireballs set the lobby's company on him at times)
				Check("theCompanyWentForHim", far + company.Size() - alive >= 2, String.Format("%d moved, %d killed", far, company.Size() - alive));
				mo.player.cheats |= CF_NOTARGET;
				for (int i = 0; i < company.Size(); i++) company[i] = KillMe(company[i]);
				caco = null;
				h.keepAmbushers = false;
			}
		}
		// --- the turn's baron killed where he stands now (from the lobby's floor): he drops nothing, no key is spoken of
		if (At())
		{
			Put(mo, U3(256, 300, 0), 90);
			h.said = "";
			if (baronT) { baronT.target = null; baronT.DamageMobj(mo, mo, baronT.health + 1000, 'None'); }
		}
		if (Seg(35) && tt == 34) Check("theBaronDropsNothing", baronT && baronT.health <= 0 && KeysLying() == 0 && !mo.CountInv("AjarKey1") && h.said == "", String.Format("keys lying %d; said '%s'", KeysLying(), h.said));
		if (At()) baronT = KillMe(baronT);
		// --- the prize: the soulsphere in the rail's gap, its pair in T; not taken from the lobby's floor or the desk, nor
		// from T's floor; taken on the gallery
		if (At())
		{
			Check("thePrizeOnTheGallery", prize && OnGallery(prize.pos) && (prize.pos.xy - U2(256, 480)).Length() < 0.01, prize ? V3(prize.pos) : "none");
			let kt = prize ? PairOf(prize) : null;
			Check("thePrizeHasAPairInT", kt && (kt.pos - lh.PairPlace(prize)).Length() < 0.01, kt ? V3(kt.pos) : "none");
			if (prize) prize.bSpecial = true;
			if (kt) kt.bSpecial = true;
		}
		NotFromBelow(mo, "prize");
		PairNotInT(mo);
		if (At()) { Put(mo, U3(128, 540, 112), VectorAngle(256 - 128, 480 - 540)); Keys(WALKKEY); }
		if (Seg(45) && tt == 44)
		{
			Keys();
			bool gone = !prize || prize.Owner || !InU(prize.pos), pairLeft = false;
			for (int i = 0; i < lh.pt.Size(); i++) if (lh.pt[i] is "Soulsphere") pairLeft = true;
			Check("thePrizeTakenOnTheGallery", gone && !pairLeft && mo.health > 100, String.Format("pair left %d; ", pairLeft) .. Where(mo));
			prize = null;
		}
		// --- out of B with a baron standing as near B as its box lets him (east of it, at the rail and by the back wall;
		// the box reaches the rail, since he slides out of B to it): out on the gallery unharmed, not stuck, not inside him
		OutOfB(mo, "outOfBBaronEastAtTheRail", 216.5, 473, 180);
		OutOfB(mo, "outOfBBaronEast", 216.5, 540, 180);
		// --- no dead end: from places of rest in T (the ledge, T's floor) and on the gallery he gets back to the lobby's
		// floor: from the ledge back through A, from T's floor through B and down by the gap, from the gallery by the gap
		static const double ledgeP[] = { 24, 100,  200, 100,  256, 100,  330, 100,  440, 110 };
		static const double tfloorP[] = { 40, 380,  480, 380,  300, 200,  440, 300,  200, 390,  60, 300 };
		static const double galP[] = { 40, 500,  480, 500,  128, 550,  300, 560,  420, 470,  230, 470 };
		for (int i = 0; i < 5; i++) Home(mo, String.Format("homeFromTheLedge%d", i), T3(ledgeP[2 * i], ledgeP[2 * i + 1], LEDGE), 0);
		for (int i = 0; i < 6; i++) Home(mo, String.Format("homeFromTFloor%d", i), T3(tfloorP[2 * i], tfloorP[2 * i + 1], 0), 1);
		for (int i = 0; i < 6; i++) Home(mo, String.Format("homeFromTheGallery%d", i), U3(galP[2 * i], galP[2 * i + 1], 112), 2);
		if (At()) Check("noOpeningOfTEnteredOnTheWayHome", !outOfRoom, outOfRoom ? outSaid : "every tic in T in its own room");
	}

	// the prize is not taken from below: running along the lobby's floor under the gallery's face, east and west, strafing
	// into it; running straight into the face under it and beside it; on the desk beside it (its top 40)
	void Below(PlayerPawn mo, string name, Vector3 start, double a, int f, int sd, int n)
	{
		if (At()) { Put(mo, start, a); Keys(f, sd); }
		if (Seg(n) && tt == n - 1)
		{
			Keys();
			Check(name, prize && !prize.Owner && InU(prize.pos) && mo.health == 100 && mo.pos.z < 41, Where(mo));
		}
	}
	void NotFromBelow(PlayerPawn mo, string name)
	{
		Below(mo, name .. "NotTakenRunningEastUnderTheFace", U3(226, 430, 0), 0, RUNKEY, -0x2800, 40);
		Below(mo, name .. "NotTakenRunningWestUnderTheFace", U3(450, 430, 0), 180, RUNKEY, 0x2800, 40);
		Below(mo, name .. "NotTakenRunIntoTheFaceUnder", U3(256, 300, 0), 90, RUNKEY, 0, 40);
		Below(mo, name .. "NotTakenRunIntoTheFaceBeside", U3(280, 300, 0), 80, RUNKEY, 0, 40);
		Below(mo, name .. "NotTakenOnTheDeskAlong", U3(64, 430, 40), 0, RUNKEY, -0x2800, 14);
		Below(mo, name .. "NotTakenOffTheDesksEnd", U3(180, 430, 40), 20, RUNKEY, 0, 40);
	}
	// its pair in T hangs on the ledge's face higher than he reaches: run to and along under it on T's floor
	void PairNotInT(PlayerPawn mo)
	{
		for (int i = 0; i < 3; i++)
		{
			if (At())
			{
				let kt = prize ? PairOf(prize) : null;
				Info(String.Format("the prize's pair %.1f over T's floor", kt ? kt.pos.z : 0));
				double px = dx + tdx + 256;
				if (i == 0) Put(mo, (px + 60, toy + 134.4 + 17, 0), 180);
				else if (i == 1) Put(mo, (px - 60, toy + 134.4 + 17, 0), 0);
				else Put(mo, (px, toy + 134.4 + 120, 0), 270);
				Keys(RUNKEY);
			}
			if (Seg(30) && tt == 29)
			{
				Keys();
				Check(String.Format("prizesPairOutOfReachInT%d", i), prize && !prize.Owner && PairOf(prize) && mo.health == 100, Where(mo));
			}
		}
	}
	void OutOfB(PlayerPawn mo, string name, double x, double y, double a)
	{
		if (At())
		{
			ClearKeys(mo);
			mo.player.cheats |= CF_NOTARGET;
			b22 = Actor.Spawn("BaronOfHell", U3(x, y, 112));
			if (b22) { b22.angle = a; fits = b22.TestMobjLocation(); b22.target = null; b22At = b22.pos; }
			Check(name .. "BaronStands", b22 && fits && !InBBox(b22.pos, b22.radius - 0.01), b22 ? Where(b22) .. Blocked(b22) : "none");
		}
		double bx = (tB.user_fx1 + tB.user_fx2) / 2;
		FrameIn(mo, tB, name, (bx, tB.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At())
		{
			Check(name .. "BaronStillThere", b22 && b22.health > 0 && (b22.pos - b22At).Length() < 0.01, b22 ? Where(b22) : "none");
			Check(name .. "NotInsideHim", b22 && !Overlap(mo, b22) && mo.health == 100, Where(mo));
			b22 = KillMe(b22);
		}
	}
	// back to the lobby's floor from a place of rest: kind 0 the ledge (to before A in T's wall, into it), 1 T's floor (to
	// beyond B's far end, into it, out on the gallery, to the gap, down), 2 the gallery (to the gap, down)
	int hstage;
	void Home(PlayerPawn mo, string name, Vector3 start, int kind)
	{
		if (At())
		{
			Put(mo, start, 90);
			hstage = kind == 0 ? 0 : kind == 1 ? 10 : 20;
			insWas = s.frameIns; fbWas = s.frameBacks; spanEnded = false;
			caseTic = tic;
		}
		if (Seg(450))
		{
			WatchRoom(mo);
			mo.A_SetHealth(100);
			if (hstage == 0) { Steer(mo, T2(384, 80)); if ((mo.pos.xy - T2(384, 80)).Length() < 8) { Put(mo, T3(384, 80, LEDGE), 270); hstage = 1; } }
			else if (hstage == 1) { mo.angle = 270; mo.pitch = 0; Keys(WALKKEY); if (s.frameBacks == fbWas + 1) { Keys(); hstage = 2; } }
			else if (hstage == 2) { if (s.spanLeft == 0 && s.spanEndTic < level.maptime) hstage = 30; }
			else if (hstage == 10) { Steer(mo, T2(128, 340)); if ((mo.pos.xy - T2(128, 340)).Length() < 8) { Put(mo, T3(128, 340, 0), 270); hstage = 11; } }
			else if (hstage == 11) { mo.angle = 270; mo.pitch = 0; Keys(WALKKEY); if (s.frameIns == insWas + 1) { Keys(); hstage = 12; } }
			else if (hstage == 12) { if (mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0 && OnGallery(mo.pos)) hstage = 20; }
			else if (hstage == 20) { Steer(mo, U2(256, 490)); if ((mo.pos.xy - U2(256, 490)).Length() < 8) hstage = 21; }
			else if (hstage == 21) { Steer(mo, U2(256, 300)); if (OnLobbyFloor(mo.pos)) hstage = 30; }
			if (hstage == 30)
			{
				Keys();
				Check(name, OnLobbyFloor(mo.pos) && mo.health == 100, String.Format("%d tics; ", tic - caseTic) .. Where(mo));
				hstage = 31;
			}
			if (tt == 449 && hstage != 31) { Keys(); Check(name, false, String.Format("stuck at stage %d: ", hstage) .. Where(mo)); }
		}
	}

	// MODE 21: MAP22's own pictures, after the lab's (n 29 on): the lobby before and after the turn, the prize, the hatch
	// open
	void Views22(PlayerPawn mo)
	{
		if (tic == 20 + 70 * (29 + v0) - 10)
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if ((a.bIsMonster || a.bCorpse) && InU(a.pos)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) KillMe(gone[i]);
			mo.player.cheats |= CF_NOTARGET;
		}
		if (ViewAt(29)) { vn = 29; View(mo, "MAP22: the lobby from its doorway before the turn, the hatch open", U3(256, 8, 41), 90, -4); }
		if (tic == 20 + 70 * (30 + v0) - 60)
		{
			h.keepAmbushers = true;
			let ai = ThinkerIterator.Create("AjarAmbush");
			Array<Actor> away;
			Actor a;
			while (a = Actor(ai.Next())) if (a.args[0] == 64 && !InU(a.pos)) away.Push(a);
			for (int i = 0; i < away.Size(); i++) away[i].Destroy();
			// the turn: the clocked door out of the fitters' trial frame, where it is none (map22.zs, Quiet), into 124
			let f = h.FindFrame(AjarDayReturn.TRIAL), g = h.FindFrame(124);
			if (f && f.door && g && !g.door) h.Hang(h.Unhang(f), g);
			let th = AjarThenHandler.Get();
			if (th && th.joinedAt < 0) th.joinedAt = level.maptime;
		}
		if (ViewAt(30)) { vn = 30; View(mo, "MAP22: the same after the turn, the baron on the gallery", U3(256, 8, 41), 90, -4); }
		if (ViewAt(31)) { vn = 31; ViewTo(mo, "MAP22: the hatch open, from the runner: the hole, the leaf folded beside it", U3(310, 290, 41), U3(410, 345, 0)); }
		if (ViewAt(32)) { vn = 32; ViewTo(mo, "MAP22: the hatch open, from its south end", U3(400, 220, 41), U3(405, 330, 0)); }
		if (ViewAt(33)) { vn = 33; ViewTo(mo, "MAP22: the hatch open, from the gallery", U3(400, 470, 112 + 41), U3(400, 340, 0)); }
		if (ViewAt(34)) { vn = 34; ViewTo(mo, "MAP22: T, A and the open leaf in the wall that is the lobby's floor, from T's floor", T3(330, 380, 41), T3(410, 0, 190)); }
		if (ViewAt(35)) { vn = 35; ViewTo(mo, "MAP22: T, the key rack underfoot on the ledge (U's face under the gallery)", T3(240, 60, LEDGE + 41), T3(120, 80, LEDGE)); }
		if (ViewAt(36)) { vn = 36; ViewTo(mo, "MAP22: T's floor, the prize's pair on the ledge's face", T3(300, 330, 41), T3(256, 150, 72)); }
		if (ViewAt(37)) { vn = 37; ViewTo(mo, "MAP22: the gallery just after coming out of B, the prize ahead", U3(128, 556, 112 + 41), U3(256, 480, 112 + 20)); }
		if (ViewAt(38)) { vn = 38; View(mo, "MAP22: the gallery from B's box, east along it", U3(128, 540, 112 + 41), 0, 8); }
		if (ViewAt(39)) Done("lobby22Pictures");
	}

	// MODE 22: the lobby's doorway onto the square, its far end as seen in U and in T and the copies (tools/side22.py
	// doorway(); PLAN.md, "MAP22: the lobby on its side, as built", "The doorway in T and the copies")
	void Views22Door(PlayerPawn mo)
	{
		if (ViewAt(0)) { vn = 0; View(mo, "door: U, the doorway from the runner (the reference)", U3(256, 160, 41), 270, 0); }
		if (ViewAt(1)) { vn = 1; View(mo, "door: U, the doorway from near, looking up a little", U3(256, 48, 41), 270, -25); }
		if (ViewAt(2)) { vn = 2; View(mo, "door: T, from the ledge at the rail's gap, straight up", T3(256, 60, LEDGE + 41), 90, -89); }
		if (ViewAt(3)) { vn = 3; ViewTo(mo, "door: T, from the ledge near A", T3(384, 40, LEDGE + 41), T3(256, 57, 487)); }
		if (ViewAt(4)) { vn = 4; ViewTo(mo, "door: T, from T's floor at B", T3(128, 300, 41), T3(256, 57, 487)); }
		if (ViewAt(5)) { vn = 5; ViewTo(mo, "door: T, from the far end of T's floor", T3(256, 395, 41), T3(256, 57, 487)); }
		if (ViewAt(6)) { vn = 6; ViewTo(mo, "door: U, down through A into pit A, toward the doorway's place", U3(384, 200, 41), U3(256, 690, -130)); }
		if (ViewAt(7)) { vn = 7; ViewTo(mo, "door: U, from the lobby's floor up through B into copy B", U3(80, 8, 41), U3(240, 1244.8, 300)); }
		if (ViewAt(8)) { vn = 8; ViewTo(mo, "door: U, from the gallery through B into copy B", U3(100, 470, 112 + 41), U3(250, 1244.8, 304)); }
		if (ViewAt(9)) { vn = 9; ViewTo(mo, "door: T, from the ledge down through B into pit B", T3(128, 125, LEDGE + 41), T3(250, 365, -550)); }
		if (ViewAt(10)) { vn = 10; ViewTo(mo, "door: T, from T's floor at B's west rim down through B into pit B", T3(88, 240, 41), T3(256, 365, -557)); }
		if (ViewAt(11)) { vn = 11; View(mo, "door: T, from T's floor under the ledge's edge, up", T3(256, 180, 41), 270, -70); }
		// the automap (smoke_MAP22_22.cfg: am_showkeys_always 1): key 1 lying on the lobby's floor, its pair in T, the
		// player beside the pair in T: no mark there (GZDoom draws every key that has its pick-up flag: the pair has none,
		// onsidelobby.zs TouchKeys), the key's own on the lobby's floor
		if (tic == 20 + 70 * 11) Actor.Spawn("AjarKey1", U3(300, 200, 0));
		if (ViewAt(12))
		{
			vn = 12;
			Inventory kt = lh.pt.Size() ? lh.pt[lh.pt.Size() - 1] : null;
			Info(String.Format("door: the key's pair %s", kt ? V3(kt.pos) : "none"));
			Inventory ku = lh.pu.Size() ? lh.pu[lh.pu.Size() - 1] : null;
			Check("theKeysPairIsNotOnTheAutomap", ku is "AjarKey1" && kt is "AjarKey1" && ku.bSpecial && !kt.bSpecial);
			View(mo, "door: the automap in T beside the key's pair", kt ? kt.pos + (0, 96, 0) : T3(300, 300, 41), 270, 0);
		}
		// views 8 and 10 again through a narrow field of view (smoke_MAP22_22.cfg: fov 15), the far end close
		if (ViewAt(13)) { vn = 13; ViewTo(mo, "door: U, from the gallery through B into copy B, close (fov 15)", U3(100, 470, 112 + 41), U3(250, 1244.8, 304)); }
		if (ViewAt(14)) { vn = 14; ViewTo(mo, "door: T, from T's floor at B's west rim down into pit B, close (fov 15)", T3(88, 240, 41), T3(256, 365, -557)); }
		if (ViewAt(15)) { Free(mo); Done("lobby22Door"); }
	}

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		tic++;
		if (tic == 1)
		{
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			s = AjarSide.Get();
			lh = AjarSideLobbyHandler.Get();
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let it = ThinkerIterator.Create("AjarSideTurn");
			AjarSideTurn t;
			// (A: the frame whose move caps his speed; B: the other of yaw 180 with no shelf; MAP22's room 106's has one)
			while (t = AjarSideTurn(it.Next())) { if (t.user_yaw == 180 && t.user_shelfz == 0) tB = t; else if (t.user_vcap > 0) tA = t; }
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.IsClocked() && !d.IsShadow()) clocked = d;
			if (lh && lh.lobby) { dx = lh.lobby.user_ux1; dy = lh.lobby.user_uy1; tdx = lh.lobby.user_dx; toy = lh.lobby.user_oy; }
			Check("lobby22Numbers", tA && tB && s && lh && lh.lobby && tA.HasFrame() && tB.HasFrame() && clocked
				&& (!tA || abs(tA.user_dx - tdx) < 0.01 && abs(tA.user_oy - toy) < 0.01),
				String.Format("A %d B %d side %d lobby %d clocked %d; U at (%.0f,%.0f), T x + %.0f, oy %.0f", tA != null, tB != null, s != null, lh != null && lh.lobby != null, clocked != null, dx, dy, tdx, toy));
			let hi = ThinkerIterator.Create("AjarSideHatch");
			hatch = AjarSideHatch(hi.Next());
			if (!tA || !tB || !s || !lh || !lh.lobby || !hatch) { Done("lobby22"); return; }
			mo.player.cheats |= CF_NOTARGET;
			Info("start " .. Where(mo));
			if (mode == 20) Info(String.Format("A: fx %.1f..%.1f fy %.1f..%.1f fzs %.2f oy %.1f; B: fx %.1f..%.1f fy %.1f..%.1f fzs %.2f oy %.1f cx2 %.1f cy2 %.1f",
				tA.user_fx1, tA.user_fx2, tA.user_fy1, tA.user_fy2, tA.user_fzs, tA.user_oy, tB.user_fx1, tB.user_fx2, tB.user_fy1, tB.user_fy2, tB.user_fzs, tB.user_oy, tB.user_cx2, tB.user_cy2));
			let pi = ThinkerIterator.Create("Soulsphere");
			Inventory p;
			while (p = Inventory(pi.Next())) if (InU(p.pos)) prize = p;
			if (mode == 20 && prize) prize.bSpecial = false;
			if (mode == 20) for (int i = 0; i < lh.pt.Size(); i++) if (lh.pt[i] is "Soulsphere") lh.pt[i].bSpecial = false;
			if (mode == 21) v0 = 5;
			if (mode == 22) hatch.Activate(mo);
			if (mode == 20) Lobby22Things();
		}
		if (tic == 3) Check("theHatchKnowsItsFrame", hatch.turn == tA && hatch.lobby == lh.lobby);      // (after its PostBeginPlay)
		cur = 2;
		if (mode == 20) Mode1(mo);
		else if (mode == 21) Mode2(mo);
		else if (mode == 22) Views22Door(mo);
		if (holding) Apply(mo);
		Drive(mo);
	}
}
