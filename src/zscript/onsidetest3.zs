// The side lab, step 2's tests for map SIDEE: Entryway's first hall on its side (tools/map_sidee.py, in the classic
// package; the turn tools/onside_slope.py; the move onside.zs; PLAN.md, "The side lab, step 2").
//   MAP=SIDEE MODE=n tools/smoke.sh (TIMEOUT 400 for the picture mode)
//   1  way A by the player's own moves: out of the throat onto the ledge walking and running, at 15 degrees, eyes 20 up
//      and down (eye, view and speed carried, lands unharmed on T's floor, U's north wall, not stuck)
//   2  pictures (tools/smoke_SIDEE_2.cfg, a screenshot at 50 + 70 n; the automap ones toggled by the cfg): the hall from
//      the throat; the tic before and after the move from one eye (pairs for tools/onside_compare.py); T from his
//      standing eye; the automaps
// The throat x -128..-64, y 576..704 (floor 56: the start ledge's); U the box x -384..256, y 704..1280; T at x 2048.

class OnSide3Test : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const MOUTH_X = -96.0;
	const MOUTH_Y = 704.0;
	const LEDGE = 56.0;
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
			Info("start " .. Where(mo));
		}
		cur = 2;
		if (mode == 1) Mode1(mo);
		else if (mode == 2) Mode2(mo);
		if (holding) Apply(mo);
		Drive(mo);
	}
}
