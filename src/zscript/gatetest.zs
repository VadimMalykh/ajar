// The gate lab's tests (PLAN.md, "The gate lab (built 2026-12-07)"; the rules hinge.zs, AjarHinge's gate; the map
// tools/map_hinge.py gate()). MAP=HINGE MODE=n tools/smoke.sh, n:
//   17 G1 one leaf      18 G2 the gate whole and out of order      19 G3 the tenant comes      20 G4 the gate broken
//   21 G5 killed and again      22 G6 AFTER: the burst wall      23 G7 the other frames      24 views
//   25 a save and a load in each state of the wall (tools/smoke_HINGE_25.cfg)
// Ids: the row 147..149 on the eve, 127..129 AFTER; the spare frame 156 / 136; the leaves' far sides 348..350 / 328..330.
// Places in NOW's numbers (map_hinge): + 10240 in x on the eve, + 5120 AFTER.

extend class HingeTest
{
	const ROW_E = 147; const ROW_A = 127; const SPARE_E = 156; const SPARE_A = 136;
	const LF_E = 348; const LF_A = 328;
	const GEVE = 10240; const GAFT = 5120;
	int st, stT, sn;
	bool gateDone;
	Actor spider, rk;
	int g0, gTicA, gTicB, gCount, gCountB, gMax, gFired, gMade;
	double gNear;
	bool gFlag, gFlagB;
	Vector2 gPos;
	Array<int> gOrder;
	int runsCrossed, runsStopped, runsTrapped, runsWrong;

	// --- steps: each S() is one step; Next() ends it; stT counts its tics from 0 ----------------------------------
	bool S() { return ++sn == st && stT >= 0; }      // (a step begins the tic after the last ended: AjarHinge's tick has seen it)
	void Next() { st++; stT = -1; }
	Vector2 E(double x, double y) { return (x + GEVE, y); }
	AjarDoor Leaf(int k) { return door[7 + k]; }
	bool InHallE(Actor a) { return a && AjarHinge.InHall(a.pos.xy, AjarHinge.EVE); }
	bool WalkFor(Actor mo, Vector2 p, double ang, int n)
	{
		if (stT == 0) { Pose(mo, p.x, p.y, ang); Keys(WALKKEY); }
		if (stT >= n) { Keys(); return true; }
		return false;
	}
	bool Trapped(Actor mo)
	{
		for (int a = 0; a < 360; a += 45) if (mo.CheckPosition(mo.pos.xy + Actor.AngleToVector(a) * 6)) return false;
		return true;
	}
	// the three leaves into the row's frames (0: none there), on the eve; the rest set aside out of the hand
	void Arrange(int a, int b, int c, bool noTenant = false)
	{
		let mo = players[consoleplayer].mo;
		bool was = hg.gateNoRefuse;
		hg.gateNoRefuse = true;
		for (int k = 1; k <= 3; k++) { AjarDoor d = Leaf(k); if (d.frame) h.Unhang(d.frame); d.carried = true; d.Hide(); }
		h.carried = null;
		for (int i = 0; i < 3; i++)
		{
			int wi = i == 0 ? a : i == 1 ? b : c;
			if (!wi) continue;
			if (F(ROW_E + i).door) { Carry(F(ROW_E + i).door); h.carried = null; }
			h.carried = Leaf(wi);
			h.UseFrame(F(ROW_E + i), mo);
			h.carried = null;
		}
		hg.gateNoRefuse = was;
		if (noTenant) hg.gateSpent = true;
	}
	void ClearTenants()
	{
		let ti = ThinkerIterator.Create("AjarGateTenant");
		Actor a;
		while (a = Actor(ti.Next())) { a.ClearCounters(); a.Destroy(); }
		hg.tenant = null;
		hg.gatePhase = 0;
	}
	string Traced(Actor a, double ang)
	{
		FLineTraceData d;
		a.LineTrace(ang, 4096, 0, 0, a.height / 2, data: d);
		return String.Format("hit type %d at (%.0f,%.0f,%.0f) line %d actor %s, %d portals crossed", d.HitType, d.HitLocation.x, d.HitLocation.y, d.HitLocation.z,
			d.HitLine ? d.HitLine.GetID(0) : -1, d.HitActor ? d.HitActor.GetClassName() : 'none', d.NumPortals);
	}
	void Kill(Actor a) { if (a && a.health > 0) a.DamageMobj(null, null, 100000, 'None', DMG_FORCED); }
	int Alive() { int n = 0; let ti = ThinkerIterator.Create("AjarGateTenant"); Actor a; while (a = Actor(ti.Next())) if (a.health > 0) n++; return n; }
	string TenantStr() { Actor t = hg.tenant; return t ? String.Format("tenant %s health %d phase %d made %d at (%.0f,%.0f)%s", t.GetClassName(), t.health, hg.gatePhase, hg.tenantsMade, t.pos.x, t.pos.y, InHallE(t) ? " in the hall" : AjarHinge.InGatehouse(t.pos.xy, AjarHinge.EVE) ? " in the gatehouse" : "") : "no tenant"; }
	Sector HoleSec() { let it = level.CreateSectorTagIterator(AjarHinge.HOLE_TAG); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	double HoleOpen() { Sector s = HoleSec(); return s ? CZ(s) - FZ(s) : -1; }
	// let a tenant come with the player at p (on the eve): break the gate, then make it whole the next step
	void Breaks() { Arrange(1, 2, 0); }
	string Secs(int tics) { return String.Format("%.2f s", tics / 35.0); }
	// the posts expected for an order (leaf in row frame 1, 2, 3; all hung in the row): bits as AjarHinge.postsOn's
	int Expected(int a, int b, int c)
	{
		Array<int> o, pos;
		o.Resize(4); pos.Resize(4);
		o[0] = 0; o[1] = a; o[2] = b; o[3] = c;
		for (int k = 0; k < 4; k++) pos[k] = 0;
		for (int k = 1; k <= 3; k++) if (o[k]) pos[o[k]] = k;
		int bits = 0;
		for (int s = 1; s <= 2; s++)
		{
			bool hallOn = o[s] != 0 && o[s + 1] != 0 && o[s + 1] != o[s] + 1;
			bool farOn = pos[s] != 0 && pos[s + 1] != 0 && pos[s + 1] != pos[s] + 1;
			if (hallOn) bits |= (1 << (s - 1)) | (1 << (s + 3));
			if (farOn) bits |= (1 << (s + 1)) | (1 << (s + 5));
		}
		return bits;
	}

	void GateTests(Actor mo, int mode)
	{
		if (tic == 1) { mo.player.cheats &= ~CF_NOTARGET; st = 1; stT = -1; }
		sn = 0;
		if (mode == 17) G1(mo);
		else if (mode == 18) G2(mo);
		else if (mode == 19) G3(mo);
		else if (mode == 20) G4(mo);
		else if (mode == 21) G5(mo);
		else if (mode == 22) G6(mo);
		else if (mode == 23) G7(mo);
		else if (mode == 24) GateViews(mo);
		else if (mode == 25) GateSave(mo);
		stT++;
		gMax = max(gMax, Alive());
		if (mode != 24 && mode != 25 && st > sn && !gateDone)
		{
			gateDone = true;
			Info(String.Format("gate: tenants made %d, most alive at once %d, refusals %d, wall changes %d, hole held open %d tics", hg.tenantsMade, gMax, hg.gateRefusals, hg.holeChanges, hg.holeStuck));
			Console.Printf("AJARTEST hingeDone=1 checks=%d failed=%d", checks, fails);
			CVar.FindCVar("ajar_done").SetInt(1);
		}
	}

	// === MODE=17: G1, one leaf ======================================================================================
	void G1(Actor mo)
	{
		if (S()) { Check("gateLeavesAtStart", Leaf(1) && Leaf(2) && Leaf(3) && !Leaf(1).frame && !Leaf(2).frame && !Leaf(3).frame && Walled(LF_E) && Walled(LF_E + 1) && Walled(LF_E + 2), DoorS(Leaf(1)) .. "; " .. DoorS(Leaf(2)) .. "; " .. DoorS(Leaf(3)) .. "; " .. Line_(LF_E)); Next(); }
		for (int k = 1; k <= 3; k++)
		{
			if (S())
			{
				Arrange(0, 0, 0);
				Carry(Leaf(k));
				UseAt(mo, SPARE_E, 32);
				Check(String.Format("g1Leaf%dHungAlone", k), Leaf(k).frame == F(SPARE_E) && LinkedTo(SPARE_E, LF_E + k - 1) && LinkedTo(LF_E + k - 1, SPARE_E) && !hg.Whole(AjarHinge.EVE), SaidNow() .. "; " .. Line_(SPARE_E));
				Next();
			}
			if (S() && WalkFor(mo, Off(SPARE_E, 48), InAngle(SPARE_E) + 180, 32)) { Check(String.Format("g1Leaf%dThrough", k), CameOut(mo, LF_E + k - 1), OutAt(mo, LF_E + k - 1)); Next(); }
			if (S() && WalkFor(mo, Off(LF_E + k - 1, 48), InAngle(LF_E + k - 1) + 180, 32)) { Check(String.Format("g1Leaf%dBack", k), CameOut(mo, SPARE_E), OutAt(mo, SPARE_E)); Next(); }
		}
		// a mastermind in the gatehouse in front of the right leaf's third (leaf 3 hangs alone in the spare frame)
		if (S())
		{
			ClearMonsters();
			spider = Put("SpiderMastermind", Off(LF_E + 2, 200), InAngle(LF_E + 2) + 180);
			spider.bFriendly = false;
			PoseAt(mo, SPARE_E, 160);
			bool seen;
			Vector2 img;
			Line src;
			[seen, img, src] = AjarSight.DoorImage(spider, mo);
			Check("g1EngineSightBlind", !spider.CheckSight(mo) && !mo.CheckSight(spider), Where(spider));
			Check("g1SpiderSeesThrough", seen, String.Format("image (%.0f,%.0f)", img.x, img.y));
			Check("g1PlayerSeesSpider", SeesThrough(mo, spider), Where(mo));
			Next();
		}
		if (S())
		{
			// pushed at the opening by script, its own speed's step a tic for 60 tics
			Vector2 dir = -Inward(LF_E + 2);
			spider.TryMove(spider.pos.xy + dir * 12, 1);
			if (stT >= 60)
			{
				double d = -Past(LF_E + 2, spider.pos.xy);
				Check("g1SpiderCannotComeThrough", AjarHinge.InGatehouse(spider.pos.xy, AjarHinge.EVE) && d > 100, String.Format("%s; %.1f from the far side's line", Where(spider), d));
				Next();
			}
		}
		if (S())
		{
			// left to its own will, after the player through the leaf, 300 tics
			if (stT == 0) { spider.speed = 12; spider.target = mo; spider.SetState(spider.SeeState); gFired = 0; gFlag = false; g0 = mo.health; }
			bool firing = spider.InStateSequence(spider.CurState, spider.MissileState);
			if (firing && !gFlag) gFired++;
			gFlag = firing;
			if (stT >= 300)
			{
				Info(String.Format("g1: the mastermind after the player through one leaf for 300 tics: fired %d times; %s", gFired, Where(spider)));
				Check("g1SpiderStaysInGatehouse", AjarHinge.InGatehouse(spider.pos.xy, AjarHinge.EVE), Where(spider));
				Next();
			}
		}
		if (S())
		{
			// its chaingun by script at an imp's image through the leaf, and the player's shot at it
			spider.speed = 0; spider.target = null; spider.SetState(spider.SpawnState);
			Vector2 sp = Off(LF_E + 2, 200);
			spider.SetOrigin((sp, FloorAt(sp)), false);
			spider.angle = InAngle(LF_E + 2) + 180;
			PutImp(Off(SPARE_E, 120), InAngle(SPARE_E));
			Vector2 img = AjarSight.ImageThrough(L(LF_E + 2), L(SPARE_E), imp.pos.xy);
			double ang = VectorAngle(img.x - spider.pos.x, img.y - spider.pos.y);
			int before = DamageTo(imp);
			Info("g1 the spider's shot: " .. Traced(spider, ang) .. String.Format("; aimed at the image (%.0f,%.0f)", img.x, img.y));
			Vector2 si = AjarSight.ImageThrough(L(SPARE_E), L(LF_E + 2), spider.pos.xy);
			Info("g1 the player's shot: " .. Traced(mo, VectorAngle(si.x - mo.pos.x, si.y - mo.pos.y)) .. String.Format("; from %s at the image (%.0f,%.0f)", Where(mo), si.x, si.y));
			spider.LineAttack(ang, 4096, 0, 20, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ, offsetz: -20);       // (at an imp's height)
			Check("g1SpiderShotCrosses", DamageTo(imp) > before, Where(imp));
			imp.ClearCounters(); imp.Destroy();
			Check("g1PlayerShotCrosses", ShotThrough(mo, spider, SPARE_E, LF_E + 2), Where(spider));
			Next();
		}
		if (S()) { ClearMonsters(); Next(); }
	}

	// === MODE=18: G2, the gate whole and out of order =================================================================
	// a run: posed at p facing ang, walking 40 tics; where it ends (`toGate`: from the hall into the gatehouse)
	void Run(Actor mo, string name, Vector2 p, double ang, bool toGate, double wantX = 1e9, bool check = true)
	{
		if (!S()) return;
		if (!WalkFor(mo, p, ang, 40)) return;
		bool there = toGate ? AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE) : InHallE(mo) && AjarHinge.InHall(mo.pos.xy, AjarHinge.EVE);
		bool home = toGate ? InHallE(mo) : AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE);
		bool trapped = Trapped(mo);
		bool xok = wantX > 1e8 || abs(mo.pos.x - wantX) < 1.5;
		if (there) runsCrossed++; else runsStopped++;
		if (trapped) runsTrapped++;
		if (there && !xok) runsWrong++;
		string info = String.Format("%s; %s%s", Where(mo), there ? "crossed" : home ? "stopped, still where it began" : "elsewhere", trapped ? ", TRAPPED" : "");
		if (check) Check(name, there && xok && !trapped, info);
		else Info(name .. ": " .. info);
		Next();
	}
	void G2(Actor mo)
	{
		if (S()) { Arrange(1, 2, 3, true); Next(); }
		if (S())
		{
			Check("g2WholeLinks", hg.Whole(AjarHinge.EVE) && LinkedTo(ROW_E, LF_E) && LinkedTo(ROW_E + 1, LF_E + 1) && LinkedTo(ROW_E + 2, LF_E + 2) && LinkedTo(LF_E + 1, ROW_E + 1), Line_(ROW_E + 1));
			Check("g2WholeNoPosts", hg.postsOn == 0, String.Format("%d", hg.postsOn));
			Check("g2WholeAfterOldSelves", hg.Whole(AjarHinge.AFTER) && LinkedTo(ROW_A + 1, LF_A + 1), Line_(ROW_A + 1));
			Check("g2LeavesNotDrawnInRow", Leaf(1).bInvisible && Leaf(2).bInvisible && Leaf(3).bInvisible, DoorS(Leaf(2)));
			Next();
		}
		// straight across at every x of the 384 (the player's box 32: x -112..240 keeps it inside), and back
		for (int x = -108; x <= 236; x += 43) Run(mo, String.Format("g2WholeNorthAt%d", x), E(x, -3072 - 56), 90, true, x - 1472 + GEVE);
		for (int x = -108; x <= 236; x += 43) Run(mo, String.Format("g2WholeSouthAt%d", x), E(x - 1472, -3216 + 56), 270, false, x + GEVE);
		// at a slant across the seams and across the whole
		Run(mo, "g2SlantSeam1East", E(-40, -3072 - 70), 60, true);
		Run(mo, "g2SlantSeam1West", E(40, -3072 - 70), 120, true);
		Run(mo, "g2SlantSeam2East", E(88, -3072 - 70), 60, true);
		Run(mo, "g2SlantSeam2West", E(168, -3072 - 70), 120, true);
		Run(mo, "g2SlantShallowWide", E(-110, -3072 - 30), 20, true);
		Run(mo, "g2SlantBackSeam1", E(-1472 - 40, -3216 + 70), 300, false);
		Run(mo, "g2SlantBackSeam2", E(-1344 + 40, -3216 + 70), 240, false);
		if (S()) { Info(String.Format("g2 in order: %d crossed, %d stopped, %d trapped, %d off their place", runsCrossed, runsStopped, runsTrapped, runsWrong)); runsCrossed = runsStopped = runsTrapped = runsWrong = 0; Next(); }
		// all six orders: the posts; the five out of order: slant walks at every seam, both ways
		static const int perm[] = { 1, 2, 3,  1, 3, 2,  2, 1, 3,  2, 3, 1,  3, 1, 2,  3, 2, 1 };
		for (int p = 0; p < 6; p++)
		{
			int a = perm[3 * p], b = perm[3 * p + 1], c = perm[3 * p + 2];
			string ord = String.Format("%d%d%d", a, b, c);
			if (S())
			{
				ClearTenants();
				Arrange(a, b, c, true);
				Next();
			}
			if (S())
			{
				int want = Expected(a, b, c);
				Check("g2Posts" .. ord, hg.postsOn == want && LinkedTo(ROW_E, LF_E + a - 1) && LinkedTo(ROW_E + 1, LF_E + b - 1) && LinkedTo(ROW_E + 2, LF_E + c - 1), String.Format("posts %d, wanted %d; ", hg.postsOn, want) .. Line_(ROW_E));
				Next();
			}
			if (p == 0) continue;
			for (int s = 1; s <= 2; s++)
			{
				double sx = -128 + 128 * s;            // the hall's seam s
				double gx = -1600 + 128 * s;           // the gatehouse's seam between leaves s and s + 1
				Run(mo, String.Format("g2Order%dSeam%dNorthW", a * 100 + b * 10 + c, s), E(sx - 2, -3072 - 56), 90, true, 1e9, false);
				Run(mo, String.Format("g2Order%dSeam%dNorthE", a * 100 + b * 10 + c, s), E(sx + 2, -3072 - 56), 90, true, 1e9, false);
				Run(mo, String.Format("g2Order%dSeam%dSlantE", a * 100 + b * 10 + c, s), E(sx - 40, -3072 - 70), 60, true, 1e9, false);
				Run(mo, String.Format("g2Order%dSeam%dSlantW", a * 100 + b * 10 + c, s), E(sx + 40, -3072 - 70), 120, true, 1e9, false);
				Run(mo, String.Format("g2Order%dGateSeam%dSouth", a * 100 + b * 10 + c, s), E(gx + 2, -3216 + 56), 270, false, 1e9, false);
				Run(mo, String.Format("g2Order%dGateSeam%dSlant", a * 100 + b * 10 + c, s), E(gx + 40, -3216 + 70), 240, false, 1e9, false);
			}
		}
		if (S())
		{
			Info(String.Format("g2 out of order: %d runs crossed, %d stopped, %d trapped", runsCrossed, runsStopped, runsTrapped));
			Check("g2OutOfOrderNobodyTrapped", runsTrapped == 0, String.Format("%d trapped of %d", runsTrapped, runsCrossed + runsStopped));
			Next();
		}
	}

	// === MODE=19: G3, the tenant comes ================================================================================
	// a trial: the gate broken, the player at p (the eve), the gate made whole; until the tenant is wholly in
	void Trial(Actor mo, string name, Vector2 p, double ang)
	{
		if (S()) { ClearTenants(); Arrange(0, 0, 0); Pose(mo, p.x, p.y, ang); Next(); }
		if (S()) { Arrange(1, 2, 3); g0 = level.maptime; gMade = hg.tenantsMade; gFlag = false; gTicA = 0; Next(); }
		if (S())
		{
			Actor t = hg.tenant;
			// stuck in the opening: astride the row for more than five seconds
			if (t && hg.gatePhase == AjarHinge.G_ENTERING) gTicA++;
			if (hg.tenantClear > g0 || stT >= 1400)
			{
				bool came = hg.tenantsMade == gMade + 1 && t && hg.tenantClear > g0;
				Info(String.Format("%s: appeared %s after the gate was whole, through (its middle across) %s after, wholly in %s after it appeared; astride %d tics", name,
					Secs(hg.tenantAt - g0), Secs(hg.tenantFirstIn - hg.tenantAt), Secs(hg.tenantClear - hg.tenantAt), gTicA));
				Check(name, came && gTicA < 175 && InHallE(t), TenantStr());
				Next();
			}
		}
	}
	void G3(Actor mo)
	{
		Trial(mo, "g3TenantComesPlayerWest", E(-240, -3450), 45);
		Trial(mo, "g3TenantComesPlayerEast", E(380, -3520), 135);
		Trial(mo, "g3TenantComesPlayerSouth", E(64, -3560), 90);
		Trial(mo, "g3TenantComesPlayerOutOfSight", E(100, -2408), 0);
		if (S()) { Check("g3OutOfSightReallyOut", !hg.tenant.CheckSight(mo), Where(mo)); Next(); }
		// it does not go back: the player stands before the gate in the hall (the gate whole) for 20 s
		if (S())
		{
			if (stT == 0) { Pose(mo, GEVE + 64, -3072 - 40, 270); gFlag = true; gNear = 1e9; }
			Actor t = hg.tenant;
			if (!InHallE(t)) gFlag = false;
			if (t) gNear = min(gNear, -3072 - t.pos.y - t.radius);
			if (stT >= 700) { Check("g3DoesNotGoBack", gFlag && t.health > 0, String.Format("its box came within %.1f of the row; %s", gNear, TenantStr())); Next(); }
		}
		// the player leaves by the way in (C2, C1) and it cannot follow: 20 s
		if (S())
		{
			if (stT == 0) { Pose(mo, GEVE + 408, -3150, 90); WalkTo(GEVE + 408, -2420); gFlag = true; }
			if (stT == 120) WalkTo(GEVE + 0, -2408);
			if (!InHallE(hg.tenant)) gFlag = false;
			if (stT >= 700) { Check("g3PlayerLeavesTenantStays", gFlag && mo.pos.y > -2460 && hg.tenant.health > 0, Where(mo) .. "; " .. TenantStr()); Next(); }
		}
		// the player goes back through the gate into the gatehouse: it stays in the hall
		if (S())
		{
			if (stT == 0) { Pose(mo, GEVE + 64, -3072 - 56, 90); Keys(WALKKEY); gFlag = true; }
			if (stT == 40) Keys();
			if (stT > 40 && !InHallE(hg.tenant)) gFlag = false;
			if (stT >= 700) { Check("g3PlayerInGatehouseTenantStays", gFlag && AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.EVE), Where(mo) .. "; " .. TenantStr()); Next(); }
		}
		if (S()) { Check("g3NeverTwoAlive", gMax <= 1 && hg.tenantsMade == 4, String.Format("most alive %d, made %d", gMax, hg.tenantsMade)); Next(); }
	}

	// === MODE=20: G4, the gate broken ==================================================================================
	bool LetIn(Actor mo, Vector2 p)
	{
		if (stT == 0) { ClearTenants(); Arrange(0, 0, 0); Pose(mo, p.x, p.y, 90); }
		if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; }
		return stT > 2 && (hg.tenantClear > g0 || stT > 1400);
	}
	void G4(Actor mo)
	{
		if (S() && LetIn(mo, E(-240, -3450))) { Check("g4TenantIn", hg.gatePhase == AjarHinge.G_FREE, TenantStr()); Next(); }
		if (S())
		{
			// held beside the row, its box 12 from the frames' lines: the player takes the left leaf by USE
			Actor t = hg.tenant;
			t.SetOrigin((GEVE + 64, -3072 - 128 - 12, t.pos.z), false);
			t.speed = 0;
			UseAt(mo, ROW_E, 32, 0);
			Check("g4TakeRefusedBesideRow", Leaf(1).frame == F(ROW_E) && Said("Something is in the opening"), SaidNow() .. "; " .. TenantStr());
			Next();
		}
		if (S())
		{
			Actor t = hg.tenant;
			t.SetOrigin((GEVE + 64, -3500, t.pos.z), false);
			t.speed = hg.tenantSpeed;
			UseAt(mo, ROW_E, 32, 0);
			Check("g4TakenTenantAway", h.carried == Leaf(1) && !hg.Whole(AjarHinge.EVE) && Walled(ROW_E), SaidNow() .. "; " .. DoorS(Leaf(1)));
			Next();
		}
		if (S())
		{
			// in the hall for good: 30 s, the player by the spare frame, then walking round
			if (stT == 0) { Pose(mo, GEVE - 250, -3344, 0); gFlag = true; }
			if (stT == 400) Pose(mo, GEVE + 64, -3072 - 40, 270);
			if (!InHallE(hg.tenant)) gFlag = false;
			if (stT >= 1050) { Check("g4TenantInHallForGood", gFlag && hg.tenant.health > 0, TenantStr()); Next(); }
		}
		// astride the opening: a second tenant, held where its middle is 60 into the hall (its box 68 across the middle
		// frame's line)
		if (S())
		{
			if (stT == 0) { Kill(hg.tenant); ClearTenants(); Arrange(0, 0, 0); Pose(mo, GEVE - 240, -3450, 45); }
			if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; }
			Actor t = hg.tenant;
			if (stT > 2 && t && t.health > 0 && hg.gatePhase == AjarHinge.G_ENTERING && Past(ROW_E + 1, t.pos.xy) < -60)
			{
				hg.tenantSpeed = 0;            // (held astride for the trial: Steer gives it this speed)
				t.speed = 0;
				gPos = t.pos.xy;
				Info("g4 astride: " .. TenantStr() .. String.Format("; its box from y %.1f to %.1f, the row's line at -3072", t.pos.y - t.radius, t.pos.y + t.radius));
				Next();
			}
			else if (stT > 1400) { Check("g4Astride", false, TenantStr()); Next(); }
		}
		if (S())
		{
			Pose(mo, GEVE - 200, -3072 - 60, 0);
			h.UseFrame(F(ROW_E + 1), mo);
			Check("g4TakeRefusedAstride", Leaf(2).frame == F(ROW_E + 1) && Said("Something is in the opening"), SaidNow() .. "; " .. TenantStr());
			Next();
		}
		if (S())
		{
			// what the hinge rules alone do: the refusal off, the leaf taken with the body across its line
			if (stT == 0)
			{
				hg.gateNoRefuse = true;
				h.UseFrame(F(ROW_E + 1), mo);
				hg.gateNoRefuse = false;
				Actor t = hg.tenant;
				t.speed = 12; hg.tenantSpeed = 12;
				gPos = t.pos.xy;
				Info("g4 without the refusal: taken " .. (h.carried == Leaf(2) ? "yes" : "no") .. "; " .. Line_(ROW_E + 1) .. "; " .. TenantStr() .. (t.CheckPosition(t.pos.xy) ? "; its place is free" : "; its place is NOT free (over a wall)"));
			}
			if (stT >= 210)
			{
				Actor t = hg.tenant;
				double moved = (t.pos.xy - gPos).Length();
				bool any = false;
				for (int a = 0; a < 360; a += 45) if (t.CheckPosition(t.pos.xy + Actor.AngleToVector(a) * 8)) any = true;
				Info(String.Format("g4 without the refusal, 6 s on: moved %.1f, can step anywhere: %s; ", moved, any ? "yes" : "no") .. TenantStr());
				Next();
			}
		}
		if (S())
		{
			// the leaf hung again (the refusal off): is it free again?
			if (stT == 0) { hg.gateNoRefuse = true; h.UseFrame(F(ROW_E + 1), mo); h.carried = null; hg.gateNoRefuse = false; gPos = hg.tenant.pos.xy; }
			if (stT >= 210) { Info(String.Format("g4 the leaf hung again: the tenant moved %.1f; ", (hg.tenant.pos.xy - gPos).Length()) .. TenantStr()); Kill(hg.tenant); Next(); }
		}
	}

	// === MODE=21: G5, killed and again ==================================================================================
	void G5(Actor mo)
	{
		if (S() && LetIn(mo, E(-240, -3450))) { Check("g5TenantIn", hg.gatePhase == AjarHinge.G_FREE, TenantStr()); Next(); }
		if (S()) { Kill(hg.tenant); gMade = hg.tenantsMade; Check("g5KilledByScript", hg.tenant.health <= 0, TenantStr()); Next(); }
		if (S() && stT >= 350) { Check("g5NoOtherWhileWhole", hg.tenantsMade == gMade && Alive() == 0 && hg.Whole(AjarHinge.EVE), String.Format("made %d, alive %d", hg.tenantsMade, Alive())); Next(); }
		if (S()) { Breaks(); Next(); }
		if (S() && stT >= 5) { Arrange(1, 2, 3); g0 = level.maptime; Next(); }
		if (S() && (hg.tenantClear > g0 || stT > 1400)) { Check("g5AnotherComes", hg.tenantsMade == gMade + 1 && hg.gatePhase == AjarHinge.G_FREE, TenantStr()); Next(); }
		// the player's rockets: from the hall's south-west, a rocket every 18 tics at it
		if (S())
		{
			Actor t = hg.tenant;
			if (stT == 0) { Pose(mo, GEVE - 280, -3560, 45); mo.GiveInventory("RocketLauncher", 1); mo.GiveInventory("RocketAmmo", 50); gCount = 0; gCountB = 0; }
			if (t.health > 0 && stT % 18 == 0)
			{
				double ang = VectorAngle(t.pos.x - mo.pos.x, t.pos.y - mo.pos.y);
				mo.angle = ang;
				mo.pitch = -VectorAngle((t.pos.xy - mo.pos.xy).Length(), t.pos.z + 50 - (mo.pos.z + 41));
				rk = mo.SpawnPlayerMissile("Rocket", ang);
				gCount++;
			}
			if (t.health <= 0 || stT > 2800)
			{
				Check("g5KilledByRockets", t.health <= 0, String.Format("%d rockets, %s", gCount, TenantStr()));
				gMade = hg.tenantsMade;
				Next();
			}
		}
		if (S() && stT >= 350) { Check("g5NoOtherAfterRockets", hg.tenantsMade == gMade && Alive() == 0, String.Format("made %d", hg.tenantsMade)); Next(); }
		// broken and whole again while one lives: no second
		if (S()) { Breaks(); Next(); }
		if (S() && stT >= 5) { Arrange(1, 2, 3); g0 = level.maptime; Next(); }
		if (S() && (hg.tenantClear > g0 || stT > 1400)) { gMade = hg.tenantsMade; Next(); }
		if (S()) { Breaks(); Next(); }
		if (S() && stT >= 5) { Arrange(1, 2, 3); Next(); }
		if (S() && stT >= 350) { Check("g5NoSecondWhileOneLives", hg.tenantsMade == gMade && Alive() == 1, String.Format("made %d, alive %d", hg.tenantsMade, Alive())); Next(); }
		// (a) that break does not count: killed, the gate whole all along, none comes in 10 s
		if (S()) { Kill(hg.tenant); gMade = hg.tenantsMade; Next(); }
		if (S() && stT >= 350) { Check("g5BreakWhileAliveDoesNotCount", hg.tenantsMade == gMade && Alive() == 0 && hg.Whole(AjarHinge.EVE), String.Format("made %d, alive %d", hg.tenantsMade, Alive())); Next(); }
		// (b) broken and made whole after its death: another comes
		if (S()) { Breaks(); Next(); }
		if (S() && stT >= 5) { Arrange(1, 2, 3); g0 = level.maptime; Next(); }
		if (S() && (hg.tenantClear > g0 || stT > 1400)) { Check("g5BreakAfterDeathCounts", hg.tenantsMade == gMade + 1 && hg.gatePhase == AjarHinge.G_FREE, TenantStr()); Next(); }
		if (S()) { Check("g5AtMostOneAlive", gMax <= 1, String.Format("%d", gMax)); Kill(hg.tenant); Next(); }
	}

	// === MODE=22: G6, AFTER: the burst wall ===========================================================================
	int BonesAfter()
	{
		int n = 0;
		let ci = ThinkerIterator.Create("AjarThenCorpse");
		Actor c;
		while (c = Actor(ci.Next())) if (!(AjarHinge.Vacant() && !(AjarThenCorpse(c).who is "AjarGateTenant")) && (AjarHinge.InHall(c.pos.xy, AjarHinge.AFTER) || AjarHinge.InGatehouse(c.pos.xy, AjarHinge.AFTER))) n++;     // (MAP27: the tenant's own, not a company's dead)
		let ti = ThinkerIterator.Create("SpiderMastermind");           // (a stand-in, the tenant itself)
		while (c = Actor(ti.Next())) if (when.TimeOf(c.pos.xy) == AjarHinge.AFTER) n++;
		return n;
	}
	void WallWalks(Actor mo, string state, bool open)
	{
		// from the hall AFTER east into the hole, and from the pocket west
		if (S() && WalkFor(mo, A(400, -3344), 0, 40))
		{
			bool through = mo.pos.x > GAFT + 480;
			Check("g6" .. state .. "FromHall", open ? through : mo.pos.x < GAFT + 448 - 15, Where(mo) .. String.Format("; the hole %.0f open", HoleOpen()));
			Next();
		}
		if (S() && WalkFor(mo, open ? (mo.pos.x, mo.pos.y) : A(560, -3344), 180, 40))
		{
			bool back = mo.pos.x < GAFT + 448;
			Check("g6" .. state .. "FromPocket", open ? back : mo.pos.x > GAFT + 480 + 15, Where(mo));
			Next();
		}
	}
	void G6(Actor mo)
	{
		if (S()) { Check("g6WholeNeverLetIn", !hg.holeBurst && HoleOpen() < 0.01 && hg.holeDress.Size() == 0, String.Format("hole %.0f", HoleOpen())); Next(); }
		WallWalks(mo, "WholeAtFirst", false);
		// a tenant let in while the player stands AFTER
		if (S())
		{
			if (stT == 0) { ClearTenants(); Arrange(0, 0, 0); Pose(mo, GAFT + 300, -3344, 0); }
			if (stT == 2) { Arrange(1, 2, 3); g0 = level.maptime; gTicA = gTicB = 0; }
			if (stT > 2 && !gTicA && InHallE(hg.tenant)) gTicA = level.maptime;
			if (stT > 2 && !gTicB && hg.holeBurst) gTicB = level.maptime;
			if (stT > 2 && (hg.tenantClear > g0 || stT > 1400))
			{
				Check("g6BurstAtOnceWhileAfter", gTicA && gTicB && gTicB - gTicA <= 1 && HoleOpen() >= 111, String.Format("in the hall at %d, the wall burst at %d; hole %.0f", gTicA, gTicB, HoleOpen()));
				Check("g6BurstDressed", hg.holeDress.Size() == 6, String.Format("%d", hg.holeDress.Size()));
				Check("g6TenantNotAfter", BonesAfter() == 0, String.Format("%d", BonesAfter()));
				Next();
			}
		}
		WallWalks(mo, "Burst", true);
		// killed while the player stands AFTER: whole at once
		if (S())
		{
			if (stT == 0) { Pose(mo, GAFT + 300, -3344, 0); Kill(hg.tenant); g0 = level.maptime; }
			if (stT == 2) { Check("g6WholeAtOnceWhileAfter", !hg.holeBurst && HoleOpen() < 0.01 && hg.holeDress.Size() == 0, String.Format("hole %.0f", HoleOpen())); Check("g6KilledNotAfter", BonesAfter() == 0, String.Format("%d", BonesAfter())); Next(); }
		}
		WallWalks(mo, "WholeAfterKill", false);
		// let in and killed while the player is on the eve
		if (S())
		{
			if (stT == 0) { Arrange(1, 2, 0); Pose(mo, GEVE - 240, -3450, 45); }
			if (stT == 5) { Arrange(1, 2, 3); g0 = level.maptime; }
			if (stT > 5 && (hg.tenantClear > g0 || stT > 1400)) { Check("g6BurstWhileOnEve", hg.holeBurst && HoleOpen() >= 111 && when.TimeOf(mo.pos.xy) == AjarHinge.EVE, String.Format("hole %.0f", HoleOpen())); Next(); }
		}
		if (S())
		{
			if (stT == 0) Kill(hg.tenant);
			if (stT == 2) { Check("g6WholeWhileOnEve", !hg.holeBurst && HoleOpen() < 0.01, String.Format("hole %.0f", HoleOpen())); Next(); }
		}
		// a body in the hole when the tenant dies: the wall waits for it
		if (S())
		{
			if (stT == 0) { Arrange(1, 2, 0); Pose(mo, GEVE - 240, -3450, 45); }
			if (stT == 5) { Arrange(1, 2, 3); g0 = level.maptime; }
			if (stT > 5 && (hg.tenantClear > g0 || stT > 1400)) { Pose(mo, GAFT + 464, -3344, 180); Kill(hg.tenant); gCount = hg.holeStuck; Next(); }
		}
		if (S() && stT >= 35) { Check("g6HoleWaitsForBody", hg.holeBurst && HoleOpen() >= 111 && hg.holeStuck > gCount, String.Format("hole %.0f, held %d tics", HoleOpen(), hg.holeStuck - gCount)); Next(); }
		if (S() && WalkFor(mo, (mo.pos.x, mo.pos.y), 180, 30)) { Next(); }
		if (S() && stT >= 3) { Check("g6HoleShutsOnceOut", !hg.holeBurst && HoleOpen() < 0.01 && mo.pos.x < GAFT + 448, Where(mo) .. String.Format("; hole %.0f", HoleOpen())); Next(); }
		// the player in the pocket when the tenant dies: the wall stays burst until he is out on the hall's side
		if (S())
		{
			if (stT == 0) { Arrange(1, 2, 0); Pose(mo, GEVE - 240, -3450, 45); }
			if (stT == 5) { Arrange(1, 2, 3); g0 = level.maptime; }
			if (stT > 5 && (hg.tenantClear > g0 || stT > 1400)) { Pose(mo, GAFT + 640, -3344, 180); Kill(hg.tenant); gCount = hg.holeStuck; Next(); }
		}
		if (S() && stT >= 105) { Check("g6PocketKeepsBurst", hg.holeBurst && HoleOpen() >= 111 && hg.holeStuck > gCount, Where(mo) .. String.Format("; hole %.0f, held %d tics", HoleOpen(), hg.holeStuck - gCount)); Next(); }
		if (S() && WalkFor(mo, (mo.pos.x, mo.pos.y), 180, 36)) { Next(); }
		if (S() && stT >= 3) { Check("g6PocketShutsOnceOut", !hg.holeBurst && HoleOpen() < 0.01 && mo.pos.x < GAFT + 448, Where(mo) .. String.Format("; hole %.0f", HoleOpen())); Next(); }
	}

	// === MODE=23: G7, the other frames ==================================================================================
	void G7(Actor mo)
	{
		if (S())
		{
			Arrange(1, 2, 3, true);
			Check("g7SpareEmpty", !F(SPARE_E).door && Walled(SPARE_E), Line_(SPARE_E));
			bool old = true;
			for (int k = 1; k <= 3; k++) { AjarDoor o = F(ROW_A + k - 1).door; old = old && o && o.IsOld() && AjarHinge.Num(o) == 7 + k && LinkedTo(ROW_A + k - 1, LF_A + k - 1); }
			Check("g7OldSelvesAfterInRow", old, DoorS(F(ROW_A + 1).door) .. "; " .. Line_(ROW_A + 1));
			Next();
		}
		if (S()) { UseAt(mo, ROW_E + 1, 32); Check("g7MiddleTakenByUse", h.carried == Leaf(2) && !hg.Whole(AjarHinge.EVE), SaidNow()); Next(); }
		if (S())
		{
			UseAt(mo, SPARE_E, 32);
			Check("g7MiddleInSpare", Leaf(2).frame == F(SPARE_E) && LinkedTo(SPARE_E, LF_E + 1) && Walled(ROW_E + 1), SaidNow() .. "; " .. Line_(SPARE_E));
			Next();
		}
		if (S())
		{
			int want = (1 << 2) | (1 << 3) | (1 << 6) | (1 << 7);
			Check("g7PostsGatehouseOnly", hg.postsOn == want, String.Format("posts %d, wanted %d", hg.postsOn, want));
			Next();
		}
		if (S() && WalkFor(mo, Off(SPARE_E, 48), InAngle(SPARE_E) + 180, 32)) { Check("g7SpareToMiddleThird", CameOut(mo, LF_E + 1), OutAt(mo, LF_E + 1)); Next(); }
		if (S() && WalkFor(mo, Off(LF_E + 1, 48), InAngle(LF_E + 1) + 180, 32)) { Check("g7MiddleThirdBack", CameOut(mo, SPARE_E), OutAt(mo, SPARE_E)); Next(); }
		if (S()) { Check("g7AfterSpareOld", F(SPARE_A).door && F(SPARE_A).door.IsOld() && LinkedTo(SPARE_A, LF_A + 1), Line_(SPARE_A)); Next(); }
		// AFTER: the old gate whole, walked through into the gatehouse AFTER and back
		if (S()) { ClearTenants(); Arrange(1, 2, 3, true); Next(); }
		if (S() && WalkFor(mo, A(64, -3072 - 56), 90, 40)) { Check("g7AfterThroughOldGate", AjarHinge.InGatehouse(mo.pos.xy, AjarHinge.AFTER) && abs(mo.pos.x - (GAFT + 64 - 1472)) < 1.5, Where(mo)); Next(); }
		if (S() && WalkFor(mo, A(64 - 1472 + 40, -3216 + 56), 270, 40)) { Check("g7AfterBackFromGatehouse", AjarHinge.InHall(mo.pos.xy, AjarHinge.AFTER), Where(mo)); Next(); }
		if (S()) { UseAt(mo, ROW_A, 32); Check("g7AfterOldLeafStays", F(ROW_A).door && F(ROW_A).door.IsOld() && Said("Rusted"), SaidNow()); Next(); }
		if (S()) { Arrange(2, 1, 3, true); Next(); }
		if (S()) { Check("g7AfterPostsFollow", hg.postsOn == Expected(2, 1, 3), String.Format("posts %d, wanted %d", hg.postsOn, Expected(2, 1, 3))); Next(); }
		if (S()) { Check("g7AfterNoTenant", Alive() == 0, String.Format("%d", Alive())); Next(); }
	}

	// === MODE=24: views (tools/smoke_HINGE_24.cfg: a shot at 20 + 70 n) ============================================
	Actor viewT;
	void Lean(AjarDoor d, Vector2 p, double ang)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((p.x, p.y, FloorAt(p)), false);
		d.angle = ang;
		d.Show();
	}
	Actor HeldTenant(Vector2 p, double ang)
	{
		if (viewT) viewT.Destroy();
		viewT = Actor.Spawn("AjarGateTenant", (p.x, p.y, FloorAt(p)));
		viewT.angle = ang;
		viewT.speed = 0;
		viewT.TakeInventory("AjarSense", 1);
		hg.tenant = viewT;
		hg.gatePhase = AjarHinge.G_FREE;
		return viewT;
	}
	void GateViews(Actor mo)
	{
		if (tic == 2) { mo.player.cheats |= CF_NOTARGET; hg.gateSpent = true; }
		if (tic == vt(0) - 5) { Lean(Leaf(2), E(-120, -3400), 270); Lean(Leaf(3), E(40, -3400), 270); Lean(Leaf(1), E(200, -3400), 270); }
		View(mo, 0, E(40, -3600 + 20), 90, "the three leaves leaning side by side out of order (middle, right, left: a test pose), each with its third of the gate");
		if (tic == vt(1) - 5) { Arrange(0, 0, 0, true); Carry(Leaf(2)); h.UseFrame(F(SPARE_E), mo); h.carried = null; spider = Put("SpiderMastermind", Off(LF_E + 1, 260), InAngle(LF_E + 1) + 180); }
		View(mo, 1, Off(SPARE_E, 200), InAngle(SPARE_E) + 180, "the middle leaf hung alone in the spare frame: the gatehouse through it, a mastermind standing there");
		if (tic == vt(2) - 5) { if (spider) spider.Destroy(); Arrange(1, 2, 3, true); }
		View(mo, 2, E(64, -3560), 90, "the gate whole from the hall: one opening 384 wide onto the gatehouse");
		View(mo, 3, E(-260, -3300), 45, "the gate whole at a slant from the hall's west side");
		if (tic == vt(4) - 5) Arrange(3, 1, 2, true);
		View(mo, 4, E(64, -3560), 90, "out of order (right, left, middle): the picture shuffled, a post at each seam that is not in order");
		View(mo, 5, E(10, -3072 - 90), 90, "out of order, close: the post at the seam of frames 1 and 2");
		if (tic == vt(6) - 5) { Arrange(1, 2, 3, true); HeldTenant(E(64 - 1472, -3216 + 180), 270); }
		View(mo, 6, E(64, -3560), 90, "the gate whole: the mastermind in the gatehouse coming (held), seen through the gate");
		if (tic == vt(7) - 5) { viewT.SetOrigin((GEVE + 64, -3072 - 60, FloorAt(E(64, -3132))), false); }
		View(mo, 7, E(-200, -3560), 60, "the mastermind astride the opening (held: its middle 60 into the hall)");
		if (tic == vt(8) - 5) { viewT.SetOrigin((GEVE + 40, -3330, FloorAt(E(40, -3330))), false); viewT.angle = 0; }
		View(mo, 8, E(408, -3100), 225, "the mastermind in the hall, from the way in");
		View(mo, 9, A(64, -3344), 0, "AFTER: the burst wall from the hall (a tenant lives in the hall on the eve)");
		View(mo, 10, A(712, -3344), 180, "AFTER: the burst wall from the pocket, the tenant's bones");
		if (tic == vt(11) - 5) { viewT.Destroy(); hg.tenant = null; }
		View(mo, 11, A(64, -3344), 0, "AFTER: the wall whole from the hall (no tenant on the eve)");
		View(mo, 12, A(712, -3344), 180, "AFTER: the wall whole from the pocket");
		View(mo, 13, E(64 - 1472, -2760), 270, "the gatehouse from its far end: the gate whole, the hall through it");
		if (tic == vt(14) - 5) Arrange(0, 0, 0, true);
		View(mo, 14, E(64 - 1472, -2900), 270, "the gatehouse, the gate shut (no leaf hung): the three far sides, the leaves seen shut, side by side");
		if (tic == vt(15) - 5) Arrange(1, 2, 3, true);
		View(mo, 15, A(64, -3560), 90, "AFTER: the row with the three old leaves (hung in order on the eve): the gatehouse AFTER through it");
		if (tic == vt(16) - 5) Arrange(2, 1, 3, true);
		View(mo, 16, E(-150, -3072 - 70), 30, "out of order (middle, left, right) at a slant: a post at both seams of the row, the gatehouse's seen through behind them");
	}

	// === MODE=25: a save and a load in each state of the wall (tools/smoke_HINGE_25.cfg) =============================
	void GateSave(Actor mo)
	{
		if (S() && LetIn(mo, E(-240, -3450)))
		{
			Info(String.Format("before the first save: burst %d, hole %.0f; ", hg.holeBurst, HoleOpen()) .. TenantStr());
			CVar.FindCVar("ajar_flipstate").SetString(String.Format("burst %d alive %d", hg.holeBurst, Alive()));
			CVar.FindCVar("ajar_flipsave").SetInt(1);
			Next();
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !gFlag) { gFlag = true; Kill(hg.tenant); Info("saved; the tenant killed since"); CVar.FindCVar("ajar_flipload").SetInt(1); }
			if (ph == 2)
			{
				Check("g6LoadKeepsBurst", hg.holeBurst && HoleOpen() >= 111 && Alive() == 1 && hg.holeDress.Size() == 6, String.Format("burst %d hole %.0f alive %d dress %d (saved: %s)", hg.holeBurst, HoleOpen(), Alive(), hg.holeDress.Size(), CVar.FindCVar("ajar_flipstate").GetString()));
				Next();
			}
		}
		if (S())
		{
			if (stT == 0) Kill(hg.tenant);
			if (stT == 3)
			{
				Info(String.Format("before the second save: burst %d, hole %.0f", hg.holeBurst, HoleOpen()));
				gFlagB = false;
				CVar.FindCVar("ajar_flipsave").SetInt(1);
				Next();
			}
		}
		if (S())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 3 && !gTicA) { gTicA = level.maptime; Arrange(1, 2, 0); }
			if (ph == 3 && gTicA && level.maptime == gTicA + 5) { Arrange(1, 2, 3); g0 = level.maptime; }
			if (ph == 3 && gTicA && !gFlagB && ((level.maptime > gTicA + 5 && hg.tenantClear > g0 && hg.holeBurst) || level.maptime > gTicA + 2000))
			{
				gFlagB = true;
				Info("saved; a tenant let in since: " .. TenantStr() .. String.Format("; burst %d", hg.holeBurst));
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 4)
			{
				Check("g6LoadKeepsWhole", !hg.holeBurst && HoleOpen() < 0.01 && Alive() == 0 && hg.holeDress.Size() == 0, String.Format("burst %d hole %.0f alive %d", hg.holeBurst, HoleOpen(), Alive()));
				Console.Printf("AJARTEST hingeDone=1 checks=%d failed=%d", checks, fails);
				CVar.FindCVar("ajar_done").SetInt(1);
				Next();
			}
		}
	}
}
