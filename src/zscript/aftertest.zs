// The after lab's checks (map AFTER, tools/map_after.py; then.zs's AFTER, after.zs, leak.zs; PLAN.md, "The after lab").
// MAP=AFTER MODE=n tools/smoke.sh. THEN is NOW + (0, 4096), AFTER NOW - (0, 4096). The corridor x -128..128: S3 y
// 0..512, F2 512..528, S2 528..1040, F1 1040..1056, S1 1056..1568; R off S2 behind F3 (x 128..144, y 720..848); M the
// machine room (x -384..384, y 1568..2080); B off M behind F4 (x 384..400, y 1760..1888), its frame 107 AFTER and the
// cover (x 608..640, y 1792..1856). The machine's second mouth: NOW the Doom door (y 2080..2096), the passage to y 2160,
// the doorway's frame 153 (its portal at y 2176); AFTER the passage from 2080 and the far end 253. Frames 101 / 121 /
// 161 (M's north wall, x 192..256), the clock frame 105 / 125 (M's west wall, y 1792..1856; the flag: the clocked door
// in 125); RED's far side 201 / 221 / 261 (S1's west wall, y 1248..1312). Causes THEN: F1 11, F2 12, F3 13 (a closer),
// F4 14 (held). Regions: S1 1, S2 2, S3 3, R 4, M 5 (the source), B 6.
//   1 the third time; 2 the standing doorway; 3 the Doom door in front of the mouth, with the key; 4 the same, by USE
//   from AFTER's side; 5 the fire doors' third leaf, and the leak; 6 the cover AFTER; 7 the horde, doors open; 8 the
//   horde, doors shut; 9 nothing of AFTER's goes THEN; 10 one time on the automap, a save AFTER loaded (cfg); 11 views;
//   12 the machine's frame (108 NOW, 128 THEN, 168 AFTER in M's south wall, x -320..-256): the clocked door hung THEN
//   in 128 has its other leaf AFTER in 168 (a save AFTER loaded: cfg).

