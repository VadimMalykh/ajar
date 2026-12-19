// The control booth trial's tests (map BOOTH: tools/map_booth.py; booth.zs; the rays by geometry
// tools/booth_survey.py; PLAN.md, "The control booth trial (built 2026-12-10)").
//   MAP=BOOTH MODE=n tools/smoke.sh (TIMEOUT 600 for 1, 3 and 5; 1500 for 2; 900 for 4)
//   1  views (screenshots, tools/smoke_BOOTH_1.cfg: one at 50 + 70 n for n 0..10, then three of the live fight at 10,
//      30 and 60 seconds after HALL LIVE, the automap last); views 3..5 say which still monsters the survey's
//      geometry and the engine's traces find from that eye place
//   2  what passes the pane and the slit: a. sight, shots and a bite through the side pane; b. the arch-vile; c. a
//      blast on either side of the pane, ajar_booth_glass 0 and 1; claws and a mancubus's missiles at the pane, both; d. nothing fires in through the slit; e. his
//      shots through the slit against the survey's line; f. the rail
//   3  the walk, by real USE presses: in by the door, HALL LIVE, RELEASE, HALL LIVE, the arch-vile's shutter at 5
//      alive, the cell's door at all 25 dead (killed by script), RED into the brass frame, the level's end
//   4  the fight counted, with a shooter (ajar_booth_case = 10 x weapon + run: 1 shotgun, 3 rocket launcher, 4
//      plasma rifle; the run delays the bot's start by 9 tics a run): until all 25 are dead or 240 s
//   5  the company alone: HALL LIVE, he does nothing for 120 s
//   6  the bot's plan in the engine: every ray from its 36 eye places, a hitscan trace, a rocket and a plasma ball each,
//      where it stops (tools/smoke_BOOTH_6.cfg; tools/booth_survey.py --engine reads the log); MAP11's MODE 11 the same
// Ids: frames 121 (x -72..-8) and 122 (x 8..72) in the test wall (face y 1024, portal lines y 1040), 190 the brass
// frame; the booth's door tag 21, the company's shutter 22, the arch-vile's 23, the cell's door 24.
//
// MAP11 (tools/map_institute1.py; PLAN.md, "MAP11: the control booth (built 2026-12-10)") has the trial's hall moved
// by (400, 1680): `org`. Everything here that names a place in the hall names it in the trial's coordinates (Pose,
// Make, WalkTo, Go, the survey's geometry, the bot), and it is moved by `org` into the level; PoseW, WalkToW and GoW
// take MAP11's own. Its modes (MAP=MAP11 MODE=n tools/smoke.sh, tools/smoke_MAP11_n.cfg):
//   1  the walk (map11.zs, ByAppointmentScript) hands over in the hall: into the booth on foot, HALL LIVE by a real
//      USE, the fight by the bot (the rocket launcher, its ammunition refilled as the trial's) until the hall is
//      clear, RELEASE, out by the gate into the night room; then the walk hangs VIOLET in the brass frame
//   2  the tour (map11.zs: not here)
//   3  views (one at 50 + 70 n for n 0..8, then HALL LIVE and the slit at 10 and 30 s, the pens' shutter open, the
//      gate open, the night room, the automap)
//   4  the fight counted from the booth (ajar_booth_case as the trial's); 6 the same with RELEASE pulled at 10 s
//   5  the company alone: HALL LIVE, he does nothing for 120 s (how they come out of the pens, and move)
//   7  against the model: VIOLET hung in the archive, through it into the night room, the gate shut, back through
//      it; no body onto the track (him with the booth open, flying and walking monsters)
//   8  words and the door with locks 1 and 2: the gate's faces, the levers, a monster at that door with and without
//      the hold, the hold stopping a raise of it, "The hall is clear."
//   9  "Just visiting" (EXTRA="+skill 0"): the company's count, no arch-vile, the gate opens
//  10  a save and a load in the fight (tools/smoke_MAP11_10.cfg, as HINGE's MODE 12)
//  11  the bot's plan in the engine, as BOOTH's MODE 6

class BoothTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

// a missile as the test saw it, tic by tic
// a point to trace from (MAP11: where his eye would be on a place of the bot's plan)
class BoothProbe : Actor
{
	Default
	{
		Radius 1;
		Height 1;
		+NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE
	}
}

class BoothShot play
{
	Actor mo, firer;
	bool seen, crossed, ended, got720, got512;
	Vector3 from, last, outPos, endPos;
	double heading, lastAng, outAng, x720, x512;
	int born, crossAt;
	Actor hit;
	int hitDmg, hits;
}

// a ray of the bot's plan as the engine took it (BOOTH MODE 6, MAP11 MODE 11)
class BoothRay play
{
	Actor mo;
	int kind, xf;
	Vector2 eye, d0, b;
	bool back, ended, sampled;
	Vector3 e;
	string what;
}

// a still body of radius 20 (a chaingunner's size) that takes no harm: what the plan's shots meet (MODE 6 / 11)
class BoothDummy : Actor
{
	Default
	{
		Radius 20;
		Height 56;
		Health 1000000;
		+SOLID +SHOOTABLE +NOBLOOD +DONTTHRUST
	}
	States
	{
	Spawn:
		POSS A -1;
		Stop;
	}
}

class BoothTest : EventHandler
{
	const WALKKEY = 0x1900;
	const FACE_Y = 1024;
	const PORTAL_Y = 1040;
	const STUB_Y = 1056;
	const RAIL_Y = 768;
	const SLIT_N = 776;
	const S1 = -32;
	const S2 = 32;
	const BX1 = -48;
	const BY1 = 672;
	const BX2 = 48;
	const BY2 = 768;
	const MY1 = 320;
	const DX1 = -56;
	const DY1 = 688;
	const DY2 = 752;
	const NW = 176;              // the hall proper's half widths: the north part (y STEP_Y..768; the track the same)
	const SW = 224;              // ... the south part (y 0..STEP_Y)
	const STEP_Y = 448;
	const HOME = 190;
	const SHOOTZ = 36;           // his shot's height over his feet (half his height and the player's AttackZOffset, 8)
	int tic, cur, tt, checks, fails, mode;
	Vector2 org;                 // where the trial's (0, 0) is: MAP11 (400, 1680)
	bool eleven;
	AjarHandler h;
	BoothRule r;
	AjarDoor red;
	Array<Actor> made, company;
	string summary;

