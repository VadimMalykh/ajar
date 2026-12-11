// The flood's lab (map FLOOD: tools/map_flood.py; the tests floodtest.zs; PLAN.md, "The flood (question 4)"): what a
// flood of Doom's monsters through hung doors gives, measured for MAP30. MAP01's cell, hall and vault as MAP01 builds
// them; RED hangs in the cell's frame 101 (open onto the hall's west wall, 201), GREEN in the hall's frame 102 (open
// onto the vault's west wall, 203). The vault is the source.
//
//  The spawner (AjarFlood), started by the lever in the hall's west wall (line LEVER): every `period` tics, while fewer
//  than `cap` of its monsters are alive, one monster appears on a free spawn spot on the vault's floor (never where it
//  would overlap anything: while no spot is free it waits, tic by tic), with Doom's own spawn fire (SpawnFire and the
//  boss spawner's sound, as Doom II's A_SpawnFly makes them). Kinds: only what fits a door (radius to 31, height to
//  96); `mix` 0 imps only, 1 light (zombiemen, shotgun guys, imps, demons), 2 full (all ten, weighted toward the small
//  ones). The kinds are picked by the named random source AjarFlood, seeded with `seed` when the flood starts. Each
//  spawned monster has the player as its target and is woken (its see state). Dead ones are removed `corpse` seconds
//  after they died. `sink` (seconds, 0 off; a measuring device of the tests only): a monster that has been in the cell
//  that long is taken away, as if killed there, so that the door's flow is not stopped by a full cell.
//  Settings: the CVar ajar_flood, "name=value" by commas (e.g. "period=18,cap=40,mix=2,lead=1"); unnamed ones take
//  `defaults` (set by a test), then the built-in ones: period 35, cap 30, mix 1, lead 1, corpse 10, seed 1, sink 0.
//
//  Leading (`lead` 1; 0 is the game as it is): a flood monster that cannot see the player heads for the mouth of the
//  next open door on the way to him (vault -> GREEN's far side -> the hall -> RED's far side -> the cell; and back the
//  other way) and walks through as monsters do. It is the game's own machinery (enemies.zs, AjarSense): what Look()
//  sets when a monster sees the player through a door (its `via`, the lure, the lure as its target) is set here for
//  flood monsters instead, from where they are; Steer(), RoomBeyond(), GiveUp(), Crossed() and Leave() then do all the
//  rest as for any monster led. Nothing in AjarSense is changed, and no other monster is touched.
//
//  GREEN is not to be taken down here: it is rusted to its frame (AjarDoor.rusted, MAP26's), so USE says "Rusted to its
//  frame." and it stays. RED comes down as any door; whatever stands in its opening then is set clear of it on the
//  hall's side (ClearOpening: the loop lab's, loop.zs, copied with its lines as arguments).
// Nothing new is said on screen.
#include "zscript/floodtest.zs"

class AjarFlood : EventHandler
{
	// as tools/map_flood.py and map_hinges1.py have them
	const RED_FRAME = 101;          // the cell's frame
	const RED_FAR = 201;            // far_id(RED): the hall's west wall
	const GREEN_FRAME = 102;        // the hall's frame, its south wall
	const GREEN_FAR = 203;          // far_id(GREEN): the vault's west wall
	const LEVER = 2781;
	const RED_COLOUR = 1;
	const GREEN_COLOUR = 3;
	enum Regions { NOWHERE, VAULT, HALL, CELL }

	// the spawn spots: the vault's floor in front of its north, south and east walls (72 apart, clear of its torches)
	static const double SPOT_X[] = { 2096, 2168, 2240, 2096, 2168, 2240, 2272, 2272 };
	static const double SPOT_Y[] = { 56, 56, 56, 264, 264, 264, 128, 192 };
	// the kinds, and their weights in mix 1 and mix 2
	static const string KINDS[] = { "ZombieMan", "ShotgunGuy", "ChaingunGuy", "DoomImp", "Demon", "Spectre", "LostSoul", "Cacodemon", "HellKnight", "Revenant" };
	static const int LIGHT[] = { 3, 2, 0, 4, 2, 0, 0, 0, 0, 0 };
	static const int FULL[] = { 3, 3, 1, 5, 2, 1, 1, 1, 1, 1 };

