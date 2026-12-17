// The belt lab (map BELT, tools/map_belt.py; PLAN.md, "The belt lab").
//
// A belt is a scrolling floor that carries what stands on it
// (ajarmap.belt: Scroll_Floor, the texture and things). Where a belt ends
// at a frame, what it carries goes through whatever door hangs there and
// comes out of that door's far side; the belt there carries it on.
//  * AjarCrate thing (20094): what MAP17 sends. Solid, not shootable,
//    not pushed by walking into it, heavy; carried like anything on the
//    floor. It keeps the stamps of the rooms it came into, in order, and
//    shows them as coloured bands, the first lowest (gfx_dispatch.py; since
//    MAP17, here too). Coming into the sector of a checker (map17.zs) it is
//    read, once by each.
//  * AjarStation thing (20095): args[0] a colour number. A crate whose
//    middle comes into the station's sector is stamped with that number
//    (once each time it comes in; where it starts is no coming in).
//    "AJARTEST stamps=..." on the console when a crate's stamps change.

class AjarCrate : Actor
{
	Array<int> stamps;
	Array<AjarChecker> readBy;
	Array<int> readWith;        // how many stamps it had when each of readBy read it
	Sector was;
	bool returned;              // MAP17: issued by the returns hopper (AjarHopper args[3])

	Default
	{
		Radius 16;
		Height 32;
		Mass 1000;
		MaxStepHeight 4;        // a belt's curb (16) holds it
		+SOLID +NOBLOOD +DONTTHRUST +NOTAUTOAIMED
	}
	States
	{
	Spawn:
		AJB0 A -1;              // no stamps: a plain crate (its bands: Bands())
		Stop;
	Bands:                      // only so that these are loaded
		AJB1 ABCD -1;
		AJB2 ABCDEFGHIJKLMNOP -1;
		AJBA ABCDEFGHIJKLMNOP -1;
		AJBB ABCDEFGHIJKLMNOP -1;
		AJBC ABCDEFGHIJKLMNOP -1;
		AJBD ABCDEFGHIJKLMNOP -1;
		AJBE ABCDEFGHIJKLMNOP -1;
		AJBF ABCDEFGHIJKLMNOP -1;
		AJBG ABCDEFGHIJKLMNOP -1;
		AJBH ABCDEFGHIJKLMNOP -1;
		Stop;
	}

	// A stamp's band: RED, GREEN, BLUE, or grey for any other.
	static int Band(int c) { return c == 1 ? 0 : c == 3 ? 1 : c == 2 ? 2 : 3; }

	// The sprite for the stamps: AJB0 none, AJB1 one, AJB2 two, AJBA..AJBD
	// three, AJBE..AJBH more (the first three drawn, the lid hatched).
	void Bands()
	{
		static const name three[] = { 'AJBA', 'AJBB', 'AJBC', 'AJBD', 'AJBE', 'AJBF', 'AJBG', 'AJBH' };
		int n = stamps.Size();
		int a = n > 0 ? Band(stamps[0]) : 0, b = n > 1 ? Band(stamps[1]) : 0, c = n > 2 ? Band(stamps[2]) : 0;
		if (n == 0) { sprite = GetSpriteIndex('AJB0'); frame = 0; }
		else if (n == 1) { sprite = GetSpriteIndex('AJB1'); frame = a; }
		else if (n == 2) { sprite = GetSpriteIndex('AJB2'); frame = 4 * a + b; }
		else { sprite = GetSpriteIndex(three[a + (n > 3 ? 4 : 0)]); frame = 4 * b + c; }
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		Bands();
	}

	string StampList()
	{
		string s = "";
		for (int i = 0; i < stamps.Size(); i++) s = s .. (i ? "," : "") .. stamps[i];
		return s;
	}

	override void Tick()
	{
		Super.Tick();
		if (bDestroyed) return;
		if (!was) { was = CurSector; return; }
		if (CurSector == was) return;
		was = CurSector;
		let it = ThinkerIterator.Create("AjarStation");
		AjarStation s;
		while (s = AjarStation(it.Next()))
		{
			if (s.home != CurSector) continue;
			stamps.Push(s.args[0]);
			Bands();
			Console.Printf("AJARTEST stamps=%s t=%d crate at (%.0f,%.0f)", StampList(), level.maptime, pos.x, pos.y);
		}
		let ci = ThinkerIterator.Create("AjarChecker");
		AjarChecker k;
		while (k = AjarChecker(ci.Next()))
		{
			if (k.home != CurSector) continue;
			// a checker reads a crate once; a returned crate (MAP17) again each time it comes round with more stamps
			int i = readBy.Find(k);
			if (i < readBy.Size() && (!returned || readWith[i] == stamps.Size())) continue;
			if (i < readBy.Size()) readWith[i] = stamps.Size();
			else { readBy.Push(k); readWith.Push(stamps.Size()); }
			k.Read(self);
		}
		// MAP17: come off the line (out of a door into the night room), it is
		// taken back the tic it gets there, not the next (AjarHopper.Arrived)
		let hi = ThinkerIterator.Create("AjarHopper");
		AjarHopper hp;
		while (hp = AjarHopper(hi.Next())) if (hp.crate == self) { hp.Arrived(); return; }
	}
}

class AjarStation : Actor
{
	Sector home;

	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOSECTOR    // (in no sector's list of things: a belt does not carry it off)
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		home = level.PointInSector(pos.xy);
	}
}

// AjarBeltPress (20100; PLAN.md, "The belt lab: MODE 7, the press that crushes"): a press over a belt. A
// thing in the press's sector (the stretch of belt under it). Its ceiling comes down to args[0] over the floor (0:
// 40, a hatch's height) at args[1] units a tic (0: 4), stays down HOLD tics, goes up again at the same speed to where
// the map has it, and waits args[2] tics (0: 35) before the next stroke, stroke after stroke. Coming down it stops on
// whatever living thing is in its way and presses on it, hurting it by args[4] (0: 10) every fourth tic, until it
// dies, and then comes on down (Hexen's crush: Sector.MoveCeiling with hexencrush; the engine's every-fourth-tic
// damage); after pressing LONGEST tics on something that does not die (the player in god mode) it goes up and tries
// again at the next stroke. A crate (32 high) is never touched. args[3] 1: it starts idle. Start() or
// Thing_Activate starts it, the first stroke at once; Halt() or Thing_Deactivate stops it: a stroke under way goes
// back up and it stays up.
class AjarBeltPress : Actor
{
	const HOLD = 6;            // tics down at the low height
	const LONGEST = 105;       // tics it presses on what holds it up before giving up for this stroke
	Sector sec;
	double topZ, lowZ, speed;
	int pause, crush;
	bool running;
	int phase;                 // 0 up (waiting), 1 coming down (and pressing), 2 down, 3 going up
	int phaseAt, pressing;
	// (what the tests read)
	int strokes, strokeAt, lowAt, topAt, gaveUp, pressedTics;
	double strokeLow;          // the lowest the ceiling has come in this stroke (or the last)

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOSECTOR }
	States { Spawn: TNT1 A -1; Stop; }

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		sec = level.PointInSector(pos.xy);
		topZ = CeilZ();
		lowZ = sec.floorplane.ZAtPoint(sec.centerspot) + (args[0] > 0 ? args[0] : 40);
		speed = args[1] > 0 ? args[1] : 4;
		pause = args[2] > 0 ? args[2] : 35;
		crush = args[4] > 0 ? args[4] : 10;
		running = !args[3];
		phaseAt = level.maptime - pause;
		strokeLow = topZ;
		strokeAt = lowAt = topAt = -1;
	}

	static AjarBeltPress Find()
	{
		let it = ThinkerIterator.Create("AjarBeltPress");
		return AjarBeltPress(it.Next());
	}

	double CeilZ() { return sec.ceilingplane.ZAtPoint(sec.centerspot); }
	bool Up() { return phase == 0; }
	void Start()
	{
		if (running) return;
		running = true;
		if (phase == 0) phaseAt = level.maptime - pause;
	}
	void Halt()
	{
		running = false;
		if (phase == 1 || phase == 2) { phase = 3; phaseAt = level.maptime; }
	}
	override void Activate(Actor activator) { Start(); }
	override void Deactivate(Actor activator) { Halt(); }

	override void Tick()
	{
		Super.Tick();
		if (!sec) return;
		int now = level.maptime;
		if (phase == 0)
		{
			if (!running || now - phaseAt < pause) return;
			phase = 1;
			phaseAt = strokeAt = now;
			pressing = 0;
			strokes++;
			strokeLow = CeilZ();
			A_StartSound("plats/pt1_strt", CHAN_BODY);
		}
		if (phase == 1)
		{
			int r = sec.MoveCeiling(speed, sec.ceilingplane.PointToDist(sec.centerspot, lowZ), crush, -1, true);
			if (r == Sector.MOVE_CRUSHED)
			{
				pressedTics++;
				if (++pressing >= LONGEST) { gaveUp++; phase = 3; phaseAt = now; }
			}
			if (phase == 1 && CeilZ() <= lowZ + 0.001)
			{
				phase = 2;
				phaseAt = lowAt = now;
				A_StartSound("plats/pt1_stop", CHAN_BODY);
			}
		}
		else if (phase == 2)
		{
			if (now - phaseAt >= HOLD) { phase = 3; phaseAt = now; A_StartSound("plats/pt1_strt", CHAN_BODY); }
		}
		else if (phase == 3)
		{
			sec.MoveCeiling(speed, sec.ceilingplane.PointToDist(sec.centerspot, topZ), -1, 1, false);
			if (CeilZ() >= topZ - 0.001)
			{
				phase = 0;
				phaseAt = topAt = now;
				A_StartSound("plats/pt1_stop", CHAN_BODY);
			}
		}
		strokeLow = min(strokeLow, CeilZ());
	}
}

