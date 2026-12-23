// The quarter lab (map QUARTER, tools/map_quarter.py; PLAN.md, "The quarter lab"): MAP28's part 1, "a quarter to".
// The tests: quartertest.zs.
//
// The stillness (AjarStillness, named in the map's MAPINFO). While the clocked door hangs in a machine's frame at the
// side copy SIDE (then.zs: T_SIDE, the 15th; the machine's other leaf AFTER), everything of Doom's at SIDE is held:
// monsters (alive, or dying), missiles, and anything shootable that is not Ajar's own (a barrel). Held, a thing does
// not think at all: it is moved to a thinker list the engine does not tick (Thinker.STAT_INFO), with whatever it owns
// (its inventory: AjarSense among it) and, for a missile, the AjarShotWatch that watches it (ajar.zs). So its tics,
// state, velocity, angle, movement and homing are kept exactly, and given back by moving it home (STAT_DEFAULT) the
// moment the clocked door is no longer in the machine. Meanwhile it is not shootable (no shot, no splash reaches it:
// it takes no harm) and, by default, not solid (the player walks through it, and a missile through it); `solid` keeps
// it solid instead (point 4's other way). A held monster's target is kept aside (null while held: Ajar's monster
// sense then leaves it alone) and given back. Everything else runs: the player, his shots (by default; `shotsHeld`
// holds a shot of his once it is SHOT_REACH from where it was fired), Ajar's things, AFTER, the 13th, sector movers.
// A thing that comes to SIDE while the machine holds (a missile through the leaf from AFTER) is held the next tic.
// The clocked door hung in the machine again: SIDE is held again, as it stands then (the simplest rule).
// The engine's own time freeze (Level.setFrozen, PowerTimeFreezer, +NOTIMEFREEZE) is not used: it is the whole
// level's (quartertest.zs MODE 3 measures it; PLAN.md says what it does).
//
// The check frame's words (the quarter lab's rig until 2026-12-23): the clocked door hung in it (then.zs, RigFrame) says that it opens
// 36 hours back (RIG_HUNG), in place of the clocked door's usual line.

class AjarStillness : EventHandler
{
	const HELD_STAT = Thinker.STAT_INFO;   // a list the engine does not tick (doombase.zs: "Thinkers that don't actually think")
	const SHOT_REACH = 96;                 // shotsHeld: a shot of the player's is held this far from where it was fired
	const RIG_HUNG = "The clocked door opens onto this very frame,\nthirty-six hours before (or after).";
	const RIG_DOWN = "You take down the clocked door.\nOn both days, the frame is empty.";
	const MACHINE_DOWN = "You take down the clocked door.\nThe 15th runs on.";

	AjarHandler h;
	AjarThen when;
	bool ready;
	Array<AjarFrame> machines;             // the machines' frames at SIDE
	int stillAt;                           // the time held (T_SIDE), -1: none
	// what is held, and what it had
	Array<Actor> held;
	Array<int> heldFlags;                  // 1 solid, 2 shootable, as they were
	Array<Actor> heldTarget;
	Array<Thinker> extra;                  // what goes with them: inventory, a shot's watch
	Array<int> extraStat;
	// the switches (the tests; for play by hand: netevent quarter_solid / quarter_shots)
	bool solid;
	bool shotsHeld;
	bool off;                              // no stillness at all (the engine freeze probe, quartertest.zs MODE 3)
	// shots fired, and where from (shotsHeld)
	Array<Actor> shots;
	Array<double> shotX, shotY, shotZ;
	// counts (the tests)
	int holds, releases, heldNow, stills, lets;
	int stillSince;                        // the tic the stillness last began; -1: not held
	// the rig's words
	Array<AjarFrame> rigs;
	Array<AjarDoor> rigWas;
	// the hum of the check frame at work: low, from the frame itself, while a door hangs in it (the 15th's side alone; the
	// machine hall's own sound, higher and quieter). Asked for on every tic (CHANF_LOOPING: not started again while it
	// plays), so a load brings it back
	const HUM_VOLUME = 0.35;
	const HUM_PITCH = 1.6;
	int hums;                              // begun so many times (the tests)
	void FrameHum(AjarFrame f, bool on, bool was)
	{
		if (on) f.A_StartSound("ajar/hum", CHAN_BODY, CHANF_LOOPING, HUM_VOLUME, ATTN_NORM, HUM_PITCH);
		else if (was) f.A_StopSound(CHAN_BODY);
		if (on && !was) hums++;
	}