class AfterTest : EventHandler
{
	const OFF = 4096;
	const AY = -4096;              // AFTER's y, from NOW's
	const WALKKEY = 0x1900;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarThenHandler th;
	AjarLeakHandler lk;
	AjarStanding st;
	AjarDoor clocked, shadow, red;
	int viewN;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "AFTER"; }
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

	// --- the place -----------------------------------------------------------------------------------------------
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return AjarMapCount.Name(t); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double FZ(double x, double y) { Sector s = SectorAt(x, y); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	void Door(int k, int s) { th.SetCause(Cause(10 + k), s, null); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, TN(TimeOf(mo))); }
	// a fire door's leaf at time `when` (0 NOW, 3 AFTER): F1, F2 along the corridor, F3 R's, F4 B's
	Vector2 LeafAt(int k, int when)
	{
		static const double lx[] = { 0, 0, 0, 136, 392 };
		static const double ly[] = { 0, 1048, 520, 784, 1824 };
		return (lx[k], ly[k] + (when == AjarThen.T_AFTER ? AY : when == AjarThen.T_THEN ? OFF : 0));
	}
	double LeafZ(int k, int when) { Vector2 p = LeafAt(k, when); return CZ(p.x, p.y); }
	int LeafSpecial(int k, int when)
	{
		Vector2 p = LeafAt(k, when);
		Sector s = SectorAt(p.x, p.y);
		int sp = 0;
		for (int i = 0; i < s.lines.Size(); i++) sp = max(sp, s.lines[i].special);
		return sp;
	}
	bool MonsterUse(int k, int when)
	{
		Vector2 p = LeafAt(k, when);
		Sector s = SectorAt(p.x, p.y);
		for (int i = 0; i < s.lines.Size(); i++) if (s.lines[i].activation & SPAC_MUse) return true;
		return false;
	}
	string Leaves() { return String.Format("F1 NOW %.0f AFTER %.0f (sp %d), F2 %.0f / %.0f, F3 %.0f / %.0f, F4 %.0f / %.0f; THEN F1 %.0f; causes %d %d %d %d",
		LeafZ(1, 0), LeafZ(1, 3), LeafSpecial(1, 3), LeafZ(2, 0), LeafZ(2, 3), LeafZ(3, 0), LeafZ(3, 3), LeafZ(4, 0), LeafZ(4, 3), LeafZ(1, 1),
		Cause(11).setting, Cause(12).setting, Cause(13).setting, Cause(14).setting); }
	// the standing doorway
	bool DoorwayOpen() { return st && st.IsOpen() && L(153).getPortalDestination() == L(253) && L(253).getPortalDestination() == L(153) && !(L(153).flags & Line.ML_BLOCKING); }
	bool DoorwayShut()
	{
		int solid = Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING;
		return st && !st.IsOpen() && L(153).getPortalDestination() != L(253) && (L(153).flags & solid) == solid && (L(253).flags & solid) == solid
			&& TexMan.GetName(L(153).sidedef[0].GetTexture(Side.mid)) ~== "AJSTAND" && TexMan.GetName(L(253).sidedef[0].GetTexture(Side.mid)) ~== "AJSTAND";
	}
	string Doorway()
	{
		return String.Format("doorway open %d (opens %d, shuts %d, waited %d), 153 -> %d, 253 -> %d, mids %s %s, flag %d", st ? st.IsOpen() : -1, st ? st.opens : 0, st ? st.shuts : 0,
			st ? st.waited : 0, L(153).getPortalDestination() ? L(153).getPortalDestination().GetID(0) : 0, L(253).getPortalDestination() ? L(253).getPortalDestination().GetID(0) : 0,
			TexMan.GetName(L(153).sidedef[0].GetTexture(Side.mid)), TexMan.GetName(L(253).sidedef[0].GetTexture(Side.mid)), st ? st.Flag() : -1);
	}
	// the flag: the clocked door in 125 THEN (its shadow in 105 NOW), by script
	void FlagUp(Actor mo)
	{
		if (clocked.frame) return;
		AjarDoor was = h.carried;
		h.carried = clocked;
		h.UseFrame(F(125), mo);
		h.carried = was;
	}
	void FlagDown(Actor mo)
	{
		if (!clocked.frame) return;
		AjarDoor was = h.carried;
		h.carried = null;
		h.UseFrame(F(125), mo);
		h.carried = was;
	}
	// the Doom door in front of the mouth NOW: its leaf's ceiling
	double DoomLeaf() { return CZ(0, 2088); }

	// --- the player's controls, as leaktest.zs ------------------------------------------------------------------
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
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Through(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(WALKKEY); }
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
	// what a trace from (x, y) along `ang` meets: the portals it crossed, the time it ended at, the line it hit
	int traced, tracedTime, tracedLine;
	void Trace(Actor mo, double ang)
	{
		FLineTraceData d;
		mo.LineTrace(ang, 400, 0, TRF_THRUACTORS, 40, 0, 0, d);
		traced = d.NumPortals;
		tracedTime = th.when.TimeOf(d.HitLocation.xy);
		tracedLine = d.HitLine ? d.HitLine.GetID(0) : -1;
	}
	string TraceInfo() { return String.Format("trace: %d portals, ends %s, line %d", traced, TN(tracedTime), tracedLine); }
	Actor Put(class<Actor> kind, double x, double y, double ang, bool still = false)
	{
		let a = Actor.Spawn(kind, (x, y, FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		if (still) a.bAmbush = true;
		return a;
	}
	string Sense(Actor a)
	{
		let s = a ? AjarSense(a.FindInventory("AjarSense")) : null;
		if (!s) return "no sense";
		string l = "-";
		if (s.lure)
		{
			Vector2 v = a.Vec2To(s.lure);
			l = String.Format("(%.0f,%.0f) sector %d group %d (own %d), Vec2To (%.0f,%.0f)", s.lure.pos.x, s.lure.pos.y, s.lure.CurSector.Index(), s.lure.CurSector.PortalGroup,
				a.CurSector.PortalGroup, v.x, v.y);
		}
		let p = players[consoleplayer].mo;
		return String.Format("via %d img (%.0f,%.0f) straight %d lure %s; sees the player %d, noDoorUntil %d (now %d)", s.via ? s.via.GetID(0) : 0, s.viaImg.x, s.viaImg.y, s.viaStraight, l,
			a.CheckSight(p), s.noDoorUntil, level.time);
	}
	void Wake(Actor a, Actor mo) { if (a && a.health > 0) { a.target = mo; a.SetState(a.SeeState); } }
	void Clear() { let it = ThinkerIterator.Create("Actor"); Actor a; while (a = Actor(it.Next())) if (a.bIsMonster) a.Destroy(); }
	// the horde AFTER, by stretch (1 S1, 2 S2, 3 S3; 0 elsewhere)
	Array<Actor> horde;
	Array<int> hordeAt;
	int StretchOf(double y) { y -= AY; return y >= 1056 && y < 1568 ? 1 : y >= 528 && y < 1040 ? 2 : y >= 0 && y < 512 ? 3 : 0; }
	bool Awake(Actor a) { return a && a.health > 0 && a.target != null; }
	int AwakeIn(int s) { int n = 0; for (int i = 0; i < horde.Size(); i++) if (hordeAt[i] == s && Awake(horde[i])) n++; return n; }
	string HordeState()
	{
		return String.Format("awake S1 %d/4, S2 %d/4, S3 %d/4", AwakeIn(1), AwakeIn(2), AwakeIn(3));
	}

	// all at once: the leaves where THEN puts them (the views, the starts)
	void Settle()
	{
		lk.FireDoors();
		int now = lk.Compute();
		if (now != lk.taken) lk.Flip(now);
		for (int k = 0; k < lk.leaf.Size(); k++) if (lk.leafWant[k] > AjarLeakHandler.IDLE) { lk.Snap(k); lk.leafWant[k] = AjarLeakHandler.IDLE; }
		for (int i = 0; i < th.causes.Size(); i++) th.Snap(th.causes[i]);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			st = AjarStanding(ThinkerIterator.Create("AjarStanding").Next());
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
			}
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && TimeOf(a) == AjarThen.T_AFTER) { horde.Push(a); hordeAt.Push(StretchOf(a.pos.y)); }
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			if (mode != 7 && mode != 8 && mode != 11 && mode != 1) Clear();
		}
		cur = 2;
		if (mode == 1) ThirdTime(mo);
		else if (mode == 2) Standing(mo);
		else if (mode == 3) DoomDoorKey(mo);
		else if (mode == 4) DoomDoorBehind(mo);
		else if (mode == 5) FireDoors(mo);
		else if (mode == 6) Cover(mo);
		else if (mode == 7) HordeOpen(mo);
		else if (mode == 8) HordeShut(mo);
		else if (mode == 9) NotThen(mo);
		else if (mode == 10) Automap(mo);
		else if (mode == 11) Views(mo);
		else if (mode == 12) Machine(mo);
		Drive(mo);
		if (mode != 10 && mode != 11 && mode != 12 && tic == cur + 2) Console.Printf("AJARTEST afterDone=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=1: a third copy later than NOW =====================================================================
	int corpsesAtStart;
	void ThirdTime(Actor mo)
	{
		let w = th.when;
		if (At())
		{
			Check("afterIsATime", w.HasAfter() && w.Has(AjarThen.T_AFTER) && w.Times() == 2 && !w.Has(AjarThen.T_BEFORE), String.Format("args %d %d %d %d %d", w.args[0], w.args[1], w.args[2], w.args[3], w.args[4]));
			Check("timeBySpot", w.TimeOf((0, 1000)) == AjarThen.T_NOW && w.TimeOf((0, 1000 + OFF)) == AjarThen.T_THEN && w.TimeOf((0, 1000 + AY)) == AjarThen.T_AFTER
				&& w.TimeOf((0, -1047)) == AjarThen.T_NOW && w.TimeOf((0, -1049)) == AjarThen.T_AFTER && TimeOf(mo) == AjarThen.T_NOW,
				String.Format("%s %s %s", TN(w.TimeOf((0, 1000))), TN(w.TimeOf((0, 1000 + OFF))), TN(w.TimeOf((0, 1000 + AY)))));
			Vector2 a = w.At((10, 1000), AjarThen.T_AFTER), b = w.At((10, 1000 + AY), AjarThen.T_THEN), c = w.At((10, 1000 + AY), AjarThen.T_NOW);
			Check("sameSpotAtEachTime", a == (10, 1000 + AY) && b == (10, 1000 + OFF) && c == (10, 1000), String.Format("(%.0f,%.0f) (%.0f,%.0f) (%.0f,%.0f)", a.x, a.y, b.x, b.y, c.x, c.y));
			Check("idsOfTheirOwnAfter", L(161) && L(261) && L(253) && w.TimeOf(L(161).v1.p) == AjarThen.T_AFTER && w.TimeOf(L(261).v1.p) == AjarThen.T_AFTER
				&& w.TimeOf(L(121).v1.p) == AjarThen.T_THEN && w.TimeOf(L(101).v1.p) == AjarThen.T_NOW && F(161) && h.FrameAt(F(101), AjarThen.T_AFTER) == F(161)
				&& h.FrameAt(F(161), AjarThen.T_THEN) == F(121) && !F(165) && !L(165));
			Check("farSidesShutAtStart", !L(201).getPortalDestination() && !L(221).getPortalDestination() && !L(261).getPortalDestination()
				&& TexMan.GetName(L(261).sidedef[0].GetTexture(Side.mid)) ~== "AJDR1");
			corpsesAtStart = th.corpses.Size();
			Check("noCompanyAfter", corpsesAtStart == 0 && horde.Size() == 12, String.Format("%d corpses, %d AFTER", corpsesAtStart, horde.Size()));
			// a monster AFTER killed: no corpse at another time
			horde[0].DamageMobj(null, mo, 1000, 'None');
		}
		if (At())
		{
			Check("killedAfterNoCorpse", th.corpses.Size() == 0 && horde[0].health <= 0, String.Format("%d corpses", th.corpses.Size()));
			Clear();
			// RED hung AFTER in 161: it opens on its far side AFTER
			h.carried = red; red.carried = true; red.Hide();
			Pose(mo, 224, 2040 + AY, 90);
			PressUse(mo);
		}
		if (At())
		{
			int old = 0;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.IsOld()) old++;
			Check("redHungAfterOpensOnItsFarSideAfter", red.frame == F(161) && red.args[0] == 261 && L(161).getPortalDestination() == L(261) && L(261).getPortalDestination() == L(161)
				&& !h.carried, h.said);
			Check("redHungAfterNoOldDoor", old == 0 && !F(101).door && !F(121).door, String.Format("%d old doors", old));
			Check("musicAfterIsNows", th.musicThen == AjarThen.T_NOW, String.Format("musicThen %d", th.musicThen));
			Through(mo, 224, 2040 + AY, 90);
		}
		if (End(40))
		{
			Keys();
			Check("walkedThroughRedAfter", TimeOf(mo) == AjarThen.T_AFTER && mo.pos.x > -128 && mo.pos.x < 128 && mo.pos.y > 1056 + AY && mo.pos.y < 1568 + AY, Where(mo));    // out of 261 into S1
			Pose(mo, 224, 2040 + AY, 90);
			PressUse(mo);                                                   // RED down again, in hand
		}
		if (At())
		{
			Check("redTakenAfter", h.carried == red && !red.frame && red.args[0] == 201, h.said);
			// the clocked door refuses a frame AFTER
			h.carried = clocked; clocked.carried = true; clocked.Hide();
			h.said = "";
			PressUse(mo);
		}
		if (At())
		{
			Check("clockedRefusesAfter", h.carried == clocked && !clocked.frame && !F(161).door && h.said.IndexOf("does not reach") >= 0, h.said);
			// ... and hangs NOW in 101 with its shadow THEN in 121, nothing AFTER
			Pose(mo, 224, 2040, 90);
			PressUse(mo);
		}
		if (At())
		{
			Check("clockedNowAndThenOnly", clocked.frame == F(101) && shadow.frame == F(121) && !F(161).door, h.said);
			PressUse(mo);
		}
		if (At())
		{
			// the flag up (the clocked door in 125): the doorway opens. RED carried NOW through it to AFTER, hung there, back.
			FlagUp(mo);
			h.carried = red;
			Through(mo, 0, 2110, 90);
		}
		if (End(40))
		{
			Keys();
			Check("redCarriedNowToAfter", TimeOf(mo) == AjarThen.T_AFTER && h.carried == red && DoorwayOpen(), Where(mo) .. "; " .. Doorway());
			Pose(mo, 224, 2040 + AY, 90);
			PressUse(mo);
		}
		if (At())
		{
			Check("redCarriedHungAfter", red.frame == F(161) && red.args[0] == 261, h.said);
			PressUse(mo);
			Through(mo, 0, 2110 + AY, 90);
		}
		if (End(40))
		{
			Keys();
			Check("redCarriedAfterToNow", TimeOf(mo) == AjarThen.T_NOW && h.carried == red, Where(mo));
			Pose(mo, 224, 2040, 90);
			PressUse(mo);
		}
		if (At())
		{
			Check("redHungNowOpensOnNow", red.frame == F(101) && red.args[0] == 201 && L(101).getPortalDestination() == L(201) && !L(261).getPortalDestination(), h.said);
			PressUse(mo);
		}
		if (At())
		{
			// RED THEN in 121: old RED NOW in 101 (forty years), and AFTER in 161 (eighty years, shut: since 2026-12-03,
			// then.zs OldHangAfter; until then none AFTER, "redThenOldNowNotAfter")
			Pose(mo, 224, 2040 + OFF, 90);
			PressUse(mo);
		}
		if (At())
		{
			AjarDoor o = F(161).door;
			Check("redThenOldNowAndAfter", red.frame == F(121) && F(101).door && F(101).door.IsOld() && o && o.IsOld() && o.oldOf == red && o.oldShut && o.oldYears == 80
				&& !L(161).getPortalDestination(), h.said);
			Pose(mo, 0, 1700 + AY, 90);
		}
		if (End(5)) Check("musicAfterStillNows", th.musicThen == AjarThen.T_NOW && TimeOf(mo) == AjarThen.T_AFTER, String.Format("musicThen %d", th.musicThen));
	}

	// === MODE=2: the standing doorway ===========================================================================
	Actor target, mover;
	int healthWas;
	void Standing(Actor mo)
	{
		if (At())
		{
			Check("shutAtStart", DoorwayShut() && st.opens == 0 && st.shuts == 0, Doorway());
			Through(mo, 0, 2110, 90);
		}
		// shut: walked, from either side
		if (End(40)) { Keys(); Check("shutNotWalkedFromNow", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y < 2160, Where(mo)); Through(mo, 0, 2110 + AY, 90); }
		if (End(40)) { Keys(); Check("shutNotWalkedFromAfter", TimeOf(mo) == AjarThen.T_AFTER && mo.pos.y < 2160 + AY, Where(mo)); Pose(mo, 0, 2120, 90); }
		// shut: seen (a trace), shot, used
		if (At())
		{
			Trace(mo, 90);
			Check("shutNotSeenFromNow", traced == 0 && tracedLine == 153, TraceInfo());
			target = Put("ZombieMan", 0, 2100 + AY, 90, true);
			healthWas = target.health;
			mo.LineAttack(90, 1024, 0, 10, 'Hitscan', "BulletPuff");
		}
		if (At())
		{
			Check("shutNotShotFromNow", target.health == healthWas, String.Format("%d of %d", target.health, healthWas));
			target.Destroy();
			Pose(mo, 0, 2120 + AY, 90);
			Trace(mo, 90);
			Check("shutNotSeenFromAfter", traced == 0 && tracedLine == 253, TraceInfo());
			target = Put("ZombieMan", 0, 2100, 90, true);
			healthWas = target.health;
			mo.LineAttack(90, 1024, 0, 10, 'Hitscan', "BulletPuff");
		}
		if (At())
		{
			Check("shutNotShotFromAfter", target.health == healthWas, String.Format("%d of %d", target.health, healthWas));
			target.Destroy();
			h.carried = red; red.carried = true; red.Hide();
			h.said = "";
			Pose(mo, 0, 2130, 90);
			PressUse(mo);
		}
		if (At())
		{
			Check("shutNotUsedFromNow", h.carried == red && !red.frame && !F(153).door && h.said == "", "said: " .. h.said);
			Pose(mo, 0, 2130 + AY, 90);
			PressUse(mo);
		}
		if (At())
		{
			Check("shutNotUsedFromAfter", h.carried == red && !red.frame && h.said == "", "said: " .. h.said);
			h.carried = null;
			FlagUp(mo);
		}
		if (At()) Check("flagUpOpens", DoorwayOpen() && st.opens == 1, Doorway());
		// open: seen, shot, walked both ways
		if (At())
		{
			Pose(mo, 0, 2120, 90);
			Trace(mo, 90);
			Check("openSeenFromNow", traced >= 1 && tracedTime == AjarThen.T_AFTER, TraceInfo());
			target = Put("ZombieMan", 0, 2100 + AY, 90, true);
			healthWas = target.health;
			mo.LineAttack(90, 1024, 0, 10, 'Hitscan', "BulletPuff");
		}
		if (At())
		{
			Check("openShotFromNow", target.health < healthWas, String.Format("%d of %d", target.health, healthWas));
			target.Destroy();
			Pose(mo, 0, 2120 + AY, 90);
			Trace(mo, 90);
			Check("openSeenFromAfter", traced >= 1 && tracedTime == AjarThen.T_NOW, TraceInfo());
			target = Put("ZombieMan", 0, 2110, 90, true);
			healthWas = target.health;
			mo.LineAttack(90, 1024, 0, 10, 'Hitscan', "BulletPuff");
		}
		if (At())
		{
			Check("openShotFromAfter", target.health < healthWas, String.Format("%d of %d", target.health, healthWas));
			target.Destroy();
			Through(mo, 0, 2110, 90);
		}
		if (End(40)) { Keys(); Check("openWalkedNowToAfter", TimeOf(mo) == AjarThen.T_AFTER && mo.pos.y < 2160 + AY, Where(mo)); Through(mo, 0, 2110 + AY, 90); }
		if (End(40)) { Keys(); Check("openWalkedAfterToNow", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y < 2160 && mo.pos.y > 2096, Where(mo)); }
		// a monster follows the player through it, NOW to AFTER and back
		if (At())
		{
			mo.GiveInventory("RedSkull", 1);         // the Doom door in front of the mouth NOW opened (MODE=3 its own test)
			Pose(mo, 0, 2050, 90);
			PressUse(mo);
		}
		if (End(100))
		{
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, 0, 1960, 90);
			mover = Put("Demon", 0, 1700, 90);
			Wake(mover, mo);
		}
		if (End(10)) Through(mo, 0, 1960, 90);
		if (End(60)) { Keys(); Check("playerNowToAfter", TimeOf(mo) == AjarThen.T_AFTER, Where(mo)); Pose(mo, -300, 1650 + AY, 0); }
		// (the player waits off the mouth's line and out of sight through it: Doom's chase never turns straight round,
		// P_NewChaseDir, so a monster left walking south on x 0 would not turn back north to a lure on x 0; and one that
		// sees the player through the open doorway walks straight at them, into the wall, as through any door)
		if (End(350))
		{
			Check("monsterFollowedNowToAfter", mover && mover.health > 0 && TimeOf(mover) == AjarThen.T_AFTER, mover ? Where(mover) : "none");
			// back: the demon put where it started NOW, at AFTER (in line with the mouth, so that it sees the doorway as
			// the player goes: Follow wants the door in sight), the player into the mouth AFTER and through
			if (mover) { mover.SetOrigin((0, 1700 + AY, 0), false); mover.angle = 90; Wake(mover, mo); }
			Pose(mo, 0, 1960 + AY, 90);
		}
		if (End(10)) Through(mo, 0, 1960 + AY, 90);
		if (Seg(70) && tt % 10 == 0 && mover) Info(String.Format("demon %s target %s; %s", Where(mover), mover.target ? String.Format("%s", mover.target.GetClassName()) : "-", Sense(mover)));
		if (At()) { Keys(); Check("playerAfterToNow", TimeOf(mo) == AjarThen.T_NOW, Where(mo)); Pose(mo, -300, 1650, 0); }
		if (Seg(350) && tt % 35 == 0 && mover) Info(String.Format("demon %s target %s; %s", Where(mover), mover.target ? String.Format("%s", mover.target.GetClassName()) : "-", Sense(mover)));
		if (At())
		{
			// Not a check (the session, 2026-12-03): in five runs on the merged branch the demon came NOW in three and
			// stayed down the corridor AFTER in two. It is Doom's chase through any Ajar door, not the doorway; MAP25
			// does not rely on anything following the player NOW.
			Info(String.Format("monsterFollowedAfterToNow %d: %s", mover && mover.health > 0 && TimeOf(mover) == AjarThen.T_NOW, mover ? Where(mover) : "none"));
			if (mover) mover.Destroy();
			mo.player.cheats |= CF_NOTARGET;
		}
		// the flag dropped while a monster stands in the mouth (AFTER, then NOW): it waits, nothing stuck, nothing cut
		for (int k = 0; k < 2; k++)
		{
			double y0 = k ? 0 : AY;
			if (At())
			{
				FlagUp(mo);
				Pose(mo, 0, 1700 + y0, 90);
				mover = Put("ZombieMan", 0, 2150 + y0, 270, true);
				mover.Deactivate(null);
				healthWas = mover.health;
			}
			if (At()) { Check(String.Format("open%s", k ? "Again" : "ForTheMouth"), DoorwayOpen(), Doorway()); FlagDown(mo); }
			if (End(20))
			{
				Check(String.Format("flagDownWaitsFor%s", k ? "OneNow" : "OneAfter"), DoorwayOpen() && st.waited >= 19 && !st.Flag() && mover.health == healthWas, Doorway() .. "; " .. Where(mover));
				mover.Activate(null);
				bool moved = mover.TryMove((0, (k ? 2125 : 2100) + y0), 0);     // (NOW the Doom door's leaf is shut at 2080..2096)
				Check(String.Format("notStuck%s", k ? "Now" : "After"), moved && mover.pos.y < 2135 + y0, Where(mover));
			}
			if (At())
			{
				Check(String.Format("shutOnceClear%s", k ? "Now" : "After"), DoorwayShut() && mover.health == healthWas, Doorway() .. "; " .. Where(mover));
				bool moved = mover.TryMove((0, (k ? 2115 : 2000) + y0), 0);
				Check(String.Format("notCutInTwo%s", k ? "Now" : "After"), moved && mover.health == healthWas && TimeOf(mover) == (k ? AjarThen.T_NOW : AjarThen.T_AFTER), Where(mover));
				mover.Destroy();
			}
		}
		if (At()) Info("doorway at the end: " .. Doorway());
	}

	// === MODE=3: the Doom door in front of the mouth NOW, the red key's lock =====================================
	void DoomDoorKey(Actor mo)
	{
		if (At())
		{
			Check("doomDoorShutAtStart", DoomLeaf() <= 0.5 && DoorwayShut(), String.Format("leaf %.0f", DoomLeaf()));
			Pose(mo, 0, 2050, 90);
			PressUse(mo);
		}
		if (End(60)) { Check("noKeyStaysShut", DoomLeaf() <= 0.5, String.Format("leaf %.0f", DoomLeaf())); mo.GiveInventory("RedSkull", 1); PressUse(mo); }
		if (End(100)) Check("keyOpens", DoomLeaf() >= 100, String.Format("leaf %.0f", DoomLeaf()));
		if (End(400)) { Check("staysOpen", DoomLeaf() >= 100, String.Format("leaf %.0f", DoomLeaf())); Through(mo, 0, 2050, 90); }
		if (End(50)) { Keys(); Check("toTheShutMouth", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y > 2096 && mo.pos.y < 2160, Where(mo)); FlagUp(mo); Through(mo, 0, 2050, 90); }
		if (End(60)) { Keys(); Check("throughToAfter", TimeOf(mo) == AjarThen.T_AFTER, Where(mo)); }
	}

	// === MODE=4: the same Doom door, by USE from AFTER's side, still shut =========================================
	void DoomDoorBehind(Actor mo)
	{
		if (At()) { FlagUp(mo); h.said = ""; Pose(mo, 0, 2140 + AY, 90); }
		if (At())
		{
			Check("doorwayOpen", DoorwayOpen() && DoomLeaf() <= 0.5, Doorway());
			PressUse(mo);                                                    // at the mouth AFTER: out of reach
		}
		if (End(40)) { Check("notReachedFromAfter", DoomLeaf() <= 0.5 && h.said == "", String.Format("leaf %.0f, said %s", DoomLeaf(), h.said)); Through(mo, 0, 2110 + AY, 90); }
		if (End(40))
		{
			Keys();
			Check("cameFromAfterBehindTheDoor", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y > 2096 && mo.pos.y < 2176, Where(mo));
			Pose(mo, 0, 2130, 270);
			PressUse(mo);
		}
		if (End(100)) Check("opensFromBehindNoKey", DoomLeaf() >= 100 && !mo.FindInventory("RedSkull") && !mo.FindInventory("RedCard"), String.Format("leaf %.0f", DoomLeaf()));
		if (End(400)) { Check("staysOpenFromBehind", DoomLeaf() >= 100, String.Format("leaf %.0f", DoomLeaf())); Through(mo, 0, 2130, 270); }
		if (End(40)) { Keys(); Check("intoTheMachineRoomNow", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y < 2080, Where(mo)); }
	}

	// === MODE=5: a fire door's third leaf, and the leak ==========================================================
	int ExpTaken(bool f1, bool f2) { return (1 << 1) | (1 << 5) | (1 << 6) | (f1 ? 1 << 2 : 0) | (f1 && f2 ? 1 << 3 : 0); }
	int flipWant;
	Actor imp;
	double leafWas;
	void FireDoors(Actor mo)
	{
		if (At())
		{
			int afterLeaves = 0, afterEdges = 0, nowEdges = 0, afterLook = 0;
			for (int k = 0; k < lk.leaf.Size(); k++) if (lk.leafAfter[k]) afterLeaves++;
			for (int i = 0; i < lk.fdCause.Size(); i++)
			{
				if (lk.fdA[i] > 0 && lk.fdB[i] > 0) nowEdges++;
				else if (!lk.fdA[i] && !lk.fdB[i]) afterEdges++;
			}
			for (int i = 0; i < lk.lsSec.Size(); i++) if (th.when.TimeOf(lk.lsSec[i].centerspot) != AjarThen.T_NOW) afterLook++;
			for (int i = 0; i < lk.lpLine.Size(); i++) if (th.when.TimeOf(lk.lpLine[i].v1.p) != AjarThen.T_NOW) afterLook++;
			Check("thirdLeaves", afterLeaves == 4 && lk.fdCause.Size() == 8 && nowEdges == 4 && afterEdges == 4, String.Format("%d leaves AFTER, %d edges (%d NOW, %d joining nothing)", afterLeaves, lk.fdCause.Size(), nowEdges, afterEdges));
			Check("leakNowOnly", afterLook == 0 && lk.CountRegions() == 6 && lk.taken == ExpTaken(true, true), String.Format("%d look parts not NOW, taken %x", afterLook, lk.taken));
			Check("startLeaves", abs(LeafZ(1, 3) - 156) < 0.5 && abs(LeafZ(1, 0) - 156) < 0.5 && LeafSpecial(1, 3) == 0 && LeafSpecial(1, 0) == 0
				&& LeafZ(3, 3) <= 0.5 && LeafSpecial(3, 3) == 12 && abs(LeafZ(4, 3) - 156) < 0.5 && LeafSpecial(4, 3) == 0, Leaves());
			Check("noMonsterUses", !MonsterUse(1, 3) && !MonsterUse(2, 3) && !MonsterUse(3, 3) && !MonsterUse(1, 0));
			// F1 shut THEN: AFTER a Doom door (and the leak: S2, S3 untaken, NOW only)
			flipWant = 0;
			for (int i = 0; i < lk.lsSec.Size(); i++) if (lk.lsRegion[i] == 2 || lk.lsRegion[i] == 3) flipWant++;
			Door(1, 0);
		}
		if (End(70))
		{
			Check("shutThenShutAfter", LeafZ(1, 3) <= 0.5 && LeafSpecial(1, 3) == 12 && LeafZ(1, 0) <= 0.5 && LeafSpecial(1, 0) == 12, Leaves());
			Check("leakFlipNowOnly", lk.taken == ExpTaken(false, true) && lk.flipSectors == flipWant, String.Format("taken %x, flip %d sectors (want %d), %d sides", lk.taken, lk.flipSectors, flipWant, lk.flipSides));
			Pose(mo, 0, 1100 + AY, 270);
			PressUse(mo);
		}
		if (End(40)) Check("useOpensAfter", LeafZ(1, 3) >= 64 && Cause(11).setting == 0, Leaves());
		if (End(260))
		{
			Check("shutsItselfAfter", LeafZ(1, 3) <= 0.5 && LeafSpecial(1, 3) == 12, Leaves());
			// no monster opens it: an imp in S2 AFTER after the player in S1
			mo.player.cheats &= ~CF_NOTARGET;
			imp = Put("DoomImp", 0, 940 + AY, 90);
			Wake(imp, mo);
		}
		if (End(250))
		{
			Check("noMonsterOpensAfter", LeafZ(1, 3) <= 0.5 && imp && imp.pos.y < 1040 + AY, Leaves() .. "; imp " .. (imp ? Where(imp) : "none"));
			if (imp) imp.Destroy();
			mo.player.cheats |= CF_NOTARGET;
			Door(1, 1);
		}
		if (End(70))
		{
			Check("openThenOpenAfter", abs(LeafZ(1, 3) - 156) < 0.5 && LeafSpecial(1, 3) == 0 && lk.taken == ExpTaken(true, true), Leaves());
			Pose(mo, 0, 1100 + AY, 270);
			PressUse(mo);
		}
		if (End(60)) Check("notToBeShutAfter", abs(LeafZ(1, 3) - 156) < 0.5, Leaves());
		// F2 the same, both ways; the leak S3 only
		if (At()) Door(2, 0);
		if (End(70)) { Check("f2ShutAfter", LeafZ(2, 3) <= 0.5 && LeafSpecial(2, 3) == 12 && lk.taken == ExpTaken(true, false), Leaves()); Door(2, 1); }
		if (End(70)) Check("f2OpenAfter", abs(LeafZ(2, 3) - 156) < 0.5 && LeafSpecial(2, 3) == 0 && lk.taken == ExpTaken(true, true), Leaves());
		// F3, a closer (MAP25's D1): THEN a Doom door that sets nothing; AFTER a Doom door
		if (At()) { Pose(mo, 64, 784 + OFF, 0); PressUse(mo); }
		if (End(40)) { Check("closerOpensThenSetsNothing", LeafZ(3, 1) >= 64 && Cause(13).setting == 0 && LeafZ(3, 3) <= 0.5 && LeafSpecial(3, 3) == 12, Leaves()); Pose(mo, 64, 784 + AY, 0); PressUse(mo); }
		if (End(40)) Check("closerAfterADoomDoor", LeafZ(3, 3) >= 64 && !lk.IsTaken(4), Leaves());
		if (End(260)) Check("closerAfterShutsItself", LeafZ(3, 3) <= 0.5, Leaves());
		// F4, held (MAP25's D9): open AFTER, USE does nothing
		if (At()) { Pose(mo, 340, 1824 + AY, 0); PressUse(mo); }
		if (End(60)) Check("heldOpenAfter", abs(LeafZ(4, 3) - 156) < 0.5 && LeafSpecial(4, 3) == 0 && Cause(14).setting == 1, Leaves());
	}

	// === MODE=6: a cause's sector AFTER (the cover over a frame) ==================================================
	double CoverZ() { return CZ(624, 1824 + AY); }       // the cover's ceiling: 0 down (covered), 160 up (clear)
	void Cover(Actor mo)
	{
		if (At())
		{
			Check("coveredAtStart", CoverZ() <= 0.5 && Cause(11).setting == 1, String.Format("cover %.0f", CoverZ()));
			Door(1, 0);
			Check("clearAtOnce", abs(CoverZ() - 160) < 0.5 && LeafZ(1, 1) > 100, String.Format("cover %.0f, THEN's leaf %.0f (on its way)", CoverZ(), LeafZ(1, 1)));
		}
		if (End(70))
		{
			Check("staysClear", abs(CoverZ() - 160) < 0.5 && LeafZ(1, 1) <= 0.5, String.Format("cover %.0f, THEN's leaf %.0f", CoverZ(), LeafZ(1, 1)));
			h.carried = red; red.carried = true; red.Hide();
			Pose(mo, 590, 1824 + AY, 0);
			PressUse(mo);
		}
		if (At())
		{
			Check("frameClearTakesRed", red.frame == F(107) && red.args[0] == 261, h.said);
			PressUse(mo);
		}
		if (At())
		{
			Check("redBack", h.carried == red && !red.frame, h.said);
			Door(1, 1);
			Check("coveredAtOnce", CoverZ() <= 0.5, String.Format("cover %.0f", CoverZ()));
		}
		if (At()) { h.said = ""; PressUse(mo); }
		if (At()) Check("coveredFrameOutOfReach", h.carried == red && !red.frame && !F(107).door, "said: " .. h.said);
	}

	// === MODE=7: the horde, the doors open ======================================================================
	int shotAt, firstAt, firstWho;
	Array<int> wokeAt;
	void Shot(Actor mo)
	{
		let pp = PlayerPawn(mo);
		mo.A_AlertMonsters();                  // what a shot does to Doom's monsters (P_NoiseAlert), from where the player stands
		shotAt = level.maptime;
		mo.A_StartSound("weapons/pistol", CHAN_WEAPON);
	}
	void WatchWake()
	{
		if (wokeAt.Size() != horde.Size()) { wokeAt.Clear(); for (int i = 0; i < horde.Size(); i++) wokeAt.Push(-1); }
		for (int i = 0; i < horde.Size(); i++) if (wokeAt[i] < 0 && Awake(horde[i])) wokeAt[i] = level.maptime;
		if (firstAt < 0)
			for (int i = 0; i < horde.Size(); i++)
			{
				Actor a = horde[i];
				if (!a || a.health <= 0 || (a.pos.xy - (0, 2160 + AY)).Length() > 128) continue;
				firstAt = level.maptime; firstWho = i;
				break;
			}
	}
	string Woke()
	{
		string s = "";
		for (int i = 0; i < horde.Size(); i++) s = s .. String.Format("%s%s S%d %s", i ? ", " : "", horde[i] ? String.Format("%s", horde[i].GetClassName()) : "-", hordeAt[i], wokeAt[i] >= 0 ? String.Format("+%d", wokeAt[i] - shotAt) : "asleep");
		return s;
	}
	void HordeOpen(Actor mo)
	{
		if (At())
		{
			firstAt = -1;
			mo.player.cheats &= ~CF_NOTARGET;
			Settle();
			Check("doorsOpenAfter", abs(LeafZ(1, 3) - 156) < 0.5 && abs(LeafZ(2, 3) - 156) < 0.5 && horde.Size() == 12, Leaves());
			Pose(mo, 0, 2120 + AY, 0);
		}
		if (End(35)) { Check("asleepBeforeTheShot", AwakeIn(1) + AwakeIn(2) + AwakeIn(3) == 0, HordeState()); Shot(mo); }
		if (Seg(70)) WatchWake();
		if (At()) { Check("shotWakesAll", AwakeIn(1) == 4 && AwakeIn(2) == 4 && AwakeIn(3) == 4, HordeState()); Info("woken: " .. Woke()); }
		if (Seg(560)) WatchWake();
		if (At())
		{
			Check("firstReachesTheMouth", firstAt >= 0, firstAt >= 0 ? String.Format("a %s of S%d, %d tics after the shot (%.1f s)", horde[firstWho].GetClassName(), hordeAt[firstWho], firstAt - shotAt, (firstAt - shotAt) / 35.) : "none in 630 tics");
			int near = 0;
			for (int i = 0; i < horde.Size(); i++) if (horde[i] && horde[i].health > 0 && (horde[i].pos.xy - (0, 2160 + AY)).Length() < 512) near++;
			Info(String.Format("after 630 tics %d of 12 within 512 of the mouth; player health %d", near, mo.health));
		}
	}

	// === MODE=8: the horde, the doors shut ======================================================================
	Array<int> crossedAt;
	int doorOpenedAt, doorShutAt, crossedOpen, crossedShut, doorOpens;
	bool wasOpen;
	void HordeShut(Actor mo)
	{
		if (At())
		{
			firstAt = -1;
			mo.player.cheats &= ~CF_NOTARGET;
			Door(1, 0); Door(2, 0);
			Settle();
			Check("doorsShutAfter", LeafZ(1, 3) <= 0.5 && LeafZ(2, 3) <= 0.5 && LeafSpecial(1, 3) == 12, Leaves());
			Pose(mo, 0, 2120 + AY, 0);
		}
		if (End(35)) Shot(mo);
		if (Seg(140)) WatchWake();
		if (At())
		{
			// S1: 3 or 4 (one run in three after main was merged in, 2026-12-02, had 3 of 4 awake at the count); the rule shown is that S2 and S3 sleep
			Check("onlyTheFirstStretchWakes", AwakeIn(1) >= 3 && AwakeIn(2) == 0 && AwakeIn(3) == 0, HordeState());
			Info("woken: " .. Woke());
			// the first stretch dealt with; the player opens F1 AFTER by USE, and shoots through it
			for (int i = 0; i < horde.Size(); i++) if (hordeAt[i] == 1 && horde[i]) horde[i].DamageMobj(null, mo, 1000, 'None');
			Pose(mo, 0, 1100 + AY, 270);
			PressUse(mo);
			for (int i = 0; i < horde.Size(); i++) crossedAt.Push(-1);
			doorOpenedAt = doorShutAt = -1;
		}
		if (End(20)) { Pose(mo, 0, 1480 + AY, 270); Shot(mo); }
		if (Seg(600))
		{
			WatchWake();
			bool open = LeafZ(1, 3) > 56;
			if (open && !wasOpen) { doorOpens++; if (doorOpenedAt < 0) doorOpenedAt = level.maptime; }
			if (!open && wasOpen) doorShutAt = level.maptime;
			wasOpen = open;
			for (int i = 0; i < horde.Size(); i++)
			{
				Actor a = horde[i];
				if (!a || hordeAt[i] != 2 || crossedAt[i] >= 0 || a.pos.y < 1056 + AY) continue;
				crossedAt[i] = level.maptime;
				if (open) crossedOpen++; else crossedShut++;
			}
		}
		if (At())
		{
			string s = "";
			for (int i = 0; i < horde.Size(); i++) if (hordeAt[i] == 2) s = s .. String.Format(" %s %s", horde[i] ? String.Format("%s", horde[i].GetClassName()) : "-", crossedAt[i] >= 0 ? String.Format("crossed +%d", crossedAt[i] - shotAt) : "stayed");
			Check("throughTheOpenDoorCounted", crossedShut == 0, String.Format("%d crossed while open, %d while shut; the door opened %d times, last shut at +%d;%s; %s", crossedOpen, crossedShut, doorOpens, doorShutAt - shotAt, s, HordeState()));
			Check("thirdStretchStillAsleep", AwakeIn(3) == 0, HordeState());
		}
	}

	// === MODE=9: nothing of AFTER's goes THEN ===================================================================
	Array<Actor> chasers;
	void NotThen(Actor mo)
	{
		if (At())
		{
			mo.GiveInventory("RedSkull", 1);         // the Doom door in front of the mouth NOW opened first (as MODE=2)
			Pose(mo, 0, 2050, 90);
			PressUse(mo);
		}
		if (End(100))
		{
			mo.player.cheats &= ~CF_NOTARGET;
			FlagUp(mo);
			Pose(mo, 0, 2000 + AY, 270);
			static const int kinds[] = { 0, 1, 0, 1 };
			for (int k = 0; k < 4; k++) { let a = Put(kinds[k] ? "DoomImp" : "Demon", -96 + 64 * k, 1700 + AY, 90); Wake(a, mo); chasers.Push(a); }
		}
		if (End(20)) Through(mo, 0, 2000 + AY, 90);
		if (End(60)) { Keys(); Check("playerAfterToNow", TimeOf(mo) == AjarThen.T_NOW, Where(mo)); Pose(mo, -300, 1650, 90); }   // out of sight through the mouth
		if (End(250)) { Info("NOW: " .. Count()); Through(mo, -320, 1824, 180); }
		if (End(40)) { Keys(); Check("playerNowToThen", TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Pose(mo, -200, 1824 + OFF, 0); }
		if (End(350))
		{
			int then = 0, now = 0;
			for (int i = 0; i < chasers.Size(); i++) if (chasers[i] && chasers[i].health > 0) { if (TimeOf(chasers[i]) == AjarThen.T_THEN) then++; else if (TimeOf(chasers[i]) == AjarThen.T_NOW) now++; }
			Check("noneGoesThen", then == 0 && now >= 1, Count());
			Check("thePocketsLines", Pocket(), "");
		}
	}
	string Count()
	{
		string s = "";
		for (int i = 0; i < chasers.Size(); i++) s = s .. (chasers[i] ? String.Format("%s%s %s", i ? ", " : "", chasers[i].GetClassName(), Where(chasers[i])) : "gone");
		return s;
	}
	bool Pocket()
	{
		int n = 0, want = Line.ML_BLOCKMONSTERS | Line.ML_BLOCKHITSCAN | Line.ML_BLOCKPROJECTILE | Line.ML_BLOCKSIGHT;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if ((l.flags & want) == want && !(l.flags & Line.ML_BLOCKING) && th.when.TimeOf(l.v1.p) == AjarThen.T_NOW) n++;     // (NOW's: the machine's frame has one AFTER, MODE=12)
		}
		return n == 3;
	}

	// === MODE=10: one time on the automap, of three; a save AFTER, loaded ========================================
	Array<int> kept, secKept;
	transient bool live10;
	bool afterLoad;
	int turnsAtSave, loadedAt;
	override void WorldLoaded(WorldEvent e)
	{
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (e.IsSaveGame || !Testing() || (mode != 10 && mode != 12)) return;
		AjarMapCount.Kept(AjarThen.Find(), kept, secKept);
	}
	bool Only(int t) { return th.when.TimeOf(players[consoleplayer].mo.pos.xy) == t && th.mapShown == t && AjarMapCount.OnlyTime(th.when, t, kept, secKept); }
	string Counts() { return AjarMapCount.Counts(th.when) .. String.Format("; shown %d, turns %d", th.mapShown, th.mapTurns); }
	Inventory nowKey;
	void Automap(Actor mo)
	{
		if (At())
		{
			Info(String.Format("%d lines (%d hidden at the start, %d across times), %d sectors (%d hidden, %d across times)",
				th.lineTime.Size(), th.lineKept, th.lineCross, th.secTime.Size(), th.secKept, th.secCross));
			Check("startOnlyNow", Only(AjarThen.T_NOW), Counts());
			Check("noneAcross", th.lineCross == 0 && th.secCross == 0);
			nowKey = Inventory(Actor.Spawn("RedCard", mo.pos));      // a key NOW where the player starts (then.zs KeysByTime: no flag while another time is shown)
			FlagUp(mo);
			Through(mo, 0, 2110, 90);
		}
		if (End(30)) { Keys(); Check("walkedIntoAfter", TimeOf(mo) == AjarThen.T_AFTER, Where(mo)); Check("afterOnlyAfter", Only(AjarThen.T_AFTER), Counts()); Check("afterNowKeyOff", nowKey && !nowKey.Owner && !nowKey.bSpecial, nowKey ? String.Format("the key NOW special %d", nowKey.bSpecial) : "no key"); Through(mo, 0, 2110 + AY, 90); }
		if (End(30)) { Keys(); Check("backIntoNow", TimeOf(mo) == AjarThen.T_NOW, Where(mo)); Check("backOnlyNow", Only(AjarThen.T_NOW), Counts()); Through(mo, -320, 1824, 180); }
		if (End(30)) { Keys(); Check("intoThen", TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Check("thenOnlyThen", Only(AjarThen.T_THEN), Counts()); }
		// the shots (absolute tics: the cfg's waits)
		if (tic == 100)
		{
			level.allmap = true;
			Pose(mo, 0, 1000, 90);
			Info(String.Format("the middle at t=%d: %s", level.maptime, Where(mo)));
		}
		static const string shotName[] = { "NOW", "THEN", "AFTER", "AFTER textured" };
		static const int shotTime[] = { 0, 1, 3, 3 };
		for (int k = 0; k < 4; k++)
		{
			double y = shotTime[k] == 1 ? OFF : shotTime[k] == 3 ? AY : 0;
			if (tic == 140 + 70 * k) { Pose(mo, 0, 1000 + y, 90); Info(String.Format("shot %d (at about %d): %s, standing %s; %s", k, 165 + 70 * k, shotName[k], Where(mo), Counts())); }
			if (tic == 160 + 70 * k) Check(String.Format("shot%dOnly%s", k, TN(shotTime[k])), Only(shotTime[k]), Counts());
		}
		// a saved game (the cfg saves at about 450 with the player AFTER, the script puts him NOW at 460, the cfg loads
		// at about 470): as saved, AFTER only
		bool loaded = !live10 && tic > 1;
		live10 = true;
		if (tic == 440) { Pose(mo, 0, 1700 + AY, 90); turnsAtSave = th.mapTurns; }
		if (tic == 445) Info(String.Format("to be saved: %s; %s", Where(mo), Counts()));
		if (tic == 460 && !afterLoad) Pose(mo, 0, 1700, 90);
		if (tic == 462 && !afterLoad) Check("movedNowBeforeLoad", Only(AjarThen.T_NOW), Counts());
		if (loaded) { afterLoad = true; loadedAt = tic; Info(String.Format("loaded at %d", tic)); }
		if (afterLoad && tic == loadedAt + 2)
		{
			Check("loadOnlyAfter", TimeOf(mo) == AjarThen.T_AFTER && Only(AjarThen.T_AFTER) && th.mapTurns == turnsAtSave + 1, Counts() .. String.Format("; turns at the save %d", turnsAtSave));
			Check("loadDoorwayOpen", DoorwayOpen() && clocked.frame == F(125), Doorway());
			Console.Printf("AJARTEST afterDone=1 checks=%d failed=%d", checks, fails);
		}
	}

	// === MODE=11: views (tools/smoke_AFTER_11.cfg shoots at 70 n) =============================================
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Settle();
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s; %s", viewN++, what, Doorway()));
	}
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			for (int i = 0; i < horde.Size(); i++) if (horde[i]) horde[i].Deactivate(null);
			View(mo, "the mouth NOW, shut: the Doom door (red lock) in M's north wall", 0, 1900, 90);
		}
		if (Seg(69)) {}
		if (At()) { mo.GiveInventory("RedSkull", 1); Pose(mo, 0, 2050, 90); PressUse(mo); }
		if (Seg(69)) {}
		if (At()) View(mo, "the mouth NOW, shut, from the passage: a blank face", 0, 2100, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the mouth AFTER, shut, from AFTER's passage: a blank face", 0, 2090 + AY, 90);
		if (Seg(69)) {}
		if (At()) { FlagUp(mo); View(mo, "the mouth NOW, open: AFTER's passage and machine room through it", 0, 2090, 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "the mouth AFTER, open: NOW's passage and the open Doom door through it", 0, 2090 + AY, 90);
		if (Seg(69)) {}
		if (At()) View(mo, "M AFTER from the passage, south down the corridor, every door open: the horde", 0, 2070 + AY, 270);
		if (Seg(69)) {}
		if (At()) { Door(1, 0); Door(2, 0); View(mo, "M AFTER, south: F1 shut THEN, a shut door AFTER", 0, 2070 + AY, 270); }
		if (Seg(69)) {}
		if (At()) View(mo, "S1 AFTER at F1, shut", 0, 1200 + AY, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "B AFTER, F1 shut THEN: the frame 107 clear", 470, 1824 + AY, 0);
		if (Seg(69)) {}
		if (At()) { Door(1, 1); Door(2, 1); View(mo, "B AFTER, F1 open THEN: Doom's stone over the frame", 470, 1824 + AY, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "M NOW: the clock frame 105 (the clocked door's shadow), its pocket", -100, 1824, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "M THEN: the clocked door in 125, the flag", -100, 1824 + OFF, 180);
		if (Seg(69)) {}
		if (At()) View(mo, "S2 NOW, south, every door open: Doom's (the leak)", 0, 1000, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "S2 THEN, south", 0, 1000 + OFF, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "S2 AFTER, south", 0, 1000 + AY, 270);
		if (Seg(69)) {}
		if (At()) View(mo, "S2 AFTER, east: R's door (a closer), R", 0, 784 + AY, 0);
		if (Seg(69)) {}
		if (At()) Console.Printf("AJARTEST afterDone=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=12: the machine's frame: THEN 128, its far end AFTER 168, NOW 108 (PLAN.md, "MAP25: the machine is the
	// way AFTER, in one step") ======================================================================================
	const MX = -288;               // the machine's frame's middle (M's south wall, y 1568; its portal line at 1552)
	const MSAVE = 1700;            // the cfg saves at about this tic, loads 20 later
	Array<Actor> mChasers;
	Actor inMouth;
	transient bool live12;
	bool afterLoad12;
	int loaded12At;
	void HangIn(Actor mo, AjarDoor d, int frame)
	{
		AjarDoor was = h.carried;
		if (was != d) { d.carried = true; d.Hide(); }
		h.carried = d;
		h.UseFrame(F(frame), mo);
		if (was != d && was && h.carried != was) h.carried = was;
	}
	bool MachineHung()
	{
		return clocked.frame == F(128) && shadow.frame == F(168) && L(128).getPortalDestination() == L(168) && L(168).getPortalDestination() == L(128);
	}
	string MachineState()
	{
		return String.Format("clocked in %d, its leaf in %d (seen %d); 128 -> %d, 168 -> %d, 108 -> %d; carried %s; said: %s", clocked.frame ? clocked.frame.args[0] : 0,
			shadow.frame ? shadow.frame.args[0] : 0, !shadow.bInvisible, L(128).getPortalDestination() ? L(128).getPortalDestination().GetID(0) : 0,
			L(168).getPortalDestination() ? L(168).getPortalDestination().GetID(0) : 0, L(108).getPortalDestination() ? L(108).getPortalDestination().GetID(0) : 0,
			h.carried ? h.carried.Label() : "nothing", h.said);
	}
	int MCount(int t) { int n = 0; for (int i = 0; i < mChasers.Size(); i++) if (mChasers[i] && mChasers[i].health > 0 && TimeOf(mChasers[i]) == t) n++; return n; }
	int MInPocket()
	{
		int n = 0;
		for (int i = 0; i < mChasers.Size(); i++)
		{
			let a = mChasers[i];
			if (a && a.health > 0 && a.pos.x > -352 && a.pos.x < -224 && a.pos.y > 1552 + AY && a.pos.y < 1616 + AY) n++;
		}
		return n;
	}
	bool AfterPocket()
	{
		int n = 0, want = Line.ML_BLOCKMONSTERS | Line.ML_BLOCKHITSCAN | Line.ML_BLOCKPROJECTILE | Line.ML_BLOCKSIGHT;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if ((l.flags & want) == want && !(l.flags & Line.ML_BLOCKING) && th.when.TimeOf(l.v1.p) == AjarThen.T_AFTER) n++;
		}
		return n == 3;
	}
	void Machine(Actor mo)
	{
		if (At())
		{
			Check("mFrames", F(108) && F(128) && F(168) && F(128).args[4] == 8 && F(168).args[4] == 6 && F(108).args[4] == 0 && h.MachineFrame(F(128)) && h.MachineFarEnd(F(168))
				&& !h.MachineFrame(F(108)) && !h.MachineFarEnd(F(108)) && TimeOf(F(108)) == AjarThen.T_NOW && TimeOf(F(128)) == AjarThen.T_THEN && TimeOf(F(168)) == AjarThen.T_AFTER
				&& !F(148) && !L(148), String.Format("108 %d, 128 %d, 168 %d", F(108) ? F(108).args[4] : -1, F(128) ? F(128).args[4] : -1, F(168) ? F(168).args[4] : -1));
			Check("mAfterPocket", AfterPocket());
			// the clocked door hung THEN in the machine's frame
			Pose(mo, MX, 1608 + OFF, 270);
			HangIn(mo, clocked, 128);
		}
		if (At())
		{
			Check("mHungThenLeafAfter", MachineHung() && !shadow.bInvisible && !h.carried, MachineState());
			Check("mNowFrameEmpty", !F(108).door && !L(108).getPortalDestination() && !F(105).door && !F(125).door, MachineState());
			Check("mNotNowAndThen", !th.Linked() && !st.IsOpen(), String.Format("linked NOW and THEN %d, the doorway open %d", th.Linked(), st.IsOpen()));
			// the frame NOW at the spot takes a colour door as any frame (RED opens on its far side NOW), and gives it back
			Pose(mo, MX, 1608, 270);
			HangIn(mo, red, 108);
		}
		if (At()) { Check("mNowFrameTakesRed", red.frame == F(108) && red.args[0] == 201 && L(108).getPortalDestination() == L(201) && MachineHung() && !F(168).door.IsOld(), MachineState()); PressUse(mo); }
		if (At()) { Check("mNowFrameGivesRedBack", h.carried == red && !F(108).door && MachineHung(), MachineState()); h.carried = null; }
		// seen and shot through, THEN to AFTER: a zombieman AFTER in the pocket
		if (At())
		{
			Pose(mo, MX, 1640 + OFF, 270);
			Trace(mo, 270);
			Check("mSeenThenToAfter", traced >= 1 && tracedTime == AjarThen.T_AFTER, TraceInfo());
			target = Put("ZombieMan", MX, 1596 + AY, 90, true);
			healthWas = target.health;
			mo.LineAttack(270, 1024, 0, 10, 'Hitscan', "BulletPuff");
		}
		if (At())
		{
			Check("mShotThenToAfter", target.health < healthWas, String.Format("%d of %d", target.health, healthWas));
			target.Destroy();
			Pose(mo, MX, 1600 + AY, 270);
			Trace(mo, 270);
			Check("mSeenAfterToThen", traced >= 1 && tracedTime == AjarThen.T_THEN, TraceInfo());
			target = Put("ZombieMan", MX, 1650 + OFF, 270, true);
			healthWas = target.health;
			mo.LineAttack(270, 1024, 0, 10, 'Hitscan', "BulletPuff");
		}
		if (At())
		{
			Check("mShotAfterToThen", target.health < healthWas, String.Format("%d of %d", target.health, healthWas));
			target.Destroy();
			// walked THEN to AFTER, RED in hand
			h.carried = red; red.carried = true; red.Hide();
			Through(mo, MX, 1620 + OFF, 270);
		}
		if (End(40))
		{
			Keys();
			Check("mWalkedThenToAfter", TimeOf(mo) == AjarThen.T_AFTER && mo.pos.y > 1568 + AY && h.carried == red, Where(mo));
			Check("mAutomapAfter", th.mapShown == AjarThen.T_AFTER && Only(AjarThen.T_AFTER), Counts());
			Check("mMusicAfter", th.musicThen == AjarThen.T_NOW, String.Format("musicThen %d", th.musicThen));
			// RED carried THEN to AFTER, hung in 161 AFTER: its far side AFTER
			Pose(mo, 224, 2040 + AY, 90);
			PressUse(mo);
		}
		if (At()) { Check("mRedHungAfter", red.frame == F(161) && red.args[0] == 261 && L(161).getPortalDestination() == L(261), h.said); PressUse(mo); }
		// the leaf AFTER: USE takes nothing down, says the words; again at once: nothing said; at the leaf itself; with RED
		if (At())
		{
			Check("mRedTakenAfter", h.carried == red && !red.frame, h.said);
			Pose(mo, MX, 1608 + AY, 270);
			h.said = "";
			h.carried = null;
			PressUse(mo);
		}
		if (At()) { Check("mLeafAfterNotTaken", MachineHung() && !h.carried && h.said == AjarHandler.MACHINE_HOLDS && h.machineRefused == 1, MachineState()); h.said = ""; PressUse(mo); }
		if (At()) { Check("mLeafAfterQuietAgain", MachineHung() && !h.carried && h.said == "" && h.machineRefused == 2, MachineState()); shadow.Used(mo); }
		if (At()) { Check("mLeafItselfNotTaken", MachineHung() && !h.carried && h.said == "" && h.machineRefused == 3, MachineState()); h.carried = red; PressUse(mo); }
		if (At()) { Check("mLeafAfterNoSwap", MachineHung() && h.carried == red && !red.frame && h.machineRefused == 4, MachineState()); }
		if (End(MACHINE_QUIET_TICS + 2)) { h.said = ""; PressUse(mo); }
		if (At()) Check("mLeafAfterWordsAgain", MachineHung() && h.carried == red && h.said == AjarHandler.MACHINE_HOLDS, MachineState());
		// back THEN through the machine, RED in hand
		if (At()) Through(mo, MX, 1600 + AY, 270);
		if (End(40))
		{
			Keys();
			Check("mWalkedAfterToThen", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y > 1568 + OFF && h.carried == red, Where(mo));
			Check("mAutomapThen", th.mapShown == AjarThen.T_THEN && Only(AjarThen.T_THEN), Counts());
			Pose(mo, 224, 2040 + OFF, 90);
			PressUse(mo);
		}
		if (At()) { Check("mRedHungThen", red.frame == F(121) && red.args[0] == 221, h.said); PressUse(mo); }
		// a colour door refused THEN at the machine's frame (the clocked door's alone)
		if (At())
		{
			Check("mRedTakenThen", h.carried == red && !red.frame, h.said);
			HangIn(mo, red, 128);
		}
		if (At()) { Check("mMachineTakesOnlyTheClocked", h.carried == red && MachineHung() && h.said.IndexOf("only the clocked door") >= 0, MachineState()); h.carried = null; }
		// nothing of AFTER's goes THEN: two demons and two imps chase the player AFTER to the leaf; he goes THEN
		if (At())
		{
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, MX, 1600 + AY, 90);
			static const int kinds[] = { 0, 1, 0, 1 };
			for (int k = 0; k < 4; k++) { let a = Put(kinds[k] ? "DoomImp" : "Demon", -96 + 64 * k, 1760 + AY, 270); Wake(a, mo); mChasers.Push(a); }
		}
		if (End(30)) Through(mo, MX, 1600 + AY, 270);
		if (End(40)) { Keys(); Check("mChasedThen", TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Pose(mo, 200, 1700 + OFF, 0); }
		if (End(350))
		{
			Check("mNoneGoesThen", MCount(AjarThen.T_THEN) == 0 && MCount(AjarThen.T_AFTER) >= 1 && MInPocket() == 0, String.Format("THEN %d, AFTER %d, in the pocket %d", MCount(AjarThen.T_THEN), MCount(AjarThen.T_AFTER), MInPocket()));
			for (int i = 0; i < mChasers.Size(); i++) if (mChasers[i]) mChasers[i].Destroy();
			mo.player.cheats |= CF_NOTARGET;
			// a zombieman AFTER in the mouth, across the portal line; the door taken down THEN
			inMouth = Put("ZombieMan", MX, 1560 + AY, 90, true);
			healthWas = inMouth ? inMouth.health : 0;
			Pose(mo, MX, 1608 + OFF, 270);
		}
		if (End(5)) { Info("in the mouth: " .. Where(inMouth)); h.said = ""; PressUse(mo); }
		if (At())
		{
			int solid = Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING;
			Check("mDownThenBothGone", !clocked.frame && !shadow.frame && h.carried == clocked && shadow.bInvisible && !L(128).getPortalDestination() && !L(168).getPortalDestination()
				&& (L(168).flags & solid) == solid && (L(128).flags & solid) == solid, MachineState());
			Check("mMouthClear", inMouth && inMouth.health == healthWas && TimeOf(inMouth) == AjarThen.T_AFTER && inMouth.pos.y - inMouth.radius > 1552 + AY && h.machineCleared == 1,
				Where(inMouth) .. String.Format(" cleared %d", h.machineCleared));
			// (a step north inside the pocket, clear of its line at 1616)
			bool moved = inMouth.TryMove((MX, 1590 + AY), false);
			Check("mMouthNotStuck", moved && abs(inMouth.pos.y - (1590 + AY)) < 1, Where(inMouth));
			inMouth.Destroy();
			// the clocked door NOW at 108: no other time there
			Pose(mo, MX, 1608, 270);
			h.said = "";
			PressUse(mo);
		}
		if (At()) { Check("mNowFrameRefusesTheClocked", h.carried == clocked && !F(108).door && !F(128).door && h.said.IndexOf("no other time") >= 0, MachineState()); Pose(mo, 224, 2040, 90); PressUse(mo); }
		// any other frame: NOW and THEN, as ever
		if (At()) { Check("mOtherFrameNowAndThen", clocked.frame == F(101) && shadow.frame == F(121) && !F(161).door && th.Linked(), MachineState()); PressUse(mo); }
		if (At()) { Check("mOtherFrameDown", h.carried == clocked && !F(121).door, MachineState()); Pose(mo, -340, 1824 + OFF, 180); PressUse(mo); }
		if (At()) { Check("mClockFrameNowAndThen", clocked.frame == F(125) && shadow.frame == F(105) && st.Flag(), MachineState()); PressUse(mo); }
		if (At()) { Check("mClockFrameDown", h.carried == clocked && !F(105).door, MachineState()); h.carried = null; }
		// a save AFTER with the door in the machine (absolute tics: the cfg saves at about MSAVE, loads 20 later)
		bool loaded = !live12 && tic > 1;
		live12 = true;
		if (tic == MSAVE - 20) { Check("mInTimeForTheSave", cur < MSAVE - 20, String.Format("the checks end at %d", cur)); HangIn(mo, clocked, 128); }
		if (tic == MSAVE - 10) { Pose(mo, MX, 1700 + AY, 90); Info(String.Format("to be saved: %s; %s", Where(mo), MachineState())); }
		if (tic == MSAVE + 10 && !afterLoad12) { Pose(mo, 0, 1700, 90); Check("mMovedNowBeforeLoad", TimeOf(mo) == AjarThen.T_NOW, Where(mo)); }
		if (loaded) { afterLoad12 = true; loaded12At = tic; Info(String.Format("loaded at %d", tic)); }
		if (afterLoad12 && tic == loaded12At + 2)
		{
			Check("mLoadedAfterInTheMachine", TimeOf(mo) == AjarThen.T_AFTER && MachineHung() && !shadow.bInvisible && th.mapShown == AjarThen.T_AFTER && Only(AjarThen.T_AFTER), MachineState() .. "; " .. Where(mo));
			Console.Printf("AJARTEST afterDone=1 checks=%d failed=%d", checks, fails);
		}
	}
	const MACHINE_QUIET_TICS = 350;
}