// (MODE=7 only) a post that holds what rides behind it: solid, in no sector's list of things, so that no belt
// carries it and no ceiling presses it.
class AjarBeltStop : Actor
{
	Default { Radius 16; Height 32; +SOLID +NOSECTOR +NOGRAVITY +DONTTHRUST +NOBLOOD +NOTAUTOAIMED }
	States { Spawn: TNT1 A -1; Stop; }
}

// A door is taken (or a sprung frame shuts, a Pair parts...) while a crate
// is in the doorway, its box over the portal line and its middle not yet
// across: the engine leaves it there, in a wall it cannot move out of
// either way, until a door is hung again (PLAN.md, "The belt lab", E). So
// whenever a portal line becomes solid (AjarHandler.Link), a crate over it
// is put a step clear on the side its middle is on, as plate.zs's
// StandClear does with the player; a crate right behind it is moved along
// with it. Only crates: the player, monsters and barrels are left as the
// engine leaves them.
extend class AjarHandler
{
	bool beltRaw;               // the lab's look at what the engine does without this

	void CratesClear(Line l)
	{
		if (beltRaw) return;
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x);
		let it = ThinkerIterator.Create("AjarCrate");
		AjarCrate c;
		while (c = AjarCrate(it.Next()))
		{
			Vector2 rel = c.pos.xy - l.v1.p;
			double along = rel dot dir, d = rel dot n, reach = c.radius * (abs(n.x) + abs(n.y));
			if (along < -c.radius || along > l.delta.Length() + c.radius || abs(d) >= reach) continue;
			ShoveCrate(c, n * ((d < 0 ? -1 : 1) * (reach + 1) - d), 0);
		}
	}

	void ShoveCrate(AjarCrate c, Vector2 by, int depth)
	{
		c.SetOrigin((c.pos.xy + by, c.pos.z), true);
		if (depth > 8) return;
		Vector2 u = by.Unit();
		let it = ThinkerIterator.Create("AjarCrate");
		AjarCrate o;
		while (o = AjarCrate(it.Next()))
		{
			if (o == c || abs(o.pos.z - c.pos.z) >= c.height) continue;
			Vector2 gap = o.pos.xy - c.pos.xy;
			double r = o.radius + c.radius, ahead = gap dot u;
			if (abs(gap.x) >= r || abs(gap.y) >= r || ahead <= 0) continue;
			ShoveCrate(o, u * (r - ahead), depth + 1);
		}
	}
}

// --- the checks: MAP=BELT MODE=1..6 tools/smoke.sh ----------------------
// What rides is watched by a BeltWatch: when it first gets past given
// marks, and where it is.
class AjarBeltWatch : Object
{
	Actor a;
	string name;
	int from;                   // the tic it was put down
	int at96, at608;            // the tics it got past x 96 and x 608 on H's belt (512 apart)
	int crossed;                // the tic it first came out in another room than it started in
	double maxX;
	Vector3 was;
}

