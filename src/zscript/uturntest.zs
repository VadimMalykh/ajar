// The return wall lab's tests (map UTURN: tools/map_uturn.py; the lever and the words uturn.zs; rule N, a shot through
// a door spares nobody, is the game's: ajar.zs AjarShotWatch; PLAN.md, "The return wall lab (built 2026-12-09)" and
// "Rule N: a shot through a door spares nobody").
//   MAP=UTURN MODE=n tools/smoke.sh (TIMEOUT 400 or more)
//   1  views (screenshots, tools/smoke_UTURN_1.cfg: one at 50 + 70 n, the automap last), then the self-sight survey:
//      from every 32 of the hall, every level ray through either leaf of the pair, where it comes back past the eye
//   2  the half-turn measured: the player walked into 111; the player's rocket, plasma, BFG ball and bullet into 111 at
//      its middle, its inner edge and 30 degrees, the pair in 111/112 (close) and 111/113 (wide): where each comes out,
//      its heading, the displacement against 2 |M - e| cos(angle from the normal); his own rocket, plasma and BFG ball
//      in their way back (fired, and made by hand at speeds 10, 20 and 25), each with the jump it made at the pair; the
//      monsters' missiles in their way back; the same missiles flown at him with no door between; bullets
//   3  theirs: imp, mancubus, arachnotron, revenant, cyberdemon, zombieman, a lost soul charging, from 600 in line with
//      111's inner half: the firer stepped into its own way back, one of its kind on the way back, one of another; the
//      revenant's tracer homing; a demon after the player through 111; a demon with him in plain sight
//   4  the fight counted (ajar_uturn_case = 10 case + run: case 0 no leaf, 1 the pair in 111/112; the run shifts the
//      start of his steps by 9 tics): 60 seconds from the lever
//   5  the walk: TEAL's loose leaf into 111, the target shot through it, the steel door, RED, the brass frame, the end
// Ids: frames 111, 112, 113 (the return wall), 114 (the booth; TEAL hung there from the start), 190 the brass frame;
// RED's far side 201; the cell's steel door tag 1 (x -16..0, y 832..896), the company's shutter tag 2.

class UturnDummy : Actor
{
	int hits, dmg;
	Default
	{
		Radius 16;
		Height 56;
		Health 100000;
		Mass 100000;
		+SHOOTABLE +SOLID +NOBLOOD +DONTTHRUST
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
		dmg += damage;
		return 0;
	}
}

class UturnTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

// a missile as the test saw it, tic by tic (the first look is at the tic after its birth: its heading is set by then)
class UturnShot play
{
	Actor mo, firer;
	bool seen, crossed, ended;
	Vector3 from, last, outPos, endPos, aimAt;
	double heading, lastAng, outAng;
	int born, crossAt;
	double jump, speed;         // the step it made through the pair, and its speed then (AjarShotWatch's old test: 1.5 speed + 48)
	Actor hit;                  // the first thing it hurt
	int hitDmg, hits;
}