	static AjarStillness Get() { return AjarStillness(EventHandler.Find("AjarStillness")); }

	void Setup()
	{
		ready = true;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		when = AjarThen.Find();
		stillAt = -1;
		stillSince = -1;
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next()))
		{
			if (!when || !h) break;
			if (h.MachineFrame(f) && when.TimeOf(f.pos.xy) == AjarThen.T_SIDE) machines.Push(f);
			if (h.RigFrame(f)) { rigs.Push(f); rigWas.Push(f.door); }
		}
	}

	// the time the machine holds now: SIDE while the clocked door hangs in a machine's frame there, else -1
	int StillTime()
	{
		for (int i = 0; i < machines.Size(); i++)
		{
			let f = machines[i];
			if (f && f.door && f.door.IsClocked() && !f.door.IsShadow()) return AjarThen.T_SIDE;
		}
		return -1;
	}

	bool IsHeld(Actor a) { for (int i = 0; i < held.Size(); i++) if (held[i] == a) return true; return false; }

	// a shot of a player's
	static bool Players(Actor a) { return a.bMissile && a.target && a.target.player; }

	// what the stillness takes at time t
	bool Takes(Actor a, int t)
	{
		if (!a || a.player || a.bNoBlockmap && !a.bMissile) return false;
		if (a is "Inventory" && Inventory(a).Owner) return false;          // (with its owner)
		if (when.TimeOf(a.pos.xy) != t) return false;
		if (a.bMissile)
		{
			if (!Players(a)) return true;
			if (!shotsHeld) return false;
			for (int i = 0; i < shots.Size(); i++) if (shots[i] == a) return (a.pos - (shotX[i], shotY[i], shotZ[i])).Length() >= SHOT_REACH;
			return false;
		}
		if (a.bIsMonster) return a.health > 0 || a.tics != -1;            // alive, or still falling
		string n = a.GetClassName();
		return a.bShootable && !(n.Left(4) ~== "Ajar");                    // a barrel; not Ajar's own targets
	}

	// is t in the list `stat`?
	static bool InStat(Thinker t, int stat)
	{
		let it = ThinkerIterator.Create("Thinker", stat);
		Thinker o;
		while (o = it.Next()) if (o == t) return true;
		return false;
	}

	void HoldExtra(Thinker t, int stat)
	{
		if (!t || !InStat(t, stat)) return;
		t.ChangeStatNum(HELD_STAT);
		extra.Push(t);
		extraStat.Push(stat);
	}

	void Hold(Actor a)
	{
		if (!InStat(a, Thinker.STAT_DEFAULT)) return;      // (only what thinks in the default list)
		held.Push(a);
		heldFlags.Push((a.bSolid ? 1 : 0) | (a.bShootable ? 2 : 0));
		heldTarget.Push(a.bIsMonster ? a.target : null);
		if (a.bIsMonster) a.target = null;
		a.bShootable = false;
		if (!solid) a.bSolid = false;
		a.ChangeStatNum(HELD_STAT);
		a.ClearInterpolation();            // (one held before it ever ticked has no last position: drawn where it stands)
		for (Inventory i = a.Inv; i; i = i.Inv) HoldExtra(i, Thinker.STAT_INVENTORY);
		if (a.bMissile)
		{
			let wi = ThinkerIterator.Create("AjarShotWatch");
			AjarShotWatch w;
			while (w = AjarShotWatch(wi.Next())) if (w.shot == a) HoldExtra(w, Thinker.STAT_DEFAULT);
		}
		holds++;
	}

	void ReleaseAll()
	{
		for (int i = 0; i < held.Size(); i++)
		{
			let a = held[i];
			if (!a) continue;
			a.ChangeStatNum(Thinker.STAT_DEFAULT);
			a.bSolid = (heldFlags[i] & 1) != 0;
			a.bShootable = (heldFlags[i] & 2) != 0;
			if (a.bIsMonster) a.target = heldTarget[i];
			releases++;
		}
		for (int i = 0; i < extra.Size(); i++) if (extra[i]) extra[i].ChangeStatNum(extraStat[i]);
		held.Clear(); heldFlags.Clear(); heldTarget.Clear(); extra.Clear(); extraStat.Clear();
	}

	// the solid switch, at once for what is held
	void SetSolid(bool on)
	{
		solid = on;
		for (int i = 0; i < held.Size(); i++) if (held[i]) held[i].bSolid = on && (heldFlags[i] & 1);
	}

	override void WorldThingSpawned(WorldEvent e)
	{
		let a = e.thing;
		if (!a || !a.bMissile) return;
		for (int i = shots.Size() - 1; i >= 0; i--) if (!shots[i] || !shots[i].bMissile) { shots.Delete(i); shotX.Delete(i); shotY.Delete(i); shotZ.Delete(i); }
		shots.Push(a);
		shotX.Push(a.pos.x); shotY.Push(a.pos.y); shotZ.Push(a.pos.z);
	}

	override void NetworkProcess(ConsoleEvent e)
	{
		if (e.Name ~== "quarter_solid") SetSolid(!solid);
		else if (e.Name ~== "quarter_shots") shotsHeld = !shotsHeld;
		else return;
		Console.Printf("The stillness: held things %s, your shots %s.", solid ? "solid" : "passable", shotsHeld ? "held" : "fly");
	}

	override void WorldTick()
	{
		if (!ready) Setup();
		if (!h || !when) return;
		RigWords();
		Update();
	}

	// hold, or let go, by what hangs now (each tic; the tests call it at once after hanging or taking down)
	void Update()
	{
		int t = off ? -1 : StillTime();
		if (t < 0)
		{
			if (stillAt >= 0)
			{
				ReleaseAll();
				lets++;
				stillSince = -1;
				if (!off) h.Say(MACHINE_DOWN);     // (in place of the clocked door's "Now and then, the frame is empty.")
			}
			stillAt = -1;
			heldNow = 0;
			return;
		}
		if (stillAt < 0) { stills++; stillSince = level.maptime; }
		stillAt = t;
		Array<Actor> take;
		let it = ThinkerIterator.Create("Actor", Thinker.STAT_DEFAULT);
		Actor a;
		while (a = Actor(it.Next())) if (Takes(a, t)) take.Push(a);
		for (int i = 0; i < take.Size(); i++) Hold(take[i]);
		heldNow = 0;
		for (int i = 0; i < held.Size(); i++) if (held[i]) heldNow++;
	}

	// the clocked door just hung in a rig's frame: its own words
	void RigWords()
	{
		for (int i = 0; i < rigs.Size(); i++)
		{
			let f = rigs[i];
			AjarDoor d = f ? f.door : null;
			if (d != rigWas[i] && d && d.IsClocked() && !d.IsShadow()) h.Say(RIG_HUNG);
			if (!d && rigWas[i] && rigWas[i].IsClocked() && h.carried == rigWas[i]) h.Say(RIG_DOWN);
			if (f) FrameHum(f, d != null, rigWas[i] != null);
			rigWas[i] = d;
		}
	}
}

