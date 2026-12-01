// The pass lab's checks (map PASS, tools/map_pass.py; pass.zs; PLAN.md, "The
// pass lab"). MAP=PASS MODE=n tools/smoke.sh: 1 tracking, 2 registers,
// 3 the pumps, 4 the rest, 5 views (screenshots); 6 round the corner, 7 the
// decoy (PLAN.md, "The pass lab: the turn (MODE 6) and the decoy (MODE 7)").
// Lines: frames 101..108; far sides 201 RED, 202 BLUE, 203 GREEN; the gate
// pair 701 (GA's north wall) and 702 (GB's east wall); the one-sided
// doorway's odd face 711 (B's side) and C's opening 712.
//
// What each portal does to T (the map's numbers, by the engine's rule
// dst.v2 + R(p - src.v1); T after one crossing from the identity, as
// (turn, shift x, shift y, height)):
//   101 -> RED        0,  -224,   352,    0      RED -> 101    0,  224, -352, 0
//   102 -> RED        0,   736,   352,    0      102 -> GREEN  0, -572,  352, 0
//   103 -> GREEN    270,  2544,  1788,    0      (a quarter turn: x' = y + 2544, y' = 1788 - x)
//   104 -> GREEN      0,  1928,   352,    0      104 -> BLUE   0, -522,  352, 0
//   106 -> 105        0,   800,     0,    0      105 -> 106    0, -800,    0, 0
//   107 -> 108        0,     0,   544, -128      108 -> 107    0,    0, -544, 128
//   701 -> 702      270,  7400,  9144,    0
//   711 -> 712        0,     0, -1200,    0      712 -> 711    0,    0, 1200, 0
//   GREEN by 103, then RED by 101: 270, 2896, 2012, 0
//   106 -> 109       90,  5112, -5400,    0      (east into 106, out of 109 facing north; frame 109 in C5's south wall)
//   109 -> 106      270,  5400,  5112,    0      (south into 109, out of 106 facing west)
//   MODE=6, round the corner (T as p -> R(turn) p + shift; a quarter turn of 270: x' = y + sx, y' = sy - x):
//     2 laps east (106 -> 105 twice)              0,  1600,     0
//     ... then 106 -> 109 (the turn)            270,  7000,  5112      the double on C5's middle: (7128, 128)
//     ... then 1 lap east                       270,  7000,  4312      the double on C5's middle: (7128, -672), register 7
//     ... 1 lap more, then 20 laps              270,  7000,  3512, then -12488
//     the other way: 109 -> 106 from the identity  90, 5112, -5400; then 2 laps east  90, 5112, -3800 (each lap 800 north)

class PassDummy : Actor
{
	int hits;
	string by;
	Default
	{
		Radius 16;
		Height 56;
		Health 100000;
		Mass 100000;
		+SHOOTABLE +SOLID +NOBLOOD +DONTTHRUST +NOGRAVITY +NODAMAGETHRUST
	}
	States
	{
	Spawn:
		POSS A -1;
		Stop;
	}
	override int DamageMobj(Actor inflictor, Actor source, int damage, Name mod, int flags, double angle)
	{
		hits++;
		by = inflictor ? inflictor.GetClassName() .. "" : "none";
		return 0;
	}
}

// a point of view for the views of MODE=6 (the player's camera is put on it)
class PassCam : Actor
{
	Default
	{
		Height 56;
		CameraHeight 41;
		+NOBLOCKMAP +NOGRAVITY +NOINTERACTION
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

class PassTest : EventHandler
{
	const WALK = 8.33;
	const RUN = 16.67;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarPassDouble dbl;
	AjarDoor red, green, blue;
	int seenCross;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "PASS"; }

	// --- the running order: each step is a stretch of tics ---------------------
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
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}

	string TStr() { return String.Format("T(turn %.3f, shift %.4f %.4f, height %.4f)", dbl.tAng, dbl.tOff.x, dbl.tOff.y, dbl.tDz); }
	string PStr(Vector3 p) { return String.Format("(%.3f,%.3f,%.3f)", p.x, p.y, p.z); }

	bool TIs(double a, double x, double y, double z)
	{
		return abs(Actor.DeltaAngle(dbl.tAng, a)) < 1e-9 && abs(dbl.tOff.x - x) < 0.001 && abs(dbl.tOff.y - y) < 0.001 && abs(dbl.tDz - z) < 0.001;
	}
	bool TExactly(double a, double x, double y, double z) { return dbl.tAng == a && dbl.tOff.x == x && dbl.tOff.y == y && dbl.tDz == z; }