	AjarHandler h;
	AjarDoor red, green;
	int period, cap, mix, lead, corpse, seed, sink;
	string defaults;                // a test's settings, under the CVar's
	bool still;                     // (the pictures only, floodtest.zs mode 8) what appears is not woken and has no target
	bool on;
	int startedAt;
	int due;                        // the level's tic the next monster is due (it waits while no spot is free)

	// the flood's monsters, and for each: when it died, came into the hall, into the cell (0: not yet)
	Array<Actor> mons;
	Array<int> diedAt, hallAt, cellAt;
	int spawned, died, removed, sunk, waitTics, leads;
	int redDownAt, cleared;         // RED last taken off the cell's frame, and what was set clear of its opening then
	bool redDown;

	// --- places ----------------------------------------------------------------------------------------------------
	static int Region(Vector2 p)
	{
		if (p.x >= 0 && p.x <= 256 && p.y >= -1500 && p.y <= -1200) return CELL;
		if (p.x >= -64 && p.x <= 1280 && p.y >= -64 && p.y <= 832) return HALL;
		if (p.x >= 1936 && p.x <= 2320 && p.y >= 0 && p.y <= 320) return VAULT;
		return NOWHERE;
	}
	static string RegionName(int r) { static const string n[] = { "?", "vault", "hall", "cell" }; return n[clamp(r, 0, 3)]; }

	// --- settings ----------------------------------------------------------------------------------------------------
	static int Setting(string all, string key, int dflt)
	{
		Array<string> parts;
		all.Split(parts, ",");
		for (int i = 0; i < parts.Size(); i++)
		{
			Array<string> kv;
			parts[i].Split(kv, "=");
			if (kv.Size() == 2 && kv[0] ~== key) return kv[1].ToInt();
		}
		return dflt;
	}
	int Set(string key, int builtin)
	{
		let cv = CVar.FindCVar("ajar_flood");
		return Setting(cv ? cv.GetString() : "", key, Setting(defaults, key, builtin));
	}
	string Settings() { return String.Format("period=%d,cap=%d,mix=%d,lead=%d,corpse=%d,seed=%d,sink=%d", period, cap, mix, lead, corpse, seed, sink); }