// The quarter lab's minute (map QUARTER, named in its MAPINFO): at the level's start the cast THEN on the 15th (SIDE)
// is set going as it was at 11:45, each with the player as its target, and the stillness takes it at the first tic:
// the imp's ball on its way to BLUE's frame (west wall), the mancubus's row on its way to RED's (east wall), the
// revenant's homing missile and a rocket on their way to the machine's mouth, the lost soul charging it, the demon in
// mid-stride south with its back to RED's far side, the cacodemon in the air with its back to BLUE's, a barrel.
class QuarterScene : EventHandler
{
	const SY = 8192;            // SIDE's y, from NOW's (twice the shift)
	// the cast's tids (map_quarter.CAST)
	const IMP = 501;
	const DEMON = 502;
	const SOUL = 503;
	const CACO = 504;
	const FATSO = 505;
	const REV = 506;
	const BARREL = 507;
	bool staged;
	Array<Actor> missiles;      // what was fired, in this order: the imp's ball, three of the mancubus's, the revenant's, the rocket
	// the cast as the map placed it (Restage puts it back)
	Array<int> castTid;
	Array<String> castKind;
	Array<double> castX, castY, castZ, castAngle;

	static QuarterScene Get() { return QuarterScene(EventHandler.Find("QuarterScene")); }