	// the double stands at T(player), facing as the player turned by T
	bool OnT(Actor mo)
	{
		return (dbl.pos - dbl.Apply(mo.pos)).Length() < 1e-6 && abs(Actor.DeltaAngle(dbl.angle, mo.angle + dbl.tAng)) < 1e-6;
	}

	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }

	void PoseF(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		dbl.Posed(mo);
	}

	// every scripted step: on the tic of a crossing the double makes exactly the tic's move, turned by T
	Vector2 strideMove, strideDbl;
	int strideTic, strideCross, crossTics;
	double crossTicErr;
	void Stride(Actor mo, double speed, double off = 0)
	{
		mo.vel.xy = Actor.AngleToVector(mo.angle + off, speed);
		strideMove = AjarPassDouble.Rot(mo.vel.xy, dbl.tAng);
		strideDbl = dbl.pos.xy;
		strideTic = tic;
		strideCross = dbl.crossings;
	}
	void StrideCheck()
	{
		if (strideTic != tic - 1 || dbl.crossings == strideCross) return;
		double e = (dbl.pos.xy - (strideDbl + strideMove)).Length();
		crossTics++;
		crossTicErr = max(crossTicErr, e);
		if (e > 0.001) Console.Printf("AJARTEST info the double off its step at a crossing by %.6f (t=%d)", e, tic);
	}

	AjarDoor Leaf(int colour, int n)
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == colour && !n--) return d;
		return null;
	}

	void HangIn(AjarDoor d, int frameId)
	{
		AjarFrame f = h.FindFrame(frameId);
		if (!d || !f) { Console.Printf("AJARTEST info no door or no frame %d", frameId); return; }
		if (f.door == d) return;
		if (d.frame) h.Unhang(d.frame);
		if (f.door) h.Unhang(f);
		h.Hang(d, f);
	}

	AjarPassRegister Reg(int n)
	{
		let it = ThinkerIterator.Create("AjarPassRegister");
		AjarPassRegister r;
		while (r = AjarPassRegister(it.Next())) if (r.args[3] == n) return r;
		return null;
	}

	double DoorGap(int tag)
	{
		let it = level.CreateSectorTagIterator(tag);
		int i = it.Next();
		if (i < 0) return -1;
		Sector s = level.sectors[i];
		return s.ceilingplane.ZatPoint(s.centerspot) - s.floorplane.ZatPoint(s.centerspot);
	}

	// --- one walk: pose (or stay: x < -99999), walk n tics, and check -------------
	Vector3 cDbl;
	Vector2 cMove;
	int cCross;
	double cA, cDz;
	Vector2 cOff;

	void Walkthrough(Actor mo, string name, bool reset, double x, double y, double ang, double off, double speed, int n, int want,
		double ea = 0, double ex = 0, double ey = 0, double edz = 0, bool blocked = false)
	{
		if (At())
		{
			if (reset) dbl.Reset();
			if (x > -99999) PoseF(mo, x, y, ang);
			else { mo.angle = ang; mo.vel = (0, 0, 0); }
			cCross = dbl.crossings;
			cDbl = dbl.Apply(mo.pos);
			cMove = AjarPassDouble.Rot(Actor.AngleToVector(ang + off, speed) * n, dbl.tAng);
			cA = dbl.tAng; cOff = dbl.tOff; cDz = dbl.tDz;
		}
		if (Seg(n)) Stride(mo, speed, off);
		if (At())
		{
			mo.vel = (0, 0, 0);
			int crossed = dbl.crossings - cCross;
			bool tOk = want ? TIs(ea, ex, ey, edz) : (dbl.tAng == cA && dbl.tOff == cOff && dbl.tDz == cDz);
			Vector2 straight = cDbl.xy + cMove;
			double off2 = (dbl.pos.xy - straight).Length();
			Check(name, crossed == want && tOk && (blocked || off2 < 0.001) && OnT(mo),
				String.Format("crossed %d; %s; player %s, double %s, the straight walk ends at (%.3f,%.3f): off by %.6f; on T(player) %d",
				crossed, TStr(), PStr(mo.pos), PStr(dbl.pos), straight.x, straight.y, off2, OnT(mo)));
		}
	}

	// a stretch of standing still
	void Still(int n) { Seg(n); }

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			red = h.DoorOf(1); blue = h.DoorOf(2); green = h.DoorOf(3);
		}
		if (!dbl) dbl = AjarPassDouble.Get();
		if (!dbl) return;
		if (dbl.crossings != seenCross)
		{
			seenCross = dbl.crossings;
			Console.Printf("AJARTEST info cross n=%d t=%d from line %d; %s; player %s, double %s (floor under it %.3f)", dbl.crossings, tic,
				dbl.lastSrc ? dbl.lastSrc.Index() : -1, TStr(), PStr(mo.pos), PStr(dbl.pos), FloorAt(dbl.pos.xy));
		}
		StrideCheck();
		int watch = CVar.GetCVar("ajar_autotest").GetInt();
		if (watch == 6) TurnWatch(mo);
		else if (watch == 7) DecoyWatch(mo);
		cur = 2;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (mode == 1) Tracking(mo);
		else if (mode == 2) Registers(mo);
		else if (mode == 3) Pumps(mo);
		else if (mode == 4) Rest(mo);
		else if (mode == 5) Views(mo);
		else if (mode == 6) Turn(mo);
		else if (mode == 7) Decoy(mo);
		if (mode != 5 && tic == cur + 2)
			Console.Printf("AJARTEST passDone=1 checks=%d failed=%d", checks, fails);
	}

	// --- MODE=1: tracking --------------------------------------------------------
	void Tracking(Actor mo)
	{
		if (At())
		{
			Console.Printf("AJARTEST info portals in the map: %d", level.LinePortals.Size());
			// the double is ticked after the player: where it stands is this tic's
			Check("startsOnThePlayer", dbl.IsIdentity() && dbl.pos == mo.pos, String.Format("player %s, double %s", PStr(mo.pos), PStr(dbl.pos)));
			HangIn(red, 101);
		}
		// bay 1: RED in 101, every way through
		Walkthrough(mo, "red101_walk", true, 96, 200, 90, 0, WALK, 30, 1, 0, -224, 352, 0);
		Walkthrough(mo, "red101_run", true, 96, 150, 90, 0, RUN, 18, 1, 0, -224, 352, 0);
		Walkthrough(mo, "red101_strafe", true, 96, 200, 0, 90, WALK, 30, 1, 0, -224, 352, 0);
		Walkthrough(mo, "red101_back", true, 96, 200, 270, 180, WALK, 30, 1, 0, -224, 352, 0);
		Walkthrough(mo, "red101_slant30", true, 17.48, 200, 60, 0, WALK, 30, 1, 0, -224, 352, 0, true);   // (slides on the far recess's side: see crossingTicsExact)
		Walkthrough(mo, "red101_runSlant30", true, 174.52, 200, 120, 0, RUN, 16, 1, 0, -224, 352, 0);
		// ... and back through the same door: exactly nothing
		Walkthrough(mo, "red_backThroughSame", false, 320, 100, 270, 0, WALK, 30, 1, 0, 0, 0, 0);
		if (At()) Check("red_backThroughSame_exact", dbl.IsIdentity() && dbl.pos == mo.pos, TStr());
		// out by the door, on on foot: the offset stays
		Walkthrough(mo, "red101_again", true, 96, 200, 90, 0, WALK, 30, 1, 0, -224, 352, 0);
		Walkthrough(mo, "red_onOnFoot", false, -100000, 0, 90, 0, WALK, 18, 0);
		Walkthrough(mo, "red_onOnFootTurned", false, -100000, 0, 200, 0, WALK, 20, 0);
		// bay 2: GREEN and RED in 102
		if (At()) HangIn(green, 102);
		Walkthrough(mo, "green102_walk", true, 1056, 200, 90, 0, WALK, 30, 1, 0, -572, 352, 0);
		if (At()) HangIn(red, 102);
		Walkthrough(mo, "red102_walk", true, 1056, 200, 90, 0, WALK, 30, 1, 0, 736, 352, 0);

		// bay 3: GREEN in 103, a quarter turn
		if (At()) HangIn(green, 103);
		Walkthrough(mo, "green103_walk", true, 2400, 160, 0, 0, WALK, 30, 1, 270, 2544, 1788, 0);
		Walkthrough(mo, "green103_run", true, 2350, 160, 0, 0, RUN, 18, 1, 270, 2544, 1788, 0);
		Walkthrough(mo, "green103_strafe", true, 2400, 160, 90, -90, WALK, 30, 1, 270, 2544, 1788, 0);
		Walkthrough(mo, "green103_back", true, 2400, 160, 180, 180, WALK, 30, 1, 270, 2544, 1788, 0);
		Walkthrough(mo, "green103_slant30", true, 2400, 86.1, 30, 0, WALK, 30, 1, 270, 2544, 1788, 0, true);
		// then moves: the double's are the player's turned (a strafe right, a turn left and a walk)
		Walkthrough(mo, "green103_thenOn", true, 2400, 160, 0, 0, WALK, 30, 1, 270, 2544, 1788, 0);
		Walkthrough(mo, "turned_strafeRight", false, -100000, 0, 90, -90, 8, 8, 0);
		Walkthrough(mo, "turned_turnLeftWalk", false, -100000, 0, 180, 0, 8, 8, 0);
		Walkthrough(mo, "turned_backUp", false, -100000, 0, 270, 180, 8, 8, 0);
		// two different doors in a row: GREEN by 103, then RED by 101
		if (At()) HangIn(red, 101);
		Walkthrough(mo, "twoDoors_first", true, 2400, 160, 0, 0, WALK, 30, 1, 270, 2544, 1788, 0);
		Walkthrough(mo, "twoDoors_second", false, 96, 200, 90, 0, WALK, 30, 1, 270, 2896, 2012, 0);

		// bay 5: the TEAL leaves in 105 and 106
		if (At()) { HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106); }
		Walkthrough(mo, "teal106_east", true, 5250, 128, 0, 0, WALK, 30, 1, 0, 800, 0, 0);
		Walkthrough(mo, "teal_backThroughSame", false, -100000, 0, 180, 0, WALK, 20, 1, 0, 0, 0, 0);
		if (At()) Check("teal_backThroughSame_exact", dbl.IsIdentity() && dbl.pos == mo.pos, TStr());
		Walkthrough(mo, "teal105_west", true, 4800, 128, 180, 0, WALK, 30, 1, 0, -800, 0, 0);
		Walkthrough(mo, "teal_twoInFewTics_in", true, 5370, 128, 0, 0, WALK, 3, 1, 0, 800, 0, 0);
		Walkthrough(mo, "teal_twoInFewTics_out", false, -100000, 0, 180, 0, WALK, 3, 1, 0, 0, 0, 0);

		// bay 6: the ORANGE leaves in 107 and 108 (heights)
		if (At()) { HangIn(Leaf(9, 0), 107); HangIn(Leaf(9, 1), 108); }
		Walkthrough(mo, "orange107_downTheStair", true, 8096, 64, 90, 0, WALK, 70, 1, 0, 0, 544, -128);
		Walkthrough(mo, "orange_backThroughSame", false, -100000, 0, 270, 0, WALK, 20, 1, 0, 0, 0, 0);
		if (At()) Check("orange_backThroughSame_exact", dbl.IsIdentity() && dbl.pos == mo.pos, TStr());
		Walkthrough(mo, "orange108_upTheStair", true, 8096, 470, 270, 0, WALK, 75, 1, 0, 0, -544, 128);
		Walkthrough(mo, "orange107_run", true, 8096, 64, 90, 0, RUN, 36, 1, 0, 0, 544, -128);

		// bay 7: the building's own
		Walkthrough(mo, "gate701_walk", true, 8728, 128, 90, 0, WALK, 30, 1, 270, 7400, 9144, 0);
		Walkthrough(mo, "gate_backThroughSame", false, -100000, 0, 0, 0, WALK, 20, 1, 0, 0, 0, 0);
		Walkthrough(mo, "oneside_plainAToB", true, 9128, 128, 90, 0, WALK, 30, 0);
		Walkthrough(mo, "oneside_oddBToC", true, 9128, 400, 270, 0, WALK, 30, 1, 0, 0, -1200, 0);
		if (At()) Check("oneside_oddBToC_doubleInA", dbl.pos.x > 9000 && dbl.pos.x < 9256 && dbl.pos.y > 0 && dbl.pos.y < 256, PStr(dbl.pos));
		Walkthrough(mo, "oneside_CBackToB", true, 9128, 1300, 90, 0, WALK, 30, 1, 0, 0, 1200, 0);

		// on the line, and astride it: no false crossing
		if (At()) HangIn(red, 101);
		Walkthrough(mo, "onTheLine_still", true, 96, 336, 90, 0, 0, 35, 0);
		Walkthrough(mo, "onTheLine_stepOffBeyond", false, -100000, 0, 90, 0, 1, 10, 1, 0, -224, 352, 0);
		Walkthrough(mo, "onTheLine_stepOffBack", true, 96, 336, 270, 0, 1, 10, 0);
		Walkthrough(mo, "astride_still", true, 96, 330, 90, 0, 0, 35, 0);
		Walkthrough(mo, "astride_walkOn", false, -100000, 0, 90, 0, WALK, 10, 1, 0, -224, 352, 0);
		Walkthrough(mo, "astrideFarSide_still", true, 320, -10, 270, 0, 0, 35, 0);
		Walkthrough(mo, "astrideFarSide_walkOn", false, -100000, 0, 270, 0, WALK, 10, 1, 0, 224, -352, 0);
		if (At())
		{
			Console.Printf("AJARTEST info unexplained jumps %d, two crossings in a tic %d", dbl.unexplained, dbl.twoInOne);
			Check("crossingTicsExact", crossTics > 30 && crossTicErr < 0.001 && dbl.unexplained == 0,
				String.Format("%d crossings in a scripted step: on each the double moved the step's own move, off by %.6f at most", crossTics, crossTicErr));
		}
	}

	// --- MODE=2: registers -------------------------------------------------------
	void Registers(Actor mo)
	{
		if (At()) HangIn(red, 101);
		// over the plate without stopping
		Walkthrough(mo, "reg1_passOver_walk", true, 96, 200, 90, 0, 8, 52, 1, 0, -224, 352, 0);
		Still(40);
		if (At()) Check("reg1_passOverSignsNothing", !Reg(1).signed, PStr(dbl.pos));
		// RED: the double 96 in from the duty room's wall
		Walkthrough(mo, "reg1_walk", true, 96, 200, 90, 0, 8, 37, 1, 0, -224, 352, 0);
		Still(40);
		if (At())
		{
			let r = Reg(1);
			Check("reg1_signedByRED", r.signed && h.said == "Signed in: the duty room.\nIts door is unbolted.",
				String.Format("signed at %d, the double %s, said \"%s\"", r.signedAt, PStr(dbl.pos), h.said));
			Check("reg1_lampGreen", r.frame == 2);
		}
		Still(40);
		if (At()) Check("reg1_doorOpen", DoorGap(11) > 56, String.Format("the steel door's gap %.1f", DoorGap(11)));
		if (At()) { h.Unhang(h.FindFrame(101)); dbl.Reset(); dbl.Posed(mo); }
		Still(20);
		if (At()) Check("reg1_staysSignedDoorDown", Reg(1).signed && DoorGap(11) > 56 && !h.FindFrame(101).door);

		// bay 2: RED's far side is too short, GREEN's long enough
		if (At()) HangIn(red, 102);
		Walkthrough(mo, "reg2_RED_walk", true, 1056, 200, 90, 0, 8, 100, 1, 0, 736, 352, 0, true);
		Still(40);
		if (At()) Check("reg2_notByRED", !Reg(2).signed, String.Format("the double got to %s", PStr(dbl.pos)));
		if (At()) HangIn(green, 102);
		Walkthrough(mo, "reg2_GREEN_walk", true, 1056, 200, 90, 0, 8, 105, 1, 0, -572, 352, 0);
		Still(40);
		if (At()) Check("reg2_signedByGREEN", Reg(2).signed, String.Format("the double %s, player %s", PStr(dbl.pos), PStr(mo.pos)));

		// bay 3: straight on is beside it; a step to the left puts it on
		if (At()) HangIn(green, 103);
		Walkthrough(mo, "reg3_walk", true, 2400, 160, 0, 0, 8, 66, 1, 270, 2544, 1788, 0);
		Still(40);
		if (At()) Check("reg3_notStraightOn", !Reg(3).signed, PStr(dbl.pos));
		Walkthrough(mo, "reg3_stepLeft", false, -100000, 0, 90, 90, 8, 12, 0);
		Still(40);
		if (At()) Check("reg3_signedByGREENTurned", Reg(3).signed, String.Format("the double %s, player %s", PStr(dbl.pos), PStr(mo.pos)));

		// bay 4: GREEN's far side is flat (under the mezzanine: the wrong height); BLUE's climbs the stair
		if (At()) HangIn(green, 104);
		Walkthrough(mo, "reg4_GREEN_walk", true, 3556, 200, 90, 0, 7, 100, 1, 0, 1928, 352, 0);
		Still(40);
		if (At()) Check("reg4_wrongHeightSignsNothing", !Reg(4).signed, String.Format("the double %s, the plate's floor %.0f", PStr(dbl.pos), Reg(4).plateZ));
		if (At()) HangIn(blue, 104);
		Walkthrough(mo, "reg4_BLUE_walk", true, 3556, 200, 90, 0, 7, 100, 1, 0, -522, 352, 0);
		Still(40);
		if (At()) Check("reg4_signedByBLUE", Reg(4).signed && abs(dbl.pos.z - 128) < 0.001, String.Format("the double %s, player %s", PStr(dbl.pos), PStr(mo.pos)));
		Still(60);
		if (At())
		{
			Check("registers_doorsOpen", DoorGap(12) > 56 && DoorGap(13) > 56 && DoorGap(14) > 56,
				String.Format("gaps %.0f %.0f %.0f", DoorGap(12), DoorGap(13), DoorGap(14)));
			Check("registers_5and6NotSigned", !Reg(5).signed && !Reg(6).signed);
		}
	}

	// --- MODE=3: the pumps ---------------------------------------------------------
	int pStart, pCross, pStopped, pBad, pCompared, pSignedAt;
	double pMaxErr;

	void PumpLog(string what)
	{
		Console.Printf("AJARTEST info %s lap %d t=%d: %s; player %s, double %s, floor under the double %.3f", what, dbl.crossings - pCross,
			tic - pStart, TStr(), PStr(mo_pos), PStr(dbl.pos), FloorAt(dbl.pos.xy));
	}
	Vector3 mo_pos;
	int pLaps;

	void Pumps(Actor mo)
	{
		mo_pos = mo.pos;
		// bay 5: run east round the corridor until the double is on register 5
		if (At())
		{
			HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106);
			dbl.Reset(); PoseF(mo, 4932, 128, 0);
			pStart = tic; pCross = dbl.crossings; pStopped = 0; pLaps = 0; pBad = 0; pCompared = 0;
		}
		if (Seg(400))
		{
			int laps = dbl.crossings - pCross;
			if (laps != pLaps)
			{
				pLaps = laps;
				PumpLog("bay5");
				if (dbl.tOff.x != 800 * laps || dbl.tOff.y != 0) pBad++;
			}
			// the double in the sealed corridor walks on its floor
			if (laps >= 1 && dbl.pos.x > 5448 && dbl.pos.x < 7848)
			{
				pCompared++;
				if (dbl.pos.y < 0 || dbl.pos.y > 256 || abs(dbl.pos.z - FloorAt(dbl.pos.xy)) > 0.001) pBad++;
			}
			if (!pStopped && laps == 3 && mo.pos.x + 2400 >= 7360) pStopped = tic;
			if (pStopped) mo.vel = (0, 0, 0);
			else Stride(mo, RUN);
			if (Reg(5).signed && !pSignedAt) pSignedAt = tic;
		}
		if (At())
		{
			Check("bay5_lapsAre800", pBad == 0 && pLaps == 3, String.Format("%d laps, %d tics in the sealed corridor compared", pLaps, pCompared));
			Check("bay5_signed", Reg(5).signed, String.Format("stopped after %d tics, signed after %d tics (%.2f s) at a run; the double %s",
				pStopped - pStart, pSignedAt - pStart, (pSignedAt - pStart) / 35.0, PStr(dbl.pos)));
			Check("bay5_doorOpen", DoorGap(15) > 0, String.Format("%.0f", DoorGap(15)));
		}
		// twenty laps of bay 5 at a run
		if (At()) { dbl.Reset(); PoseF(mo, 4700, 128, 0); pStart = tic; pCross = dbl.crossings; pStopped = 0; }
		if (Seg(1100))
		{
			if (!pStopped && dbl.crossings - pCross == 20) pStopped = tic;
			if (pStopped) mo.vel = (0, 0, 0);
			else Stride(mo, RUN);
		}
		if (At()) Check("bay5_twentyLaps", dbl.crossings - pCross == 20 && TExactly(0, 16000, 0, 0) && OnT(mo),
			String.Format("%d laps in %d tics; %s", dbl.crossings - pCross, pStopped - pStart, TStr()));

		// bay 6: down the stair until the double is on register 6
		if (At())
		{
			HangIn(Leaf(9, 0), 107); HangIn(Leaf(9, 1), 108);
			dbl.Reset(); PoseF(mo, 8096, 64, 90);
			pStart = tic; pCross = dbl.crossings; pStopped = 0; pLaps = 0; pBad = 0; pCompared = 0; pSignedAt = 0; pMaxErr = 0;
		}
		if (Seg(400))
		{
			int laps = dbl.crossings - pCross;
			if (laps != pLaps)
			{
				pLaps = laps;
				PumpLog("bay6");
				if (dbl.tOff.x != 0 || dbl.tOff.y != 544 * laps || dbl.tDz != -128 * laps) pBad++;
			}
			// on the sealed stair, the double is as high over its floor as the player over his
			if (laps >= 1 && dbl.pos.y > 592 && dbl.pos.y < 2200)
			{
				pCompared++;
				double e = abs((dbl.pos.z - FloorAt(dbl.pos.xy)) - (mo.pos.z - FloorAt(mo.pos.xy)));
				pMaxErr = max(pMaxErr, e);
				if (e > 0.001 || dbl.pos.x < 7936 || dbl.pos.x > 8256) pBad++;
			}
			if (!pStopped && laps == 3 && mo.pos.y >= 448) pStopped = tic;
			if (pStopped) mo.vel = (0, 0, 0);
			else Stride(mo, RUN);
			if (Reg(6).signed && !pSignedAt) pSignedAt = tic;
		}
		if (At())
		{
			Check("bay6_lapsAre544Down128", pBad == 0 && pLaps == 3, String.Format("%d laps, %d tics on the sealed stair compared, the most off %.6f", pLaps, pCompared, pMaxErr));
			Check("bay6_signed", Reg(6).signed, String.Format("stopped after %d tics, signed after %d tics (%.2f s) at a run; the double %s",
				pStopped - pStart, pSignedAt - pStart, (pSignedAt - pStart) / 35.0, PStr(dbl.pos)));
			Check("bay6_doorOpen", DoorGap(16) > 0, String.Format("%.0f", DoorGap(16)));
		}
		// twenty laps of bay 6 at a run
		if (At()) { dbl.Reset(); PoseF(mo, 8096, 64, 90); pStart = tic; pCross = dbl.crossings; pStopped = 0; }
		if (Seg(800))
		{
			if (!pStopped && dbl.crossings - pCross == 20) pStopped = tic;
			if (pStopped) mo.vel = (0, 0, 0);
			else Stride(mo, RUN);
		}
		if (At()) Check("bay6_twentyLaps", dbl.crossings - pCross == 20 && TExactly(0, 0, 10880, -2560) && OnT(mo),
			String.Format("%d laps in %d tics; %s", dbl.crossings - pCross, pStopped - pStart, TStr()));
	}

	// --- MODE=4: the rest ----------------------------------------------------------
	Array<Actor> made;
	PassDummy target, shooter;
	Actor rocket, imp;
	Vector3 rocketLast, before;
	int unexplainedBefore;

	Actor Make(class<Actor> what, Vector3 at, double ang = 0)
	{
		Actor a = Actor.Spawn(what, at);
		a.angle = ang;
		made.Push(a);
		return a;
	}

	void Rest(Actor mo)
	{
		// the pass desks
		if (At()) HangIn(red, 101);
		Walkthrough(mo, "desk_walk", true, 96, 200, 90, 0, WALK, 30, 1, 0, -224, 352, 0);
		if (At()) { h.said = ""; PoseF(mo, 160, -256, 0); }
		Still(3);
		if (At()) Check("desk1Resets", dbl.IsIdentity() && dbl.pos == mo.pos && h.said == "Your pass is stamped: it is where you are.", String.Format("said \"%s\"", h.said));
		if (At()) { h.said = ""; PoseF(mo, 100, -256, 0); }
		if (At()) PoseF(mo, 160, -256, 0);
		Still(3);
		if (At()) Check("desk1SaysNothingTwice", dbl.IsIdentity() && h.said == "", String.Format("said \"%s\"", h.said));
		Walkthrough(mo, "desk2_walk", true, 96, 200, 90, 0, WALK, 30, 1, 0, -224, 352, 0);
		if (At()) PoseF(mo, 9472, -256, 0);
		Still(3);
		if (At()) Check("desk2Resets", dbl.IsIdentity() && dbl.pos == mo.pos);

		// a ride in the lift after BLUE: the double rides with the player
		if (At()) HangIn(blue, 104);
		Walkthrough(mo, "lift_walk", true, 3556, 200, 90, 0, WALK, 30, 1, 0, -522, 352, 0);
		if (At()) { PoseF(mo, 4270, 256, 90); before = dbl.pos; h.LiftSend(700, 128); }
		if (Seg(60) && tt == 16)
			Console.Printf("AJARTEST info mid-ride: player z %.3f, double z %.3f (behind by %.3f)", mo.pos.z, dbl.pos.z, mo.pos.z + dbl.tDz - dbl.pos.z);
		if (At()) Check("liftRideMovesTheDouble", abs(mo.pos.z - 128) < 0.001 && abs(dbl.pos.z - before.z - 128) < 0.001 && TIs(0, -522, 352, 0) && OnT(mo),
			String.Format("the double from %s to %s; player %s", PStr(before), PStr(dbl.pos), PStr(mo.pos)));
		if (At()) h.LiftSend(700, 0);
		Still(50);

		// shots through the double, a monster that faces it: GREEN by 102 puts it in the stack
		if (At()) HangIn(green, 102);
		Walkthrough(mo, "shots_walk", true, 1056, 200, 90, 0, 8, 50, 1, 0, -572, 352, 0);
		if (At())
		{
			before = dbl.pos;
			target = PassDummy(Make("PassDummy", (1056, 450, 0)));
			shooter = PassDummy(Make("PassDummy", (1056, 1000, 0), 270));
			Actor puff;
			int dmg;
			[puff, dmg] = shooter.LineAttack(270, 2048, 0, 5, 'Hitscan', "BulletPuff");
			Check("hitscanThroughTheDouble", target.hits == 1 && (dbl.pos - before).Length() == 0 && dbl.health > 0,
				String.Format("the double at %s; the dummy beyond it hit %d times; puff %s", PStr(dbl.pos), target.hits, puff ? PStr(puff.pos) : "none"));
			target.hits = 0;
			rocket = Actor.Spawn("Rocket", (1056, 960, 24));
			rocket.target = shooter;
			rocket.angle = 270;
			rocket.vel = (0, -rocket.speed, 0);
		}
		if (Seg(50) && rocket && !rocket.InStateSequence(rocket.CurState, rocket.ResolveState("Death"))) rocketLast = rocket.pos;
		if (At()) Check("rocketThroughTheDouble", target.hits >= 1 && (dbl.pos - before).Length() == 0,
			String.Format("the double at %s; the dummy beyond it hit %d times by %s; the rocket burst at %s", PStr(dbl.pos), target.hits, target.by, PStr(rocketLast)));
		if (At())
		{
			mo.player.cheats &= ~CF_NOTARGET;
			imp = Make("DoomImp", (1056, 1000, 0), 270);        // 400 from the double, facing it; the player in GREEN's corridor
			if (shooter) shooter.Destroy();
			if (target) target.Destroy();
		}
		Still(70);
		if (At())
		{
			Check("monsterFacingTheDoubleSleeps", imp && !imp.target && !imp.CheckSight(mo),
				String.Format("imp target %s, imp sees the player %d, the double %s", imp && imp.target ? imp.target.GetClassName() .. "" : "none", imp ? imp.CheckSight(mo) : -1, PStr(dbl.pos)));
			if (imp) imp.Destroy();
			mo.player.cheats |= CF_NOTARGET;
		}
		// paper: nothing to bump into
		Walkthrough(mo, "walkThroughTheDouble", true, 300, 100, 0, 0, WALK, 20, 0);
		if (At()) Check("paperFlags", !dbl.bSolid && !dbl.bShootable && dbl.bNoBlockmap && dbl.bNoInteraction && dbl.bNeverTarget);
		// a door taken down while the double is away: nothing
		if (At()) HangIn(red, 101);
		Walkthrough(mo, "doorDown_walk", true, 96, 200, 90, 0, WALK, 30, 1, 0, -224, 352, 0);
		if (At()) { before = dbl.pos; h.Unhang(h.FindFrame(101)); }
		Still(5);
		if (At()) Check("doorTakenDownChangesNothing", TIs(0, -224, 352, 0) && dbl.pos == before && OnT(mo), TStr());
		// an ordinary teleport is not a crossing: T is kept, the double jumps with the player
		if (At()) { before = dbl.pos; unexplainedBefore = dbl.unexplained; cCross = dbl.crossings; mo.Teleport((1000, 100, 0), 90, 0); }
		Still(3);
		if (At()) Check("teleportKeepsT", TIs(0, -224, 352, 0) && OnT(mo) && dbl.crossings == cCross,
			String.Format("the double from %s to %s (by the teleport's own move); unexplained jumps +%d", PStr(before), PStr(dbl.pos), dbl.unexplained - unexplainedBefore));
		// a scripted pose through Posed: also kept; Reset: back on the player
		if (At()) { PoseF(mo, 2200, 100, 0); Check("poseKeepsT", TIs(0, -224, 352, 0) && OnT(mo)); dbl.Reset(); dbl.Posed(mo); Check("resetPutsItOnThePlayer", dbl.pos == mo.pos); }
		// the lines on the screen
		if (At()) { HangIn(red, 101); }
		Walkthrough(mo, "lines_walk", true, 96, 200, 90, 0, 8, 37, 1, 0, -224, 352, 0);
		if (At())
		{
			let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
			string a = ph.PassLine(), b = ph.RegisterLine();
			Check("linesOnTheRegister", a == "PASS  352 ahead  224 left  level" && b == "REGISTER 1: 0 ahead of it, 0 left, level", String.Format("\"%s\" \"%s\"", a, b));
			mo.angle = 0;
		}
		Still(2);
		if (At())
		{
			let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
			string a = ph.PassLine(), b = ph.RegisterLine();
			Check("linesTurned", a == "PASS  224 behind  352 left  level" && b == "REGISTER 1: 0 ahead of it, 0 left, level", String.Format("\"%s\" \"%s\"", a, b));
			dbl.Reset(); dbl.Posed(mo);
			Check("noLinesOnThePlayer", ph.PassLine() == "", ph.PassLine());
		}
		if (At()) { HangIn(blue, 104); dbl.Reset(); PoseF(mo, 3556, 200, 90); }
		Walkthrough(mo, "lines4_walk", true, -100000, 0, 90, 0, 8, 20, 1, 0, -522, 352, 0);
		if (At())
		{
			let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
			string a = ph.PassLine(), b = ph.RegisterLine();
			Check("linesRegisterUp", b.IndexOf("REGISTER 4: ") == 0 && b.IndexOf("128 up") > 0, String.Format("\"%s\" \"%s\"", a, b));
		}
		// with the player's own controls: tools/smoke_PASS_4.cfg holds +forward from about 10 tics into each of
		// the two stretches below for 50 tics (the second with +speed: running)
		if (At()) { HangIn(red, 101); dbl.Reset(); PoseF(mo, 96, 150, 90); cCross = dbl.crossings; Console.Printf("AJARTEST info controls from t=%d", tic); }
		Still(100);
		if (At()) Check("red101_byControls", dbl.crossings - cCross == 1 && TIs(0, -224, 352, 0) && OnT(mo), String.Format("%s; player %s, double %s", TStr(), PStr(mo.pos), PStr(dbl.pos)));
		if (At()) { dbl.Reset(); PoseF(mo, 96, 150, 90); cCross = dbl.crossings; Console.Printf("AJARTEST info running controls from t=%d", tic); }
		Still(100);
		if (At()) Check("red101_byControlsRunning", dbl.crossings - cCross == 1 && TIs(0, -224, 352, 0) && OnT(mo), String.Format("%s; player %s, double %s", TStr(), PStr(mo.pos), PStr(dbl.pos)));
	}

	// --- MODE=5: views (tools/smoke_PASS_5.cfg shoots at 34 + 40 n) ----------------
	void CrossAt(Actor mo, int st, int at, double x, double y, double ang, int n = 5)
	{
		if (st == at) PoseF(mo, x, y, ang);
		if (st > at && st <= at + n) Stride(mo, WALK);
		if (st == at + n + 1) mo.vel = (0, 0, 0);
	}

	void Look(Actor mo, int st, double x, double y, double ang, double pitch = 0)
	{
		if (st >= 28) { PoseF(mo, x, y, ang); mo.pitch = pitch; }
	}

	void Views(Actor mo)
	{
		int i = (tic - 2) / 40, st = (tic - 2) % 40;
		if (tic == 2) mo.GiveInventoryType("Allmap");
		if (st == 0) { dbl.Reset(); dbl.Posed(mo); Console.Printf("AJARTEST view=%d t=%d", i, tic); }
		if (st == 39) Console.Printf("AJARTEST info view %d: player %s, double %s, %s", i, PStr(mo.pos), PStr(dbl.pos), TStr());
		switch (i)
		{
		case 0:     // bay 1: out of RED's far side, the glass; the double in the duty room
			if (st == 1) HangIn(red, 101);
			CrossAt(mo, st, 2, 96, 300, 90, 8);
			Look(mo, st, 320, 144, 90);
			break;
		case 1:     // the same, turned to it
			CrossAt(mo, st, 2, 96, 300, 90, 8);
			Look(mo, st, 320, 144, 118);
			break;
		case 2:     // the same, closer to the glass
			CrossAt(mo, st, 2, 96, 300, 90, 8);
			Look(mo, st, 330, 280, 125, -5);
			break;
		case 3:     // bay 5: one lap; down the sealed corridor through the glass
			if (st == 1) { HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106); }
			CrossAt(mo, st, 2, 5360, 128, 0);
			Look(mo, st, 5330, 208, 0);
			break;
		case 4:     // two laps
			CrossAt(mo, st, 2, 5360, 128, 0);
			CrossAt(mo, st, 10, 5360, 128, 0);
			Look(mo, st, 5330, 208, 0);
			break;
		case 5:     // bay 6: one lap; down the sealed stair through the glass
			if (st == 1) { HangIn(Leaf(9, 0), 107); HangIn(Leaf(9, 1), 108); }
			CrossAt(mo, st, 2, 8096, 500, 90);
			Look(mo, st, 8192, 470, 90, 20);
			break;
		case 6:     // two laps
			CrossAt(mo, st, 2, 8096, 500, 90);
			CrossAt(mo, st, 10, 8096, 500, 90);
			Look(mo, st, 8192, 470, 90, 20);
			break;
		case 7:     // through a hung door: at the foot, into 107; beyond it the stair from its head, and the double on the player
			Look(mo, st, 8096, 450, 90, 0);
			break;
		case 8:     // bay 3, after GREEN by 103: the double is out of sight; the line and the picture
			if (st == 1) HangIn(green, 103);
			CrossAt(mo, st, 2, 2500, 160, 0);
			Look(mo, st, 1628, 384, 90);
			break;
		case 9:     // bay 4, after BLUE by 104: on the landing; the double on the mezzanine
			if (st == 1) HangIn(blue, 104);
			CrossAt(mo, st, 2, 3556, 310, 90);
			Look(mo, st, 4078, 548, 90);
			break;
		case 10:    // the automap (the cfg opens it), after RED by 101
			if (st == 1) HangIn(red, 101);
			CrossAt(mo, st, 2, 96, 300, 90, 8);
			Look(mo, st, 320, 144, 90);
			break;
		case 11:    // the double inside a wall (RED by 101, the player at the far side's mouth)
			CrossAt(mo, st, 2, 96, 300, 90, 8);
			Look(mo, st, 320, 40, 90);
			break;
		case 12:    // the double in the void: four laps of bay 6
			CrossAt(mo, st, 2, 8096, 500, 90);
			CrossAt(mo, st, 8, 8096, 500, 90);
			CrossAt(mo, st, 14, 8096, 500, 90);
			CrossAt(mo, st, 20, 8096, 500, 90);
			Look(mo, st, 8192, 470, 90, 20);
			break;
		case 13:    // bay 7: out of the one-sided doorway's odd face into C; the double in A
			CrossAt(mo, st, 2, 9128, 300, 270);
			Look(mo, st, 9128, 1300, 270);
			break;
		case 14:    // bay 1 again with the picture turned off (the cfg sets ajar_pass_inset 0)
			if (st == 1) HangIn(red, 101);
			CrossAt(mo, st, 2, 96, 300, 90, 8);
			Look(mo, st, 320, 144, 118);
			break;
		}
		if (tic == 2 + 40 * 15) Console.Printf("AJARTEST viewsDone=1");
	}

	// --- MODE=6: round the corner: the pump, a quarter turn, the pump again ---------------------
	// (tools/smoke_PASS_6.cfg shoots the four views first, one in each stretch of 100 tics; the checks follow)
	const MIDX = 4984;          // C5's middle
	const MIDY = 128;
	int lStart, lStartTic, lDone;
	bool inChecks, branchWatch;
	int notOnT, onTTics, branchTics, branchBad, branchInCorr;
	double branchMaxZ;
	Vector3 vPos;
	double vA, vDz;
	Vector2 vOff;
	PassCam cam;
	int c3, n3, o3;

	void TurnWatch(Actor mo)
	{
		if (!inChecks) return;
		onTTics++;
		if (!OnT(mo))
		{
			notOnT++;
			if (notOnT < 5) Console.Printf("AJARTEST info not on T(player) at t=%d: %s, player %s, double %s", tic, TStr(), PStr(mo.pos), PStr(dbl.pos));
		}
		if (!branchWatch) return;
		// the lap after the turn: the double walks down the sealed branch (and across the lab's corridor between its panes)
		branchTics++;
		double e = abs(dbl.pos.z - FloorAt(dbl.pos.xy));
		branchMaxZ = max(branchMaxZ, e);
		if (dbl.pos.x < 7032 || dbl.pos.x > 7224 || dbl.pos.y < -832 || dbl.pos.y > 256 || e > 0.001) branchBad++;
		if (dbl.pos.y < -192 && dbl.pos.y > -320) branchInCorr++;
	}

	// Run east round C5 from its middle until n more crossings and past the middle again; then stand exactly on it.
	void Laps(Actor mo, int n, int len)
	{
		if (At()) { PoseF(mo, MIDX, MIDY, 0); lStart = dbl.crossings; lStartTic = tic; lDone = n ? 0 : tic; }
		if (Seg(len))
		{
			if (!lDone && dbl.crossings - lStart >= n && mo.pos.x >= MIDX) { lDone = tic; PoseF(mo, MIDX, MIDY, 0); }
			if (lDone) mo.vel = (0, 0, 0);
			else Stride(mo, RUN);
		}
		if (At() && !lDone) Console.Printf("AJARTEST info laps: only %d of %d in %d tics", dbl.crossings - lStart, n, len);
	}

	// The game's own taking and hanging (what USE on a frame's mouth runs, AjarFrame.Activate), the player standing still.
	void Use(Actor mo, int frameId)
	{
		h.UseFrame(h.FindFrame(frameId), mo);
		Console.Printf("AJARTEST info USE frame %d: carried %s; said \"%s\"", frameId, h.carried ? h.carried.Label() .. "" : "nothing", h.said);
	}

	void Keep() { vPos = dbl.pos; vA = dbl.tAng; vOff = dbl.tOff; vDz = dbl.tDz; }
	bool Same() { return dbl.pos == vPos && dbl.tAng == vA && dbl.tOff == vOff && dbl.tDz == vDz; }

	// the leaf in 105 taken down and hung in 109; and back
	void LeafTo109(Actor mo) { if (At()) Use(mo, 105); if (At()) Use(mo, 109); }
	void LeafTo105(Actor mo) { if (At()) Use(mo, 109); if (At()) Use(mo, 105); }

	// into 106 from C5's middle at a run, out of 109 facing north, 84 into C5; then on the middle facing east
	void TheTurn(Actor mo)
	{
		if (At()) { PoseF(mo, MIDX, MIDY, 0); cCross = dbl.crossings; }
		if (Seg(30)) Stride(mo, RUN);
		if (At()) { mo.vel = (0, 0, 0); Console.Printf("AJARTEST info the turn: %d crossing(s); %s; player %s", dbl.crossings - cCross, TStr(), PStr(mo.pos)); PoseF(mo, MIDX, MIDY, 0); }
	}

	// k laps, the leaf to 109, the turn, the leaf back, m laps
	void Sequence(Actor mo, int k, int m)
	{
		if (At()) { HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106); dbl.Reset(); PoseF(mo, MIDX, MIDY, 0); }
		Laps(mo, k, 60 * k + 40);
		LeafTo109(mo);
		TheTurn(mo);
		LeafTo105(mo);
		Laps(mo, m, 60 * m + 40);
	}

	// A sweep of C5: the player put on every point of a grid 8 apart over its floor (16 in from the walls); is
	// the double on register 7's plate (in its box, at its height) from any of them?
	void Sweep(Actor mo, string name)
	{
		if (!At()) return;
		let r7 = Reg(7), r5 = Reg(5);
		int n = 0, n7 = 0, n5 = 0;
		double best = 1e9;
		for (double x = 4616; x <= 5352; x += 8)
		{
			for (double y = 16; y <= 240; y += 8)
			{
				PoseF(mo, x, y, 0);
				n++;
				if (r7.OnIt(dbl)) n7++;
				if (r5.OnIt(dbl)) n5++;
				best = min(best, (dbl.pos.xy - r7.pos.xy).Length());
			}
		}
		PoseF(mo, MIDX, MIDY, 0);
		Check(name, n7 == 0, String.Format("%s; %d places in C5: the double on register 7's plate from %d (on register 5's from %d); its middle at the nearest %.1f from register 7's",
			TStr(), n, n7, n5, best));
	}

	void TurnViews(Actor mo)
	{
		int i = tt / 100, st = tt % 100;
		if (tt == 0) { HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106); }
		if (st == 0) Console.Printf("AJARTEST view=%d t=%d", i, tic);
		if (st == 10)
		{
			// T as the turn makes it (set directly: the views are not about the doors)
			dbl.tAng = 270; dbl.tOff = (7000, i == 2 ? 4312 : 5112); dbl.tDz = 0;
		}
		if (st >= 10 && Reg(7)) Reg(7).held = 0;       // (the double on the plate in view 2 is not to sign it)
		if (st >= 12)
		{
			if (i == 0)
			{
				// from C5 by the glass beside 106: the double at the corner, far down the sealed corridor
				Vector3 aim = dbl.Apply((5100, 232, 0));
				PoseF(mo, 5100, 232, VectorAngle(aim.x - 5100, aim.y - 232));
			}
			else PoseF(mo, MIDX, MIDY, 0);
			if (i >= 2 && !cam)
			{
				// a camera in the lab's corridor, looking through the branch's glass: at the double on the plate (2),
				// at the double at the corner (3)
				cam = PassCam(Actor.Spawn("PassCam", i == 2 ? (7128, -200, 0) : (7128, -310, 0)));
				cam.angle = i == 2 ? 270 : 90;
				mo.player.camera = cam;
			}
		}
		if (st == 99)
		{
			Console.Printf("AJARTEST info view %d: player %s, double %s, %s; lines \"%s\" \"%s\"", i, PStr(mo.pos), PStr(dbl.pos), TStr(),
				AjarPassHandler(EventHandler.Find("AjarPassHandler")).PassLine(), AjarPassHandler(EventHandler.Find("AjarPassHandler")).RegisterLine());
			mo.player.camera = mo;
			if (cam) cam.Destroy();
			dbl.Reset();
			dbl.Posed(mo);
		}
	}

	void Turn(Actor mo)
	{
		if (Seg(400)) { TurnViews(mo); return; }
		if (At())
		{
			inChecks = true;
			Console.Printf("AJARTEST viewsDone=1");
			HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106);
			dbl.Reset(); PoseF(mo, MIDX, MIDY, 0);
		}
		// register 5 first (its answer, 3 laps), so that the line names register 7 after the turn (as in MAP19)
		Laps(mo, 3, 220);
		Still(40);
		if (At()) { Check("turn0_register5SignedFirst", Reg(5).signed, PStr(dbl.pos)); dbl.Reset(); dbl.Posed(mo); }

		// 6. a lap more or less before the turn (k 1 and 3, m 1): the double does not get to the plate
		Sequence(mo, 1, 1);
		Still(40);
		if (At()) Check("turn6_k1m1_nothingSigned", !Reg(7).signed && TExactly(270, 6200, 4312, 0), String.Format("%s, the double %s", TStr(), PStr(dbl.pos)));
		Sweep(mo, "turn6_k1m1_sweep");
		Sequence(mo, 3, 1);
		Still(40);
		if (At()) Check("turn6_k3m1_nothingSigned", !Reg(7).signed && TExactly(270, 7800, 4312, 0), String.Format("%s, the double %s", TStr(), PStr(dbl.pos)));
		Sweep(mo, "turn6_k3m1_sweep");

		// the answer: 2 laps, the leaf to 109, the turn, the leaf back, 1 lap
		if (At()) { HangIn(Leaf(8, 0), 105); HangIn(Leaf(8, 1), 106); dbl.Reset(); PoseF(mo, MIDX, MIDY, 0); cCross = dbl.crossings; }
		Laps(mo, 2, 160);
		if (At()) Check("turn1_twoLaps", dbl.crossings - cCross == 2 && TExactly(0, 1600, 0, 0) && OnT(mo), String.Format("%d crossings; %s; the double %s", dbl.crossings - cCross, TStr(), PStr(dbl.pos)));
		// 2. the leaf from 105 hung in 109: T and the double as they were
		if (At()) { Keep(); h.said = ""; Use(mo, 105); }
		if (At()) Use(mo, 109);
		Still(3);
		if (At())
		{
			AjarDoor a = Leaf(8, 0), b = Leaf(8, 1);
			Check("turn2_leafTo109_TKept", Same() && h.FindFrame(109).door == a && !h.FindFrame(105).door && h.FindFrame(106).door == b
				&& a.args[0] == 106 && b.args[0] == 109 && !h.carried,
				String.Format("%s, the double %s (before %s); the leaf in 109 opens onto %d, the one in 106 onto %d; said \"%s\"", TStr(), PStr(dbl.pos), PStr(vPos), a.args[0], b.args[0], h.said));
		}
		// 3. into 106, out of 109: one crossing, a quarter turn, exact; the double straight on
		if (At()) { c3 = crossTics; n3 = notOnT; o3 = onTTics; }
		Walkthrough(mo, "turn3_into106_outOf109", false, MIDX, MIDY, 0, 0, RUN, 30, 1, 270, 7000, 5112, 0);
		if (At()) Check("turn3_onTEveryTic_crossingTicExact", notOnT == n3 && crossTics - c3 == 1 && crossTicErr < 0.001,
			String.Format("off T(player) on %d of %d tics; the crossing tic: the double made the player's step turned by the new T, off by %.6f (the most on any crossing tic so far)",
			notOnT - n3, onTTics - o3, crossTicErr));
		// 5. (before the lap) on C5's middle facing east: the lines; the picture is on
		if (At()) PoseF(mo, MIDX, MIDY, 0);
		Still(2);
		if (At())
		{
			let ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
			string a = ph.PassLine(), b = ph.RegisterLine();
			bool inset = CVar.GetCVar("ajar_pass_inset", players[consoleplayer]).GetBool() && a != "";
			Check("turn5_linesBeforeTheLap", a == "PASS  2144 ahead  0 left  level" && b == "REGISTER 7: 800 ahead of it, 0 left, level" && inset,
				String.Format("\"%s\" \"%s\"; picture %d; the double %s facing %.1f", a, b, inset, PStr(dbl.pos), dbl.angle));
		}
		// 6. no lap after the turn: nowhere in C5 puts the double on the plate
		Sweep(mo, "turn6_k2m0_sweep");
		// 4. the leaf back from 109 into 105: T and the double as they were
		if (At()) Keep();
		LeafTo105(mo);
		Still(3);
		if (At())
		{
			AjarDoor a = Leaf(8, 0), b = Leaf(8, 1);
			Check("turn4_leafBackTo105_TKept", Same() && h.FindFrame(105).door == a && !h.FindFrame(109).door && a.args[0] == 106 && b.args[0] == 105,
				String.Format("%s, the double %s; the leaf in 105 opens onto %d, the one in 106 onto %d", TStr(), PStr(dbl.pos), a.args[0], b.args[0]));
		}
		// 5. one lap east: the double goes the lap south, down the branch, onto the plate
		if (At()) { branchWatch = true; branchTics = branchBad = branchInCorr = 0; branchMaxZ = 0; cCross = dbl.crossings; Keep(); }
		Laps(mo, 1, 100);
		if (At())
		{
			branchWatch = false;
			Check("turn5_oneLapSouth", dbl.crossings - cCross == 1 && TExactly(270, 7000, 4312, 0) && OnT(mo) && dbl.pos.xy == (7128, -672) && dbl.pos.xy - vPos.xy == (0, -800),
				String.Format("%s; the double from %s to %s", TStr(), PStr(vPos), PStr(dbl.pos)));
			Check("turn5_inTheBranchOnItsFloor", branchBad == 0 && branchTics > 30,
				String.Format("%d tics watched, %d outside the branch or off its floor (the most off the floor %.6f); %d of them crossing the lab's corridor between the panes",
				branchTics, branchBad, branchMaxZ, branchInCorr));
		}
		Still(40);
		if (At())
		{
			let r = Reg(7);
			Check("turn5_register7Signed", r.signed && h.said == "Signed in: the room round the corner.\nIts door is unbolted." && r.frame == 2,
				String.Format("signed after %d tics standing; lamp frame %d; said \"%s\"", r.signedAt - lDone, r.frame, h.said));
		}
		Still(40);
		if (At()) Check("turn5_doorOpen", DoorGap(17) > 0, String.Format("the steel door's gap %.0f", DoorGap(17)));
		// 6. a lap more after the turn: nowhere in C5 puts the double on the plate
		Laps(mo, 1, 100);
		Sweep(mo, "turn6_k2m2_sweep");
		// 8. twenty laps more with T turned: exact
		if (At()) cCross = dbl.crossings;
		Laps(mo, 20, 1100);
		if (At()) Check("turn8_twentyLapsTurned", dbl.crossings - cCross == 20 && TExactly(270, 7000, -12488, 0) && OnT(mo),
			String.Format("%d laps in %d tics; %s; the double %s", dbl.crossings - cCross, lDone - lStartTic, TStr(), PStr(dbl.pos)));

		// 7. the other way round: the leaves in 109 and 106; south into 109, out of 106 facing west
		if (At()) { HangIn(Leaf(8, 0), 109); HangIn(Leaf(8, 1), 106); }
		Walkthrough(mo, "turn7_into109_outOf106", true, MIDX, MIDY, 270, 0, RUN, 30, 1, 90, 5112, -5400, 0);
		if (At()) HangIn(Leaf(8, 0), 105);
		if (At()) { PoseF(mo, MIDX, MIDY, 0); Keep(); cCross = dbl.crossings; }
		Laps(mo, 2, 160);
		if (At()) Check("turn7_lapsGoNorth", dbl.crossings - cCross == 2 && TExactly(90, 5112, -3800, 0) && OnT(mo) && dbl.pos - vPos == (0, 1600, 0),
			String.Format("%s; the double from %s to %s", TStr(), PStr(vPos), PStr(dbl.pos)));
		if (At())
		{
			Console.Printf("AJARTEST info unexplained jumps %d, two crossings in a tic %d", dbl.unexplained, dbl.twoInOne);
			Check("turn_everyTicOnT_everyCrossingTicExact", dbl.unexplained == 0 && notOnT == 0 && crossTics >= 30 && crossTicErr < 0.001,
				String.Format("off T(player) on %d of %d tics; %d crossings in a scripted step, on each the double moved the step's own move turned by T, off by %.6f at most; unexplained jumps %d",
				notOnT, onTTics, crossTics, crossTicErr, dbl.unexplained));
		}
	}

	// --- MODE=7: the decoy ---------------------------------------------------------------------
	// Bay 8: D the monsters' hall (1000..2200, -1800..-1000), P the player's room east of it (2216..2816), an
	// opening between (y -1528..-1272), G south of D behind glass (its pane y -1800, x 1200..1600). Every
	// monster is made here; T is set directly (a translation: where the double stands is the point, not a door).
	const WORDS = "Something took the white figure for you.\nThey go by the pass too.";
	AjarPassHandler ph;
	Array<Actor> shots;
	Array<double> shotX, shotY;
	Array<bool> shotDone;
	int playerHurt, bloodMade, baitDamaged, sceneAt, tookAt, tookAt2;
	Actor m1, m2, m3;
	PassDummy dummy;
	int bites, offBait, totM, totI, totK, totF;
	int seenTics;
	State lastState;

	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || CVar.GetCVar("ajar_autotest").GetInt() != 7 || !e.thing) return;
		if (e.thing is "Blood") bloodMade++;
		if (!e.thing.bMissile) return;
		shots.Push(e.thing);
		shotX.Push(e.thing.pos.x); shotY.Push(e.thing.pos.y); shotDone.Push(false);
		Actor by = e.thing.target;
		Console.Printf("AJARTEST info shot t=%d %s at (%.1f,%.1f) by %s at (%.1f,%.1f), its tracer/target %s", tic, e.thing.GetClassName(), e.thing.pos.x, e.thing.pos.y,
			by ? by.GetClassName() .. "" : "none", by ? by.pos.x : 0, by ? by.pos.y : 0, by && by.target ? by.target.GetClassName() .. "" : "none");
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || CVar.GetCVar("ajar_autotest").GetInt() != 7 || !e.thing) return;
		if (e.thing.player) playerHurt++;
		if (e.thing is "AjarPassBait") baitDamaged++;
		Console.Printf("AJARTEST info hurt t=%d %s by %s via %s, %d (health now %d)", tic, e.thing.GetClassName(),
			e.DamageSource ? e.DamageSource.GetClassName() .. "" : "none", e.Inflictor ? e.Inflictor.GetClassName() .. "" : "none", e.Damage, e.thing.health);
	}

	// every tic: where each shot was last seen before it burst; the player kept at full health (BUDDHA: hurt, counted, never killed)
	void DecoyWatch(Actor mo)
	{
		if (mo.health < 100) mo.A_SetHealth(100);
		for (int i = 0; i < shots.Size(); i++)
		{
			if (shotDone[i]) continue;
			Actor s = shots[i];
			if (s && s.bMissile) { shotX[i] = s.pos.x; shotY[i] = s.pos.y; continue; }
			shotDone[i] = true;
			Console.Printf("AJARTEST info shot %d burst at (%.1f,%.1f) t=%d", i, shotX[i], shotY[i], tic);
		}
	}

	AjarPassBait Bait() { return dbl.bait; }
	string Tgt(Actor a)
	{
		if (!a) return "gone";
		if (!a.target) return "none";
		if (a.target == dbl.bait) return "the bait";
		if (a.target.player) return "the player";
		return a.target.GetClassName() .. "";
	}
	string Where(Actor a) { return a ? PStr(a.pos) : "gone"; }

	// the player at (px, py) facing ang, the double at (bx, by): T a translation
	void Apart(Actor mo, double px, double py, double ang, double bx, double by)
	{
		PoseF(mo, px, py, ang);
		dbl.tAng = 0; dbl.tOff = (bx - px, by - py); dbl.tDz = 0;
		dbl.Posed(mo);
	}

	// everything made so far goes, and every shot in flight
	void Clear(Actor mo)
	{
		for (int i = 0; i < made.Size(); i++) if (made[i]) made[i].Destroy();
		made.Clear();
		for (int i = 0; i < shots.Size(); i++) if (shots[i] && !shotDone[i]) { shots[i].Destroy(); shotDone[i] = true; }
		m1 = m2 = m3 = null; dummy = null;
	}

	int shotMark;
	Vector2 baitAt;

	void Decoy(Actor mo)
	{
		if (At())
		{
			ph = AjarPassHandler(EventHandler.Find("AjarPassHandler"));
			mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);
			mo.player.cheats |= CF_BUDDHA;
			mo.GiveInventoryType("Allmap");
			ph.decoy = false;
			// a. switched off: an imp facing the double sleeps (the player out of its sight)
			Apart(mo, 2600, -1750, 90, 1700, -1700);
			m1 = Make("DoomImp", (1400, -1700, 0), 0);
		}
		Still(70);
		if (At())
		{
			Check("decoy_a_offAnImpFacingTheDoubleSleeps", !m1.target && !m1.CheckSight(mo) && !Bait(),
				String.Format("imp target %s, sees the player %d; the double %s; bait %d", Tgt(m1), m1.CheckSight(mo), PStr(dbl.pos), Bait() != null));
			Clear(mo);
			totM = level.total_monsters; totI = level.total_items; totK = level.killed_monsters; totF = level.found_items;
		}

		// b. switched on: the imp facing the double wakes to it; one facing away sleeps on; c. its fireballs pass
		if (At())
		{
			ph.decoy = true;
			Apart(mo, 2600, -1750, 90, 1700, -1700);
			m1 = Make("DoomImp", (1400, -1700, 0), 0);          // the double 300 ahead of it
			m2 = Make("DoomImp", (1400, -1550, 0), 180);        // the double 335 behind it
			dummy = PassDummy(Make("PassDummy", (1950, -1700, 0), 180));   // behind the bait, on the first imp's line
			sceneAt = tic; tookAt = 0;
		}
		if (Seg(70))
		{
			if (!tookAt && m1.target && m1.target == Bait()) tookAt = tic;
			if (tt == 1) Console.Printf("AJARTEST info b: the bait %d, in the level %d", Bait() != null, Bait() ? level.IsPointInLevel(Bait().pos) : -1);
		}
		if (At())
		{
			Check("decoy_b_wakesToTheBait", tookAt && tookAt - sceneAt <= 40 && m1.target == Bait() && !m1.CheckSight(mo),
				String.Format("woke after %d tics, target %s, sees the player %d, sees the bait %d", tookAt ? tookAt - sceneAt : -1, Tgt(m1), m1.CheckSight(mo), Bait() ? m1.CheckSight(Bait()) : -1));
			Check("decoy_b_facingAwaySleeps", !m2.target, String.Format("target %s, sees the bait %d", Tgt(m2), Bait() ? m2.CheckSight(Bait()) : -1));
			Check("decoy_m_wordsAtTheFirst", ph.decoyWords == 1 && h.said == WORDS, String.Format("said \"%s\"", h.said));
			// c. one thrown at it by the script (the imp's own missile, aimed at the bait) and those it throws itself
			shotMark = shots.Size();
			baitAt = Bait().pos.xy;
			m1.SpawnMissile(Bait(), "DoomImpBall");
			bloodMade = 0; baitDamaged = 0;
		}
		Seg(200);
		if (At())
		{
			// each fireball burst beyond the bait (east of it: the dummy is at x 1950) or on the dummy
			int n = 0, beyond = 0;
			string burst = "";
			for (int i = shotMark; i < shots.Size(); i++)
			{
				if (!shotDone[i]) continue;
				n++;
				burst = burst .. String.Format(" (%.0f,%.0f)", shotX[i], shotY[i]);
				if (shotX[i] > baitAt.x + 16) beyond++;
			}
			Check("decoy_c_fireballsPassTheBait", n >= 1 && beyond == n && dummy.hits >= 1 && Bait() && Bait().health == 1000 && baitDamaged == 0,
				String.Format("%d fireballs burst at%s; the dummy behind hit %d times (by %s); the bait's health %d, damaged %d times; blood %d; imp at %s after %s",
				n, burst, dummy.hits, dummy.by, Bait() ? Bait().health : -1, baitDamaged, bloodMade, Where(m1), Tgt(m1)));
			Clear(mo);
		}

		// d. a demon bites the paper
		if (At())
		{
			Apart(mo, 2700, -1100, 90, 1700, -1300);
			m1 = Make("Demon", (1400, -1300, 0), 0);
			sceneAt = tic; tookAt = 0; bites = 0; lastState = null; offBait = 0; bloodMade = 0; baitDamaged = 0; playerHurt = 0;
		}
		if (Seg(300))
		{
			if (!tookAt && m1.target == Bait()) tookAt = tic;
			if (m1.CurState == m1.MeleeState && lastState != m1.MeleeState && Bait()) Console.Printf("AJARTEST info d: a bite at t=%d, %.1f from the bait", tic, m1.Distance2D(Bait()));
			// a bite: its melee state's first frame (A_Chase goes straight back into it, so the frames are counted)
			if (m1.CurState == m1.MeleeState && lastState != m1.MeleeState) bites++;
			lastState = m1.CurState;
			if (tookAt && m1.target != Bait()) offBait++;
		}
		if (At())
		{
			Check("decoy_d_demonBitesThePaper", tookAt && bites >= 1 && offBait == 0 && m1.target == Bait() && Bait().health == 1000 && baitDamaged == 0 && bloodMade == 0 && playerHurt == 0,
				String.Format("woke after %d tics; %d bites; off the bait %d tics; at %s (the bait %s); the bait's health %d, damaged %d; blood %d; the player hurt %d",
				tookAt ? tookAt - sceneAt : -1, bites, offBait, Where(m1), PStr(Bait().pos), Bait().health, baitDamaged, bloodMade, playerHurt));
			Clear(mo);
		}

		// e. a sergeant fires at the bait: its pellets hit the imp standing behind the bait, which turns on it
		if (At())
		{
			Apart(mo, 2700, -1100, 90, 1400, -1150);
			m1 = Make("ShotgunGuy", (1300, -1150, 0), 0);
			// held where it stands (speed 0): left free it walks into the bait, which is not solid, and fires at it from
			// inside, every which way (in 3 of 5 runs not one pellet hit the imp behind in 350 tics: PLAN.md)
			m1.speed = 0;
			m2 = Make("DoomImp", (1480, -1150, 0), 0);          // 80 behind the bait, facing away from it
			m2.A_SetHealth(1000);                               // (it is to answer, not to die)
			sceneAt = tic; tookAt = tookAt2 = 0; bites = 0; lastState = null;
		}
		if (Seg(350))
		{
			if (!tookAt && m1.target == Bait()) tookAt = tic;
			if (!tookAt2 && m2.target == m1) tookAt2 = tic;
			if (m1.CurState == m1.MissileState && lastState != m1.MissileState) bites++;     // (here: the sergeant's shots)
			lastState = m1.CurState;
		}
		if (At())
		{
			Check("decoy_e_sergeantHitsTheOneBehind", tookAt && tookAt2 && m2.health < 1000,
				String.Format("the sergeant woke to the bait after %d tics and fired %d times in the 350 tics; the imp behind turned on it after %d tics (health %d), target now %s; the sergeant's target now %s (health %d)",
				tookAt ? tookAt - sceneAt : -1, bites, tookAt2 ? tookAt2 - sceneAt : -1, m2.health, Tgt(m2), Tgt(m1), m1.health));
			Clear(mo);
		}

		// f. the player walks into the view of an imp that is on the bait: it stays on the bait
		if (At())
		{
			Apart(mo, 2600, -1750, 90, 1700, -1750);
			m1 = Make("DoomImp", (1400, -1600, 0), 0);
			sceneAt = tic; tookAt = 0;
		}
		if (Seg(40) && !tookAt && m1.target == Bait()) tookAt = tic;
		if (Seg(42)) Stride(mo, WALK);                              // 350 north, to (2600, -1400): in view through the opening
		if (At()) { mo.vel = (0, 0, 0); offBait = 0; seenTics = 0; }
		if (Seg(200))
		{
			if (m1.target != Bait()) offBait++;
			if (m1.CheckSight(mo)) seenTics++;
			else if (tt % 20 == 0) Console.Printf("AJARTEST info f t=%d: no sight of the player from %s", tic, Where(m1));
		}
		if (At())
		{
			// (the imp walks about the bait meanwhile, and so its sight of the player through the opening comes and goes)
			Check("decoy_f_playerInViewItStaysOnTheBait", tookAt && seenTics >= 100 && offBait == 0 && m1.target == Bait(),
				String.Format("woke to the bait after %d tics; the player in its sight on %d of the 200 tics after he walked in; off the bait on %d of them; at %s, the player %s, the double %s",
				tookAt ? tookAt - sceneAt : -1, seenTics, offBait, Where(m1), PStr(mo.pos), PStr(dbl.pos)));
			// g. the player shoots it
			double a = mo.AngleTo(m1);
			mo.angle = a;
			mo.LineAttack(a, 2048, 0, 5, 'Hitscan', "BulletPuff");
		}
		Still(3);
		if (At()) { tookAt = m1.target == mo ? 1 : 0; offBait = 0; }
		if (Seg(70) && m1.target != mo) offBait++;
		if (At())
		{
			Check("decoy_g_shotItTurnsOnThePlayer", tookAt && offBait == 0 && m1.target == mo,
				String.Format("on the player 3 tics after the shot %d; then off him on %d of 70 tics; health %d", tookAt, offBait, m1.health));
		}

		// h. the hand-overs: on the player, the player hidden and the bait seen: the bait after 70 tics; and back
		if (At())
		{
			m1.SetOrigin((1400, -1600, 0), false);
			Apart(mo, 2600, -1750, 90, 1700, -1600);
			sceneAt = tic; tookAt = 0;
		}
		if (Seg(140))
		{
			if (!tookAt && m1.target == Bait()) tookAt = tic;
			if (tt == 1) Console.Printf("AJARTEST info h: target %s, sees the player %d, sees the bait %d", Tgt(m1), m1.CheckSight(mo), m1.CheckSight(Bait()));
		}
		if (At())
		{
			Check("decoy_h_playerHiddenBaitSeen_takesTheBait", tookAt && tookAt - sceneAt >= 62 && tookAt - sceneAt <= 90,
				String.Format("took the bait %d tics after the player was hidden; target now %s", tookAt ? tookAt - sceneAt : -1, Tgt(m1)));
			m1.SetOrigin((1400, -1600, 0), false);
			Apart(mo, 2600, -1400, 90, 2600, -1750);
			sceneAt = tic; tookAt = 0;
		}
		if (Seg(140))
		{
			if (!tookAt && m1.target == mo) tookAt = tic;
			if (tt == 1) Console.Printf("AJARTEST info h: target %s, sees the player %d, sees the bait %d", Tgt(m1), m1.CheckSight(mo), m1.CheckSight(Bait()));
		}
		if (At())
		{
			Check("decoy_h_baitHiddenPlayerSeen_takesThePlayer", tookAt && tookAt - sceneAt >= 62 && tookAt - sceneAt <= 90,
				String.Format("took the player %d tics after the bait was hidden; target now %s", tookAt ? tookAt - sceneAt : -1, Tgt(m1)));
			Clear(mo);
		}

		// i. the double back on the player: every monster after the bait is after the player; the bait is gone
		if (At())
		{
			Apart(mo, 2600, -1750, 90, 1700, -1700);
			m1 = Make("DoomImp", (1400, -1700, 0), 0);
			m2 = Make("Demon", (1400, -1500, 0), 0);
			m3 = Make("DoomImp", (1400, -1300, 0), 180);         // asleep, facing away
		}
		Still(40);
		if (At())
		{
			Console.Printf("AJARTEST info i: before: %s, %s, %s; totals monsters %d items %d kills %d found %d", Tgt(m1), Tgt(m2), Tgt(m3),
				level.total_monsters, level.total_items, level.killed_monsters, level.found_items);
			totM = level.total_monsters; totI = level.total_items; totK = level.killed_monsters; totF = level.found_items;
			tookAt = m1.target == Bait() && m2.target == Bait() ? 1 : 0;
			dbl.Reset(); dbl.Posed(mo);
		}
		Still(2);
		if (At())
		{
			Check("decoy_i_backOnThePlayer", tookAt && m1.target == mo && m2.target == mo && !m3.target && !Bait(),
				String.Format("both were on the bait %d; now %s, %s, %s; the bait %s; handed back %d in all", tookAt, Tgt(m1), Tgt(m2), Tgt(m3), Bait() ? "live" : "gone", ph.decoyHandedBack));
			// n. the totals with the bait live and gone, the same monsters
			Check("decoy_n_totalsUnchanged", level.total_monsters == totM && level.total_items == totI && level.killed_monsters == totK && level.found_items == totF,
				String.Format("monsters %d items %d kills %d found %d (with the bait live: %d %d %d %d)", level.total_monsters, level.total_items, level.killed_monsters, level.found_items, totM, totI, totK, totF));
			Clear(mo);
		}

		// j. the player's own hitscan and rocket through the double; autoaim does not take the bait
		if (At())
		{
			Apart(mo, 2600, -1750, 90, 2600, -1500);
			dummy = PassDummy(Make("PassDummy", (2600, -1300, 0), 270));
		}
		Still(2);
		if (At())
		{
			FTranslatedLineTarget t;
			mo.AimLineAttack(90, 2048, t);
			Actor aimed = t.linetarget;
			Actor puff;
			int dmg;
			[puff, dmg] = mo.LineAttack(90, 2048, 0, 5, 'Hitscan', "BulletPuff");
			int hits = dummy.hits;
			Check("decoy_j_hitscanThroughTheDouble", Bait() && hits == 1 && aimed == dummy,
				String.Format("the bait %s; the dummy beyond hit %d; autoaim took %s", Bait() ? PStr(Bait().pos) : "none", hits, aimed ? aimed.GetClassName() .. "" : "nothing"));
			dummy.hits = 0;
			mo.SpawnPlayerMissile("Rocket", 90);
		}
		Still(40);
		if (At())
		{
			Check("decoy_j_rocketThroughTheDouble", dummy.hits >= 1 && dummy.by == "Rocket", String.Format("the dummy hit %d by %s", dummy.hits, dummy.by));
			dummy.Destroy();
			FTranslatedLineTarget t;
			mo.AimLineAttack(90, 2048, t);
			Check("decoy_j_autoaimDoesNotTakeTheBait", Bait() && t.linetarget != Bait() && !t.linetarget,
				String.Format("with nothing behind it, autoaim took %s", t.linetarget ? t.linetarget.GetClassName() .. "" : "nothing"));
			Clear(mo);
		}

		// k. the bait inside a wall (between D and P), and in the void (beyond G's south wall)
		if (At())
		{
			Apart(mo, 2700, -1750, 90, 2208, -1650);
			m1 = Make("DoomImp", (1900, -1650, 0), 0);
		}
		Still(70);
		if (At())
		{
			Check("decoy_k_baitInAWall_nobodyTakesIt", !m1.target && Bait() && !level.IsPointInLevel(Bait().pos),
				String.Format("imp target %s; the bait %s in the level %d, the imp's sight of it %d, of the player %d", Tgt(m1), PStr(Bait().pos), level.IsPointInLevel(Bait().pos),
				m1.CheckSight(Bait()), m1.CheckSight(mo)));
			Clear(mo);
			Apart(mo, 2700, -1750, 90, 1400, -2400);
			m1 = Make("DoomImp", (1400, -2150, 0), 270);
		}
		Still(70);
		if (At())
		{
			Check("decoy_k_baitInTheVoid_nobodyTakesIt", !m1.target && Bait() && !level.IsPointInLevel(Bait().pos),
				String.Format("imp target %s; the bait %s in the level %d, the imp's sight of it %d", Tgt(m1), PStr(Bait().pos), level.IsPointInLevel(Bait().pos), m1.CheckSight(Bait())));
			Clear(mo);
		}

		// l. an imp behind glass sees the double beyond it and takes the bait; its fireballs burst on the glass
		if (At())
		{
			Apart(mo, 2700, -1750, 90, 1400, -1600);
			m1 = Make("DoomImp", (1400, -2100, 0), 90);
			sceneAt = tic; tookAt = 0; shotMark = shots.Size();
		}
		if (Seg(40) && !tookAt && m1.target == Bait()) tookAt = tic;
		if (At() && tookAt) m1.SpawnMissile(Bait(), "DoomImpBall");
		Seg(250);
		if (At())
		{
			int n = 0, pane = 0;
			string burst = "";
			for (int i = shotMark; i < shots.Size(); i++)
			{
				if (!shotDone[i]) continue;
				n++;
				burst = burst .. String.Format(" (%.0f,%.0f)", shotX[i], shotY[i]);
				if (shotY[i] > -1830 && shotY[i] < -1790) pane++;
			}
			Check("decoy_l_behindGlassTakesTheBait", tookAt && tookAt - sceneAt <= 40,
				String.Format("woke after %d tics, target %s, sees the bait %d", tookAt ? tookAt - sceneAt : -1, Tgt(m1), Bait() ? m1.CheckSight(Bait()) : -1));
			Check("decoy_l_itsFireballsBurstOnTheGlass", n >= 1 && pane == n, String.Format("%d fireballs burst at%s; %d of them on the pane", n, burst, pane));
			Clear(mo);
		}

		// m. the words came once; n. the bait counts for nothing
		if (At())
		{
			Check("decoy_m_wordsOnce", ph.decoyWords == 1, String.Format("said %d times; %d takes, %d turned back to the player by the scan, %d handed back", ph.decoyWords, ph.decoyTakes, ph.decoyBacks, ph.decoyHandedBack));
			let b = Bait();
			Check("decoy_n_baitCountsForNothing", b && !b.bCountKill && !b.bCountItem && !b.bIsMonster && !b.bSolid && b.bNoBlockmap && b.bShootable && b.bNoDamage && b.bNotOnAutomap,
				String.Format("bait %d", b != null));
			dbl.Reset(); dbl.Posed(mo);
		}
	}
}