class UturnTest : EventHandler
{
	const WALKKEY = 0x1900;
	const PORTAL_Y = 1168;      // the frames' portal lines (16 behind the wall's face, y 1152)
	const FACE_Y = 1152;
	const HOME = 190;
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	UturnRule r;
	AjarDoor tealHung, tealLoose, red;
	AjarDoor leaf[2];
	Array<Actor> made, company;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "UTURN"; }
	Array<int> cutStart, cutLen;
	int segStart;
	bool Seg(int n)
	{
		int k = cutStart.Find(cur);
		if (k < cutStart.Size()) n = cutLen[k];
		bool now = tic >= cur && tic < cur + n;
		if (now) { tt = tic - cur; segStart = cur; }
		cur += n;
		return now;
	}
	void Cut() { if (cutStart.Find(segStart) == cutStart.Size()) { cutStart.Push(segStart); cutLen.Push(tt + 1); } }
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails); summary = what; }

	// --- places ---------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	double MidX(int id) { Vector2 m = Mouth(id); return m.x; }
	string RegionAt(Vector2 p)
	{
		if (p.x >= 536 && p.x <= 616 && p.y >= 1040 && p.y <= 1216) return "booth";
		if (p.x >= 0 && p.x <= 640 && p.y >= 256 && p.y <= 1216) return "hall";
		if (p.x >= 0 && p.x <= 640 && p.y >= 0 && p.y < 256) return "company";
		if (p.x >= -272 && p.x < 0 && p.y >= 768 && p.y <= 960) return "cell";
		if (p.x >= -832 && p.x <= -384 && p.y >= 416 && p.y <= 672) return "night";
		if (p.x >= -704 && p.x < 0 && p.y >= 320 && p.y < 416) return "corridor";
		return "?";
	}
	string Region(Actor a) { return a ? RegionAt(a.pos.xy) : "gone"; }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) facing %.1f", Region(a), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	string Who(Actor a, Actor firer = null)
	{
		if (!a) return "none";
		if (a == firer) return "its firer";
		if (a.player) return "the player";
		if (a is "AjarLure") return "a lure";
		return a.GetClassName();
	}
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
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }

	// --- the player's controls ------------------------------------------------------------------------------------
	int fwd, sideKey;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; sideKey = s; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; fwd = 0; sideKey = 0; mo.vel.xy = (0, 0); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = d.Length() < 32 ? 0x800 : WALKKEY; }
		}
		if (!(fwd || btn || sideKey)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = sideKey;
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
	void Put(AjarDoor d, int id)
	{
		if (h.carried == d) h.carried = null;
		if (d.frame) h.Unhang(d.frame);
		h.Hang(d, F(id));
	}
	void Lean(AjarDoor d, double x, double y, double ang = 0)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
	}
	// the ORANGE pair in frames a and b (0: both leaning on the west wall, as the level has them)
	void Orange(int a, int b)
	{
		if (!a) { Lean(leaf[0], 28, 760); Lean(leaf[1], 28, 840); return; }
		Lean(leaf[0], 28, 760);
		Lean(leaf[1], 28, 840);
		Put(leaf[0], a);
		Put(leaf[1], b);
	}
	bool Fire(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !pp.player.ReadyWeapon || !(pp.player.WeaponState & WF_WEAPONREADY)) return false;
		pp.FireWeapon(null);
		return true;
	}

	Actor Make(class<Actor> cls, double x, double y, double ang = 0, double z = -1)
	{
		Actor a = Actor.Spawn(cls, (x, y, z >= 0 ? z : FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		made.Push(a);
		return a;
	}
	void ClearMade()
	{
		for (int i = 0; i < made.Size(); i++) if (made[i]) { made[i].ClearCounters(); made[i].Destroy(); }
		made.Clear();
		// and whatever is still flying
		for (int i = 0; i < recs.Size(); i++) if (recs[i].mo && recs[i].mo.bMissile) recs[i].mo.Destroy();
		let pi = ThinkerIterator.Create("BulletPuff");
		Actor pf;
		while (pf = Actor(pi.Next())) pf.Destroy();
	}
	static void Freeze(Actor a)
	{
		if (!a) return;
		let si = a.FindInventory("AjarSense");
		if (si) si.Destroy();
		a.target = null;
		a.tics = -1;
		a.vel = (0, 0, 0);
	}
	void ClearCompany() { for (int i = 0; i < company.Size(); i++) if (company[i]) { company[i].ClearCounters(); company[i].Destroy(); } company.Clear(); }

	// --- what happens: missiles, damage, deaths -------------------------------------------------------------------
	Array<UturnShot> recs;
	UturnShot RecOf(Actor a) { for (int i = 0; i < recs.Size(); i++) if (recs[i].mo == a) return recs[i]; return null; }
	// (the engine tells of a thing spawned by a script only after the script is through: the test records its own at once)
	UturnShot Track(Actor a)
	{
		if (!a) return null;
		let s = RecOf(a);
		if (s) return s;
		s = new("UturnShot");
		s.mo = a;
		s.firer = a.target;
		s.born = level.maptime;
		recs.Push(s);
		return s;
	}
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.bMissile) return;
		Track(e.Thing);
	}
	void Watch()
	{
		for (int i = 0; i < recs.Size(); i++)
		{
			let s = recs[i];
			if (s.ended) continue;
			if (!s.mo || !s.mo.bMissile) { s.ended = true; s.endPos = s.mo ? s.mo.pos : s.last; continue; }
			double ang = VectorAngle(s.mo.vel.x, s.mo.vel.y);
			if (!s.seen)
			{
				s.seen = true;
				s.from = s.mo.pos;
				s.heading = ang;
				if (players[consoleplayer].mo) s.aimAt = players[consoleplayer].mo.pos;
			}
			else if (!s.crossed && ((abs(Actor.DeltaAngle(ang, s.lastAng)) > 30 && s.mo.vel.xy.Length() > 0.5)
				|| (s.mo.pos.xy - s.last.xy).Length() > s.mo.vel.Length() + 16))
			{
				s.crossed = true;
				s.crossAt = level.maptime;
				s.jump = (s.mo.pos.xy - s.last.xy).Length();
				s.speed = s.mo.vel.xy.Length();
				s.outPos = s.mo.pos;
				s.outAng = ang;
			}
			s.last = s.mo.pos;
			s.lastAng = ang;
		}
	}
	// damage: every event kept
	Array<Actor> hurtThing, hurtSrc, hurtInf;
	Array<int> hurtDmg, hurtTic;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing) return;
		hurtThing.Push(e.Thing);
		hurtSrc.Push(e.DamageSource);
		hurtInf.Push(e.Inflictor);
		hurtDmg.Push(e.Damage);
		hurtTic.Push(level.maptime);
		let s = RecOf(e.Inflictor);
		if (s)
		{
			if (!s.hit) { s.hit = e.Thing; s.hitDmg = e.Damage; }
			s.hits++;
		}
		if (mode == 4 && (e.Thing.player || company.Find(e.Thing) < company.Size())) FightHurt(e);
	}
	void ClearHurt() { hurtThing.Clear(); hurtSrc.Clear(); hurtInf.Clear(); hurtDmg.Clear(); hurtTic.Clear(); }
	// what hurt `a` since the last ClearHurt: events and damage, and by what (inflictor/source)
	int HurtCount(Actor a, out int dmg, out string by)
	{
		int n = 0;
		dmg = 0;
		by = "";
		for (int i = 0; i < hurtThing.Size(); i++)
		{
			if (hurtThing[i] != a) continue;
			n++;
			dmg += hurtDmg[i];
			by = by .. String.Format("%s%s/%s %d", by != "" ? ", " : "", hurtInf[i] ? hurtInf[i].GetClassName() : 'none', hurtSrc[i] ? hurtSrc[i].GetClassName() : 'none', hurtDmg[i]);
		}
		return n;
	}
	int kills;
	override void WorldThingDied(WorldEvent e)
	{
		if (!Testing() || !e.Thing) return;
		if (mode == 4 && company.Find(e.Thing) < company.Size()) kills++;
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("UturnTestDone")) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			r = UturnRule.Get();
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			int o = 0;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsPair() && d.args[1] == 8) { if (d.frame) tealHung = d; else tealLoose = d; }
				else if (d.IsPair() && o < 2) leaf[o++] = d;
				else if (d.args[1] == 1) red = d;
			}
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && a.health > 0) company.Push(a);
			mo.player.cheats |= mode == 2 || mode == 4 ? CF_BUDDHA : CF_GODMODE;
			if (mode == 1 || mode == 3) mo.player.cheats |= CF_NOTARGET;
			Info("start " .. Where(mo) .. String.Format("; TEAL in %d, loose at (%.0f,%.0f); ORANGE %d, %d; RED %d; %d in the company",
				tealHung && tealHung.frame ? tealHung.frame.args[0] : 0, tealLoose ? tealLoose.pos.x : 0, tealLoose ? tealLoose.pos.y : 0,
				leaf[0] != null, leaf[1] != null, red != null, company.Size()));
			if (mode == 2 || mode == 3) ClearCompany();
		}
		Watch();
		cur = 2;
		if (mode == 1) Views(mo);
		else if (mode == 2) HalfTurn(mo);
		else if (mode == 3) Theirs(mo);
		else if (mode == 4) TheFight(mo);
		else if (mode == 5) TheWalk(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("UturnTestDone"))) return;
		if (mode == 5)
		{
			Check("levelEnds", h.wayOutBuilt, String.Format("at tic %d, next %s", tic, e.NextMap));
			Done("walk");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("UturnTestDone", 1);
	}

	// === MODE=1: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	const NVIEWS = 17;
	// The least distance (across the floor) at which a level ray from p, through either leaf of a pair hung in f1 and
	// f2, comes back past p: under 16 (the player's radius) the ray would meet his own body, and he sees himself.
	// 1e9 when no ray comes back past p. Rays every 0.25 degrees across both mouths; the engine's own trace.
	int selfRays;
	double SelfMiss(Actor mo, Vector2 p, int f1, int f2)
	{
		mo.SetOrigin((p, FloorAt(p)), false);
		double best = 1e9;
		for (int k = 0; k < 2; k++)
		{
			Line l = L(k ? f2 : f1);
			double x1 = min(l.v1.p.x, l.v2.p.x), x2 = max(l.v1.p.x, l.v2.p.x);
			double a1 = VectorAngle(x1 - p.x, FACE_Y - p.y), a2 = VectorAngle(x2 - p.x, FACE_Y - p.y);
			for (double ang = a2 - 1; ang <= a1 + 1; ang += 0.25)
			{
				FLineTraceData d;
				mo.LineTrace(ang, 4096, 0, TRF_THRUACTORS, 41, 0, 0, d);
				if (d.NumPortals < 1) continue;
				selfRays++;
				Vector2 dir = d.HitDir.xy;
				if (dir.Length() < 0.001) continue;
				dir = dir.Unit();
				Vector2 w = p - d.HitLocation.xy;
				if ((w dot dir) > 0) continue;
				double dist = abs(w.x * dir.y - w.y * dir.x);
				if (dist < best) best = dist;
			}
		}
		return best;
	}
	void View(Actor mo, int n, double x, double y, double ang, string what, int f1 = 0, int f2 = 0)
	{
		if (tic == 20 + 70 * n)
		{
			string self = "";
			if (f1)
			{
				double m = SelfMiss(mo, (x, y), f1, f2);
				self = String.Format("; the nearest ray back past him through %d/%d: %.2f", f1, f2, m);
			}
			Pose(mo, x, y, ang);
			Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang) .. self);
		}
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; " .. SaidNow());
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void FreezeCompany() { for (int i = 0; i < company.Size(); i++) if (company[i]) Freeze(company[i]); }
	// the survey: rows of y, one a tic, both settings
	double surveyBest[2];
	Vector2 surveyAt[2];
	int surveyN[2];
	void Survey(Actor mo, int k, int row)
	{
		int f2 = k ? 113 : 112;
		double y = 272 + 32 * row;
		for (double x = 16; x <= 624; x += 32)
		{
			if (x >= 520 && y >= 1032) continue;           // (the booth)
			double m = SelfMiss(mo, (x, y), 111, f2);
			surveyN[k]++;
			if (m < surveyBest[k]) { surveyBest[k] = m; surveyAt[k] = (x, y); }
		}
	}
	void Views(Actor mo)
	{
		FreezeCompany();
		double s45 = 200 / sqrt(2);
		View(mo, 0, 320, 640, 90, "the return wall from the start: 111, 112, 113 empty; the booth, TEAL in 114");
		if (Set(1)) { Orange(111, 112); Check("viewPairClose", LinkedTo(111, 112) && LinkedTo(112, 111), SaidNow()); }
		View(mo, 1, 208, FACE_Y - 96, 90, "ORANGE in 111 and 112: straight in front of 111 at 96", 111, 112);
		View(mo, 2, 208, FACE_Y - 320, 90, "... straight in front of 111 at 320", 111, 112);
		View(mo, 3, 208 - s45, FACE_Y - s45, 45, "... from 45 degrees west of 111, 200 from its middle", 111, 112);
		View(mo, 4, 208 + s45, FACE_Y - s45, 135, "... from 45 degrees east of 111 (across the pier), 200 from its middle", 111, 112);
		if (Set(5)) { Orange(111, 113); Check("viewPairWide", LinkedTo(111, 113) && LinkedTo(113, 111) && !LinkedTo(112, 111), SaidNow()); }
		View(mo, 5, 208, FACE_Y - 96, 90, "ORANGE in 111 and 113: straight in front of 111 at 96", 111, 113);
		View(mo, 6, 208, FACE_Y - 320, 90, "... straight in front of 111 at 320", 111, 113);
		View(mo, 7, 208 - s45, FACE_Y - s45, 45, "... from 45 degrees west of 111", 111, 113);
		View(mo, 8, 208 + s45, FACE_Y - s45, 135, "... from 45 degrees east of 111 (towards 113)", 111, 113);
		if (Set(9)) Orange(0, 0);
		View(mo, 9, 576, 880, 90, "the booth through its glass: the target, TEAL hung in 114 (shut: its twin leans)");
		if (Set(10)) { Put(tealLoose, 111); Check("viewTealIn111", LinkedTo(111, 114) && LinkedTo(114, 111), SaidNow()); }
		View(mo, 10, 208, FACE_Y - 200, 90, "TEAL in 111 and 114: 111 from 200, the booth seen from inside, the target's face", 111, 114);
		View(mo, 11, 480, 640, 0, "the lever THE COMPANY (east wall)");
		if (Set(12)) { Lean(tealLoose, 612, 800, 180); r.Lever(1, mo); }
		View(mo, 12, 160, 640, 180, "the west wall, plain (the lab's lever for its own rule N is gone)");
		View(mo, 13, 320, 1000, 270, "the hall from the north, the company's shutter open (all held still)");
		View(mo, 14, 320, 640, 270, "the company from the start");
		if (Set(15)) Orange(111, 112);
		View(mo, 15, 236, FACE_Y - 160, 90, "ORANGE in 111 and 112: in line with 111's inner edge (x 236), 160 from the wall", 111, 112);
		View(mo, 16, 240, FACE_Y - 480, 90, "... in line with the pier's edge (x 240), 480 from the wall", 111, 112);
		if (tic == 20 + 70 * NVIEWS) mo.GiveInventory("Allmap", 1);
		View(mo, NVIEWS, 320, 640, 90, "the automap (the cfg opens it)");
		// the self-sight survey, after the last picture
		int s0 = 60 + 70 * NVIEWS;
		if (tic == s0) { Orange(111, 112); surveyBest[0] = surveyBest[1] = 1e9; selfRays = 0; }
		if (tic > s0 && tic <= s0 + 28) Survey(mo, 0, tic - s0 - 1);
		if (tic == s0 + 29) Orange(111, 113);
		if (tic > s0 + 29 && tic <= s0 + 57) Survey(mo, 1, tic - s0 - 30);
		if (tic == s0 + 58)
		{
			for (int k = 0; k < 2; k++)
				Check(k ? "selfNeverSeenWide" : "selfNeverSeenClose", surveyBest[k] >= 15.99,
					String.Format("%d places in the hall, every 32; the nearest a ray comes back past the eye: %.2f, at (%.0f,%.0f)",
					surveyN[k], surveyBest[k], surveyAt[k].x, surveyAt[k].y));
			Info(String.Format("survey: %d rays went through the pair and came back", selfRays));
			Done("views");
		}
	}

	// === MODE=2: the half-turn measured ===============================================================================
	// The setting: the pair's frames, M (the middle between their portal lines' middles), across.
	int setA, setB;
	double MX() { return (MidX(setA) + MidX(setB)) / 2; }
	string SetName() { return setB == 112 ? "close" : "wide"; }
	// the player walked into 111
	Vector3 was;
	double wasSpeed, inAng;
	bool through;
	void WalkIn(Actor mo, int a, int b)
	{
		if (At())
		{
			setA = a; setB = b;
			Orange(a, b);
			Pose(mo, MidX(a), FACE_Y - 240, 90);
			Keys(WALKKEY);
			through = false;
		}
		if (Seg(70))
		{
			if (!through && (mo.pos.xy - was.xy).Length() > 40 && tt > 0)
			{
				through = true;
				double outX = 2 * MX() - MidX(a);
				Check(String.Format("walkedThrough%s", SetName()), abs(mo.pos.x - outX) < 2 && abs(Actor.DeltaAngle(mo.angle, 270)) < 0.5
					&& abs(mo.vel.xy.Length() - wasSpeed) < 1 && mo.vel.y < 0,
					String.Format("before (%.1f,%.1f) facing %.1f at %.2f a tic; after (%.1f,%.1f) facing %.1f, velocity (%.2f,%.2f) = %.2f a tic; M.x %.0f, the half-turn of x %.0f is %.0f",
					was.x, was.y, inAng, wasSpeed, mo.pos.x, mo.pos.y, mo.angle, mo.vel.x, mo.vel.y, mo.vel.xy.Length(), MX(), MidX(a), outX));
				Keys();
			}
			was = mo.pos;
			wasSpeed = mo.vel.xy.Length();
			inAng = mo.angle;
			if (tt == 69) { if (!through) Check(String.Format("walkedThrough%s", SetName()), false, Where(mo)); Keys(); mo.vel = (0, 0, 0); }
		}
	}

	// one shot of the player's: a missile (cls) or a bullet (cls null), from `p` heading `ang` (level)
	UturnShot shot;
	UturnDummy dummy;
	int stepIn;                 // 1: the player steps into the shot's way back once it has crossed
	bool stepped;
	FLineTraceData trace;
	double Disp(Vector2 p0, Vector2 p1, double ang1) { Vector2 d = Actor.AngleToVector(ang1, 1); Vector2 w = p0 - p1; return abs(w.x * d.y - w.y * d.x); }
	// where the line from p heading ang meets the portal lines' y, and its angle from the wall's normal
	double CrossX(Vector2 p, double ang) { Vector2 d = Actor.AngleToVector(ang, 1); return p.x + d.x * (PORTAL_Y - p.y) / d.y; }
	void Shoot(Actor mo, string name, class<Actor> cls, Vector2 p, double ang, int step = 0, double dummyX = 0, double dummyY = 0, int n = 80)
	{
		if (At())
		{
			ClearMade();
			Pose(mo, p.x, p.y, ang);
			mo.health = mo.player.health = 100;
			ClearHurt();
			shot = null;
			stepIn = step;
			stepped = false;
			dummy = dummyX ? UturnDummy(Make("UturnDummy", dummyX, dummyY, 270)) : null;
		}
		if (At())
		{
			if (cls)
			{
				Actor m;
				if (name.IndexOf("Spawned") < 0) m = mo.SpawnPlayerMissile(cls, ang, noautoaim: true);
				else
				{
					// spawned by hand, its firer him (as a monster's shot is made below, MODE 3)
					m = Actor.Spawn(cls, (mo.pos.xy + Actor.AngleToVector(ang, 24), mo.pos.z + 32));
					m.target = mo;
					m.angle = ang;
					m.Vel3DFromAngle(name.IndexOf("At10") >= 0 ? 10 : name.IndexOf("At20") >= 0 ? 20 : name.IndexOf("At25") >= 0 ? 25 : m.Speed, ang, 0);
				}
				shot = Track(m);
				if (step == 2) Pose(mo, 2 * MX() - p.x, p.y, 90);        // waiting on its way back before it is fired
			}
			else
			{
				mo.LineTrace(ang, 8192, 0, TRF_THRUACTORS, 32, 0, 0, trace);
				mo.LineAttack(ang, 8192, 0, 10, 'Hitscan', "BulletPuff");
			}
		}
		if (Seg(cls ? n : 3))
		{
			if (shot && shot.crossed && stepIn && !stepped)
			{
				// onto its way back, 200 in front of the wall, facing it
				stepped = true;
				Vector2 d = Actor.AngleToVector(shot.outAng, 1);
				double k = (FACE_Y - 200 - shot.outPos.y) / d.y;
				Pose(mo, shot.outPos.x + d.x * k, FACE_Y - 200, 90);
				mo.health = mo.player.health = 100;
			}
			if (tt == (cls ? n : 3) - 1) ShotResult(mo, name, cls, p, ang);
		}
	}
	void ShotResult(Actor mo, string name, class<Actor> cls, Vector2 p, double ang)
	{
		double e = CrossX(p, ang), phi = abs(ang - 90), m = MX();
		double want = 2 * abs(m - e) * cos(phi);
		int n, dmg;
		string by;
		n = HurtCount(mo, dmg, by);
		string hurt = n ? String.Format("the player hurt %d times, %d (%s)", n, dmg, by) : "the player not hurt";
		if (dummy) hurt = hurt .. String.Format("; the dummy hit %d times", dummy.hits);
		if (!cls)
		{
			bool back = trace.NumPortals >= 1;
			Vector2 dir = trace.HitDir.xy.Unit();
			double outAng = VectorAngle(dir.x, dir.y);
			double disp = back ? Disp(p, trace.HitLocation.xy, outAng) : -1;
			Check(name, back && abs(disp - want) < 0.5 && abs(Actor.DeltaAngle(outAng, ang + 180)) < 0.1 && !n,
				String.Format("%s: the bullet into %d at x %.1f (%.0f from the normal), %d portal(s), ends at (%.1f,%.1f) %s, heading %.2f; displacement %.2f, 2|M-e|cos = %.2f; %s",
				SetName(), setA, e, phi, trace.NumPortals, trace.HitLocation.x, trace.HitLocation.y,
				trace.HitLocation.y < FACE_Y ? "(back in the room)" : "(in a recess: it never comes back into the room)", outAng, disp, want, hurt));
			return;
		}
		if (!shot) { Check(name, false, "no missile"); return; }
		string ends = shot.ended ? String.Format("burst at (%.1f,%.1f) %s", shot.endPos.x, shot.endPos.y, RegionAt(shot.endPos.xy)) : "still flying";
		string hit = shot.hit ? String.Format("; it hit %s for %d (%d hits)", Who(shot.hit, mo), shot.hitDmg, shot.hits) : "";
		if (!shot.crossed)
		{
			Info(String.Format("%s %s: fired at x %.1f into %d, did not come back: %s%s; %s", name, SetName(), e, setA, ends, hit, hurt));
			if (name.IndexOf("SteppedInto") >= 0 || name.IndexOf("Waiting") >= 0) Check(name, false, "it did not come back");
			return;
		}
		double disp = Disp(shot.from.xy, shot.outPos.xy, shot.outAng);
		Info(String.Format("%s %s: in at (%.1f,%.1f) heading %.2f, e %.1f (%.0f from the normal); out at (%.1f,%.1f) heading %.2f, tic %d after it was fired; displacement %.2f, 2|M-e|cos = %.2f (M.x %.0f); its jump at the pair %.1f, speed %.1f (the old test asked over %.1f); %s%s; %s",
			name, SetName(), shot.from.x, shot.from.y, shot.heading, e, phi, shot.outPos.x, shot.outPos.y, shot.outAng,
			shot.crossAt - shot.born, disp, want, m, shot.jump, shot.speed, shot.speed * 1.5 + 48, ends, hit, hurt));
		bool hitHim = shot.hit == mo;
		if (name.IndexOf("SteppedInto") >= 0 || name.IndexOf("Waiting") >= 0)
			Check(name, hitHim, String.Format("rule N: its own shot, back through the pair, hits him: %s", hitHim ? String.Format("hit for %d", shot.hitDmg) : "not hit"));
		else if (name.IndexOf("Still") >= 0) Check(name, !hitHim, "standing where he fired, its way back passes him");
		else Check(name, abs(disp - want) < 1 && abs(Actor.DeltaAngle(shot.outAng, shot.heading + 180)) < 0.1);
	}
	void HalfTurn(Actor mo)
	{
		static const string kinds[] = { "Rocket", "PlasmaBall", "BFGBall" };
		static const double radii[] = { 11, 13, 13 };
		for (int k = 0; k < 2; k++)
		{
			int b = k ? 113 : 112;
			WalkIn(mo, 111, b);
			if (At()) { Orange(111, b); setA = 111; setB = b; }
			double t30 = (PORTAL_Y - (FACE_Y - 200)) * tan(30);
			for (int i = 0; i < 3; i++)
			{
				string c = kinds[i];
				class<Actor> cl = (class<Actor>)(c);
				Shoot(mo, c .. "Middle", cl, (208, FACE_Y - 200), 90);
				Shoot(mo, c .. "InnerEdge", cl, (239, FACE_Y - 200), 90);
				Shoot(mo, c .. "InnerEdgeLessRadius", cl, (240 - radii[i] - 1, FACE_Y - 200), 90);
				Shoot(mo, c .. "At30", cl, (208 - t30, FACE_Y - 200), 60);
			}
			Shoot(mo, "BulletMiddle", null, (208, FACE_Y - 200), 90);
			Shoot(mo, "BulletInnerEdge", null, (239.5, FACE_Y - 200), 90);
			Shoot(mo, "BulletAt30", null, (208 - t30, FACE_Y - 200), 60);
			Shoot(mo, "BulletAt30InnerEdge", null, (239.5 - t30, FACE_Y - 200), 60);
		}
		// his own missiles in their way back (the close setting): fired from his gun, and made by hand at three speeds
		if (At()) { Orange(111, 112); setA = 111; setB = 112; }
		Shoot(mo, "OwnRocketStill", "Rocket", (228, FACE_Y - 200), 90);
		Shoot(mo, "OwnRocketSteppedInto", "Rocket", (208, FACE_Y - 200), 90, 1);
		Shoot(mo, "OwnPlasmaSteppedInto", "PlasmaBall", (208, FACE_Y - 200), 90, 1);
		Shoot(mo, "OwnBfgSteppedInto", "BFGBall", (208, FACE_Y - 200), 90, 1);
		Shoot(mo, "OwnRocketBlastBeside", "Rocket", (208, FACE_Y - 200), 90, 0, 288, FACE_Y - 252);
		static const string own[] = { "Rocket", "PlasmaBall", "BFGBall" };
		for (int i = 0; i < 3; i++)
		{
			class<Actor> oc = (class<Actor>)(own[i]);
			Shoot(mo, "Spawned" .. own[i] .. "At10Waiting", oc, (208, FACE_Y - 200), 90, 2, 0, 0, 120);
			Shoot(mo, "Spawned" .. own[i] .. "At20Waiting", oc, (208, FACE_Y - 200), 90, 2);
			Shoot(mo, "Spawned" .. own[i] .. "At25Waiting", oc, (208, FACE_Y - 200), 90, 2);
		}
		Shoot(mo, "SpawnedFatShotWaiting", "FatShot", (208, FACE_Y - 200), 90, 2);
		Shoot(mo, "SpawnedImpBallWaiting", "DoomImpBall", (208, FACE_Y - 200), 90, 2, 0, 0, 120);
		Shoot(mo, "SpawnedArachnotronPlasmaWaiting", "ArachnotronPlasma", (208, FACE_Y - 200), 90, 2);
		// the engine's own rule with no door in it: a missile whose firer he is, flown at him from 200 away
		for (int late = 0; late < 2; late++)
		{
			Exempt(mo, "Rocket", late);
			Exempt(mo, "PlasmaBall", late);
			Exempt(mo, "BFGBall", late);
			Exempt(mo, "DoomImpBall", late);
		}
		// bullets: does one that comes back ever hit the shooter? 17 places across 111's inner half, 7 headings
		if (At()) { ClearHurt(); bulletBest = 1e9; bulletN = 0; mo.health = mo.player.health = 100; }
		if (Seg(17))
		{
			for (int j = -3; j <= 3; j++)
			{
				double ang = 90 + 10 * j;
				double x = 208 + 2 * tt;
				Vector2 p = (x - (PORTAL_Y - (FACE_Y - 200)) * tan(90 - ang), FACE_Y - 200);
				Pose(mo, p.x, p.y, ang);
				FLineTraceData d;
				mo.LineTrace(ang, 8192, 0, TRF_THRUACTORS, 32, 0, 0, d);
				mo.LineAttack(ang, 8192, 0, 10, 'Hitscan', "BulletPuff");
				if (d.NumPortals < 1) continue;
				bulletN++;
				Vector2 dir = d.HitDir.xy.Unit();
				Vector2 w = p - d.HitLocation.xy;
				if ((w dot dir) > 0) continue;
				double dist = abs(w.x * dir.y - w.y * dir.x);
				if (dist < bulletBest) { bulletBest = dist; bulletAt = p; bulletAng = ang; }
			}
			if (tt == 16)
			{
				int dmg;
				string by;
				int n = HurtCount(mo, dmg, by);
				Check("bulletsNeverHitTheShooter", n == 0, String.Format("%d bullets came back; the nearest passed %.2f from the shooter's middle (fired from (%.1f,%.1f) heading %.0f); the shooter hurt %d times", bulletN, bulletBest, bulletAt.x, bulletAt.y, bulletAng, n));
			}
		}
		if (At()) { ClearMade(); Done("halfTurn"); }
	}
	// late: he steps into its way 5 tics after it is fired (from the side); else he stands there from the first
	void Exempt(Actor mo, string cls, int late)
	{
		if (At())
		{
			ClearMade();
			Pose(mo, late ? 300 : 400, 700, 90);
			mo.health = mo.player.health = 100;
			ClearHurt();
			Actor m = Actor.Spawn(cls, (400, 900, mo.pos.z + 32));
			m.target = mo;
			m.angle = 270;
			m.Vel3DFromAngle(m.Speed, 270, 0);
			shot = Track(m);
		}
		if (Seg(40) && tt == 5 && late) Pose(mo, 400, 700, 90);
		if (Seg(1))
		{
			int dmg;
			string by;
			int n = HurtCount(mo, dmg, by);
			Info(String.Format("no door: %s flown at its firer from 200, he %s: %s; %s", cls, late ? "stepped into its way 5 tics after" : "standing there",
				shot && shot.ended ? String.Format("burst at (%.1f,%.1f)", shot.endPos.x, shot.endPos.y) : "still flying",
				n ? String.Format("the player hurt %d times, %d", n, dmg) : "the player not hurt"));
			Check(String.Format("noDoor%s%s", cls, late ? "Late" : ""), n == 0, "no door between: Doom's rule, a missile never hits its firer");
		}
	}
	double bulletBest, bulletAng;
	Vector2 bulletAt;
	int bulletN;

	// === MODE=3: theirs =================================================================================================
	const FIRE_X = 224;         // in line with 111's inner half
	const FIRE_Y = 552;         // 600 from the wall's face
	const VICTIM_Y = 852;       // 300 from the wall's face
	Actor firer, victim, soul;
	int victimHitAt;
	string victimSoon, victimLater;
	bool soulCrossed;
	Vector3 soulWas;
	void Theirs(Actor mo)
	{
		if (At()) { Orange(111, 112); setA = 111; setB = 112; Pose(mo, -600, 560, 0); }
		static const string who[] = { "DoomImp", "Fatso", "Arachnotron", "Revenant", "Cyberdemon", "ZombieMan" };
		static const string shots[] = { "DoomImpBall", "FatShot", "ArachnotronPlasma", "RevenantTracer", "Rocket", "" };
		static const string other[] = { "ZombieMan", "DoomImp", "DoomImp", "DoomImp", "DoomImp", "DoomImp" };
		for (int i = 0; i < 6; i++)
			for (int k = 0; k < 3; k++)
				Theirs1(mo, who[i], shots[i], k == 0 ? "" : k == 1 ? who[i] : other[i], 0);
		// a lost soul charging (no firer: it is its own shot)
		for (int k = 0; k < 3; k++)
			Theirs1(mo, "LostSoul", "", k == 0 ? "" : k == 1 ? "LostSoul" : "DoomImp", 1);
		// the revenant's tracer homing on the player, who stands just west of 111's mouth
		Theirs1(mo, "Revenant", "RevenantTracer", "", 2);
		// a demon after the player as he walks into 111 (three times: a walk is timed)
		for (int run = 0; run < 3; run++) DemonFollows(mo, run);
		// a demon and an imp with him in plain sight in front of 112, the pair hung: do they choose the pair?
		PlainSight(mo, "Demon");
		PlainSight(mo, "DoomImp");
		if (At()) { ClearMade(); Done("theirs"); }
	}
	// how: 0 its missile (cls) or its bullet (cls null) straight at 111; 1 a lost soul's charge; 2 the tracer homing.
	// Alone (how 0): the firer is stepped into its own way back once it has fired (x 2 M - FIRE_X).
	void Theirs1(Actor mo, string byName, string clsName, string secondName, int how)
	{
		class<Actor> by = (class<Actor>)(byName);
		class<Actor> cls = clsName != "" ? (class<Actor>)(clsName) : null;
		class<Actor> second = secondName != "" ? (class<Actor>)(secondName) : null;
		string name = String.Format("%s%s%s", byName, how == 2 ? "Homing" : "", secondName != "" ? (secondName == byName ? "WithOwnKind" : "WithOther") : (how == 0 ? "InItsWay" : "Alone"));
		if (At())
		{
			ClearMade();
			ClearHurt();
			shot = null;
			victimHitAt = 0;
			victimSoon = victimLater = "-";
			soulCrossed = false;
			firer = Make(by, FIRE_X, FIRE_Y, 90);
			Freeze(firer);
			victim = null;
			if (second)
			{
				// on the way back, clear of the way out (x 2 M - FIRE_X = 272 for the close setting)
				double back = 2 * MX() - FIRE_X;
				double rm = cls ? GetDefaultByType(cls).radius : 16;
				double vx = max(back, FIRE_X + rm + GetDefaultByType(second).radius + 8);
				victim = Make(second, vx, VICTIM_Y, 270);
			}
			if (how == 2) Pose(mo, 150, FACE_Y - 64, 0);
			else Pose(mo, -600, 560, 0);
		}
		if (At())
		{
			if (how == 1)
			{
				firer.bSkullFly = true;
				firer.vel = (0, firer.Speed, 0);
				soulWas = firer.pos;
			}
			else if (!cls)
			{
				firer.LineTrace(90, 8192, 0, TRF_THRUACTORS, firer.height / 2 + 8, 0, 0, trace);
				firer.LineAttack(90, 8192, 0, 9, 'Hitscan', "BulletPuff");
			}
			else
			{
				Actor m = Actor.Spawn(cls, (firer.pos.xy, firer.pos.z + 32));
				m.target = firer;
				m.angle = 90;
				m.Vel3DFromAngle(m.Speed, 90, 0);
				m.tracer = how == 2 ? mo : null;
				shot = Track(m);
			}
			// alone: the firer steps into its own way back
			if (how == 0 && !second) firer.SetOrigin((2 * MX() - FIRE_X, FIRE_Y, firer.pos.z), false);
		}
		if (Seg(170))
		{
			if (how == 1 && firer)
			{
				if (!soulCrossed && (firer.pos.xy - soulWas.xy).Length() > 40) soulCrossed = true;
				soulWas = firer.pos;
			}
			if (victim && !victimHitAt)
			{
				int dmg;
				string by2;
				if (HurtCount(victim, dmg, by2)) victimHitAt = tt;
			}
			if (victimHitAt && tt == victimHitAt + 2) victimSoon = Who(victim ? victim.target : null, firer);
			if (victimHitAt && tt == victimHitAt + 35) victimLater = Who(victim ? victim.target : null, firer);
			if (tt == 169) TheirResult(mo, name, by, cls, second, how);
		}
	}
	void TheirResult(Actor mo, string name, class<Actor> by, class<Actor> cls, class<Actor> second, int how)
	{
		int fn, fd, vn, vd, pn, pd;
		string fb, vb, pb;
		fn = HurtCount(firer, fd, fb);
		vn = victim ? HurtCount(victim, vd, vb) : 0;
		pn = HurtCount(mo, pd, pb);
		string back;
		if (how == 1) back = soulCrossed ? String.Format("came back (now %s)", Where(firer)) : "did not come back";
		else if (!cls) back = trace.NumPortals ? String.Format("came back: the bullet ends at (%.1f,%.1f)", trace.HitLocation.x, trace.HitLocation.y) : "did not come back";
		else if (!shot) back = "no missile";
		else back = (shot.crossed ? String.Format("came back at (%.1f,%.1f) heading %.1f", shot.outPos.x, shot.outPos.y, shot.outAng) : "did not come back")
			.. (shot.ended ? String.Format(", burst at (%.1f,%.1f)", shot.endPos.x, shot.endPos.y) : ", still flying");
		string vs = "";
		if (victim)
		{
			bool burstOn = shot && shot.ended && (shot.endPos.xy - victim.pos.xy).Length() < victim.radius + 24;
			vs = String.Format("; %s on the way back at (%.0f,%.0f): %s%s, then on %s, later %s", victim.GetClassName(), victim.pos.x, victim.pos.y,
				vn ? String.Format("hurt %d times, %d (%s)", vn, vd, vb) : "not hurt", burstOn && !vn ? " (the shot burst on it harmless)" : "", victimSoon, victimLater);
		}
		Info(String.Format("%s: %s; its firer %s%s; the player %s", name, back, fn ? String.Format("hurt %d times, %d (%s)", fn, fd, fb) : "not hurt", vs,
			pn ? String.Format("hurt %d times (%s)", pn, pb) : "not hurt"));
		Console.Printf("AJARTEST their %s back=%d firerHurt=%d victimHurt=%d victimOn=%s", name,
			how == 1 ? soulCrossed : !cls ? trace.NumPortals > 0 : shot && shot.crossed, fn > 0, vn > 0, victimLater);
		// a monster's missile sent straight back: rule N, it spares nobody, and the blame is Doom's (its firer)
		if (cls && how == 0)
		{
			Check(name .. "Back", shot && shot.crossed, back);
			bool alone = !second, own = second == by;
			if (alone) Check(name .. "FirerHit", shot && shot.hit == firer, "rule N: it hits its firer, in its way back");
			if (own) Check(name .. "OwnKindHurt", vn > 0, "rule N: its own kind is hurt; then on " .. victimLater);
			if (!alone && !own) Check(name .. "VictimTurns", vn > 0 && victimLater == "its firer", "infighting: " .. victimLater);
		}
	}
	// the player 160 in front of 111, a demon 128 behind him chasing him; he walks into 111 and stands where he comes out
	Actor demon;
	int demonCross, demonCrossAt, playerAt;
	Vector3 demonWas;
	string demonOut;
	void DemonFollows(Actor mo, int run)
	{
		if (At())
		{
			ClearMade();
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, 208, FACE_Y - 160, 90);
			demon = Make("Demon", 208 + 8 * run, FACE_Y - 288, 90);
			demon.target = mo;
			demon.movedir = 2;
			demon.SetState(demon.SeeState);
			demonCross = demonCrossAt = playerAt = 0;
			demonWas = demon.pos;
			demonOut = "-";
			through = false;
			was = mo.pos;
		}
		if (At()) Keys(WALKKEY);
		if (Seg(280))
		{
			if (!through && (mo.pos.xy - was.xy).Length() > 40) { through = true; playerAt = tt; Keys(); mo.vel = (0, 0, 0); }
			was = mo.pos;
			if (demon && (demon.pos.xy - demonWas.xy).Length() > 40)
			{
				demonCross++;
				if (demonCross == 1) { demonCrossAt = tt; demonOut = String.Format("(%.0f,%.0f) facing %.0f", demon.pos.x, demon.pos.y, demon.angle); }
			}
			if (demon) demonWas = demon.pos;
			if (tt == 279)
			{
				let s = demon ? AjarSense(demon.FindInventory("AjarSense")) : null;
				Info(String.Format("demon follows, run %d: the player through at tic %d, now %s; the demon crossed %d times, first at tic %d (%d after him), out at %s; now %s, its target %s, AjarSense via %d",
					run, playerAt, Where(mo), demonCross, demonCrossAt, demonCrossAt - playerAt, demonOut, Where(demon), Who(demon ? demon.target : null), s && s.via));
				Console.Printf("AJARTEST demonFollows run=%d crossed=%d after=%d", run, demonCross, demonCross ? demonCrossAt - playerAt : -1);
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	// the player stands in front of 112 (the pair in 111/112); one monster awake 600 away goes for him for 10 seconds
	void PlainSight(Actor mo, string cls)
	{
		if (At())
		{
			ClearMade();
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, 288, FACE_Y - 48, 270);
			demon = Make(cls, 208, FACE_Y - 600, 90);
			demon.target = mo;
			demon.movedir = 2;
			demon.SetState(demon.SeeState);
			demonCross = 0;
			demonWas = demon.pos;
			lured = 0;
		}
		if (Seg(350))
		{
			Pose(mo, 288, FACE_Y - 48, 270);
			if (demon && (demon.pos.xy - demonWas.xy).Length() > 40) demonCross++;
			if (demon) demonWas = demon.pos;
			let s = demon ? AjarSense(demon.FindInventory("AjarSense")) : null;
			if (s && s.via) lured++;
			if (tt == 349)
			{
				Info(String.Format("plain sight, %s: crossed the pair %d times, led by AjarSense %d tics of 350; %s; it sees him: %d", cls, demonCross, lured, Where(demon), demon && demon.CheckSight(mo)));
				Console.Printf("AJARTEST plainSight %s crossed=%d lured=%d", cls, demonCross, lured);
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	int lured;

	// === MODE=4: the fight counted =====================================================================================
	int fCase, fRun, fStart, fDamage, fByMonster, fByPlayer, fByNobody, fShots, fCrossed, fReturnHits, fNotAtHim, fMonCross, fOnHim, fReturnOnHim, fReturnFirer, fReturnOwn;
	Array<Actor> turned, luredBy;
	Array<double> monX, monY;
	int stepSide;
	void FightHurt(WorldEvent e)
	{
		if (!fStart) return;
		let s = RecOf(e.Inflictor);
		if (e.Thing.player)
		{
			// him (in buddha: hurt, never killed): kept apart from the company's count
			fOnHim += e.Damage;
			if (s && s.crossed) fReturnOnHim++;
			return;
		}
		fDamage += e.Damage;
		Actor src = e.DamageSource;
		if (src && src.player) fByPlayer += e.Damage;
		else if (src && src.bIsMonster) fByMonster += e.Damage;
		else fByNobody += e.Damage;
		if (s && s.crossed)
		{
			fReturnHits++;
			if (s.firer && e.Thing == s.firer) fReturnFirer++;
			else if (s.firer && e.Thing.GetSpecies() == s.firer.GetSpecies()) fReturnOwn++;
		}
	}
	void TheFight(Actor mo)
	{
		if (At())
		{
			int v = CVar.GetCVar("ajar_uturn_case").GetInt();
			fCase = v / 10;
			fRun = v % 10;
			if (fCase == 1) Orange(111, 112);
			Info(String.Format("fight: case %d run %d: %s", fCase, fRun, fCase == 0 ? "no leaf hung" : "ORANGE in 111 and 112"));
			for (int i = 0; i < company.Size(); i++) { monX.Push(company[i].pos.x); monY.Push(company[i].pos.y); }
		}
		if (At()) { Pose(mo, 590, 640, 0); PressUse(mo); }
		if (At())
		{
			Check("leverPulled", r.companyOpen, SaidNow());
			fStart = tic;
			Pose(mo, 248, FACE_Y - 200, 270);
		}
		if (Seg(9 * fRun + 1)) { }
		if (Seg(2100 - 9 * fRun))
		{
			if (!walking) { stepSide = stepSide ? 0 : 1; WalkTo(stepSide ? 312 : 184, FACE_Y - 200); }
			for (int i = 0; i < company.Size(); i++)
			{
				Actor a = company[i];
				if (!a || a.health <= 0) continue;
				if (a.target && a.target != a && a.target.bIsMonster && !(a.target is "AjarLure") && turned.Find(a) == turned.Size()) turned.Push(a);
				let s = AjarSense(a.FindInventory("AjarSense"));
				if (s && s.via && luredBy.Find(a) == luredBy.Size()) luredBy.Push(a);
				if ((a.pos.xy - (monX[i], monY[i])).Length() > 64) fMonCross++;
				monX[i] = a.pos.x;
				monY[i] = a.pos.y;
			}
			if (tt % 350 == 0) Info(String.Format("fight t %d: damage %d, kills %d, turned %d", tt, fDamage, kills, turned.Size()));
		}
		if (At())
		{
			Keys();
			walking = false;
			for (int i = 0; i < recs.Size(); i++)
			{
				let s = recs[i];
				if (!s.firer || !s.firer.bIsMonster || s.born < fStart) continue;
				fShots++;
				if (s.crossed) fCrossed++;
				// fired at him: within 20 degrees of where he stood (the mancubus fans its pair 11.25 apart)
				if (s.seen && abs(Actor.DeltaAngle(s.heading, VectorAngle(s.aimAt.x - s.from.x, s.aimAt.y - s.from.y))) > 20) fNotAtHim++;
			}
			int alive = 0;
			for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0) alive++;
			string list = "";
			for (int i = 0; i < turned.Size(); i++) if (turned[i]) list = list .. String.Format(" %s", turned[i].GetClassName());
			Console.Printf("AJARTEST fight case=%d run=%d damage=%d kills=%d turnedOnAnother=%d byMonsters=%d byNobody=%d byPlayer=%d shots=%d crossed=%d returnedHits=%d returnedOnFirer=%d returnedOnOwnKind=%d returnedOnHim=%d onHim=%d notAtHim=%d monsterCrossings=%d lured=%d alive=%d",
				fCase, fRun, fDamage, kills, turned.Size(), fByMonster, fByNobody, fByPlayer, fShots, fCrossed, fReturnHits, fReturnFirer, fReturnOwn, fReturnOnHim, fOnHim, fNotAtHim, fMonCross, luredBy.Size(), alive);
			Info("turned on another:" .. list);
			Done("fight");
		}
	}

	// === MODE=5: the walk ===============================================================================================
	void Go(Actor mo, double x, double y, int n)
	{
		if (At()) WalkTo(x, y);
		if (Seg(n) && tt == n - 1 && (mo.pos.xy - (x, y)).Length() > 24) Check(String.Format("reached%.0f_%.0f", x, y), false, Where(mo));
	}
	void Front(Actor mo, int id, double k, int n) { Vector2 p = Off(id, k); Go(mo, p.x, p.y, n); }
	void Use(Actor mo, double ang) { if (At()) { walking = false; Keys(); mo.vel.xy = (0, 0); mo.angle = ang; PressUse(mo); } }
	void UseF(Actor mo, int id) { Use(mo, InAngle(id) + 180); }
	void Ahead(Actor mo, double ang, int n)
	{
		if (At()) { walking = false; mo.angle = ang; Keys(WALKKEY); }
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel.xy = (0, 0); }
	}
	bool took;
	void TheWalk(Actor mo)
	{
		if (At()) Check("start", Region(mo) == "hall" && (mo.pos.xy - (320, 640)).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 90)) < 1, Where(mo));
		Go(mo, 556, 800, 90);
		Use(mo, 0);
		if (At()) Check("tookTeal", h.carried == tealLoose, SaidNow() .. "; " .. Where(mo));
		Go(mo, 208, 900, 120);
		Front(mo, 111, 64, 60);
		UseF(mo, 111);
		if (At()) Check("tealHungIn111", tealLoose.frame == F(111) && LinkedTo(111, 114) && LinkedTo(114, 111), SaidNow());
		if (Seg(2) && tt == 1) Check("sideBySideSaid", Said("Side by side"), SaidNow());
		Go(mo, 208, FACE_Y - 200, 60);
		if (At()) { mo.A_SelectWeapon("Pistol"); Pose(mo, 208, FACE_Y - 200, 90); took = false; }
		if (Seg(30)) { }
		if (Seg(40)) { if (!took) took = Fire(mo); }
		if (Seg(30) && tt == 29)
		{
			let ti = ThinkerIterator.Create("AjarTarget");
			AjarTarget t = AjarTarget(ti.Next());
			Check("targetShotThroughTheReturnWall", t && t.done && level.PointInSector((-8, 864)).CenterCeiling() > 64,
				String.Format("fired %d; the steel door's ceiling %.0f; %s", took, level.PointInSector((-8, 864)).CenterCeiling(), SaidNow()));
		}
		Go(mo, 48, 864, 150);
		Go(mo, -120, 864, 60);
		if (At()) Check("intoTheCell", Region(mo) == "cell", Where(mo));
		Go(mo, -184, 864, 30);
		Use(mo, 180);
		if (At()) Check("tookRed", h.carried == red, SaidNow() .. "; " .. Where(mo));
		Go(mo, 48, 864, 90);
		Go(mo, 48, 368, 120);
		Go(mo, -576, 368, 160);
		Go(mo, -576, 544, 40);
		Front(mo, HOME, 40, 40);
		if (At()) Check("inTheNightRoomWithRed", Region(mo) == "night" && h.carried == red, Where(mo));
		UseF(mo, HOME);
		if (At()) Check("wayOutBuilt", red.frame == F(HOME) && h.wayOutBuilt && Said("That is the way out."), SaidNow());
		Ahead(mo, InAngle(HOME) + 180, 40);
		if (At()) Check("stillHere", false, "the level should have ended: " .. Where(mo));
	}
}