	bool Testing()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		if (!m) return false;
		if (level.mapname ~== "BOOTH") return true;
		return level.mapname ~== "MAP11" && m != 2 && m != 12;      // (MAP11's MODE 2 is its tour: map11.zs; 12 its wing's: map11wing.zs)
	}
	Vector2 Lo(Vector2 p) { return p - org; }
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
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what)
	{
		Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails);
		summary = what;
		if (eleven) CVar.FindCVar("ajar_done").SetInt(1);      // (MAP11's cfgs wait for it)
	}

	// --- places ---------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	string RegionAt(Vector2 w)
	{
		Vector2 p = w - org;
		if (p.x >= BX1 && p.x <= BX2 && p.y >= BY1 && p.y <= BY2) return "booth";
		if (p.x >= -NW && p.x <= NW && p.y > RAIL_Y && p.y <= 1100) return "track";
		if (p.y >= 0 && p.y <= RAIL_Y && abs(p.x) <= HalfW(p.y)) return "hall";
		if (eleven)
		{
			if (BoothRule.InPens(w) || (w.x >= 160 && w.x <= 176 && w.y >= 1680 && w.y <= 1872)) return "pens";
			if (BoothRule.InCloset(w) || (w.x >= 624 && w.x <= 640 && w.y >= 1776 && w.y <= 1904)) return "closet";
			if (w.x >= -264 && w.x <= 184 && w.y >= 2240 && w.y <= 2496) return "night";
			if (w.x >= 0 && w.x <= 224 && w.y >= 2160 && w.y < 2240) return "passage";
			if (w.x >= 656 && w.x <= 1360 && w.y >= 1312 && w.y <= 1760) return "archive";
			if (w.x >= 384 && w.x <= 640 && w.y >= 640 && w.y < 1680) return "corridor";
			return "?";
		}
		if (p.x >= -SW && p.x <= SW && p.y < 0) return "pens";
		if (p.x > SW && p.x <= SW + 144 && p.y >= 96 && p.y <= 224) return "closet";
		if (p.x >= -SW - 272 && p.x < -SW && p.y >= 224 && p.y <= 416) return "cell";
		if (p.x >= -1100 && p.x <= -700 && p.y >= 192 && p.y <= 448) return "night";
		if (p.x >= -1036 && p.x < -SW && p.y >= 96 && p.y < 192) return "corridor";
		return "?";
	}
	static double HalfW(double y) { return y < STEP_Y ? SW : NW; }
	string Region(Actor a) { return a ? RegionAt(a.pos.xy) : "gone"; }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) facing %.1f", Region(a), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	string Who(Actor a)
	{
		if (!a) return "none";
		if (a.player) return "the player";
		return a.GetClassName();
	}
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0) { PoseW(mo, x + org.x, y + org.y, ang, pitch); }
	void PoseW(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	Sector Tagged(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	double DoorHeight(int tag)
	{
		Sector s = Tagged(tag);
		return s ? s.ceilingplane.ZAtPoint(s.centerspot) - s.floorplane.ZAtPoint(s.centerspot) : -1;
	}

	// --- the player's controls ------------------------------------------------------------------------------------
	int fwd, sideKey;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; sideKey = s; }
	void WalkTo(double x, double y) { walkGoal = (x, y) + org; walking = true; }
	void WalkToW(double x, double y) { walkGoal = (x, y); walking = true; }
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

	Actor Make(class<Actor> cls, double x, double y, double ang = 0, double z = -1)
	{
		x += org.x;
		y += org.y;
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
	void Kill(Actor a, Actor by) { if (a && a.health > 0) a.DamageMobj(by, by, a.health + 1000, 'None', DMG_FORCED | DMG_THRUSTLESS); }
	void Heal(Actor mo) { mo.health = mo.player.health = 100; mo.vel = (0, 0, 0); }

	// --- what happens: missiles, damage, deaths -------------------------------------------------------------------
	Array<BoothShot> recs;
	BoothShot RecOf(Actor a) { for (int i = 0; i < recs.Size(); i++) if (recs[i].mo == a) return recs[i]; return null; }
	BoothShot Track(Actor a)
	{
		if (!a) return null;
		let s = RecOf(a);
		if (s) return s;
		s = new("BoothShot");
		s.mo = a;
		s.firer = a.target;
		s.born = level.maptime;
		recs.Push(s);
		return s;
	}
	int shotsByHim;
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.bMissile || nookOn) return;
		Track(e.Thing);
		if (e.Thing.target && e.Thing.target.player) shotsByHim++;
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
			}
			else
			{
				if (!s.crossed && ((abs(Actor.DeltaAngle(ang, s.lastAng)) > 30 && s.mo.vel.xy.Length() > 0.5)
					|| (s.mo.pos.xy - s.last.xy).Length() > s.mo.vel.Length() + 16))
				{
					s.crossed = true;
					s.crossAt = level.maptime;
					s.outPos = s.mo.pos;
					s.outAng = ang;
				}
				else if (s.crossed)
				{
					// where it crosses y 720 and y 512 on its way back
					for (int k = 0; k < 2; k++)
					{
						double y = k ? 512 : 720;
						if (s.last.y >= y && s.mo.pos.y < y && s.mo.pos.y != s.last.y)
						{
							double x = s.last.x + (s.mo.pos.x - s.last.x) * (y - s.last.y) / (s.mo.pos.y - s.last.y);
							if (k) { s.x512 = x; s.got512 = true; } else { s.x720 = x; s.got720 = true; }
						}
					}
				}
			}
			s.last = s.mo.pos;
			s.lastAng = ang;
		}
	}
	Array<Actor> hurtThing, hurtSrc, hurtInf;
	Array<int> hurtDmg, hurtTic;
	Array<double> hurtInfX, hurtInfY;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing) return;
		hurtThing.Push(e.Thing);
		hurtSrc.Push(e.DamageSource);
		hurtInf.Push(e.Inflictor);
		hurtDmg.Push(e.Damage);
		hurtTic.Push(level.maptime);
		Vector2 ip = e.Inflictor ? e.Inflictor.pos.xy : (0, 0);
		if (!e.Inflictor && e.DamageSource is "Archvile")
		{
			// a blast's event names no inflictor here: the vile's fire is found by its firer
			let fi = ThinkerIterator.Create("ArchvileFire");
			Actor f;
			while (f = Actor(fi.Next())) if (f.target == e.DamageSource) ip = f.pos.xy;
		}
		hurtInfX.Push(ip.x);
		hurtInfY.Push(ip.y);
		let s = RecOf(e.Inflictor);
		if (s)
		{
			if (!s.hit) { s.hit = e.Thing; s.hitDmg = e.Damage; }
			s.hits++;
		}
		if ((mode == 4 || mode == 5 || (eleven && (mode == 1 || mode == 6))) && fStart) FightHurt(e);
	}
	void ClearHurt() { hurtThing.Clear(); hurtSrc.Clear(); hurtInf.Clear(); hurtDmg.Clear(); hurtTic.Clear(); hurtInfX.Clear(); hurtInfY.Clear(); }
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
			if (n <= 6) by = by .. String.Format("%s%s/%s %d", by != "" ? ", " : "", hurtInf[i] ? hurtInf[i].GetClassName() : 'none', hurtSrc[i] ? hurtSrc[i].GetClassName() : 'none', hurtDmg[i]);
		}
		if (n > 6) by = by .. String.Format(" and %d more", n - 6);
		return n;
	}
	BoothGlass Glass(Actor mo) { return BoothGlass(mo.FindInventory("BoothGlass")); }
	void SetGlass(int v) { CVar.FindCVar("ajar_booth_glass").SetInt(v); }

	// --- the geometry (as tools/booth_survey.py) ----------------------------------------------------------------
	// what stops a shot that has come back: segments (x1, y1, x2, y2) and their kind (2 pane, 3 the slit's mouth: into
	// the booth, 4 machine, 5 door, 6 wall)
	Array<double> obX1, obY1, obX2, obY2;
	Array<int> obKind;
	void Ob(double x1, double y1, double x2, double y2, int k) { obX1.Push(x1); obY1.Push(y1); obX2.Push(x2); obY2.Push(y2); obKind.Push(k); }
	void Obstacles()
	{
		Ob(BX1, RAIL_Y, S1, RAIL_Y, 2); Ob(S2, RAIL_Y, BX2, RAIL_Y, 2);
		Ob(S1, SLIT_N, S2, SLIT_N, 3);
		Ob(S1, RAIL_Y, S1, SLIT_N, 2); Ob(S2, RAIL_Y, S2, SLIT_N, 2);
		Ob(BX1, BY1, BX1, BY2, 2); Ob(BX2, BY1, BX2, BY2, 2);
		Ob(BX1, MY1, BX1, BY1, 4); Ob(BX2, MY1, BX2, BY1, 4); Ob(BX1, MY1, BX2, MY1, 4);
		Ob(DX1, DY1, DX1, DY2, 5); Ob(DX1, DY1, BX1, DY1, 5); Ob(DX1, DY2, BX1, DY2, 5);
		Ob(-SW, 0, -SW, STEP_Y, 6); Ob(-SW, STEP_Y, -NW, STEP_Y, 6); Ob(-NW, STEP_Y, -NW, FACE_Y, 6);
		Ob(SW, 0, SW, STEP_Y, 6); Ob(SW, STEP_Y, NW, STEP_Y, 6); Ob(NW, STEP_Y, NW, FACE_Y, 6); Ob(-SW, 0, SW, 0, 6);
	}
	static double XAt(Vector2 p, Vector2 d, double y) { return p.x + d.x * (y - p.y) / d.y; }
	static double RayHit(Vector2 o, Vector2 d, Vector2 p, Vector2 q, bool ends = false)
	{
		Vector2 e = q - p;
		double den = d.x * e.y - d.y * e.x;
		if (abs(den) < 1e-12) return -1;
		double t = ((p.x - o.x) * e.y - (p.y - o.y) * e.x) / den;
		double u = ((p.x - o.x) * d.y - (p.y - o.y) * d.x) / den;
		if (ends) return t > 1e-9 && u >= -1e-9 && u <= 1 + 1e-9 ? t : -1;      // (the hall's corners stop it)
		return t > 1e-9 && u > 1e-6 && u < 1 - 1e-6 ? t : -1;      // (a ray through an end point grazes it)
	}
	static double PtSeg(Vector2 c, Vector2 s, Vector2 e)
	{
		Vector2 v = e - s;
		double l2 = v dot v;
		double t = l2 > 0 ? clamp(((c - s) dot v) / l2, 0, 1) : 0;
		return (s + v * t - c).Length();
	}
	static double SegSeg(Vector2 a, Vector2 b, Vector2 p, Vector2 q)
	{
		Vector2 d = b - a;
		if (d.Length() > 0 && RayHit(a, d, p, q) >= 0 && RayHit(a, d, p, q) <= 1) return 0;
		return min(min(PtSeg(a, p, q), PtSeg(b, p, q)), min(PtSeg(p, a, b), PtSeg(q, a, b)));
	}
	int LeafOf(double x, double m)
	{
		if (x > -72 + m && x < -8 - m) return 121;
		if (x > 8 + m && x < 72 - m) return 122;
		return 0;
	}
	// the way out: from `eye` heading `d` (d.y > 0), through the slit and into one leaf with `m` to spare at each edge.
	// 0 it passes; 1 it stops on the booth's own north face or the slit's side; 2 on a recess's side
	int OutWay(Vector2 eye, Vector2 d, double m)
	{
		if (d.y <= 0) return 1;
		for (int k = 0; k < 2; k++)
		{
			double x = XAt(eye, d, k ? SLIT_N : RAIL_Y);
			if (x < S1 + m || x > S2 - m) return 1;
		}
		int n = LeafOf(XAt(eye, d, FACE_Y), m);
		if (!n || LeafOf(XAt(eye, d, PORTAL_Y), m) != n || LeafOf(XAt(eye, d, STUB_Y), m) != n) return 2;
		return 0;
	}
	// the returned ray of a way out that passes: its start at the face, its heading
	Vector2 BackStart(Vector2 eye, Vector2 d) { double xp = XAt(eye, d, PORTAL_Y); return (-xp + d.x * (FACE_Y - PORTAL_Y) / d.y, FACE_Y); }
	// the survey's cast: the fate (0 out, 1 jamb, 2 pane, 3 slit, 4 machine, 5 door, 6 wall) and where it stops
	Vector2 castStart, castEnd;
	int Cast(Vector2 eye, Vector2 d, double m = 0)
	{
		int w = OutWay(eye, d, m);
		if (w == 1) { castEnd = (XAt(eye, d, RAIL_Y), RAIL_Y); return 0; }
		if (w == 2) return 1;
		castStart = BackStart(eye, d);
		Vector2 back = -d;
		double best = 1e9;
		int kind = 6;
		for (int i = 0; i < obKind.Size(); i++)
		{
			double t = RayHit(castStart, back, (obX1[i], obY1[i]), (obX2[i], obY2[i]), obKind[i] == 6);
			if (t > 0 && t < best) { best = t; kind = obKind[i]; }
		}
		castEnd = castStart + back * best;
		return kind;
	}
	static string FateName(int k)
	{
		static const string names[] = { "out", "jamb", "pane", "slit", "machine", "door", "wall" };
		return names[clamp(k, 0, 6)];
	}
	// can a shot from `eye` aimed at the image of q (the half-turn about (0, 1040)) reach q, `m` clear of every edge?
	// `ang` the heading to fire at
	bool Reach(Vector2 eye, Vector2 q, double m, out double ang)
	{
		Vector2 img = (-q.x, 2 * PORTAL_Y - q.y);
		Vector2 d = img - eye;
		ang = VectorAngle(d.x, d.y);
		if (OutWay(eye, d, m)) return false;
		Vector2 s = BackStart(eye, d);
		for (int i = 0; i < obKind.Size(); i++)
			if (SegSeg(s, q, (obX1[i], obY1[i]), (obX2[i], obY2[i])) < max(m, 0.01)) return false;
		return true;
	}
	// MAP11's plan, by boxes: a missile is a square of half side its radius, and it is stopped where that square meets
	// a line, so each line that stops it is kept clear by a rectangle (the line widened by m every way; the lines are
	// all square to the axes), on the way out (from the eye to the portal line) and back (from the other leaf's portal
	// line to the point aimed at). Round margins (Reach) let a square's corner meet a line's end: in the engine some
	// of those shots burst on the pier or the door (MODE 11). Beside Obstacles(): the test wall's face either side of
	// the frames and the pier, and the frames' jambs to the stub's end. m 0 (the shotgun): a hair's breadth (0.5).
	static bool ClipT(double p, double q, out double t0, out double t1)
	{
		if (abs(p) < 1e-12) return q > 0;
		double t = q / p;
		if (p < 0) t0 = max(t0, t); else t1 = min(t1, t);
		return t0 < t1;
	}
	static bool SegRect(Vector2 a, Vector2 b, double x1, double y1, double x2, double y2)
	{
		double t0 = 0, t1 = 1;
		Vector2 d = b - a;
		return ClipT(-d.x, a.x - x1, t0, t1) && ClipT(d.x, x2 - a.x, t0, t1) && ClipT(-d.y, a.y - y1, t0, t1) && ClipT(d.y, y2 - a.y, t0, t1);
	}
	bool BoxClear(Vector2 a, Vector2 b, double m, bool goingOut)
	{
		static const double PAIRX1[] = { -NW, -8, 72, -72, -8, 8, 72 };
		static const double PAIRY1[] = { FACE_Y, FACE_Y, FACE_Y, FACE_Y, FACE_Y, FACE_Y, FACE_Y };
		static const double PAIRX2[] = { -72, 8, NW, -72, -8, 8, 72 };
		static const double PAIRY2[] = { FACE_Y, FACE_Y, FACE_Y, STUB_Y, STUB_Y, STUB_Y, STUB_Y };
		int n = obKind.Size();
		for (int i = 0; i < n + 7; i++)
		{
			double x1, y1, x2, y2;
			if (i < n)
			{
				if (goingOut && obKind[i] == 3) continue;      // (the slit's mouth: the way out passes it)
				x1 = obX1[i]; y1 = obY1[i]; x2 = obX2[i]; y2 = obY2[i];
			}
			else { x1 = PAIRX1[i - n]; y1 = PAIRY1[i - n]; x2 = PAIRX2[i - n]; y2 = PAIRY2[i - n]; }
			if (SegRect(a, b, min(x1, x2) - m, min(y1, y2) - m, max(x1, x2) + m, max(y1, y2) + m)) return false;
		}
		return true;
	}
	bool BoxReach(Vector2 eye, Vector2 q, double m, out double ang)
	{
		Vector2 img = (-q.x, 2 * PORTAL_Y - q.y);
		Vector2 d = img - eye;
		ang = VectorAngle(d.x, d.y);
		if (d.y <= 0) return false;
		m = max(m, 0.5);
		Vector2 pp = eye + d * ((PORTAL_Y - eye.y) / d.y);
		return BoxClear(eye, pp, m, true) && BoxClear((-pp.x, PORTAL_Y), q, m, false);
	}
	// MAP11: aimed at the body's middle, else at a point of its box off the middle (half its radius less 2, then all of
	// it, eight ways), else (a missile) at a point off its box by up to the missile's radius less 1 (half and all of
	// its radius + m - 2 across, sixteen points): a missile meets a body when their boxes overlap, so a body by a corner,
	// to whose middle no line passes with the missile's width to spare, is met by a line off its middle; each by boxes
	// (BoxReach). PLAN.md, MAP11: "The place by the booth's door, mended"; the engine's rays, MODE 11. The point aimed
	// at and whether it is in the body's box: reachAt, reachInBox. The trial's bot (BOOTH) aims at the middle only, by
	// round margins (Reach), as it did.
	Vector2 reachAt;
	bool reachInBox;
	bool ReachBody(Vector2 eye, Vector2 q, double rad, double m, out double ang)
	{
		reachAt = q;
		reachInBox = true;
		if (!eleven) return Reach(eye, q, m, ang);
		if (BoxReach(eye, q, m, ang)) return true;
		for (int k = 1; k <= 2; k++)
			for (int i = -1; i <= 1; i++)
				for (int j = -1; j <= 1; j++)
				{
					reachAt = q + (i, j) * (rad - 2) * k / 2;
					if ((i || j) && BoxReach(eye, reachAt, m, ang)) return true;
				}
		if (m <= 0) return false;
		reachInBox = false;
		double o = rad + m - 2;
		for (int i = -2; i <= 2; i++)
			for (int j = -2; j <= 2; j++)
			{
				if (abs(i) < 2 && abs(j) < 2) continue;
				reachAt = q + (i, j) * o / 2;
				if (BoxReach(eye, reachAt, m, ang)) return true;
			}
		return false;
	}
	// the survey's question: does some ray from `eye`, through any point of either opening at the face, come back
	// within r of q before it stops?
	bool SurveySees(Vector2 eye, Vector2 q, double r)
	{
		for (int xf = -71; xf <= 71; xf++)
		{
			if (xf > -9 && xf < 9) continue;
			Vector2 d = (xf - eye.x, FACE_Y - eye.y);
			int k = Cast(eye, d);
			if (k <= 1) continue;
			if (PtSeg(q, castStart, castEnd) <= r) return true;
		}
		return false;
	}
	// the eye places the shooter may step to
	Array<double> eyeX, eyeY;
	void Eyes() { for (int y = 704; y <= 752; y += 16) for (int x = -32; x <= 32; x += 8) { eyeX.Push(x); eyeY.Push(y); } }

	// where a monster stands (the bins of MODE 4 and 5)
	static string BinName(int b)
	{
		static const string n[] = { "pane", "rail", "machine", "behind", "aisle", "south", "pens", "closet", "other" };
		return n[clamp(b, 0, 8)];
	}
	int Bin(Actor a)
	{
		Vector2 p = Lo(a.pos.xy);
		if (eleven)
		{
			string rg = Region(a);
			if (rg == "pens") return 6;
			if (rg == "closet") return 7;
			if (rg != "hall" && rg != "booth") return 8;
		}
		double ax = abs(p.x), near = BX2 + a.radius + 24;
		if (p.y < 0) return 6;
		if (abs(p.x) > HalfW(p.y)) return 7;
		if (p.y > RAIL_Y) return 8;
		if (ax <= near && p.y >= BY1 - 16) return 0;            // pressed to the booth's side panes
		if (p.y >= RAIL_Y - a.radius - 24) return 1;              // along the rail
		if (ax <= near && p.y >= MY1) return 2;                  // pressed to the machine's side
		if (ax < 112 && p.y < MY1) return 3;                      // south of the machine, in its shadow
		if (p.y >= MY1) return 4;                                 // the aisles
		return 5;                                                  // the south part
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("BoothTestDone")) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			r = BoothRule.Get();
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			eleven = level.mapname ~== "MAP11";
			if (eleven) org = (400, 1680);
			Obstacles();
			Eyes();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			int pairs = 0, hungPairs = 0;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsPair()) { pairs++; if (d.frame) hungPairs++; }
				else if (d.args[1] == 1) red = d;
			}
			for (int i = 0; i < r.company.Size(); i++) company.Push(r.company[i]);
			if (r.vile) company.Push(r.vile);
			if (eleven)
			{
				// (MODE 1: the walk's own until it hands over; 3 views: god, unseen; 4, 5, 6 the fights: buddha)
				if (mode == 3) mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
				else if (mode == 4 || mode == 5 || mode == 6) mo.player.cheats |= CF_BUDDHA;
				else if (mode >= 7) mo.player.cheats |= CF_GODMODE;
				if (mode >= 3) ClearOthers();
			}
			else
			{
				mo.player.cheats |= (mode == 1 || mode == 3) ? CF_GODMODE : CF_BUDDHA;
				if (mode == 1) mo.player.cheats |= CF_NOTARGET;
			}
			Info("start " .. Where(mo) .. String.Format("; ORANGE leaves %d, hung %d (121 onto 122: %d); RED %d; %d in the pens, the arch-vile %d; the booth's door %.0f high",
				pairs, hungPairs, LinkedTo(121, 122) && LinkedTo(122, 121), red != null, r.company.Size(), r.vile != null, DoorHeight(BoothRule.BOOTH_DOOR_TAG)));
			if (mode == 2)
			{
				for (int i = 0; i < company.Size(); i++) if (company[i]) { company[i].ClearCounters(); company[i].Destroy(); }
				company.Clear();
				r.doorWant = -1;
			}
		}
		Watch();
		cur = 2;
		if (eleven)
		{
			if (mode == 1) WalkFight(mo);
			else if (mode == 3) Views11(mo);
			else if (mode == 4 || mode == 6) TheFight(mo);
			else if (mode == 5) Alone(mo);
			else if (mode == 7) AgainstModel(mo);
			else if (mode == 8) Words(mo);
			else if (mode == 9) Visiting(mo);
			else if (mode == 10) SaveLoad(mo);
			else if (mode == 11) Nook(mo);
			else if (mode == 13) Notice(mo);
			if (mode != 4 && mode != 6 && !fighting) Drive(mo);
			return;
		}
		if (mode == 1) Views(mo);
		else if (mode == 2) Passes(mo);
		else if (mode == 3) TheWalk(mo);
		else if (mode == 4) TheFight(mo);
		else if (mode == 5) Alone(mo);
		else if (mode == 6) Nook(mo);
		if (mode != 4) Drive(mo);
	}
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }

	override void WorldLoaded(WorldEvent e)
	{
		if (!e.IsSaveGame) return;
		// a save loaded (MAP11 MODE 10): the handlers again, should their pointers not have come back with it
		if (!h) h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!r) r = BoothRule.Get();
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (e.IsSaveGame || !Testing() || !tic || (mo && mo.FindInventory("BoothTestDone"))) return;
		if (eleven && mode == 1)
		{
			Check("levelEnds", h.wayOutBuilt && handBack, String.Format("at tic %d, next %s", tic, e.NextMap));
			Done("walk");
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		else if (mode == 3 && !eleven)
		{
			Check("levelEnds", h.wayOutBuilt, String.Format("at tic %d, next %s", tic, e.NextMap));
			Done("walk");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("BoothTestDone", 1);
	}

	// === MODE=1: views (set up at 10 + 70 n, posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ====
	const NVIEWS = 11;
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (Lo(mo.pos.xy) - (x, y)).Length() < 1, Where(mo) .. "; " .. SaidNow());
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	Array<Actor> still;
	Array<string> stillName;
	// which of the still monsters the survey's geometry finds from his eye, and which the engine's traces hit
	void Sees(Actor mo, int n)
	{
		if (tic != 30 + 70 * n) return;
		Vector2 eye = Lo(mo.pos.xy);
		string geo = "", eng = "";
		int ng = 0, ne = 0;
		Array<Actor> hitBy;
		for (double xf = -71.5; xf <= 71.5; xf += 0.5)
		{
			if (xf > -8.5 && xf < 8.5) continue;
			double ang = VectorAngle(xf - eye.x, FACE_Y - eye.y);
			FLineTraceData d;
			mo.LineTrace(ang, 4096, 0, 0, SHOOTZ, 0, 0, d);
			if (d.HitType == FLineTraceData.TRACE_HitActor && d.NumPortals >= 1 && hitBy.Find(d.HitActor) == hitBy.Size()) hitBy.Push(d.HitActor);
		}
		for (int i = 0; i < still.Size(); i++)
		{
			bool g = SurveySees(eye, Lo(still[i].pos.xy), still[i].radius);
			bool en = hitBy.Find(still[i]) < hitBy.Size();
			if (g) { ng++; geo = geo .. " " .. stillName[i]; }
			if (en) { ne++; eng = eng .. " " .. stillName[i]; }
		}
		Info(String.Format("view %d from (%.0f,%.0f): the survey's geometry sees %d:%s; the engine's traces through the pair hit %d:%s", n, eye.x, eye.y, ng, geo, ne, eng));
		Check(String.Format("view%dSurveyAgrees", n), geo == eng, "the same monsters by geometry and by the engine's traces");
	}
	void Place(string cls, string name, double x, double y)
	{
		Actor a = Make(cls, x, y, 270);
		Freeze(a);
		still.Push(a);
		stillName.Push(name);
	}
	void Views(Actor mo)
	{
		View(mo, 0, -32, 752, 90, "from the slit at x -32: the pair, the hall empty (the company shut in its pens)");
		View(mo, 1, 0, 752, 90, "... from the slit at x 0");
		View(mo, 2, 32, 752, 90, "... from the slit at x 32");
		if (Set(3))
		{
			// pressed to the pane; at the machine's face 200 south of the booth; in the aisle's middle; east and west
			Place("DoomImp", "impEastPane", BX2 + 20, 720);
			Place("Fatso", "mancubusEastMachine", BX2 + 48, BY1 - 200);
			Place("DoomImp", "impEastAisle", 150, 640);       // (where neither hides the other from the traces)
			Place("DoomImp", "impWestPane", BX1 - 20, 720);
			Place("Fatso", "mancubusWestMachine", BX1 - 48, BY1 - 200);
			Place("DoomImp", "impWestAisle", -150, 640);
		}
		View(mo, 3, -32, 752, 90, "still monsters: an imp pressed to each side pane (x +-68, y 720), a mancubus at each machine face 200 south of the booth (x +-96, y 472), an imp in each aisle north of it (x +-150, y 640); from the slit at x -32");
		Sees(mo, 3);
		View(mo, 4, 0, 752, 90, "... from the slit at x 0");
		Sees(mo, 4);
		View(mo, 5, 32, 752, 90, "... from the slit at x 32");
		Sees(mo, 5);
		if (Set(6)) { ClearMade(); still.Clear(); stillName.Clear(); }
		View(mo, 6, -160, 520, 60, "the booth from the west aisle, its door open (the arms on the floor between)");
		if (Set(7)) r.doorWant = -1;
		View(mo, 7, -160, 520, 60, "... its door shut");
		if (tic == 45 + 70 * 7) Check("doorShutForView", DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1, String.Format("%.0f high", DoorHeight(BoothRule.BOOTH_DOOR_TAG)));
		View(mo, 8, 0, 744, 270, "in the booth, the machine's face: the levers RELEASE (west) and HALL LIVE (east)");
		View(mo, 9, 0, 40, 90, "the hall from the south: the machine, the booth on it, the rail, the pair beyond");
		View(mo, 10, 0, 880, 90, "the pair from the track: ORANGE in 121 and 122");
		// the live fight: HALL LIVE by a real press, him at the slit in buddha
		int lv = 10 + 70 * NVIEWS;
		if (tic == lv)
		{
			mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);
			mo.player.cheats |= CF_BUDDHA;
			Pose(mo, 24, 704, 270);
			PressUse(mo);
			Check("liveLeverPulled", r.companyOpen && Said("HALL LIVE"), SaidNow());
		}
		if (tic == lv + 1) Pose(mo, 0, 752, 90);
		if (tic > lv + 1 && tic < lv + 2200) { mo.SetOrigin((org.x, 752 + org.y, mo.pos.z), false); mo.angle = 90; mo.pitch = 0; mo.vel.xy = (0, 0); }
		for (int k = 0; k < 3; k++)
		{
			static const int secs[] = { 10, 30, 60 };
			if (tic == lv + 35 * secs[k] - 5)
			{
				int alive = 0, hall = 0;
				for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0) { alive++; if (Region(company[i]) == "hall") hall++; }
				Info(String.Format("live view %d s after HALL LIVE: from the slit at x 0; %d alive, %d in the hall; his health %d", secs[k], alive, hall, mo.health));
			}
		}
		if (tic == lv + 2150) { mo.GiveInventory("Allmap", 1); Info("view: the automap"); }
		if (tic == lv + 2200) Done("views");
	}

	// === MODE=2: what passes the pane and the slit ==================================================================
	Actor mon;
	int woke, dmgEvents;
	double maxZ, maxVz, maxY;
	int StoppedNow(Actor mo) { let g = Glass(mo); return g ? g.stopped : 0; }
	int stopped0, stoppedDmg0, claws0, touches0;
	string FireNote;
	// a. a monster outside the east pane, `dist` from him, facing him, asleep: does it wake by sight; his damage in n tics.
	// kind 0: far off (it wakes; no harm); 1 pressed to the pane, its claw; 2 a mancubus off the pane, its missiles' touch:
	// under the glass (ajar_booth_glass 1) no harm; under the engine's way (0) a claw hurts him, a touch is told
	void Outside(Actor mo, string name, string cls, double hx, double dist, int n, int kind, int glass = 1)
	{
		if (At())
		{
			ClearMade();
			ClearHurt();
			SetGlass(glass);
			stopped0 = StoppedNow(mo);
			let g0 = Glass(mo);
			if (g0) { stoppedDmg0 = g0.stoppedDmg; claws0 = g0.claws; touches0 = g0.touches; }
			Pose(mo, hx, 720, 0);
			Heal(mo);
			mo.player.cheats &= ~CF_NOTARGET;
			mon = Make(cls, hx + dist, 720, 180);
			woke = 0;
			maxZ = 0;
		}
		if (Seg(n))
		{
			Pose(mo, hx, 720, 0);
			if (!woke && mon && mon.target == mo) woke = tt + 1;
			if (tt == n - 1)
			{
				int dmg;
				string by;
				int k = HurtCount(mo, dmg, by);
				int fired = 0, atPane = 0;
				for (int i = 0; i < recs.Size(); i++)
				{
					if (recs[i].firer != mon) continue;
					fired++;
					if (recs[i].ended && recs[i].endPos.x > BX2 - 1 && recs[i].endPos.x < BX2 + 40) atPane++;
				}
				int puffs = 0, puffsAtPane = 0;
				let pi = ThinkerIterator.Create("BulletPuff");
				Actor pf;
				while (pf = Actor(pi.Next())) { puffs++; if (pf.pos.x > BX2 - 2 && pf.pos.x < BX2 + 8) puffsAtPane++; }
				let g = Glass(mo);
				string info = String.Format("ajar_booth_glass %d: %s at %.0f from him (him at x %.0f, it at x %.0f): %s; its missiles %d, burst at the pane %d; puffs %d, at the pane %d; it ends %s; he was hurt %d times, %d (%s); the glass stopped %d (%d), of them claws %d, touches %d",
					glass, cls, dist, hx, hx + dist, woke ? String.Format("woke by sight at tic %d", woke) : "did not wake", fired, atPane, puffs, puffsAtPane, Where(mon), k, dmg, by,
					StoppedNow(mo) - stopped0, g ? g.stoppedDmg - stoppedDmg0 : 0, g ? g.claws - claws0 : 0, g ? g.touches - touches0 : 0);
				Info(name .. ": " .. info);
				if (kind == 0)
				{
					Check(name .. "Woke", woke > 0, info);
					Check(name .. "NoHarmThroughThePane", k == 0, info);
				}
				else
				{
					Console.Printf("AJARTEST pressed %s glass=%d hurt=%d dmg=%d stopped=%d", name, glass, k, dmg, StoppedNow(mo) - stopped0);
					if (glass) Check(name .. "Glass1NoHarm", k == 0 && woke > 0 && (kind == 2 || StoppedNow(mo) - stopped0 > 0), info);
					else if (kind == 1) Check(name .. "Glass0Hurts", k > 0, info);
				}
				mo.player.cheats |= CF_NOTARGET;
				SetGlass(1);
			}
		}
	}
	// b. the arch-vile outside the east pane in his sight, under the switch `glass` (ajar_booth_glass)
	int vileHits, vileFireHits, vileDmg, vileFireDmg, firesBeyond;
	void Vile(Actor mo, double hx, int blast)
	{
		if (At())
		{
			ClearMade();
			ClearHurt();
			SetGlass(blast);
			Pose(mo, hx, 720, 0);
			Heal(mo);
			mo.player.cheats &= ~CF_NOTARGET;
			mon = Make("Archvile", 140, 720, 180);
			mon.target = mo;
			mon.SetState(mon.SeeState);
			maxZ = 0; maxVz = 0;
			stopped0 = StoppedNow(mo);
		}
		if (Seg(700))
		{
			mo.SetOrigin((hx, 720, mo.pos.z), false);
			mo.vel.xy = (0, 0);
			mo.angle = 0;
			maxZ = max(maxZ, mo.pos.z);
			maxVz = max(maxVz, mo.vel.z);
			if (tt == 699)
			{
				vileHits = vileFireHits = vileDmg = vileFireDmg = firesBeyond = 0;
				for (int i = 0; i < hurtThing.Size(); i++)
				{
					if (hurtThing[i] != mo) continue;
					if (hurtInf[i] is "ArchvileFire" || (!hurtInf[i] && hurtSrc[i] is "Archvile"))
					{
						vileFireHits++;
						vileFireDmg += hurtDmg[i];
						if (BoothGlass.PaneBetween((hurtInfX[i], hurtInfY[i]), mo.pos.xy)) firesBeyond++;
					}
					else if (hurtSrc[i] is "Archvile") { vileHits++; vileDmg += hurtDmg[i]; }
				}
				string info = String.Format("him at x %.0f (%.0f from the pane), ajar_booth_glass %d: the vile's direct hits %d (%d), its fire's blasts %d (%d; the fire beyond the pane %d times); stopped by the glass %d; his highest z %.1f, upward speed %.1f; the vile ends %s",
					hx, BX2 - hx, blast, vileHits, vileDmg, vileFireHits, vileFireDmg, firesBeyond, StoppedNow(mo) - stopped0, maxZ, maxVz, Where(mon));
				Info("arch-vile: " .. info);
				Console.Printf("AJARTEST vile x=%.0f glass=%d hits=%d dmg=%d fireHits=%d fireDmg=%d fireBeyond=%d maxZ=%.1f maxVz=%.1f", hx, blast, vileHits, vileDmg, vileFireHits, vileFireDmg, firesBeyond, maxZ, maxVz);
				Check(String.Format("vileHurtsThroughGlassAt%.0fGlass%d", BX2 - hx, blast), vileHits > 0, info);
				mo.player.cheats |= CF_NOTARGET;
				SetGlass(1);
			}
		}
	}
	// c. a rocket bursting 40 from him: outside the east pane (`inside` false) or inside the booth; his or a monster's
	BoothShot cShot;
	Actor zombie;
	void Burst(Actor mo, string name, bool inside, bool his, int blast, bool expectHurt)
	{
		if (At())
		{
			ClearMade();
			ClearHurt();
			SetGlass(blast);
			Heal(mo);
			stopped0 = StoppedNow(mo);
			// the burst: a rocket (radius 11) stops 11 short of the pane, at x 59 outside or 37 inside
			double bx = inside ? BX2 - 11 : BX2 + 11;
			double hx = bx - 40;
			Pose(mo, hx, 720, 0);
			zombie = his ? null : Make("ZombieMan", 200, 100, 90);
			if (zombie) Freeze(zombie);
			Actor m = Actor.Spawn("Rocket", (inside ? hx + 30 : 140, 720, mo.pos.z + 32));
			m.target = his ? mo : zombie;
			m.angle = inside ? 0 : 180;
			m.Vel3DFromAngle(m.Speed, m.angle, 0);
			cShot = Track(m);
		}
		if (Seg(40))
		{
			if (tt == 39)
			{
				int dmg;
				string by;
				int k = HurtCount(mo, dmg, by);
				double hx0 = (inside ? BX2 - 11 : BX2 + 11) - 40;
				string info = String.Format("ajar_booth_glass %d: %s rocket %s, burst at (%.1f,%.1f), %.1f from where he stood (%.1f,720; at the end at (%.1f,%.1f)); he was hurt %d times, %d (%s); the glass stopped %d",
					blast, his ? "his" : "a zombieman's", inside ? "inside the booth" : "outside the pane", cShot.endPos.x, cShot.endPos.y, abs(cShot.endPos.x - hx0), hx0, mo.pos.x, mo.pos.y,
					k, dmg, by, StoppedNow(mo) - stopped0);
				Check(name, cShot.ended && (expectHurt ? dmg > 0 : dmg == 0), info);
				SetGlass(1);
			}
		}
	}
	// d. a monster at a place along the rail or by the booth's corners, awake, him at the slit: his damage in 10 s
	void InThrough(Actor mo, string cls, Vector2 p, int k)
	{
		if (At())
		{
			ClearMade();
			ClearHurt();
			Pose(mo, 0, 752, 90);
			Heal(mo);
			mo.player.cheats &= ~CF_NOTARGET;
			mon = Make(cls, p.x, p.y, 90);
			mon.target = mo;
			mon.SetState(mon.SeeState);
		}
		if (Seg(350))
		{
			mo.SetOrigin((0, 752, mo.pos.z), false);
			mo.vel.xy = (0, 0);
			if (tt == 349)
			{
				int dmg;
				string by;
				int n = HurtCount(mo, dmg, by);
				int fired = 0;
				for (int i = 0; i < recs.Size(); i++) if (recs[i].firer == mon) fired++;
				Check(String.Format("slitStops%s%d", cls, k), n == 0, String.Format("%s from (%.0f,%.0f), now %s; its missiles %d; he was hurt %d times, %d (%s)", cls, p.x, p.y, Where(mon), fired, n, dmg, by));
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	// e. his shot from (ex, 752) at the face point xf: cls null a bullet
	FLineTraceData trace;
	void Through(Actor mo, string what, class<Actor> cls, double ex, double xf, int blast = 1)
	{
		Vector2 eye = (ex, 752);
		Vector2 d = (xf - ex, FACE_Y - 752);
		double ang = VectorAngle(d.x, d.y);
		if (At())
		{
			ClearMade();
			ClearHurt();
			SetGlass(blast);
			Pose(mo, ex, 752, ang);
			Heal(mo);
			stopped0 = StoppedNow(mo);
			cShot = null;
			if (cls) cShot = Track(mo.SpawnPlayerMissile(cls, ang, noautoaim: true));
			else
			{
				mo.LineTrace(ang, 8192, 0, TRF_THRUACTORS, SHOOTZ, 0, 0, trace);
				mo.LineAttack(ang, 8192, 0, 10, 'Hitscan', "BulletPuff");
			}
		}
		if (Seg(cls ? 80 : 3))
		{
			mo.SetOrigin((ex, 752, mo.pos.z), false);
			mo.vel.xy = (0, 0);
			if (tt == (cls ? 79 : 2))
			{
				double rad = cls ? GetDefaultByType(cls).radius : 0;
				int fate0 = Cast(eye, d);
				Vector2 end0 = castEnd, st0 = castStart;
				int fateM = Cast(eye, d, rad);
				double p720 = 1e9, p512 = 1e9;
				if (fate0 >= 2)
				{
					if (end0.y <= 720) p720 = XAt(st0, -d, 720);
					if (end0.y <= 512) p512 = XAt(st0, -d, 512);
				}
				int dmg;
				string by;
				int k = HurtCount(mo, dmg, by);
				string pred = String.Format("the survey: %s (with its radius %.0f: %s), x at y 720 %s, at y 512 %s, stops at (%.1f,%.1f)", FateName(fate0), rad, FateName(fateM),
					p720 < 1e8 ? String.Format("%.1f", p720) : "-", p512 < 1e8 ? String.Format("%.1f", p512) : "-", end0.x, end0.y);
				string name = String.Format("shot%s%sFrom%dAt%d", what, blast ? "" : "Glass0", int(ex), int(xf));
				bool ok;
				string seen;
				if (!cls)
				{
					bool back = trace.NumPortals >= 1;
					Vector2 hl = trace.HitLocation.xy, hd = trace.HitDir.xy;
					double o720 = back && hl.y <= 720 && hd.y < 0 ? hl.x + hd.x * (720 - hl.y) / hd.y : 1e9;
					double o512 = back && hl.y <= 512 && hd.y < 0 ? hl.x + hd.x * (512 - hl.y) / hd.y : 1e9;
					seen = String.Format("the bullet: %d portal(s), ends at (%.1f,%.1f), x at y 720 %s, at y 512 %s", trace.NumPortals, hl.x, hl.y,
						o720 < 1e8 ? String.Format("%.1f", o720) : "-", o512 < 1e8 ? String.Format("%.1f", o512) : "-");
					if (fate0 == 0) ok = !back;
					else if (fate0 == 1) ok = hl.y > FACE_Y - 4;
					else if (fate0 == 3) ok = back && RegionAt(hl) == "booth";
					else ok = back && (p720 > 1e8 || abs(o720 - p720) < 2) && (p512 > 1e8 || abs(o512 - p512) < 2) && (hl - end0).Length() < 4;
				}
				else
				{
					bool burstOut = cShot && cShot.ended && !cShot.crossed;
					seen = cShot ? String.Format("the missile: %s, %s; x at y 720 %s, at y 512 %s; burst at (%.1f,%.1f) %s%s",
						cShot.crossed ? String.Format("came back at (%.1f,%.1f) heading %.1f", cShot.outPos.x, cShot.outPos.y, cShot.outAng) : "did not come back",
						cShot.ended ? "burst" : "still flying",
						cShot.got720 ? String.Format("%.1f", cShot.x720) : "-", cShot.got512 ? String.Format("%.1f", cShot.x512) : "-",
						cShot.endPos.x, cShot.endPos.y, RegionAt(cShot.endPos.xy), cShot.hit ? String.Format(", it hit %s for %d", Who(cShot.hit), cShot.hitDmg) : "") : "no missile";
					if (!cShot) ok = fateM == 0;        // (it burst as it was fired: on the slit's side or the pane, at his face)
					else if (fateM == 0) ok = burstOut && cShot.endPos.y > RAIL_Y - 30 && cShot.endPos.y < SLIT_N + 1;
					else if (fateM == 1) ok = cShot.ended && cShot.endPos.y > FACE_Y - 30;
					else if (fateM == 3) ok = cShot.crossed && cShot.ended && RegionAt(cShot.endPos.xy) == "booth";
					else
					{
						// against the survey's line where it got to; where it stops, when its radius does not change the fate
						bool c720 = !cShot.got720 || p720 > 1e8 || abs(cShot.x720 - p720) < 2;
						bool c512 = !cShot.got512 || p512 > 1e8 || abs(cShot.x512 - p512) < 2;
						bool same = fateM != fate0 || (cShot.got720 == (p720 < 1e8) && cShot.got512 == (p512 < 1e8) && (cShot.endPos.xy - end0).Length() < rad + 24);
						ok = cShot.crossed && cShot.ended && c720 && c512 && same;
					}
				}
				string hurt = String.Format("he was hurt %d times, %d (%s); the glass stopped %d", k, dmg, by, StoppedNow(mo) - stopped0);
				Check(name, ok, pred .. "; " .. seen .. "; " .. hurt);
				// come back onto the north face, it bursts just outside the slit: no pane between, the glass or not
				if (what == "RocketOwnPaneOutside") Check(name .. "HurtsHim", dmg > 0, hurt);
				SetGlass(1);
			}
		}
	}
	// f. across the rail: his shot from (x, from) heading ang; it must get past y 768 by 48 the other way
	void Rail(Actor mo, string what, class<Actor> cls, double fromY, double ang)
	{
		if (At())
		{
			ClearMade();
			ClearHurt();
			Pose(mo, -120, fromY, ang);
			Heal(mo);
			cShot = null;
			if (cls) cShot = Track(mo.SpawnPlayerMissile(cls, ang, noautoaim: true));
			else mo.LineTrace(ang, 8192, 0, 0, SHOOTZ, 0, 0, trace);
			maxY = fromY;
		}
		if (Seg(cls ? 60 : 2))
		{
			Pose(mo, -120, fromY, ang);
			if (cShot && cShot.mo) maxY = ang > 180 ? min(maxY, cShot.mo.pos.y) : max(maxY, cShot.mo.pos.y);
			if (tt == (cls ? 59 : 1))
			{
				double far = cls ? (cShot && cShot.ended ? cShot.endPos.y : maxY) : trace.HitLocation.y;
				if (cls && cShot && !cShot.ended) far = maxY;
				bool past = ang > 180 ? far < RAIL_Y - 48 : far > RAIL_Y + 48;
				Check(String.Format("rail%s%s", what, ang > 180 ? "Southward" : "Northward"), past,
					String.Format("from (-120,%.0f) heading %.0f: %s at y %.1f", fromY, ang, cls ? (cShot && cShot.ended ? "burst" : "reached") : "the bullet ends", far));
			}
		}
	}
	// f. a cacodemon, a lost soul with him in plain sight on the track: do they cross the rail in 20 s?
	void RailBody(Actor mo, string cls)
	{
		if (At())
		{
			ClearMade();
			ClearHurt();
			Pose(mo, -120, 900, 270);
			Heal(mo);
			mo.player.cheats &= ~CF_NOTARGET;
			mon = Make(cls, -120, 600, 90);
			mon.target = mo;
			mon.SetState(mon.SeeState);
			maxY = 0;
		}
		if (Seg(700))
		{
			Pose(mo, -120, 900, 270);
			if (mon) maxY = max(maxY, mon.pos.y + mon.radius);
			if (tt == 699)
			{
				Check("railStops" .. cls, maxY <= RAIL_Y + 1, String.Format("its far edge got to y %.1f (the rail at %d); now %s, it sees him %d", maxY, RAIL_Y, Where(mon), mon && mon.CheckSight(mo)));
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	void Passes(Actor mo)
	{
		if (At()) Pose(mo, 0, 720, 0);
		if (Seg(40) && tt == 39) Check("doorShut", DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1, String.Format("the booth's door %.0f high", DoorHeight(BoothRule.BOOTH_DOOR_TAG)));
		// a. (the east pane: the west face is mostly the door)
		Outside(mo, "imp", "DoomImp", 0, 96, 525, 0);
		Outside(mo, "shotgunGuy", "ShotgunGuy", 0, 96, 525, 0);
		Outside(mo, "demon", "Demon", 0, 96, 525, 0);
		// pressed to the pane, him pressed to its inside (x 32: the worst place), 10 s, the engine's way and the glass
		for (int gl = 0; gl <= 1; gl++)
		{
			Outside(mo, "demonPressed", "Demon", 32, 46, 350, 1, gl);
			Outside(mo, "impPressed", "DoomImp", 32, 36, 350, 1, gl);
			Outside(mo, "knightPressed", "HellKnight", 32, 40, 350, 1, gl);
			// a mancubus off the pane, firing at him pressed to it, 15 s: its middle 80 beyond the pane's face, 96 from
			// him (the most the north part's width, x 176, lets it stand)
			Outside(mo, "mancubusOffThePane", "Fatso", 32, 96, 525, 2, gl);
		}
		// b.
		Vile(mo, 0, 0);
		Vile(mo, 0, 1);
		Vile(mo, 32, 0);
		Vile(mo, 32, 1);
		// c.
		Burst(mo, "hisRocketOutsideGlass0", false, true, 0, true);
		Burst(mo, "hisRocketOutsideGlass1", false, true, 1, false);
		Burst(mo, "theirRocketOutsideGlass0", false, false, 0, true);
		Burst(mo, "theirRocketOutsideGlass1", false, false, 1, false);
		Burst(mo, "hisRocketInsideGlass1", true, true, 1, true);
		Burst(mo, "hisRocketInsideGlass0", true, true, 0, true);
		// d. 8 places: along the rail's south side and round the booth's corners
		static const string kinds[] = { "ShotgunGuy", "DoomImp", "Fatso" };
		static const double rads[] = { 20, 20, 48 };
		for (int i = 0; i < 3; i++)
		{
			// the rail's outer ends, the middles of the rail's runs, the booth's corners
			double rr = rads[i], y = RAIL_Y - rr - 2, cx = BX2 + rr + 2, ex = NW - rr - 2, mx = (cx + ex) / 2;
			InThrough(mo, kinds[i], (-ex, y), 0);
			InThrough(mo, kinds[i], (-mx, y), 1);
			InThrough(mo, kinds[i], (-cx, y), 2);
			InThrough(mo, kinds[i], (cx, y), 3);
			InThrough(mo, kinds[i], (mx, y), 4);
			InThrough(mo, kinds[i], (ex, y), 5);
			InThrough(mo, kinds[i], (-cx, BY1 - rr - 2), 6);
			InThrough(mo, kinds[i], (cx, BY1 - rr - 2), 7);
		}
		// e.
		static const string shots[] = { "", "Rocket", "PlasmaBall" };
		static const string shotNames[] = { "Bullet", "Rocket", "Plasma" };
		for (int s = 0; s < 3; s++)
			for (int ex = -32; ex <= 32; ex += 32)
				for (int p = 12; p <= 68; p += 28)
					for (int sg = -1; sg <= 1; sg += 2)
						Through(mo, shotNames[s], shots[s] != "" ? (class<Actor>)(shots[s]) : null, ex, sg * p);
		// his rocket bursting on his own north pane: from inside (x -32 at the face point -40), and come back onto it from
		// outside (the first eye place at y 752, x -20..20, and face point whose returned ray, a rocket's radius clear all
		// the way out, stops on the north pane's outer face)
		if (At())
		{
			paneBackX = paneBackEye = 0;
			bool found = false;
			for (int ex = -20; ex <= 20 && !found; ex += 4)
				for (int xf = -71; xf <= 71 && !found; xf++)
				{
					if (xf > -9 && xf < 9) continue;
					Vector2 dd = (xf - ex, FACE_Y - 752);
					if (Cast((ex, 752), dd, 11) == 2 && castEnd.y > RAIL_Y - 1 && abs(castEnd.x) > S2) { found = true; paneBackX = xf; paneBackEye = ex; }
				}
			Info(String.Format("a rocket that comes back onto the north pane from outside: from x %d at the face point %d (%s, stops at (%.1f,%.1f))", paneBackEye, paneBackX, found ? "found" : "none found", castEnd.x, castEnd.y));
		}
		Through(mo, "RocketOwnPaneInside", "Rocket", -32, -40, 0);
		Through(mo, "RocketOwnPaneInside", "Rocket", -32, -40, 1);
		Through(mo, "RocketOwnPaneOutside", "Rocket", paneBackEye, paneBackX, 0);
		Through(mo, "RocketOwnPaneOutside", "Rocket", paneBackEye, paneBackX, 1);
		// f.
		Rail(mo, "Rocket", "Rocket", 900, 270);
		Rail(mo, "Plasma", "PlasmaBall", 900, 270);
		Rail(mo, "Bullet", null, 900, 270);
		Rail(mo, "Rocket", "Rocket", 600, 90);
		Rail(mo, "Plasma", "PlasmaBall", 600, 90);
		Rail(mo, "Bullet", null, 600, 90);
		RailBody(mo, "Cacodemon");
		RailBody(mo, "LostSoul");
		if (At()) { ClearMade(); Done("passes"); }
	}
	int paneBackX, paneBackEye;
	bool againDone;
	int aliveAt5;
	int blockedTics;

	// === MODE=3: the walk ================================================================================================
	void Go(Actor mo, double x, double y, int n)
	{
		if (At()) WalkTo(x, y);
		if (Seg(n) && tt == n - 1 && (Lo(mo.pos.xy) - (x, y)).Length() > 24) Check(String.Format("reached%.0f_%.0f", x, y), false, Where(mo));
	}
	void GoW(Actor mo, double x, double y, int n)
	{
		if (At()) WalkToW(x, y);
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
	int Alive() { int n = 0; for (int i = 0; i < r.company.Size(); i++) if (r.company[i] && r.company[i].health > 0) n++; return n; }
	// awake: after him, or led towards a door by Ajar's sense (its target a lure: AjarSense, enemies.zs)
	int Awake(Actor mo) { int n = 0; for (int i = 0; i < r.company.Size(); i++) if (r.company[i] && (r.company[i].target == mo || r.company[i].target is "AjarLure")) n++; return n; }
	int Lured() { int n = 0; for (int i = 0; i < r.company.Size(); i++) if (r.company[i] && r.company[i].target is "AjarLure") n++; return n; }
	void TheWalk(Actor mo)
	{
		if (At()) Check("start", Region(mo) == "hall" && (mo.pos.xy - (-200, 160)).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 90)) < 1, Where(mo));
		Go(mo, -130, 400, 100);
		Go(mo, -130, 640, 80);
		Go(mo, -96, 720, 60);
		Go(mo, -20, 720, 60);
		if (At()) Check("inTheBooth", Region(mo) == "booth" && DoorHeight(BoothRule.BOOTH_DOOR_TAG) > 100, Where(mo) .. String.Format("; the door %.0f high; picked up: shotgun %d, chaingun %d, rocket launcher %d, plasma rifle %d, super shotgun %d",
			DoorHeight(BoothRule.BOOTH_DOOR_TAG), mo.CountInv("Shotgun"), mo.CountInv("Chaingun"), mo.CountInv("RocketLauncher"), mo.CountInv("PlasmaRifle"), mo.CountInv("SuperShotgun")));
		Go(mo, 24, 708, 40);
		Use(mo, 270);
		if (Seg(50) && tt == 49)
			Check("hallLive", r.companyOpen && DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1 && DoorHeight(BoothRule.COMPANY_TAG) > 100 && Said("HALL LIVE. The booth is sealed.") && Awake(mo) == 24,
				String.Format("the booth's door %.0f high, the shutter %.0f high, %d of 24 awake (%d of them led by a lure towards a door); %s", DoorHeight(BoothRule.BOOTH_DOOR_TAG), DoorHeight(BoothRule.COMPANY_TAG), Awake(mo), Lured(), SaidNow()));
		Go(mo, -24, 708, 40);
		Use(mo, 270);
		if (Seg(40) && tt == 39) Check("release", DoorHeight(BoothRule.BOOTH_DOOR_TAG) > 100 && Said("The booth is open."), String.Format("the booth's door %.0f high; %s", DoorHeight(BoothRule.BOOTH_DOOR_TAG), SaidNow()));
		Go(mo, 24, 708, 40);
		Use(mo, 270);
		// the company is in the hall now: one standing in the doorway holds the door up until it steps out (the rule asks
		// again every tic), so up to 5 s
		if (Seg(175))
		{
			if (tt == 0) { againDone = false; blockedTics = 0; }
			if (DoorHeight(BoothRule.BOOTH_DOOR_TAG) >= 1) blockedTics++;
			if (!againDone && (DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1 || tt == 174))
			{
				againDone = true;
				int inDoor = 0, inBooth = 0;
				string who = "";
				for (int i = 0; i < r.company.Size(); i++)
				{
					Actor a = r.company[i];
					if (!a || a.health <= 0) continue;
					bool under = abs(a.pos.x - (-52)) < 4 + a.radius && a.pos.y > 688 - a.radius && a.pos.y < 752 + a.radius;
					bool inside = Region(a) == "booth";
					if (inside) inBooth++;
					else if (under) inDoor++;
					if (inside || under)
						who = who .. String.Format("%s%s at (%.1f,%.1f) radius %.0f, %s%s", who != "" ? "; " : "", a.GetClassName(), a.pos.x, a.pos.y, a.radius,
							inside ? "its middle in the booth" : "its middle outside", under ? ", its body under the door" : "");
				}
				Check("hallLiveAgain", DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1 && DoorHeight(BoothRule.COMPANY_TAG) > 100 && inBooth == 0,
					String.Format("the booth's door %.0f high after %d tics (not shut for %d); in the doorway %d, in the booth %d%s", DoorHeight(BoothRule.BOOTH_DOOR_TAG), tt, blockedTics, inDoor, inBooth, who != "" ? ": " .. who : ""));
			}
		}
		// killed by script down to 6 alive: the arch-vile's shutter stays shut; one more, 5: it opens
		if (At()) { for (int i = 0; i < r.company.Size() && Alive() > 6; i++) if (r.company[i] && r.company[i].health > 0) Kill(r.company[i], mo); }
		if (Seg(5) && tt == 4) Check("vileShutAt6", Alive() == 6 && !r.vileOpen && DoorHeight(BoothRule.VILE_TAG) < 1, String.Format("%d alive; the shutter %.0f high", Alive(), DoorHeight(BoothRule.VILE_TAG)));
		if (At()) { for (int i = 0; i < r.company.Size(); i++) if (r.company[i] && r.company[i].health > 0) { Kill(r.company[i], mo); break; } aliveAt5 = Alive(); }
		// (by the check the vile may have raised one already: the count is the one the shutter opened on)
		if (Seg(45) && tt == 44) Check("vileShutterAt5", r.vileOpen && DoorHeight(BoothRule.VILE_TAG) > 50 && aliveAt5 <= 5, String.Format("%d alive at the kill, %d now; the shutter %.0f high at tic %d; the vile %s", aliveAt5, Alive(), DoorHeight(BoothRule.VILE_TAG), r.vileAt, Where(r.vile)));
		if (Seg(60))
		{
			// the rest and the vile, and whatever it raised
			for (int i = 0; i < r.company.Size(); i++) Kill(r.company[i], mo);
			Kill(r.vile, mo);
			if (tt == 59) Check("cellDoorAtAllDead", r.cellOpen && DoorHeight(BoothRule.CELL_TAG) > 50, String.Format("alive %d, the vile %d; the cell's door %.0f high", Alive(), r.vile && r.vile.health > 0, DoorHeight(BoothRule.CELL_TAG)));
		}
		Go(mo, -24, 708, 40);
		Use(mo, 270);
		if (Seg(30) && tt == 29) Check("releaseAfter", DoorHeight(BoothRule.BOOTH_DOOR_TAG) > 100, String.Format("%.0f", DoorHeight(BoothRule.BOOTH_DOOR_TAG)));
		Go(mo, -20, 720, 40);
		Go(mo, -96, 720, 40);
		Go(mo, -112, 600, 60);
		Go(mo, -112, 320, 100);
		Go(mo, -200, 320, 60);
		Go(mo, -360, 320, 60);
		if (At()) Check("intoTheCell", Region(mo) == "cell", Where(mo));
		Go(mo, -420, 320, 40);
		Use(mo, 180);
		if (At()) Check("tookRed", h.carried == red, SaidNow() .. "; " .. Where(mo));
		Go(mo, -200, 320, 100);
		Go(mo, -200, 144, 120);
		Go(mo, -900, 144, 220);
		Go(mo, -900, 320, 80);
		Front(mo, HOME, 40, 60);
		if (At()) Check("inTheNightRoomWithRed", Region(mo) == "night" && h.carried == red, Where(mo));
		UseF(mo, HOME);
		if (At()) Check("wayOutBuilt", red.frame == F(HOME) && h.wayOutBuilt && Said("That is the way out."), SaidNow());
		Ahead(mo, InAngle(HOME) + 180, 40);
		if (At()) Check("stillHere", false, "the level should have ended: " .. Where(mo));
	}

	// === MODE=4 and 5: the fight =========================================================================================
	int fStart, fWeapon, fRun, fEnd, fPulls, fHits, fKillsByHim, fKills, fSelf, fSelfEvents, fWaitTics, fWalkTics;
	int vileOpenAt, vileDiedAt, vileRaised, vileOnHim, vileOnHimDmg;
	Array<string> himCause;
	Array<int> himCauseDmg, himCauseN;
	Array<Actor> lastBy;
	Array<double> lastX, lastY;
	double margin;
	int lockUntil, ammoWas, lastFire;
	double lockAng, lockPitch;
	int aimedShots;              // MAP11: tics the bot aimed up or down
	int offShots[3];             // MAP11: shots fired at a body's middle, at a point off it in its box, off its box
	class<Actor> weaponCls;
	void HimHurt(string cause, int d)
	{
		int k = himCause.Find(cause);
		if (k == himCause.Size()) { himCause.Push(cause); himCauseDmg.Push(0); himCauseN.Push(0); }
		himCauseDmg[k] += d;
		himCauseN[k]++;
	}
	void FightHurt(WorldEvent e)
	{
		Actor t = e.Thing, src = e.DamageSource, inf = e.Inflictor;
		if (t.player)
		{
			string cause;
			// (a blast's event names no inflictor in this engine)
			if (src is "Archvile" || inf is "ArchvileFire") { cause = !inf || inf is "ArchvileFire" ? "the arch-vile's fire" : "the arch-vile"; vileOnHim++; vileOnHimDmg += e.Damage; }
			else if (!inf) cause = String.Format("a blast of %s", src ? src.GetClassName() : 'none');
			else if (BoothGlass.IsBlast(t, inf, src, 0)) cause = String.Format("a blast (%s of %s)", inf ? inf.GetClassName() : 'none', src ? src.GetClassName() : 'none');
			else cause = String.Format("%s of %s", inf ? inf.GetClassName() : 'none', src ? src.GetClassName() : 'none');
			HimHurt(cause, e.Damage);
			return;
		}
		int k = company.Find(t);
		if (k == company.Size()) return;
		lastBy[k] = src;
		if (src && src.player) fHits++;
		else if (src && src.bIsMonster) { fSelf += e.Damage; fSelfEvents++; }
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !fStart) return;
		int k = company.Find(e.Thing);
		if (k == company.Size()) return;
		fKills++;
		if (lastBy[k] && lastBy[k].player) fKillsByHim++;
		if (e.Thing is "Archvile" && !vileDiedAt) vileDiedAt = tic;
		if (eleven && !LiveCount())
		{
			Vector2 p = Lo(e.Thing.pos.xy);
			Info(String.Format("the last of the company died at %.1f s: %s at (%.1f,%.1f) (the trial's (%.1f,%.1f)), in %s (%s), by %s",
				(tic - fStart) / 35., e.Thing.GetClassName(), e.Thing.pos.x, e.Thing.pos.y, p.x, p.y, Region(e.Thing), BinName(Bin(e.Thing)), Who(lastBy[k])));
		}
	}
	override void WorldThingRevived(WorldEvent e)
	{
		if (!Testing() || !fStart || !e.Thing) return;
		if (company.Find(e.Thing) < company.Size()) vileRaised++;
	}
	int LiveCount() { int n = 0; for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0) n++; return n; }
	bool HittableAnywhere(Actor a)
	{
		double ang;
		for (int j = 0; j < eyeX.Size(); j++) if (ReachBody((eyeX[j], eyeY[j]), Lo(a.pos.xy), a.radius, margin, ang)) return true;
		return false;
	}
	// every 5 s: alive, hittable, where the others stand
	int lastSample;
	Array<double> sampX, sampY;
	Array<int> stillSince;
	void Sample(Actor mo, bool fight)
	{
		int alive = 0, hit = 0, still2 = 0, moved = 0, led = 0, ledRail = 0;
		Array<int> bins, allBins;
		for (int b = 0; b < 9; b++) { bins.Push(0); allBins.Push(0); }
		for (int i = 0; i < company.Size(); i++)
		{
			Actor a = company[i];
			if (!a || a.health <= 0) continue;
			alive++;
			int bn = Bin(a);
			allBins[bn]++;
			if (HittableAnywhere(a)) hit++;
			else bins[bn]++;
			if ((a.pos.xy - (sampX[i], sampY[i])).Length() < 16) { still2++; if (!stillSince[i]) stillSince[i] = tic - 175; }
			else { moved++; stillSince[i] = 0; }
			sampX[i] = a.pos.x;
			sampY[i] = a.pos.y;
			let s = AjarSense(a.FindInventory("AjarSense"));
			Vector2 lq = Lo(a.pos.xy);
			if (s && s.via) { led++; if (abs(lq.x) < 160 && lq.y > RAIL_Y - 96) ledRail++; }
		}
		string un = "", all = "";
		for (int b = 0; b < 9; b++)
		{
			if (bins[b]) un = un .. String.Format(" %s %d", BinName(b), bins[b]);
			if (allBins[b]) all = all .. String.Format(" %s %d", BinName(b), allBins[b]);
		}
		Console.Printf("AJARTEST sample t=%d alive=%d hittable=%d unhittable:%s | all:%s | still %d moved %d (in 5 s) | led by AjarSense %d, of them at the rail before the pair %d | their damage to each other %d (%d events)%s",
			(tic - fStart) / 35, alive, hit, un, all, still2, moved, led, ledRail, fSelf, fSelfEvents, fight ? String.Format(" | his pulls %d, hits %d, kills %d", fPulls, fHits, fKillsByHim) : "");
	}
	void StartFight(Actor mo)
	{
		for (int i = 0; i < company.Size(); i++) { lastBy.Push(null); sampX.Push(company[i].pos.x); sampY.Push(company[i].pos.y); stillSince.Push(0); }
		mo.player.cheats &= ~CF_NOTARGET;
		Pose(mo, 24, 708, 270);
		PressUse(mo);
		Check("leverPulled", r.companyOpen && Said("HALL LIVE"), SaidNow());
		fStart = tic;
		lastSample = tic;
	}
	void Refill(Actor mo)
	{
		static const string ammo[] = { "Shell", "RocketAmmo", "Cell" };
		for (int i = 0; i < 3; i++)
		{
			let inv = mo.FindInventory(ammo[i]);
			if (inv && inv.Amount < 40) inv.Amount = inv.MaxAmount;
		}
		let w = mo.player.ReadyWeapon;
		ammoWas = w && w.Ammo1 ? w.Ammo1.Amount : 0;
	}
	// the shooter, one tic
	void Bot(Actor mo)
	{
		let pp = PlayerPawn(mo);
		let w = pp.player.ReadyWeapon;
		// shots: the ammo it took
		int now = w && w.Ammo1 ? w.Ammo1.Amount : 0;
		if (now < ammoWas) fPulls += ammoWas - now;
		ammoWas = now;
		if (tic % 35 == 0) Refill(mo);
		pp.player.cmd.buttons = 0;
		pp.player.cmd.forwardmove = 0;
		pp.player.cmd.sidemove = 0;
		if (tic < lockUntil) { mo.angle = lockAng; mo.pitch = lockPitch; mo.vel.xy = (0, 0); return; }
		// MAP11 MODE 6, the booth open: what has come into it or stands at its door first, straight at it
		if (fReleased)
		{
			Actor nb = null;
			double nd = 1e9;
			for (int i = 0; i < company.Size(); i++)
			{
				Actor a = company[i];
				if (!a || a.health <= 0) continue;
				Vector2 q = Lo(a.pos.xy);
				if (Region(a) != "booth" && !(q.x > -130 && q.x < -40 && q.y > 640 && q.y < 790)) continue;
				double d = mo.Distance2D(a);
				if (d < nd) { nd = d; nb = a; }
			}
			if (nb)
			{
				double ang = mo.AngleTo(nb);
				FLineTraceData d;
				mo.LineTrace(ang, 1024, 0, 0, SHOOTZ, 0, 0, d);
				if (d.HitType == FLineTraceData.TRACE_HitActor && d.HitActor && d.HitActor.bIsMonster)
				{
					walking = false;
					mo.vel.xy = (0, 0);
					mo.angle = ang;
					mo.pitch = 0;
					pp.player.cmd.buttons = BT_ATTACK;
					if (pp.player.ReadyWeapon && ((pp.player.WeaponState & WF_WEAPONREADY) || (fWeapon == 4 && tic - lastFire == 3)))
					{
						pp.FireWeapon(null);
						lastFire = tic;
						lockAng = ang;
						lockUntil = tic + (fWeapon == 1 ? 4 : fWeapon == 3 ? 9 : 1);
						closeShots++;
					}
					return;
				}
			}
		}
		// what can be hit from here: the arch-vile first, else the least turn
		Actor best = null;
		double bestAng = 0, bestTurn = 1e9, bestPitch = 0;
		int bestOff = 0;
		for (int i = 0; i < company.Size(); i++)
		{
			Actor a = company[i];
			if (!a || a.health <= 0 || Region(a) == "pens" || Region(a) == "closet") continue;
			double ang;
			if (!ReachBody(Lo(mo.pos.xy), Lo(a.pos.xy), a.radius, margin, ang)) continue;
			double turn = abs(Actor.DeltaAngle(mo.angle, ang)) - (a is "Archvile" ? 1000 : 0);
			if (turn < bestTurn)
			{
				// the straight stretches checked by the engine: a trace at that heading meets a monster through the pair
				FLineTraceData d;
				double pit = 0;
				if (!reachInBox)
				{
					// (MAP11, a missile aimed off the body's box: no trace meets it there; the trace through the actors
					// must come back through the pair and pass the point aimed at, and the body stand across the missile's
					// height, 32..40 over the floor)
					Vector2 e = Lo(mo.pos.xy);
					double len = ((-reachAt.x, 2 * PORTAL_Y - reachAt.y) - e).Length();
					double z0 = a.pos.z - a.floorz;
					mo.LineTrace(ang, 4096, 0, TRF_THRUACTORS, SHOOTZ, 0, 0, d);
					if (d.NumPortals < 1 || d.Distance < len - 2 || z0 >= 40 || z0 + a.height <= 32) continue;
					best = a; bestAng = ang; bestTurn = turn; bestPitch = 0; bestOff = 2;
					continue;
				}
				mo.LineTrace(ang, 4096, 0, 0, SHOOTZ, 0, 0, d);
				if (eleven && (d.HitType != FLineTraceData.TRACE_HitActor || !d.HitActor || !d.HitActor.bIsMonster))
				{
					// MAP11: aimed up or down at its middle, as a player does (a cacodemon floats over the level shot)
					Vector2 q = Lo(a.pos.xy), e = Lo(mo.pos.xy);
					double len = ((-q.x, 2 * PORTAL_Y - q.y) - e).Length();
					pit = -atan2(a.pos.z + a.height / 2 - (mo.pos.z + SHOOTZ), len);
					mo.LineTrace(ang, 4096, pit, 0, SHOOTZ, 0, 0, d);
				}
				if (d.HitType != FLineTraceData.TRACE_HitActor || d.NumPortals < 1 || !d.HitActor || !d.HitActor.bIsMonster) continue;
				best = a; bestAng = ang; bestTurn = turn; bestPitch = pit; bestOff = (reachAt - Lo(a.pos.xy)).Length() < 0.01 ? 0 : 1;
			}
		}
		if (best)
		{
			walking = false;
			mo.vel.xy = (0, 0);
			mo.angle = bestAng;
			mo.pitch = bestPitch;
			if (bestPitch != 0) aimedShots++;
			pp.player.cmd.buttons = BT_ATTACK;
			// ready, or (the plasma rifle) held down: its A_ReFire, 3 tics after a shot, fires again while the trigger is
			// held (the button set here does not reach the weapon's own A_ReFire: measured, a shot every 23 tics)
			if (pp.player.ReadyWeapon && ((pp.player.WeaponState & WF_WEAPONREADY) || (fWeapon == 4 && tic - lastFire == 3)))
			{
				pp.FireWeapon(null);
				lastFire = tic;
				offShots[bestOff]++;
				lockAng = bestAng;
				lockPitch = bestPitch;
				lockUntil = tic + (fWeapon == 1 ? 4 : fWeapon == 3 ? 9 : 1);
			}
			return;
		}
		// nothing from here: the nearest eye place from which something can be hit
		if (walking) { fWalkTics++; Drive(mo); return; }
		if (tic % 4) { fWaitTics++; return; }
		double bd = 1e9;
		int bj = -1;
		for (int j = 0; j < eyeX.Size(); j++)
		{
			double dd = (Lo(mo.pos.xy) - (eyeX[j], eyeY[j])).Length();
			if (dd >= bd || dd < 4) continue;
			for (int i = 0; i < company.Size(); i++)
			{
				Actor a = company[i];
				double ang;
				if (!a || a.health <= 0) continue;
				if (ReachBody((eyeX[j], eyeY[j]), Lo(a.pos.xy), a.radius, margin, ang)) { bd = dd; bj = j; break; }
			}
		}
		if (bj >= 0) { WalkTo(eyeX[bj], eyeY[bj]); fWalkTics++; Drive(mo); }
		else fWaitTics++;
	}
	void TheFight(Actor mo)
	{
		if (At())
		{
			int v = CVar.GetCVar("ajar_booth_case").GetInt();
			fWeapon = v / 10;
			fRun = v % 10;
			static const string weapons[] = { "", "Shotgun", "", "RocketLauncher", "PlasmaRifle" };
			static const double margins[] = { 0, 0, 0, 12, 14 };
			string wn = weapons[clamp(fWeapon, 0, 4)];
			if (wn == "") { wn = "Shotgun"; fWeapon = 1; }
			margin = margins[fWeapon];
			mo.GiveInventory(wn, 1);
			mo.GiveInventory("Shell", 50);
			mo.GiveInventory("RocketAmmo", 50);
			mo.GiveInventory("Cell", 300);
			mo.A_SelectWeapon(wn);
			Info(String.Format("fight: weapon %s, run %d; the bot's margin at every edge %.0f", wn, fRun, margin));
		}
		if (Seg(40)) { }
		if (At()) StartFight(mo);
		if (Seg(9 * fRun + 1)) { Refill(mo); }
		if (Seg(8400))
		{
			if (!fEnd)
			{
				if (eleven && mode == 6 && !fReleased && tic - fStart >= 350) Release(mo);
				Bot(mo);
				if (r.vileOpen && !vileOpenAt) vileOpenAt = tic;
				if (r.cellOpen) fEnd = tic;
				if (tic - lastSample >= 175) { lastSample = tic; Sample(mo, true); }
				if (eleven) { TrackWatch(); StallWatch(mo); }
			}
			if (fEnd || tt == 8399) { cutStart.Push(segStart); cutLen.Push(tt + 1); FightReport(mo); }
		}
	}
	void FightReport(Actor mo)
	{
		if (summary != "") return;
		Sample(mo, true);
		int alive = LiveCount();
		double secs = (fEnd ? fEnd - fStart : tic - fStart) / 35.;
		string causes = "";
		int onHim = 0;
		for (int i = 0; i < himCause.Size(); i++) { causes = causes .. String.Format("%s%s %d (%d)", causes != "" ? "; " : "", himCause[i], himCauseDmg[i], himCauseN[i]); onHim += himCauseDmg[i]; }
		let g = Glass(mo);
		Console.Printf("AJARTEST fight weapon=%d run=%d over=%d seconds=%.1f alive=%d pulls=%d hits=%d kills=%d killsByHim=%d onHim=%d glassStopped=%d (%d) blasts=%d (%d) claws=%d (%d) touches=%d (%d) eachOther=%d (%d events) vileOpenAt=%.1f vileDiedAfter=%.1f vileRaised=%d vileOnHim=%d (%d) waitTics=%d walkTics=%d",
			fWeapon, fRun, fEnd != 0, secs, alive, fPulls, fHits, fKills, fKillsByHim, onHim, g ? g.stopped : 0, g ? g.stoppedDmg : 0, g ? g.blasts : 0, g ? g.blastsDmg : 0, g ? g.claws : 0, g ? g.clawsDmg : 0, g ? g.touches : 0, g ? g.touchesDmg : 0, fSelf, fSelfEvents,
			vileOpenAt ? (vileOpenAt - fStart) / 35. : -1., vileDiedAt && vileOpenAt ? (vileDiedAt - vileOpenAt) / 35. : -1., vileRaised, vileOnHim, vileOnHimDmg, fWaitTics, fWalkTics);
		Info("his damage by cause: " .. causes);
		if (eleven) Fight11Report(mo);
		LeftAlive(mo);
		Done("fight");
	}
	// who is left at the end, where, what it is after, and since when it has stood still
	void LeftAlive(Actor mo)
	{
		for (int i = 0; i < company.Size(); i++)
		{
			Actor a = company[i];
			if (!a || a.health <= 0) continue;
			// (his shots fly level, at SHOOTZ over his feet, the hall's floor as high as the booth's: one that floats
			// above that or below it is passed by whatever the map lets through)
			double z = a.pos.z - a.floorz;
			Info(String.Format("left alive: %s at (%.1f,%.1f) in %s, health %d, its target %s, it sees him %d, standing still %d s, in its spawn state %d, hittable %d; its feet %.0f over the floor, its height %.0f: his level shot at %d %s it",
				a.GetClassName(), a.pos.x, a.pos.y, BinName(Bin(a)), a.health, a.target ? a.target.GetClassName() : 'none', a.CheckSight(mo),
				stillSince[i] ? (tic - stillSince[i]) / 35 : 0, a.InStateSequence(a.CurState, a.SpawnState), HittableAnywhere(a),
				z, a.height, SHOOTZ, z > SHOOTZ ? "passes under" : z + a.height < SHOOTZ ? "passes over" : "meets"));
			if (eleven) Info(PitchReach(mo, a));
		}
	}
	void Alone(Actor mo)
	{
		if (Seg(40)) { }
		if (At()) StartFight(mo);
		if (Seg(4200))
		{
			Pose(mo, 0, 744, 90);
			if (tic - lastSample >= 175) { lastSample = tic; Sample(mo, false); }
			if (tt == 4199)
			{
				string causes = "";
				int onHim = 0;
				for (int i = 0; i < himCause.Size(); i++) { causes = causes .. String.Format("%s%s %d (%d)", causes != "" ? "; " : "", himCause[i], himCauseDmg[i], himCauseN[i]); onHim += himCauseDmg[i]; }
				let g = Glass(mo);
				Console.Printf("AJARTEST alone alive=%d kills=%d eachOther=%d (%d events) onHim=%d glassStopped=%d (%d) blasts=%d claws=%d touches=%d", LiveCount(), fKills, fSelf, fSelfEvents, onHim, g ? g.stopped : 0, g ? g.stoppedDmg : 0, g ? g.blasts : 0, g ? g.claws : 0, g ? g.touches : 0);
				Info("his damage by cause: " .. causes);
				LeftAlive(mo);
				Done("alone");
			}
		}
	}

	// ================================================================================================================
	// MAP11 (eleven, org (400, 1680)): the control booth in the experiment hall
	// ================================================================================================================
	bool fighting, fReleased, handBack, flipChanged, flipCompared;
	int handTic, releasedAt, closeShots, onTrack, onTrackFirst, lastStallInfo, loadedAt;
	double trackMaxY;
	string onTrackWho;

	// the level's other monsters and its ambushers away: the tests are the hall's
	void ClearOthers()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		int n = 0, amb = 0;
		while (a = Actor(it.Next()))
		{
			if (a is "AjarAmbush") { a.Destroy(); amb++; continue; }
			if (!a.bIsMonster || company.Find(a) < company.Size()) continue;
			a.ClearCounters();
			a.Destroy();
			n++;
		}
		Info(String.Format("MAP11: the level's other %d monsters and %d ambushers cleared; the company %d, the arch-vile %d", n, amb, r.company.Size(), r.vile != null));
	}
	void KillAll(Actor mo)
	{
		for (int i = 0; i < company.Size(); i++) Kill(company[i], mo);
	}
	int Kinds(out string list)
	{
		Array<string> names;
		Array<int> counts;
		for (int i = 0; i < r.company.Size(); i++)
		{
			if (!r.company[i]) continue;
			string c = r.company[i].GetClassName();
			int k = names.Find(c);
			if (k == names.Size()) { names.Push(c); counts.Push(0); }
			counts[k]++;
		}
		list = "";
		for (int k = 0; k < names.Size(); k++) list = list .. String.Format("%s%s %d", k ? ", " : "", names[k], counts[k]);
		return r.company.Size();
	}
	Line LineById(int id) { let li = level.CreateLineIdIterator(id); int i = li.Next(); if (i < 0) return null; return level.lines[i]; }
	bool MonstersUse(int id) { Line l = LineById(id); return l && (l.activation & SPAC_MUse); }

	// --- the fight's watch: nobody on the track; a stall (the bot not firing for 10 s) told once a 10 s -----------
	void TrackWatch()
	{
		for (int i = 0; i < company.Size(); i++)
		{
			Actor a = company[i];
			if (!a || a.health <= 0) continue;
			Vector2 q = Lo(a.pos.xy);
			if (q.y + a.radius > trackMaxY && Region(a) == "hall") trackMaxY = q.y + a.radius;
			if (Region(a) == "track")
			{
				if (!onTrack) { onTrackFirst = tic; onTrackWho = Where(a) .. " " .. a.GetClassName(); }
				onTrack++;
			}
		}
	}
	void StallWatch(Actor mo)
	{
		if (tic - lastFire < 350 || tic - lastStallInfo < 350 || LiveCount() == 0 || tic - fStart < 350) return;
		lastStallInfo = tic;
		Info(String.Format("stall: the bot has not fired for %.1f s, %d alive:", (tic - lastFire) / 35., LiveCount()));
		for (int i = 0; i < company.Size(); i++)
		{
			Actor a = company[i];
			if (!a || a.health <= 0) continue;
			Info(String.Format("  %s at (%.1f,%.1f) z %.0f over its floor, in %s (%s), health %d, its target %s, it sees him %d, he sees it %d, hittable by the plan %d; %s",
				a.GetClassName(), a.pos.x, a.pos.y, a.pos.z - a.floorz, Region(a), BinName(Bin(a)), a.health, a.target ? a.target.GetClassName() : 'none',
				a.CheckSight(mo), mo.CheckSight(a), HittableAnywhere(a), PitchReach(mo, a)));
		}
	}
	// could a shot through the pair reach it, level or aimed up or down? From every eye place: the plan's heading, then
	// a trace at pitch 0 and at the pitch to its middle over the path through the pair (the portals keep the height)
	string PitchReach(Actor mo, Actor a)
	{
		int plan = 0, middle = 0, level0 = 0, pitched = 0;
		double bestPitch = 0;
		Vector2 q = Lo(a.pos.xy);
		for (int j = 0; j < eyeX.Size(); j++)
		{
			double ang;
			Vector2 eye = (eyeX[j], eyeY[j]);
			if (Reach(eye, q, margin, ang)) middle++;
			if (!ReachBody(eye, q, a.radius, margin, ang)) continue;
			plan++;
			Vector2 img = (-q.x, 2 * PORTAL_Y - q.y);
			double len = (img - eye).Length();
			double eyeZ = mo.floorz + SHOOTZ;
			double dz = (a.pos.z + a.height / 2) - eyeZ;
			double pitch = -atan2(dz, len);
			let probe = Actor.Spawn("BoothProbe", (eye.x + org.x, eye.y + org.y, mo.floorz));
			if (!probe) continue;
			FLineTraceData d;
			probe.LineTrace(ang, 4096, 0, 0, SHOOTZ, 0, 0, d);
			if (d.HitType == FLineTraceData.TRACE_HitActor && d.HitActor == a) level0++;
			probe.LineTrace(ang, 4096, pitch, 0, SHOOTZ, 0, 0, d);
			if (d.HitType == FLineTraceData.TRACE_HitActor && d.HitActor == a) { pitched++; bestPitch = pitch; }
			probe.Destroy();
		}
		return String.Format("through the pair: %d eye places by the plan (%d at its middle), a level trace meets it from %d, one aimed at its middle's height from %d (pitch %.1f)", plan, middle, level0, pitched, bestPitch);
	}
	void Release(Actor mo)
	{
		fReleased = true;
		releasedAt = tic;
		Pose(mo, -24, 708, 270);
		PressUse(mo);
		walking = false;
		lockUntil = 0;
		Info(String.Format("RELEASE pulled at %.1f s: %s; %d alive", (tic - fStart) / 35., SaidNow(), LiveCount()));
	}
	void Fight11Report(Actor mo)
	{
		Console.Printf("AJARTEST fight11 weapon=%d run=%d mode=%d onTrack=%d trackMaxY=%.1f releasedAt=%.1f closeShots=%d aimedTics=%d aimedAt(middle,offMiddle,offBox)=%d,%d,%d gateOpen=%d held=%d entryStops=%d entry=%.0f health=%d",
			fWeapon, fRun, mode, onTrack, trackMaxY, fReleased ? (releasedAt - fStart) / 35. : -1., closeShots, aimedShots, offShots[0], offShots[1], offShots[2], r.cellOpen, r.held, r.entryStops, DoorHeight(BoothRule.ENTRY_TAG), mo.health);
		if (onTrack) Info("first on the track: " .. onTrackWho);
		int nOut = 0;
		for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0 && Region(company[i]) != "hall" && Region(company[i]) != "booth" && Region(company[i]) != "pens" && Region(company[i]) != "closet") nOut++;
		Info(String.Format("alive outside the hall, the booth, the pens and the closet: %d", nOut));
	}

	// === MAP11 MODE 1: the walk's fight (the walk, map11.zs, hands over in the hall and waits) =========================
	void WalkFight(Actor mo)
	{
		if (!handTic)
		{
			if (!h || h.b11Phase != 1) return;
			handTic = tic;
			Info("the walk hands over: " .. Where(mo) .. String.Format("; he has: shotgun %d, chaingun %d, rocket launcher %d (rockets %d), plasma rifle %d (cells %d), super shotgun %d",
				mo.CountInv("Shotgun"), mo.CountInv("Chaingun"), mo.CountInv("RocketLauncher"), mo.CountInv("RocketAmmo"), mo.CountInv("PlasmaRifle"), mo.CountInv("Cell"), mo.CountInv("SuperShotgun")));
		}
		cur = handTic;
		if (At()) Check("handedOverInTheHall", Region(mo) == "hall", Where(mo));
		Go(mo, -112, 200, 140);
		Go(mo, -112, 600, 160);
		Go(mo, -96, 720, 60);
		Go(mo, -20, 720, 60);
		if (At()) Check("inTheBooth", Region(mo) == "booth" && DoorHeight(BoothRule.BOOTH_DOOR_TAG) > 100, Where(mo) .. String.Format("; the door %.0f high; picked up by the door: rockets %d, cells %d, armour %d",
			DoorHeight(BoothRule.BOOTH_DOOR_TAG), mo.CountInv("RocketAmmo"), mo.CountInv("Cell"), mo.player.mo.CountInv("BasicArmor")));
		Go(mo, 24, 708, 40);
		Use(mo, 270);
		if (Seg(50) && tt == 49)
			Check("hallLive", r.companyOpen && r.sealed && r.held && DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1 && DoorHeight(BoothRule.COMPANY_TAG) > 100 && DoorHeight(BoothRule.ENTRY_TAG) < 1
				&& !MonstersUse(BoothRule.ENTRY_LINE) && Said("HALL LIVE. The booth is sealed.") && Awake(mo) == r.company.Size(),
				String.Format("the booth's door %.0f high, the shutter %.0f, the door with locks 1 and 2 %.0f (monsters may use it %d); %d of %d awake; %s", DoorHeight(BoothRule.BOOTH_DOOR_TAG),
				DoorHeight(BoothRule.COMPANY_TAG), DoorHeight(BoothRule.ENTRY_TAG), MonstersUse(BoothRule.ENTRY_LINE), Awake(mo), r.company.Size(), SaidNow()));
		if (At())
		{
			// the trial's bot, with the rocket launcher (its ammunition refilled every second, as the trial's)
			if (!mo.CountInv("RocketLauncher")) mo.GiveInventory("RocketLauncher", 1);
			mo.GiveInventory("RocketAmmo", 50);
			mo.A_SelectWeapon("RocketLauncher");
			fWeapon = 3;
			margin = 12;
			for (int i = 0; i < company.Size(); i++) { lastBy.Push(null); sampX.Push(company[i] ? company[i].pos.x : 0); sampY.Push(company[i] ? company[i].pos.y : 0); stillSince.Push(0); }
			mo.player.cheats |= CF_BUDDHA;
			fStart = tic;
			lastSample = tic;
			fighting = true;
		}
		if (Seg(40)) Refill(mo);       // (the rocket launcher comes up)
		if (Seg(8400))
		{
			if (!fEnd)
			{
				Bot(mo);
				if (r.vileOpen && !vileOpenAt) vileOpenAt = tic;
				if (r.cellOpen) fEnd = tic;
				if (tic - lastSample >= 175) { lastSample = tic; Sample(mo, true); }
				TrackWatch();
				StallWatch(mo);
			}
			if (fEnd || tt == 8399)
			{
				cutStart.Push(segStart);
				cutLen.Push(tt + 1);
				fighting = false;
				walking = false;
				Keys();
				mo.player.cheats &= ~CF_BUDDHA;
				int alive = LiveCount();
				string causes = "";
				int onHim = 0;
				for (int i = 0; i < himCause.Size(); i++) { causes = causes .. String.Format("%s%s %d (%d)", causes != "" ? "; " : "", himCause[i], himCauseDmg[i], himCauseN[i]); onHim += himCauseDmg[i]; }
				Console.Printf("AJARTEST walkfight seconds=%.1f alive=%d pulls=%d hits=%d kills=%d killsByHim=%d onHim=%d vileRaised=%d onTrack=%d", (tic - fStart) / 35., alive, fPulls, fHits, fKills, fKillsByHim, onHim, vileRaised, onTrack);
				Info("his damage by cause: " .. causes);
				LeftAlive(mo);
				Check("hallClear", r.cellOpen && alive == 0 && Said("The hall is clear. The night room is open.") && !r.held && MonstersUse(BoothRule.ENTRY_LINE),
					String.Format("%d alive; %s; the door with locks 1 and 2 held %d", alive, SaidNow(), r.held));
				if (!r.cellOpen) { KillAll(mo); Kill(r.vile, mo); Info("(the rest killed by the script, to go on)"); }
			}
		}
		Go(mo, -24, 708, 40);
		Use(mo, 270);
		if (Seg(40) && tt == 39) Check("releaseAndGateOpen", DoorHeight(BoothRule.BOOTH_DOOR_TAG) > 100 && DoorHeight(BoothRule.CELL_TAG) > 100, String.Format("the booth's door %.0f high, the gate %.0f", DoorHeight(BoothRule.BOOTH_DOOR_TAG), DoorHeight(BoothRule.CELL_TAG)));
		Go(mo, -20, 720, 40);
		Go(mo, -96, 720, 40);
		Go(mo, -112, 600, 60);
		Go(mo, -130, 512, 60);
		GoW(mo, 150, 2192, 80);
		GoW(mo, 32, 2192, 70);
		GoW(mo, 32, 2300, 60);
		if (At()) Check("throughTheGateIntoTheNightRoom", Region(mo) == "night", Where(mo));
		GoW(mo, 60, 2368, 50);
		if (At()) { handBack = true; h.b11Phase = 2; Info("handed back to the walk: " .. Where(mo)); }
	}

	// === MAP11 MODE 3: views ===========================================================================================
	const LV11 = 640;            // 10 + 70 x 9: HALL LIVE
	void Views11(Actor mo)
	{
		View(mo, 0, 112, 24, 110, "the hall as he enters it, from the door with locks 1 and 2: the machine, the aisles, the step");
		View(mo, 1, -150, 470, 70, "the booth from the west aisle: its door open, the board on the machine's face, the supplies");
		View(mo, 2, -120, 608, 0, "the board by the booth's door: TEST SEQUENCE");
		View(mo, 3, 0, 744, 270, "in the booth: the levers RELEASE (west) and HALL LIVE (east)");
		View(mo, 4, 0, 752, 90, "from the slit at rest: the pair, the hall behind him in the leaves");
		View(mo, 5, 150, 560, 135, "the booth from the east aisle: CONTROL BOOTH over its glass");
		View(mo, 6, -40, 150, 190, "the pens' shutter, shut");
		if (tic == 45 + 70 * 6) Check("shutterShutForView", DoorHeight(BoothRule.COMPANY_TAG) < 1, String.Format("%.0f high", DoorHeight(BoothRule.COMPANY_TAG)));
		View(mo, 7, -60, 512, 180, "the gate to the night room, shut, NIGHT ROOM over it (116 from it, looking up 20)", -20);
		if (tic == 45 + 70 * 7) Check("gateShutForView", DoorHeight(BoothRule.CELL_TAG) < 1, String.Format("%.0f high", DoorHeight(BoothRule.CELL_TAG)));
		View(mo, 8, 0, 880, 90, "the pair from the track: ORANGE in 121 and 122, TEST WALL over them");
		if (tic == LV11)
		{
			mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);
			mo.player.cheats |= CF_BUDDHA;
			Pose(mo, 24, 708, 270);
			PressUse(mo);
			Check("liveLeverPulled", r.companyOpen && Said("HALL LIVE"), SaidNow());
		}
		if (tic == LV11 + 1) Pose(mo, 0, 752, 90);
		if (tic > LV11 + 1 && tic < LV11 + 1080) { mo.SetOrigin((org.x, 752 + org.y, mo.pos.z), false); mo.angle = 90; mo.pitch = 0; mo.vel.xy = (0, 0); }
		for (int k = 0; k < 2; k++)
		{
			int sec = k ? 30 : 10;
			if (tic == LV11 + 35 * sec - 5)
			{
				int alive = 0, hall = 0, pens = 0;
				for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0) { alive++; if (Region(company[i]) == "hall") hall++; if (Region(company[i]) == "pens") pens++; }
				Info(String.Format("live view %d s after HALL LIVE: from the slit at x 0; %d alive, %d in the hall, %d still in the pens; his health %d", sec, alive, hall, pens, mo.health));
			}
		}
		if (tic == LV11 + 1085)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			Pose(mo, -40, 150, 190);
			Info("view: the pens' shutter open, 31 s after HALL LIVE; at (-40,150) facing 190 (MAP11 (360,1830))");
		}
		if (tic == LV11 + 1100) Check("shutterOpenForView", DoorHeight(BoothRule.COMPANY_TAG) > 100, String.Format("%.0f high", DoorHeight(BoothRule.COMPANY_TAG)));
		if (tic == LV11 + 1120) { KillAll(mo); Kill(r.vile, mo); }
		if (tic == LV11 + 1190) { Pose(mo, -60, 512, 180, -20); Info("view: the gate open (the hall clear), 116 from it, looking up 20"); }
		if (tic == LV11 + 1205) Check("gateOpenForView", r.cellOpen && DoorHeight(BoothRule.CELL_TAG) > 100 && Said("The hall is clear. The night room is open."), String.Format("%.0f high; %s", DoorHeight(BoothRule.CELL_TAG), SaidNow()));
		if (tic == LV11 + 1260) { PoseW(mo, -150, 2368, 0); Info("view: the night room from its west end: the brass frame at its east end, the neck to the passage on the right"); }
		if (tic == LV11 + 1275) Check("nightRoomForView", Region(mo) == "night", Where(mo));
		if (tic == LV11 + 1300) { mo.GiveInventory("Allmap", 1); Pose(mo, 0, 200, 90); Info("view: the automap"); }
		if (tic == LV11 + 1380) { Done("views"); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MAP11 MODE 7: against the model ===============================================================================
	AjarDoor violet;
	void RailBody11(Actor mo, string cls, Vector2 at, Vector2 him, string name)
	{
		if (At())
		{
			ClearMade();
			Pose(mo, him.x, him.y, 270);
			mo.player.cheats &= ~CF_NOTARGET;
			mon = Make(cls, at.x, at.y, 90);
			mon.target = mo;
			mon.SetState(mon.SeeState);
			maxY = -1e9;
		}
		if (Seg(700))
		{
			Pose(mo, him.x, him.y, 270);
			if (mon) maxY = max(maxY, mon.pos.y - org.y + mon.radius);
			if (tt == 699)
			{
				Check("noBodyOnTheTrack" .. name, maxY <= RAIL_Y + 1, String.Format("%s from (%.0f,%.0f), him at (%.0f,%.0f) on the track: its far edge got to y %.1f (the rail and the slit's south line at %d); now %s, it sees him %d",
					cls, at.x, at.y, him.x, him.y, maxY, RAIL_Y, Where(mon), mon && mon.CheckSight(mo)));
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	void HimAt(Actor mo, string name, double x, double y)
	{
		if (At()) Pose(mo, x, y, 90);
		if (Seg(105))
		{
			Keys(WALKKEY);
			mo.angle = 90;
			if (tt == 0) maxY = -1e9;
			maxY = max(maxY, mo.pos.y - org.y);
			if (tt == 104)
			{
				Keys();
				Check("railStopsHim" .. name, maxY <= RAIL_Y - mo.radius + 1, String.Format("from (%.0f,%.0f) north for 3 s: his middle got to y %.1f (the rail at %d, his radius %.0f); %s", x, y, maxY, RAIL_Y, mo.radius, Where(mo)));
			}
		}
	}
	void AgainstModel(Actor mo)
	{
		if (At())
		{
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == 5) violet = d;
			mo.player.cheats |= CF_NOTARGET;
			PoseW(mo, 1320, 1532, 0);
			h.Take(mo, 5);
		}
		if (Seg(10) && tt == 9) h.FindFrame(106).Activate(mo);
		if (Seg(20) && tt == 19) Check("violetHungInTheArchive", violet && violet.frame == F(106) && !h.carried, Where(mo) .. "; " .. SaidNow());
		Ahead(mo, 0, 60);
		if (At()) Check("throughVioletIntoTheNightRoom", Region(mo) == "night", Where(mo));
		GoW(mo, 32, 2368, 140);
		GoW(mo, 32, 2260, 60);
		GoW(mo, 32, 2192, 40);
		GoW(mo, 170, 2192, 80);
		Ahead(mo, 0, 40);
		if (At()) Check("theGateStopsHim", mo.pos.x < 208 - 15 && DoorHeight(BoothRule.CELL_TAG) < 1, Where(mo) .. String.Format("; the gate %.0f high", DoorHeight(BoothRule.CELL_TAG)));
		if (At()) h.said = "";
		Use(mo, 0);
		if (Seg(5) && tt == 4) Check("gateNoHandleFromThePassage", Said("No handle. It opens when the test hall is clear."), SaidNow());
		GoW(mo, 32, 2192, 80);
		GoW(mo, 32, 2300, 60);
		GoW(mo, -150, 2368, 110);
		Ahead(mo, 180, 60);
		if (At()) Check("backThroughVioletInTheArchive", Region(mo) == "archive" && violet.frame == F(106), Where(mo));
		// b. no body onto the track: him (the booth open), then monsters driven at the rail and the slit by him on the track
		if (At()) r.Lever(2, mo);
		HimAt(mo, "WestAisle", -120, 700);
		HimAt(mo, "WestEnd", -158, 700);
		HimAt(mo, "WestBoothCorner", -66, 700);
		HimAt(mo, "EastAisle", 120, 700);
		HimAt(mo, "EastEnd", 158, 700);
		HimAt(mo, "EastBoothCorner", 66, 700);
		HimAt(mo, "Slit", 0, 720);
		HimAt(mo, "SlitWest", -16, 720);
		HimAt(mo, "SlitEast", 16, 720);
		RailBody11(mo, "Cacodemon", (-120, 600), (-120, 900), "Cacodemon");
		RailBody11(mo, "LostSoul", (-120, 600), (-120, 900), "LostSoul");
		RailBody11(mo, "Demon", (-120, 600), (-120, 900), "Demon");
		RailBody11(mo, "DoomImp", (120, 600), (120, 900), "Imp");
		RailBody11(mo, "DoomImp", (0, 700), (0, 900), "ImpInTheBooth");
		RailBody11(mo, "LostSoul", (0, 700), (0, 900), "LostSoulInTheBooth");
		RailBody11(mo, "Demon", (-110, 720), (0, 900), "DemonAtTheBoothsDoor");
		if (At()) { ClearMade(); Done("model"); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MAP11 MODE 8: words, and the door with locks 1 and 2 ===============================================================
	int entryMax, demonOut, openedAt, shutAgainAt;
	void DoorCase(Actor mo, string name, bool hold, bool wantOpen)
	{
		if (At())
		{
			ClearMade();
			r.sealed = hold;
			PoseW(mo, 512, 1590, 90);
			mo.player.cheats &= ~CF_NOTARGET;
			mon = Make("Demon", 112, 64, 270);
			mon.target = mo;
			mon.SetState(mon.SeeState);
			entryMax = 0;
			demonOut = 0;
			openedAt = shutAgainAt = 0;
		}
		if (Seg(800))
		{
			PoseW(mo, 512, 1590, 90);
			double ht = DoorHeight(BoothRule.ENTRY_TAG);
			entryMax = max(entryMax, int(ht));
			if (ht > 50 && !openedAt) openedAt = tt;
			if (openedAt && !demonOut && mon && mon.pos.y < 1664) demonOut = tt;
			if (demonOut && mon) { mon.ClearCounters(); mon.Destroy(); }    // (out: gone, so that the door may shut again)
			if (openedAt && ht < 1 && !shutAgainAt) shutAgainAt = tt;
			if (tt == 799)
			{
				string info = String.Format("him in the corridor behind it, a demon in the hall after him: held %d (monsters may use its face %d); the door's highest %d, open at tic %d, the demon through at %d, shut again by itself at %d (%.1f s after it opened)",
					r.held, MonstersUse(BoothRule.ENTRY_LINE), entryMax, openedAt, demonOut, shutAgainAt, shutAgainAt ? (shutAgainAt - openedAt) / 35. : -1.);
				Check(name, wantOpen ? (openedAt > 0 && demonOut > 0) : (entryMax < 1 && !demonOut), info);
				ClearMade();
				mo.player.cheats |= CF_NOTARGET;
			}
		}
	}
	// MODE=13 (MAP11): the photograph at the lodge on the lobby's north wall, x 320..384 (PLAN.md, "The photograph at
	// the lodge, as built"): the views (tools/smoke_MAP11_13.cfg), in the map's own coordinates; the texture there
	void NoticeView(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { PoseW(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
	}
	void Notice(Actor mo)
	{
		if (tic == 10)
		{
			string tex = "-";
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (!(l.v1.p == (320, 640) && l.v2.p == (384, 640)) && !(l.v1.p == (384, 640) && l.v2.p == (320, 640))) continue;
				for (int k = 0; k < 2; k++) if (l.sidedef[k]) tex = TexMan.GetName(l.sidedef[k].GetTexture(Side.mid));
			}
			Check("noticeOnTheWall", tex.Left(5) ~== "AJIPH", tex);
		}
		Vector2 at = (352, 640);
		NoticeView(mo, 0, 512, 80, 90, "from the start, as he starts");
		NoticeView(mo, 1, 512, 80, VectorAngle(at.x - 512, at.y - 80), "from the start, turned to the notice (left of the corridor's mouth)");
		NoticeView(mo, 2, 352, 400, 90, "from the desk's west end (240 from the wall)");
		NoticeView(mo, 3, 330, 490, 90, "from 150");
		NoticeView(mo, 4, 352, 520, 90, "the notice from 120");
		NoticeView(mo, 5, 440, 500, VectorAngle(at.x - 440, at.y - 500), "the notice from 165, from the corridor's side");
		if (tic == 20 + 70 * 6) Done("notice");
	}

	void Words(Actor mo)
	{
		if (At()) { mo.player.cheats |= CF_NOTARGET; Pose(mo, -150, 512, 180); h.said = ""; }
		Use(mo, 180);
		if (Seg(5) && tt == 4) Check("gateNoHandleFromTheHall", Said("No handle. It opens when the test hall is clear.") && DoorHeight(BoothRule.CELL_TAG) < 1, SaidNow());
		if (At()) { PoseW(mo, 180, 2192, 0); h.said = ""; }
		Use(mo, 0);
		if (Seg(5) && tt == 4) Check("gateNoHandleFromThePassage", Said("No handle. It opens when the test hall is clear."), SaidNow());
		// the door with locks 1 and 2: not held, a monster opens it from the hall and it shuts by itself; held, it does not
		DoorCase(mo, "monsterOpensTheDoorNotHeld", false, true);
		if (Seg(200)) { }
		DoorCase(mo, "heldDoorKeepsTheMonsterIn", true, false);
		// a raise of it still going (his own, on his way in) is stopped by the hold and the door shut
		if (At())
		{
			r.sealed = false;
			mo.GiveInventory("AjarKey1", 1);
			mo.GiveInventory("AjarKey2", 1);
		}
		if (Seg(10)) { }
		if (At()) { PoseW(mo, 512, 1630, 90); L(301).Activate(mo, 0, SPAC_Use); }
		if (Seg(12) && tt == 11) { Info(String.Format("he opened it: %.0f high, moving %d", DoorHeight(BoothRule.ENTRY_TAG), Tagged(BoothRule.ENTRY_TAG).ceilingdata != null)); r.sealed = true; stopped0 = r.entryStops; }
		if (Seg(70) && tt == 69) Check("holdStopsARaise", DoorHeight(BoothRule.ENTRY_TAG) < 1 && r.entryStops > stopped0 && r.held, String.Format("the door %.0f high, raises stopped %d", DoorHeight(BoothRule.ENTRY_TAG), r.entryStops - stopped0));
		if (At()) { r.sealed = false; }
		if (Seg(10) && tt == 9) Check("releasedDoorFreeAgain", !r.held && MonstersUse(BoothRule.ENTRY_LINE), String.Format("held %d, monsters may use it %d", r.held, MonstersUse(BoothRule.ENTRY_LINE)));
		// the levers, by real presses
		if (At()) { Pose(mo, 24, 708, 270); h.said = ""; }
		Use(mo, 270);
		if (Seg(50) && tt == 49) Check("leverHallLive", Said("HALL LIVE. The booth is sealed.") && r.sealed && r.held && DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1 && !MonstersUse(BoothRule.ENTRY_LINE), SaidNow());
		if (At()) Pose(mo, -24, 708, 270);
		Use(mo, 270);
		if (Seg(40) && tt == 39) Check("leverRelease", Said("The booth is open.") && !r.sealed && !r.held && DoorHeight(BoothRule.BOOTH_DOOR_TAG) > 100 && MonstersUse(BoothRule.ENTRY_LINE), SaidNow());
		if (At()) Pose(mo, 24, 708, 270);
		Use(mo, 270);
		if (Seg(50) && tt == 49) Check("leverHallLiveAgain", r.held && DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1, SaidNow());
		// the hall clear
		if (At()) { KillAll(mo); Kill(r.vile, mo); }
		if (Seg(60) && tt == 59) Check("hallClearWords", Said("The hall is clear. The night room is open.") && r.cellOpen && DoorHeight(BoothRule.CELL_TAG) > 100 && !r.held && MonstersUse(BoothRule.ENTRY_LINE),
			String.Format("the gate %.0f high, held %d; %s", DoorHeight(BoothRule.CELL_TAG), r.held, SaidNow()));
		if (At()) { Pose(mo, -24, 708, 270); PressUse(mo); }
		if (Seg(40)) { }
		if (At()) { Pose(mo, -150, 512, 180); h.said = ""; }
		Use(mo, 180);
		if (Seg(5) && tt == 4) Check("openGateSaysNothing", h.said == "", SaidNow());
		if (At()) { Done("words"); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MAP11 MODE 9: "Just visiting" ===================================================================================
	void Visiting(Actor mo)
	{
		if (At())
		{
			string list;
			int n = Kinds(list);
			Info(String.Format("skill %d: the company %d (%s); the arch-vile %d", CVar.GetCVar("skill").GetInt(), n, list, r.vile != null));
			Check("visitingCompany", n >= 11 && n <= 15 && !r.vile, String.Format("%d, the arch-vile %d", n, r.vile != null));
			Pose(mo, 24, 708, 270);
			PressUse(mo);
		}
		if (Seg(60) && tt == 59) Check("visitingHallLive", r.companyOpen && r.held && Said("HALL LIVE"), SaidNow());
		if (Seg(175)) { }
		if (At()) KillAll(mo);
		if (Seg(70) && tt == 69) Check("visitingGateOpens", r.cellOpen && DoorHeight(BoothRule.CELL_TAG) > 100 && Said("The hall is clear. The night room is open.") && !r.vileOpen && DoorHeight(BoothRule.VILE_TAG) < 1,
			String.Format("the gate %.0f high, the closet's shutter %.0f; %s", DoorHeight(BoothRule.CELL_TAG), DoorHeight(BoothRule.VILE_TAG), SaidNow()));
		if (At()) { Done("visiting"); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// === MAP11 MODE 10: a save and a load in the fight (tools/smoke_MAP11_10.cfg: as HINGE's MODE 12) =====================
	string HallState()
	{
		Line l = LineById(BoothRule.ENTRY_LINE);
		return String.Format("live %d sealed %d held %d vileOpen %d gate %d alive %d of %d vile %d booth door %.0f entry %.0f monstersUse %d",
			r.companyOpen, r.sealed, r.held, r.vileOpen, r.cellOpen, r.alive, r.company.Size(), r.vile && r.vile.health > 0, DoorHeight(BoothRule.BOOTH_DOOR_TAG), DoorHeight(BoothRule.ENTRY_TAG), MonstersUse(BoothRule.ENTRY_LINE));
	}
	void SaveLoad(Actor mo)
	{
		if (Seg(40)) { }
		if (At()) { mo.player.cheats |= CF_NOTARGET; Pose(mo, 24, 708, 270); PressUse(mo); }
		if (Seg(175)) Pose(mo, 0, 744, 90);
		if (At()) { int k = 0; for (int i = 0; i < company.Size() && k < 10; i++) if (company[i] && company[i].health > 0) { Kill(company[i], mo); k++; } }
		if (Seg(35) && tt == 34)
		{
			CVar.FindCVar("ajar_flipstate").SetString(HallState());
			Info("before the save: " .. HallState());
			CVar.FindCVar("ajar_flipsave").SetInt(1);
		}
		if (Seg(5000))
		{
			Pose(mo, 0, 744, 90);
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !flipChanged)
			{
				flipChanged = true;
				r.Lever(2, mo);                            // RELEASE after the save: not in it
				Info("saved; since: " .. HallState());
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 2 && !flipCompared)
			{
				flipCompared = true;
				string want = CVar.FindCVar("ajar_flipstate").GetString();
				Info("loaded: " .. HallState() .. " (saved: " .. want .. ")");
				Check("loadKeepsTheHall", HallState() == want && r.sealed && r.held && r.company.Size() == 24, HallState());
				KillAll(mo);
				Kill(r.vile, mo);
				loadedAt = tic;
			}
			if (loadedAt && tic == loadedAt + 70)
			{
				Check("afterTheLoadTheGateOpens", r.cellOpen && DoorHeight(BoothRule.CELL_TAG) > 100 && Said("The hall is clear. The night room is open.") && !r.held && MonstersUse(BoothRule.ENTRY_LINE),
					String.Format("the gate %.0f high; %s", DoorHeight(BoothRule.CELL_TAG), SaidNow()));
				Done("saveload");
				CVar.FindCVar("ajar_done").SetInt(1);
			}
		}
	}

	// === BOOTH MODE 6, MAP11 MODE 11: the bot's plan, every ray of it, in the engine ======================================
	// (PLAN.md, MAP11: "The place by the booth's door, mended".) The hall emptied, the booth's door shut, him (god) at
	// each of the bot's 36 eye places in turn, aimed at every face point of both leaves (x -71..-9 and 9..71 at the face
	// y 1024, level): a hitscan trace (through actors: where it stops with nobody in the way), then a rocket and a
	// plasma ball as his own (SpawnPlayerMissile), one eye row (9 eye places, 1134 shots) at a time, him out of the way
	// in the night room while they fly. One line a ray, in the trial's coordinates:
	//   AJARTEST ray <kind> <eye x> <eye y> <face x> <back> <end x> <end y> <end z> <what> <sample x> <sample y>
	// kind 0 hitscan, 1 rocket, 2 plasma; back 1 when it came out of the other leaf; the end where it stopped, on what
	// (a line by its ends, an actor by its class, the floor, the ceiling); the sample a place on its returned leg as
	// the engine moved it (for the half-turn's check). tools/booth_survey.py --engine LOG: where a body is met, and
	// where it stands unmet in his sight.
	bool nookOn;
	Array<BoothRay> nookRays;
	Actor nookDummy;
	int nookMid;
	string LineName(Line l)
	{
		Vector2 a = Lo(l.v1.p), b = Lo(l.v2.p);
		return String.Format("line(%.0f,%.0f;%.0f,%.0f)", a.x, a.y, b.x, b.y);
	}
	void NookPrint(BoothRay ray)
	{
		Console.Printf("AJARTEST ray %d %.0f %.0f %d %d %.1f %.1f %.1f %s %.1f %.1f", ray.kind, ray.eye.x, ray.eye.y, ray.xf, ray.back,
			ray.e.x, ray.e.y, ray.e.z, ray.what, ray.sampled ? ray.b.x : 9999.0, ray.sampled ? ray.b.y : 9999.0);
	}
	void NookAway(Actor mo)
	{
		if (eleven) PoseW(mo, -40, 2368, 0);
		else Pose(mo, -940, 320, 0);
	}
	void NookWatch()
	{
		for (int i = 0; i < nookRays.Size(); i++)
		{
			let ray = nookRays[i];
			if (ray.ended) continue;
			let a = ray.mo;
			if (!a) { ray.ended = true; ray.what = "gone"; continue; }
			Vector2 p = Lo(a.pos.xy);
			if (!a.bMissile)
			{
				ray.ended = true;
				ray.e = (p.x, p.y, a.pos.z - a.floorz);
				if (a.BlockingMobj) ray.what = String.Format("%s", a.BlockingMobj.GetClassName());
				else if (a.BlockingLine) ray.what = LineName(a.BlockingLine);
				else if (a.pos.z <= a.floorz + 1) ray.what = "floor";
				else if (a.pos.z + a.height >= a.ceilingz - 1) ray.what = "ceiling";
				else ray.what = "?";
				// (crossed and stopped within one tic: its end is off the line it went out on)
				Vector2 n = (-ray.d0.y, ray.d0.x);
				if (!ray.back && abs((p - ray.eye) dot n) > 2) ray.back = true;
				continue;
			}
			if (!ray.back && a.vel.y < 0) { ray.back = ray.sampled = true; ray.b = p; }
		}
	}
	void Nook(Actor mo)
	{
		if (At())
		{
			nookOn = true;
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			for (int i = 0; i < company.Size(); i++) if (company[i]) { company[i].ClearCounters(); company[i].Destroy(); }
			company.Clear();
			r.doorWant = -1;
			Pose(mo, 0, 720, 90);
		}
		if (Seg(60) && tt == 59) Check("nookDoorShut", DoorHeight(BoothRule.BOOTH_DOOR_TAG) < 1, String.Format("the booth's door %.0f high", DoorHeight(BoothRule.BOOTH_DOOR_TAG)));
		if (At())
		{
			int n = 0, back = 0;
			for (int j = 0; j < eyeX.Size(); j++)
			{
				Pose(mo, eyeX[j], eyeY[j], 90);
				for (int xf = -71; xf <= 71; xf++)
				{
					if (xf > -9 && xf < 9) continue;
					let ray = new("BoothRay");
					ray.kind = 0; ray.xf = xf; ray.eye = (eyeX[j], eyeY[j]);
					ray.d0 = ((xf, FACE_Y) - ray.eye).Unit();
					double ang = VectorAngle(ray.d0.x, ray.d0.y);
					FLineTraceData d;
					mo.LineTrace(ang, 8192, 0, TRF_THRUACTORS, SHOOTZ, 0, 0, d);
					ray.back = d.NumPortals >= 1;
					Vector2 p = Lo(d.HitLocation.xy);
					ray.e = (p.x, p.y, d.HitLocation.z - FloorAt(d.HitLocation.xy));
					if (d.HitType == FLineTraceData.TRACE_HitWall && d.HitLine) ray.what = LineName(d.HitLine);
					else if (d.HitType == FLineTraceData.TRACE_HitFloor) ray.what = "floor";
					else if (d.HitType == FLineTraceData.TRACE_HitCeiling) ray.what = "ceiling";
					else if (d.HitType == FLineTraceData.TRACE_HitActor && d.HitActor) ray.what = String.Format("%s", d.HitActor.GetClassName());
					else ray.what = "none";
					if (ray.back && d.HitDir.y < 0) { ray.sampled = true; ray.b = p - d.HitDir.xy * 16; }
					NookPrint(ray);
					n++;
					if (ray.back) back++;
				}
			}
			Info(String.Format("nook: hitscan %d rays, %d came back", n, back));
			NookAway(mo);
		}
		for (int k = 1; k <= 2; k++)
			for (int row = 0; row < 4; row++)
			{
				class<Actor> cls = "Rocket";
				if (k == 2) cls = "PlasmaBall";
				string cn = k == 1 ? "rocket" : "plasma ball";
				if (At())
				{
					nookRays.Clear();
					for (int j = row * 9; j < row * 9 + 9; j++)
					{
						Pose(mo, eyeX[j], eyeY[j], 90);
						for (int xf = -71; xf <= 71; xf++)
						{
							if (xf > -9 && xf < 9) continue;
							let ray = new("BoothRay");
							ray.kind = k; ray.xf = xf; ray.eye = (eyeX[j], eyeY[j]);
							ray.d0 = ((xf, FACE_Y) - ray.eye).Unit();
							ray.mo = mo.SpawnPlayerMissile(cls, VectorAngle(ray.d0.x, ray.d0.y), noautoaim: true);
							if (!ray.mo) { ray.ended = true; ray.what = "atHisFace"; ray.e = (ray.eye.x, ray.eye.y, SHOOTZ); }
							nookRays.Push(ray);
						}
					}
					NookAway(mo);
					NookWatch();
				}
				if (Seg(100))
				{
					NookWatch();
					if (tt == 99)
					{
						int n = 0, back = 0, open = 0;
						for (int i = 0; i < nookRays.Size(); i++)
						{
							let ray = nookRays[i];
							if (!ray.ended) { open++; ray.what = "flying"; if (ray.mo) { Vector2 fp = Lo(ray.mo.pos.xy); ray.e = (fp.x, fp.y, ray.mo.pos.z - ray.mo.floorz); } }
							NookPrint(ray);
							n++;
							if (ray.back) back++;
						}
						Info(String.Format("nook: %s, eye row y %.0f: %d shots, %d came back, %d still flying", cn, eyeY[row * 9], n, back, open));
						for (int i = 0; i < nookRays.Size(); i++) if (nookRays[i].mo) nookRays[i].mo.Destroy();
						nookRays.Clear();
					}
				}
			}
		// the bot's plan at a still body of radius 20 at each of the places asked about: from how many eye places it aims
		// (at the middle only; with the points off the middle, MAP11), and how many of those shots meet the body
		static const double npx[] = { -72, -72, -72, -72, 72, 72, 72, 72 };
		static const double npy[] = { 560, 600, 640, 660, 560, 600, 640, 660 };
		for (int k = 0; k <= 2; k++)
			for (int pl = 0; pl < 8; pl++)
			{
				double m = k == 0 ? 0 : k == 1 ? 12 : 14;
				Vector2 q = (npx[pl], npy[pl]);
				class<Actor> cls = "Rocket";
				if (k == 2) cls = "PlasmaBall";
				if (At())
				{
					nookDummy = Make("BoothDummy", q.x, q.y, 0);
					nookRays.Clear();
					nookMid = 0;
					for (int j = 0; j < eyeX.Size(); j++)
					{
						double ang;
						Vector2 eye = (eyeX[j], eyeY[j]);
						if (Reach(eye, q, m, ang)) nookMid++;
						if (!ReachBody(eye, q, 20, m, ang)) continue;
						Pose(mo, eye.x, eye.y, ang);
						let ray = new("BoothRay");
						ray.kind = k; ray.eye = eye; ray.d0 = Actor.AngleToVector(ang);
						if (k == 0)
						{
							FLineTraceData d;
							mo.LineTrace(ang, 4096, 0, 0, SHOOTZ, 0, 0, d);
							ray.ended = true;
							if (d.HitType == FLineTraceData.TRACE_HitActor && d.HitActor) ray.what = String.Format("%s", d.HitActor.GetClassName());
							else if (d.HitLine) ray.what = LineName(d.HitLine);
							else ray.what = "none";
						}
						else
						{
							ray.mo = mo.SpawnPlayerMissile(cls, ang, noautoaim: true);
							if (!ray.mo) { ray.ended = true; ray.what = "atHisFace"; }
						}
						nookRays.Push(ray);
					}
					NookAway(mo);
					NookWatch();
				}
				if (Seg(k == 0 ? 1 : 80))
				{
					NookWatch();
					if (tt == (k == 0 ? 0 : 79))
					{
						int met = 0, leaked = 0;
						string other = "";
						for (int i = 0; i < nookRays.Size(); i++)
						{
							if (nookRays[i].what == "BoothDummy") met++;
							else
							{
								if (k == 0 && nookRays[i].what == "none") leaked++;      // (a trace that leaks through the pair: below)
								other = other .. String.Format(" %s (from %.0f,%.0f at %.2f)", nookRays[i].what, nookRays[i].eye.x, nookRays[i].eye.y, VectorAngle(nookRays[i].d0.x, nookRays[i].d0.y));
							}
							if (nookRays[i].mo) nookRays[i].mo.Destroy();
						}
						Info(String.Format("nook plan: %s at (%.0f,%.0f), margin %.0f: the plan aims from %d eye places (%d at its middle); met %d%s",
							k == 0 ? "hitscan" : k == 1 ? "rocket" : "plasma", q.x, q.y, m, nookRays.Size(), nookMid, met, other != "" ? "; the rest on" .. other : ""));
						// (the engine's trace leaks through the pair now and then and meets nothing at all: 11 of the 4536 above on
						// MAP11; the bot's own trace, which must meet a monster before it fires, passes such a heading by)
						if (eleven) Check(String.Format("nookPlanMeets_%s_%s%.0f_%.0f", k == 0 ? "hitscan" : k == 1 ? "rocket" : "plasma", q.x < 0 ? "w" : "e", abs(q.x), q.y),
							nookRays.Size() > 0 && met + leaked == nookRays.Size() && leaked <= 1, String.Format("%d of %d (a trace leaked %d)", met, nookRays.Size(), leaked));
						if (nookDummy) nookDummy.Destroy();
						nookRays.Clear();
					}
				}
			}
		if (At()) { Done("nook"); CVar.FindCVar("ajar_done").SetInt(1); }
	}
}