extend class AjarHandler
{
	Array<AjarBeltWatch> belts;
	AjarCrate beltCrate, beltCrate2;
	Actor beltSubject;
	int beltT1, beltT2, beltT3, beltLaps;
	double beltLapAt, beltLapMin, beltLapMax;
	Array<double> beltLapTook;
	double beltLo, beltHi, beltYLo, beltYHi, beltVLo, beltVHi;
	bool beltFlag;

	AjarBeltWatch BeltWatch(Actor a, string name, int t)
	{
		let w = new("AjarBeltWatch");
		w.a = a; w.name = name; w.from = t; w.maxX = a.pos.x; w.was = a.pos;
		belts.Push(w);
		return w;
	}

	AjarBeltWatch Watched(Actor a)
	{
		for (int i = 0; i < belts.Size(); i++) if (belts[i].a == a) return belts[i];
		return null;
	}

	void BeltWatchTick(int t)
	{
		for (int i = 0; i < belts.Size(); i++)
		{
			let w = belts[i];
			if (!w.a) continue;
			Vector3 p = w.a.pos;
			if (!w.at96 && p.x >= 96 && p.x < 700) w.at96 = t;
			if (!w.at608 && p.x >= 608 && p.x < 700) w.at608 = t;
			if (!w.crossed && (p.xy - w.was.xy).Length() > 64)
			{
				w.crossed = t;
				Console.Printf("AJARTEST info %s through a door at t=%d: (%.1f,%.1f) to (%.1f,%.1f), vel (%.2f,%.2f), angle %.0f",
					w.name, t, w.was.x, w.was.y, p.x, p.y, w.a.vel.x, w.a.vel.y, w.a.angle);
			}
			w.maxX = max(w.maxX, p.x);
			if ((t - w.from) % 10 == 0)
				Console.Printf("AJARTEST info t=%d %s (%.1f,%.1f,%.1f) vel (%.2f,%.2f) health %d", t, w.name, p.x, p.y, p.z, w.a.vel.x, w.a.vel.y, w.a.health);
			w.was = p;
		}
	}

	void BeltPace(AjarBeltWatch w)
	{
		if (w.at96 && w.at608) Console.Printf("AJARTEST info pace %s: 512 units of H's belt in %d tics (%.2f a tic)", w.name, w.at608 - w.at96, 512. / (w.at608 - w.at96));
		else Console.Printf("AJARTEST info pace %s: did not ride H's belt from 96 to 608", w.name);
	}

	// A door taken, or hung, by script as the player's USE would.
	void BeltPutBack(AjarDoor d)
	{
		d.carried = false;
		d.SetOrigin(d.SpawnPoint, false);
		d.angle = 90;
		d.Show();
		if (carried == d) carried = null;
	}

	void BeltHang(Actor mo, AjarDoor d, int frame)
	{
		if (carried && carried != d) BeltPutBack(carried);
		if (d.frame && d.frame.args[0] == frame) return;
		if (d.frame) UseFrame(d.frame, mo);
		else if (!carried) TakeLeaning(d, mo);
		UseFrame(FindFrame(frame), mo);
		if (carried) BeltPutBack(carried);
	}

	void BeltTake(Actor mo, int frame)
	{
		if (carried) BeltPutBack(carried);
		AjarFrame f = FindFrame(frame);
		if (f.door) UseFrame(f, mo);
		if (carried) BeltPutBack(carried);
	}

	Actor BeltSpawn(class<Actor> cls, double x, double y, int t, string name)
	{
		let a = Actor.Spawn(cls, (x, y, 0));
		a.angle = 0;
		BeltWatch(a, name, t);
		return a;
	}

	void BeltDrop(Actor a)
	{
		if (!a) return;
		let w = Watched(a);
		if (w) w.a = null;
		a.ClearCounters();
		a.Destroy();
	}

	bool InP(Actor a) { return a && a.pos.x > 784 && a.pos.x < 1456 && a.pos.y > 0 && a.pos.y < 384; }
	bool InK(Actor a) { return a && a.pos.x > 1600 && a.pos.x < 2256 && a.pos.y > 0 && a.pos.y < 464; }
	bool InS(Actor a) { return a && a.pos.x > 2384 && a.pos.x < 2848 && a.pos.y > 0 && a.pos.y < 384; }
	bool OnBelt(Actor a) { return a && abs(a.pos.y - 192) < 16; }

	void BeltScript(Actor mo, int t, int mode)
	{
		if (t == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			let it = ThinkerIterator.Create("AjarCrate");     // the map's own crate is for play by hand
			Actor c;
			while (c = Actor(it.Next())) c.Destroy();
		}
		BeltWatchTick(t);
		if (mode == 1) BeltPlain(mo, t);
		else if (mode == 2) BeltTurned(mo, t);
		else if (mode == 3) BeltOrder(mo, t);
		else if (mode == 4) BeltEmpty(mo, t);
		else if (mode == 5) BeltRing(mo, t);
		else if (mode == 6) BeltInTheWay(mo, t);
		else if (mode == 7) BeltPress(mo, t);
	}

	// MODE=1, A: RED in 101. A crate, a barrel, a sleeping imp and the
	// player standing still, each put on H's belt in turn.
	void BeltPlain(Actor mo, int t)
	{
		static const class<Actor> kinds[] = { "AjarCrate", "ExplosiveBarrel", "DoomImp", "" };
		static const string names[] = { "crate", "barrel", "imp", "player" };
		if (t == 5) { BeltHang(mo, DoorOf(1), 101); Pose(mo, 560, 72, 0, 90); Check("redHung", FindFrame(101).door == DoorOf(1)); }
		int i = (t - 10) / 250, k = (t - 10) % 250;
		if (t < 10 || i > 3) return;
		if (k == 0 && i < 3) beltSubject = BeltSpawn(kinds[i], 64, 192, t, names[i]);
		if (k == 0 && i == 3) { Pose(mo, 64, 192, 0, 90); beltSubject = mo; BeltWatch(mo, "player", t); }
		Actor a = beltSubject;
		if (k == 240 && a)
		{
			let w = Watched(a);
			BeltPace(w);
			Console.Printf("AJARTEST info %s ended at (%.1f,%.1f,%.1f) health %d, furthest x %.1f", names[i], a.pos.x, a.pos.y, a.pos.z, a.health, w.maxX);
			Check(names[i] .. "ThroughRed", w.crossed && w.maxX > 800 && a.pos.x > 784);
			Check(names[i] .. "OnPBelt", InP(a) && OnBelt(a) && a.pos.x > 900);
			if (i == 0) Check("crateUnderHatch", a.pos.x > 1130);
			else Check(names[i] .. "HeldAtHatch", a.pos.x < 1104 && a.pos.x > 1060);
			w.a = null;
			if (i < 3) BeltDrop(a); else Pose(mo, 560, 72, 0, 90);
			beltSubject = null;
		}
	}

	// MODE=2, B and C: GREEN in 102 (P to K, turned), then a TEAL leaf in
	// 103 and its twin in 104 (K to S by a Pair, out of a frame).
	void BeltTurned(Actor mo, int t)
	{
		AjarDoor ta = LabLeaf(8, 0), tb = LabLeaf(8, 1);
		if (t == 5) { BeltHang(mo, DoorOf(3), 102); Pose(mo, 1700, 72, 0, 90); }
		if (t == 10) beltCrate = AjarCrate(BeltSpawn("AjarCrate", 1200, 192, t, "crate"));
		// after the crate, the player standing still takes the same way: P, K's corner, the Pair, the scale
		if (t == 380) { Pose(mo, 1200, 192, 0, 0); BeltWatch(mo, "player", t); }
		if (t == 700)
		{
			Console.Printf("AJARTEST info player ended at (%.1f,%.1f) angle %.0f", mo.pos.x, mo.pos.y, mo.angle);
			Check("playerRodeToScale", InS(mo) && mo.pos.x > 2528 && mo.pos.x < 2688);
		}
		AjarCrate c = beltCrate;
		if (!c) return;
		let w = Watched(c);
		if (w && w.crossed == t - 1)
		{
			Console.Printf("AJARTEST info into K: (%.1f,%.1f) vel (%.2f,%.2f)", c.pos.x, c.pos.y, c.vel.x, c.vel.y);
			Check("outAlongKBelt", InK(c) && c.vel.y < -3 && abs(c.vel.x) < 0.5 && abs(c.pos.x - 1792) < 1);
		}
		if (t > 10 && t < 200 && InK(c) && c.pos.y < 224 && !beltT1) { beltT1 = t; Console.Printf("AJARTEST info at the corner t=%d (%.1f,%.1f) vel (%.2f,%.2f)", t, c.pos.x, c.pos.y, c.vel.x, c.vel.y); }
		if (t > 10 && t < 200 && InK(c) && c.pos.x > 1900 && !beltT2) { beltT2 = t; Console.Printf("AJARTEST info round the corner t=%d (%.1f,%.1f) vel (%.2f,%.2f)", t, c.pos.x, c.pos.y, c.vel.x, c.vel.y); }
		if (t == 200)
		{
			Check("roundTheCorner", beltT2 > 0 && InK(c) && OnBelt(c));
			Check("waitsAt103", abs(c.pos.x - 2240) < 2 && OnBelt(c) && c.vel.Length() < 0.01);
			BeltHang(mo, ta, 103);
			BeltHang(mo, tb, 104);
			Check("pairHung", ta.args[0] == 104 && tb.args[0] == 103);
			beltT1 = 0;
		}
		if (t > 200 && InS(c) && !beltT1) { beltT1 = t; Console.Printf("AJARTEST info into S t=%d (%.1f,%.1f) vel (%.2f,%.2f)", t, c.pos.x, c.pos.y, c.vel.x, c.vel.y); }
		if (t == 330) { beltLo = c.pos.x; beltYLo = c.pos.y; }
		if (t == 365)
		{
			Console.Printf("AJARTEST info on the scale: (%.2f,%.2f) vel (%.3f,%.3f), at t=330 (%.2f,%.2f)", c.pos.x, c.pos.y, c.vel.x, c.vel.y, beltLo, beltYLo);
			Check("outOfFrame104", beltT1 > 0);
			Check("restsOnScale", c.pos.x > 2528 && c.pos.x < 2688 && OnBelt(c) && c.pos.x == beltLo && c.pos.y == beltYLo && c.vel.Length() == 0);
		}
		if (t == 370) BeltDrop(c);
	}

	// MODE=3, D: H, P, K with RED in 101 and GREEN in 102; then H, K, P with
	// GREEN in 101 and RED in 103.
	void BeltOrder(Actor mo, int t)
	{
		if (t == 5) { BeltHang(mo, DoorOf(1), 101); BeltHang(mo, DoorOf(3), 102); Pose(mo, 560, 72, 0, 90); }
		if (t == 10) beltCrate = AjarCrate(BeltSpawn("AjarCrate", 64, 192, t, "crate"));
		if (t == 400)
		{
			Console.Printf("AJARTEST info first crate: stamps %s at (%.1f,%.1f)", beltCrate.StampList(), beltCrate.pos.x, beltCrate.pos.y);
			Check("stampsPThenK", beltCrate.StampList() == "1,3" && abs(beltCrate.pos.x - 2240) < 2);
			BeltDrop(beltCrate);
			BeltTake(mo, 101);
			BeltTake(mo, 102);
			BeltHang(mo, DoorOf(3), 101);
			BeltHang(mo, DoorOf(1), 103);
			Check("swapped", FindFrame(101).door == DoorOf(3) && FindFrame(103).door == DoorOf(1) && !FindFrame(102).door);
		}
		if (t == 405) beltCrate = AjarCrate(BeltSpawn("AjarCrate", 64, 192, t, "crate2"));
		if (t == 800)
		{
			Console.Printf("AJARTEST info second crate: stamps %s at (%.1f,%.1f)", beltCrate.StampList(), beltCrate.pos.x, beltCrate.pos.y);
			Check("stampsKThenP", beltCrate.StampList() == "3,1" && abs(beltCrate.pos.x - 1440) < 2);
		}
	}

	// MODE=4, E: an empty frame, a queue, a door taken from under a crate.
	void BeltEmpty(Actor mo, int t)
	{
		if (t == 5) Pose(mo, 560, 72, 0, 90);
		if (t == 10) beltCrate = AjarCrate(BeltSpawn("AjarCrate", 64, 192, t, "crateA"));
		AjarCrate a = beltCrate, b = beltCrate2;
		if (t == 120) { beltLo = beltHi = a.pos.x; beltYLo = beltYHi = a.pos.y; }
		if (t > 120 && t <= 230)
		{
			beltLo = min(beltLo, a.pos.x); beltHi = max(beltHi, a.pos.x);
			beltYLo = min(beltYLo, a.pos.y); beltYHi = max(beltYHi, a.pos.y);
		}
		if (t == 230)
		{
			Console.Printf("AJARTEST info crateA waiting: x %.3f..%.3f, y %.3f..%.3f, vel (%.3f,%.3f), health %d", beltLo, beltHi, beltYLo, beltYHi, a.vel.x, a.vel.y, a.health);
			Check("waitsAtEmptyFrame", abs(a.pos.x - 640) < 2 && OnBelt(a));
			Check("noJitter", beltHi - beltLo < 0.01 && beltYHi - beltYLo < 0.01);
			Check("noDamage", a.health == a.SpawnHealth());
			Check("notInTheWall", a.pos.x + a.radius <= 656);
		}
		if (t == 130) beltCrate2 = AjarCrate(BeltSpawn("AjarCrate", 64, 192, t, "crateB"));
		if (t == 230)
		{
			Console.Printf("AJARTEST info crateB at (%.2f,%.2f) vel (%.3f,%.3f)", b.pos.x, b.pos.y, b.vel.x, b.vel.y);
			Check("secondQueues", abs(b.pos.x - (a.pos.x - 32)) < 2 && OnBelt(b));
		}
		if (t == 235) { BeltHang(mo, DoorOf(1), 101); Pose(mo, 560, 72, 0, 90); }
		if (t == 400)
		{
			let wa = Watched(a), wb = Watched(b);
			Console.Printf("AJARTEST info through after RED was hung (t=235): crateA at t=%d, crateB at t=%d; now (%.1f,%.1f) and (%.1f,%.1f)", wa.crossed, wb.crossed, a.pos.x, a.pos.y, b.pos.x, b.pos.y);
			Check("bothThroughInTurn", wa.crossed && wb.crossed && wa.crossed < wb.crossed && InP(a) && InP(b));
			Check("queueAt102", abs(a.pos.x - 1440) < 2 && abs(b.pos.x - 1408) < 2);
			BeltDrop(a); BeltDrop(b);
			beltRaw = true;            // first what the engine does by itself
			beltCrate = AjarCrate(BeltSpawn("AjarCrate", 400, 192, t, "crateC"));
			beltCrate2 = null;
			beltT1 = beltT2 = 0;
		}
		if (t <= 400 || !beltCrate) return;
		// The door taken while a crate is in the frame's doorway (its box over
		// the portal line, its middle not yet across), then while one is in the
		// far side's doorway (just come out in P). Twice: by the engine alone
		// (beltRaw), then with CratesClear, and a second crate right behind.
		a = beltCrate; b = beltCrate2;
		string pass = beltRaw ? "raw" : "clear";
		if (!beltT1 && a.pos.x + a.radius > 656 && a.pos.x < 656)
		{
			beltT1 = t;
			beltLo = a.pos.x;
			Console.Printf("AJARTEST info %s: crateC in the frame's doorway at t=%d x %.2f%s: RED is taken", pass, t, a.pos.x, b ? String.Format(", crateD at %.2f", b.pos.x) : "");
			BeltTake(mo, 101);
			beltHi = a.pos.x;
			Console.Printf("AJARTEST info %s: right after, crateC at %.2f%s", pass, a.pos.x, b ? String.Format(", crateD at %.2f", b.pos.x) : "");
			if (beltRaw) Check("rawLeftInTheLine", beltHi == beltLo);
			else Check("steppedClearOfFrame", a.pos.x + a.radius < 656 && b.pos.x <= a.pos.x - 32 + 0.01 && OnBelt(a) && OnBelt(b));
		}
		if (beltT1 && t > beltT1 && t <= beltT1 + 35 && (t - beltT1) % 5 == 0)
			Console.Printf("AJARTEST info %s: t+%d crateC (%.2f,%.2f) vel (%.2f,%.2f)%s", pass, t - beltT1, a.pos.x, a.pos.y, a.vel.x, a.vel.y, b ? String.Format(", crateD %.2f", b.pos.x) : "");
		if (beltT1 && t == beltT1 + 35)
		{
			if (beltRaw) Check("rawStuckInFrameDoorway", a.pos.x == beltLo && a.pos.x + a.radius > 656);
			else Check("waitsAfterTaken", abs(a.pos.x - 640) < 0.1 && abs(b.pos.x - (a.pos.x - 32)) < 1 && a.vel.Length() < 0.01 && b.vel.Length() < 0.01);
			BeltHang(mo, DoorOf(1), 101);
		}
		// (with the step clear: the two now queue touching; RED hung, both set
		// off together, and RED taken again as the first is in the doorway
		// with the second right behind it)
		if (!beltRaw && beltT1 && t > beltT1 + 35 && !beltT3 && a.pos.x + a.radius > 656 && a.pos.x < 656)
		{
			beltT3 = t;
			Console.Printf("AJARTEST info clear: the queue in the frame's doorway at t=%d, crateC at %.2f, crateD at %.2f: RED is taken", t, a.pos.x, b.pos.x);
			BeltTake(mo, 101);
			Console.Printf("AJARTEST info clear: right after, crateC at %.2f, crateD at %.2f", a.pos.x, b.pos.x);
			Check("queueSteppedClear", a.pos.x + a.radius < 656 && b.pos.x <= a.pos.x - 32 + 0.01 && OnBelt(a) && OnBelt(b));
		}
		if (beltT3 && t == beltT3 + 10) BeltHang(mo, DoorOf(1), 101);
		if (beltT1 && t > beltT1 + 35 && (beltRaw || (beltT3 && t > beltT3 + 10)) && !beltT2 && InP(a) && a.pos.x - a.radius < 784)
		{
			beltT2 = t;
			beltLo = a.pos.x;
			Console.Printf("AJARTEST info %s: crateC in RED's far doorway at t=%d x %.2f%s: RED is taken", pass, t, a.pos.x, b ? String.Format(", crateD at %.2f", b.pos.x) : "");
			BeltTake(mo, 101);
			Console.Printf("AJARTEST info %s: right after, crateC at %.2f", pass, a.pos.x);
			if (!beltRaw) Check("steppedClearOfFarSide", a.pos.x - a.radius > 784 && InP(a));
		}
		if (beltT2 && t > beltT2 && t <= beltT2 + 35 && (t - beltT2) % 5 == 0)
			Console.Printf("AJARTEST info %s: t+%d crateC (%.2f,%.2f) vel (%.2f,%.2f)%s", pass, t - beltT2, a.pos.x, a.pos.y, a.vel.x, a.vel.y, b ? String.Format(", crateD %.2f", b.pos.x) : "");
		if (beltT2 && t == beltT2 + 35)
		{
			if (beltRaw) Check("rawStuckInFarDoorway", a.pos.x == beltLo && a.pos.x - a.radius < 784);
			else Check("goesOnAndSecondWaits", a.pos.x > 1000 && abs(b.pos.x - 640) < 0.1);
			Check("noneLost", level.IsPointInLevel(a.pos) && (!b || level.IsPointInLevel(b.pos)));
			BeltDrop(a); BeltDrop(b);
			beltT1 = beltT2 = beltT3 = 0;
			if (beltRaw)
			{
				beltRaw = false;
				BeltHang(mo, DoorOf(1), 101);
				beltCrate = AjarCrate(BeltSpawn("AjarCrate", 400, 192, t, "crateC"));
				beltCrate2 = AjarCrate(BeltSpawn("AjarCrate", 368, 192, t, "crateD"));
			}
			else beltCrate = null;
		}
	}

	// MODE=5, F: the ring, RED in 101, GREEN in 102, BLUE in 103.
	void BeltRing(Actor mo, int t)
	{
		if (t == 5)
		{
			BeltHang(mo, DoorOf(1), 101); BeltHang(mo, DoorOf(3), 102); BeltHang(mo, DoorOf(2), 103);
			Pose(mo, 560, 72, 0, 90);
		}
		if (t == 10) { beltCrate = AjarCrate(BeltSpawn("AjarCrate", 64, 192, t, "crate")); beltLo = 64; }
		if (t == 6) BeltKeep();
		AjarCrate c = beltCrate;
		if (!c) return;
		// a lap: past x 320 on H's belt (the tic it got there, to a fraction)
		if (beltLo < 320 && c.pos.x >= 320 && c.pos.x < 640)
		{
			double at = t - 1 + (320 - beltLo) / (c.pos.x - beltLo);
			if (beltLapAt > 0)
			{
				double took = at - beltLapAt;
				beltLaps++;
				beltLapTook.Push(took);
				beltLapMin = beltLaps == 1 ? took : min(beltLapMin, took);
				beltLapMax = beltLaps == 1 ? took : max(beltLapMax, took);
				if (beltLaps == 1) { beltYLo = beltYHi = c.pos.y; beltVLo = beltVHi = c.vel.x; }
				beltYLo = min(beltYLo, c.pos.y); beltYHi = max(beltYHi, c.pos.y);
				beltVLo = min(beltVLo, c.vel.x); beltVHi = max(beltVHi, c.vel.x);
			}
			Console.Printf("AJARTEST info lap %d at t=%.2f took %.2f, y %.3f, vel (%.3f,%.3f), stamps %s", beltLaps, at, beltLapAt > 0 ? at - beltLapAt : 0., c.pos.y, c.vel.x, c.vel.y, c.StampList());
			beltLapAt = at;
		}
		beltLo = c.pos.x;
		if (t == 1900)
		{
			Console.Printf("AJARTEST info %d laps, %.2f to %.2f tics, y %.3f..%.3f, speed %.3f..%.3f (from the first lap's end on)", beltLaps, beltLapMin, beltLapMax, beltYLo, beltYHi, beltVLo, beltVHi);
			Check("fiveLaps", beltLaps >= 5);
			// a lap is not to the tic the same (the corner in K: below), but
			// within 2% of each other, and the later ones no slower
			double early = 0, late = 0;
			int half = beltLapTook.Size() / 2;
			for (int i = 0; i < half * 2; i++) { if (i < half) early += beltLapTook[i]; else late += beltLapTook[i]; }
			if (half) Console.Printf("AJARTEST info laps %d to %d took %.2f on average, laps %d to %d %.2f", 1, half, early / half, half + 1, half * 2, late / half);
			Check("lapsSteady", beltLapMax - beltLapMin < 5.4);
			Check("notSlowing", half > 0 && late / half - early / half < 1);
			Check("noDrift", beltYHi - beltYLo < 0.1 && beltVHi - beltVLo < 0.01);
			Check("framesAndDoorsStayPut", BeltKept());
		}
	}

	// Frames, doors and stations stand on the belts' sectors too, without
	// gravity: a belt must not carry them off.
	Array<Actor> keptA;
	Array<double> keptX, keptY;
	void BeltKeep()
	{
		for (int pass = 0; pass < 3; pass++)
		{
			let it = ThinkerIterator.Create(pass == 0 ? "AjarFrame" : pass == 1 ? "AjarDoor" : "AjarStation");
			Actor a;
			while (a = Actor(it.Next())) { keptA.Push(a); keptX.Push(a.pos.x); keptY.Push(a.pos.y); }
		}
	}
	bool BeltKept()
	{
		bool ok = keptA.Size() > 0;
		for (int i = 0; i < keptA.Size(); i++)
			if (keptA[i].pos.x != keptX[i] || keptA[i].pos.y != keptY[i])
			{
				ok = false;
				Console.Printf("AJARTEST info %s moved from (%.1f,%.1f) to (%.1f,%.1f)", keptA[i].GetClassName(), keptX[i], keptY[i], keptA[i].pos.x, keptA[i].pos.y);
			}
		return ok;
	}

	// MODE=6, G: in the way. The player on the belt before a crate; then an
	// awake imp on the belt. Reported, not judged.
	Actor beltImp;
	void BeltInTheWay(Actor mo, int t)
	{
		if (t == 5) { BeltHang(mo, DoorOf(1), 101); Pose(mo, 200, 192, 0, 0); BeltWatch(mo, "player", t); }
		if (t == 6) beltCrate = AjarCrate(BeltSpawn("AjarCrate", 64, 192, t, "crate"));
		AjarCrate c = beltCrate;
		if (t == 200)
		{
			Console.Printf("AJARTEST info player at (%.1f,%.1f), crate at (%.1f,%.1f)", mo.pos.x, mo.pos.y, c.pos.x, c.pos.y);
			Check("playerAndCrateReported", true);
			Pose(mo, 1300, 300, 0, 180);      // out of the way, in P beyond the hatch
		}
		if (t == 300)
		{
			Console.Printf("AJARTEST info with the player gone: crate at (%.1f,%.1f)", c.pos.x, c.pos.y);
			Check("crateGoesOnWhenClear", c.pos.x > 1130);
			BeltDrop(c);
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, 560, 320, 0, 180);       // in H, north of the belt
			beltImp = BeltSpawn("DoomImp", 100, 192, t, "imp");
			beltImp.target = mo;
			beltImp.SetState(beltImp.SeeState);
		}
		if (t == 600)
		{
			Console.Printf("AJARTEST info imp after 300 tics at (%.1f,%.1f,%.1f) health %d, in level %d", beltImp.pos.x, beltImp.pos.y, beltImp.pos.z, beltImp.health, level.IsPointInLevel(beltImp.pos));
			Check("impReported", true);
			// the player in P beyond the hatch: does it ride through RED to them?
			Pose(mo, 1300, 300, 0, 180);
			beltImp.SetOrigin((100, 192, 0), false);
			beltImp.target = mo;
		}
		if (t == 1000)
		{
			Console.Printf("AJARTEST info imp after 400 more tics at (%.1f,%.1f,%.1f) health %d, in level %d", beltImp.pos.x, beltImp.pos.y, beltImp.pos.z, beltImp.health, level.IsPointInLevel(beltImp.pos));
			Check("impReported2", true);
		}
	}
}

