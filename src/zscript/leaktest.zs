// The leak lab's checks (map LEAK, tools/map_leak.py; leak.zs; PLAN.md, "The leak lab"). MAP=LEAK MODE=n
// tools/smoke.sh. THEN is NOW + (0, 4096). The corridor (y -128..128): stretches S1..S5 at x 0, 528, 1056, 1584,
// 2112, 512 long, the fire door F(k) east of S(k) (x X+512..X+528, y -64..64), F5 into the source room
// (x 2640..3152). Regions: S1..S5 1..5, R3 6, R4 7, the sealed room 8, the source 9. Causes (THEN): F(k) tid
// 10 + k, F6 R3's door, F7 R4's. Named walls: 300 + k west of F(k), 310 + k east of it; 316 / 326 S3's and R3's
// beside F6, 317 / 327 S4's and R4's beside F7. Frames 101 / 121 (S1's north wall), 103 / 123 (the sealed room's
// south wall); RED's far side 201 / 221 (S5's south wall).
//   1 the law; 2 tenants; 3 items; 4 the fire door NOW; 5 the door left hanging; 6 cause and effect in one view;
//   7 views (tools/smoke_LEAK_7.cfg shoots at 70 n); 8 the measure (the longest chain flipped, timed); 9 a door shut
//   THEN keeps Doom out NOW (2026-12-02: monsters in a leaf the leak lowers, and in a region that goes untaken);
//   10 the red skull by time (2026-12-03, then.zs KeysByTime: the leak's key and the automap's rule agree).

