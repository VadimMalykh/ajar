// The side lab's tests (map SIDE: tools/map_side.py; the move onside.zs; PLAN.md, "The side lab, step 1: the box").
//   MAP=SIDE MODE=n tools/smoke.sh (TIMEOUT 600 for the picture modes)
//   1  the fall (S1), by the player's own moves: straight walking and running, at 30 degrees, eyes 20 up and 20 down;
//      box B: from the ceiling's frame straight into the floor's and out (S2) walking
//   2  pictures of the fall: each case's view upright and turned from one eye (the turn's own error), and the real
//      walk's and run's three frames (the tic before the move, its tic, the tic after); tools/smoke_SIDE_2.cfg takes
//      one screenshot at 50 + 70 n; tools/onside_compare.py reads the "pair" lines and counts the pixels
//   3  the way back (S2) and the hands at the floor frame (S3), by the player's own moves and real USE presses
//   4  pictures of the way back, the look up at the ceiling's frame, down into the floor's, the lid, the frame shut
//   5  things (S4): the lamp's looks, the pickup, the imp on its wall (checks and pictures; its throw, his harm, its
//      being shot, its death and corpse)
//   6  box B's imp as played: 15 views from five eyes on T's floor while it walks (tools/smoke_SIDE_6.cfg), every tic
//      its body and card inside T; then pairs of the upright imp in U and the card on its wall from matched eyes; then
//      the lean: a frozen imp from eyes on its axis, 5, 15, 25 off it, and walks across it, each also as a stencil
//      (tools/onside_lean.py measures the card's length in those); every tic the lean's turn, the three angles' card
//      and the length seen
// Box A: oy 0, far side x 64..128 (201, RED hung in hall 1's frame 101), north frame 102 at x 160..224 (BLUE, its far
// side 202 in hall 2); T at x 1024. Box B: oy 3072, both at x 96..160, frames 103 (GREEN), 104 (YELLOW, far side 204).

class OnSideTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	int tic, cur, tt, checks, fails, mode;
	bool finished;
	AjarSide s;
	AjarHandler h;
	AjarSideTurn ta, tb;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "SIDE"; }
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
	void Info(string s) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info %s", s); }
	void Done(string what)
	{
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails);
		finished = true;
		s.hold = false;
	}

	AjarSideTurn Box(int oy)
	{
		let it = ThinkerIterator.Create("AjarSideTurn");
		AjarSideTurn t;
		while (t = AjarSideTurn(it.Next())) if (t.user_oy == oy) return t;
		return null;
	}
	// the lid's sector shows a leaf
	bool LidShown(AjarSideTurn t)
	{
		let it = level.CreateSectorTagIterator(t.user_lidtag);
		int i = it.Next();
		return i >= 0 && level.sectors[i].GetTexture(t.user_lidceil ? Sector.ceiling : Sector.floor)
			!= TexMan.CheckForTexture(t.TexName(t.user_lidplain), TexMan.Type_Any);
	}

	string Where(Actor a)
	{
		if (!a) return "gone";
		string place = "?";
		if (ta.InT(a.pos) || tb.InT(a.pos)) place = "T";
		else if (ta.InU(a.pos) || tb.InU(a.pos)) place = "U";
		else if (a.pos.x >= 0 && a.pos.x <= 256)
		{
			for (int k = 0; k < 2; k++)
			{
				double oy = k ? tb.user_oy : ta.user_oy;
				if (a.pos.y < oy - 360 && a.pos.y > oy - 720) place = "hall1";
				if (a.pos.y > oy + 800 && a.pos.y < oy + 1160) place = "hall2";
			}
		}
		return String.Format("%s (%.1f,%.1f,%.1f) a%.1f p%.1f r%.1f v(%.1f,%.1f,%.1f) hp%d", place, a.pos.x, a.pos.y, a.pos.z,
			a.angle, a.pitch, a.roll, a.vel.x, a.vel.y, a.vel.z, a.health);
	}
	string V3(Vector3 v) { return String.Format("(%.2f,%.2f,%.2f)", v.x, v.y, v.z); }

	// --- the player's controls ---------------------------------------------------------------------------------------
	int fwd, side, usePress;
	double turnPitch;
	void Keys(int f = 0) { fwd = f; side = 0; }
	void Drive(PlayerPawn mo)
	{
		let pl = mo.player;
		pl.cmd.forwardmove = fwd;
		pl.cmd.sidemove = side;
		pl.cmd.buttons = usePress > 0 ? BT_USE : 0;
		if (usePress > 0) usePress--;
		// (a command set here is not the one the player's think reads: moved by hand, as partstest.zs does)
		if (fwd || side) mo.HandleMovement();
		if (turnPitch)
		{
			pl.cmd.pitch = int(-turnPitch * 65536 / 360);
			mo.CheckPitch();
			pl.cmd.pitch = 0;
			turnPitch = 0;
		}
	}

	// the eye of a pose -> the player put there, held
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

	// a stand in box t's hall 1, `back` from the frame's mouth along angle a (the crossing's direction)
	void Approach(PlayerPawn mo, AjarSideTurn t, double a, double pitch, double back)
	{
		Free(mo);
		Vector2 m = (t.user_sx + 32, t.user_oy - 384);
		Vector2 at = m - Actor.AngleToVector(a) * back;
		mo.SetOrigin((at.x, at.y, 0), false);
		mo.angle = a; mo.pitch = pitch; mo.roll = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		mo.A_SetHealth(100);
	}

	// === MODE 1: the fall ========================================================================================
	int movesWas, backsWas, landTic, caseTic;
	Vector3 landAt;
	void Fall(PlayerPawn mo, AjarSideTurn t, string name, double a, double pitch, int key, double back)
	{
		if (At())
		{
			Approach(mo, t, a, pitch, back);
			movesWas = s.moves; backsWas = s.backs; landTic = 0;
			Keys(key);
			caseTic = tic;
		}
		if (Seg(140))
		{
			if (s.moves == movesWas + 1 && s.moveTic == level.maptime - 1 && tt < 139)
			{
				// the tic after the move: what the engine made of it
				s.TurnView(t, s.preEye, s.preVel, s.preAngle, s.prePitch, s.preRoll);
				Vector3 want = s.rEye;
				Check(name .. "Moved", t.InT(mo.pos), Where(mo) .. "; before: eye " .. V3(s.preEye) .. String.Format(" a%.1f p%.1f", s.preAngle, s.prePitch));
				Check(name .. "EyeKept", (s.postEye - want).Length() < 0.01, "eye " .. V3(s.postEye) .. ", the turned " .. V3(want)
					.. "; a tic later " .. V3((mo.pos.x, mo.pos.y, mo.player.viewz)));
				// (the view's frame as the engine draws it, in the stretched space: turned rigidly there)
				Vector3 fu = AjarSide.SFwd(s.preAngle, s.prePitch), uu = AjarSide.SUp(s.preAngle, s.prePitch, s.preRoll);
				Vector3 ft = AjarSide.SFwd(s.postAngle, s.postPitch), ut = AjarSide.SUp(s.postAngle, s.postPitch, s.postRoll);
				double ef = (ft - t.TurnD(fu)).Length(), eu = (ut - t.TurnD(uu)).Length();
				Check(name .. "ViewTurned", ef < 0.001 && eu < 0.001, String.Format("after a%.1f p%.1f r%.1f; forward off by %.4f, up by %.4f", s.postAngle, s.postPitch, s.postRoll, ef, eu));
				Check(name .. "SpeedTurned", (s.postVel - t.TurnV(s.preVel)).Length() < 0.01 && s.postVel.z < -1,
					"before " .. V3(s.preVel) .. ", after " .. V3(s.postVel));
				Keys();
				// the view is his at once: a turn of the mouse moves it
				turnPitch = -10;
			}
			if (s.moves == movesWas + 1 && s.moveTic == level.maptime - 2 && tt < 138)
				Check(name .. "ViewFree", abs(mo.pitch - (s.postPitch - 10)) < 1.5 || (s.postPitch > 89 && mo.pitch < 89.9),
					String.Format("pitch after the move %.1f, now %.1f (a mouse turn of 10 up)", s.postPitch, mo.pitch));
			if (!landTic && s.moves == movesWas + 1 && t.InT(mo.pos) && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0)
			{
				landTic = level.maptime; landAt = mo.pos;
				Check(name .. "Landed", landTic - s.moveTic < 60, String.Format("%d tics after the move, ", landTic - s.moveTic) .. Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
				Check(name .. "RollEased", abs(mo.roll) < 0.01 || landTic - s.moveTic < AjarSide.ROLL_TICS,
					String.Format("roll %.2f at landing (%.1f after the move)", mo.roll, s.postRoll));
			}
			if (tt == 139)
			{
				Check(name .. "Fell", s.moves == movesWas + 1 && landTic > 0, String.Format("moves %d (were %d), landed %d; ", s.moves, movesWas, landTic) .. Where(mo));
				Check(name .. "Unrolled", abs(mo.roll) < 0.01, String.Format("roll %.2f", mo.roll));
				Keys();
			}
		}
	}
	// box B: the fall from the ceiling's frame straight into the floor's, and out into hall 2 walking
	void Through(PlayerPawn mo)
	{
		if (At())
		{
			Approach(mo, tb, 90, 0, 160);
			movesWas = s.moves; backsWas = s.backs;
			Keys(WALKKEY);
		}
		if (Seg(150))
		{
			if (s.moves == movesWas + 1 && s.moveTic == level.maptime - 1) Keys();
			if (s.backs == backsWas + 1 && s.backTic == level.maptime - 1)
			{
				Check("throughOut", mo.pos.y > tb.user_oy + 832 && mo.pos.y < tb.user_oy + 1152 && mo.pos.x > 0 && mo.pos.x < 256,
					String.Format("%d tics after the fall began; ", s.backTic - s.moveTic) .. Where(mo));
				Check("throughUpright", abs(mo.pitch) < 0.5 && abs(Actor.DeltaAngle(mo.angle, 90)) < 0.5 && abs(mo.roll) < 0.01, Where(mo));
				Check("throughWalksOut", mo.vel.y > 8 && abs(mo.vel.z) < 0.01, "speed " .. V3(mo.vel) .. String.Format(" (falling %.1f before)", -s.preVel.z));
			}
			if (tt == 149)
			{
				Check("throughCame", s.backs == backsWas + 1, Where(mo));
				Check("throughNoHarm", mo.health == 100, Where(mo));
				Check("throughNotStuck", mo.pos.y > tb.user_oy + 900, Where(mo));
			}
		}
	}
	void Falls(PlayerPawn mo)
	{
		Fall(mo, ta, "straightWalk", 90, 0, WALKKEY, 160);
		Fall(mo, ta, "straightRun", 90, 0, RUNKEY, 160);
		Fall(mo, ta, "slant30", 60, 0, WALKKEY, 160);
		Fall(mo, ta, "eyesUp20", 90, -20, WALKKEY, 160);
		Fall(mo, ta, "eyesDown20", 90, 20, WALKKEY, 160);
		Fall(mo, ta, "slant30Run", 120, 0, RUNKEY, 200);
		Through(mo);
		if (At()) Done("sideFall");
	}

	// === views (MODE 2, 4, 5): one pose each 70 tics, held ===========================================================
	int vn;
	void View(PlayerPawn mo, string what, Vector3 eye, double a, double p, double r = 0)
	{
		Info(String.Format("view %d: %s; eye %s a%.2f p%.2f r%.2f", vn, what, V3(eye), a, p, r));
		Hold(mo, eye, a, p, r);
	}
	// the n-th view's tic (pose at 20 + 70 n; the screenshot near 50 + 70 n)
	bool ViewAt(int n) { return tic == 20 + 70 * n; }
	void Pair(string what, int a, int b) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST pair %s %d %d", what, a, b); }

	// a pose in box t's U and its turned self: views n and n + 1
	void TurnPair(PlayerPawn mo, AjarSideTurn t, int n, string what, Vector3 eye, double a, double p)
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

	// MODE 2's walks first (no pictures): the eye and view of the frames k - 1, k (the tic before the move) and k + 1
	double wX[6], wY[6], wZ[6], wA[6], wP[6], wR[6];
	// the player's eye and view as each tic began (the state the frame before it showed), by maptime % 4
	double hX[4], hY[4], hZ[4], hA4[4], hP4[4], hR4[4];
	void Keep(int k, Vector3 e, double a, double p, double r) { wX[k] = e.x; wY[k] = e.y; wZ[k] = e.z; wA[k] = a; wP[k] = p; wR[k] = r; }
	Vector3 WEye(int k) { return (wX[k], wY[k], wZ[k]); }
	void Walked(PlayerPawn mo, int k, int key, double a)
	{
		if (At())
		{
			Approach(mo, ta, a, 0, 160);
			movesWas = s.moves;
			Keys(key);
		}
		if (Seg(90))
		{
			// (this handler runs before AjarSide's: at the move's tic + 1 the state now is frame k + 1, the move's
			// preEye frame k, and the state as tic k began (kept by maptime) frame k - 1)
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
	const W0 = 4;       // MODE 2's first view after the walks
	void Pictures1(PlayerPawn mo)
	{
		if (tic < 20 + 70 * W0)
		{
			Walked(mo, 0, WALKKEY, 90);
			Walked(mo, 1, RUNKEY, 90);
			return;
		}
		Vector3 cr = (ta.user_sx + 32, ta.user_oy - 10, 41);
		if (ViewAt(W0)) { vn = W0; View(mo, "hall 1, the door hung, U through it", (ta.user_sx + 32, ta.user_oy - 560, 41), 90, 0); }
		TurnPair(mo, ta, W0 + 1, "straight", cr, 90, 0);
		TurnPair(mo, ta, W0 + 3, "slant30", (ta.user_sx + 24, ta.user_oy - 10, 41), 60, 0);
		TurnPair(mo, ta, W0 + 5, "eyesUp20", cr, 90, -20);
		TurnPair(mo, ta, W0 + 7, "eyesDown20", cr, 90, 20);
		TurnPair(mo, ta, W0 + 9, "slant30other", (ta.user_sx + 40, ta.user_oy - 10, 41), 120, 10);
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
		// the same eye in U and T with the player's own view: the roll's sign told by a view that needs one
		if (ViewAt(W0 + 17)) Done("sidePictures1");
	}

	// === MODE 3: the way back and the hands =========================================================================
	AjarDoor blue;
	// a point of T's floor: x along the box, yt U's height (T's y is U's height times k)
	Vector3 TFloor(AjarSideTurn t, double x, double yt) { return (t.user_dx + x, TY(t, yt), 0); }
	double TY(AjarSideTurn t, double yt) { return t.user_oy + t.K() * yt; }
	void StandT(PlayerPawn mo, AjarSideTurn t, double x, double yt, double a, double p, double z = 0)
	{
		Free(mo);
		mo.SetOrigin(TFloor(t, x, yt) + (0, 0, z), false);
		mo.angle = a; mo.pitch = p; mo.roll = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	// measured, not a check: walking or running on across the open floor frame (64 wide), does he fall in?
	void Across(PlayerPawn mo, string name, int key)
	{
		if (At())
		{
			StandT(mo, ta, ta.user_nx - 40, 48, 0, 0);
			backsWas = s.backs;
			Keys(key);
		}
		if (Seg(70))
		{
			if (tt == 69)
			{
				Keys();
				Info(String.Format("%s on across the open floor frame: %s; ", name, s.backs > backsWas ? "fell in" : "crossed it") .. Where(mo));
			}
		}
	}

	void Back(PlayerPawn mo, string name, double pitch)
	{
		// from the floor west of the hole (x nx - 40), walking east onto it
		if (At())
		{
			StandT(mo, ta, ta.user_nx - 40, 48, 0, 0);
			backsWas = s.backs;
			mo.A_SetHealth(100);
			Keys(WALKKEY);
		}
		if (Seg(100))
		{
			if (fwd && mo.pos.x >= ta.user_dx + ta.user_nx + 32)
			{
				// he stops over the hole (walking on, he would cross it: Across)
				Keys();
				mo.vel.xy = (0, 0);
				if (pitch > 80) { mo.angle = 90; mo.pitch = 90; }
			}
			if (s.backs == backsWas + 1 && s.backTic == level.maptime - 1)
			{
				Keys();
				Check(name .. "CameOut", mo.pos.y > ta.user_oy + 816 && mo.pos.y < ta.user_oy + 900 && mo.pos.x > ta.user_nx && mo.pos.x < ta.user_nx + 64,
					String.Format("%d tics; ", s.backTic - caseTic) .. Where(mo) .. "; in T: eye " .. V3(s.preEye) .. " speed " .. V3(s.preVel));
				// (eyes down into it he comes out upright at once, looking north; eyes level, the picture kept leaves him
				// rolled a quarter, eased off as on the fall: checked at the case's end)
				if (pitch > 80)
					Check(name .. "UprightAtOnce", abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.5 && abs(Actor.DeltaAngle(mo.angle, 90)) < 0.5, Where(mo));
				else
					Info(name .. ": out rolled, " .. Where(mo));
				// (the speed turned as the copy is: S^-1 R S, the fall's speed times k as a walk)
				Check(name .. "WalksOutAtItsFallingSpeed", abs(mo.vel.y + ta.K() * s.preVel.z) < 0.01 && mo.vel.y > 4, "speed " .. V3(mo.vel) .. " from " .. V3(s.preVel));
			}
			if (tt == 99)
			{
				Check(name .. "Back", s.backs == backsWas + 1, Where(mo));
				Check(name .. "NoHarm", mo.health == 100, Where(mo));
				Check(name .. "NotStuck", mo.pos.y > ta.user_oy + 860, Where(mo));
				Check(name .. "Upright", abs(mo.roll) < 0.01 && abs(mo.pitch) < 0.5, Where(mo));
			}
		}
		if (At()) caseTic = tic;
	}
	// a real press of USE looking down at (x, yt) of T's floor from where he stands
	void Press(PlayerPawn mo) { usePress = 1; }
	void LookAt(PlayerPawn mo, AjarSideTurn t, double x, double yt)
	{
		Vector3 eye = (mo.pos.x, mo.pos.y, mo.player.viewz);
		Vector3 at = TFloor(t, x, yt);
		Vector3 d = at - eye;
		mo.angle = VectorAngle(d.x, d.y);
		mo.pitch = -VectorAngle(d.xy.Length(), d.z);
	}
	string State(AjarSideTurn t)
	{
		let fr = s.FrameOf(t);
		let it = level.CreateSectorTagIterator(t.user_holetag);
		int i = it.Next();
		Sector sc = null;
		if (i >= 0) sc = level.sectors[i];
		return String.Format("frame %d: %s; hole floor %.0f %s; lid %s; in hand %s", t.user_f2, fr && fr.door ? fr.door.Label() : "empty",
			sc ? sc.floorplane.ZatPoint(sc.centerspot) : -9999, sc ? TexMan.GetName(sc.GetTexture(Sector.floor)) : "?",
			LidShown(t) ? "lying" : "bare", h.carried ? h.carried.Label() : "nothing");
	}
	bool Open(AjarSideTurn t) { let fr = s.FrameOf(t); return fr && fr.door && t.shown == 1; }
	void Hands(PlayerPawn mo)
	{
		// stand on the lid (west of the hole), take it looking down at it: a real press
		if (At()) { StandT(mo, ta, ta.user_leafx + ta.user_leafdir * 30, 40, 0, 0); h.carried = null; }
		if (At()) { LookAt(mo, ta, ta.user_leafx + ta.user_leafdir * 30, 50); Press(mo); }
		if (Seg(5) && tt == 4)
		{
			Check("takeLidStoodOn", s.FrameOf(ta).door == null && h.carried && h.carried.args[1] == 2 && !Open(ta) && !LidShown(ta),
				State(ta) .. "; " .. s.handSaid);
			Check("standsStill", abs(mo.pos.z) < 0.01 && ta.InT(mo.pos), Where(mo));
		}
		// hang it again, looking down at the shut frame (the hole's middle) from beside it
		if (At()) { LookAt(mo, ta, ta.user_nx + 32, 48); Press(mo); }
		if (Seg(5) && tt == 4)
			Check("hangDown", s.FrameOf(ta).door && s.FrameOf(ta).door.args[1] == 2 && Open(ta) && LidShown(ta) && !h.carried,
				State(ta) .. "; " .. s.handSaid);
		// take it again looking at the open hole
		if (At()) { LookAt(mo, ta, ta.user_nx + 32, 48); Press(mo); }
		if (Seg(5) && tt == 4)
			Check("takeAtTheHole", !s.FrameOf(ta).door && h.carried && !Open(ta), State(ta) .. "; " .. s.handSaid);
		// out of reach: looking down at the shut frame from 120 away; looking level at it
		if (At()) { StandT(mo, ta, ta.user_nx - 100, 48, 0, 0); }
		if (At()) { LookAt(mo, ta, ta.user_nx + 32, 48); Press(mo); }
		if (Seg(5) && tt == 4) Check("noReachFar", !s.FrameOf(ta).door && h.carried, State(ta) .. "; " .. s.handSaid);
		if (At()) { StandT(mo, ta, ta.user_nx - 30, 48, 0, 0); Press(mo); }
		if (Seg(5) && tt == 4) Check("noReachLevel", !s.FrameOf(ta).door && h.carried, State(ta) .. "; " .. s.handSaid);
		// the engine's own use trace does not reach it: a press with the hands' hook off (hold) does nothing
		if (At()) { StandT(mo, ta, ta.user_nx - 20, 48, 0, 0); LookAt(mo, ta, ta.user_nx + 32, 48); s.hold = true; Press(mo); }
		if (Seg(5) && tt == 4) { Check("engineTraceDoesNot", !s.FrameOf(ta).door && h.carried, State(ta)); s.hold = false; }
		// standing on the shut frame, hang the door at his feet: the hole opens under him, he falls through and out
		if (At()) { StandT(mo, ta, ta.user_nx + 32, 48, 90, 0, ta.user_holeclosedz); backsWas = s.backs; }
		if (At()) { Check("standsOnTheShutFrame", abs(mo.pos.z - ta.user_holeclosedz) < 0.01, Where(mo) .. "; " .. State(ta)); LookAt(mo, ta, ta.user_nx + 32, 60); Press(mo); }
		if (Seg(60))
		{
			if (tt == 59)
			{
				Check("hangUnderFeetFalls", s.backs == backsWas + 1, Where(mo) .. "; " .. State(ta) .. "; " .. s.handSaid);
				Check("hangUnderFeetOut", mo.pos.y > ta.user_oy + 816 && mo.pos.y < ta.user_oy + 1152 && mo.health == 100, Where(mo));
			}
		}
	}
	void WayBack(PlayerPawn mo)
	{
		if (At())
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			Check("startOpen", Open(ta) && LidShown(ta), State(ta));
		}
		Back(mo, "backLevel", 0);
		Back(mo, "backEyesDown", 90);
		Across(mo, "walking", WALKKEY);
		Across(mo, "running", RUNKEY);
		Hands(mo);
		if (At()) Done("sideWayBack");
	}

	// === MODE 4: pictures of the way back and of T ==================================================================
	void Pictures2(PlayerPawn mo)
	{
		double hx = ta.user_dx + ta.user_nx + 32;
		// the way back's move: falling in the hole, eyes down, at its portal plane; and out (the same eye)
		for (int k = 0; k < 2; k++)
		{
			int n = 2 * k;
			double a = k ? 60 : 90, p = k ? 75 : 90;
			Vector3 eye = (hx, TY(ta, 48), ta.PortalZ() + 0.1);
			if (ViewAt(n)) { vn = n; View(mo, k ? "back, eyes down at a slant: in T" : "back, eyes down: in T", eye, a, p); }
			if (ViewAt(n + 1))
			{
				vn = n + 1;
				if (s.OutView(ta, eye, (0, 0, 0), a, p, 0)) View(mo, k ? "back, at a slant: out" : "back: out", s.rEye, s.rView.x, s.rView.y, s.rView.z);
				Pair(k ? "backSlant" : "back", n, n + 1);
			}
		}
		Vector3 land = (ta.user_dx + ta.user_sx + 32, TY(ta, 41), 41);
		if (ViewAt(4)) { vn = 4; View(mo, "T from his standing eye where he lands, up the room", land, 90, -40); }
		if (ViewAt(5)) { vn = 5; View(mo, "T: the look up into the ceiling's frame, from under it", (ta.user_dx + ta.user_sx + 32, TY(ta, 48), 41), 90, -90); }
		if (ViewAt(6)) { vn = 6; View(mo, "T: the look down into the floor's frame (open), from beside it", (hx - 70, TY(ta, 48), 41), 0, 50); }
		if (ViewAt(7)) { vn = 7; View(mo, "T: the lid and the hole from the east", (hx + 90, TY(ta, 60), 41), 180, 35); }
		if (ViewAt(8)) { vn = 8; View(mo, "T: along the room (x), the rib, the walls", (ta.user_dx + 240, TY(ta, 64), 41), 180, -20); }
		if (ViewAt(9))
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let fr = s.FrameOf(ta);
			if (fr.door) { h.carried = null; h.UseFrame(fr, mo); s.Sync(ta); }
			vn = 9; View(mo, "T: the floor's frame shut (the door taken), from beside it", (hx - 70, TY(ta, 48), 41), 0, 50);
		}
		if (ViewAt(10)) { vn = 10; View(mo, "hall 1, U through its door: the north frame shut", (ta.user_sx + 32, ta.user_oy - 560, 41), 90, 0); }
		if (ViewAt(11)) Done("sidePictures2");
	}

	// === MODE 5: things =============================================================================================
	AjarSideImp imp;
	AjarSideStim stim;
	Actor ustim, uimp;
	void Lamps(PlayerPawn mo, int look)
	{
		let it = ThinkerIterator.Create("AjarSideLampTurned");
		AjarSideLampTurned l;
		while (l = AjarSideLampTurned(it.Next())) l.bInvisible = l.args[0] != look;
	}
	int ballSeen, hitsWas, pain, hitAt;
	bool ballOk;
	double faceOff;
	Array<Actor> boxBBalls;         // the balls box B's imp throws as played (views 25, 26: the blotch of view 26)
	Vector3 impWas;
	void Things(PlayerPawn mo)
	{
		Vector3 cr = (ta.user_sx + 32, ta.user_oy - 10, 41);
		// the lamp: at the move (U and T from one eye), each look; then from his standing eye
		for (int k = 0; k < 3; k++)
		{
			if (ViewAt(3 * k)) Lamps(mo, k);
			TurnPair(mo, ta, 3 * k, String.Format("lamp look %d", k), cr, 90, 0);
			if (ViewAt(3 * k + 2)) { vn = 3 * k + 2; View(mo, String.Format("lamp look %d from his standing eye", k), (ta.user_dx + 120, TY(ta, 41), 160), 45, -35); }
		}
		// box B's lamp, a body
		Vector3 crB = (tb.user_sx + 32, tb.user_oy - 10, 41);
		TurnPair(mo, tb, 9, "lamp body (box B)", crB, 75, -10);
		if (ViewAt(11)) { vn = 11; View(mo, "lamp body from his standing eye (box B)", (tb.user_dx + 120, TY(tb, 41), 160), 45, -35); }
		// the pickup: on U's floor near the north wall; in T on the wall that was the floor
		if (ViewAt(12))
		{
			Lamps(mo, AjarSide.LAMP_LOOK);
			ustim = Actor.Spawn("Stimpack", (96, ta.user_oy + 340, 0));
			Vector3 tp = ta.Turned((96, ta.user_oy + 340, 0));
			stim = AjarSideStim(Actor.Spawn("AjarSideStim", (tp.x, tp.y + 10, tp.z - 8)));
			stim.roll = 90;
		}
		TurnPair(mo, ta, 12, "pickup", cr, 75, 15);
		if (ViewAt(14)) { vn = 14; View(mo, "pickup on the wall from his standing eye", (ta.user_dx + 150, TY(ta, 60), 41), 210, 10); }
		if (ViewAt(15))
		{
			Free(mo);
			mo.A_SetHealth(50);
			mo.SetOrigin((ta.user_dx + 160, TY(ta, 24), 0), false);
			mo.angle = 180; mo.pitch = 0;
			Keys(WALKKEY);
		}
		if (tic == 20 + 70 * 15 + 40)
		{
			Keys();
			Check("pickupTaken", !stim || stim.bNoSector || mo.health > 50, String.Format("health %d (was 50); ", mo.health) .. Where(mo));
			if (ustim) ustim.Destroy();
		}
		// the imp: in T standing on the wall that was the floor
		if (ViewAt(16))
		{
			Vector3 ip = ta.Turned((200, ta.user_oy + 300, 0));
			imp = AjarSideImp(Actor.Spawn("AjarSideImp", ip));
			imp.Init(ta, ip, 180);
			uimp = Actor.Spawn("DoomImp", (200, ta.user_oy + 300, 0));
			uimp.bDormant = true;
			uimp.angle = 270;
			impWas = imp.pos;
			imp.bDormant = true;
			Info("imp in T at " .. V3(imp.pos) .. String.Format(" radius %.0f height %.0f", imp.radius, imp.height));
		}
		if (ViewAt(16)) { vn = 16; View(mo, "imp from the east, along the turn's axis", (ta.user_dx + 248, ta.user_oy + 30, imp.MidZ()), 180, 0); }
		if (ViewAt(17)) { vn = 17; View(mo, "imp from the north, across (facing the wall it stands on)", (imp.pos.x, ta.user_oy + 120, imp.MidZ()), 270, 0); }
		if (ViewAt(18)) { vn = 18; View(mo, "imp from above (falling past it)", (imp.pos.x, ta.user_oy + 40, imp.MidZ() + 112), 90, 90); }
		if (ViewAt(19)) { vn = 19; View(mo, "imp in U, upright, from the crossing", cr, 90, 0); }
		// it wakes: turns to him, throws, walks along its wall; he shoots it; it dies and stays
		if (ViewAt(20))
		{
			Free(mo);
			if (uimp) uimp.Destroy();
			mo.SetOrigin((ta.user_dx + 120, TY(ta, 64), 0), false);
			mo.angle = 0; mo.pitch = 0;
			mo.A_SetHealth(100);
			mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);        // his health is the check that the ball hurts
			imp.bDormant = false;
			imp.target = mo;
			imp.SetState(imp.SeeState);
			impWas = imp.pos;
			ballSeen = 0; pain = 0; ballOk = false; hitAt = 0; faceOff = 999;
			vn = 20;
			Info("the imp wakes at " .. V3(imp.pos));
		}
		if (tic > 20 + 70 * 20 && tic < 20 + 70 * 23)
		{
			let bi = ThinkerIterator.Create("DoomImpBall");
			Actor b;
			while (b = Actor(bi.Next())) if (b.target == imp && !ballSeen)
			{
				// the ball leaves from the drawn chest (Chest) toward his middle: it lies on that line and flies along it
				ballSeen = tic;
				Vector3 c = imp.Chest(), to = mo.pos + (0, 0, mo.height / 2) - c, off = b.pos - c;
				double along = off dot to.Unit(), aside = (off - to.Unit() * along).Length();
				double aim = acos(clamp(b.vel.Unit() dot to.Unit(), -1, 1));
				ballOk = aside < 1 && along >= 0 && along < imp.radius + 12 && aim < 2;
				faceOff = Actor.DeltaAngle(imp.wa, imp.BearingOf(mo.pos + (0, 0, mo.height / 2)));
				Info("a ball at " .. V3(b.pos) .. " speed " .. V3(b.vel) .. "; the chest " .. V3(c) .. String.Format(": %.2f along the line to him, %.2f aside, its flight %.2f degrees off", along, aside, aim));
			}
			// the first harm he takes (a ball, or its claw if it came that close): then he is kept alive (god mode)
			if (mo.health < 100 && !hitAt)
			{
				hitAt = tic;
				Info(String.Format("he is hurt at tic %d: health %d", tic, mo.health));
				mo.player.cheats |= CF_GODMODE;
				mo.A_SetHealth(100);
			}
			// (A_Chase throws by chance: if it has not by the second second, it is made to, to see the ball)
			if (tic == 20 + 70 * 21 + 35 && !ballSeen) { Info("no throw of its own in 105 tics: made to"); imp.SetState(imp.MissileState); }
		}
		if (tic == 20 + 70 * 23 - 1)
		{
			// as A_FaceTarget: when it throws it faces him (in its wall's plane, as an angle of U)
			Check("impTurnsToHim", abs(faceOff) < 1, String.Format("its facing off the way to him by %.2f as it threw", faceOff));
			Check("impThrows", ballSeen > 0 && ballOk, String.Format("first ball at tic %d", ballSeen));
			Check("impOnItsWall", abs(imp.pos.y - (ta.user_oy + imp.radius)) < 0.01, Where(imp));
			Check("impWalksAlongItsWall", (imp.pos.xy - impWas.xy).Length() > 8 || abs(imp.pos.z - impWas.z) > 8,
				"from " .. V3(impWas) .. " to " .. V3(imp.pos));
			Check("hisHealthHit", hitAt > 0, String.Format("hurt at tic %d (god mode off until then)", hitAt));
		}
		if (tic == 20 + 70 * 23)
		{
			// he shoots it (pistol, aimed at the middle of the drawn body): the hit counted by its health
			mo.player.cheats |= CF_GODMODE;
			mo.A_SetHealth(100);
			hitsWas = imp.health;
			mo.angle = mo.AngleTo(imp);
			double dz = imp.pos.z + imp.height / 2 - (mo.pos.z + mo.height / 2 + mo.AttackZOffset);
			mo.pitch = -VectorAngle(mo.Distance2D(imp), dz);
			mo.LineAttack(mo.angle, 2048, mo.pitch, 10, 'Hitscan', "BulletPuff");
		}
		if (tic == 20 + 70 * 23 + 2)
		{
			Check("impShot", imp.health < hitsWas, String.Format("health %d (was %d)", imp.health, hitsWas));
			impWas = imp.pos;
			imp.DamageMobj(mo, mo, imp.health, 'None');      // (as a last shot kills it: not gibbed)
		}
		if (tic == 20 + 70 * 24)
		{
			// dead, its corpse where it died against its wall, lying (the death's last frame: M, or U gibbed), drawn from the wall
			Vector3 c2 = imp.Corner(2), c3 = imp.Corner(3);
			Check("impDiesAndStays", imp.health <= 0 && (imp.pos - impWas).Length() < 0.01 && abs(imp.pos.y - (ta.user_oy + imp.radius)) < 0.01
				&& (imp.frame == 12 || imp.frame == 20) && imp.tics == -1 && imp.bNoGravity && imp.feet.y >= ta.user_oy - 0.01 && c2.y >= ta.user_oy - 0.01 && c3.y >= ta.user_oy - 0.01,
				Where(imp) .. " was " .. V3(impWas) .. String.Format(" frame %d feet ", imp.frame) .. V3(imp.feet));
			vn = 24;
			View(mo, "the imp dead on its wall, from the east", (ta.user_dx + 300, ta.user_oy + 30, imp.MidZ()), 180, 0);
		}
		// box B's T as played: the imp and the stimpack the map puts there (AjarSide.PlaceThings)
		if (ViewAt(25))
		{
			Free(mo);
			Info("box B as played: imp " .. (s.imp ? Where(s.imp) : "none") .. ", stimpack " .. (s.stim ? Where(s.stim) : "none"));
			Check("boxBImpPlaced", s.imp && tb.InT(s.imp.pos) && abs(s.imp.pos.y - (tb.user_oy + s.imp.radius)) < 0.5 && s.imp.health > 0, s.imp ? Where(s.imp) : "none");
			Check("boxBStimPlaced", s.stim && tb.InT(s.stim.pos), s.stim ? Where(s.stim) : "none");
			vn = 25; View(mo, "box B as played: the imp and the stimpack on the wall, from where he lands", (tb.user_dx + tb.user_sx + 32, TY(tb, 80), 41), 330, -25);
		}
		if (ViewAt(26)) { vn = 26; View(mo, "box B as played: the wall with the imp and the stimpack, from the west", (tb.user_dx + 40, TY(tb, 110), 90), 345, -10); }
		if (tic > 20 + 70 * 25 && tic <= 20 + 70 * 27 && s.imp)
		{
			let bi = ThinkerIterator.Create("DoomImpBall");
			Actor b;
			while (b = Actor(bi.Next())) if (b.target == s.imp && boxBBalls.Find(b) == boxBBalls.Size())
			{
				boxBBalls.Push(b);
				Info(String.Format("box B as played: the imp throws at tic %d (view %d + %d), a ball at ", tic, (tic - 20) / 70, (tic - 20) % 70) .. V3(b.pos) .. " speed " .. V3(b.vel) .. String.Format("; he is at %.0f", (b.pos - mo.pos).Length()));
			}
			if (tic == 20 + 70 * 27)
				Info(String.Format("box B as played: %d balls thrown by its imp in views 25 and 26; his health %d (god mode on), imp ", boxBBalls.Size(), mo.health) .. Where(s.imp));
		}
		if (tic == 20 + 70 * 27) Done("sideThings");
	}

	// === MODE 6: box B's imp as played, seen and walked (PLAN.md, "The side lab: the imp on its wall") =================
	// Views 0..14: five eyes on T's floor (his landing spot, west, east, by the imp's wall, on the lid), three views from
	// each, 70 tics apart, each aimed at the imp as it is then; it is awake and chases him (god mode). Then he drops
	// through the floor frame into hall 2 and stays there 6 seconds. Every tic from its waking to then: its body inside
	// T's open space (Inside), its moves counted. Views 18..25 (after the mend): pairs, the upright imp of box A's U and
	// the test's imp on its wall from the turned eye (tools/onside_compare.py).
	Array<double> eyeX, eyeYt;
	int insideBad, insideTics, ownBalls;
	string insideFirst;
	Vector3 walkFrom;
	double walkMax;
	void Eyes()
	{
		if (eyeX.Size()) return;
		double lx = tb.user_leafx + tb.user_leafdir * 32;
		for (int i = 0; i < 5; i++) { eyeX.Push(i == 4 ? lx : eyeX0[i]); eyeYt.Push(eyeYt0[i]); }
	}
	// (x in U, y as a height of U: T's y = oy + k yt); the eye stands 41 over T's floor
	static const double eyeX0[] = { 128, 64, 236, 70, 0 };
	static const double eyeYt0[] = { 112, 100, 110, 34, 48 };
	static const string eyeName[] = { "his landing spot", "the west of T's floor", "the east of T's floor", "by the imp's wall, west", "on the lid" };
	// the body's box: a point of it in T's open space (the sector's floor and ceiling there, its solid 3D floors)
	string OpenAt(Vector3 p, double top)
	{
		Sector sec = level.PointInSector(p.xy);
		double f = sec.floorplane.ZatPoint(p.xy), c = sec.ceilingplane.ZatPoint(p.xy);
		if (p.z < f - 0.01) return String.Format("under the floor (%.1f < %.1f) at (%.1f,%.1f)", p.z, f, p.x, p.y);
		if (top > c + 0.01) return String.Format("over the ceiling (%.1f > %.1f) at (%.1f,%.1f)", top, c, p.x, p.y);
		for (int i = 0; i < sec.Get3DFloorCount(); i++)
		{
			F3DFloor ff = sec.Get3DFloor(i);
			if (!(ff.flags & F3DFloor.FF_EXISTS) || !(ff.flags & F3DFloor.FF_SOLID)) continue;
			double ft = ff.top.ZatPoint(p.xy), fb = ff.bottom.ZatPoint(p.xy);
			if (p.z < ft - 0.01 && top > fb + 0.01)
				return String.Format("inside a 3D floor (%.1f..%.1f against %.1f..%.1f) at (%.1f,%.1f)", fb, ft, p.z, top, p.x, p.y);
		}
		return "";
	}
	// a one-sided (or blocking) line through the rectangle x1..x2, y1..y2
	string LineThrough(Actor a, double x1, double y1, double x2, double y2)
	{
		let it = BlockLinesIterator.Create(a, max(x2 - x1, y2 - y1));
		while (it.Next())
		{
			Line l = it.curline;
			if (l.backsector && !(l.flags & (Line.ML_BLOCKING | Line.ML_BLOCKMONSTERS))) continue;
			if (SegCutsBox(l.v1.p, l.v2.p, x1 + 0.01, y1 + 0.01, x2 - 0.01, y2 - 0.01))
				return String.Format("line %d (%.0f,%.0f)-(%.0f,%.0f) through the box", l.Index(), l.v1.p.x, l.v1.p.y, l.v2.p.x, l.v2.p.y);
		}
		return "";
	}
	static bool SegCutsBox(Vector2 a, Vector2 b, double x1, double y1, double x2, double y2)
	{
		// Liang-Barsky
		double t0 = 0, t1 = 1, dx = b.x - a.x, dy = b.y - a.y;
		double p[4], q[4];
		p[0] = -dx; q[0] = a.x - x1; p[1] = dx; q[1] = x2 - a.x; p[2] = -dy; q[2] = a.y - y1; p[3] = dy; q[3] = y2 - a.y;
		for (int i = 0; i < 4; i++)
		{
			if (p[i] == 0) { if (q[i] < 0) return false; continue; }
			double r = q[i] / p[i];
			if (p[i] < 0) { if (r > t1) return false; if (r > t0) t0 = r; }
			else { if (r < t0) return false; if (r < t1) t1 = r; }
		}
		return true;
	}
	// what is wrong with the imp's place this tic ("" nothing)
	string Inside(AjarSideTurn t, Actor im)
	{
		double r = im.radius, z = im.pos.z, top = z + im.height;
		double tceil = (t.user_y0 - t.user_oy) / t.K();
		if (abs(im.pos.y - (t.user_oy + r)) > 0.01) return String.Format("off its wall: y %.2f, the wall's face %d", im.pos.y - r, t.user_oy);
		if (z < -0.01) return String.Format("below T's floor (in the pit): z %.1f", z);
		if (top > tceil + 0.01) return String.Format("above T's ceiling (in the shaft): top %.1f > %.1f", top, tceil);
		for (int i = 0; i <= 4; i++) for (int j = 0; j <= 4; j++)
		{
			double e = r - 0.02;
			Vector3 p = (im.pos.x - e + e * i / 2, im.pos.y - e + e * j / 2, z);
			if (!t.InT(p)) return String.Format("out of T at (%.1f,%.1f)", p.x, p.y);
			string why = OpenAt(p, top);
			if (why != "") return why;
		}
		string why = LineThrough(im, im.pos.x - r, im.pos.y - r, im.pos.x + r, im.pos.y + r);
		if (why != "") return why;
		// the card's four corners
		let wi = AjarSideImp(im);
		if (!wi) return "";
		Vector3 c[4];
		for (int i = 0; i < 4; i++) c[i] = wi.Corner(i);
		for (int i = 0; i < 4; i++)
		{
			if (c[i].y < t.user_oy - 0.01) return String.Format("the card's corner %d in the wall: ", i) .. V3(c[i]);
			if (!t.InT(c[i] + (0, 0.02, 0))) return String.Format("the card's corner %d out of T: ", i) .. V3(c[i]);
			why = OpenAt(c[i], c[i].z);
			if (why != "") return String.Format("the card's corner %d: ", i) .. why;
			if (abs(c[i].x - im.pos.x) > wi.RES_X + 0.01 || abs(c[i].z - wi.MidZ()) > wi.RES_Z + 0.01)
				return String.Format("the card's corner %d beyond the room its walk keeps (%d in x, %d in z): ", i, wi.RES_X, wi.RES_Z) .. V3(c[i]);
		}
		return "";
	}
	void Aim(PlayerPawn mo, int n, Actor im)
	{
		int e = n / 3;
		Vector3 eye = (tb.user_dx + eyeX[e], TY(tb, eyeYt[e]), 41);
		Vector3 c = im.pos + (0, 0, im.height / 2);
		Vector3 d = c - eye;
		vn = n;
		View(mo, String.Format("box B as played, the imp from %s (%d of 3)", eyeName[e], n % 3 + 1), eye,
			VectorAngle(d.x, d.y), -atan2(d.z, d.xy.Length()));
		Info("view " .. n .. ": imp " .. Where(im) .. String.Format(" frame %d", im.frame));
	}
	void ImpWalk(PlayerPawn mo)
	{
		let im = s.imp;
		if (!im) { if (At()) { Check("boxBImp", false, "none"); Done("sideImp"); } return; }
		Eyes();
		if (tic == 20)
		{
			mo.player.cheats &= ~CF_NOTARGET;
			mo.player.cheats |= CF_GODMODE;
			im.target = mo;
			im.SetState(im.SeeState);
			walkFrom = im.pos;
			Info("the imp wakes at " .. Where(im) .. String.Format(" radius %.1f height %.1f", im.radius, im.height));
		}
		for (int n = 0; n < 15; n++) if (ViewAt(n)) Aim(mo, n, im);
		if (ViewAt(15))
		{
			// down through the floor frame (a door hangs in it) into hall 2
			let fr = s.FrameOf(tb);
			Info("the floor frame: " .. (fr && fr.door ? "a door hangs" : "shut"));
			Free(mo);
			mo.SetOrigin(((tb.user_hx1 + tb.user_hx2) / 2, TY(tb, 80), -40), false);      // (beyond the imp's reach out of its wall)
			mo.angle = 90; mo.pitch = 60; mo.vel = (0, 0, -4);
			mo.ClearInterpolation();
		}
		if (tic == 20 + 70 * 15 + 70) Info("he is in " .. Where(mo));
		if (tic >= 20 && tic <= 20 + 70 * 18)
		{
			insideTics++;
			string why = Inside(tb, im);
			if (why != "") { if (!insideBad) insideFirst = String.Format("tic %d: ", tic) .. why .. "; " .. Where(im); insideBad++; }
			walkMax = max(walkMax, max(abs(im.pos.x - walkFrom.x), abs(im.pos.z - walkFrom.z)));
			LeanTick(mo, tic > 20 && tic < 20 + 70 * 15);
			let bi = ThinkerIterator.Create("DoomImpBall");
			Actor b;
			while (b = Actor(bi.Next())) if (b.target == im && boxBBalls.Find(b) == boxBBalls.Size())
			{
				boxBBalls.Push(b);
				ownBalls++;
				Info(String.Format("tic %d: a ball from ", tic) .. V3(b.pos) .. " speed " .. V3(b.vel) .. "; imp " .. Where(im));
			}
		}
		if (tic == 20 + 70 * 18)
		{
			Check("impStaysInTheRoom", insideBad == 0, String.Format("%d of %d tics wrong; first: ", insideBad, insideTics) .. insideFirst);
			Check("impWalks", walkMax >= 64, String.Format("its farthest in x or z from where it woke: %.1f; now ", walkMax) .. Where(im));
			Check("impThrowsOfItsOwn", ownBalls > 0, String.Format("%d balls in %d tics", ownBalls, insideTics));
			Check("heCameToHall2", Where(mo).Left(5) == "hall2", Where(mo));
		}
		Pairs6(mo);
	}
	// (views 0..14 and 26..65: the checks of the lean, LeanTick, every tic)
	// the upright imp of box A's U and the test's imp on its wall, frozen in one frame, from matched eyes (U's eye, and
	// the same turned): the card should be the upright imp's picture turned a quarter (tools/onside_compare.py)
	AjarSideImp pimp;
	Actor puimp;
	static const double pairEye[] = { 200, 150, 41,  60, 300, 41,  240, 180, 100,  100, 370, 90 };
	static const string pairName[] = { "from the south, level", "from the west, level", "from the south-east, above", "from the north-west, looking down" };
	void Pairs6(PlayerPawn mo)
	{
		if (ViewAt(18))
		{
			mo.player.cheats |= CF_NOTARGET;
			Vector3 up = (200, ta.user_oy + 300, 0);
			Vector3 ip = ta.Turned(up);
			pimp = AjarSideImp(Actor.Spawn("AjarSideImp", ip));
			pimp.Init(ta, ip, 270);
			pimp.SetState(pimp.SpawnState, true);
			pimp.tics = -1;
			puimp = Actor.Spawn("DoomImp", up);
			puimp.angle = 270;
			puimp.SetState(puimp.SpawnState, true);
			puimp.tics = -1;
			Info("pairs: the imp in U at " .. V3(puimp.pos) .. ", on its wall at " .. V3(pimp.pos) .. " feet " .. V3(ip));
		}
		for (int i = 0; i < 4; i++)
		{
			Vector3 e = (pairEye[3 * i], ta.user_oy + pairEye[3 * i + 1], pairEye[3 * i + 2]);
			Vector3 d = (200, ta.user_oy + 300, 28) - e;
			TurnPair(mo, ta, 18 + 2 * i, "the imp " .. pairName[i], e, VectorAngle(d.x, d.y), -atan2(d.z, d.xy.Length()));
		}
		for (int i = 1; i < 8; i += 2) if (tic == 20 + 70 * (18 + i) + 20 && pimp)
			Info(String.Format("pair view %d: the card's bearing %.1f, SpriteAngle %.1f (rotation %d), angle %.1f pitch %.1f roll %.1f scale (%.3f,%.3f), feet ", 18 + i, pimp.bearing, pimp.SpriteAngle, pimp.Rot16(), pimp.angle, pimp.pitch, pimp.roll, pimp.scale.x, pimp.scale.y) .. V3(pimp.feet));
		if (ViewAt(26))
		{
			if (pimp) pimp.Destroy();
			if (puimp) puimp.Destroy();
		}
		LeanViews(mo);
		if (ViewAt(26 + 2 * LEAN_VIEWS))
		{
			Check("leanTurnsBounded", leanStepMax <= AjarSideImp.LEAN_STEP + 1e-6, String.Format("the lean's direction turned at most %.2f in a tic (bound %d), %d tics", leanStepMax, AjarSideImp.LEAN_STEP, leanTics) .. leanStepWhere);
			Check("cardAnglesExact", axisErrMax < 1e-6, String.Format("the drawn card's axes off the meant ones by at most %.2g", axisErrMax));
			Check("cardNeverEdgeOn", lenMin >= 0.45, String.Format("the card's length seen at least %.3f of its length face-on (%d tics; worst: ", lenMin, lenTics) .. lenWhere .. ")");
			Done("sideImp");
		}
	}

	// --- the lean (views 26..65): a frozen imp on box A's wall, its middle 160 over T's floor; eyes 120 from its feet's
	// point, on its axis and 5, 15, 25 degrees off it to four sides, and walks of the eye across the axis; each view twice,
	// as drawn and as a stencil (magenta, bright) for the measure of its length in the picture
	const LEAN_VIEWS = 20;
	const LEAN_D = 120;                 // (T is 153.6 deep: the eye 33.6 from its far wall)
	AjarSideImp limp;
	double leanStepMax, axisErrMax, lenMin;
	int leanTics, lenTics;
	string leanStepWhere, lenWhere;
	Array<AjarSideImp> lastImps;
	Array<double> lastLean;
	// every tic of MODE 6: each imp on a wall, the lean's turn since the tic before, the angles' card, the length seen
	void LeanTick(PlayerPawn mo, bool seen, AjarSideImp only = null)
	{
		if (lenTics == 0 && lenMin == 0) lenMin = 9;
		let it = ThinkerIterator.Create("AjarSideImp");
		AjarSideImp im;
		while (im = AjarSideImp(it.Next()))
		{
			if (!im.posed || !im.onWall) continue;
			int j = lastImps.Find(im);
			if (j < lastImps.Size())
			{
				double st = abs(Actor.DeltaAngle(lastLean[j], im.leanDir));
				if (st > leanStepMax) { leanStepMax = st; leanStepWhere = String.Format("; at tic %d", tic); }
				lastLean[j] = im.leanDir;
				leanTics++;
			}
			else { lastImps.Push(im); lastLean.Push(im.leanDir); }
			double k = im.K(), sb = sin(im.bearing), cb = cos(im.bearing);
			Vector3 col = (-sb, 0, -cb / k);
			col /= col.Length();
			axisErrMax = max(axisErrMax, max((im.DrawnAxis(0) - col).Length(), (im.DrawnAxis(1) - im.upDir).Length()));
			// (seen: the eye in T, in front of its wall)
			if (!seen || im.poseHeld || only && im != only || im.eyeAxis >= 90 || !im.turn || !im.turn.InT(im.poseEye)) continue;
			double r = SeenLength(im, im.poseEye);
			lenTics++;
			if (r < lenMin) { lenMin = r; lenWhere = String.Format("tic %d, eye %.1f off the axis, lean %.1f", tic, im.eyeAxis, im.lean); }
		}
	}
	// the card's axis from its feet's point to its head's (the frame's top row over its origin column) seen from the eye,
	// as the angle between them against the angle the same length makes face-on at the same distance
	double SeenLength(AjarSideImp im, Vector3 eye)
	{
		Vector3 f = (im.pos.x, im.wallY, im.MidZ()), h = f + im.upDir * (im.K() * FrameRows(im));
		Vector3 a = f - eye, b = h - eye, m = (f + h) / 2 - eye;
		double seen = acos(clamp(a.Unit() dot b.Unit(), -1, 1));
		double full = 2 * atan((h - f).Length() / 2 / m.Length());
		return full > 0 ? seen / full : 1;
	}
	int FrameRows(AjarSideImp im)
	{
		TextureID tex;
		bool mir;
		[tex, mir] = im.CurState.GetSpriteTexture(im.Rot16());
		if (!tex.IsValid()) return 0;
		Vector2 size = TexMan.GetScaledSize(tex);
		return int(size.y);
	}
	// view i's eye (0 face-on to the card's middle: the reference; 1 on the axis; 2..13 a off the axis toward T's +x, +z,
	// -x, -z; 14..19 walks along x across the axis: (speed, the pose's tics after the crossing) (8,1) (8,2) (8,3) (8,5)
	// (16,1) (16,2))
	static const double leanOff[] = { 5, 15, 25 };
	static const double walkSpeed[] = { 8, 8, 8, 8, 16, 16 };
	static const int walkAfter[] = { 2, 3, 4, 6, 2, 3 };        // (the pose kept is the tic before's: 1, 2, 3, 5, 1, 2)
	Vector3 LeanEye(int i, Vector3 f)
	{
		if (i == 0) return (f.x + LEAN_D, f.y + 37, f.z);
		if (i == 1) return f + (0, LEAN_D, 0);
		double a = leanOff[(i - 2) / 4], ph = 90 * ((i - 2) % 4);
		return f + LEAN_D * (sin(a) * cos(ph), cos(a), sin(a) * sin(ph));
	}
	void LeanViews(PlayerPawn mo)
	{
		if (ViewAt(26))
		{
			Vector3 ip = ta.Turned((128, ta.user_oy + 192, 0));
			limp = AjarSideImp(Actor.Spawn("AjarSideImp", ip));
			limp.Init(ta, ip, 270);
			limp.SetState(limp.SpawnState, true);
			limp.tics = -1;
			lastImps.Clear();
			lastLean.Clear();
			Info("lean: the imp on box A's wall at " .. V3(limp.pos) .. String.Format(", its middle %.1f over T's floor", limp.MidZ()));
		}
		if (!limp) return;
		Vector3 f = (limp.pos.x, limp.wallY, limp.MidZ());
		Vector3 aim = f + (0, 37, 0);
		if (tic >= 20 + 70 * 26) LeanTick(mo, true, limp);
		for (int i = 0; i < LEAN_VIEWS; i++)
		{
			int n = 26 + 2 * i;
			int t0 = 20 + 70 * n;
			bool walk = i >= 14;
			int w = walk ? i - 14 : 0;
			double sp = walk ? walkSpeed[w] : 0;
			double x0 = -64, x1 = walk ? sp * walkAfter[w] : 0;
			if (tic == t0)
			{
				vn = n;
				limp.poseHeld = false;
				limp.A_SetRenderStyle(1, STYLE_Normal);
				limp.bBright = false;
				Vector3 e = walk ? f + (x0, LEAN_D, 0) : LeanEye(i, f);
				Vector3 d = aim - e;
				string what = i == 0 ? "face-on to its middle (the reference)" : i == 1 ? "on its axis" : walk ? String.Format("a walk across its axis at %.0f a tic, its pose %d tics after the crossing", sp, walkAfter[w] - 1)
					: String.Format("%.0f off its axis toward T's %s", leanOff[(i - 2) / 4], (i - 2) % 4 == 0 ? "+x" : (i - 2) % 4 == 1 ? "+z" : (i - 2) % 4 == 2 ? "-x" : "-z");
				View(mo, "the lean, " .. what, e, VectorAngle(d.x, d.y), -atan2(d.z, d.xy.Length()));
			}
			// a walk: 10 tics standing at its start, then along x at its speed through the axis to its end, where the
			// pose is kept for the pictures (the eye stays)
			if (walk && tic > t0 + 10 && tic < t0 + 70)
			{
				if (!limp.poseHeld)
				{
					double x = min(x0 + sp * (tic - t0 - 10), x1);
					hEye = f + (x, LEAN_D, 0);
					if (x >= x1) limp.poseHeld = true;      // no pose after this tic's (or the one before's)
				}
				else hEye = limp.poseEye;                   // then the eye where its kept pose was made
				Vector3 d = aim - hEye;
				hA = VectorAngle(d.x, d.y);
				hP = -atan2(d.z, d.xy.Length());
				Apply(mo);
			}
			if (tic == t0 + 69)
			{
				Vector3 e = limp.poseEye;
				Info(String.Format("lean view %d: eye %.1f off the axis, lean %.2f toward %.1f (target %.1f), bearing %.1f, frame rot %d rows %d, angle %.2f pitch %.2f roll %.2f; seen length %.3f; eye ", n, limp.eyeAxis, limp.lean, limp.leanDir, limp.leanTo, limp.bearing, limp.Rot16(), FrameRows(limp), limp.angle, limp.pitch, limp.roll, SeenLength(limp, e)) .. V3(e));
			}
			if (tic == t0 + 70)
			{
				// the same pose again as a stencil, from the eye it was made for
				vn = n + 1;
				limp.poseHeld = true;
				limp.A_SetRenderStyle(1, STYLE_Stencil);
				limp.SetShade(0xFF00FF);
				limp.bBright = true;
				Vector3 e = limp.poseEye;
				Vector3 d = aim - e;
				double va = VectorAngle(d.x, d.y), vp = -atan2(d.z, d.xy.Length());
				View(mo, "the same as a stencil", e, va, vp);
				Vector3 hd = f + limp.upDir * (limp.K() * FrameRows(limp));
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, String.Format("AJARTEST lenview %d ref %d eye %.3f %.3f %.3f view %.4f %.4f feet %.3f %.3f %.3f head %.3f %.3f %.3f rows %d k %.4f seen %.4f", n + 1, i == 0 ? 1 : 0,
					e.x, e.y, e.z, va, vp, f.x, f.y, f.z, hd.x, hd.y, hd.z, FrameRows(limp), limp.K(), SeenLength(limp, e)));
			}
		}
	}

	// --- the tic --------------------------------------------------------------------------------------------------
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
			ta = Box(0); tb = Box(3072);
			mo.player.cheats |= CF_NOTARGET;
			Info("start " .. Where(mo));
			Check("boxes", ta && tb && s, String.Format("A %d B %d side %d", ta != null, tb != null, s != null));
			if (!ta || !tb || !s) { Done("side"); return; }
		}
		cur = 2;
		if (mode == 1) Falls(mo);
		else if (mode == 2) Pictures1(mo);
		else if (mode == 3) WayBack(mo);
		else if (mode == 4) Pictures2(mo);
		else if (mode == 5) Things(mo);
		else if (mode == 6) ImpWalk(mo);
		if (holding) Apply(mo);
		Drive(mo);
		int o = level.maptime % 4;
		hX[o] = mo.pos.x; hY[o] = mo.pos.y; hZ[o] = mo.player.viewz; hA4[o] = mo.angle; hP4[o] = mo.pitch; hR4[o] = mo.roll;
	}
}