	// --- the level ---------------------------------------------------------------------------------------------------
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		red = h.DoorOf(RED_COLOUR);
		green = h.DoorOf(GREEN_COLOUR);
		if (green) green.rusted = true;         // USE: "Rusted to its frame." (ajar.zs UseFrame), and it stays
	}

	override void WorldLinePreActivated(WorldEvent e)
	{
		Line l = e.ActivatedLine;
		if (l && l.GetID(0) == LEVER && !on) Start();
	}

	void Start()
	{
		period = max(1, Set("period", 35));
		cap = max(0, Set("cap", 30));
		mix = clamp(Set("mix", 1), 0, 2);
		lead = Set("lead", 1);
		corpse = max(0, Set("corpse", 10));
		seed = Set("seed", 1);
		sink = max(0, Set("sink", 0));
		SetRandomSeed[AjarFlood](seed);
		on = true;
		startedAt = level.maptime;
		due = level.maptime;
	}

	int Alive()
	{
		int n = 0;
		for (int i = 0; i < mons.Size(); i++) if (mons[i] && mons[i].health > 0) n++;
		return n;
	}
	int Index(Actor a)
	{
		for (int i = 0; i < mons.Size(); i++) if (mons[i] == a) return i;
		return -1;
	}

	override void WorldTick()
	{
		if (!h) return;
		WatchRed();
		let p = players[consoleplayer].mo;
		if (!on || !p) return;
		// the spawner
		if (level.maptime >= due && Alive() < cap)
		{
			if (SpawnOne(p)) due = level.maptime + period;
			else waitTics++;
		}
		else if (level.maptime >= due) due += period;        // at the cap: this one is skipped
		for (int i = 0; i < mons.Size(); i++)
		{
			Actor a = mons[i];
			if (!a) continue;
			if (a.health <= 0)
			{
				if (!diedAt[i]) { diedAt[i] = level.maptime; died++; }
				if (level.maptime - diedAt[i] >= corpse * 35) { a.Destroy(); mons[i] = null; removed++; }
				continue;
			}
			int r = Region(a.pos.xy);
			if (r == HALL && !hallAt[i]) hallAt[i] = level.maptime;
			if (r == CELL && !cellAt[i]) cellAt[i] = level.maptime;
			if (sink && cellAt[i] && r == CELL && level.maptime - cellAt[i] >= sink * 35)
			{
				Actor.Spawn("TeleportFog", a.pos, ALLOW_REPLACE);
				a.Destroy();
				mons[i] = null;
				sunk++;
				continue;
			}
			if (lead == 1 && (level.maptime + i) % 4 == 0) LeadOne(a, p);
		}
	}

	override void WorldThingDied(WorldEvent e)
	{
		int i = Index(e.Thing);
		if (i >= 0 && !diedAt[i]) { diedAt[i] = level.maptime; died++; }
	}

	// --- the spawner -------------------------------------------------------------------------------------------------
	class<Actor> Kind()
	{
		if (mix == 0) return "DoomImp";
		int all = 0;
		for (int k = 0; k < KINDS.Size(); k++) all += mix == 1 ? LIGHT[k] : FULL[k];
		int n = random[AjarFlood](0, all - 1);
		for (int k = 0; k < KINDS.Size(); k++)
		{
			n -= mix == 1 ? LIGHT[k] : FULL[k];
			if (n < 0) return (class<Actor>)(KINDS[k]);
		}
		return "DoomImp";
	}

	// Nothing solid or shootable whose box would overlap one of radius r and height ht standing at p
	static bool Free(Vector3 p, double r, double ht)
	{
		let it = BlockThingsIterator.CreateFromPos(p.x, p.y, p.z, ht, r + 64, false);
		while (it.Next())
		{
			Actor a = it.thing;
			if (!(a.bSolid || a.bShootable) || a.bNoBlockmap) continue;
			if (a.health <= 0 && !a.bSolid) continue;
			double d = r + a.radius;
			if (abs(a.pos.x - p.x) < d && abs(a.pos.y - p.y) < d && a.pos.z < p.z + ht && a.pos.z + a.height > p.z) return false;
		}
		return true;
	}

	bool SpawnOne(Actor p)
	{
		class<Actor> cls = Kind();
		let def = GetDefaultByType(cls);
		int n = SPOT_X.Size();
		int k0 = random[AjarFlood](0, n - 1);
		for (int i = 0; i < n; i++)
		{
			int k = (k0 + i) % n;
			Vector2 at = (SPOT_X[k], SPOT_Y[k]);
			Vector3 pos = (at, level.PointInSector(at).floorplane.ZAtPoint(at));
			if (!Free(pos, def.radius, def.height)) continue;
			Actor a = Actor.Spawn(cls, pos);
			if (!a) return false;
			// Doom's own spawn fire, and the boss spawner's sound (Doom II's A_SpawnFly)
			Actor fire = Actor.Spawn("SpawnFire", pos);
			if (fire) fire.A_StartSound("brain/spawn", CHAN_BODY);
			a.angle = 180;
			if (!still)
			{
				a.target = p;
				if (a.SeeState) a.SetState(a.SeeState);
			}
			mons.Push(a);
			diedAt.Push(0);
			hallAt.Push(0);
			cellAt.Push(0);
			spawned++;
			return true;
		}
		return false;
	}

	// --- leading (lead 1) --------------------------------------------------------------------------------------------
	bool Hung(int frame, int far)
	{
		let f = h.FindFrame(frame);
		return f && f.door && f.door.args[0] == far;
	}

	// The next open door on a's way to p, as the line a walks into: vault - GREEN - hall - RED - cell
	Line NextDoor(Actor a, Actor p)
	{
		int from = Region(a.pos.xy), to = Region(p.pos.xy);
		if (from == to || from == NOWHERE || to == NOWHERE) return null;
		bool g = Hung(GREEN_FRAME, GREEN_FAR), r = Hung(RED_FRAME, RED_FAR);
		if (from == VAULT) return g ? h.FindLine(GREEN_FAR) : null;
		if (from == CELL) return r ? h.FindLine(RED_FRAME) : null;
		if (to == CELL) return r ? h.FindLine(RED_FAR) : null;
		return g ? h.FindLine(GREEN_FRAME) : null;
	}

	// What AjarSense.Look() sets when it sees him through a door, set from where it is; Steer() and the rest do the walk
	void LeadOne(Actor a, Actor p)
	{
		let s = AjarSense(a.FindInventory("AjarSense"));
		if (!s || s.outOf || s.via || level.time < s.noDoorUntil || !p || p.health <= 0 || !s.Fits()) return;
		if (a.target && a.target != p && !(s.lure && a.target == s.lure)) return;      // busy with another monster
		if (a.CheckSight(p)) return;
		Line l = NextDoor(a, p);
		if (!l) return;
		if (!s.lure) s.lure = Actor.Spawn("AjarLure", a.pos);
		s.via = l;
		s.viaUntil = level.time + 1050;
		s.viaImg = (l.v1.p + l.v2.p) / 2;
		s.viaStraight = false;
		a.target = s.lure;
		if (a.SeeState && a.InStateSequence(a.CurState, a.SpawnState)) a.SetState(a.SeeState);
		leads++;
	}

	// --- RED off the cell's frame ------------------------------------------------------------------------------------
	void WatchRed()
	{
		let f = h.FindFrame(RED_FRAME);
		if (!f) return;
		if (!f.door && !redDown)
		{
			redDown = true;
			redDownAt = level.maptime;
			cleared = ClearOpening(h.FindLine(RED_FRAME), h.FindLine(RED_FAR));
		}
		else if (f.door && redDown) redDown = false;
	}

	// Does a's box cross l? Also how far its middle is along l and in front of it, and its reach across it. (loop.zs)
	static bool, double, double, double Across(Actor a, Line l)
	{
		Vector2 dir = l.delta.Unit(), n = (dir.y, -dir.x);
		Vector2 rel = a.pos.xy - l.v1.p;
		double along = rel dot dir, d = rel dot n, reach = a.radius * (abs(n.x) + abs(n.y));
		bool on = along > -a.radius && along < l.delta.Length() + a.radius && abs(d) < reach;
		return on, along, d, reach;
	}

	// Whatever stands in the opening (its box over the frame's line lf, or over the far side's la) is set clear of it on
	// the far side's side: what is over the frame's line goes through, as it would have on its next step, to where the
	// far side puts it, clear of that line. (loop.zs ClearOpening, its lines as arguments.) How many were set clear.
	static int ClearOpening(Line lf, Line la)
	{
		if (!lf || !la) return 0;
		int n = 0;
		Vector2 na = (la.delta.y, -la.delta.x).Unit();
		double turn = VectorAngle(-la.delta.x, -la.delta.y) - VectorAngle(lf.delta.x, lf.delta.y);
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> them;
		while (a = Actor(it.Next())) if (!a.player && (a.bSolid || a.bShootable) && !a.bNoBlockmap && a.health > 0) them.Push(a);
		for (int i = 0; i < them.Size(); i++)
		{
			a = them[i];
			bool on;
			double along, d, reach;
			[on, along, d, reach] = Across(a, lf);
			if (on)
			{
				double u = along / lf.delta.Length();
				Vector2 q = la.v2.p - la.delta * u + na * (reach + 1);
				a.SetOrigin((q, la.frontsector.floorplane.ZAtPoint(q)), false);
				a.angle += turn;
				a.vel.xy = Actor.RotateVector(a.vel.xy, turn);
				Settle(a, na);
				n++;
				continue;
			}
			[on, along, d, reach] = Across(a, la);
			if (on)
			{
				a.SetOrigin((a.pos.xy + na * (reach + 1 - d), a.pos.z), false);
				Settle(a, na);
				n++;
			}
		}
		return n;
	}

	// on away from the far side until it stands clear of whatever else is there (loop.zs)
	static void Settle(Actor a, Vector2 na)
	{
		for (int k = 0; k < 16 && !a.TestMobjLocation(); k++) a.SetOrigin((a.pos.xy + na * 8, a.pos.z), false);
		a.ClearInterpolation();
	}
}