// --- MODE=7: the press that crushes (PLAN.md, "The belt lab: MODE 7, the press that crushes") ---------------------
// One run, parts A to G in order, each from a clean belt (BPClean): what rides is put down, watched to the end
// (AjarPressRider) and taken away. The press starts idle (the map's args) and is started here.
class AjarPressRider : Object
{
	Actor a;
	string name;
	int spawnHealth;
	int putOn, intoP, intoK, intoS, atHatch, hurt, died, woke, stirred, offBelt, lastMove, explodeAt;
	int strokeAtHatch, phaseAtHatch, strokeAtDeath;
	bool sleptAll;
	string wokeBy;
	double maxOff, ceilUnder, prevX, vIn;
	double t900, t1040, t1104, t1200;        // when it passed these x on P's belt, to a fraction of a tic
	Vector3 deathPos, wokePos, restPos, explodePos;
}

extend class AjarHandler
{
	AjarBeltPress bp;
	int bpPart, bpFrom, bpT1, bpT2, bpT3, bpN;
	double bpX1, bpX2;
	Array<AjarPressRider> bpR;
	Array<int> bpStrokeAt, bpLowAt, bpTopAt;
	Array<double> bpStrokeLow;
	double bpIdleT, bpIdleIn, bpIdleV;       // the crate with the press idle: 900..1200, over the press, vel in it
	Vector3 bpExplode;                       // where the barrel went off in C0
	Vector2 bpStood;
	bool bpSpeedOk;
	AjarPressRider bpSub, bpCrate, bpGun;

	void BPInfo(string s) { Console.Printf("AJARTEST info %s", s); }

	string BPRoom(Vector3 p)
	{
		if (p.y < -8) return "the hall";
		if (p.x < 656) return "H";
		if (p.x > 784 && p.x < 1104) return "P west of the hatch";
		if (p.x >= 1104 && p.x <= 1120) return "the hatch";
		if (p.x > 1120 && p.x < 1456) return "P east of the hatch";
		if (p.x > 1600 && p.x < 2256) return "K";
		if (p.x > 2384 && p.x < 2848) return "S";
		return "between rooms";
	}
	bool BPOnLine(Actor a) { return a && a.pos.z < 4 && (abs(a.pos.y - 192) <= 32 || (InK(a) && abs(a.pos.x - 1792) <= 32 && a.pos.y > 160)); }
	bool BPUnder(Actor a) { return a && a.pos.x + a.radius > 1040 && a.pos.x - a.radius < 1104 && abs(a.pos.y - 192) < 32 && a.pos.z < 40; }
	string BPAt(Actor a)
	{
		if (!a) return "gone";
		return String.Format("(%.1f,%.1f,%.1f) in %s, %s%s", a.pos.x, a.pos.y, a.pos.z, BPRoom(a.pos), BPOnLine(a) ? "on the line" : "off the line", BPUnder(a) ? ", under the press" : "");
	}
	string BPState(Actor a)
	{
		if (!a) return "gone";
		if (a.health <= 0) return String.Format("dead (%s)", a.bCorpse ? "corpse" : "not a corpse");
		return String.Format("%s, %s", a.InStateSequence(a.CurState, a.SpawnState) ? "in its spawn state" : "out of its spawn state", a.target ? "its target a " .. a.target.GetClassName() : "no target");
	}

	AjarPressRider BPRide(class<Actor> cls, double x, double y, int t, string name)
	{
		let a = Actor.Spawn(cls, (x, y, level.PointInSector((x, y)).floorplane.ZAtPoint((x, y))));
		a.angle = 0;
		return BPRideOf(a, t, name);
	}
	AjarPressRider BPRideOf(Actor a, int t, string name)
	{
		let r = new("AjarPressRider");
		r.a = a; r.name = name; r.putOn = t; r.spawnHealth = a.health; r.prevX = a.pos.x; r.lastMove = t; r.restPos = a.pos;
		r.ceilUnder = 999; r.sleptAll = true;
		r.t900 = r.t1040 = r.t1104 = r.t1200 = -1;
		bpR.Push(r);
		BeltWatch(a, name, t);
		return r;
	}

	double BPCross(double was, double now, double mark, int t) { return was < mark && now >= mark ? t - 1 + (mark - was) / (now - was) : -1; }

	void BPRidersTick(int t)
	{
		for (int i = 0; i < bpR.Size(); i++)
		{
			let r = bpR[i];
			Actor a = r.a;
			if (!a) continue;
			Vector3 p = a.pos;
			if (!r.intoP && p.x > 784 && p.x < 1456 && p.y > 0) r.intoP = t;
			if (!r.intoK && InK(a)) r.intoK = t;
			if (!r.intoS && InS(a)) r.intoS = t;
			if (!r.hurt && a.health < r.spawnHealth) r.hurt = t;
			if (!r.died && a.health <= 0) { r.died = t; r.deathPos = p; r.strokeAtDeath = bp.strokes; }
			if (a.health > 0)
			{
				if (!r.atHatch && p.x + a.radius > 1102 && p.x < 1104 && abs(p.y - 192) < 32)
				{
					r.atHatch = t; r.strokeAtHatch = bp.strokes; r.phaseAtHatch = bp.phase;
				}
				if (a.bIsMonster)
				{
					if (!r.woke && a.target) { r.woke = t; r.wokePos = p; r.wokeBy = a.target.GetClassName(); }
					if (!r.stirred && !a.InStateSequence(a.CurState, a.SpawnState)) r.stirred = t;
					if (a.target || !a.InStateSequence(a.CurState, a.SpawnState)) r.sleptAll = false;
				}
				if (!r.offBelt && !BPOnLine(a)) r.offBelt = t;
				if (abs(p.y - 192) < 64) r.maxOff = max(r.maxOff, abs(p.y - 192));
			}
			if (a is "ExplosiveBarrel" && !r.explodeAt && a.sprite == a.GetSpriteIndex('BEXP') && a.frame == 3) { r.explodeAt = t; r.explodePos = p; }
			if (BPUnder(a)) r.ceilUnder = min(r.ceilUnder, bp.CeilZ());
			if (r.t900 < 0) r.t900 = BPCross(r.prevX, p.x, 900, t);
			if (r.t1040 < 0) r.t1040 = BPCross(r.prevX, p.x, 1040, t);
			if (r.t1104 < 0) r.t1104 = BPCross(r.prevX, p.x, 1104, t);
			if (r.t1200 < 0) r.t1200 = BPCross(r.prevX, p.x, 1200, t);
			if (r.prevX < 1072 && p.x >= 1072 && abs(p.y - 192) < 32) r.vIn = a.vel.x;
			if ((p - r.restPos).Length() > 0.001) { r.lastMove = t; r.restPos = p; }
			r.prevX = p.x;
		}
	}

	bool BPResting(AjarPressRider r, int t, int tics) { return r && (!r.a || t - r.lastMove >= tics); }

	// what the press does, a line a transition (seen by its counters: the handler's tick may come before the press's)
	int bpSeenStroke, bpSeenLow, bpSeenTop, bpLastTopStroke;
	void BPPressTick(int t)
	{
		if (bp.strokes != bpSeenStroke) { bpSeenStroke = bp.strokes; bpStrokeAt.Push(t); BPInfo(String.Format("press: stroke %d down from t=%d", bp.strokes, t)); }
		if (bp.lowAt != bpSeenLow) { bpSeenLow = bp.lowAt; bpLowAt.Push(t); BPInfo(String.Format("press: at %.2f t=%d (%d tics after the stroke began)", bp.CeilZ(), t, bp.lowAt - bp.strokeAt)); }
		if (bp.topAt != bpSeenTop)
		{
			bpSeenTop = bp.topAt;
			bpLastTopStroke = bp.strokes;
			bpTopAt.Push(t);
			while (bpStrokeLow.Size() < bp.strokes) bpStrokeLow.Push(999);
			bpStrokeLow[bp.strokes - 1] = bp.strokeLow;
			BPInfo(String.Format("press: up again t=%d, stroke %d came down to %.2f, pressed %d tics so far, gave up %d", t, bp.strokes, bp.strokeLow, bp.pressedTics, bp.gaveUp));
		}
	}

	void BPClean()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a.player) continue;
			if (a.bIsMonster || a is "ExplosiveBarrel" || a is "AjarCrate" || a is "AjarBeltStop"
				|| (a is "Inventory" && a.bDropped && !Inventory(a).Owner))
				gone.Push(a);
		}
		for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		belts.Clear();
		bpR.Clear();
		bpSub = bpCrate = bpGun = null;
		bpT1 = bpT2 = bpT3 = bpN = 0;
	}

	void BPArrange(Actor mo, bool red, bool green, bool teal)
	{
		AjarDoor r = DoorOf(1), g = DoorOf(3), ta = LabLeaf(8, 0), tb = LabLeaf(8, 1);
		AjarFrame f;
		f = FindFrame(101); if (f.door && !(red && f.door == r)) BeltTake(mo, 101);
		f = FindFrame(102); if (f.door && !(green && f.door == g)) BeltTake(mo, 102);
		f = FindFrame(103); if (f.door && !(teal && f.door == ta)) BeltTake(mo, 103);
		f = FindFrame(104); if (f.door && !(teal && f.door == tb)) BeltTake(mo, 104);
		if (red) BeltHang(mo, r, 101);
		if (green) BeltHang(mo, g, 102);
		if (teal) { BeltHang(mo, ta, 103); BeltHang(mo, tb, 104); }
	}

	void BPCheats(Actor mo, bool god, bool notarget)
	{
		mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET);
		if (god) mo.player.cheats |= CF_GODMODE;
		if (notarget) mo.player.cheats |= CF_NOTARGET;
	}
	void BPHealth(Actor mo, int h) { mo.player.health = h; mo.health = h; }
	void BPInS(Actor mo) { Pose(mo, 2780, 320, 0, 180); }

	// the player's walk or run key, as eight.zs drives it
	void BPDrive(Actor mo, int fwd)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = fwd;
		pp.HandleMovement();
	}

	void BeltPress(Actor mo, int t)
	{
		if (t == 2)
		{
			bp = AjarBeltPress.Find();
			Check("pressThere", bp != null && bp.sec != null);
			if (bp)
			{
				bpSeenStroke = bp.strokes; bpSeenLow = bp.lowAt; bpSeenTop = bp.topAt;
				BPInfo(String.Format("press: x %.0f..%.0f, head %.2f over the belt, down to %.2f at %.2f a tic, %d tics up between strokes, held down %d, presses at most %d, crush %d every 4th tic, idle %d",
					1040., 1104., bp.topZ, bp.lowZ, bp.speed, bp.pause, AjarBeltPress.HOLD, AjarBeltPress.LONGEST, bp.crush, !bp.running));
			}
		}
		if (!bp || t < 5) return;
		BPRidersTick(t);
		BPPressTick(t);
		if (!bpFrom) bpFrom = t;
		int tt = t - bpFrom;
		bool done;
		if (bpPart == 0) done = BPIdleCrate(mo, t, tt);
		else if (bpPart == 1) done = BPPeriod(mo, t, tt);
		else if (bpPart == 2) done = BPCrates(mo, t, tt);
		else if (bpPart == 3) done = BPWaiting(mo, t, tt);
		else if (bpPart == 4) done = BPMonster(mo, t, tt, "DoomImp", "imp");
		else if (bpPart == 5) done = BPMonster(mo, t, tt, "Demon", "demon");
		else if (bpPart == 6) done = BPMonster(mo, t, tt, "ShotgunGuy", "sergeant");
		else if (bpPart == 7) done = BPBarrel(mo, t, tt);
		else if (bpPart >= 8 && bpPart <= 10) done = BPBlast(mo, t, tt, bpPart == 8 ? 64 : bpPart == 9 ? 128 : 192);
		else if (bpPart == 11) done = BPBlastBeside(mo, t, tt);
		else if (bpPart == 12) done = BPBarrelRound(mo, t, tt);
		else if (bpPart == 13) done = BPAmbushSeen(mo, t, tt);
		else if (bpPart == 14) done = BPAmbushUnseen(mo, t, tt);
		else if (bpPart == 15) done = BPRound(mo, t, tt, true);
		else if (bpPart == 16) done = BPRound(mo, t, tt, false);
		else if (bpPart == 17) done = BPPlayer(mo, t, tt);
		else if (bpPart == 18) done = BPKept(mo, t, tt);
		else return;
		if (done)
		{
			BPClean();
			bpPart++;
			bpFrom = t + 1;
			if (bpPart == 19) BPInfo(String.Format("MODE 7 done at t=%d", t));
		}
	}

	// A. The press idle: a crate through P, for the time against which the others are measured.
	bool BPIdleCrate(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, false, false);
			BPInS(mo);
			Check("pressIdleAtStart", !bp.running && bp.Up() && bp.strokes == 0 && abs(bp.CeilZ() - bp.topZ) < 0.01 && abs(bp.topZ - 128) < 0.01);
			bpCrate = BPRide("AjarCrate", 64, 192, t, "crateIdle");
		}
		let r = bpCrate;
		if (tt < 30 || !BPResting(r, t, 20)) return tt > 500;
		let c = AjarCrate(r.a);
		bpIdleT = r.t1200 - r.t900; bpIdleIn = r.t1104 - r.t1040; bpIdleV = r.vIn;
		BPInfo(String.Format("A: press idle: crateIdle 900..1200 in %.3f tics, over the press (1040..1104) %.3f, vel.x %.3f in it; rests at %s, stamps %s, health %d",
			bpIdleT, bpIdleIn, bpIdleV, BPAt(c), c.StampList(), c.health));
		Check("crateIdleThrough", abs(c.pos.x - 1440) < 2 && c.StampList() == "1" && bpIdleT > 0);
		return true;
	}

	// A. The press alone: started, two whole strokes.
	bool BPPeriod(Actor mo, int t, int tt)
	{
		if (tt == 0) { bp.Start(); bpT1 = bpStrokeAt.Size(); }
		if (bpStrokeAt.Size() < bpT1 + 3) return tt > 600;
		int s1 = bpStrokeAt[bpT1], s2 = bpStrokeAt[bpT1 + 1], s3 = bpStrokeAt[bpT1 + 2];
		int l1 = bpLowAt[bpT1], u1 = bpTopAt[bpT1];
		double low = min(bpStrokeLow[bpT1], bpStrokeLow[bpT1 + 1]);
		BPInfo(String.Format("A: the press alone: strokes began t=%d, %d, %d: period %d and %d tics; down in %d tics, held %d, up again %d tics after the stroke began, then %d tics up before the next, lowest %.3f over the belt",
			s1, s2, s3, s2 - s1, s3 - s2, l1 - s1, AjarBeltPress.HOLD, u1 - s1, s2 - u1, low));
		Check("pressStrokesRegular", s2 - s1 == s3 - s2 && s2 - s1 > 0);
		Check("pressReaches40", abs(low - 40) < 0.01 && bp.gaveUp == 0 && bp.pressedTics == 0);
		return true;
	}

	// A. Six crates through P while it runs, 15 tics apart (one press period is about 85).
	bool BPCrates(Actor mo, int t, int tt)
	{
		if (tt <= 75 && tt % 15 == 0) BPRide("AjarCrate", 64, 192, t, "crate" .. (tt / 15 + 1));
		if (tt < 120) return false;
		bool all = true;
		for (int i = 0; i < bpR.Size(); i++) if (!BPResting(bpR[i], t, 20)) all = false;
		if (!all && tt < 700) return false;
		bool slowed = false, harmed = false, stamps = true, low = false;
		bpSpeedOk = true;
		for (int i = 0; i < bpR.Size(); i++)
		{
			let r = bpR[i];
			let c = AjarCrate(r.a);
			double took = r.t1200 - r.t900, over = r.t1104 - r.t1040;
			BPInfo(String.Format("A: %s 900..1200 in %.3f tics (idle %.3f), over the press %.3f (idle %.3f), vel.x %.3f in it (idle %.3f), the press's ceiling down to %.2f while it was under it; rests %s, stamps %s, health %d",
				r.name, took, bpIdleT, over, bpIdleIn, r.vIn, bpIdleV, r.ceilUnder, BPAt(c), c.StampList(), c.health));
			if (r.t900 < 0 || r.t1200 < 0 || abs(took - bpIdleT) >= 0.5) slowed = true;
			if (abs(over - bpIdleIn) >= 0.25 || abs(r.vIn - bpIdleV) >= 0.01) bpSpeedOk = false;
			if (c.health != c.SpawnHealth()) harmed = true;
			if (c.StampList() != "1") stamps = false;
			if (r.ceilUnder < 40.01) low = true;
		}
		Check("cratesNotSlowed", !slowed && bpR.Size() == 6);
		Check("cratesNotHarmed", !harmed);
		Check("cratesStampsKept", stamps);
		Check("aCratePassedUnderItAtItsLowest", low);
		return true;
	}

	// A. A crate held under the press by a post in the hatch (as behind something waiting) for three strokes.
	bool BPWaiting(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			Actor.Spawn("AjarBeltStop", (1112, 192, 0));
			bpCrate = BPRide("AjarCrate", 1000, 192, t, "crateWaiting");
		}
		let r = bpCrate;
		let c = r.a;
		if (!bpT1)
		{
			if (tt > 10 && BPResting(r, t, 3)) { bpT1 = t; bpN = bp.strokes; bpX1 = c.pos.x; BPInfo(String.Format("A: crateWaiting stopped at t=%d %s, stroke %d", t, BPAt(c), bp.strokes)); }
			return tt > 300;
		}
		if (!bpT2)
		{
			if (bpLastTopStroke < bpN + 3) return t - bpT1 > 500;
			// strokes bpN+1 .. bpN+3 have come down and gone up again (the one under way when it stopped may not count)
			bpT2 = t;
			double lo1 = bpStrokeLow[bpN], lo2 = bpStrokeLow[bpN + 1], lo3 = bpStrokeLow[bpN + 2];
			BPInfo(String.Format("A: crateWaiting under the press for strokes %d to %d: they came down to %.2f, %.2f, %.2f; the crate at %s (stopped at x %.3f), health %d, lowest ceiling over it %.2f",
				bpN + 1, bpN + 3, lo1, lo2, lo3, BPAt(c), bpX1, c.health, r.ceilUnder));
			Check("crateWaitsUnderPressUnharmed", c.health == c.SpawnHealth() && c.pos.x == bpX1 && BPUnder(c));
			Check("pressReaches40OverACrate", abs(lo1 - 40) < 0.01 && abs(lo2 - 40) < 0.01 && abs(lo3 - 40) < 0.01);
			let it = ThinkerIterator.Create("AjarBeltStop");
			Actor s;
			while (s = Actor(it.Next())) s.Destroy();
			return false;
		}
		if (t - bpT2 < 40) return false;
		BPInfo(String.Format("A: the post taken away, crateWaiting 40 tics later at %s", BPAt(c)));
		Check("crateGoesOnAfterWaiting", c.pos.x > 1130);
		return true;
	}

	// B. A sleeping monster put on H's belt, RED in 101, GREEN in 102, the player in S (notarget).
	bool BPMonster(Actor mo, int t, int tt, class<Actor> kind, string name)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, true, false);
			BPInS(mo);
			BPCheats(mo, true, true);
			bpSub = BPRide(kind, 64, 192, t, name);
		}
		let r = bpSub;
		let a = r.a;
		if (r.died && !bpCrate && t > r.died) bpCrate = BPRide("AjarCrate", 64, 192, t, "crateBehind" .. name);
		if (r.died && !bpGun && kind == "ShotgunGuy")
		{
			let it = ThinkerIterator.Create("Shotgun");
			Inventory g;
			while (g = Inventory(it.Next())) if (!g.Owner && g.bDropped) { bpGun = BPRideOf(g, t, "shotgun"); BPInfo(String.Format("B: the sergeant's shotgun dropped at t=%d %s", t, BPAt(g))); break; }
		}
		if (!(r.died && t - r.died >= 300) && tt < 900) return false;
		BPInfo(String.Format("B: %s put on at t=%d, into P t=%d, at the hatch t=%d (stroke %d, the press %s), first hurt t=%d, dead t=%d (%d tics after the first hurt; stroke %d) at (%.1f,%.1f); woke (a target) %s, left its spawn state %s; off the line while alive %s, furthest across the belt %.1f",
			name, r.putOn, r.intoP, r.atHatch, r.strokeAtHatch, r.phaseAtHatch == 0 ? "up" : r.phaseAtHatch == 1 ? "coming down" : r.phaseAtHatch == 2 ? "down" : "going up",
			r.hurt, r.died, r.died - r.hurt, r.strokeAtDeath, r.deathPos.x, r.deathPos.y,
			r.woke ? String.Format("at t=%d", r.woke) : "never", r.stirred ? String.Format("at t=%d", r.stirred) : "never",
			r.offBelt ? String.Format("at t=%d", r.offBelt) : "never", r.maxOff));
		BPInfo(String.Format("B: %s 300 tics after its death: %s, %s; came into K %s; last moved t=%d", name, BPAt(a), BPState(a), r.intoK ? String.Format("at t=%d", r.intoK) : "never", r.lastMove));
		if (bpGun) BPInfo(String.Format("B: the shotgun: %s, into K %s, last moved t=%d", BPAt(bpGun.a), bpGun.intoK ? String.Format("at t=%d", bpGun.intoK) : "never", bpGun.lastMove));
		else if (kind == "ShotgunGuy") BPInfo("B: no dropped shotgun found");
		let c = bpCrate;
		if (c) BPInfo(String.Format("B: the crate put on behind the %s at t=%d: %s, stamps %s, through the hatch at t=%.1f", name, c.putOn, BPAt(c.a), AjarCrate(c.a) ? AjarCrate(c.a).StampList() : "-", c.t1104));
		string n = name.Left(1).MakeUpper() .. name.Mid(1);
		Check(name .. "HeldAtHatch", r.atHatch > 0);
		Check(name .. "KilledByPress", r.died > 0 && r.deathPos.x > 1040 && r.deathPos.x < 1104);
		Check(name .. "StayedOnBelt", !r.offBelt || r.offBelt >= r.died);
		Check("lineNotJammed" .. n, c && c.a && (c.a.pos.x > 1130 || InK(c.a)));
		return true;
	}

	// C. A barrel through RED into P under the running press (the player in S).
	bool BPBarrel(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, false, false);
			BPInS(mo);
			bpSub = BPRide("ExplosiveBarrel", 64, 192, t, "barrel");
		}
		let r = bpSub;
		if (!(r.explodeAt && t - r.explodeAt >= 40) && tt < 700) return false;
		bpExplode = r.explodePos;
		BPInfo(String.Format("C: barrel put on t=%d, into P t=%d, at the hatch t=%d (stroke %d under way: %d, the press %s), first hurt t=%d, set off t=%d (stroke %d), went off (A_Explode) t=%d at (%.1f,%.1f,%.1f) in %s",
			r.putOn, r.intoP, r.atHatch, r.strokeAtHatch, r.phaseAtHatch != 0, r.phaseAtHatch == 0 ? "up" : r.phaseAtHatch == 1 ? "coming down" : r.phaseAtHatch == 2 ? "down" : "going up",
			r.hurt, r.died, r.strokeAtDeath, r.explodeAt, r.explodePos.x, r.explodePos.y, r.explodePos.z, BPRoom(r.explodePos)));
		Check("barrelSetOffByPress", r.died > 0 && r.deathPos.x > 1040 && r.deathPos.x < 1104 && r.explodeAt > 0);
		return true;
	}

	// where the player stands for the blast at d from where C's barrel went off: beside the belt (y 128), on the side
	// of the hatch it went off on
	Vector2 BPBeside(double d, double y = 128)
	{
		double dy = bpExplode.y - y, dx = sqrt(max(0, d * d - dy * dy));
		return bpExplode.x < 1104 ? (bpExplode.x - dx, y) : (bpExplode.x + dx, y);
	}

	// C. The blast at d: a barrel put on P's belt at 1000, the player beside the belt at d from where C's went off.
	bool BPBlast(Actor mo, int t, int tt, double d)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, false, false);
			Vector2 at = BPBeside(d);
			Pose(mo, at.x, at.y, 0, 90);
			BPCheats(mo, false, true);
			BPHealth(mo, 100);
			bpSub = BPRide("ExplosiveBarrel", 1000, 192, t, "barrel" .. int(d));
		}
		let r = bpSub;
		if (r.explodeAt == t) { bpX1 = (mo.pos.xy - r.explodePos.xy).Length(); bpX2 = max(abs(mo.pos.x - r.explodePos.x), abs(mo.pos.y - r.explodePos.y)); bpStood = mo.pos.xy; }
		if (!(r.explodeAt && t - r.explodeAt >= 10) && tt < 500) return false;
		int lost = 100 - mo.health;
		BPInfo(String.Format("C: the blast at %.0f: barrel set off t=%d (stroke %d), went off t=%d at (%.1f,%.1f) in %s; the player stood at (%.1f,%.1f): %.1f from it (%.1f along the bigger axis, Doom's measure), lost %d health",
			d, r.died, r.strokeAtDeath, r.explodeAt, r.explodePos.x, r.explodePos.y, BPRoom(r.explodePos), bpStood.x, bpStood.y, bpX1, bpX2, lost));
		Check("blastAt" .. int(d) .. "Measured", r.explodeAt > 0 && r.died > 0 && r.deathPos.x > 1040 && r.deathPos.x < 1104);
		BPHealth(mo, 100);
		BPCheats(mo, true, true);
		return true;
	}

	// C. A crate beside where the barrel goes off and a second barrel 96 from it, both on the floor beside the belt.
	bool BPBlastBeside(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, false, false);
			BPInS(mo);
			bpSub = BPRide("ExplosiveBarrel", 1000, 192, t, "barrel");
			Vector2 c = BPBeside(64, 124), b = BPBeside(96, 128);
			bpCrate = BPRide("AjarCrate", c.x, c.y, t, "crateBeside");
			bpGun = BPRide("ExplosiveBarrel", b.x, b.y, t, "barrel2");
		}
		AjarPressRider r = bpSub, c = bpCrate, b = bpGun;
		if (!(r.explodeAt && t - r.explodeAt >= 60) && tt < 500) return false;
		Vector2 cp = BPBeside(64, 124);
		double bd = b.died || !b.a ? (b.deathPos.xy - r.explodePos.xy).Length() : (b.a.pos.xy - r.explodePos.xy).Length();
		BPInfo(String.Format("C: beside: the barrel went off t=%d at (%.1f,%.1f); the crate %.1f from it: health %d of %d, %s (put at (%.1f,%.1f)); barrel2 %.1f from it: first hurt t=%d, set off t=%d, went off t=%d, %s",
			r.explodeAt, r.explodePos.x, r.explodePos.y, (c.a.pos.xy - r.explodePos.xy).Length(), c.a.health, c.spawnHealth, BPAt(c.a), cp.x, cp.y,
			bd, b.hurt, b.died, b.explodeAt, BPAt(b.a)));
		Check("crateUnharmedByBlast", c.a.health == c.spawnHealth && (c.a.pos.xy - cp).Length() < 0.01);
		return true;
	}

	// C. A barrel round the line where no press and no hatch is: from P east of the hatch through GREEN (turned), K's
	// corner, the TEAL Pair, to S's scale.
	bool BPBarrelRound(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, true, true);
			Pose(mo, 2780, 340, 0, 180);
			bpSub = BPRide("ExplosiveBarrel", 1200, 192, t, "barrelRound");
		}
		let r = bpSub;
		if (!(tt > 60 && BPResting(r, t, 35)) && tt < 800) return false;
		BPInfo(String.Format("C: barrelRound: into K t=%d, into S t=%d, rests (since t=%d) at %s, health %d", r.intoK, r.intoS, r.lastMove, BPAt(r.a), r.a ? r.a.health : -1));
		Check("barrelToScale", r.a && InS(r.a) && r.a.pos.x > 2528 && r.a.pos.x < 2688 && r.a.health == 20 && r.intoK > 0);
		return true;
	}

	// D. Three sleeping imps, 35 tics apart, the player in P beside the belt west of the hatch, in sight, not notarget.
	bool BPAmbushSeen(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, false, false);
			Pose(mo, 1000, 96, 0, 180);
			BPCheats(mo, true, false);
		}
		if (tt <= 70 && tt % 35 == 0) BPRide("DoomImp", 64, 192, t, "imp" .. (tt / 35 + 1));
		// in the doorway (the frame's line 656, the far side's 784) or pushed: the gaps along the belt
		if (tt > 0 && tt % 5 == 0)
		{
			for (int i = 0; i < bpR.Size(); i++)
			{
				Actor a = bpR[i].a;
				if (a && a.health > 0 && ((a.pos.x + a.radius > 656 && a.pos.x - a.radius < 656) || (a.pos.x + a.radius > 784 && a.pos.x - a.radius < 784)) && a.vel.xy.Length() < 0.5)
					BPInfo(String.Format("D: t=%d %s standing in a doorway %s", t, bpR[i].name, BPAt(a)));
			}
		}
		int last = 0;
		bool all = bpR.Size() == 3;
		for (int i = 0; i < bpR.Size(); i++) { if (!bpR[i].intoP) all = false; else last = max(last, bpR[i].intoP); }
		if (!(all && t - last >= 200) && tt < 600) return false;
		for (int i = 0; i < bpR.Size(); i++)
		{
			let r = bpR[i];
			BPInfo(String.Format("D: in sight: %s put on t=%d, into P %s, woke %s, left its spawn state %s, off the line %s, hurt %s, dead %s; at t=%d: %s, %s, health %d",
				r.name, r.putOn, r.intoP ? String.Format("t=%d (%d after the first was put on)", r.intoP, r.intoP - bpR[0].putOn) : "never",
				r.woke ? String.Format("t=%d at (%.1f,%.1f) in %s, its target a %s", r.woke, r.wokePos.x, r.wokePos.y, BPRoom(r.wokePos), r.wokeBy) : "never",
				r.stirred ? String.Format("t=%d", r.stirred) : "never", r.offBelt ? String.Format("t=%d", r.offBelt) : "never",
				r.hurt ? String.Format("t=%d", r.hurt) : "never", r.died ? String.Format("t=%d at (%.1f,%.1f)", r.died, r.deathPos.x, r.deathPos.y) : "no",
				t, BPAt(r.a), BPState(r.a), r.a ? r.a.health : 0));
		}
		BPInfo(String.Format("D: in sight: %s came through; the last %d tics ago", all ? "all three" : "not all", last ? t - last : -1));
		Check("ambushInSightReported", bpR.Size() == 3);
		BPCheats(mo, true, true);
		return true;
	}

	// D. The same with the player in S, notarget: they ride asleep to the hatch and the press takes them.
	bool BPAmbushUnseen(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, true, false);
			BPInS(mo);
			BPCheats(mo, true, true);
		}
		if (tt <= 70 && tt % 35 == 0) BPRide("DoomImp", 64, 192, t, "imp" .. (tt / 35 + 1));
		if (tt <= 70) return false;
		bool all = true;
		int last = 0;
		for (int i = 0; i < 3; i++) { if (!bpR[i].died) all = false; else last = max(last, bpR[i].died); }
		if (all && !bpCrate) bpCrate = BPRide("AjarCrate", 64, 192, t, "crateAfter");
		let c = bpCrate;
		bool through = c && c.a && (c.a.pos.x > 1130 || InK(c.a));
		if (!(through && c.t1104 > 0 && t - c.t1104 > 60) && tt < 1200) return false;
		bool asleep = true, under = true;
		for (int i = 0; i < 3; i++)
		{
			let r = bpR[i];
			BPInfo(String.Format("D: unseen: %s put on t=%d, at the hatch %s (stroke %d), first hurt %s, dead %s at (%.1f,%.1f) (stroke %d); woke %s, left its spawn state %s; now %s, %s",
				r.name, r.putOn, r.atHatch ? String.Format("t=%d", r.atHatch) : "never", r.strokeAtHatch, r.hurt ? String.Format("t=%d", r.hurt) : "never",
				r.died ? String.Format("t=%d", r.died) : "never", r.deathPos.x, r.deathPos.y, r.strokeAtDeath,
				r.woke ? String.Format("t=%d", r.woke) : "never", r.stirred ? String.Format("t=%d", r.stirred) : "never", BPAt(r.a), BPState(r.a)));
			if (r.woke) asleep = false;
			if (!r.died || r.deathPos.x < 1020 || r.deathPos.x > 1104) under = false;
		}
		BPInfo(String.Format("D: unseen: all three dead %d, the last %d tics after the first was put on; the crate after them put on t=%d, through the hatch t=%.1f, now %s",
			all, last - bpR[0].putOn, c ? c.putOn : -1, c ? c.t1104 : -1., c ? BPAt(c.a) : "none"));
		Check("ambushAllPressed", all && under);
		Check("ambushRodeAsleep", asleep);
		Check("lineClearAfterAmbush", through);
		return true;
	}

	// E. A sleeping imp all the way round, the press idle: from P east of the hatch, GREEN in 102 (turned), K's
	// corner, a TEAL leaf in 103 and its twin in 104, to S (notarget). First the player in S (`inS`), where the imp
	// sees them through the Pair as it comes to 103; then the player in H, out of sight of the whole way.
	bool BPRound(Actor mo, int t, int tt, bool inS)
	{
		string e = inS ? "E (the player in S)" : "E (the player in H)";
		if (tt == 0)
		{
			bp.Halt();
			BPArrange(mo, true, true, true);
			if (inS) Pose(mo, 2780, 340, 0, 180); else Pose(mo, 300, 320, 0, 0);
			BPCheats(mo, true, true);
			bpSub = BPRide("DoomImp", 1200, 192, t, "impRound");
		}
		let r = bpSub;
		if (!(tt > 60 && BPResting(r, t, 35)) && tt < 800) return false;
		BPInfo(String.Format("%s: impRound: into K t=%d, into S t=%d, rests since t=%d at %s, %s; asleep all the way %d, woke %s, off the line %s; the press %s",
			e, r.intoK, r.intoS, r.lastMove, BPAt(r.a), BPState(r.a), r.sleptAll,
			r.woke ? String.Format("t=%d at (%.1f,%.1f) in %s, its target a %s", r.woke, r.wokePos.x, r.wokePos.y, BPRoom(r.wokePos), r.wokeBy) : "never",
			r.offBelt ? String.Format("t=%d", r.offBelt) : "never", bp.Up() && !bp.running ? "idle, up" : "not idle"));
		if (inS) Check("impRoundSeenReported", r.a && r.intoK > 0);
		else
		{
			Check("impRoundAsleep", r.sleptAll && !r.woke);
			Check("impRoundToS", r.a && r.intoK > 0 && InS(r.a) && BPOnLine(r.a));
			bp.Start();
		}
		return true;
	}

	// F. The player standing still on H's belt, RED in 101, the press running, god mode off (health 1000 so as to
	// last; given back after): what a stroke takes; then whether walking, then running, west gets them off it.
	bool BPPlayer(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, false, false);
			Pose(mo, 64, 192, 0, 0);
			BPCheats(mo, false, true);
			BPHealth(mo, 1000);
			BeltWatch(mo, "player", t);
			bpT1 = bpT2 = bpT3 = bpN = 0;
			bpX1 = bpX2 = 0;
			bpHundred = 0;
		}
		// bpT1 first hurt, bpN the stroke it came in; bpT2 the stroke's end (going up); then a walk, then a run west
		if (!bpT1 && mo.health < 1000) { bpT1 = t; bpN = bp.strokes; BPInfo(String.Format("F: first hurt t=%d at %s, stroke %d, health %d", t, BPAt(mo), bp.strokes, mo.health)); }
		if (bpT1 && !bpHundred && mo.health <= 900) { bpHundred = t; BPInfo(String.Format("F: 100 health gone at t=%d, %d tics after the first hurt (a player with 100 would be dead)", t, t - bpT1)); }
		if (bpT1 && (t - bpT1) % 35 == 0 && t - bpT1 <= 140) BPInfo(String.Format("F: t=%d (%d after the first hurt) health %d, %s, the press at %.2f", t, t - bpT1, mo.health, BPAt(mo), bp.CeilZ()));
		if (bpT1 && !bpT2 && bp.phase == 3)
		{
			bpT2 = t;
			bpX1 = mo.health;
			BPInfo(String.Format("F: the stroke that held the player goes up t=%d (gave up %d): %d tics after the first hurt, health 1000 -> %d (%.1f a second); %s",
				t, bp.gaveUp, t - bpT1, mo.health, (1000 - mo.health) * 35. / (t - bpT1), BPAt(mo)));
		}
		// the walk: from the tic the press starts going up to the next stroke's start
		if (bpT2 && !bpT3)
		{
			if (bp.strokes == bpN) { mo.angle = 180; BPDrive(mo, 0x1900); bpX2 = min(bpX2 ? bpX2 : 99999, mo.pos.x); }
			else { bpT3 = t; BPInfo(String.Format("F: walking west from t=%d to the next stroke t=%d: furthest west x %.1f (off the press at x < 1024), now %s, health %d", bpT2, t, bpX2, BPAt(mo), mo.health)); bpX2 = 0; mo.angle = 0; }
			return false;
		}
		if (!bpT3) return tt > 900;
		// the run: once the next stroke has gone up again
		if (!bpFrom2 && bp.phase == 3) { bpFrom2 = t; bpN = bp.strokes; BPInfo(String.Format("F: the next stroke goes up t=%d, health %d; now running west", t, mo.health)); }
		if (bpFrom2)
		{
			if (bp.strokes == bpN && mo.pos.x > 1000) { mo.angle = 180; BPDrive(mo, 0x3200); return false; }
			BPInfo(String.Format("F: running west from t=%d: at t=%d %s, health %d, the press %s", bpFrom2, t, BPAt(mo), mo.health, bp.phase == 0 ? "up" : "moving"));
			Check("playerHurtByPress", bpT1 > 0 && bpX1 < 1000);
			Check("playerReported", true);
			bpFrom2 = 0;
			BPHealth(mo, 100);
			BPCheats(mo, true, true);
			let w = Watched(mo);
			if (w) w.a = null;
			return true;
		}
		return tt > 1500;
	}
	int bpFrom2, bpHundred;

	// G. Nothing else disturbed: RED in 101, GREEN in 102, the press running; a crate through RED, under the press
	// and the hatch, through GREEN into K; frames, doors, stations and the press stay put.
	bool BPKept(Actor mo, int t, int tt)
	{
		if (tt == 0)
		{
			BPArrange(mo, true, true, false);
			BPInS(mo);
			keptA.Clear(); keptX.Clear(); keptY.Clear();
			BeltKeep();
			keptA.Push(bp); keptX.Push(bp.pos.x); keptY.Push(bp.pos.y);
			bpCrate = BPRide("AjarCrate", 64, 192, t, "crateG");
			bpT1 = bp.strokes;
		}
		let r = bpCrate;
		if (!(tt > 60 && BPResting(r, t, 20)) && tt < 700) return false;
		let c = AjarCrate(r.a);
		BPInfo(String.Format("G: crateG over the press %.3f tics (idle %.3f), vel.x %.3f in it (idle %.3f), the ceiling down to %.2f over it; into K t=%d, rests %s, stamps %s; the press made %d strokes meanwhile",
			r.t1104 - r.t1040, bpIdleIn, r.vIn, bpIdleV, r.ceilUnder, r.intoK, BPAt(c), c.StampList(), bp.strokes - bpT1));
		Check("beltSpeedUnderPress", bpSpeedOk && abs((r.t1104 - r.t1040) - bpIdleIn) < 0.25 && abs(r.vIn - bpIdleV) < 0.01);
		Check("crateThroughPressAndGreen", InK(c) && abs(c.pos.x - 2240) < 2 && c.StampList() == "1,3" && bp.strokes > bpT1);
		Check("framesAndDoorsStayPut", BeltKept());
		return true;
	}
}