class LeakTest : EventHandler
{
	const OFF = 4096;
	const WALKKEY = 0x1900;
	const ALL = (1 << 1) | (1 << 2) | (1 << 3) | (1 << 4) | (1 << 5) | (1 << 6) | (1 << 7) | (1 << 9);
	static const int XS[] = { 0, 0, 528, 1056, 1584, 2112 };        // S(k)'s west end, k 1..5
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarThenHandler th;
	AjarLeakHandler lk;
	AjarDoor clocked, shadow, red;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "LEAK"; }

	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	bool End(int n) { return Seg(n) && tt == n - 1; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	// --- the place ---------------------------------------------------------------------------------------------
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	void Door(int k, int s) { th.SetCause(Cause(10 + k), s, null); }
	bool Taken(int n) { return lk.IsTaken(n); }
	static int Bit(int n) { return 1 << n; }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double FZ(double x, double y) { Sector s = SectorAt(x, y); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	int Light(double x, double y) { return SectorAt(x, y).lightlevel; }
	string Flat(double x, double y) { return TexMan.GetName(SectorAt(x, y).GetTexture(Sector.floor)); }
	string Wall(int id) { Line l = h.FindLine(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "?"; }
	int RegionAt(Actor a) { return AjarLeakHandler.RegionOf(level.PointInSector(a.pos.xy)); }
	// a spot in each region (its light, its floor)
	Vector2 Spot(int n)
	{
		static const double sx[] = { 0, 64, 592, 1120, 1648, 2176, 1312, 1840, 784, 2900 };
		static const double sy[] = { 0, 100, 100, 100, 100, 100, 300, 300, -300, 0 };
		return (sx[n], sy[n]);
	}
	int RLight(int n) { Vector2 p = Spot(n); return Light(p.x, p.y); }
	// a fire door's leaf NOW (k 1..5 along the corridor) and its USE lines' specials
	Sector Leaf(int k) { return SectorAt(XS[k] + 520, 0); }
	double LeafZ(int k) { Sector s = Leaf(k); return s.ceilingplane.ZatPoint(s.centerspot); }
	int LeafSpecial(int k)
	{
		Sector s = Leaf(k);
		int sp = 0;
		for (int i = 0; i < s.lines.Size(); i++) sp = max(sp, s.lines[i].special);
		return sp;
	}
	Line LeafFace(int k)
	{
		Sector s = Leaf(k);
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].v1.p.x == XS[k] + 512 && s.lines[i].v2.p.x == XS[k] + 512) return s.lines[i];
		return null;
	}
	string Looks(string what, int n) { Vector2 p = Spot(n); return String.Format("%s: region %d taken %d light %d floor %s", what, n, Taken(n), RLight(n), Flat(p.x, p.y)); }
	string Taking() { return String.Format("taken %x (want all %x)", lk.taken, ALL); }

	// tenants and items by where they stood at the start
	int T(double x, double y)
	{
		for (int i = 0; i < lk.tenants.Size(); i++) if (abs(lk.homeX[i] - x) < 1 && abs(lk.homeY[i] - y) < 1) return i;
		return -1;
	}
	Actor TA(double x, double y) { int i = T(x, y); return i >= 0 ? lk.tenants[i] : null; }
	bool Home(int i) { Actor a = lk.tenants[i]; return a && !lk.isAway[i] && abs(a.pos.x - lk.homeX[i]) < 1 && abs(a.pos.y - lk.homeY[i]) < 1 && !a.bDormant && !a.bInvisible; }
	bool Present(int i) { Actor a = lk.tenants[i]; return a && !lk.isAway[i] && !a.bDormant && !a.bInvisible && a.health > 0; }
	// the others keep still while one is made to walk (no fight among them, nobody else after the player)
	void StillBut(int keep, bool still)
	{
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if (i == keep || !a || lk.isAway[i] || a.health <= 0) continue;
			if (still) a.Deactivate(null); else a.Activate(null);
		}
	}
	// a tenant sent home by hand (after a walk the test made)
	void SendHome(int i)
	{
		Actor a = lk.tenants[i];
		a.target = null;
		a.SetOrigin((lk.homeX[i], lk.homeY[i], lk.homeZ[i]), false);
		a.angle = lk.homeAngle[i];
		a.SetState(a.SpawnState);
	}
	bool InLimbo(int i) { Actor a = lk.tenants[i]; return a && lk.isAway[i] && RegionAt(a) == 0 && a.bDormant && a.bInvisible; }
	string Who(int i)
	{
		Actor a = i >= 0 ? lk.tenants[i] : null;
		if (!a) return "none";
		return String.Format("%s at (%.0f,%.0f) region %d away %d dormant %d invisible %d health %d (home %.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y,
			RegionAt(a), lk.isAway[i], a.bDormant, a.bInvisible, a.health, lk.homeX[i], lk.homeY[i]);
	}
	Actor Item(double x, double y)
	{
		for (int i = 0; i < lk.items.Size(); i++) { Actor a = lk.items[i]; if (a && abs(a.SpawnPoint.x - x) < 1 && abs(a.SpawnPoint.y - y) < 1) return a; }
		return null;
	}
	bool There(Actor a) { return a && !a.bDestroyed && !a.bInvisible && a.bSpecial; }
	bool Gone(Actor a) { return a && !a.bDestroyed && a.bInvisible && !a.bSpecial; }

	// --- the player's controls: keys "held" for this tic, as watertest.zs does ----------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	bool InThen(Actor mo) { return th.when.InThen(mo.pos.xy); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s region %d", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, InThen(mo) ? "THEN" : "NOW", RegionAt(mo)); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; Keys(); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void Shoot(Actor mo, double ang)
	{
		mo.angle = ang;
		mo.pitch = 0;
		mo.LineAttack(ang, 4096, 0, 10, 'Hitscan', "BulletPuff");
	}
	double AimThrough(Actor mo, int src, int dst, Vector2 p)
	{
		Vector2 img = AjarSight.ImageThrough(h.FindLine(src), h.FindLine(dst), p);
		return VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y);
	}

	// all at once (the views, the measure): NOW as THEN has it, no moving
	void Settle()
	{
		lk.FireDoors();
		int now = lk.Compute();
		if (now != lk.taken) lk.Flip(now);
		for (int n = 1; n < lk.region.Size(); n++) if (lk.region[n]) th.Snap(lk.region[n]);
		for (int k = 0; k < lk.leaf.Size(); k++) if (lk.leafWant[k] >= 0) { lk.Snap(k); lk.leafWant[k] = -1; }
	}
	void AllOpen() { for (int k = 1; k <= 7; k++) Door(k, 1); }

	// the tic gaps (the measure): the longest wall-clock time between two tics in a window
	double lastMs, gapMax;

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		double ms = MSTimeF();
		if (lastMs > 0) gapMax = max(gapMax, ms - lastMs);
		lastMs = ms;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
			}
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		}
		cur = 2;
		if (mode == 1) Law(mo);
		else if (mode == 2) Tenants(mo);
		else if (mode == 3) Items(mo);
		else if (mode == 4) FireDoorNow(mo);
		else if (mode == 5) Hanging(mo);
		else if (mode == 6) OneView(mo);
		else if (mode == 7) Views(mo);
		else if (mode == 8) Measure(mo);
		else if (mode == 9) KeptOut(mo);
		else if (mode == 10) KeysByTime(mo);
		Drive(mo);
		if (mode != 7 && tic == cur + 2) Console.Printf("AJARTEST leakDone=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=1: the law ========================================================================================
	int pitAt;
	void Law(Actor mo)
	{
		if (At())
		{
			Check("startTaken", lk.taken == (ALL & ~Bit(1)), Taking());
			Check("startLooks", Wall(301) ~== "AJICO3" && Wall(311) ~== "STARTAN3" && RLight(1) == 104 && RLight(2) == 176
				&& Flat(64, 100) ~== "AJIFC3" && Flat(592, 100) ~== "FLOOR4_8", Wall(301) .. " " .. Wall(311) .. "; " .. Looks("S1", 1) .. "; " .. Looks("S2", 2));
			// F1 opened by a real USE at its west face THEN
			Pose(mo, 472, OFF, 0);
			PressUse(mo);
		}
		if (At())
		{
			Check("useOpensF1Then", Cause(11).setting == 1);
			Check("allTaken", lk.taken == ALL, Taking());
			Check("s1DoomAtOnce", Wall(301) ~== "STARTAN3" && RLight(1) == 176 && Flat(64, 100) ~== "FLOOR4_8", Looks("S1", 1) .. " wall " .. Wall(301));
			Check("sealedNotTaken", !Taken(8) && RLight(8) == 120, Looks("sealed", 8));
			pitAt = -1;
		}
		// geometry: S4's pit (taken from the start) and S1's alcove (taken now)
		if (Seg(80))
		{
			if (pitAt < 0 && CZ(288, -144) >= 72) pitAt = tt;
			if (tt == 79)
			{
				Check("alcoveOpens", CZ(288, -144) == 72 && pitAt >= 56 && pitAt <= 70, String.Format("ceiling %.1f, open after %d tics", CZ(288, -144), pitAt));
				Check("pitTaken", FZ(1840, 0) == -16 && Flat(1840, 0) ~== "NUKAGE1" && SectorAt(1840, 0).damageamount == 5,
					String.Format("floor %.1f %s damage %d", FZ(1840, 0), Flat(1840, 0), SectorAt(1840, 0).damageamount));
			}
		}
		// each door shut in turn: the frontier stands at it
		for (int k = 1; k <= 5; k++)
		{
			if (At()) Door(k, 0);
			if (At())
			{
				int untaken = 0;
				for (int n = 1; n <= k; n++) untaken |= Bit(n);
				if (k >= 3) untaken |= Bit(6);
				if (k >= 4) untaken |= Bit(7);
				int beyond = k == 5 ? 9 : k + 1;
				Check(String.Format("frontierAtF%d", k), lk.taken == (ALL & ~untaken), Taking());
				Check(String.Format("frontierLooksF%d", k), Wall(300 + k) ~== "AJICO3" && Wall(310 + k) ~== (k == 5 ? "TEKGREN2" : "STARTAN3")
					&& RLight(k) == 104 && RLight(beyond) == (k == 5 ? 192 : 176),
					String.Format("west %s, east %s; ", Wall(300 + k), Wall(310 + k)) .. Looks("west", k) .. "; " .. Looks("east", beyond));
			}
			if (At()) Door(k, 1);
		}
		// a side room by its own door
		if (At()) Door(6, 0);
		if (At())
		{
			Check("sideRoomR3", lk.taken == (ALL & ~Bit(6)), Taking());
			Check("sideRoomR3Looks", Wall(316) ~== "STARTAN3" && Wall(326) ~== "AJILA3" && RLight(6) == 120 && RLight(3) == 176,
				Wall(316) .. " " .. Wall(326) .. "; " .. Looks("R3", 6) .. "; " .. Looks("S3", 3));
			Door(6, 1);
			Door(7, 0);
		}
		if (At())
		{
			Check("sideRoomR4", lk.taken == (ALL & ~Bit(7)), Taking());
			Check("sideRoomR4Looks", Wall(317) ~== "STARTAN3" && Wall(327) ~== "AJILA3" && RLight(7) == 120 && RLight(4) == 176 && Flat(1840, 300) ~== "AJIFA3",
				Wall(317) .. " " .. Wall(327) .. "; " .. Looks("R4", 7) .. "; " .. Looks("S4", 4));
			Door(7, 1);
		}
		if (At()) Check("allTakenAgain", lk.taken == ALL, Taking());
		// F3 shut by a real shot at its target THEN; S4's pit goes once S4 is untaken (F4 shut)
		if (At()) { Pose(mo, XS[3] + 464, OFF, 90); Shoot(mo, 90); }
		if (At())
		{
			Check("targetShutsF3", Cause(13).setting == 0 && lk.taken == (ALL & ~(Bit(1) | Bit(2) | Bit(3) | Bit(6))), Taking());
			Door(3, 1);
			Door(4, 0);
		}
		if (End(80))
			Check("pitGoneUntaken", FZ(1840, 0) == 0 && Flat(1840, 0) ~== "AJIFC3" && SectorAt(1840, 0).damageamount == 0 && !Taken(4),
				String.Format("floor %.1f %s damage %d", FZ(1840, 0), Flat(1840, 0), SectorAt(1840, 0).damageamount));
	}

	// === MODE=2: tenants ========================================================================================
	int iS1, iZ2, iD2, iA3, iB3;
	void Tenants(Actor mo)
	{
		if (At())
		{
			iS1 = T(400, 64); iZ2 = T(700, 64); iD2 = T(900, -40); iA3 = T(1200, 64); iB3 = T(1400, -64);
			Info(String.Format("%d tenants", lk.tenants.Size()));
			Check("s1TenantAwayAtStart", iS1 >= 0 && InLimbo(iS1), Who(iS1));
			Check("s2TenantsHome", iZ2 >= 0 && iD2 >= 0 && Home(iZ2) && Home(iD2), Who(iZ2) .. "; " .. Who(iD2));
			// the demon of S2 goes after the player into S3
			mo.player.cheats &= ~CF_NOTARGET;
			StillBut(iD2, true);
			Pose(mo, 1500, 0, 180);
			let d = lk.tenants[iD2];
			d.target = mo;
			d.SetState(d.SeeState);
		}
		if (Seg(200))
		{
			let d = lk.tenants[iD2];
			if (tt % 40 == 0) Info("demon: " .. Who(iD2));
			if (tt == 199) Check("demonWalkedIntoS3", RegionAt(d) == 3, Who(iD2));
		}
		if (At()) { mo.player.cheats |= CF_NOTARGET; StillBut(iD2, false); Door(2, 0); }
		if (At())
		{
			Check("walkedOutIsGone", InLimbo(iD2), Who(iD2));
			Check("s2ZombieGone", InLimbo(iZ2), Who(iZ2));
			Check("s3TenantsStay", Present(iA3) && Present(iB3), Who(iA3) .. "; " .. Who(iB3));
			Door(2, 1);
		}
		if (At())
		{
			let d = lk.tenants[iD2];
			Check("backAtOwnSpots", Home(iD2) && Home(iZ2) && abs(Actor.DeltaAngle(d.angle, 180)) < 1 && !d.target, Who(iD2) .. "; " .. Who(iZ2));
		}
		// one killed: no corpse while untaken, the corpse and no monster when taken again
		if (At()) lk.tenants[iA3].DamageMobj(null, mo, 1000, 'None');
		if (End(40)) Check("impKilled", lk.tenants[iA3].health <= 0, Who(iA3));
		if (At()) Door(3, 0);
		if (At())
		{
			let a = lk.tenants[iA3];
			Check("corpseNotThereUntaken", a.health <= 0 && a.bInvisible && RegionAt(a) == 3, Who(iA3));
			Check("liveImpAway", InLimbo(iB3), Who(iB3));
			Pose(mo, 1400, -64, 0);                // the player stands on the live imp's spot
		}
		if (At()) Door(3, 1);
		if (At())
		{
			let a = lk.tenants[iA3];
			Check("corpseBackNoMonster", a.health <= 0 && !a.bInvisible && !a.bSolid, Who(iA3));
			Check("spotWaits", lk.isAway[iB3] && lk.Waiting(iB3), Who(iB3));
		}
		if (End(20)) { Check("stillWaits", lk.isAway[iB3], Who(iB3)); Pose(mo, 1300, 0, 0); }
		if (End(2)) Check("backOnceSpotFree", Home(iB3), Who(iB3));
	}

	// === MODE=3: items ==========================================================================================
	Actor key, rl, drop;
	void Items(Actor mo)
	{
		if (At())
		{
			key = Item(1248, 300);
			rl = Item(288, -248);
			Info(String.Format("%d items", lk.items.Size()));
			Check("keyThereTaken", There(key), key ? String.Format("%s", key.GetClassName()) : "no key");
			Check("weaponNotThereUntaken", Gone(rl), rl ? String.Format("%s", rl.GetClassName()) : "no weapon");
			Door(6, 0);
		}
		if (At()) { Check("keyGoneUntaken", Gone(key)); Pose(mo, 1248, 240, 90); WalkTo(1248, 360); }
		if (End(40)) Check("notPickedUpUntaken", !mo.FindInventory("RedSkull") && Gone(key), Where(mo));
		if (At()) Door(6, 1);
		if (At()) { Check("keyBackTaken", There(key)); Pose(mo, 1248, 240, 90); WalkTo(1248, 360); }
		if (End(40)) { Check("keyPickedUp", mo.FindInventory("RedSkull") != null, Where(mo)); Door(6, 0); }
		if (At()) { Check("keyKeptUntaken", mo.FindInventory("RedSkull") != null); Door(6, 1); }
		if (At())
		{
			int lying = 0;
			let it = ThinkerIterator.Create("RedSkull");
			Inventory k;
			while (k = Inventory(it.Next())) if (!k.Owner) lying++;
			Check("keyNotThereAgain", lying == 0 && mo.FindInventory("RedSkull") != null, String.Format("%d lying", lying));
			// the weapon: S1 taken, the alcove opens, the red key opens the Doom door
			Door(1, 1);
		}
		if (At()) Check("weaponThereTaken", There(rl));
		if (End(70)) { Pose(mo, 288, -110, 270); PressUse(mo); }
		if (End(80)) Check("doomDoorOpensWithKey", CZ(288, -168) > 60, String.Format("leaf %.1f", CZ(288, -168)));
		if (At()) WalkTo(288, -248);
		if (End(40)) Check("weaponPickedUp", mo.FindInventory("RocketLauncher") != null, Where(mo));
		if (At()) WalkTo(288, -60);
		if (End(40)) { Info("out: " .. Where(mo)); Door(1, 0); }
		if (At()) Check("weaponKeptUntaken", mo.FindInventory("RocketLauncher") != null && !Taken(1));
		// what a tenant drops is its region's: S2's zombieman
		if (At()) { Actor z = TA(700, 64); if (z) z.DamageMobj(null, mo, 1000, 'None'); }
		if (End(70))
		{
			for (int i = 0; i < lk.items.Size(); i++) if (lk.items[i] && lk.items[i].bDropped && lk.itemRegion[i] == 2) drop = lk.items[i];
			Check("dropIsTheRegions", drop != null && There(drop), drop ? String.Format("%s", drop.GetClassName()) : "none");
			Door(2, 0);
		}
		if (At()) { Check("dropGoneUntaken", Gone(drop)); Door(2, 1); }
		if (At()) Check("dropBackTaken", There(drop));
	}

	// === MODE=4: the fire door NOW ==============================================================================
	double highest;
	void FireDoorNow(Actor mo)
	{
		if (At())
		{
			Check("f1ShutNowShutThen", Cause(11).setting == 0 && LeafZ(1) == 0 && LeafSpecial(1) == 12, String.Format("leaf %.1f special %d", LeafZ(1), LeafSpecial(1)));
			Pose(mo, 472, 0, 0);
			PressUse(mo);
		}
		if (End(70)) Check("useOpensNow", LeafZ(1) > 140, String.Format("leaf %.1f", LeafZ(1)));
		if (End(240)) Check("shutsAgainByItself", LeafZ(1) == 0, String.Format("leaf %.1f", LeafZ(1)));
		// no monster opens it: S2's demon goes for the player behind it
		if (At())
		{
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, 300, 0, 0);
			StillBut(T(900, -40), true);
			let d = TA(900, -40);
			d.target = mo;
			d.SetState(d.SeeState);
			highest = 0;
		}
		if (Seg(200))
		{
			highest = max(highest, LeafZ(1));
			if (tt == 199)
			{
				let d = TA(900, -40);
				Check("noMonsterOpens", highest == 0 && d.pos.x > 528, String.Format("leaf at most %.1f; demon at (%.0f,%.0f)", highest, d.pos.x, d.pos.y));
				Check("lineRefusesMonster", !LeafFace(1).Activate(d, 0, SPAC_Use) && LeafZ(1) == 0);
				mo.player.cheats |= CF_NOTARGET;
				StillBut(T(900, -40), false);
				SendHome(T(900, -40));
			}
		}
		// open THEN: it stands open NOW and cannot be shut
		if (At())
		{
			Check("f2StandsOpen", Cause(12).setting == 1 && LeafZ(2) >= 155.9 && LeafSpecial(2) == 0, String.Format("leaf %.1f special %d", LeafZ(2), LeafSpecial(2)));
			Pose(mo, XS[2] + 472, 0, 0);
			PressUse(mo);
		}
		if (End(200)) Check("cannotBeShut", LeafZ(2) >= 155.9, String.Format("leaf %.1f", LeafZ(2)));
		// opened NOW by USE, then opened THEN while it moves: it stands open, and does not shut
		if (At()) { Pose(mo, 472, 0, 0); PressUse(mo); }
		if (End(20)) { Info(String.Format("rising NOW: %.1f", LeafZ(1))); Pose(mo, 472, OFF, 0); PressUse(mo); }
		if (At()) Check("useOpensF1Then", Cause(11).setting == 1);
		if (End(250)) Check("openThenStandsOpenNow", LeafZ(1) >= 155.9 && LeafSpecial(1) == 0, String.Format("leaf %.1f special %d", LeafZ(1), LeafSpecial(1)));
		// shut THEN with the player NOW in its doorway: it waits, then shuts, and is a Doom door again
		if (At()) { Pose(mo, 520, 0, 0); Door(1, 0); }
		if (End(100)) { Check("waitsForPlayerInDoorway", LeafZ(1) >= 155.9, String.Format("leaf %.1f", LeafZ(1))); Pose(mo, 400, 0, 0); }
		if (End(70)) Check("shutOnceClear", LeafZ(1) == 0 && LeafSpecial(1) == 12, String.Format("leaf %.1f special %d", LeafZ(1), LeafSpecial(1)));
		if (At()) { Pose(mo, 472, 0, 0); PressUse(mo); }
		if (End(60)) Check("doomDoorAgain", LeafZ(1) > 100, String.Format("leaf %.1f", LeafZ(1)));
	}

	// === MODE=5: the door left hanging ==========================================================================
	int iSealed;
	void Hanging(Actor mo)
	{
		if (At())
		{
			Door(1, 1);
			iSealed = T(784, -336);
			Check("sealedUntakenAtFirst", !Taken(8) && RLight(8) == 120 && Flat(784, -300) ~== "AJIFA3" && InLimbo(iSealed), Looks("sealed", 8) .. "; " .. Who(iSealed));
			clocked.Used(mo);
			Pose(mo, 288, 100, 90);
			PressUse(mo);
		}
		if (At()) { Check("clockedIn101", clocked.frame == F(101) && shadow.frame == F(121), h.said); red.Used(mo); }
		if (At()) { Check("carryingRed", h.carried == red, h.said); Pose(mo, 288, 100, 90); Keys(WALKKEY); }
		if (End(30)) { Keys(); Check("intoThen", InThen(mo), Where(mo)); WalkTo(784, OFF - 40); }
		if (End(120)) WalkTo(784, OFF - 440);
		if (End(120)) Check("inSealedRoomThen", InThen(mo) && mo.pos.y < OFF - 160, Where(mo));
		if (At()) { Pose(mo, 784, OFF - 480, 270); PressUse(mo); }
		if (At())
		{
			AjarDoor old = F(103).door;
			Check("redHungThen", red.frame == F(123), h.said);
			Check("oldRedNow", old && old.IsOld() && old.oldOf == red && old.args[0] == 201, old ? String.Format("old %d onto %d", old.IsOld(), old.args[0]) : "none");
			Check("sealedTakenNow", Taken(8) && RLight(8) == 144 && Flat(784, -300) ~== "FLOOR0_1" && Home(iSealed), Looks("sealed", 8) .. "; " .. Who(iSealed));
		}
		// NOW from S5 through RED's far side, old RED's, into the sealed room
		if (At()) { Pose(mo, 2368, -80, 270); Keys(WALKKEY); }
		if (End(30)) { Keys(); Check("walkedIntoSealedNow", !InThen(mo) && RegionAt(mo) == 8, Where(mo)); }
		// the chain: F5 shut THEN, S5 untaken and the sealed room with it
		if (At()) Door(5, 0);
		if (At()) { Check("chainThroughOldDoor", !Taken(5) && !Taken(8) && RLight(8) == 120 && InLimbo(iSealed), Taking() .. "; " .. Looks("sealed", 8)); Door(5, 1); }
		if (At()) Check("chainBack", Taken(5) && Taken(8), Taking());
		// RED taken down THEN: the old door goes, and the room is not taken
		if (At()) { Pose(mo, 784, OFF - 480, 270); PressUse(mo); }
		if (At())
		{
			Check("redDownThen", h.carried == red && !F(123).door && !F(103).door, h.said);
			Check("sealedUntakenAgain", !Taken(8) && Taken(5) && RLight(8) == 120 && Flat(784, -300) ~== "AJIFA3" && InLimbo(iSealed), Looks("sealed", 8) .. "; " .. Who(iSealed));
		}
	}

	// === MODE=6: cause and effect in one view ===================================================================
	int healthAt, shotAt;
	void OneView(Actor mo)
	{
		if (At()) Door(1, 1);
		if (End(80))
		{
			Check("alcoveOpenTaken", CZ(288, -144) == 72, String.Format("alcove %.1f", CZ(288, -144)));
			clocked.Used(mo);
			Pose(mo, 288, 100, 90);
			PressUse(mo);
		}
		if (At())
		{
			Check("clockedIn101", clocked.frame == F(101) && shadow.frame == F(121), h.said);
			mo.player.cheats &= ~CF_GODMODE;       // nobody is hurt: the player is not kept from it
			Pose(mo, 288, -144, 90);                // standing in the Doom door's alcove, facing the frame
			healthAt = mo.health;
		}
		if (At())
		{
			shotAt = level.maptime;
			Shoot(mo, AimThrough(mo, 101, 121, (288, OFF - 116)));
		}
		if (At())
		{
			let c = Cause(11);
			Check("shotFromNowThroughDoor", c.setting == 0, String.Format("set at t=%d (shot at %d)", c.changedAt, shotAt));
			Check("changesRoundThePlayer", !Taken(1) && Wall(301) ~== "AJICO3" && RLight(1) == 104 && Flat(64, 100) ~== "AJIFC3",
				String.Format("flip at t=%d (the cause set at %d): ", lk.flipTic, c.changedAt) .. Looks("S1", 1) .. " wall " .. Wall(301));
			int i = T(400, 64);
			Check("s1TenantGone", i >= 0 && InLimbo(i), Who(i));
		}
		if (End(100))
			Check("alcoveWaitsForPlayer", CZ(288, -144) == 72 && mo.health == healthAt && mo.pos.z == 0, String.Format("alcove %.1f health %d ", CZ(288, -144), mo.health) .. Where(mo));
		if (At()) Pose(mo, 288, -40, 90);
		if (End(70))
		{
			Line l = null;
			Sector a = SectorAt(288, -144);
			for (int i = 0; i < a.lines.Size(); i++) if (a.lines[i].v1.p.y == -128 && a.lines[i].v2.p.y == -128) l = a.lines[i];
			int sd = l && l.frontsector == a ? 1 : 0;
			string face = l ? TexMan.GetName(l.sidedef[sd].GetTexture(Side.top)) : "?";
			Check("alcoveShutWhenClear", CZ(288, -144) == 0 && face ~== "AJICO3" && mo.health == healthAt, String.Format("alcove %.1f face %s health %d", CZ(288, -144), face, mo.health));
		}
	}

	// === MODE=7: views for a person to judge (smoke_LEAK_7.cfg: a shot at about 70 n) ============================
	int viewN;
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Settle();
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s; %s", viewN++, what, Taking()));
	}
	// the NOW leaf of F(k) stood open by hand (a Doom door, opened), for a view past the frontier
	void OpenNow(int k)
	{
		Sector s = Leaf(k);
		s.MoveCeiling(200, s.ceilingplane.PointToDist(s.centerspot, 156), -1, 1, false);
	}
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) { mo.player.mo.bInvisible = true; View(mo, "west end NOW at the start: S1 Post Box, F1 shut", 24, -80, 3); }
		if (Seg(69)) {}
		for (int k = 1; k <= 5; k++)
		{
			if (At())
			{
				AllOpen();
				Door(k, 0);
				View(mo, String.Format("S%d NOW, the frontier at F%d (opened NOW by hand): S%d Post Box, Doom's beyond", k, k, k), XS[k] + 60, -90, 5);
				OpenNow(k);
			}
			if (Seg(69)) {}
		}
		if (At()) { AllOpen(); View(mo, "west end NOW, every door open: Doom's to the source", 24, -80, 3); }
		if (Seg(69)) {}
		if (At()) View(mo, "west end THEN, every door open", 24, OFF - 80, 3);
		if (Seg(69)) {}
		if (At()) { Door(1, 0); Door(2, 0); View(mo, "S2 close NOW, untaken: Post Box", 560, -80, 45); }
		if (Seg(69)) {}
		if (At()) { AllOpen(); View(mo, "S2 close NOW, taken: Doom's", 560, -80, 45); }
		if (Seg(69)) {}
		if (At()) { Door(3, 0); View(mo, "the frontier close at F3 (opened NOW by hand): S3 Post Box, S4 Doom's", XS[3] + 380, 90, 340); OpenNow(3); }
		if (Seg(69)) {}
		if (At()) { AllOpen(); View(mo, "S1 taken: the Doom door in its alcove (DOOR3, DOORRED)", 288, 40, 270); }
		if (Seg(69)) {}
		if (At()) { Door(1, 0); View(mo, "S1 untaken: the same wall, plain", 288, 40, 270); }
		if (Seg(69)) {}
		if (At()) { AllOpen(); View(mo, "S4 taken: the pit of nukage", XS[4] + 496, 100, 200, 12); }
		if (Seg(69)) {}
		if (At()) { Door(4, 0); View(mo, "S4 untaken: no pit", XS[4] + 496, 100, 200, 12); }
		if (Seg(69)) {}
		if (At())
		{
			AllOpen();
			if (!red.frame) { h.Hang(red, F(123)); h.carried = null; }
			View(mo, "the sealed room NOW, taken through old RED in 103 (RED hung THEN in 123)", 700, -200, 290);
		}
		if (Seg(69)) {}
		if (At()) { if (!clocked.frame) { h.Hang(clocked, F(101)); h.carried = null; } View(mo, "S1 NOW through the clocked door in 101: THEN, F1's target", 288, -40, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "the source room: always Doom's", 2700, -200, 30);
		if (Seg(69)) {}
		if (At()) Console.Printf("AJARTEST leakViews=1");
	}

	// === MODE=9: a door shut THEN keeps Doom out NOW (2026-12-02; PLAN.md "MAP25: a door shut THEN keeps Doom out NOW")
	// Every tenant held still. F3 (S3 | S4) is open THEN at the start. S4's demon is posed in F3's leaf, and the
	// stranger (the source room's zombieman with no tid: no region's tenant) beside it; S4's sergeant in S3; S5's imp
	// in F2's leaf (S2 | S3, open THEN); S5's other imp in S4. F3 shut THEN: S1, S2, S3 and R3 untaken. Then the
	// demon in the leaf again with its own spot stood on by S4's imp; the player in the leaf with the demon; a monster
	// with no home (spawned here) in the leaf.
	int iDem, iImp, iSgt, iS5, iS5b, downAt;
	Actor stranger, homeless;
	void Put(Actor a, double x, double y)
	{
		if (!a) return;
		a.SetOrigin((x, y, FloorAt((x, y))), false);
		a.vel = (0, 0, 0);
		a.ClearInterpolation();
	}
	bool Idle(int i) { Actor a = lk.tenants[i]; return a && a.health > 0 && !a.target && a.InStateSequence(a.CurState, a.SpawnState); }
	bool InLeaf(Actor a, int k) { return a && abs(a.pos.x - (XS[k] + 520)) < a.radius + 8 && abs(a.pos.y) < a.radius + 64; }
	bool StrangerHome()
	{
		Actor a = stranger;
		return a && a.health > 0 && !a.bInvisible && !a.bDormant && abs(a.pos.x - a.SpawnPoint.x) < 1 && abs(a.pos.y - a.SpawnPoint.y) < 1;
	}
	string WhoA(Actor a)
	{
		if (!a) return "none";
		return String.Format("%s at (%.0f,%.0f) region %d dormant %d invisible %d health %d (start %.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y,
			RegionAt(a), a.bDormant, a.bInvisible, a.health, a.SpawnPoint.x, a.SpawnPoint.y);
	}
	string LeafSay(int k) { return String.Format("leaf F%d %.1f special %d; ", k, LeafZ(k), LeafSpecial(k)); }
	void KeptOut(Actor mo)
	{
		if (At())
		{
			StillBut(-1, true);
			iDem = T(1640, -96); iImp = T(2040, -96); iSgt = T(1640, 96); iS5 = T(2200, 64); iS5b = T(2200, -64);
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.tid != AjarLeakHandler.DOOMS) stranger = a;
			Check("koStart", Cause(13).setting == 1 && LeafZ(3) >= 155.9 && Taken(3) && Taken(4) && iDem >= 0 && iImp >= 0 && iSgt >= 0 && iS5 >= 0
				&& iS5b >= 0 && stranger && RegionAt(stranger) == 9, LeafSay(3) .. Taking() .. "; stranger " .. WhoA(stranger));
			Put(lk.tenants[iDem], XS[3] + 520, -24);   // S4's demon in F3's leaf
			Put(stranger, XS[3] + 520, 40);           // ... and the stranger
			Put(lk.tenants[iSgt], 1300, 64);          // S4's sergeant in S3
			Put(lk.tenants[iS5], XS[2] + 520, 0);     // S5's imp in F2's leaf
			Put(lk.tenants[iS5b], 1800, -100);        // S5's other imp in S4
			Door(3, 0);
			downAt = -1;
		}
		if (At())
		{
			Check("koFlip", !Taken(1) && !Taken(2) && !Taken(3) && !Taken(6) && Taken(4) && Taken(5), Taking());
			Check("koInUntakenRegionSentHome", Home(iSgt) && Idle(iSgt), Who(iSgt));
			Check("koInBothUntakenLeafSentHome", Home(iS5) && Idle(iS5), Who(iS5));
			Actor b = lk.tenants[iS5b];
			Check("koTakenRegionNotMoved", b && !lk.isAway[iS5b] && b.health > 0 && abs(b.pos.x - 1800) < 1 && abs(b.pos.y + 100) < 1 && RegionAt(b) == 4, Who(iS5b));
		}
		if (Seg(80))
		{
			if (downAt < 0 && LeafZ(3) == 0) downAt = tt;
			if (tt == 79)
			{
				Check("koLeafDown", LeafZ(3) == 0 && LeafSpecial(3) == 12 && downAt >= 0 && downAt <= 66, LeafSay(3) .. String.Format("down after %d tics", downAt));
				Check("koTenantInLeafSentHome", Home(iDem) && Idle(iDem), Who(iDem));
				Check("koStrangerSentHome", StrangerHome(), WhoA(stranger));
				Door(3, 1);
			}
		}
		// its own spot stood on: it waits in limbo, and comes back once the spot is free
		if (End(80))
		{
			Check("koOpenAgain", LeafZ(3) >= 155.9 && Taken(3), LeafSay(3) .. Taking());
			Put(lk.tenants[iImp], 1640, -96);         // S4's imp on the demon's own spot
			Put(lk.tenants[iDem], XS[3] + 520, 0);
			Door(3, 0);
		}
		if (End(80)) Check("koSpotTakenWaits", LeafZ(3) == 0 && InLimbo(iDem) && lk.Waiting(iDem) && lk.tenants[iDem].health > 0, LeafSay(3) .. Who(iDem));
		if (End(20)) { Check("koStillWaits", InLimbo(iDem), Who(iDem)); SendHome(iImp); }
		if (End(2)) Check("koBackOnceSpotFree", Home(iDem) && Idle(iDem), Who(iDem));
		// the player in the leaf (and the demon): it waits for him, the demon goes home
		if (At()) Door(3, 1);
		if (End(80)) { Pose(mo, XS[3] + 520, 0, 0); Put(lk.tenants[iDem], XS[3] + 520, -50); Door(3, 0); }
		if (End(100)) { Check("koWaitsForPlayer", LeafZ(3) >= 155.9 && Home(iDem), LeafSay(3) .. Who(iDem) .. "; player " .. Where(mo)); Pose(mo, 1400, 0, 0); }
		if (End(70)) Check("koShutOncePlayerClear", LeafZ(3) == 0 && LeafSpecial(3) == 12, LeafSay(3));
		// a monster with no home (come later, not a tenant): the leaf waits for it, as before
		if (At()) Door(3, 1);
		if (End(80)) { homeless = Actor.Spawn("DoomImp", (XS[3] + 520, 0, 0)); homeless.Deactivate(null); Door(3, 0); }
		if (End(100))
		{
			Check("koNoHomeLeafWaits", LeafZ(3) >= 155.9 && homeless && homeless.health > 0 && InLeaf(homeless, 3), LeafSay(3) .. WhoA(homeless));
			if (homeless) homeless.Destroy();
		}
		if (End(70)) Check("koShutOnceItIsGone", LeafZ(3) == 0 && LeafSpecial(3) == 12, LeafSay(3));
	}

	// === MODE=8: the measure: the longest chain flipped at once =================================================
	int flipN;
	double baseGap;
	void Measure(Actor mo)
	{
		if (At())
		{
			AllOpen();
			h.Hang(red, F(123));
			h.carried = null;
			Pose(mo, 32, 0, 0);                    // the whole length in view
		}
		if (End(100)) { Settle(); Check("longestChainTaken", lk.taken == (ALL | Bit(8)), Taking()); }
		for (int n = 0; n < 8; n++)
		{
			if (End(35)) { baseGap = gapMax; gapMax = 0; Door(5, n % 2 ? 1 : 0); }
			if (At()) Info(String.Format("measure %d: flip at t=%d, %d sectors, %d sides, %d tenants, %d items in %.3f ms; taken %x",
				n, lk.flipTic, lk.flipSectors, lk.flipSides, lk.flipTenants, lk.flipItems, lk.flipMs, lk.taken));
			if (End(35)) { Info(String.Format("measure %d: the longest gap between tics: %.1f ms in the 35 before, %.1f ms in the 35 after", n, baseGap, gapMax)); gapMax = 0; }
		}
		if (At())
		{
			Check("flippedEightRegions", lk.flips >= 8 && lk.flipSectors > 0, String.Format("%d flips", lk.flips));
			Info(String.Format("measure: the leak's own time on a tic with no change: %.4f ms on average, %.3f ms at most, in %d tics",
				lk.tickMs / max(lk.ticks, 1), lk.tickMax, lk.ticks));
		}
	}

	// === MODE=10: the red skull by time (then.zs KeysByTime, KeyWanted; PLAN.md, "Keys on the automap by time") ======
	// The skull in R3 is one of the leak's items. NOW it has its flag while R3 is taken; with the player THEN it has
	// none whatever the leak does (seen while R3 is taken, not seen while not), not even for the tic of a flip; back NOW
	// it has the flag only if R3 is taken then.
	Actor skull;
	bool offAllThen;
	string SkullState() { return skull ? String.Format("skull special %d invisible %d; R3 taken %d; shown %d, held off %d", skull.bSpecial, skull.bInvisible, Taken(6), th.mapShown, th.keysOff.Size()) : "no skull"; }
	void KeysByTime(Actor mo)
	{
		if (At()) { skull = Item(1248, 300); Check("skullThereNow", !InThen(mo) && There(skull) && Taken(6), SkullState()); Pose(mo, 64, OFF, 0); offAllThen = true; }
		if (Seg(40))
		{
			if (tt > 0 && skull && skull.bSpecial) offAllThen = false;
			if (tt == 2) { Check("skullOffThen", InThen(mo) && skull && !skull.bSpecial && !skull.bInvisible, SkullState()); Door(6, 0); }
			if (tt == 12) { Check("leakHidesSkullThen", skull && !skull.bSpecial && skull.bInvisible && !Taken(6), SkullState()); Door(6, 1); }
			if (tt == 22) { Check("leakShowsSkullThenStillOff", skull && !skull.bSpecial && !skull.bInvisible && Taken(6), SkullState()); Door(6, 0); }
			if (tt == 32) Pose(mo, 64, 0, 0);
			if (tt == 39)
			{
				Check("skullNeverOnThen", offAllThen, SkullState());
				Check("untakenSkullStaysOffNow", !InThen(mo) && Gone(skull) && th.mapShown == AjarThen.T_NOW, SkullState());
				Door(6, 1);
			}
		}
		if (End(10)) Check("skullBackNow", !InThen(mo) && There(skull), SkullState());
	}
}
