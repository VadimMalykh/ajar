// MAP22's room 106 THEN and the room on its side in it: the checks (tools/side22.py; the move onside.zs S5..S7; PLAN.md,
// "MAP22: the room on its side, as built"; the niche's thing is key 1 since 2026-12-22: "MAP22: key 1 in room 106, the
// lobby's frame a secret under a hatch").
//   MAP=MAP22 MODE=18 TIMEOUT=600 tools/smoke.sh      the room and its lying frame
//   MAP=MAP22 MODE=19 TIMEOUT=600 tools/smoke.sh      its pictures (tools/smoke_MAP22_19.cfg, a screenshot at 50 + 70 n)
// Points are given in the move's local frame (AjarSideTurn.L: the room turned half about the vertical, where every
// number of the side lab's SIDE2 holds): the room x 16..272, y 304..560 (its back wall), the niche y 560..588 over the
// bed's head (the bed x 16..80, y 400..536, its pillow from 512; the table x 80..104 and the lamp on it 86..98, y
// 512..536), the door x 112..176 between y 288 (the hall's side, mouth line 330) and 304, the hall y 160..288, the bath
// east of x 288 through its open doorway (no door); the hole x 104..168, y 378.4..532; T at t.user_oy (U's floor its
// wall), x as in U.
//   18  the door opens; through it nothing turns; the thing out of reach upright (from the floor, the pillow, the table,
//       the lamp's top, and pressing into the back wall under it); into the hole walking, running, eyes level, 20 up,
//       20 and 90 down, at a slant of 30, stepped in from the side (P exact, lands unharmed, not stuck); the rim holds;
//       runs across (facts); the way back by the same frame, the lab's eight cases (P's inverse exact, then the span to
//       the rim, facing the door); the round trip twice; on out of the door into the hall; the thing walked to in T
//       and taken, then gone upright; the bath's doorway in T lets nobody in; a door carried down and back (still in his hands, nowhere to put it down in the
//       room or in T); the turn while he stands in T, and while he is in the span; monsters of the hall kept out.
//       After his play of 2026-12-21: the thing out of reach by real movement (ReachRuns: walking, running and
//       strafe-running at the wall under it from the quilt, the pillow, the floor, the table and the lamp, slanting,
//       sliding along the wall, pressed into the corner by the bed's head, runs started over a step's phase, thrown at
//       the wall at up to 29.9 a tic; and with 4 to spare: a probe of radius 6 in its place); the tray in T no trap;
//       the door, opened by USE, still open 300 and 2000 tics later and at the end (Door_Open)
//   19  pictures: the room from the door, the niche from below, the hole from the rim, T after the drop, T up at the
//       door overhead, the tray in T, the move's pairs in and back (tools/onside_compare.py), the span's middle and
//       end, the hall with 106's door open and from the hall with it shut; then (17..21, after a real USE of the door
//       at tic 1180) the niche from the bed, the door from U and the same view in T 2000 tics after USE, the bath
//       through its open doorway from U and in T (pairs for onside_compare)

