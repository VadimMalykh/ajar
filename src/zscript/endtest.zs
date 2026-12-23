// The end room lab's checks (map END, tools/map_end.py; end.zs the door, spec.zs the latches (AjarBlast made general),
// slow.zs the zone; PLAN.md, "The end room lab (built 2026-12-09)"). MAP=END MODE=n tools/smoke.sh.
// The room (map_end.py): the hall x 0..1280, y 0..512 (the zone); the Cyberdemon caged at (-320, 256) behind a slot
// (x -272..0, y 208..272: it sees a fan of the hall, not the fetch spot nor the passage's mouth); the Revenant
// behind its screen at (640, 704), its lane x 552..728; D in the south wall x 1056..1184; RED's frame in the east wall
// y 64..128 (102), RED leaning at (896, 24); latch A in the east wall y 208..304; the glass y 336..432; the sealed room
// x 1376..1632, y 320..528, RED's far side (201) in its west wall y 448..512, latch C in its east wall; the passage
// north x 1088..1280, y 512..736, east and north x 1280..1472, y 544..928, latch B in its north wall x 1328..1424.
//   1 views (tools/smoke_END_1.cfg shoots at 50 + 70 n) (point 6)
//   2 the blast plate made general: the kinds of shot, the time, the lamp; each latch alone and set again; D shut
//     with two, used while shut, open with three and open for good; RED by the game's own means sends a rocket to C;
//     nobody walks into the sealed room; out through D (points 1, 2)
//   3 latch B: at the passage's mouth the Cyberdemon does not see him; ten rockets fired at him there all the same
//     (made to), none arrives (point 3)
//   4 the solution by script, ten runs (point 4)
//   5 a save and a load in the middle of it (tools/smoke_END_5.cfg) (point 5)
//   6 the Cyberdemon's beat: the gaps between its rockets at him standing in its sight for 60 s
//   7 the Revenant's missile follows: twenty fired at him, every one turns after him

class EndTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const TID_CYBER = 4621;
	const TID_REV = 4622;
	const TAG_A = 4611;
	const TAG_B = 4612;
	const TAG_C = 4613;
	const REDF = 102;
	const SLIDE = 9.67;         // how far the player slides once let go, a unit of speed (Doom's friction 0.90625)
	const TRY_TIME = 0;         // MODE 4: the latches' time for the runs (tics; 0: the map's)

	int tic, cur, tt, checks, fails;
	AjarHandler h;
	AjarSlowZone zone;
	AjarDoor red;
	AjarEndDoor door;
	AjarBlast la, lb, lc;
	AjarBlastLamp lampA, lampB, lampC, dLampA, dLampB, dLampC;
	Actor cyber, rev;
	int ph, phAt;               // the step of a mode's sequence, and the tic it began

	// where the room stands (MAP34 drives MODE 4's run once in its own copy of the room: map34.zs, Map34Test): the hall's
	// south-west corner and floor; `driven` while it does (its missiles and hits are counted as the lab's)
	Vector2 o;
	double oz;
	bool driven, drivenDone, drivenFailed;
	bool fromHall;              // it begins below the drop (MAP34's MODE 10: the game saved there, loaded)
	int redFrame;               // RED's frame's line id (the lab's REDF)
	int RedId() { return redFrame ? redFrame : REDF; }
	Vector2 R(double x, double y) { return (o.x + x, o.y + y); }
	bool Lab() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "END"; }
	bool Testing() { return Lab() || driven; }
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
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done() { Console.Printf("AJARTEST endDone=1 checks=%d failed=%d", checks, fails); }
	void Next() { ph++; phAt = level.maptime; }
	int Since() { return level.maptime - phAt; }

	// --- the place and the cast --------------------------------------------------------------------------------------
	AjarFrame F(int id) { return h.FindFrame(id); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z) : "gone"; }
	AjarBlast Latch(int tag)
	{
		let it = ThinkerIterator.Create("AjarBlast");
		AjarBlast b;
		while (b = AjarBlast(it.Next())) if (b.args[0] == tag) return b;
		return null;
	}
	int T() { return la ? la.user_time : 420; }
	string Lamp(AjarLamp l) { return !l ? "none" : l.frame == AjarLamp.GREEN ? "green" : l.frame == AjarLamp.AMBER ? "amber" : l.frame == AjarLamp.RED ? "red" : "?"; }
	string Lamps() { return String.Format("lamps A %s B %s C %s, over D %s %s %s", Lamp(lampA), Lamp(lampB), Lamp(lampC), Lamp(dLampA), Lamp(dLampB), Lamp(dLampC)); }
	string Status() { return String.Format("A %d B %d C %d (open %.2f %.2f %.2f), D %s (%.2f)", la.blown, lb.blown, lc.blown, la.Opened(), lb.Opened(), lc.Opened(), door.unlatched ? "open" : "shut", door.Opened()); }

	Actor CastAt(int tid, class<Actor> kind, double x, double y, double ang)
	{
		let it = level.CreateActorIterator(tid);
		Actor a = it.Next();
		if (a && a.health > 0) return a;
		if (a) a.Destroy();
		a = Actor.Spawn(kind, (x, y, oz ? level.PointInSector((x, y)).floorplane.ZAtPoint((x, y)) : 0));
		if (a) { a.angle = ang; a.ChangeTid(tid); }
		return a;
	}
	void FindCast()
	{
		cyber = CastAt(TID_CYBER, "AjarEndCyber", o.x - 320, o.y + 256, 0);
		rev = CastAt(TID_REV, "AjarEndRevenant", o.x + 640, o.y + 704, 270);
	}
	void Keep(bool c, bool r)
	{
		if (!c && cyber) { cyber.Destroy(); cyber = null; }
		if (!r && rev) { rev.Destroy(); rev = null; }
	}
	void Attack(Actor m, Actor victim) { if (!m) return; m.target = victim; m.SetState(m.MissileState); }
	void Calm(Actor m) { if (!m) return; m.target = null; m.SetState(m.SpawnState); }
	void Home(Actor m, double x, double y, double ang)
	{
		if (!m) return;
		m.SetOrigin((x, y, 0), false);
		m.angle = ang;
		m.vel = (0, 0, 0);
		m.A_SetHealth(m.SpawnHealth());
		Calm(m);
	}
	static bool IsShot(Actor a) { return a && (a.bMissile || a is "Rocket" || a is "RevenantTracer"); }
	void ClearShots()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (IsShot(a)) gone.Push(a);
		it = ThinkerIterator.Create("Actor", Thinker.STAT_INFO);
		while (a = Actor(it.Next())) if (IsShot(a)) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) if (gone[i]) gone[i].Destroy();
	}
	// the latches holding again, the door shut again (between the tests' runs: not the room's own doing)
	void ResetLatch(AjarBlast b) { if (!b) return; b.blown = false; b.want = false; b.Slam(); }
	void ResetRoom()
	{
		ResetLatch(la); ResetLatch(lb); ResetLatch(lc);
		door.unlatched = false;
		door.want = false;
		for (int i = 0; i < door.secs.Size(); i++)
		{
			Sector s = level.sectors[door.secs[i]];
			double now = s.CenterCeiling();
			if (now > door.bottom[i]) s.MoveCeiling(now - door.bottom[i], door.bottom[i], 0, -1, false);
		}
	}
	// RED leaning where the map has it
	void RedBack()
	{
		if (red.frame) h.Unhang(red.frame);
		if (h.carried == red) h.carried = null;
		red.carried = false;
		red.SetOrigin((896, 24, 0), false);
		red.angle = 90;
		red.Show();
	}

	// --- the player's controls ----------------------------------------------------------------------------------------
	void Pose(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	int fwd;
	void Keys(int f = 0) { fwd = f; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !fwd || mo.health <= 0) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = 0;
		pp.HandleMovement();
	}
	// a real USE: the engine's own CheckUse, looking where the player looks
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// towards `to` with `key` held, let go in time to stop there (it slides SLIDE x its speed): true once there and slow
	bool MoveTo(Actor mo, Vector2 to, int key, double near = 10)
	{
		Vector2 d = to - mo.pos.xy;
		double dist = d.Length(), v = mo.vel.xy.Length();
		if (dist < near && v < 1) { Keys(); return true; }
		if (dist > 1) mo.angle = VectorAngle(d.x, d.y);
		if (dist > v * SLIDE + 6) Keys(key); else Keys();
		return false;
	}
	// along waypoints (passing each within 32, stopping at the last): true once at the last
	Array<double> wpX, wpY;
	int wp;
	void Route(double x0, double y0, double x1 = 1e9, double y1 = 0, double x2 = 1e9, double y2 = 0, double x3 = 1e9, double y3 = 0, double x4 = 1e9, double y4 = 0)
	{
		wpX.Clear(); wpY.Clear(); wp = 0;             // (room coordinates)
		wpX.Push(o.x + x0); wpY.Push(o.y + y0);
		if (x1 < 1e8) { wpX.Push(o.x + x1); wpY.Push(o.y + y1); }
		if (x2 < 1e8) { wpX.Push(o.x + x2); wpY.Push(o.y + y2); }
		if (x3 < 1e8) { wpX.Push(o.x + x3); wpY.Push(o.y + y3); }
		if (x4 < 1e8) { wpX.Push(o.x + x4); wpY.Push(o.y + y4); }
	}
	bool Follow(Actor mo, int key)
	{
		while (wp < wpX.Size() - 1 && (mo.pos.xy - (wpX[wp], wpY[wp])).Length() < 32) wp++;
		if (wp < wpX.Size() - 1)
		{
			mo.angle = VectorAngle(wpX[wp] - mo.pos.x, wpY[wp] - mo.pos.y);
			Keys(key);
			return false;
		}
		return MoveTo(mo, (wpX[wp], wpY[wp]), key);
	}
	Vector2 RouteNext() { return (wpX[min(wp, wpX.Size() - 1)], wpY[min(wp, wpX.Size() - 1)]); }

	// --- what happens, counted -----------------------------------------------------------------------------------------
	int hits, hitDamage;
	string hitBy;
	Array<Actor> spawned;
	Array<int> spawnedAt;
	Array<Actor> spawnedBy;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing()) return;
		if (e.Thing == players[consoleplayer].mo)
		{
			hits++; hitDamage += e.Damage; hitBy = e.Inflictor ? e.Inflictor.GetClassName() : 'none';
			if (e.Inflictor && CVar.GetCVar("ajar_autotest").GetInt() == 4)
			{
				int k = spawned.Find(e.Inflictor);
				Info(String.Format("hit %d by %s at (%.0f,%.0f) vel (%.1f,%.1f), fired %d tics ago from (%.0f,%.0f); him (%.0f,%.0f) vel (%.1f,%.1f) aside %d step %d",
					e.Damage, hitBy, e.Inflictor.pos.x, e.Inflictor.pos.y, e.Inflictor.vel.x, e.Inflictor.vel.y, k < spawned.Size() ? level.maptime - spawnedAt[k] : -1,
					k < spawned.Size() && spawnedBy[k] ? spawnedBy[k].pos.x : 0., k < spawned.Size() && spawnedBy[k] ? spawnedBy[k].pos.y : 0.,
					e.Thing.pos.x, e.Thing.pos.y, e.Thing.vel.x, e.Thing.vel.y, level.maptime < asideUntil, rp));
			}
		}
	}
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.bMissile) return;
		spawned.Push(e.Thing);
		spawnedAt.Push(level.maptime);
		spawnedBy.Push(e.Thing.target);
		if (debugAside && e.Thing is "Rocket") { let mo = players[consoleplayer].mo; Info(String.Format("rocket fired at %d, him (%.0f,%.0f) step %d kiting %d", level.maptime, mo.pos.x, mo.pos.y, rp, kiteUntil > level.maptime)); }
	}
	// the first missile of `kind` fired by `by` since index `from`: its index, -1 none
	int Nth(class<Actor> kind, int from, Actor by = null)
	{
		for (int i = from; i < spawned.Size(); i++)
			if (spawned[i] && spawned[i] is kind && (!by || spawnedBy[i] == by)) return i;
		return -1;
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

	// --- stepping aside: a missile whose line passes within REACH of him and that will be on him soon ----------------
	const REACH = 44;
	Actor ignore;               // the missile he is leading (not stepped from)
	Vector2 asideTo;
	int asideUntil;
	// the soonest missile on a point: its eta in tics (1e9 none), and which way its line runs
	Vector2 threatDir;
	double ThreatAt(Vector2 p, double reach = REACH)
	{
		double best = 1e9;
		threatDir = (1, 0);
		for (int i = spawned.Size() - 1; i >= 0 && i >= spawned.Size() - 60; i--)
		{
			let m = spawned[i];
			if (!m || !m.bMissile || m == ignore) continue;
			Vector2 v = m.vel.xy;
			double sp = v.Length();
			if (sp < 0.1) continue;
			Vector2 u = v / sp, r = p - m.pos.xy;
			double along = r dot u, across = abs(r.x * u.y - r.y * u.x);
			if (along < -24 || across > reach) continue;
			double eta = max(along, 0) / (zone && zone.IsSlowed(m) ? sp / 4 : sp);
			if (eta < best) { best = eta; threatDir = u; }
		}
		return best;
	}
	double Threat(Actor mo) { return ThreatAt(mo.pos.xy); }
	// true while he is stepping aside (it moves him; the caller does nothing else this tic). Every missile that will be
	// on him within `soon` tics is weighed, every tic: he steps to the nearest free place (64 or 112 away, eight ways)
	// that no missile's line crosses within the next while, and stays there until his own place is free again.
	bool Aside(Actor mo, double soon = 45, Vector2 home = (1e9, 0))
	{
		double eta = Threat(mo);
		// where his speed takes him in the next tics: running into a missile's way counts as its coming at him
		if (eta > soon && mo.vel.xy.Length() > 4)
			for (int k = 4; k <= 16; k += 4)
			{
				double e = ThreatAt(mo.pos.xy + mo.vel.xy * k);
				if (e < k + 12) { eta = e; break; }
			}
		if (eta > soon)
		{
			if (level.maptime < asideUntil + 70 && ThreatAt(mo.pos.xy, REACH + 20) < soon + 30) { MoveTo(mo, asideTo, RUNKEY, 6); asideUntil = max(asideUntil, level.maptime); return true; }
			return false;
		}
		bool keep = level.maptime < asideUntil && ThreatAt(asideTo, REACH + 8) > soon + 30;
		if (!keep)
		{
			double bestD = 1e9;
			bool found = false;
			Vector2 pick = mo.pos.xy;
			for (int r = 64; r <= 112; r += 48)
				for (int a = 0; a < 360; a += 45)
				{
					Vector2 c = mo.pos.xy + r * (cos(a), sin(a));
					if (ThreatAt(c, REACH + 8) < soon + 40) continue;
					if (!mo.CheckPosition(c) || !mo.CheckPosition((mo.pos.xy + c) / 2)) continue;
					double d = home.x < 1e8 ? (c - home).Length() : r;
					if (d < bestD) { bestD = d; pick = c; found = true; }
				}
			if (!found)        // nowhere free: across the soonest line, whichever side is open
			{
				Vector2 u = threatDir, n = (-u.y, u.x);
				Vector2 a = mo.pos.xy + n * 80, b = mo.pos.xy - n * 80;
				pick = mo.CheckPosition(a) ? a : b;
			}
			asideTo = pick;
			asides++;
			if (debugAside) Info(String.Format("aside at %d: him (%.0f,%.0f) vel (%.1f,%.1f), the missile %.0f tics off along (%.2f,%.2f); to (%.0f,%.0f)%s", level.maptime, mo.pos.x, mo.pos.y, mo.vel.x, mo.vel.y, eta, threatDir.x, threatDir.y, pick.x, pick.y, found ? "" : " (nowhere free)"));
		}
		asideUntil = level.maptime + 24;
		MoveTo(mo, asideTo, RUNKEY, 6);
		return true;
	}
	int asides;
	bool debugAside;

	override void WorldTick()
	{
		if (!Lab()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		zone = AjarSlowZone.Get();
		if (!zone || !zone.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1) Setup();
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) Plates(mo);
		else if (mode == 3) Straight(mo);
		else if (mode == 4) { debugAside = true; if (tic % 35 == 0 && cyber && cyber.target != mo) Info(String.Format("the Cyberdemon's target: %s", cyber.target ? cyber.target.GetClassName() : 'none')); if (tr && tr.bMissile) trLast = String.Format("last seen flying at (%.0f,%.0f) angle %.0f", tr.pos.x, tr.pos.y, tr.angle); Solution(mo); }
		else if (mode == 5) Saved(mo);
		else if (mode == 6) Steady(mo);
		else if (mode == 7) Follows(mo);
		Drive(mo);
	}

	// MAP34 (map34.zs, Map34Test): one run of MODE 4's solution, from the start room to D open, a tic of it (o, oz set
	// first); drivenDone once D is open, drivenFailed if the run failed (killed, out of time, ...)
	void DriveRun(Actor mo)
	{
		driven = true;
		zone = AjarSlowZone.Get();
		if (!zone || !zone.ready) return;
		tic++;
		if (tic == 1) Setup();
		debugAside = true;
		if (tr && tr.bMissile) trLast = String.Format("last seen flying at (%.0f,%.0f) angle %.0f", tr.pos.x, tr.pos.y, tr.angle);
		Solution(mo);
		Drive(mo);
	}

	void Setup()
	{
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))      // (the nearest to where RED leans: MAP34 has other rooms' doors)
				if (d.args[1] == 1 && (!red || (d.pos.xy - R(896, 24)).Length() < (red.pos.xy - R(896, 24)).Length())) red = d;
			let ei = ThinkerIterator.Create("AjarEndDoor");
			door = AjarEndDoor(ei.Next());
			la = Latch(TAG_A); lb = Latch(TAG_B); lc = Latch(TAG_C);
			let li = ThinkerIterator.Create("AjarBlastLamp");
			AjarBlastLamp l;
			while (l = AjarBlastLamp(li.Next()))
			{
				bool overD = l.pos.y - o.y < 10;
				if (l.args[0] == TAG_A) { if (overD) dLampA = l; else lampA = l; }
				if (l.args[0] == TAG_B) { if (overD) dLampB = l; else lampB = l; }
				if (l.args[0] == TAG_C) { if (overD) dLampC = l; else lampC = l; }
			}
			FindCast();
			ph = 0; phAt = level.maptime;
			Info(String.Format("red %d door %d latches %d %d %d lamps %d %d %d / %d %d %d cyber %d rev %d; the latches' time %d tics",
				red != null, door != null, la != null, lb != null, lc != null, lampA != null, lampB != null, lampC != null, dLampA != null, dLampB != null, dLampC != null, cyber != null, rev != null, T()));
		}
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing()) return;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (mode == 2 && ph >= 40) Console.Printf("AJARTEST levelExited=1  out by the passage behind D");
	}

	// === MODE=2: the blast plate made general; each latch alone; D (points 1, 2) =====================================
	int t0, bWas;
	Actor shot, rk2;
	int fullSteps, slowSteps;
	Vector3 lastAt;
	void Plates(Actor mo)
	{
		if (tic < 3) return;
		switch (ph)
		{
		case 0:
		{
			Keep(false, false);
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			int weapons = 0, ammo = 0;
			for (Inventory i = mo.Inv; i; i = i.Inv) { if (i is "Weapon" && !(i is "Fist")) weapons++; if (i is "Ammo" && i.Amount > 0) ammo++; }
			Check("fistOnly", weapons == 0 && ammo == 0 && mo.player.ReadyWeapon is "Fist", String.Format("weapons but the fist %d, ammunition %d, in hand %s", weapons, ammo, mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none'));
			Check("allHoldAtStart", !la.blown && !lb.blown && !lc.blown && la.IsShut() && lb.IsShut() && lc.IsShut() && !door.unlatched && door.IsShut()
				&& lampA.frame == AjarLamp.RED && dLampB.frame == AjarLamp.RED, Status() .. "; " .. Lamps());
			Check("kinds", la.user_kinds == AjarBlast.KIND_ROCKET && lb.user_kinds == (AjarBlast.KIND_ROCKET | AjarBlast.KIND_TRACER) && lc.user_kinds == AjarBlast.KIND_ROCKET,
				String.Format("A %d, B %d, C %d; time %d %d %d", la.user_kinds, lb.user_kinds, lc.user_kinds, la.user_time, lb.user_time, lc.user_time));
			Pose(mo, 1100, 440, 0);
			shot = Shoot("RevenantTracer", null, 1100, 256, 40, 0);       // a revenant's missile at A: not its kind
			Next();
			break;
		}
		case 1:
			if ((shot && shot.bMissile) && Since() < 300) break;
			Check("trackerDoesNotBlowA", !la.blown && la.bursts == 0, String.Format("the missile burst at %s after %d tics; A blown %d", Where(shot), Since(), la.blown));
			shot = Shoot("Rocket", null, 1000, 256, 32, 0);
			Next();
			break;
		case 2:
			if (!la.blown && Since() < 300) break;
			Check("rocketBlowsA", la.blown && la.burstKind == AjarBlast.KIND_ROCKET, String.Format("after %d tics: %s", Since(), Status()));
			Next();
			break;
		case 3:
			if (Since() < 20) break;
			Check("blownOpensAndLamps", la.IsOpen() && lampA.frame == AjarLamp.GREEN && dLampA.frame == AjarLamp.GREEN && dLampB.frame == AjarLamp.RED && dLampC.frame == AjarLamp.RED,
				Status() .. "; " .. Lamps());
			Check("doorShutWithOne", !door.unlatched && door.IsShut() && door.Blown() == 1, Status());
			Pose(mo, 1120, 64, 270);
			PressUse(mo);
			Check("doorSaysWhenUsed", door.refusals == 1 && h.said == door.Words() && (h.said.IndexOf("twelve") >= 0) == (T() == 420),
				String.Format("refusals %d; said \"%s\"", door.refusals, h.said));
			Next();
			break;
		case 4:
			if (level.maptime < la.openedAt + T() - AjarBlast.WARN - 2) break;
			Check("greenBeforeItsLastSeconds", la.blown && lampA.frame == AjarLamp.GREEN, String.Format("%d tics after the blast: %s", level.maptime - la.openedAt, Lamps()));
			Next();
			break;
		case 5:
			if (level.maptime < la.openedAt + T() - AjarBlast.WARN + 2) break;
			Check("amberInItsLastSeconds", la.blown && lampA.frame == AjarLamp.AMBER && dLampA.frame == AjarLamp.AMBER, String.Format("%d tics after the blast: %s", level.maptime - la.openedAt, Lamps()));
			Next();
			break;
		case 6:
			if (level.maptime < la.openedAt + T() - 2) break;
			Check("blownToItsTime", la.blown && la.IsOpen(), String.Format("%d tics after: %s", level.maptime - la.openedAt, Status()));
			t0 = la.openedAt;
			Next();
			break;
		case 7:
			if (level.maptime < t0 + T() + 3) break;
			Check("setsItselfAgain", !la.blown && la.IsShut() && la.sets == 1 && lampA.frame == AjarLamp.RED && dLampA.frame == AjarLamp.RED,
				String.Format("%d tics after the blast: %s; set again %d times; %s", level.maptime - t0, Status(), la.sets, Lamps()));
			Pose(mo, 1200, 600, 90);
			shot = Shoot("RevenantTracer", null, 1376, 700, 40, 90);        // a revenant's missile at B (straight: it needs no lead here)
			Next();
			break;
		case 8:
			if (!lb.blown && Since() < 300) break;
			Check("trackerBlowsB", lb.blown && lb.burstKind == AjarBlast.KIND_TRACER, String.Format("after %d tics: %s", Since(), Status()));
			Next();
			break;
		case 9:
			if (Since() < 30) break;
			t0 = lb.openedAt;
			shot = Shoot("Rocket", null, 1376, 760, 32, 90);
			Next();
			break;
		case 10:
			if (lb.bursts < 2 && Since() < 300) break;
			Check("rocketBlowsBAgain", lb.blown && lb.bursts == 2 && lb.burstKind == AjarBlast.KIND_ROCKET && lb.openedAt > t0,
				String.Format("its time begun again at %d (first blast %d); %s", lb.openedAt, t0, Status()));
			shot = Shoot("RevenantTracer", null, 1440, 440, 40, 0);          // in the sealed room: not C's kind
			Next();
			break;
		case 11:
			if ((shot && shot.bMissile) && Since() < 300) break;
			Check("trackerDoesNotBlowC", !lc.blown && lc.bursts == 0, String.Format("burst at %s; %s", Where(shot), Status()));
			shot = Shoot("Rocket", null, 1440, 440, 32, 0);
			Next();
			break;
		case 12:
			if (!lc.blown && Since() < 300) break;
			Check("rocketBlowsC", lc.blown && lc.burstKind == AjarBlast.KIND_ROCKET, Status());
			Check("doorShutWithTwo", !la.blown && lb.blown && lc.blown && !door.unlatched && door.IsShut() && door.Blown() == 2, Status() .. "; " .. Lamps());
			Pose(mo, 1120, 64, 270);
			PressUse(mo);
			Check("doorSaysAgain", door.refusals == 2 && h.said == door.Words(), String.Format("refusals %d", door.refusals));
			shot = Shoot("Rocket", null, 1000, 256, 32, 0);
			Next();
			break;
		case 13:
			if (!la.blown && Since() < 300) break;
			Next();
			break;
		case 14:
			if (Since() < 2) break;
			Check("doorOpensWithThree", la.blown && lb.blown && lc.blown && door.unlatched && door.Blown() == 3, Status() .. "; " .. Lamps());
			Next();
			break;
		case 15:
			if (Since() < 30) break;
			Check("doorOpenFully", door.IsOpen(), Status());
			Next();
			break;
		case 16:
			if (la.blown || lb.blown || lc.blown) { if (Since() < 900) break; }
			Check("doorStaysOpen", !la.blown && !lb.blown && !lc.blown && door.unlatched && door.IsOpen() && dLampA.frame == AjarLamp.RED,
				String.Format("all three set again %d tics later: %s; %s", Since(), Status(), Lamps()));
			Pose(mo, 960, 120, 90);
			Route(896, 76);
			Next();
			break;
		// RED by the game's own means: taken where it leans, hung in its frame, both by USE presses
		case 17:
			if (!Follow(mo, WALKKEY) && Since() < 300) break;
			mo.angle = 270;
			PressUse(mo);
			Check("redTakenByUse", h.carried == red && red.carried, String.Format("carried %s; said \"%s\"; at %s", h.carried ? h.carried.Label() : "-", h.said, Where(mo)));
			Route(1180, 96, 1240, 96);
			Next();
			break;
		case 18:
			if (!Follow(mo, WALKKEY) && Since() < 300) break;
			mo.angle = 0;
			PressUse(mo);
			Check("redHungByUse", !h.carried && red.frame == F(REDF), String.Format("RED in %d; said \"%s\"", red.frame ? red.frame.args[0] : 0, h.said));
			rk2 = Shoot("Rocket", null, 900, 96, 32, 0);
			lastAt = rk2.pos;
			fullSteps = slowSteps = 0;
			Pose(mo, 1100, 300, 0);
			Next();
			break;
		case 19:
			if (rk2 && rk2.bMissile)
			{
				double step = (rk2.pos - lastAt).Length();
				if (rk2.pos.x > 1376 && step > 0.01 && step < 64) { if (abs(step - 20) < 0.01 && !zone.IsSlowed(rk2)) fullSteps++; else slowSteps++; }
				lastAt = rk2.pos;
			}
			if (!lc.blown && Since() < 400) break;
			Check("redSendsARocketToC", lc.blown && lc.burstKind == AjarBlast.KIND_ROCKET, String.Format("after %d tics; %s", Since(), Status()));
			Check("fullSpeedInTheSealedRoom", fullSteps >= 8 && slowSteps == 0, String.Format("in the sealed room %d full steps, %d others", fullSteps, slowSteps));
			Pose(mo, 1220, 96, 0);
			Next();
			break;
		// nobody walks into the sealed room through RED: walked into it for two seconds
		case 20:
			if (Since() < 70) { Keys(WALKKEY); mo.angle = 0; break; }
			Keys();
			Check("noWayIntoTheSealedRoom", !(mo.pos.x > 1376 && mo.pos.y > 320 && mo.pos.y < 528), String.Format("walked east into RED: %s", Where(mo)));
			Pose(mo, 1120, 200, 270);
			Route(1120, 40, 1120, -100);
			Next();
			break;
		case 21:
			if (!Follow(mo, WALKKEY) && Since() < 300) break;
			Check("outThroughD", mo.pos.y < -60, Where(mo));
			Done();
			ph = 40;
			Route(1120, -260);
			break;
		case 40:
			Follow(mo, WALKKEY);
			break;
		}
	}

	// === MODE=3: latch B and the rockets fired straight (point 3) ======================================================
	int drawn, burstsN, inLastLeg, inPassage, seen3;
	Actor r3;
	string where3;
	static const double S3X[] = { 1110, 1170, 1230, 1150, 1200 };
	static const double S3Y[] = { 500, 500, 500, 520, 515 };
	int from3;
	void Straight(Actor mo)
	{
		if (tic < 3) return;
		if (tic == 3)
		{
			Keep(true, false);
			mo.player.cheats |= CF_GODMODE;
			mo.player.cheats &= ~CF_NOTARGET;
			where3 = "";
			ph = 0;
		}
		if (ph >= 100) return;
		int k = ph / 3, s = ph % 3;
		if ((drawn >= 10 && s == 0) || k >= 30)
		{
			Check("mouthUnseen", seen3 == 0, String.Format("the Cyberdemon saw him at %d of the spots", seen3));
			Check("tenRocketsDrawn", drawn == 10, String.Format("%d rockets fired at him in the passage's mouth, %d burst", drawn, burstsN));
			Check("noneReachesB", lb.bursts == 0 && !lb.blown && inLastLeg == 0, String.Format("B blown %d times; bursts beyond the passage's turn %d, in its first leg %d; bursts at: %s", lb.bursts, inLastLeg, inPassage, where3));
			Done();
			ph = 100;
			return;
		}
		if (s == 0)
		{
			// to the spot, stand; it does not see him there (map_end.py asserts it): made to fire at him all the same
			if (!MoveTo(mo, (S3X[k % 5], S3Y[k % 5]), RUNKEY) && Since() < 200) return;
			if (cyber && cyber.CheckSight(mo)) seen3++;
			if (cyber && !cyber.InStateSequence(cyber.curstate, cyber.MissileState)) Attack(cyber, mo);
			from3 = spawned.Size();
			Next();
		}
		else if (s == 1)
		{
			Keys();
			int i = Nth("Rocket", from3, cyber);
			if (i < 0 && Since() % 350 == 349 && cyber) Attack(cyber, mo);
			if (i < 0) { if (Since() > 1000) { Info(String.Format("no rocket at spot %d (%.0f,%.0f): seen %d", k, mo.pos.x, mo.pos.y, cyber && cyber.CheckSight(mo))); ph += 2; phAt = level.maptime; } return; }
			r3 = spawned[i];
			drawn++;
			// step aside, across its line, back into the hall
			Vector2 u = r3.vel.xy.Unit();
			asideTo = mo.pos.xy + (u.y, -u.x) * 96;
			Next();
		}
		else
		{
			if (Since() < 30) MoveTo(mo, asideTo, RUNKEY, 6);
			else Keys();
			if (r3 && r3.bMissile && Since() < 700) return;
			if (r3)
			{
				burstsN++;
				if (r3.pos.y > 736) inLastLeg++;
				else if (r3.pos.y > 512) inPassage++;
				where3 = where3 .. String.Format("(%.0f,%.0f) ", r3.pos.x, r3.pos.y);
			}
			Next();
		}
	}

	// === MODE=4: the solution by script, ten runs (point 4) ============================================================
	// Each run: from the start room; down the drop, the megasphere; RED taken and hung (USE); into the Revenant's lane
	// until it fires a missile that follows (he steps aside from each and watches it turn); before RED until a rocket is
	// fired at him; before A until the next is; the missile led round the passage's two turns at a walk (he walks while
	// it is within LEAD, stands while it is farther), at B he waits for it and steps aside. Rockets on their way to him
	// are stepped from (Aside) wherever he is. No god mode.
	const RUNS = 10;
	const LEAD = 150;
	const NEAR = 56;            // (a slowed missile moves 10 at a time, one tic in four: from 56 it is three steps from him;
	                            // farther, it has time to turn after him and misses B)
	// where he stands to draw a rocket into RED and onto A: on the Cyberdemon's line through the frame's mouth (or A),
	// 140 short of the east wall (nearer, a missile that follows him bursts on the wall, and the rockets that burst there
	// hurt him)
	// (RED: (1140, 112); A: (1140, 256))
	const ROW = 360;            // where he stands in the Revenant's lane to fetch its missile (near enough that it fires often:
	                            // Doom's revenant fires the less the farther he is)
	const RUN_LIMIT = 35 * 360;
	int run, rp, rpAt, runAt;
	int okRuns;
	Actor tr;                   // the Revenant's missile watched now
	Vector2 stepTo;             // where he steps to from it, to see whether it turns
	string trLast;
	Vector2 lineAt;
	int retries, kites, kiteUntil, stage6, stage6At;
	const STAGE = 420;          // he goes before RED once the missile that follows is this near (from the west)
	Vector2 kiteTo;
	double trAng;
	int trAt, trFrom, homeTries;
	int redFiredAt, aFiredAt, homerAt, fetchAt, leadAt, bAt, openAt, arriveAt;
	Actor rRed, rA;
	int damage0;
	string runsSaid, failSaid;
	Array<int> spans, losses;
	int redWait, aWait;
	void SetRp(int n)
	{
		rp = n;
		rpAt = level.maptime;
		let mo = players[consoleplayer].mo;
		if (n && mo) Info(String.Format("run %d step %d at %.1f s: him (%.0f,%.0f) health %d%s", run, n, (level.maptime - runAt) / 35., mo.pos.x, mo.pos.y, mo.health, tr && tr.bMissile ? String.Format(", the missile (%.0f,%.0f) %.0f away", tr.pos.x, tr.pos.y, tr.Distance2D(mo)) : ""));
	}
	int RSince() { return level.maptime - rpAt; }
	void Fail(string why) { failSaid = why; SetRp(90); }
	// the missile that followed is lost before B: as a player would, back to the lane for another (the run goes on)
	void Again(string why)
	{
		retries++;
		Info(String.Format("run %d: again (%s)", run, why));
		ignore = null;
		tr = null;
		kiteUntil = 0;
		SetRp(4);
		Route(900, 300, 640, ROW);
	}
	void Solution(Actor mo)
	{
		if (tic < 3) return;
		if (driven && (drivenDone || drivenFailed)) { Keys(); return; }
		if (run >= RUNS)
		{
			if (rp != 99)
			{
				int lo = 99999, hi = 0, sum = 0, lost = 0, maxLost = 0;
				for (int i = 0; i < spans.Size(); i++) { lo = min(lo, spans[i]); hi = max(hi, spans[i]); sum += spans[i]; }
				for (int i = 0; i < losses.Size(); i++) { lost += losses[i]; maxLost = max(maxLost, losses[i]); }
				Info("the ten runs: " .. runsSaid);
				Check("solvedInEightOfTen", okRuns >= 8, String.Format("D opened in %d of %d runs; first latch to third %.1f..%.1f s (mean %.1f); health lost %d in all, at most %d in a run; the latches' time %d tics",
					okRuns, RUNS, lo / 35., hi / 35., spans.Size() ? sum / 35. / spans.Size() : 0., lost, maxLost, T()));
				Check("underTwentySeconds", spans.Size() > 0 && hi < 20 * 35, String.Format("the longest %.1f s", hi / 35.));
				Done();
				rp = 99;
			}
			return;
		}
		if (rp != 0 && rp != 90 && mo.health <= 0) { Fail(String.Format("killed (by %s)", hitBy)); return; }
		if (rp != 0 && rp != 90 && level.maptime - runAt > RUN_LIMIT) { Fail("out of time"); return; }
		switch (rp)
		{
		case 0:
			if (driven) DrivenStart(mo); else RunStart(mo);
			SetRp(1);
			if (fromHall) Route(48, 48); else Route(48, -140, 48, -20, 48, 48);
			break;
		case 1:         // down the drop, the megasphere
			if (Aside(mo)) break;
			if (Follow(mo, RUNKEY)) { SetRp(2); Route(896, 76); }
			break;
		case 2:         // to RED, taken by USE
			if (Aside(mo)) break;
			if (!Follow(mo, RUNKEY)) break;
			mo.angle = 270;
			PressUse(mo);
			if (h.carried != red) { Fail("RED not taken: " .. h.said); break; }
			SetRp(3);
			Route(1180, 96, 1240, 96);
			break;
		case 3:         // to its frame, hung by USE
			if (Aside(mo)) break;
			if (!Follow(mo, RUNKEY)) break;
			mo.angle = 0;
			PressUse(mo);
			if (red.frame != F(RedId())) { Fail("RED not hung: " .. h.said); break; }
			SetRp(4);
			Route(900, 300, 640, ROW);
			break;
		case 4:         // into the Revenant's lane
			if (Aside(mo)) break;
			if (Follow(mo, RUNKEY)) { SetRp(5); fetchAt = level.maptime; trFrom = spawned.Size(); tr = null; }
			break;
		case 5:         // fetch a missile that follows
			Fetch(mo);
			break;
		case 6:         // with it in tow, before RED
			if (Aside(mo)) break;
			// not before it is out of the screen's slot: a missile that turns after him there bursts on the slot's side
			if (tr && tr.bMissile && tr.pos.y > o.y + 480 && RSince() < 35 * 15) { MoveTo(mo, lineAt, WALKKEY, 6); stage6 = 0; stage6At = level.maptime; break; }
			if (!tr || !tr.bMissile) { Again(String.Format("the missile that followed burst at %s, %s (led away)", Where(tr), trLast)); break; }
			// the long way round, west first (to x 300, the hall's middle) and back east: it follows him the longer way
			// and turns round in the open (turning after him it swings about 136 to the side: from y 250 it clears the
			// south wall, from y 150 it does not), so he has time before RED and before A
			if (stage6 == 0) { Route(300, 250, 1140, 112); stage6 = 1; }
			if (Follow(mo, RUNKEY)) { SetRp(7); arriveAt = level.maptime; trFrom = spawned.Size(); }
			break;
		case 7:         // until a rocket is fired at him there
		case 9:         // ... before A, until the next is
		{
			if (tr && tr.bMissile && tr.Distance2D(mo) < 40) { Again(String.Format("the missile caught up with him before %s", rp == 7 ? "RED" : "A")); break; }
			if (!tr || !tr.bMissile) { Again(String.Format("the missile that followed burst at %s, %s (before %s)", Where(tr), trLast, rp == 7 ? "RED" : "A")); break; }
			if (Aside(mo, 30)) break;
			// before A with C red again (it set itself while he waited, or its rocket was lost): back before RED, as a
			// player who sees C's lamp would (its rocket reaches C within about 8 s of being fired)
			if (rp == 9 && lc && !lc.blown && level.maptime - redFiredAt > 35 * 12)
			{
				Info(String.Format("run %d: back before RED, C has set itself again (%.1f s after its rocket)", run, (level.maptime - redFiredAt) / 35.));
				SetRp(7); arriveAt = level.maptime; trFrom = spawned.Size();
				break;
			}
			// the missile that follows near: he runs out across its way and back, as a player would, to gain time (it
			// turns slowly: 17 degrees in 16 tics, slowed)
			if (kiteUntil > level.maptime)
			{
				if (!MoveTo(mo, kiteTo, RUNKEY, 24)) break;
				kiteUntil = 0;
			}
			else if (tr.Distance2D(mo) < 160)
			{
				// past it, west, well to one side (the side with room): it has to turn round in the open hall, slowly,
				// while he comes back (along the wall it would burst on the wall)
				Vector2 d = (mo.pos.xy - tr.pos.xy).Unit(), n = (-d.y, d.x);
				Vector2 a = tr.pos.xy + n * 260 - d * 160, b = tr.pos.xy - n * 260 - d * 160;
				// the side towards the hall's middle (y 256): it turns after him with a radius of about 136, so it needs that
				// much room on the side it turns to
				Vector2 ca = (clamp(a.x, o.x + 700, o.x + 1100), clamp(a.y, o.y + 120, o.y + 392)), cb = (clamp(b.x, o.x + 700, o.x + 1100), clamp(b.y, o.y + 120, o.y + 392));
				kiteTo = abs(a.y - o.y - 256) <= abs(b.y - o.y - 256) ? ca : cb;
				kiteUntil = level.maptime + 60;
				kites++;
				if (debugAside) Info(String.Format("kite at %d: him (%.0f,%.0f), the missile (%.0f,%.0f) angle %.0f; to (%.0f,%.0f)", level.maptime, mo.pos.x, mo.pos.y, tr.pos.x, tr.pos.y, tr.angle, kiteTo.x, kiteTo.y));
				break;
			}
			// back to the spot, but not past it: while the way back runs near it, he waits where he is
			{
				Vector2 spot = rp == 7 ? R(1140, 112) : R(1140, 256), w = spot - mo.pos.xy;
				double wl = w.Length();
				if (wl > 24)
				{
					double t = clamp(((tr.pos.xy - mo.pos.xy) dot w) / (wl * wl), 0, 1);
					if ((mo.pos.xy + w * t - tr.pos.xy).Length() < 110) { Keys(); break; }
				}
			}
			// back on the spot first if a rocket put him off it: what is fired before he stands there does not count
			if (!MoveTo(mo, rp == 7 ? R(1140, 112) : R(1140, 256), RUNKEY, 10)) { arriveAt = level.maptime; trFrom = spawned.Size(); break; }
			Keys();
			mo.angle = 180;
			int i = Nth("Rocket", trFrom, cyber);
			// (he takes his rocket on each spot even when its latch is green already: so the latches' times are his
			// rockets', and the span measured is what the solution needs, not what a stray rocket gave)
			if (i >= 0 && spawnedAt[i] > arriveAt)
			{
				if (rp == 7) { rRed = spawned[i]; redFiredAt = spawnedAt[i]; redWait = redFiredAt - arriveAt; SetRp(8); }
				else { rA = spawned[i]; aFiredAt = spawnedAt[i]; aWait = aFiredAt - arriveAt; SetRp(10); leadAt = level.maptime; Route(1184, 440, 1184, 700, 1376, 700, 1376, 906); }
			}
			else if (i >= 0) trFrom = i + 1;
			else if (RSince() > 35 * 45) Fail(String.Format("no rocket while he stood before %s", rp == 7 ? "RED" : "A"));
			break;
		}
		case 8:
			if (MoveTo(mo, R(1140, 256), RUNKEY, 8)) { SetRp(9); arriveAt = level.maptime; trFrom = spawned.Size(); }
			break;
		case 10:        // the missile led round the two turns
		{
			if (Aside(mo, 40)) break;
			if (!tr || !tr.bMissile) { Again(String.Format("the missile burst at %s, %s, on the way (lead)", Where(tr), trLast)); break; }
			double gap = tr.Distance2D(mo);
			bool onLast = wp >= wpX.Size() - 1;
			// at the last moment aside, away from the side it comes on: it cannot turn in time and goes on into B
			// (whether he has stopped before B yet or not)
			if (onLast && gap < NEAR && tr.pos.y > o.y + 760) { SetRp(11); asideTo = tr.pos.x > mo.pos.x + 8 ? R(1296, 906) : R(1456, 906); bAt = 0; break; }
			if (onLast && (mo.pos.xy - RouteNext()).Length() < 16)
			{
				Keys();
				mo.angle = VectorAngle(tr.pos.x - mo.pos.x, tr.pos.y - mo.pos.y);
				break;
			}
			if (wp == 0 || gap < LEAD) Follow(mo, WALKKEY);     // (out of the hall's rocket lines first, whatever the gap)
			else { Keys(); mo.angle = VectorAngle(tr.pos.x - mo.pos.x, tr.pos.y - mo.pos.y); }
			break;
		}
		case 11:        // at B: stepped aside; it bursts; the door
			MoveTo(mo, asideTo, RUNKEY, 6);
			if (tr && tr.bMissile) { if (RSince() > 300) Fail("the missile did not burst at B"); break; }
			if (!bAt) { bAt = level.maptime; if (!lb.blown) { Fail(String.Format("the missile burst at %s, not on B", Where(tr))); break; } }
			if (door.unlatched) { openAt = door.openedAt; SetRp(12); break; }
			if (RSince() > T() + 70) Fail(String.Format("D did not open: %s", Status()));
			break;
		case 12:
			if (driven) { drivenDone = true; Info(String.Format("the end: D opened %.1f s into the run, first latch to third %.1f s; health lost %d", (level.maptime - runAt) / 35., (openAt - min(la.openedAt, min(lb.openedAt, lc.openedAt))) / 35., hitDamage - damage0)); break; }
			EndRun(mo, true);
			break;
		case 90:
			Keys();
			if (driven) { drivenFailed = true; Info(String.Format("the end: the run FAILED, %s (latches %s; %.1f s into it)", failSaid, Status(), (level.maptime - runAt) / 35.)); break; }
			EndRun(mo, false);
			break;
		}
	}
	void Fetch(Actor mo)
	{
		if (level.maptime - fetchAt > 35 * 120) { Fail(String.Format("no missile that follows in 120 s (%d fired)", homeTries)); return; }
		if (tr && !tr.bMissile) tr = null;
		if (!tr)
		{
			int i = Nth("RevenantTracer", trFrom, rev);
			if (i >= 0)
			{
				trFrom = i + 1;
				if (spawned[i] && spawned[i].bMissile)
				{
					tr = spawned[i];
					trAt = spawnedAt[i];
					trAng = tr.angle;
					homeTries++;
					// where its line crosses his row: he stands 72 to one side of that, inside the lane
					double t = tr.vel.y < -0.1 ? (tr.pos.y - o.y - ROW) / -tr.vel.y : 0;
					double lx = tr.pos.x + tr.vel.x * t;
					lineAt = (clamp(lx, o.x + 592, o.x + 688), o.y + ROW);
					stepTo = (lx - 72 >= o.x + 560 ? lx - 72 : lx + 72, o.y + ROW);
				}
			}
		}
		// stepped aside of its line, he watches it: one that follows turns towards him (looked at before he steps aside
		// from missiles: one that follows comes at him, and he would step aside from it unseen). One out of the slot
		// only, and not one that has come down level with him already: it would turn round on him.
		if (tr && tr.pos.y <= o.y + 524 && abs(Actor.deltaangle(trAng, tr.angle)) > 2 && tr.pos.y > mo.pos.y + 40)
		{
			homerAt = level.maptime;
			ignore = tr;
			Keys();
			stage6 = 0;
			stage6At = level.maptime;
			SetRp(6);
			return;
		}
		if (Aside(mo, 45, R(640, ROW))) return;
		if (!tr)
		{
			MoveTo(mo, R(640, ROW), WALKKEY, 8);
			if (fwd == 0) mo.angle = 90;
			return;
		}
		// on its line while it is in the screen's slot (one that turned after him there would burst on the slot's side),
		// then aside of it
		if (tr.pos.y > o.y + 524)
		{
			// (not into the way of another still flying)
			if (ThreatAt(lineAt, REACH + 8) > 60) MoveTo(mo, lineAt, WALKKEY, 6); else Keys();
			if (fwd == 0) mo.angle = 90;
			trAng = tr.angle;
			return;
		}
		if (tr.pos.y > mo.pos.y - 40) { MoveTo(mo, stepTo, RUNKEY, 6); if (fwd == 0) mo.angle = 90; return; }
		tr = null;      // it flew straight by: the next
	}
	// MAP34's run: nothing reset, nobody moved (he has come down to the start room on foot); the counters only
	void DrivenStart(Actor mo)
	{
		FindCast();
		runAt = level.maptime;
		damage0 = hitDamage;
		tr = rRed = rA = ignore = null;
		redFiredAt = aFiredAt = homerAt = fetchAt = leadAt = bAt = openAt = 0;
		failSaid = "";
	}
	void RunStart(Actor mo)
	{
		ClearShots();
		FindCast();
		Home(cyber, -320, 256, 0);
		Home(rev, 640, 704, 270);
		if (TRY_TIME) { la.user_time = lb.user_time = lc.user_time = TRY_TIME; }
		ResetRoom();
		RedBack();
		let si = ThinkerIterator.Create("Megasphere");
		Inventory s;
		bool there = false;
		while (s = Inventory(si.Next())) if (!s.Owner) there = true;
		if (!there) Actor.Spawn("Megasphere", (48, 48, 0));
		if (mo.health <= 0) mo.player.Resurrect();
		mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);
		mo.A_SetHealth(100);
		mo.player.health = 100;
		let ar = mo.FindInventory("BasicArmor");
		if (ar) ar.Amount = 0;
		Pose(mo, -160, -160, 0);
		runAt = level.maptime;
		damage0 = hitDamage;
		tr = rRed = rA = ignore = null;
		redFiredAt = aFiredAt = homerAt = fetchAt = leadAt = bAt = openAt = 0;
		redWait = aWait = 0;
		homeTries = 0;
		retries = 0;
		kites = 0;
		kiteUntil = 0;
		asides = 0;
		asideUntil = 0;
		failSaid = "";
	}
	void EndRun(Actor mo, bool ok)
	{
		int lost = hitDamage - damage0;
		string s;
		if (ok)
		{
			int first = min(la.openedAt, min(lb.openedAt, lc.openedAt));
			int span = openAt - first;
			okRuns++;
			spans.Push(span);
			losses.Push(lost);
			s = String.Format("run %d: D opened, first latch to third %.1f s (C %.1f, A %.1f, B %.1f s after the first); the missile that followed was the %d fired, fetched in %.1f s; waits before RED %.1f s, before A %.1f s; the lead %.1f s; health lost %d; stepped aside %d times; fetched again %d times; ran out from the missile and back %d times",
				run, span / 35., (lc.openedAt - first) / 35., (la.openedAt - first) / 35., (lb.openedAt - first) / 35., homeTries, (homerAt - fetchAt) / 35., redWait / 35., aWait / 35., (bAt - leadAt) / 35., lost, asides, retries, kites);
		}
		else
		{
			losses.Push(lost);
			s = String.Format("run %d: FAILED, %s (latches %s; %.1f s into the run; missiles fired by the Revenant %d); health lost %d", run, failSaid, Status(), (level.maptime - runAt) / 35., homeTries, lost);
		}
		Info(s);
		runsSaid = runsSaid .. s .. "; ";
		run++;
		SetRp(0);
	}

	// === MODE=5: a save and a load in the middle of it (tools/smoke_END_5.cfg: saves at 200, loads 20 later) ==========
	transient bool live5;
	bool afterLoad5;
	// === MODE=6: the Cyberdemon's beat: he stands in its sight at the hall's far end (god mode), 60 s from its first
	// rocket; the gaps between its rockets ===========================================================================
	const STEADY_TIME = 35 * 60;
	const STEADY_MOST = 140;    // the longest gap allowed: a volley's beat slowed is 96, between volleys about 108
	int firstAt6, from6;
	Array<int> t6;
	void Steady(Actor mo)
	{
		if (tic == 2)
		{
			Keep(true, false);
			mo.player.cheats |= CF_GODMODE;
			from6 = spawned.Size();
			Info(String.Format("the Cyberdemon: %s at (%.0f,%.0f), speed %.0f, MinMissileChance %d", cyber.GetClassName(), cyber.pos.x, cyber.pos.y, cyber.Speed, cyber.MinMissileChance));
		}
		Pose(mo, 1200, 256, 180);
		mo.vel = (0, 0, 0);
		if (tic % 140 == 0) Info(String.Format("t=%d the Cyberdemon at (%.0f,%.0f) angle %.0f, target %s, movecount %d, reactiontime %d, sees him %d, health %d, state %s", level.maptime, cyber.pos.x, cyber.pos.y, cyber.angle, cyber.target ? cyber.target.GetClassName() : 'none', cyber.movecount, cyber.reactiontime, cyber.CheckSight(mo), cyber.health, cyber.curstate == cyber.SpawnState ? "spawn" : cyber.InStateSequence(cyber.curstate, cyber.MissileState) ? "missile" : cyber.InStateSequence(cyber.curstate, cyber.SeeState) ? "see" : "other"));
		// each rocket counted in the tic it is fired (one that has burst and gone is null in `spawned`)
		for (; from6 < spawned.Size(); from6++) if (spawned[from6] is "Rocket" && spawnedBy[from6] == cyber) t6.Push(spawnedAt[from6]);
		if (t6.Size() && !firstAt6) { firstAt6 = t6[0]; Info(String.Format("its first rocket at %d", firstAt6)); }
		if (firstAt6 && level.maptime == firstAt6 + STEADY_TIME)
		{
			int lo = 99999, hi = 0, sum = 0, n = 0;
			string all = "";
			for (int i = 1; i < t6.Size(); i++) { int g = t6[i] - t6[i - 1]; n++; sum += g; lo = min(lo, g); hi = max(hi, g); all = all .. String.Format(" %d", g); }
			Check("cyberFiresOnTime", n >= 15 && hi <= STEADY_MOST, String.Format("%d rockets in %d s, the gaps %d..%d tics, %.1f on average:%s", t6.Size(), STEADY_TIME / 35, lo, hi, n ? sum / double(n) : 0., all));
			Done();
		}
		else if (!firstAt6 && tic > 35 * 30) { Check("cyberFiresOnTime", false, "no rocket in 30 s"); Done(); }
	}

	// === MODE=7: the Revenant's missile follows, every one: twenty fired at him (made to fire) as he stands in the lane
	// at (640, 360); when one is out of the slot (y 470) he runs 72 aside, east and west in turn; 40 tics later it has
	// turned after him (10 degrees or more, to his side) ======================================================
	const FOLLOW_N = 20;
	int ph7, at7, n7, turned7, from7;
	Actor m7;
	double ang7;
	Vector2 to7;
	string turns7;
	void Follows(Actor mo)
	{
		if (tic == 2)
		{
			Keep(false, true);
			mo.player.cheats |= CF_GODMODE;
			turns7 = "";
		}
		if (tic < 3 || ph7 == 99) return;
		int since = level.maptime - at7;
		if (ph7 == 0)
		{
			Pose(mo, 640, 360, 90);
			Keys();
			from7 = spawned.Size();
			Attack(rev, mo);
			ph7 = 1; at7 = level.maptime;
		}
		else if (ph7 == 1)
		{
			int i = Nth("AjarEndTracer", from7, rev);
			if (i >= 0) { m7 = spawned[i]; ph7 = 2; at7 = level.maptime; }
			else if (since > 35 * 20) { Info("no missile in 20 s: made to fire again"); ph7 = 0; }
		}
		else if (ph7 == 2)
		{
			if (!m7 || !m7.bMissile) { Info(String.Format("missile %d burst before it was out of the slot", n7)); ph7 = 0; return; }
			if (m7.pos.y > 470) return;
			ang7 = m7.angle;
			to7 = (640 + (n7 % 2 ? -72 : 72), 360);
			ph7 = 3; at7 = level.maptime;
		}
		else if (ph7 == 3)
		{
			MoveTo(mo, to7, RUNKEY, 6);
			bool gone = !m7 || !m7.bMissile;
			if (since < 40 && !gone) return;
			double turn = gone ? 0. : Actor.deltaangle(ang7, m7.angle);
			bool ok = !gone && turn * (to7.x > 640 ? 1 : -1) >= 10;
			if (ok) turned7++;
			turns7 = turns7 .. String.Format(" %.0f", turn);
			Info(String.Format("missile %d: he ran %s; it turned %.1f degrees in %d tics%s", n7, to7.x > 640 ? "east" : "west", turn, since, gone ? " (burst first)" : ""));
			if (m7) m7.Destroy();
			n7++;
			ph7 = 0;
			if (n7 == FOLLOW_N)
			{
				Check("everyMissileFollows", turned7 == FOLLOW_N, String.Format("%d of %d turned after him (degrees in 40 tics, his side positive:%s)", turned7, FOLLOW_N, turns7));
				ph7 = 10; n7++;
				Keep(false, false);
				Pose(mo, 900, 150, 90);
			}
		}
		else if (ph7 >= 10) Paths(mo);
	}
	// ... and slowed it flies the path it flies at full speed, step by step: flown from (300, 300) east, after him
	// standing at (900, 150), with the zone off and on, fired on a tic that is a multiple of 4 and on the tic after
	// (Doom's would follow on the one and fly straight on the other; this one follows on both)
	Array<double> pathX, pathY, pathV;
	Array<double> refX, refY, refV;
	int pathPhase, pathRun, pathsSame;
	string pathsSaid;
	Actor pathShot;
	Vector3 pathLast;
	void Paths(Actor mo)
	{
		Pose(mo, 900, 150, 90);
		if (ph7 == 10)                  // fire, when the clock is right
		{
			bool off = pathRun % 2 == 0;
			if ((level.maptime - pathPhase) % 4 != 0) return;
			zone.SetOff(off);
			pathX.Clear(); pathY.Clear(); pathV.Clear();
			pathShot = Shoot("AjarEndTracer", null, 300, 300, 40, 0, mo);
			pathLast = pathShot.pos;
			ph7 = 11; at7 = level.maptime;
			return;
		}
		// each step it makes
		if (pathShot && pathShot.bMissile && pathShot.pos != pathLast)
		{
			pathX.Push(pathShot.pos.x); pathY.Push(pathShot.pos.y); pathV.Push(pathShot.vel.Length());
			pathLast = pathShot.pos;
		}
		if (pathShot && pathShot.bMissile && level.maptime - at7 < 600) return;
		bool off = pathRun % 2 == 0;
		if (off) { refX.Move(pathX); refY.Move(pathY); refV.Move(pathV); }
		else
		{
			int n = min(refX.Size(), pathX.Size()), same = 0;
			for (; same < n; same++)
				if ((refX[same] - pathX[same], refY[same] - pathY[same]).Length() > 0.01 || abs(refV[same] - pathV[same]) > 0.01) break;
			bool ok = n > 20 && same == n && refX.Size() == pathX.Size();
			if (ok) pathsSame++;
			double ex = pathX.Size() ? pathX[pathX.Size() - 1] : 0, ey = pathY.Size() ? pathY[pathY.Size() - 1] : 0;
			pathsSaid = pathsSaid .. String.Format("%sfired on a tic %d after a multiple of 4: %d steps off, %d on, the same %d, ending at (%.0f,%.0f)", pathsSaid != "" ? "; " : "", pathPhase % 4, refX.Size(), pathX.Size(), same, ex, ey);
		}
		if (pathShot) pathShot.Destroy();
		zone.SetOff(false);
		pathRun++;
		if (pathRun == 2) pathPhase = level.maptime + 1 - level.maptime % 4;       // the second pair one tic after a multiple of 4
		if (pathRun == 4)
		{
			Check("followsTheSamePathSlowed", pathsSame == 2, pathsSaid);
			Done();
			ph7 = 99;
			return;
		}
		ph7 = 10;
	}

	int loaded5At, cAt5;
	Actor ra5, tr5;
	Vector3 raAt5;
	void Saved(Actor mo)
	{
		bool loaded = !live5 && tic > 1;
		live5 = true;
		if (tic == 3)
		{
			Keep(false, false);
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			Pose(mo, 1200, 300, 0);
			red.carried = true; red.Hide(); h.carried = red;
			h.UseFrame(F(REDF), mo);
			h.carried = null;
			Shoot("Rocket", null, 1100, 96, 32, 0);                 // into RED: C
			ra5 = Shoot("Rocket", null, 200, 256, 32, 0);           // down the hall: A
			Pose(mo, 1250, 760, 90);
		}
		if (tic == 150) tr5 = Shoot("RevenantTracer", null, 1376, 700, 40, 90);       // up the passage's last leg: B
		if (tic == 190) { cAt5 = lc.openedAt; raAt5 = ra5 ? ra5.pos : (0, 0, 0); Info(String.Format("to be saved: C blown %d at %d, the rocket for A %s (slowed %d), the missile for B %s; %s", lc.blown, lc.openedAt, Where(ra5), ra5 && zone.IsSlowed(ra5), Where(tr5), Status())); }
		if (tic == 210 && !afterLoad5)
		{
			if (ra5) ra5.Destroy();
			if (tr5) tr5.Destroy();
			lc.blown = false;
			Check("changedBeforeTheLoad", !ra5 && !tr5 && !lc.blown);
		}
		if (loaded) { afterLoad5 = true; loaded5At = tic; Info(String.Format("loaded at %d", tic)); }
		if (!afterLoad5) return;
		if (tic == loaded5At)
			Check("loadedInTheMiddle", ra5 && ra5.bMissile && zone.IsSlowed(ra5) && tr5 && tr5.bMissile && lc.blown && lc.openedAt == cAt5 && !door.unlatched,
				String.Format("the rocket for A %s (slowed %d), the missile for B %s, C blown %d at %d (saved %d); %s", Where(ra5), ra5 && zone.IsSlowed(ra5), Where(tr5), lc.blown, lc.openedAt, cAt5, Status()));
		if (tic == loaded5At + 200)
		{
			Check("solvedAfterTheLoad", la.blown && lb.blown && lc.blown && door.unlatched && door.openedAt - lc.openedAt < T(),
				String.Format("%s; D opened %d tics after C", Status(), door.openedAt - lc.openedAt));
			Done();
		}
	}

	// === MODE=1: views (point 6; tools/smoke_END_1.cfg shoots 50 + 70 n) =================================================
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang);
		mo.pitch = pitch;
		Info(String.Format("view %d at tic %d: %s", ++viewN, tic, what));
	}
	int viewN;
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			mo.bShootable = false;
			mo.player.cheats |= CF_NOTARGET;
			FindCast();
			Home(cyber, -320, 256, 0);
			Home(rev, 640, 704, 270);
			View(mo, "the hall from where the room is come into (the drop, the megasphere at the feet): the Cyberdemon's cage left, the Revenant's screen right", 48, 4, 78);
		}
		if (Seg(70)) {}
		if (At())
		{
			red.carried = true; red.Hide(); h.carried = red;
			h.UseFrame(F(REDF), mo);
			h.carried = null;
			Check("viewRedHung", red.frame == F(REDF));
			View(mo, "latch A and RED's frame in the east wall (RED hung: through it the sealed room, latch C ahead)", 1000, 176, 0);
		}
		if (Seg(70)) {}
		if (At()) View(mo, "latch C through the glass, from the hall", 1180, 400, 5);
		if (Seg(70)) {}
		if (At()) View(mo, "the passage from its mouth, north: its first leg and the turn east", 1184, 440, 90);
		if (Seg(70)) {}
		if (At()) View(mo, "the passage's last leg and latch B at its end, from the turn", 1376, 600, 90);
		if (Seg(70)) {}
		if (At())
		{
			la.Burst(mo);
			lc.Burst(mo);
			View(mo, "D and its three lamps from the hall (A and C blown: green; B red)", 1120, 330, 270, 5);
		}
		if (Seg(70)) {}
		if (At()) View(mo, "the passage's mouth from the hall: B painted beside it with an arrow in, C beside the glass", 940, 250, 55);
		if (Seg(70)) {}
		if (At()) Done();
	}
}