	static Actor Tid(int tid) { let it = level.CreateActorIterator(tid); return it.Next(); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || staged) return;
		for (int tid = IMP; tid <= BARREL; tid++)
		{
			let a = Tid(tid);
			if (!a) continue;
			castTid.Push(tid); castKind.Push(a.GetClassName());
			castX.Push(a.pos.x); castY.Push(a.pos.y); castZ.Push(a.pos.z); castAngle.Push(a.angle);
		}
		Stage(players[consoleplayer].mo);
	}

	// the minute set up again, from the map's places (the tests): whatever is left of the cast and its shots goes
	void Restage(Actor player)
	{
		for (int i = 0; i < missiles.Size(); i++) if (missiles[i]) missiles[i].Destroy();
		for (int i = 0; i < castTid.Size(); i++)
		{
			let o = Tid(castTid[i]);
			if (o) o.Destroy();
			let a = Actor.Spawn(castKind[i], (castX[i], castY[i], castZ[i]), NO_REPLACE);
			if (!a) continue;
			a.angle = castAngle[i];
			a.ChangeTid(castTid[i]);
		}
		Stage(player);
	}

	static Actor Fire(class<Actor> kind, Actor by, double x, double y, double z, Vector2 to, Actor homes = null)
	{
		Vector3 at = (x, y + SY, z);
		let s = Actor.Spawn(kind, at, ALLOW_REPLACE);
		if (!s) return null;
		Vector2 d = (to.x - x, to.y - y);
		s.angle = VectorAngle(d.x, d.y);
		s.Vel3DFromAngle(s.Speed, s.angle, 0);
		s.target = by;
		s.tracer = homes;
		return s;
	}

	// a monster as if walking: its See state's frame k, its last steps' way (movedir) and how many to go
	static void Walking(Actor a, Actor victim, int k = 1, int dir = -1, int count = 8)
	{
		if (!a) return;
		a.target = victim;
		State s = a.SeeState;
		for (int i = 0; i < k && s && s.NextState; i++) s = s.NextState;
		a.SetState(s);
		if (dir >= 0) { a.movedir = dir; a.movecount = count; }
		a.bAmbush = false;
	}

	void Stage(Actor player)
	{
		staged = true;
		Vector2 mouth = (0, 40);                 // the machine's mouth, where he comes in
		let imp = Tid(IMP), demon = Tid(DEMON), soul = Tid(SOUL), caco = Tid(CACO), fatso = Tid(FATSO), rev = Tid(REV);
		Walking(imp, player, 1);
		Walking(demon, player, 3, 6, 12);        // south, mid-stride
		Walking(caco, player, 0);
		Walking(fatso, player, 2);
		Walking(rev, player, 1);
		if (soul)                                // in mid-charge at the mouth: A_SkullAttack's flight, its CD loop
		{
			soul.target = player;
			Vector2 d = (mouth.x - soul.pos.x, mouth.y - (soul.pos.y - SY));
			soul.angle = VectorAngle(d.x, d.y);
			soul.bSkullFly = true;
			soul.Vel3DFromAngle(20, soul.angle, 0);
			State s = soul.MissileState;
			if (s && s.NextState && s.NextState.NextState) soul.SetState(s.NextState.NextState);
			soul.bAmbush = false;
		}
		missiles.Clear();
		missiles.Push(Fire("DoomImpBall", imp, -340, 352, 40, (-400, 352)));
		for (int k = 0; k < 3; k++) missiles.Push(Fire("FatShot", fatso, 300 - 80 * k, 640, 28, (400, 640)));
		missiles.Push(Fire("RevenantTracer", rev, -220, 240, 40, mouth, player));
		missiles.Push(Fire("Rocket", null, 288, 200, 32, mouth));
		// held at once, before anything of it has moved a step (the clocked door hangs in the machine from the start)
		let still = AjarStillness.Get();
		if (still)
		{
			if (!still.ready) still.Setup();
			still.Update();
		}
	}
}