class AjarSide22Test : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const OFF = 12288;
	const TY = 16256;               // T: U's floor is its wall at this y (side22.TY); T lies y 16083..16506, x -8000..-7200
	const PITY = 17105;             // the pit: y 17105..17538
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarHandler h;
	AjarSideTurn t;
	AjarDoor clocked;

	bool Testing()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		return (m == 18 || m == 19) && level.mapname ~== "MAP22";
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
		s.hold = false;
	}
	string V3(Vector3 v) { return String.Format("(%.2f,%.2f,%.2f)", v.x, v.y, v.z); }

	// --- the local frame ---------------------------------------------------------------------------------------------
	Vector3 W(Vector3 l) { return t.L(l); }                 // a local point in the map (and back: its own inverse)
	double WA(double a) { return t.LA(a); }                 // a local angle in the map
	Vector2 W2(Vector2 l) { return t.L2(l); }
	double LX(Vector3 p) { Vector3 l = W(p); return l.x; }
	double LY(Vector3 p) { Vector3 l = W(p); return l.y; }
	Vector3 TP(double x, double yt, double z) { return W((t.user_dx + x, t.user_oy + yt, z)); }    // T: yt out of its wall
	bool InU(Vector3 p) { Vector3 l = W(p); return l.x > 16 && l.x < 416 && l.y > 304 && l.y < 592; }   // the room, its bath
	bool InT(Vector3 p) { return p.x > -8000 && p.x < -7200 && p.y > TY - 180 && p.y < TY + 260; }
	bool InPit(Vector3 p) { return p.x > -8000 && p.x < -7200 && p.y > PITY - 10 && p.y < PITY + 440; }
	bool InHall(Vector3 p) { Vector3 l = W(p); return l.y > 160 && l.y < 288; }
	bool HasKey(Actor mo) { return mo.CountInv("AjarKey1") > 0; }       // (the niche's thing is key 1, the real one)
	// the thing back in its two places, out of his hands
	void Again(Actor mo) { mo.TakeInventory("AjarKey1", 1); s.PlaceShelf(t); }
	string Where(Actor a)
	{
		if (!a) return "gone";
		string place = InT(a.pos) ? "T" : InPit(a.pos) ? "pit" : InU(a.pos) ? "U" : InHall(a.pos) ? "hall" : "?";
		Vector3 l = W(a.pos);
		return String.Format("%s local (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d", place, l.x, l.y, l.z,
			WA(a.angle), a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health);
	}
	bool Carrying() { return h.carried != null && h.carried == clocked; }

	// the room door open (Door_Open keeps it so once USE opened it: a test does not wait for it); or shut. After the
	// real USE of MODE 18 (useTic) the door must never need it: `forced` counts the tics it did
	Sector DoorSector() { return level.PointInSector(W2((144, 296))); }
	int useTic, forced;
	void DoorOpen()
	{
		Sector d = DoorSector();
		Vector2 p = W2((144, 296));
		double c = d.ceilingplane.ZatPoint(p);
		if (c < 107.9 && useTic > 0 && mode == 18 && tic > useTic + 40) forced++;
		if (c < 107.9) d.MoveCeiling(200, d.ceilingplane.PointToDist(p, 108), -1, 1, false);
	}
	// 106's door, opened by USE, stays open (Door_Open, after his play of 2026-12-21: "room door is always open ... even
	// though in original room it got closed"): 300 and 2000 tics after the USE, whatever the checks between did
	void DoorWatch()
	{
		if (useTic <= 0) return;
		static const int after[] = { 300, 2000 };
		for (int k = 0; k < 2; k++) if (tic == useTic + after[k])
			Check(String.Format("doorStaysOpen%d", after[k]), DoorTop() > 107.9 && forced == 0,
				String.Format("its top %.1f %d tics after USE; the tests had to open it on %d tics", DoorTop(), after[k], forced));
	}
	void DoorShut()
	{
		Sector d = DoorSector();
		Vector2 p = W2((144, 296));
		double c = d.ceilingplane.ZatPoint(p);
		if (c > 0.1) d.MoveCeiling(200, d.ceilingplane.PointToDist(p, 0), -1, -1, false);
	}
	double DoorTop() { Vector2 p = W2((144, 296)); return DoorSector().ceilingplane.ZatPoint(p); }

	// --- the player's controls -----------------------------------------------------------------------------------------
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
	// put at a local point (the map's z), facing a local angle
	void Put(PlayerPawn mo, Vector3 at, double a, double p = 0)
	{
		PutW(mo, W(at), WA(a), p);
	}
	void PutW(PlayerPawn mo, Vector3 at, double a, double p = 0)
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
	// a stand in the hall, `back` from the door's mouth (local (144, 288)) along local angle a
	void Approach(PlayerPawn mo, double a, double pitch, double back)
	{
		Vector2 spot = (144, 288) - Actor.AngleToVector(a) * back;
		Put(mo, (spot.x, spot.y, 0), a, pitch);
	}

	// === MODE 18 ======================================================================================================
	int insWas, fbWas, landTic, caseTic, spansWas, insAt;
	bool seen, spanSeen, spanEnded, spanXY;
	double maxStep, minZ;
	Vector3 lastPos, landAt;
	string spanSaid;
	string Eye3(Vector3 e, double a, double p, double r) { return V3(e) .. String.Format(" a%.2f p%.2f r%.2f", a, p, r); }
	bool InTFrame(Actor a)
	{
		Vector2 l = t.L2(a.pos.xy);
		return l.x > t.user_fx1 + t.user_dx && l.x < t.user_fx2 + t.user_dx && l.y > t.FramePlaneT() && l.y < t.user_oy + 1;
	}
	// the move's exactness, in the local frame: P (or its inverse) of the eye, the view turned, the speed turned
	void MoveExact(string name, bool back)
	{
		Vector3 pe = W(s.preEye), qe = W(s.postEye);
		Vector3 want = back ? t.FrameU(pe) : t.FrameT(pe);
		Check(name .. "EyeKept", (qe - want).Length() < 0.01, "eye (local) " .. V3(qe) .. ", P" .. (back ? "'s inverse" : "") .. " of it " .. V3(want));
		Vector3 fu = AjarSide.SFwd(WA(s.preAngle), s.prePitch), uu = AjarSide.SUp(WA(s.preAngle), s.prePitch, s.preRoll);
		Vector3 ft = AjarSide.SFwd(WA(s.postAngle), s.postPitch), ut = AjarSide.SUp(WA(s.postAngle), s.postPitch, s.postRoll);
		double ef = (ft - (back ? t.TurnD(fu) : t.BackD(fu))).Length(), eu = (ut - (back ? t.TurnD(uu) : t.BackD(uu))).Length();
		Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("forward off by %.4f, up by %.4f", ef, eu));
		Vector3 pv = t.LV(s.preVel), qv = t.LV(s.postVel);
		Vector3 wv = back ? t.TurnV(pv) : t.BackV(pv);
		Check(name .. "SpeedTurned", (qv - wv).Length() < 0.01 && (back ? qv.z > 0 : qv.y > 1), "before " .. V3(pv) .. ", after " .. V3(qv) .. " (local)");
	}

	void DoorOpens(PlayerPawn mo)
	{
		if (At())
		{
			DoorShut();
			Approach(mo, 90, 0, 40);
		}
		if (Seg(20) && tt == 19)
		{
			Check("doorShutAtFirst", DoorTop() < 0.1, String.Format("its top %.1f", DoorTop()));
			PressUse(mo);
			useTic = tic;
		}
		if (Seg(70) && tt == 69)
			Check("doorOpensByUse", DoorTop() > 100, String.Format("its top %.1f, 70 tics after USE; ", DoorTop()) .. Where(mo));
	}
	void DoorWalk(PlayerPawn mo)
	{
		if (At())
		{
			DoorOpen();
			Approach(mo, 90, 0, 120);
			insWas = s.frameIns;
			Keys(WALKKEY);
			lastPos = mo.pos; maxStep = 0; seen = false;
		}
		if (Seg(70))
		{
			DoorOpen();
			maxStep = max(maxStep, (mo.pos.xy - lastPos.xy).Length());
			lastPos = mo.pos;
			if (!seen && LY(mo.pos) > 328)
			{
				seen = true;
				Keys();
				Check("doorTurnsNothing", s.frameIns == insWas && InU(mo.pos) && abs(mo.pos.z) < 0.01 && abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.01,
					String.Format("%d tics; ", tt) .. Where(mo));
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
				Info(String.Format("%s: moved %d tics after the start; before (U): eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
					.. " speed " .. V3(s.preVel) .. "; after (T): eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
				Check(name .. "Moved", InTFrame(mo), "in the standing frame's recess in T: " .. Where(mo));
				MoveExact(name, false);
			}
			if (seen && !landTic && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
			{
				landTic = level.maptime;
				Check(name .. "Landed", landTic - s.frameInTic < 70 && InT(mo.pos), String.Format("%d tics after the move, on floorz %.2f: ", landTic - s.frameInTic, mo.floorz) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
			}
			if (tt == 159)
			{
				Keys();
				Check(name .. "Once", s.frameIns == insWas + 1 && s.frameBacks == fbWas && landTic > 0, String.Format("ins %d (were %d), backs %d (were %d), landed %d; ", s.frameIns, insWas, s.frameBacks, fbWas, landTic) .. Where(mo));
				Check(name .. "Unrolled", abs(mo.roll) < 0.01, String.Format("roll %.2f", mo.roll));
				Check(name .. "ThingLeft", s.shelfT != null && s.shelfU != null, "the niche's thing in T and in U, after the drop");
				if (!s.shelfT || !s.shelfU) Again(mo);
				Info(name .. " landed at " .. Where(mo));
			}
		}
		// not stuck: a short step east (local; west lies the niche's tray), his speed then taken
		if (At()) { mo.angle = WA(0); mo.pitch = 0; Keys(WALKKEY); landAt = mo.pos; }
		if (Seg(8) && tt == 7)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check(name .. "NotStuck", (mo.pos.xy - landAt.xy).Length() > 8 && InT(mo.pos), "from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void Rim(PlayerPawn mo)
	{
		if (At()) { Put(mo, (136, t.user_fy1 - 8, 0), 90, 30); insWas = s.frameIns; landAt = mo.pos; }
		if (Seg(35) && tt == 34)
			Check("rimHolds", s.frameIns == insWas && abs(mo.pos.z) < 0.01 && (mo.pos - landAt).Length() < 0.01,
				"standing 8 short of the hole's door end (his box over it by 8): " .. Where(mo));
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
				if (!s.shelfT || !s.shelfU) { Info(name .. ": the niche's thing taken; put back"); Again(mo); }
			}
		}
	}
	// the way back (S6): from T's floor 60 out from the wall into the standing frame at local angle a, eyes p, the key
	// held through the span; P's inverse exact on its tic; the span's end at the rim, facing the door; then 70 tics
	// standing there, and a step west (not stuck, not dropped)
	double RIM_Y() { return t.user_fy1 - AjarSide.SPAN_RIM; }
	int turnAtSpan;                 // (TurnInSpan: the span tic to bring the turn at; 0 none)
	bool WatchBack(PlayerPawn mo, string name)
	{
		if (!seen && s.frameBacks == fbWas + 1)
		{
			seen = true;
			Info(String.Format("%s: back %d tics after the start; before (T): eye ", name, tic - caseTic) .. Eye3(s.preEye, s.preAngle, s.prePitch, s.preRoll)
				.. " speed " .. V3(s.preVel) .. "; after (U): eye " .. Eye3(s.postEye, s.postAngle, s.postPitch, s.postRoll) .. " speed " .. V3(s.postVel));
			Check(name .. "Once", s.frameBackTic == level.maptime - 1 && s.spans == spansWas + 1, String.Format("the move %d tics ago, spans %d (were %d)", level.maptime - s.frameBackTic, s.spans, spansWas));
			Check(name .. "InTheHole", t.InFrameU(t.L2(mo.pos.xy)), Where(mo));
			MoveExact(name, true);
			spanXY = true; spanSaid = "";
			insAt = s.frameIns;
			return false;
		}
		if (seen && !spanEnded)
		{
			if (turnAtSpan > 0 && s.spanLeft == AjarSide.SPAN_TICS - turnAtSpan)
			{
				let dr = AjarDayReturn.Get();
				dr.turned = false;          // (the turn again, on the next tic: AjarDayReturn's WorldTick, then.zs joinedAt kept)
				Info(String.Format("the turn brought again at span tic %d", turnAtSpan));
				turnAtSpan = 0;
			}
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
				Vector3 pe = W(s.preEye);
				double wx = clamp(pe.x - t.user_dx, t.user_fx1 + 16, t.user_fx2 - 16);
				Vector3 l = W(mo.pos);
				Check(name .. "KeysDidNotMoveHim", spanXY, spanSaid);
				Check(name .. "NoMoveInDuringSpan", s.frameIns == insAt, String.Format("ins %d (were %d)", s.frameIns, insAt));
				Check(name .. "AtTheRim", abs(l.x - wx) < 0.01 && abs(l.y - RIM_Y()) < 0.01 && abs(mo.pos.z) < 0.01 && InU(mo.pos),
					String.Format("%d tics after the move; want local (%.2f,%.2f,0): ", level.maptime - s.frameBackTic, wx, RIM_Y()) .. Where(mo));
				Check(name .. "FacingTheDoor", abs(Actor.DeltaAngle(mo.angle, WA(AjarSide.SPAN_FACE))) < 0.01 && abs(mo.pitch) < 0.01 && abs(mo.roll) < 0.01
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
		if (At()) { mo.angle = WA(180); mo.pitch = 0; Keys(WALKKEY); }
		if (Seg(20) && tt == 19)
		{
			Keys();
			Check(name .. "NotStuck", (mo.pos - landAt).Length() > 8 && abs(mo.pos.z) < 0.01 && s.frameIns == insWas,
				"walked west (local) from " .. V3(landAt) .. " to " .. Where(mo));
		}
	}
	void BackSpan(PlayerPawn mo, string name, double x, double a, int key, double pitch = 0, double turn = 0)
	{
		if (At())
		{
			PutW(mo, TP(x, 60, 0), WA(a), pitch);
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
				Check(name .. "InT", seen && landTic > 0 && InT(mo.pos) && mo.health == 100 && s.frameIns == insWas + 1, Where(mo));
		}
		if (At())
		{
			mo.angle = WA(270); mo.pitch = 0;
			StartBack(mo);
			Keys(WALKKEY);
		}
		if (Seg(150))
		{
			WatchBack(mo, name .. "Back");
			if (tt == 149) Check(name .. "BackDone", spanEnded, Where(mo));
		}
	}
	// from the rim, walking on to the door (steered to its middle) and out into the hall
	Vector2 wayPt[2];
	int wpAt;
	double lowest;
	void WalkOut(PlayerPawn mo, string name)
	{
		if (At())
		{
			wayPt[0] = (144, 320); wayPt[1] = (144, 230); wpAt = 0;
			insWas = s.frameIns; lowest = 0;
			Keys(WALKKEY);
		}
		if (Seg(220))
		{
			DoorOpen();
			lowest = min(lowest, mo.pos.z);
			if (wpAt < 2)
			{
				Vector2 d = W2(wayPt[wpAt]) - mo.pos.xy;
				if (d.Length() < 10) { wpAt++; if (wpAt < 2) d = W2(wayPt[wpAt]) - mo.pos.xy; }
				if (wpAt < 2) mo.angle = VectorAngle(d.x, d.y);
				else { Keys(); mo.vel.xy = (0, 0); }
			}
			if (tt == 219)
			{
				Keys();
				Check(name, wpAt == 2 && InHall(mo.pos) && s.frameIns == insWas && lowest > -0.01 && mo.health == 100,
					String.Format("waypoints %d of 2, lowest feet %.2f: ", wpAt, lowest) .. Where(mo));
			}
		}
	}
	// the niche's thing out of reach upright: stood at the nearest of each stand, 35 tics; and walked into
	// the back wall under it from the pillow
	void Reach(PlayerPawn mo, string name, Vector3 at, double z, int key = 0)
	{
		if (At())
		{
			if (!s.shelfU || !s.shelfT) Again(mo);
			Put(mo, at, 90);
			mo.FindFloorCeiling();                          // (SetOrigin takes the floor under his middle only)
			mo.A_SetHealth(50);
			Keys(key);
		}
		if (Seg(35) && tt == 34)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check(name, s.shelfU && s.shelfT && !HasKey(mo) && abs(mo.pos.z - z) < 0.01,
				String.Format("the thing at local %s, his feet at %.2f (want %.0f): ", s.shelfU ? V3(W(s.shelfU.pos)) : "gone", mo.pos.z, z) .. Where(mo));
			mo.A_SetHealth(100);
		}
	}
	void ShelfU(PlayerPawn mo)
	{
		if (At()) Info("the thing in U at local " .. V3(W(s.shelfU.pos)) .. ", " .. s.shelfU.GetClassName() .. "; in T at " .. V3(s.shelfT.pos)
			.. String.Format(" (drawn moved by %.2f)", s.shelfT.WorldOffset.z) .. ", " .. s.shelfT.GetClassName());
		Reach(mo, "thingOutOfReachFromTheFloor", (121, 544, 0), 0);             // by the back wall, east of the table
		Reach(mo, "thingOutOfReachFromThePillow", (40, 544, 24), 24);           // right under it, his box against the wall
		Reach(mo, "thingOutOfReachFromTheTable", (119.5, 544, 24), 24);         // on the table's top beside the lamp
		Reach(mo, "thingOutOfReachFromTheLamp", (70.5, 544, 44), 44);           // on the lamp's top, its corner toward it
		Reach(mo, "thingOutOfReachPressingIn", (40, 540, 24), 24, WALKKEY);     // walking into the wall under it
		ReachRuns(mo);
	}
	// the niche's thing out of reach by every movement he has upright (MAP22: nojump, nocrouch): walking, running and
	// running with a strafe (Doom's fastest, 1.28 times a run) held over tics, from the quilt, the pillow, the floor,
	// the table and the lamp, at the back wall under it, slanting at it, and sliding along the wall under it with the
	// strafe turned every few tics (after his play of 2026-12-21: "I can take it without side frame, just staying on
	// the bed"). Each case: the thing in U and in T at the end, no key in his hands.
	const SIDEKEY = 0x2800;         // a strafe, running (Doom's sidemove 40)
	const SIDEWALK = 0x1800;        // a strafe, walking (24)
	int runTook;
	string runWhere;
	void RunAt(PlayerPawn mo, string name, Vector3 at, double a, int f, int sd, int tics, int flip = 0)
	{
		if (At())
		{
			if (!s.shelfU || !s.shelfT) Again(mo);
			Put(mo, at, a);
			mo.FindFloorCeiling();
			mo.A_SetHealth(50);
			Keys(f, sd);
			runTook = -1; runWhere = "";
		}
		if (Seg(tics))
		{
			if (flip && tt > 0 && tt % flip == 0) side = -side;
			if (runTook < 0 && (!s.shelfU || HasKey(mo))) { runTook = tt; runWhere = Where(mo); }
			if (tt == tics - 1)
			{
				Keys();
				mo.vel.xy = (0, 0);
				Check(name, runTook < 0 && s.shelfU && s.shelfT && !HasKey(mo),
					runTook < 0 ? "untouched; at the end " .. Where(mo) : String.Format("taken %d tics in, at ", runTook) .. runWhere);
				mo.A_SetHealth(100);
			}
		}
	}
	void ReachRuns(PlayerPawn mo)
	{
		static const int fs[] = { WALKKEY, RUNKEY };
		static const string fn[] = { "Walk", "Run" };
		// from the quilt and the pillow straight at the wall under it, slanting at it from either side, and sliding
		// along the wall under it (the run that took it on main's 106 of 2026-12-21: 11 tics in, his middle 0.4 short
		// of the wall's 16)
		for (int k = 0; k < 2; k++)
		{
			RunAt(mo, "reach" .. fn[k] .. "FromTheQuilt", (40, 420, 20), 90, fs[k], 0, 45);
			RunAt(mo, "reach" .. fn[k] .. "FromThePillow", (40, 520, 24), 90, fs[k], 0, 30);
			RunAt(mo, "reach" .. fn[k] .. "SlantFromTheWest", (33, 430, 20), 75, fs[k], 0, 45);
			RunAt(mo, "reach" .. fn[k] .. "SlantFromTheEast", (66, 430, 20), 105, fs[k], 0, 45);
			RunAt(mo, "reach" .. fn[k] .. "SlideAlongTheWall", (33, 520, 24), 90, fs[k], k ? SIDEKEY : SIDEWALK, 60, 9);
			RunAt(mo, "reach" .. fn[k] .. "SlideAlongTheWallSlow", (33, 520, 24), 90, fs[k], k ? SIDEKEY : SIDEWALK, 90, 23);
		}
		// a run with a strafe, his motion straight at the wall (faced 38.66 off it) and slanting, both strafes
		RunAt(mo, "reachStrafeRunRight", (40, 410, 20), 90 + 38.66, RUNKEY, SIDEKEY, 45);
		RunAt(mo, "reachStrafeRunLeft", (40, 410, 20), 90 - 38.66, RUNKEY, -SIDEKEY, 45);
		RunAt(mo, "reachStrafeRunRightSlant", (33, 410, 20), 90 + 38.66 - 12, RUNKEY, SIDEKEY, 45);
		RunAt(mo, "reachStrafeRunLeftSlant", (66, 410, 20), 90 - 38.66 + 12, RUNKEY, -SIDEKEY, 45);
		RunAt(mo, "reachStrafeRunSlide", (33, 500, 24), 90 + 38.66, RUNKEY, SIDEKEY, 60, 7);
		RunAt(mo, "reachStrafeRunSlideBack", (70, 500, 24), 90 - 38.66, RUNKEY, -SIDEKEY, 60, 11);
		// from the floor east of the table (clear of the hole: its rows south of local y 532), over the table and the
		// lamp at it, along the wall, and slanting at it
		RunAt(mo, "reachRunOverTheLamp", (150, 540, 0), 180, RUNKEY, 0, 45);
		RunAt(mo, "reachRunOverTheLampSlant", (150, 540, 0), 170, RUNKEY, 0, 45);
		RunAt(mo, "reachStrafeRunOverTheLamp", (150, 540, 0), 180 - 38.66, RUNKEY, SIDEKEY, 45);
		RunAt(mo, "reachRunAlongTheWall", (200, 543, 0), 180, RUNKEY, 0, 50);
		RunAt(mo, "reachRunFromTheFloorSlant", (200, 538, 0), 170, RUNKEY, 0, 50);
		// from the lamp's top and the table's (beside the lamp), at it
		RunAt(mo, "reachRunFromTheLamp", (92, 530, 44), 135, RUNKEY, 0, 30);
		RunAt(mo, "reachRunFromTheLampAtTheWall", (92, 530, 44), 100, RUNKEY, 0, 30);
		RunAt(mo, "reachStrafeRunFromTheLamp", (92, 524, 44), 150 - 38.66, RUNKEY, SIDEKEY, 30);
		RunAt(mo, "reachRunFromTheTable", (115, 524, 24), 150, RUNKEY, 0, 30);
		// pressed into the corner by the bed's head (the west wall and the back wall) from the pillow: there a move
		// slides along neither wall, so his speed builds up while he stands, and each tic's move is tried that far into
		// the corner (the run that took it on main's 106 of 2026-12-21, as he did: "just staying on the bed"); facing
		// the corner and on either side of it, running and walking, with and without a strafe toward the west wall
		Corner(mo, "reachCornerRun", RUNKEY, 0);
		Corner(mo, "reachCornerStrafeRun", RUNKEY, -SIDEKEY);
		Corner(mo, "reachCornerWalk", WALKKEY, 0);
		Corner(mo, "reachCornerStrafeWalk", WALKKEY, -SIDEWALK);
		// the touch at a tried place depends on where the last step before the wall ended (its phase): runs and
		// strafe-runs from the quilt started 0.7 apart over a step's length, and from the floor over the lamp
		Sweep(mo, "reachRunSweep", 16, (40, 410, 20), 90, RUNKEY, 0);
		Sweep(mo, "reachStrafeRunSweep", 16, (40, 400, 20), 90 + 38.66, RUNKEY, SIDEKEY);
		Sweep(mo, "reachRunSweepFromTheLamp", 12, (150, 538, 0), 168, RUNKEY, 0);
		// thrown at the wall under it faster than he can run (as by a blast): 14.9 a tic (one step), 22 and 29.9 (cut
		// into steps of 15 at most)
		Flung(mo, "reachFlung15", 14.9);
		Flung(mo, "reachFlung22", 22);
		Flung(mo, "reachFlung30", 29.9);
		// the margin: the thing as it is but 4 wider (radius 6), in its place, the real one put by: not touched by a run
		// at the wall under it from the bed, from the pillow, by a strafe-run, or thrown at it at 29.9 (main's 106 of
		// 2026-12-21, 16 in at radius 8, was touched by such a probe 12 in from the bed: 4 short of it)
		Margin(mo, "reachMarginRunFromTheBed", (40, 450, 20), 90, RUNKEY, 0);
		Margin(mo, "reachMarginRunFromThePillow", (40, 530, 24), 90, RUNKEY, 0);
		Margin(mo, "reachMarginStrafeRun", (40, 410, 20), 90 + 38.66, RUNKEY, SIDEKEY);
		Margin(mo, "reachMarginFlung30", (40, 500, 24), 90, 0, 0, 29.9);
		Margin(mo, "reachMarginRunFromTheLamp", (92, 530, 44), 135, RUNKEY, 0);
		if (At()) Again(mo);
	}
	Actor wider;
	void Margin(PlayerPawn mo, string name, Vector3 from, double a, int f, int sd, double fling = 0)
	{
		if (At())
		{
			if (!s.shelfU || !s.shelfT) Again(mo);
			Vector3 at = s.shelfU.pos;
			s.shelfU.Destroy();
			s.shelfU = null;
			if (wider) wider.Destroy();
			wider = Actor.Spawn("AjarKey1", at);
			if (wider) { wider.A_SetSize(AjarSide.SHELF_R + 4, -1); wider.bNoGravity = true; }
			Put(mo, from, a);
			mo.FindFloorCeiling();
			mo.A_SetHealth(50);
			Keys(f, sd);
			runTook = -1;
		}
		if (Seg(40))
		{
			if (tt == 0 && fling > 0) mo.vel.xy = W2((0, fling)) - W2((0, 0));
			if (runTook < 0 && (!wider || HasKey(mo))) { runTook = tt; runWhere = Where(mo); }
			if (tt == 39)
			{
				Keys(); mo.vel.xy = (0, 0);
				Check(name, runTook < 0 && wider && !HasKey(mo),
					String.Format("radius %.0f: ", wider ? wider.radius : 0) .. (runTook < 0 ? "untouched; at the end " .. Where(mo) : String.Format("taken %d tics in, at ", runTook) .. runWhere));
				mo.A_SetHealth(100);
				if (wider) wider.Destroy();
			}
		}
	}
	int sweepTook;
	string sweepSaid;
	void Sweep(PlayerPawn mo, string name, int n, Vector3 at, double a, int f, int sd, double gap = 0.7)
	{
		if (At()) { sweepTook = 0; sweepSaid = ""; }
		for (int k = 0; k < n; k++)
		{
			Vector2 d = Actor.AngleToVector(a, gap * k);
			if (At())
			{
				if (!s.shelfU || !s.shelfT) Again(mo);
				Put(mo, (at.x - d.x, at.y - d.y, at.z), a);
				mo.FindFloorCeiling();
				mo.A_SetHealth(50);
				Keys(f, sd);
				runTook = -1;
			}
			if (Seg(45))
			{
				if (runTook < 0 && (!s.shelfU || HasKey(mo)))
				{
					runTook = tt; sweepTook++;
					if (sweepSaid == "") sweepSaid = String.Format("; the first: run %d, %d tics in, at ", k, tt) .. Where(mo);
				}
				if (tt == 44) { Keys(); mo.vel.xy = (0, 0); mo.A_SetHealth(100); }
			}
		}
		if (At()) Check(name, sweepTook == 0, String.Format("%d of %d runs took it", sweepTook, n) .. sweepSaid);
	}
	void Corner(PlayerPawn mo, string name, int f, int sd)
	{
		if (At()) { sweepTook = 0; sweepSaid = ""; }
		for (int k = 0; k < 12; k++)
		{
			double a = 95 + 7 * k;                     // 95..172: from along the west wall to along the back wall
			if (At())
			{
				if (!s.shelfU || !s.shelfT) Again(mo);
				Put(mo, (40, 528, 24), a);
				mo.FindFloorCeiling();
				mo.A_SetHealth(50);
				Keys(f, sd);
				runTook = -1;
			}
			if (Seg(40))
			{
				if (runTook < 0 && (!s.shelfU || HasKey(mo)))
				{
					runTook = tt; sweepTook++;
					if (sweepSaid == "") sweepSaid = String.Format("; the first: facing %.0f, %d tics in, at ", a, tt) .. Where(mo);
				}
				if (tt == 39) { Keys(); mo.vel.xy = (0, 0); mo.A_SetHealth(100); }
			}
		}
		if (At()) Check(name, sweepTook == 0, String.Format("%d of 12 runs took it", sweepTook) .. sweepSaid);
	}
	void Flung(PlayerPawn mo, string name, double speed)
	{
		RunAt(mo, name, (40, 500, 24), 90, 0, 0, 20);
		if (tic == cur - 20) mo.vel.xy = (W2((0, speed)) - W2((0, 0)));
	}
	void ShelfT(PlayerPawn mo)
	{
		if (At())
		{
			Check("thingLeftByTheDrops", s.shelfT && s.shelfU, String.Format("ins %d, backs %d", s.frameIns, s.frameBacks));
			if (!s.shelfT || !s.shelfU) Again(mo);
			Info("the thing in U at local " .. V3(W(s.shelfU.pos)) .. ", in T " .. V3(s.shelfT.pos));
			// walked over to it from 70 east (local) of it, on T's floor
			Vector3 l = W(s.shelfT.pos);
			Put(mo, (l.x + 70, l.y, 0), 180);
			mo.A_SetHealth(50);
			Keys(WALKKEY);
		}
		if (Seg(24) && tt == 23)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check("thingTakenInT", !s.shelfT && HasKey(mo), Where(mo));
		}
		if (At()) Check("thingThenGoneInU", !s.shelfU && !s.shelfPit && !s.shelfBack && HasKey(mo), s.shelfU ? "still there " .. V3(s.shelfU.pos) : "gone");
		if (At()) { mo.A_SetHealth(100); Again(mo); }
		TrayT(mo);
	}
	// the niche's tray in T's floor is no trap: stood over its middle, then walking east (local) and west, he is on T's
	// floor again
	double trayZ;
	void TrayT(PlayerPawn mo)
	{
		if (At())
		{
			Vector3 l = W(s.shelfT.pos);
			Put(mo, (l.x, l.y, 0), 0);
			mo.FindFloorCeiling();
			Keys();
			trayZ = 0;
		}
		if (Seg(20) && tt == 19) { trayZ = mo.pos.z; Info("over the tray's middle in T: " .. Where(mo)); Keys(WALKKEY); }
		if (Seg(40) && tt == 39)
		{
			Keys();
			mo.vel.xy = (0, 0);
			Check("trayNoTrap", InT(mo.pos) && abs(mo.pos.z) < 0.01 && LX(mo.pos) > 80,
				String.Format("his feet over the tray %.2f; then walked east: ", trayZ) .. Where(mo));
		}
		if (At()) { mo.A_SetHealth(100); Again(mo); }
	}
	// the bath's open doorway in T (from the side lab's SIDE2, taken out 2026-12-22): an opening 53.3 high in T's wall, its
	// sill 40 up: from T's floor he does not get into it, walking or running, and held at its sill 56 tall he does not
	// fit (52 tall, the control, does)
	void BathWay(PlayerPawn mo)
	{
		double x = t.user_dx + 272, y = t.user_oy + 64;         // (local: the doorway's west edge; 64 out of U's floor)
		for (int k = 0; k < 2; k++)
		{
			if (At()) { Put(mo, (x - 40, y, 0), 0); Keys(k ? RUNKEY : WALKKEY); }
			if (Seg(40) && tt == 39)
			{
				Keys();
				mo.vel = (0, 0, 0);
				Check(k ? "bathWayFromTheFloorRun" : "bathWayFromTheFloor", InT(mo.pos) && LX(mo.pos) < x - mo.radius + 0.5 && LX(mo.pos) > x - 30 && mo.pos.z < 0.5, Where(mo));
			}
		}
		for (int k = 0; k < 2; k++)
		{
			double hgt = k == 0 ? 56 : 52;
			if (At()) { Put(mo, (x - 40, y, 40.5), 0); mo.bNoGravity = true; mo.height = hgt; }
			if (Seg(40))
			{
				mo.vel = (0, 0, 0);
				mo.height = hgt;
				mo.TryMove(W2((LX(mo.pos) + 4, y)), 0);
				if (tt == 39)
				{
					if (k == 0) Check("bathWayStopsHim", LX(mo.pos) < x - mo.radius + 0.5, "56 tall at the sill, moved east 40 tics: " .. Where(mo));
					else Check("bathWayLetsA52Through", LX(mo.pos) > x + mo.radius, String.Format("52 tall, the control: floorz %.2f ceilingz %.2f; ", mo.floorz, mo.ceilingz) .. Where(mo));
					mo.bNoGravity = false;
					mo.height = mo.Default.height;
				}
			}
		}
	}
	// a door carried (the clocked door, taken from the fitters' trial frame THEN: in his hands it is out of that frame, where
	// the turn below would not count: map22.zs, Quiet): down through the frame and back, USE everywhere in
	// the room and in T (nothing takes a door there), out of the door: still in his hands
	void UseAround(PlayerPawn mo, string name)
	{
		int took = 0;
		for (int k = 0; k < 8; k++)
		{
			mo.angle = WA(45 * k);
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
			Free(mo);
			Vector2 at = (-192, OFF + 1064);
			PutW(mo, (at, level.PointInSector(at).floorplane.ZatPoint(at)), 90);
			PressUse(mo);
		}
		if (At()) Check("carryTookTheClockedDoor", Carrying(), h.said);
		if (At()) { Put(mo, (136, 300, 0), 90); DoorOpen(); }
		if (At()) UseAround(mo, "carryNoPlaceInU");
		FrameIn(mo, "carryWalk", (136, t.user_fy1 - 40, 0), 90, 0, WALKKEY);
		if (At()) Check("carryStillInHandsInT", Carrying() && InT(mo.pos), Where(mo));
		if (At()) UseAround(mo, "carryNoPlaceInT");
		BackSpan(mo, "carryBack", 136, 270, WALKKEY);
		if (At()) Check("carryStillInHandsBack", Carrying() && InU(mo.pos), Where(mo));
		if (At()) { Put(mo, (136, RIM_Y(), 0), 270); DoorOpen(); }
		WalkOut(mo, "carryWalkOut");
		if (At()) Check("carryStillInHandsInTheHall", Carrying(), Where(mo));
	}
	// the turn (MAP22's: the two times joined, then.zs joinedAt; map22.zs AjarDayReturn) while he stands in T: nothing of
	// it comes to T; then back by the frame as ever
	int Monsters(int zone)        // 1 in the room (and its bath), 2 in T, 3 in the pit
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && (zone == 1 ? InU(a.pos) : zone == 2 ? InT(a.pos) : InPit(a.pos))) n++;
		return n;
	}
	int inRoom, inTOrPit;
	void Watch()
	{
		inRoom = max(inRoom, Monsters(1));
		inTOrPit = max(inTOrPit, Monsters(2) + Monsters(3));
	}
	void TurnInT(PlayerPawn mo)
	{
		if (At())
		{
			PutW(mo, TP(136, 60, 0), WA(90));
			let th = AjarThenHandler.Get();
			Check("noTurnYet", !AjarDayReturn.Get().turned && th.joinedAt < 0, String.Format("joinedAt %d", th.joinedAt));
			th.joinedAt = level.maptime;                    // (as the clocked door hung in a twinned frame does)
			inRoom = inTOrPit = 0;
		}
		if (Seg(70))
		{
			Watch();
			if (tt == 69)
			{
				let dr = AjarDayReturn.Get();
				Check("turnWhileInT", dr.turned && dr.turnedAt > level.maptime - 70 && InT(mo.pos) && mo.health == 100,
					String.Format("turned %d at %d; said: %s; ", dr.turned, dr.turnedAt, h.said) .. Where(mo));
				Check("turnInTNobodyCame", inTOrPit == 0 && inRoom == 0, String.Format("monsters in the room %d, in T or the pit %d", inRoom, inTOrPit));
				mo.angle = WA(270);
				StartBack(mo);
				Keys(WALKKEY);
			}
		}
		if (Seg(150))
		{
			Watch();
			WatchBack(mo, "turnInTBack");
			if (tt == 149) Check("turnInTBackDone", spanEnded, Where(mo));
		}
	}
	void TurnInSpan(PlayerPawn mo)
	{
		if (At())
		{
			PutW(mo, TP(136, 60, 0), WA(270));
			StartBack(mo);
			turnAtSpan = AjarSide.SPAN_TICS / 2;
			Keys(WALKKEY);
		}
		if (Seg(150))
		{
			Watch();
			WatchBack(mo, "turnInSpan");
			if (tt == 149)
			{
				let dr = AjarDayReturn.Get();
				Check("turnInSpanDone", spanEnded && dr.turned && dr.turnedAt > s.frameBackTic && dr.turnedAt <= s.spanEndTic,
					String.Format("the move back at %d, the turn at %d, the span's end at %d: ", s.frameBackTic, dr.turnedAt, s.spanEndTic) .. Where(mo));
			}
		}
	}
	// the hall's company kept out: the door held open, an imp and a zombieman set on him from the hall, and the turn's
	// own ambush of the hall woken by him standing at the rim, for 350 tics: no monster in the room, T or the pit
	Actor imp, zombie;
	void Quiet(PlayerPawn mo)
	{
		if (At())
		{
			Put(mo, (136, RIM_Y(), 0), 270);
			mo.player.cheats &= ~CF_NOTARGET;
			DoorOpen();
			imp = Actor.Spawn("DoomImp", W((144, 224, 0)));
			zombie = Actor.Spawn("ZombieMan", W((60, 224, 0)));
			if (imp) { imp.target = mo; imp.SetState(imp.SeeState); }
			if (zombie) { zombie.target = mo; zombie.SetState(zombie.SeeState); }
			inRoom = inTOrPit = 0;
		}
		if (Seg(350))
		{
			DoorOpen();
			Watch();
			mo.A_SetHealth(100);
			if (tt == 349)
			{
				int hall = 0;
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && InHall(a.pos) && abs(LX(a.pos) - 144) < 400) hall++;
				Check("monstersKeptOut", inRoom == 0 && inTOrPit == 0 && imp && imp.health > 0 && !InU(imp.pos) && !InT(imp.pos),
					String.Format("monsters in the room %d, in T or the pit %d; the imp %s; %d alive in the hall near the door", inRoom, inTOrPit, imp ? Where(imp) : "gone", hall));
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	void Mode18(PlayerPawn mo)
	{
		DoorWatch();
		ShelfU(mo);
		DoorOpens(mo);
		DoorWalk(mo);
		double ys = t.user_fy1;
		FrameIn(mo, "doorEndWalk", (136, ys - 40, 0), 90, 0, WALKKEY);
		FrameIn(mo, "doorEndRun", (136, ys - 60, 0), 90, 0, RUNKEY);
		FrameIn(mo, "doorEndEyesUp20", (136, ys - 40, 0), 90, -20, WALKKEY);
		FrameIn(mo, "doorEndEyesDown20", (136, ys - 40, 0), 90, 20, WALKKEY);
		FrameIn(mo, "doorEndEyesDown90", (136, ys - 40, 0), 90, 90, WALKKEY);
		FrameIn(mo, "slant30", (220, 333, 0), 120, 0, WALKKEY);
		FrameIn(mo, "sideStepIn", (186, 470, 0), 180, 0, WALKKEY, 6);
		FrameIn(mo, "sideStepInEyesDown20", (186, 470, 0), 180, 20, WALKKEY, 6);
		Rim(mo);
		Across(mo, "walkAcrossThe64", (216, 470, 0), 180, 40, WALKKEY);
		Across(mo, "runAcrossThe64", (216, 470, 0), 180, 25);
		Across(mo, "runAlongThe153", (136, ys - 60, 0), 90, 40);
		BackSpan(mo, "backWalk", 136, 270, WALKKEY);
		BackSpan(mo, "backRun", 136, 270, RUNKEY);
		BackSpan(mo, "backWalkEyesUp20", 136, 270, WALKKEY, -20);
		BackSpan(mo, "backWalkEyesDown20", 136, 270, WALKKEY, 20);
		BackSpan(mo, "backRunEyesUp20", 136, 270, RUNKEY, -20);
		BackSpan(mo, "backRunEyesDown20", 136, 270, RUNKEY, 20);
		BackSpan(mo, "backWalkSlant20", 120, 290, WALKKEY, 0, 5);
		BackSpan(mo, "backRunSlant20", 120, 290, RUNKEY, 0, 5);
		if (At()) Put(mo, (136, RIM_Y(), 0), 270);
		RoundTrip(mo, "roundTrip1");
		RoundTrip(mo, "roundTrip2");
		WalkOut(mo, "walkOutByTheDoor");
		ShelfT(mo);
		BathWay(mo);
		Carry(mo);
		TurnInT(mo);
		TurnInSpan(mo);
		Quiet(mo);
		if (At())
		{
			Check("doorStaysOpenToTheEnd", DoorTop() > 107.9 && forced == 0,
				String.Format("its top %.1f, %d tics after USE (the turn and the hall's company between); the tests had to open it on %d tics", DoorTop(), tic - useTic, forced));
			Done("side22");
		}
	}

	// === MODE 19: pictures ===========================================================================================
	int vn;
	void View(PlayerPawn mo, string what, Vector3 eye, double a, double p, double r = 0)
	{
		Info(String.Format("view %d: %s; eye %s a%.2f p%.2f r%.2f", vn, what, V3(eye), a, p, r));
		Hold(mo, eye, a, p, r);
	}
	// a view from a local eye toward a local point
	void ViewTo(PlayerPawn mo, string what, Vector3 eye, Vector3 at)
	{
		Vector3 e = W(eye), d = W(at) - e;
		View(mo, what, e, VectorAngle(d.x, d.y), -atan2(d.z, d.xy.Length()));
	}
	bool ViewAt(int n) { return tic == 20 + 70 * n; }
	void Pair(string what, int a, int b) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST pair %s %d %d", what, a, b); }
	void FramePair(PlayerPawn mo, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (U, in the hole just over the move's plane)", W(eye), WA(a), p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.FrameView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. ": the tic of the move (T, out of the standing frame)", W(s.rEye), WA(s.rView.x), s.rView.y, s.rView.z);
			Pair("in: " .. what, n, n + 1);
		}
	}
	void BackPair(PlayerPawn mo, int n, string what, Vector3 eye, double a, double p)
	{
		if (ViewAt(n)) { vn = n; View(mo, what .. ": the tic before (T, in the standing frame just short of its plane)", W(eye), WA(a), p); }
		if (ViewAt(n + 1))
		{
			vn = n + 1;
			s.FrameBackView(t, eye, (0, 0, 0), a, p, 0);
			View(mo, what .. ": the tic of the move (U, in the hole)", W(s.rEye), WA(s.rView.x), s.rView.y, s.rView.z);
			Pair("back: " .. what, n, n + 1);
		}
	}
	// T's points in the local frame (for the pairs, which work there)
	Vector3 TL(double x, double yt, double z) { return (t.user_dx + x, t.user_oy + yt, z); }
	void Mode19(PlayerPawn mo)
	{
		double zm = t.user_fzm + 0.01;
		// open as the copies have it; shut for the hall's two; then opened by a real USE (tic 1180) and left to itself
		if (tic < 20 + 70 * 15 - 35) DoorOpen(); else if (tic < LATE_USE) DoorShut();
		if (ViewAt(0)) { vn = 0; View(mo, "U from its door: the frame lying in its floor, the niche over the bed's head", W((144, 306, 41)), WA(90), 12); }
		if (ViewAt(1)) { vn = 1; ViewTo(mo, "U: up at the niche and its thing, from beside the bed", (110, 470, 41), (40, 576, 86)); }
		if (ViewAt(2)) { vn = 2; View(mo, "U: at the rim, its door end, looking down into it", W((136, t.user_fy1 - 18, 41)), WA(90), 60); }
		FramePair(mo, 3, "eyes down, facing the back wall", (136, 470, zm), 90, 90);
		FramePair(mo, 5, "eyes level, facing the back wall", (136, 470, zm), 90, 0);
		if (ViewAt(7)) { vn = 7; ViewTo(mo, "T after the drop: the wall U's floor is, the bed, the table and the lamp out of it, the standing frame in it", TL(220, 125, 60), TL(70, 0, 50)); }
		if (ViewAt(8)) { vn = 8; View(mo, "T: up at the door overhead (U's door in T's ceiling)", TP(144, 110, 41), WA(90), -70); }
		if (ViewAt(9))
		{
			vn = 9;
			Vector3 st = s.shelfT ? W(s.shelfT.pos) : (0, 0, 0);
			ViewTo(mo, "T: the niche's thing at his feet, in its tray in the floor", (st.x + 90, st.y - 20, 41), (st.x, st.y, -13));
		}
		BackPair(mo, 10, "walking into the standing frame, eyes level", TL(136, t.FramePlaneT() - t.user_oy + 0.01, 70), 270, 0);
		static const string spanSay[] = { "middle", "end: standing at the rim, facing the door" };
		for (int k = 0; k < 2; k++) if (ViewAt(12 + k))
		{
			vn = 12 + k;
			int at = k == 0 ? AjarSide.SPAN_TICS / 2 : AjarSide.SPAN_TICS;
			s.FrameBackView(t, TL(136, t.FramePlaneT() - t.user_oy - 0.01, 64.33), (0, 0, 0), 270, 0, 0);
			s.SpanSetup(t, W(s.rEye), WA(s.rView.x), s.rView.y, s.rView.z, mo.ViewHeight);
			Vector3 e, v;
			[e, v] = s.SpanPose(at);
			View(mo, String.Format("the span back, tic %d of %d (%s)", at, AjarSide.SPAN_TICS, spanSay[k]), e, v.x, v.y, v.z);
		}
		if (ViewAt(14)) { vn = 14; ViewTo(mo, "the hall: 106's door open, from along the hall", (380, 224, 41), (144, 288, 50)); }
		if (ViewAt(15)) { vn = 15; ViewTo(mo, "the hall: 106's door shut, from along the hall", (380, 224, 41), (144, 288, 50)); }
		if (ViewAt(16)) { vn = 16; ViewTo(mo, "the hall: from before the door, shut", (144, 200, 41), (144, 300, 50)); }
		// after his play of 2026-12-21: the door opened by USE and left 2000 tics, from U and the same view in T; the
		// niche from the bed; the bath through its open doorway from U and from T (smoke_MAP22_19.cfg: the 17th picture
		// at tic 3270, then one each 70)
		if (tic == LATE_USE)
		{
			Put(mo, (144, 248, 0), 90);
			PressUse(mo);
			Info(String.Format("USE on 106's door at tic %d (its top %.1f)", tic, DoorTop()));
		}
		if (LateAt(17)) { vn = 17; ViewTo(mo, "U: the niche and its thing from the bed (on the quilt)", (60, 470, 61), (36, 582, 86)); }
		if (LateAt(18))
		{
			vn = 18;
			ViewTo(mo, String.Format("U: the room's door, %d tics after USE (its top %.1f), from the room", tic - LATE_USE, DoorTop()), (230, 470, 41), (144, 296, 50));
		}
		if (LateAt(19))
		{
			vn = 19;
			TView(mo, String.Format("T: the same view turned (the door overhead), %d tics after USE (its top %.1f)", tic - LATE_USE, DoorTop()), (230, 470, 41), (144, 296, 50));
			Pair("the door long after USE, U and T", 18, 19);
		}
		if (LateAt(20)) { vn = 20; ViewTo(mo, "U: the bath through its open doorway (its tub and sink)", (190, 480, 41), (400, 480, 30)); }
		if (LateAt(21))
		{
			vn = 21;
			TView(mo, "T: the same view turned (the bath's doorway in T's wall, on its side)", (190, 480, 41), (400, 480, 30));
			Pair("the bath through its doorway, U and T", 20, 21);
		}
		if (LateAt(22))
		{
			Check("side22DoorOpenLate", DoorTop() > 107.9, String.Format("its top %.1f, %d tics after USE", DoorTop(), tic - LATE_USE));
			Done("side22Pictures");
		}
	}
	const LATE_USE = 1180;
	bool LateAt(int n) { return tic == 3240 + 70 * (n - 17); }
	// the view in T that the copy has for a local eye in U looking at a local point (T is U turned by AjarSideTurn.Turned)
	void TView(PlayerPawn mo, string what, Vector3 eye, Vector3 at)
	{
		Vector3 d = at - eye;
		double a = VectorAngle(d.x, d.y), p = -atan2(d.z, d.xy.Length());
		Vector3 f = t.TurnD(AjarSide.SFwd(a, p)), u = t.TurnD(AjarSide.SUp(a, p, 0));
		Vector3 v = AjarSide.SAngles(f, u);
		View(mo, what, W(t.Turned(eye)), WA(v.x), v.y, v.z);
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
			// (room 106's turn: the one with the shelf; the lobby's two frames are AjarSideTurn things too)
			let it = ThinkerIterator.Create("AjarSideTurn");
			AjarSideTurn ti;
			while (ti = AjarSideTurn(it.Next())) if (ti.user_shelfz > 0) t = ti;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.IsClocked() && !d.IsShadow()) clocked = d;
			Check("side22Turn", t && s && t.user_yaw == 180 && t.HasFrame(), String.Format("turn %d side %d", t != null, s != null));
			if (!t || !s) { Done("side22"); return; }
			Check("side22ThingPlaced", s.shelfU && s.shelfT && s.shelfU.GetClass() == "AjarKey1" && s.shelfT.GetClass() == "AjarKey1"
				&& s.shelfU.radius == AjarSide.SHELF_R && s.shelfPit && s.shelfBack && !HasKey(mo),
				s.shelfU ? s.shelfU.GetClassName() .. " " .. V3(s.shelfU.pos) : "none");
			Info("start " .. Where(mo));
		}
		cur = 2;
		if (mode == 18) Mode18(mo);
		else if (mode == 19) Mode19(mo);
		if (holding) Apply(mo);
		Drive(mo);
	}
}
