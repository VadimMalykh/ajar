// The slow hall lab's checks (map SLOW, tools/map_slow.py; slow.zs the zone; PLAN.md, "The slow hall lab").
// MAP=SLOW MODE=n tools/smoke.sh. The hall x 0..1280, y 0..512 (the zone, factor 4); the pillar x 544..608, y 288..352;
// the cages: the Cyberdemon's x -160..0, y 128..384 (it stands at (-80, 256)), the Revenant's x 320..448, y 512..608
// ((384, 560)), the Mancubus's x 768..960, y -128..0 ((864, -64)); RED's frame in the east wall (y 224..288, 102), its
// far side in the corridor's north wall (x 1440..1504, 201); doorways x 64..192 and 1088..1216 north and south; the
// corridor x -320..1536, y -288..768, 128 wide; the Revenant's mark on the south wall at x 448..512.
//   1 views (tools/smoke_SLOW_1.cfg shoots at 70 n) (point 9)
//   2 the zone: a rocket, a mancubus's shot and a revenant's missile flown with the zone off and on, step by step; a
//     monster held between its tics, solid, shootable; a rocket hurts it; the player and Ajar's things run (points 1, 2)
//   3 the border: a rocket from the corridor through the hall and out; one fired inside; the caged Cyberdemon turns,
//     aims and fires at a quarter (point 3)
//   4 hits: standing in a rocket's path; crossing it at a run, zone on and off (point 4)
//   5 walked across a Mancubus's volley, ten runs (point 5)
//   6 the Revenant's missile led round the pillar to the mark, ten runs (point 6)
//   7 outrun: the Cyberdemon's rocket down the hall, the player round the corridor (point 7)
//   8 RED hung in the rocket's path: out of the far side at full speed (point 8)
//   9 a save and a load in the middle of it (tools/smoke_SLOW_9.cfg) (point 10)

class SlowTestLook : Thinker
{
	SlowTest t;
	override void Tick() { if (t) t.Look(); }
}

class SlowTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const TID_CYBER = 431;
	const TID_REV = 432;
	const TID_FAT = 433;
	const REDF = 102;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarSlowZone zone;
	AjarDoor red;
	Actor cyber, rev, fat, probe;
	SlowTestLook lookThinker;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "SLOW"; }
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
	void Done() { Console.Printf("AJARTEST slowDone=1 checks=%d failed=%d", checks, fails); }

	// --- the place and the cast --------------------------------------------------------------------------------------
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	int Dest(int id) { Line l = L(id); return l && l.getPortalDestination() ? l.getPortalDestination().GetID(0) : 0; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Where(Actor a) { return a ? String.Format("%s (%.2f,%.2f,%.2f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z) : "gone"; }
	bool InZone(Actor a) { int i = level.PointInSector(a.pos.xy).Index(); return i < zone.secFactor.Size() && zone.secFactor[i] > 0; }
	static bool InStat(Thinker t, int stat)
	{
		let it = ThinkerIterator.Create("Thinker", stat);
		Thinker o;
		while (o = it.Next()) if (o == t) return true;
		return false;
	}
	static bool IsAjars(Actor a) { string n = a.GetClassName(); return n.Left(4) ~== "Ajar"; }
	int OwnOf(Actor a) { int i = zone.Find(a); return i >= 0 ? zone.own[i] : -1; }

	// a monster of the cast where the map puts it, alive (in mode 1 Ajar's tests take the map's monsters away)
	Actor CastAt(int tid, class<Actor> kind, double x, double y, double ang)
	{
		let it = level.CreateActorIterator(tid);
		Actor a = it.Next();
		if (a && a.health > 0) return a;
		if (a) a.Destroy();
		a = Actor.Spawn(kind, (x, y, 0));
		if (a) { a.angle = ang; a.ChangeTid(tid); }
		return a;
	}
	void FindCast()
	{
		cyber = CastAt(TID_CYBER, "Cyberdemon", -80, 256, 0);
		rev = CastAt(TID_REV, "Revenant", 384, 560, 270);
		fat = CastAt(TID_FAT, "Fatso", 864, -64, 90);
	}
	void Keep(bool c, bool r, bool f)
	{
		if (!c && cyber) { cyber.Destroy(); cyber = null; }
		if (!r && rev) { rev.Destroy(); rev = null; }
		if (!f && fat) { fat.Destroy(); fat = null; }
	}
	void Attack(Actor m, Actor victim) { if (!m) return; m.target = victim; m.SetState(m.MissileState); }
	void Calm(Actor m) { if (!m) return; m.target = null; m.SetState(m.SpawnState); }
	// every missile and burst of Doom's gone
	void ClearShots()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor", Thinker.MAX_STATNUM + 1);
		Actor a;
		while (a = Actor(it.Next())) if (a.bMissile || a is "Rocket" || a is "FatShot" || a is "RevenantTracer" || a is "DoomImpBall") gone.Push(a);
		it = ThinkerIterator.Create("Actor", AjarSlowZone.HELD_STAT);
		while (a = Actor(it.Next())) if (a.bMissile || a is "Rocket" || a is "FatShot" || a is "RevenantTracer" || a is "DoomImpBall") gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) if (gone[i]) gone[i].Destroy();
	}

	// --- the player's controls (as quartertest.zs) ----------------------------------------------------------------
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	// a scripted step: put there, as walking does (the blockmap and the sector follow)
	void StepTo(Actor mo, double x, double y) { mo.SetOrigin((x, y, FloorAt((x, y))), true); mo.vel = (0, 0, 0); }
	int fwd;
	uint btn;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		if (fwd) pp.HandleMovement();
	}
	void HangIn(Actor mo, AjarDoor d, int frame)
	{
		AjarDoor was = h.carried;
		if (was != d) { d.carried = true; d.Hide(); }
		h.carried = d;
		h.UseFrame(F(frame), mo);
		if (was != d && was && h.carried != was) h.carried = was;
	}
	AjarDoor TakeDown(Actor mo, int frame)
	{
		h.carried = null;
		h.UseFrame(F(frame), mo);
		return h.carried;
	}
	Actor Shoot(class<Actor> kind, Actor by, double x, double y, double z, double ang, Actor homes = null)
	{
		let s = Actor.Spawn(kind, (x, y, z), ALLOW_REPLACE);
		if (!s) return null;
		s.angle = ang;
		s.Vel3DFromAngle(s.Speed, ang, 0);
		s.target = by;
		s.tracer = homes;
		return s;
	}
	// steering along waypoints at a run (real movement: HandleMovement): true once at the last
	Array<double> wpX, wpY;
	int wp;
	void Route(double x0, double y0, double x1, double y1, double x2 = 1e9, double y2 = 0, double x3 = 1e9, double y3 = 0, double x4 = 1e9, double y4 = 0)
	{
		wpX.Clear(); wpY.Clear(); wp = 0;
		wpX.Push(x0); wpY.Push(y0); wpX.Push(x1); wpY.Push(y1);
		if (x2 < 1e8) { wpX.Push(x2); wpY.Push(y2); }
		if (x3 < 1e8) { wpX.Push(x3); wpY.Push(y3); }
		if (x4 < 1e8) { wpX.Push(x4); wpY.Push(y4); }
	}
	bool Steer(Actor mo, int key)
	{
		while (wp < wpX.Size() && (mo.pos.xy - (wpX[wp], wpY[wp])).Length() < 24) wp++;
		if (wp >= wpX.Size()) { Keys(); return true; }
		mo.angle = VectorAngle(wpX[wp] - mo.pos.x, wpY[wp] - mo.pos.y);
		Keys(key);
		return false;
	}

	// --- what happens, counted ---------------------------------------------------------------------------------------
	int hits, hitDamage;
	string hitBy;
	Actor victim;
	int victimHits;
	string victimBy;
	Array<Actor> spawned;          // missiles spawned, in order
	Array<int> spawnedAt;
	Array<Actor> spawnedBy;
	Array<String> spawnedKind;
	Array<double> spawnedAim;      // how far its heading was off the player, as it was fired
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (e.Thing == mo) { hits++; hitDamage += e.Damage; hitBy = e.Inflictor ? e.Inflictor.GetClassName() : 'none'; }
		if (victim && e.Thing == victim) { victimHits++; victimBy = e.Inflictor ? e.Inflictor.GetClassName() : 'none'; }
	}
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.bMissile) return;
		spawned.Push(e.Thing);
		spawnedAt.Push(level.maptime);
		spawnedBy.Push(e.Thing.target);
		String kn = e.Thing.GetClassName();
		spawnedKind.Push(kn);
		let mo = players[consoleplayer].mo;
		spawnedAim.Push(mo ? Actor.deltaangle(VectorAngle(e.Thing.vel.x, e.Thing.vel.y), VectorAngle(mo.pos.x - e.Thing.pos.x, mo.pos.y - e.Thing.pos.y)) : 999);
	}
	// the n-th missile of `kind` spawned since `from` (its index in spawned), -1: none
	int Nth(class<Actor> kind, int from, int n = 0, Actor by = null)
	{
		String kn = kind.GetClassName();
		for (int i = from; i < spawned.Size(); i++)
			if (spawnedKind[i] == kn && (!by || spawnedBy[i] == by) && n-- == 0) return i;
		return -1;
	}

	// --- a track: where things were, tic by tic (at the start of each tic, before the actors) -------------------------
	Array<Actor> trA;
	Array<int> trK, trT, trOwn;
	Array<double> trX, trY, trZ, trVX, trVY, trVZ, trAng;
	Array<bool> trM;
	void TrackStart() { trA.Clear(); trK.Clear(); trT.Clear(); trOwn.Clear(); trX.Clear(); trY.Clear(); trZ.Clear(); trVX.Clear(); trVY.Clear(); trVZ.Clear(); trAng.Clear(); trM.Clear(); }
	void Track(Actor a, int k)
	{
		if (!a) return;
		trA.Push(a); trK.Push(k); trT.Push(level.maptime); trOwn.Push(OwnOf(a));
		trX.Push(a.pos.x); trY.Push(a.pos.y); trZ.Push(a.pos.z); trVX.Push(a.vel.x); trVY.Push(a.vel.y); trVZ.Push(a.vel.z); trAng.Push(a.angle);
		trM.Push(a.bMissile);
	}
	// thing k's track with its repeats left out: the places after each of its own tics (while it is a missile)
	void Steps(int k, out Array<double> xs, out Array<double> ys, out Array<double> zs, out Array<double> vs, out Array<int> ts)
	{
		xs.Clear(); ys.Clear(); zs.Clear(); vs.Clear(); ts.Clear();
		for (int i = 0; i < trK.Size(); i++)
		{
			if (trK[i] != k || !trM[i]) continue;
			int n = xs.Size();
			if (n && xs[n - 1] == trX[i] && ys[n - 1] == trY[i] && zs[n - 1] == trZ[i]) continue;
			xs.Push(trX[i]); ys.Push(trY[i]); zs.Push(trZ[i]); vs.Push((trVX[i], trVY[i], trVZ[i]).Length()); ts.Push(trT[i]);
		}
	}

	// --- what is drawn: looked at after the pass, where the frames are drawn from ------------------------------------
	Actor looked;
	Array<double> lkX, lkTrue;
	Array<int> lkParked;
	void Look()
	{
		if (!looked || !zone) return;
		Vector3 d = zone.DrawnAt(looked, 0);
		lkX.Push(d.x);
		lkTrue.Push(looked.pos.x);
		lkParked.Push(zone.IsParked(looked) ? 1 : 0);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		zone = AjarSlowZone.Get();
		if (!zone || !zone.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == 1) red = d;
			FindCast();
			mo.player.cheats |= CF_NOTARGET;
			mo.player.health = mo.health = 100000;
			lookThinker = new("SlowTestLook");
			lookThinker.t = self;
			lookThinker.ChangeStatNum(AjarSlowZone.PASS_STAT + 1);
		}
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) ZoneMode(mo);
		else if (mode == 3) Border(mo);
		else if (mode == 4) HitsMode(mo);
		else if (mode == 5) Volley(mo);
		else if (mode == 6) Led(mo);
		else if (mode == 7) Outrun(mo);
		else if (mode == 8) DoorInPath(mo);
		else if (mode == 9) Saved(mo);
		Drive(mo);
	}

	// === MODE=2: the zone (points 1, 2) =============================================================================
	// three shots flown twice from the same places at the same phase of the clock, the zone off and on
	Actor trio0, trio1, trio2;
	bool trioUp;
	int trioAt;
	void Trio(Actor mo)
	{
		trio0 = Shoot("Rocket", null, 200, 96, 32, 0);
		trio1 = Shoot("FatShot", null, 200, 448, 32, 0);
		trio2 = Shoot("RevenantTracer", null, 96, 256, 40, 0, probe);
		trio3 = null;
		trioUp = true;
		trioAt = level.maptime;
	}
	Actor trio3;
	void TrackTrio() { Track(trio0, 0); Track(trio1, 1); Track(trio2, 2); Track(trio3, 3); }
	// the off run's steps, kept
	Array<double> offX0, offY0, offZ0, offV0; Array<int> offT0;
	Array<double> offX1, offY1, offZ1, offV1; Array<int> offT1;
	Array<double> offX2, offY2, offZ2, offV2; Array<int> offT2;
	Array<double> offX3, offY3, offZ3, offV3; Array<int> offT3;
	int offAt;
	// the same steps? (k: which; n compared; the first difference said)
	string sameSaid;
	int Same(Array<double> ax, Array<double> ay, Array<double> az, Array<double> av, Array<double> bx, Array<double> by, Array<double> bz, Array<double> bv)
	{
		int n = min(ax.Size(), bx.Size());
		sameSaid = "";
		for (int i = 0; i < n; i++)
		{
			double d = (ax[i] - bx[i], ay[i] - by[i], az[i] - bz[i]).Length();
			if (d > 0.01 || abs(av[i] - bv[i]) > 0.01)
			{
				sameSaid = String.Format("step %d: off (%.2f,%.2f,%.2f) speed %.2f, on (%.2f,%.2f,%.2f) speed %.2f", i, ax[i], ay[i], az[i], av[i], bx[i], by[i], bz[i], bv[i]);
				return -1;
			}
		}
		return n;
	}
	Actor imp;
	Array<int> impOwn, impTics;
	Array<State> impState;
	Array<double> impX, impY;
	double dxHall, dxCorr;
	int takesOff;
	int impHeldWrong, impMoves, impRecs;
	void ZoneMode(Actor mo)
	{
		if (trioUp && !trio3 && level.maptime == trioAt + 1) trio3 = Shoot("RevenantTracer", null, 96, 100, 40, 45, probe);    // a tic later: its turns on the other tics
		if (trioUp) TrackTrio();
		if (Seg(3)) {}
		if (At())
		{
			Keep(false, false, false);
			probe = Actor.Spawn("AjarProbe", (900, 150, 0));
			zone.SetOff(true);
			takesOff = zone.takes;
			Pose(mo, -256, 704, 0);
		}
		if (Seg(4) && level.maptime % 4 == 0 && !trioUp) { TrackStart(); Trio(mo); offAt = level.maptime; TrackTrio(); }
		if (Seg(70)) {}
		if (At())
		{
			trioUp = false;
			Steps(0, offX0, offY0, offZ0, offV0, offT0);
			Steps(1, offX1, offY1, offZ1, offV1, offT1);
			Steps(2, offX2, offY2, offZ2, offV2, offT2);
			Steps(3, offX3, offY3, offZ3, offV3, offT3);
			Info(String.Format("zone off: the rocket %d steps, the fat shot %d, the tracer %d, the second tracer %d (one each tic: rocket %d..%d)", offX0.Size(), offX1.Size(), offX2.Size(), offX3.Size(), offT0.Size() ? offT0[0] : -1, offT0.Size() ? offT0[offT0.Size() - 1] : -1));
			Check("offNoneSlowed", zone.who.Size() == 0 && zone.takes == takesOff, String.Format("slowed %d, taken meanwhile %d", zone.who.Size(), zone.takes - takesOff));
			ClearShots();
			probe.A_SetHealth(1000);
			zone.SetOff(false);
		}
		if (Seg(4) && level.maptime % 4 == 0 && !trioUp)
		{
			TrackStart();
			Trio(mo);
			Info(String.Format("zone on: fired at %d (off: %d; the same phase of 4: %d)", level.maptime, offAt, (level.maptime - offAt) % 4 == 0));
			TrackTrio();
			looked = trio0;
		}
		if (Seg(300)) {}
		if (At())
		{
			trioUp = false;
			looked = null;
			Array<double> x, y, z, v; Array<int> t;
			Steps(0, x, y, z, v, t);
			int n0 = Same(offX0, offY0, offZ0, offV0, x, y, z, v);
			Check("rocketSameSteps", n0 >= 40, String.Format("%d steps the same (off %d, on %d) %s", n0, offX0.Size(), x.Size(), sameSaid));
			// one in four: the tics between its steps
			int gaps = 0, lo = 99, hi = 0, sum = 0;
			for (int i = 2; i < t.Size(); i++) { int g = t[i] - t[i - 1]; gaps++; sum += g; lo = min(lo, g); hi = max(hi, g); }
			Check("rocketOneTicInFour", gaps > 20 && lo >= 3 && hi <= 5 && abs(sum / double(gaps) - 4) < 0.1, String.Format("%d gaps between its steps, %d..%d tics, %.3f on average", gaps, lo, hi, gaps ? sum / double(gaps) : 0.));
			Steps(1, x, y, z, v, t);
			int n1 = Same(offX1, offY1, offZ1, offV1, x, y, z, v);
			Check("fatShotSameSteps", n1 >= 40, String.Format("%d steps the same (off %d, on %d) %s", n1, offX1.Size(), x.Size(), sameSaid));
			Steps(2, x, y, z, v, t);
			int n2 = Same(offX2, offY2, offZ2, offV2, x, y, z, v);
			Check("tracerSameSteps", n2 >= 40, String.Format("%d steps the same (off %d, on %d) %s", n2, offX2.Size(), x.Size(), sameSaid));
			Steps(3, x, y, z, v, t);
			int n3 = Same(offX3, offY3, offZ3, offV3, x, y, z, v);
			Check("secondTracerSameSteps", n3 >= 40, String.Format("%d steps the same (off %d, on %d) %s", n3, offX3.Size(), x.Size(), sameSaid));
			double turned = 0, turned3 = 0;
			for (int i = 0; i < trK.Size(); i++) if (trK[i] == 2 && trM[i]) turned = max(turned, abs(Actor.deltaangle(0, trAng[i])));
			for (int i = 0; i < trK.Size(); i++) if (trK[i] == 3 && trM[i]) turned3 = max(turned3, abs(Actor.deltaangle(45, trAng[i])));
			Info(String.Format("on their way to the probe at (900,150) the first tracer turned up to %.1f degrees from east, the second (fired a tic later, north-east) %.1f from its first heading (Doom's A_Tracer: by the tic it was fired on)", turned, turned3));
			// the picture: eased (no jumps), at most one step behind
			int nl = lkX.Size(), from = 0, changes = 0;
			for (int i = 1; i < nl; i++) if (lkTrue[i] != lkTrue[i - 1] && ++changes == 2) { from = i; break; }     // (its first step, on the tic it was fired, is drawn as the engine draws it)
			double maxInc = 0, minInc = 99, maxLag = 0;
			int counted = 0;
			for (int i = from + 1; i < min(nl, from + 160); i++)
			{
				double inc = lkX[i] - lkX[i - 1];
				maxInc = max(maxInc, inc); minInc = min(minInc, inc);
				maxLag = max(maxLag, lkTrue[i] - lkX[i]);
				counted++;
			}
			Check("rocketDrawnEased", counted > 100 && maxInc <= 20 / 3. + 0.01 && minInc >= 20 / 5. - 0.01 && maxLag <= 20.01, String.Format("over %d tics the drawn rocket moved %.2f..%.2f a tic (its true steps 0 or 20), at most %.2f behind", counted, minInc, maxInc, maxLag));
			ClearShots();
			// a monster: held between its tics
			imp = Actor.Spawn("DoomImp", (900, 330, 0));
			imp.angle = 270;
		}
		if (At())
		{
			Check("impSlowedAtSpawn", zone.IsParked(imp) && InStat(imp, AjarSlowZone.HELD_STAT) && imp.bSolid && imp.bShootable,
				String.Format("parked %d, held list %d, solid %d, shootable %d", zone.IsParked(imp), InStat(imp, AjarSlowZone.HELD_STAT), imp.bSolid, imp.bShootable));
			imp.target = probe;
			imp.SetState(imp.SeeState);
		}
		if (Seg(160))
		{
			impOwn.Push(OwnOf(imp)); impTics.Push(imp.tics); impState.Push(imp.curState); impX.Push(imp.pos.x); impY.Push(imp.pos.y);
			int n = impOwn.Size();
			if (n > 1)
			{
				impRecs++;
				bool still = impState[n - 1] == impState[n - 2] && impTics[n - 1] == impTics[n - 2] && impX[n - 1] == impX[n - 2] && impY[n - 1] == impY[n - 2];
				if (impOwn[n - 1] == impOwn[n - 2] && !still) impHeldWrong++;
				if (impOwn[n - 1] != impOwn[n - 2]) impMoves++;
			}
		}
		if (At())
		{
			Check("impHeldBetweenItsTics", impHeldWrong == 0 && impMoves >= impRecs / 5 && impMoves <= impRecs / 3, String.Format("%d tics, it thought on %d, changed between its tics %d times; now %s", impRecs, impMoves, impHeldWrong, Where(imp)));
			Calm(imp);
			imp.SetOrigin((900, 330, 0), false);
			Pose(mo, 900, 200, 90);
			Keys(WALKKEY);
		}
		if (End(25))
		{
			Check("slowedMonsterSolid", mo.pos.y < 330 - 36 + 1 && zone.IsSlowed(imp), String.Format("walked north into it: %s; the imp %s", Where(mo), Where(imp)));
			Keys();
			FTranslatedLineTarget t;
			int was = imp.health;
			Pose(mo, 900, 230, 90);
			mo.LineAttack(90, 512, 0, 10, 'Hitscan', "BulletPuff", 0, t);
			Check("slowedMonsterShootable", t.linetarget == imp && imp.health < was, String.Format("hit %s, health %d -> %d; parked now %d", t.linetarget ? t.linetarget.GetClassName() : 'nothing', was, imp.health, zone.IsParked(imp)));
			victim = imp;
			victimHits = 0;
			Pose(mo, 1200, -224, 0);
			Shoot("Rocket", null, 700, 330, 32, 0);
		}
		if (Seg(70)) {}
		if (At())
		{
			Check("slowedRocketHurts", victimHits > 0 && victimBy == 'Rocket', String.Format("the imp hit %d times by %s; %s health %d", victimHits, victimBy, Where(imp), imp ? imp.health : 0));
			victim = null;
			if (imp) imp.Destroy();
			// point 2: the player at full speed in the hall
			Pose(mo, 300, 160, 0);
			Keys(WALKKEY);
		}
		if (End(20)) { dxHall = mo.pos.x - 300; Pose(mo, 300, -224, 0); Keys(WALKKEY); }
		if (End(20))
		{
			dxCorr = mo.pos.x - 300;
			Check("playerNotSlowed", abs(dxHall - dxCorr) < 0.5 && dxHall > 80 && zone.Find(mo) < 0, String.Format("20 tics walking: %.2f in the hall, %.2f in the corridor", dxHall, dxCorr));
			Keys();
			Pose(mo, 1200, 256, 0);
			HangIn(mo, red, REDF);
			h.carried = null;
			bool ajars = true;
			let fi = ThinkerIterator.Create("Actor", Thinker.MAX_STATNUM + 1);
			Actor a;
			int seen = 0;
			while (a = Actor(fi.Next())) if (IsAjars(a) && InZone(a)) { seen++; if (zone.Find(a) >= 0 || InStat(a, AjarSlowZone.HELD_STAT)) ajars = false; }
			Check("ajarsThingsRun", ajars && seen >= 3 && red.frame == F(REDF) && Dest(REDF) == 201, String.Format("%d of Ajar's things in the zone, none slowed: %d; RED in %d, 102 -> %d", seen, ajars, red.frame ? red.frame.args[0] : 0, Dest(REDF)));
			TakeDown(mo, REDF);
			h.carried = null;
			Info(String.Format("the pass: %d tics, %.3f ms in all, %.4f ms a tic; takes %d, lets %d, runs %d", zone.passes, zone.spentMs, zone.passes ? zone.spentMs / zone.passes : 0., zone.takes, zone.lets, zone.runs));
		}
		if (At()) Done();
	}

	// === MODE=3: the border (point 3) ===============================================================================
	Actor r1, r2;
	int cyFrom, cyOffFrom;
	Array<int> cyOwn;
	Array<double> cyAng;
	int cyTurnWrong;
	void Border(Actor mo)
	{
		if (r1 || r2) { Track(r1, 1); Track(r2, 2); }
		if (cyber && cyFrom > 0)
		{
			cyOwn.Push(OwnOf(cyber)); cyAng.Push(cyber.angle);
			int n = cyOwn.Size();
			if (n > 1 && cyOwn[n - 1] == cyOwn[n - 2] && cyAng[n - 1] != cyAng[n - 2]) cyTurnWrong++;
		}
		if (Seg(3)) {}
		if (At())
		{
			Keep(true, false, false);
			Check("cageInTheZone", cyber && zone.IsSlowed(cyber), String.Format("%s; factor %d, kind %d, slowed %d, in the default list %d, held %d; the zone slows %d; %d tics old", Where(cyber), zone.FactorOf(cyber), AjarSlowZone.Kind(cyber), zone.Find(cyber), InStat(cyber, Thinker.STAT_DEFAULT), InStat(cyber, AjarSlowZone.HELD_STAT), zone.who.Size(), cyber.GetAge()));
			Pose(mo, -256, 704, 0);
			TrackStart();
			r1 = Shoot("Rocket", null, 128, -240, 32, 90);     // in the south corridor, north through the hall and out
			Track(r1, 1);
		}
		if (Seg(150)) {}
		if (At())
		{
			// its steps: before the hall, in it, after it
			int before = 0, beforeFull = 0, inside = 0, insideMoves = 0, insideBad = 0, after = 0, afterFull = 0, speedKept = 0, recs = 0;
			for (int i = 1; i < trK.Size(); i++)
			{
				if (trK[i] != 1 || trK[i - 1] != 1 || !trM[i]) continue;
				recs++;
				double dy = trY[i] - trY[i - 1];
				if (abs((trVX[i], trVY[i]).Length() - 20) < 0.001 && abs(trVY[i] - 20) < 0.001) speedKept++;
				double y0 = trY[i - 1];
				if (y0 < 0) { before++; if (abs(dy - 20) < 0.001) beforeFull++; }
				else if (y0 < 512) { inside++; if (abs(dy) > 0.001) { insideMoves++; if (abs(dy - 20) > 0.001) insideBad++; } }
				else { after++; if (abs(dy - 20) < 0.001) afterFull++; }
			}
			Info(String.Format("a rocket from the corridor north: %d tics before the hall (%d of them a full step), %d in it (a step on %d), %d after (%d a full step); its speed 20 on %d of %d", before, beforeFull, inside, insideMoves, after, afterFull, speedKept, recs));
			Check("slowsWhereItEnters", before >= 8 && beforeFull == before && inside > 80 && insideBad == 0 && abs(inside / double(max(insideMoves, 1)) - 4) < 0.3, String.Format("in the hall %d tics, %d steps", inside, insideMoves));
			Check("fullSpeedOnceOut", after >= 5 && afterFull == after && speedKept == recs, String.Format("after the hall %d tics, %d full steps; speed kept %d of %d", after, afterFull, speedKept, recs));
			ClearShots();
			r1 = null;
			TrackStart();
			r2 = Shoot("Rocket", null, 640, 420, 32, 0);         // fired inside
			Track(r2, 2);
		}
		if (Seg(16)) {}
		if (At())
		{
			int moves = 0, firstMove = -1;
			for (int i = 1; i < trK.Size(); i++) if (trK[i] == 2 && trK[i - 1] == 2 && trX[i] != trX[i - 1]) { moves++; if (firstMove < 0) firstMove = trT[i] - trT[0]; }
			Check("slowFromItsFirstTic", moves >= 3 && moves <= 5 && firstMove >= 1, String.Format("in its first 16 tics it stepped %d times, the first %d tics after it was fired", moves, firstMove));
			ClearShots();
			r2 = null;
			// the cage: the Cyberdemon turns, aims and fires at a quarter
			Pose(mo, 1100, 256, 180);
			cyFrom = spawned.Size();
			Attack(cyber, mo);
			cyOwn.Clear(); cyAng.Clear();
		}
		if (Seg(60)) {}
		if (At()) { Pose(mo, 1100, 420, 180); movedAt = level.maptime; }      // between its first and second rocket he moves
		if (Seg(240)) {}
		if (At())
		{
			int a = Nth("Rocket", cyFrom, 0, cyber), b = Nth("Rocket", cyFrom, 1, cyber), c = Nth("Rocket", cyFrom, 2, cyber);
			int g1 = b >= 0 && a >= 0 ? spawnedAt[b] - spawnedAt[a] : -1, g2 = c >= 0 && b >= 0 ? spawnedAt[c] - spawnedAt[b] : -1;
			string sp = "";
			for (int i = 0; i < spawned.Size(); i++) sp = sp .. String.Format("%s at %d by %s; ", spawned[i] ? spawned[i].GetClassName() : 'gone', spawnedAt[i], spawned[i] && spawned[i].target ? spawned[i].target.GetClassName() : 'none');
			int nr = 0;
			let ri = ThinkerIterator.Create("Rocket", AjarSlowZone.HELD_STAT);
			while (ri.Next()) nr++;
			Info(String.Format("spawned: %s; rockets held now %d; the cyber %s state tics %d", sp, nr, Where(cyber), cyber.tics));
			Info(String.Format("slowed: its rockets at %d, %d, %d (from the order at %d)", a >= 0 ? spawnedAt[a] : -1, b >= 0 ? spawnedAt[b] : -1, c >= 0 ? spawnedAt[c] : -1, cyOwn.Size()));
			slowGap = (g1 + g2) / 2.;
			double aimed = b >= 0 ? spawnedAim[b] : 999;
			Check("cageFiresAtAQuarter", g1 > 80 && g2 > 80 && cyTurnWrong == 0, String.Format("between its rockets %d and %d tics (24 at full speed); it turned only on its own tics: %d wrong", g1, g2, cyTurnWrong));
			Check("cageAimsAtHim", abs(aimed) < 3, String.Format("its second rocket, fired at %d, after he moved at %d, headed %.2f degrees off him", b >= 0 ? spawnedAt[b] : -1, movedAt, aimed));
			Calm(cyber);
			ClearShots();
			zone.SetOff(true);
			cyOffFrom = spawned.Size();
			Pose(mo, 1100, 256, 180);
			Attack(cyber, mo);
		}
		if (Seg(80)) {}
		if (At())
		{
			int a = Nth("Rocket", cyOffFrom, 0, cyber), b = Nth("Rocket", cyOffFrom, 1, cyber);
			int g = b >= 0 && a >= 0 ? spawnedAt[b] - spawnedAt[a] : -1;
			string sp = "";
			for (int i = cyOffFrom; i < spawned.Size(); i++) sp = sp .. String.Format("%s at %d by %s; ", spawned[i] ? spawned[i].GetClassName() : 'gone', spawnedAt[i], spawned[i] && spawned[i].target ? spawned[i].target.GetClassName() : 'none');
			Info(String.Format("zone off, spawned: %s; the cyber %s state tics %d target %s", sp, Where(cyber), cyber.tics, cyber.target ? cyber.target.GetClassName() : 'none'));
			Check("aQuarterOfItsPace", g > 0 && abs(slowGap / g - 4) < 0.35, String.Format("zone off: %d tics between its rockets; slowed %.1f: %.2f times", g, slowGap, g > 0 ? slowGap / g : 0.));
			Calm(cyber);
			ClearShots();
			zone.SetOff(false);
		}
		if (At()) Done();
	}
	double slowGap;
	int movedAt;

	// === MODE=4: hits (point 4) =====================================================================================
	int trialN, trialAt, trialHits, crossFrom;
	Actor rk;
	bool crossing;
	double crossX, crossY;
	string table;
	void HitsMode(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			Keep(false, false, false);
			Pose(mo, 900, 256, 180);
			hits = 0;
			rk = Shoot("Rocket", null, 500, 256, 32, 0);
		}
		if (Seg(100)) {}
		if (At())
		{
			Check("standingInItsPathIsHit", hits >= 1 && hitBy == 'Rocket', String.Format("hit %d times (%d) by %s", hits, hitDamage, hitBy));
			ClearShots();
			Pose(mo, -256, 704, 0);
			trialN = 0;
			table = "";
		}
		// 24 trials: the zone on (0..11) and off (12..23); he runs north across its line at 16 a tic, d (0..3) tics after
		// its step, through its own place (o 0) or 20 or 40 ahead of it
		if (Seg(24 * 40)) Trial(mo, tt);
		if (At())
		{
			Info("crossing a rocket's line at a run, hits (zone on | off), by tics after its step d and how far ahead o: " .. table);
			Check("hitOnlyOnItsTic", agree == 12, String.Format("of 12 crossings of a slowed rocket, hit exactly when it stepped while he stood across its line: %d", agree));
			Check("crossedBetweenItsTics", between > 0, String.Format("crossed its line with no step of it meanwhile, not hit: %d of 12; of 12 crossings of one at full speed %d not hit", between, offSafe));
			zone.SetOff(false);
		}
		if (At()) Done();
	}
	int onSafe, offSafe, lastOwn, sinceStep, agree, between, inBandTics, stepsInBand;
	void Trial(Actor mo, int t)
	{
		int k = t / 40, s = t % 40;
		bool on = k < 12;
		int d = (k % 12) % 4, o = ((k % 12) / 4) * 20;
		if (s == 0)
		{
			ClearShots();
			zone.SetOff(!on);
			Pose(mo, -256, 704, 0);
			hits = 0;
			rk = Shoot("Rocket", null, 400, 256, 32, 0);
			lastOwn = -1;
			sinceStep = -1;
			crossing = false;
			inBandTics = stepsInBand = 0;
		}
		if (s == 39)
		{
			bool hit = hits > 0;
			if (on)
			{
				if (!hit) onSafe++;
				bool want = stepsInBand > 0;           // it stepped while he stood across its line
				if (want == hit) agree++;
				if (inBandTics > 0 && !stepsInBand && !hit) between++;
			}
			else if (!hit) offSafe++;
			table = table .. String.Format("%s d%d o%d: across its line %d tics, it stepped meanwhile %d: %s; ", on ? "on" : "off", d, o, inBandTics, on ? stepsInBand : inBandTics, hit ? "HIT" : "-");
			Pose(mo, -256, 704, 0);
			return;
		}
		if (!rk) return;
		int own = OwnOf(rk);
		if (lastOwn >= 0 && own != lastOwn) sinceStep = 0; else if (sinceStep >= 0) sinceStep++;
		lastOwn = own;
		bool go = !crossing && s >= 4 && (on ? sinceStep == d : s == 8 + d);
		if (go) { crossing = true; crossX = rk.pos.x + o; crossY = 256 - 30; StepTo(mo, crossX, crossY); }
		else if (crossing && crossY < 256 + 60) { crossY += 16; StepTo(mo, crossX, crossY); }
		if (crossing && abs(mo.pos.y - 256) < 27)
		{
			inBandTics++;
			int i = zone.Find(rk);
			if (i >= 0 && zone.running[i]) stepsInBand++;      // (put back for this tic: it steps now, he where he is)
		}
	}

	// === MODE=5: walked across a Mancubus's volley, ten runs (point 5) ==============================================
	int runN, runAt, runHits, runFrom, totalHits, cleanRuns, firedAll;
	string runs;
	void Volley(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			Keep(false, false, true);
			probe = Actor.Spawn("AjarProbe", (864, 440, 0));
			runs = "";
		}
		for (int r = 0; r < 10; r++) if (Seg(400)) VolleyRun(mo, r, tt);
		if (At())
		{
			Info("walked across the volley at y 192 from x 600 eastward, starting 16 r tics after the first pair was fired: " .. runs);
			Check("walkedAcrossTenTimes", runN == 10 && firedAll == 60, String.Format("%d runs, %d shots fired, %d hits in all; %d runs without a hit", runN, firedAll, totalHits, cleanRuns));
			slowHits = totalHits; slowClean = cleanRuns;
			runN = totalHits = cleanRuns = firedAll = 0; runs = "";
			zone.SetOff(true);
		}
		for (int r = 0; r < 10; r++) if (Seg(400)) VolleyRun(mo, r, tt, 4);      // the same at full speed, 4 times as fast
		if (At())
		{
			zone.SetOff(false);
			Info("the same, the zone off, starting 4 r tics after the first pair: " .. runs);
			Check("fullSpeedTenTimes", runN == 10 && firedAll == 60, String.Format("the zone off: %d hits in all, %d runs without a hit (slowed: %d hits, %d without)", totalHits, cleanRuns, slowHits, slowClean));
		}
		if (At()) Done();
	}
	int firstPair;
	int slowHits, slowClean;
	void VolleyRun(Actor mo, int r, int t, int every = 16)
	{
		if (t == 0)
		{
			ClearShots();
			fat = CastAt(TID_FAT, "Fatso", 864, -64, 90);
			fat.SetOrigin((864, -64, 0), false);
			fat.A_SetHealth(fat.SpawnHealth());
			probe.A_SetHealth(1000);
			Pose(mo, 600, 192, 0);
			hits = 0;
			runFrom = spawned.Size();
			firstPair = -1;
			Attack(fat, probe);
		}
		if (firstPair < 0 && Nth("FatShot", runFrom) >= 0) firstPair = t;
		if (firstPair >= 0 && t == firstPair + every * r) Keys(WALKKEY);
		if (fwd && mo.pos.x > 1120) Keys();
		if (t == 399)
		{
			Keys();
			runN++;
			totalHits += hits;
			if (!hits) cleanRuns++;
			int fired = 0;
			while (Nth("FatShot", runFrom, fired, fat) >= 0) fired++;
			firedAll += fired;
			runs = runs .. String.Format("run %d: %d shots fired, %d hits (%d); ", r, fired, hits, hitDamage);
			hitDamage = 0;
			Calm(fat);
		}
	}

	// === MODE=6: the Revenant's missile led round the pillar to the mark, ten runs (point 6) =========================
	Actor tr;
	int ledN, ledNear, ledPillar, ledLost, ledHit;
	string ledSaid;
	double leadX, leadY;
	int leadLeg, aside;
	void Led(Actor mo)
	{
		if (Seg(3)) {}
		if (At()) { Keep(false, true, false); ledSaid = ""; }
		for (int r = 0; r < 10; r++) if (Seg(RUN_TICS)) LedRun(mo, r, tt);
		if (At())
		{
			Info("the Revenant's missile led round the pillar to the mark (x 480 on the south wall): " .. ledSaid);
			Check("ledToTheMark", ledN == 10 && ledNear >= 8, String.Format("%d runs: burst within 48 of the mark in %d, on the pillar %d, lost %d; he was hit in %d; %d missiles that did not home fired again", ledN, ledNear, ledPillar, ledLost, ledHit, ledStraight));
		}
		if (At()) Done();
	}
	// the walk: waypoints, at LEAD a tic; then he waits at the mark until it is NEAR, and steps aside east at a run
	const RUN_TICS = 600;
	const LEAD = 3.;
	const NEAR = 64;
	static const double LX[] = { 440, 700, 720, 480, 480 };
	static const double LY[] = { 380, 430, 190, 130, 40 };
	Vector2 burst;
	bool burstSeen;
	string pathSaid;
	int ledFrom;
	bool fired;
	int firedAt;
	string fireSaid;
	int straightNow, ledStraight;
	double firstAng;
	double maxTurn;
	void LedRun(Actor mo, int r, int t)
	{
		if (t == 0)
		{
			ClearShots();
			rev = CastAt(TID_REV, "Revenant", 384, 560, 270);
			rev.SetOrigin((384, 560, 0), false);
			Pose(mo, LX[0], LY[0], 90);
			leadX = LX[0]; leadY = LY[0]; leadLeg = 1; aside = 0;
			burstSeen = false;
			maxTurn = 0;
			tr = null;
			fired = false;
			hits = 0;
			straightNow = 0;
			ledFrom = spawned.Size();
		}
		// fired (again: Doom's revenant missile homes or not by chance, its first state shortened by 0..3 random tics at
		// its spawn, so that its A_Tracer falls on the tics of the clock it turns on, or never; he waits for one that homes)
		if (!fired)
		{
			fired = true;
			firedAt = level.maptime;
			fireSaid = String.Format("fired at %d, the revenant slowed %d parked %d", firedAt, zone.IsSlowed(rev), zone.IsParked(rev));
			rev.target = mo;
			rev.A_SkelMissile();
			Calm(rev);
			rev.target = null;
		}
		if (!fired || level.maptime == firedAt) return;
		if (!tr && !burstSeen)
		{
			int i = Nth("RevenantTracer", ledFrom);      // (its WorldThingSpawned comes with its first tic)
			if (i >= 0) tr = spawned[i];
			if (tr) firstAng = tr.angle;
			if (tr) fireSaid = fireSaid .. String.Format(", the missile's own tics %d at %d", OwnOf(tr), level.maptime);
			if (!tr) { burstSeen = true; burst = (9999, 9999); }
		}
		if (tr && tr.bMissile && level.maptime - firedAt == 24 && maxTurn < 1)
		{
			ledStraight++;
			straightNow++;
			tr.Destroy();
			tr = null;
			fired = false;
			ledFrom = spawned.Size();
			Pose(mo, LX[0], LY[0], 90);
			leadX = LX[0]; leadY = LY[0]; leadLeg = 1;
			return;
		}
		if (tr && tr.bMissile && t % 20 == 0) pathSaid = pathSaid .. String.Format(" %d:(%.0f,%.0f)/(%.0f,%.0f)", t, tr.pos.x, tr.pos.y, mo.pos.x, mo.pos.y);
		if (tr && tr.bMissile)
		{
			maxTurn = max(maxTurn, abs(Actor.deltaangle(firstAng, tr.angle)));     // (turned from its first heading)
			if (leadLeg < 5)
			{
				Vector2 to = (LX[leadLeg], LY[leadLeg]);
				Vector2 d = to - (leadX, leadY);
				double pace = LEAD - 0.4 + 0.1 * r;                     // (each run at its own pace: 2.6 .. 3.5 a tic)
				if (d.Length() <= pace) { leadX = to.x; leadY = to.y; leadLeg++; }
				else { Vector2 u = d.Unit() * pace; leadX += u.x; leadY += u.y; }
				StepTo(mo, leadX, leadY);
				mo.angle = VectorAngle(tr.pos.x - mo.pos.x, tr.pos.y - mo.pos.y);
			}
			else if (!aside && tr.Distance2D(mo) < NEAR) aside = 1;
			if (aside && aside <= 6) { StepTo(mo, mo.pos.x + 16, mo.pos.y); aside++; }     // (east, under it: stepped west, along its line from the north-east, he was hit in 4 runs of 4)
		}
		else if (tr && !burstSeen) { burstSeen = true; burst = tr.pos.xy; }
		else if (!tr && !burstSeen) { burstSeen = true; burst = (9999, 9999); }
		if (t == RUN_TICS - 1)
		{
			ledN++;
			string what;
			double off = (burst - (480, 11)).Length();
			if (!burstSeen) { ledLost++; what = String.Format("still flying at %s", tr ? Where(tr) : "?"); }
			else if (burst.x >= 528 && burst.x <= 624 && burst.y >= 276 && burst.y <= 364) { ledPillar++; what = "on the pillar"; }
			else if (off <= 48) ledNear++;
			if (r < 1) Info(String.Format("run %d, the missile / him every 20 tics:%s", r, pathSaid));
			pathSaid = "";
			if (hits) ledHit++;
			Info(String.Format("led run %d: turned up to %.0f; %d straight ones before it; %s", r, maxTurn, straightNow, fireSaid));
			ledSaid = ledSaid .. String.Format("run %d: burst at (%.0f,%.0f), %.0f from the mark%s%s, it turned up to %.0f, he was hit %d times (%s); ", r, burst.x, burst.y, off, what != "" ? ", " : "", what, maxTurn, hits, fireSaid);
			ClearShots();
			tr = null;
		}
	}

	// === MODE=7: outrun (point 7) ===================================================================================
	int fireAt, landAt, arriveAt, from7;
	Actor rocket7;
	Vector3 fired7;
	void Outrun(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			Keep(true, false, false);
			Pose(mo, 1200, 256, 180);
			from7 = spawned.Size();
			Attack(cyber, mo);
			fireAt = landAt = arriveAt = -1;
		}
		if (Seg(500))
		{
			if (fireAt < 0)
			{
				int i = Nth("Rocket", from7, 0, cyber);
				if (i >= 0) { rocket7 = spawned[i]; fireAt = level.maptime; fired7 = rocket7.pos; Calm(cyber); Route(1152, 100, 1152, -224, -256, -224, -256, 256); Info(String.Format("the rocket fired at %d from %s", fireAt, Where(rocket7))); }
			}
			else
			{
				if (arriveAt < 0 && Steer(mo, RUNKEY)) arriveAt = level.maptime;
				if (landAt < 0 && (!rocket7 || !rocket7.bMissile)) { landAt = level.maptime; Info(String.Format("the rocket landed at %d at %s, %.0f from where it was fired", landAt, Where(rocket7), rocket7 ? (rocket7.pos.xy - fired7.xy).Length() : 0.)); }
			}
		}
		if (At())
		{
			Keys();
			Check("rocketTakesItsTime", fireAt > 0 && landAt > fireAt && landAt - fireAt > 200, String.Format("down the hall in %d tics (%.1f s)", landAt - fireAt, (landAt - fireAt) / 35.));
			Check("roundTheCorridorFirst", arriveAt > 0 && arriveAt < landAt && hits == 0, String.Format("he was at the west end (-256,256) at %d, %d tics after it was fired and %d before it landed; %s; hits %d", arriveAt, arriveAt - fireAt, landAt - arriveAt, Where(mo), hits));
		}
		if (At()) Done();
	}

	// === MODE=8: RED hung in the rocket's path (point 8) ============================================================
	int from8, hung8, crossed8, track8, slowSteps8, slowTics8, fullAfter8, afterTics8;
	Actor rocket8;
	Vector3 last8;
	void DoorInPath(Actor mo)
	{
		if (Seg(3)) {}
		if (At())
		{
			Keep(true, false, false);
			Pose(mo, 1200, 256, 180);
			from8 = spawned.Size();
			Attack(cyber, mo);
			hung8 = crossed8 = -1;
		}
		if (Seg(500))
		{
			if (!rocket8)
			{
				int i = Nth("Rocket", from8, 0, cyber);
				if (i >= 0) { rocket8 = spawned[i]; Calm(cyber); last8 = rocket8.pos; track8 = level.maptime; }
			}
			else if (rocket8.bMissile)
			{
				Vector3 p = rocket8.pos;
				double step = (p - last8).Length();
				if (crossed8 < 0 && step > 64) { crossed8 = level.maptime; Info(String.Format("through the frame at %d: from (%.1f,%.1f) to %s, its velocity (%.2f,%.2f)", crossed8, last8.x, last8.y, Where(rocket8), rocket8.vel.x, rocket8.vel.y)); }
				else if (crossed8 < 0) { slowTics8++; if (step > 0.001) slowSteps8++; }
				else { afterTics8++; if (abs(step - 20) < 0.01 && rocket8.vel.y < -19.99) fullAfter8++; if (zone.IsSlowed(rocket8)) fullAfter8 = -999; }
				last8 = p;
				if (hung8 < 0 && level.maptime - track8 >= 40)
				{
					hung8 = level.maptime;
					HangIn(mo, red, REDF);
					h.carried = null;
					Pose(mo, 1200, 420, 180);
					Info(String.Format("RED hung at %d, the rocket at %s: %s", hung8, Where(rocket8), h.said));
				}
			}
		}
		if (At())
		{
			Check("redHungWhileOnItsWay", hung8 > 0 && red.frame == F(REDF) && Dest(REDF) == 201, String.Format("RED in %d, 102 -> %d", red.frame ? red.frame.args[0] : 0, Dest(REDF)));
			Check("slowOnItsWayIn", slowTics8 > 100 && slowSteps8 * 3 < slowTics8, String.Format("in the hall %d tics, a step on %d", slowTics8, slowSteps8));
			Check("outOfTheFarSideAtFullSpeed", crossed8 > 0 && afterTics8 >= 10 && fullAfter8 == afterTics8, String.Format("after the frame %d tics, %d of them a full step south; %s", afterTics8, fullAfter8, Where(rocket8)));
			TakeDown(mo, REDF);
			h.carried = null;
		}
		if (At()) Done();
	}

	// === MODE=9: a save and a load in the middle of it (tools/smoke_SLOW_9.cfg: saves at about SAVE, loads 20 later) ==
	const SAVE = 200;
	transient bool live9;
	bool afterLoad9;
	int loaded9At, own9, steps9, wrong9, passes9;
	Actor rocket9;
	Vector3 at9;
	void Saved(Actor mo)
	{
		bool loaded = !live9 && tic > 1;
		live9 = true;
		if (tic == 3) { Keep(true, false, false); Pose(mo, -256, 704, 0); }
		if (tic == 100) rocket9 = Shoot("Rocket", null, 300, 256, 32, 0);
		if (tic == SAVE - 10) Info(String.Format("to be saved: %s, slowed %d, parked %d, its own tic %d", Where(rocket9), zone.who.Size(), zone.IsParked(rocket9), OwnOf(rocket9)));
		if (tic == SAVE + 10 && !afterLoad9)
		{
			if (rocket9) rocket9.Destroy();
			zone.SetOff(true);
			Check("changedBeforeTheLoad", !rocket9 && zone.off);
		}
		if (loaded) { afterLoad9 = true; loaded9At = tic; Info(String.Format("loaded at %d", tic)); }
		if (!afterLoad9) return;
		if (tic == loaded9At)
		{
			Check("loadedSlowed", rocket9 && !zone.off && zone.IsSlowed(rocket9) && zone.IsSlowed(cyber) && (zone.IsParked(rocket9) == InStat(rocket9, AjarSlowZone.HELD_STAT)),
				String.Format("%s, zone off %d, slowed %d, parked %d", Where(rocket9), zone.off, zone.who.Size(), rocket9 ? zone.IsParked(rocket9) : 0));
			own9 = OwnOf(rocket9);
			at9 = rocket9 ? rocket9.pos : (0, 0, 0);
			passes9 = zone.passes;
		}
		if (tic > loaded9At && tic <= loaded9At + 40 && rocket9)
		{
			double step = (rocket9.pos - at9).Length();
			if (step > 0.001) { steps9++; if (abs(step - 20) > 0.01) wrong9++; }
			at9 = rocket9.pos;
		}
		if (tic == loaded9At + 41)
		{
			Check("loadedRunsAtAQuarter", steps9 >= 9 && steps9 <= 11 && wrong9 == 0 && zone.passes - passes9 == 41 && OwnOf(rocket9) - own9 == steps9,
				String.Format("in 40 tics after the load it stepped %d times (%d not 20); the pass ran %d times; its own tics %d -> %d", steps9, wrong9, zone.passes - passes9, own9, OwnOf(rocket9)));
			Done();
		}
	}

	// === MODE=1: views (point 9; tools/smoke_SLOW_1.cfg shoots at 70 n) ==========================================
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d at tic %d: %s", ++viewN, tic, what));
	}
	int viewN;
	Actor v1, v2;
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			Keep(true, true, true);
			View(mo, "from the south corridor, north through the south-east doorway: the zone's light and its edge", 1152, -232, 90);
		}
		if (Seg(30)) {}
		if (At())
		{
			Attack(cyber, mo);
			Attack(fat, mo);
			Attack(rev, mo);
			Pose(mo, 1200, 256, 180);
		}
		if (Seg(39)) {}
		if (At()) View(mo, "the hall from its east end, west: the Cyberdemon in its cage firing, its rocket on its way, the ruler", 1200, 256, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "the same a little later: the rocket's crawl", 1200, 256, 180);
		if (Seg(69)) {}
		if (At()) { Calm(cyber); View(mo, "from the north-east, south-west over the hall: the Mancubus's shots in the air, the lane", 1100, 470, 225, 6); }
		if (Seg(69)) {}
		if (At()) View(mo, "from the pillar's east, north-west: the Revenant in its cage, its missile following", 720, 250, 140);
		if (Seg(69)) {}
		if (At()) { Calm(fat); Calm(rev); ClearShots(); View(mo, "the pillar and the Revenant's mark on the south wall, from the north-east", 760, 430, 225, 8); }
		if (Seg(69)) {}
		if (At())
		{
			HangIn(mo, red, REDF);
			h.carried = null;
			v1 = Shoot("Rocket", cyber, 950, 256, 32, 0);
			View(mo, "RED hung in the east wall, a rocket crawling into it, from the north-west", 1000, 420, 330);
		}
		if (Seg(69)) {}
		if (At())
		{
			if (v1) v1.Destroy();
			View(mo, "the east corridor, north: RED's far side, a rocket out of it at full speed", 1472, -250, 90);
		}
		if (Seg(30)) {}
		if (At()) v2 = Shoot("Rocket", cyber, 1472, 700, 32, 270);
		if (Seg(38)) {}
		if (At()) { TakeDown(mo, REDF); h.carried = null; ClearShots(); View(mo, "the Cyberdemon's cage close, from the hall", 160, 256, 180); }
		if (Seg(69)) {}
		if (At()) View(mo, "the Mancubus's cage and the south doorways from inside the hall", 864, 330, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "the corridor's west end, north: health, the cage's back wall", -256, -230, 90);
		if (Seg(69)) {}
		if (At()) Done();
	}
}
