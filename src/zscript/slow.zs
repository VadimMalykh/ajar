// The slow hall (map SLOW, tools/map_slow.py; PLAN.md, "The slow hall lab"). The tests: slowtest.zs.
//
// The zone (AjarSlow, a map thing: args[0] a sector tag, args[1] a factor, 4 if none; AjarSlowZone, the handler named
// in the map's MAPINFO). A thing of Doom's whose middle is in a sector with that tag runs one tic in `factor`: a monster
// (alive, or still falling), a missile, and what flies off them (puffs, smoke, a missile's burst: anything that does
// not block and goes away by itself). It is otherwise what it was: solid, shootable, harmful, its state, speed,
// homing and target its own. The player runs as ever, and so does everything of Ajar's (the doors, the frames).
//
// The means is the stillness's (quarter.zs, AjarStillness), by the tic: between its tics a slowed thing is parked,
// with its inventory (AjarSense) and a missile's AjarShotWatch, in a thinker list the engine does not tick
// (Thinker.STAT_INFO), and on its tic it is put back to think once. Nothing of it is changed: it stays in the blockmap
// and its sector, solid and shootable, and is hurt, pushed and killed as ever between its tics (what that starts runs
// on at its own pace). So a slowed missile moves a whole step on its tic and none between: it hits what stands in
// its way when it moves, and what crosses its path between its tics is not hit (as a fast missile passes a thin
// thing). Nothing is shared with quarter.zs: QUARTER and MAP28 are as they were.
//
// Its tics (Due): one in each run of `factor` tics of the level's clock, the first of the run or the second. Doom's
// homing (A_Tracer) turns only on tics where level.maptime is a multiple of 4 (so a revenant's missile homes or not by
// the tic it was fired on): a slowed thing's own tics are numbered on from the clock it had at full speed (the tic it
// came in, or was spawned), and the one in four that would have fallen on such a tic falls on one; the rest on the tic
// after it. So a homing missile turns on the same own tics as at full speed, and its path is the one it would have
// flown, at a quarter of the pace (slowtest.zs MODE 2 flies them with the zone and without and compares them step by
// step). Its tics are three to five apart, four on average. A missile fired by a slowed monster on its
// tic is numbered on from that monster's own tics, as it would have been at full speed (so whether a revenant's
// missile homes at all is decided as at full speed).
//
// The order in a tic: WorldTick (before the actors) books what ran in the last tic (its own tic number, its step, its
// next tic) and parks it again, or lets it go for good if it has left the zone; then puts back what is due. The pass
// (AjarSlowPass, a thinker in a list ticked after STAT_DEFAULT's and the sector movers') takes what has come into the
// zone (or stood there from the start), lets go what has left it between its tics, and eases the pictures. A thing
// spawned in the zone is taken by WorldThingSpawned, which the engine calls just before its first tic (in its pass of
// fresh thinkers, after this one): that first tic it thinks as at full speed (a missile makes its first step on the
// tic it is fired, as ever), and from the next it is slow. It must: a thing parked before its first tic never gets
// its PostBeginPlay nor any handler's WorldThingSpawned (Ajar's gives a monster its AjarSense and a missile its
// AjarShotWatch); slowtest.zs MODE 3 saw it.
//
// Its picture (Draw): a thing that moves a whole step one tic in four would jump; its drawn place is eased instead
// (Actor.Prev, the place the renderer draws from, and Actor.WorldOffset, an offset in the world it adds) from where
// its last step began to where it ended, over the tics until its next one. So it is drawn up to one step behind
// where it is (a rocket 20, a mancubus's shot 20, a revenant's missile 10); a jump longer than 128 (a portal) is not
// eased. `netevent slow_rough` draws it where it is (it jumps); `netevent slow_off` switches the zone off.
//
// Its sounds: after each of its tics the pitch of what it plays is lowered (SOUND_PITCH) where the engine still plays
// it; the tests run without sound, so this is not tested.

class AjarSlow : Actor
{
	Default
	{
		+NOBLOCKMAP
		+NOSECTOR
		+NOGRAVITY
		+NOINTERACTION
		+DONTSPLASH
		RenderStyle "None";
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

// the pass after the actors: a list after STAT_DEFAULT's (and the sector movers') is ticked after them
class AjarSlowPass : Thinker
{
	AjarSlowZone zone;
	override void Tick()
	{
		if (!zone) return;
		double t = MSTimeF();
		zone.After();
		zone.spentMs += MSTimeF() - t;
	}
}

class AjarSlowZone : EventHandler
{
	const HELD_STAT = Thinker.STAT_INFO;        // a list the engine does not tick (quarter.zs's)
	const PASS_STAT = Thinker.STAT_DEFAULT + 20;
	const EASE_MAX = 128;                       // a step longer than this is not eased (a portal)
	const SOUND_PITCH = 0.6;

	bool ready;
	Array<int> secFactor;                       // by sector index: 0 not slow, else its factor
	AjarSlowPass pass;
	bool off;                                   // netevent slow_off; the tests' A/B
	bool rough;                                 // netevent slow_rough: pictures not eased
	// what is slowed
	Array<Actor> who;
	Array<int> own;                             // its own tics done, numbered on the clock it had at full speed
	Array<int> last, dueAt;                     // the tic of its last own tic (or when it was taken), of its next
	Array<int> running;                         // put back for this tic (booked at the next)
	Array<int> born;                            // taken at its first tic: that step is not eased
	Array<double> fromX, fromY, fromZ, toX, toY, toZ;    // its last step
	// counts (the tests)
	int takes, lets, runs, passes;
	double spentMs;                             // in After, all told

	static AjarSlowZone Get() { return AjarSlowZone(EventHandler.Find("AjarSlowZone")); }

	void Setup()
	{
		ready = true;
		secFactor.Clear();
		for (int i = 0; i < level.Sectors.Size(); i++) secFactor.Push(0);
		let it = ThinkerIterator.Create("AjarSlow");
		AjarSlow s;
		while (s = AjarSlow(it.Next()))
		{
			int f = s.args[1] > 1 ? s.args[1] : 4;
			let si = level.CreateSectorTagIterator(s.args[0]);
			int k;
			while ((k = si.Next()) >= 0) secFactor[k] = f;
		}
		if (!pass)
		{
			pass = new("AjarSlowPass");
			pass.zone = self;
			pass.ChangeStatNum(PASS_STAT);
		}
	}

	// the factor at a place: 0 out of the zone
	int FactorAt(Vector2 p)
	{
		if (off) return 0;
		int i = level.PointInSector(p).Index();
		return i < secFactor.Size() ? secFactor[i] : 0;
	}
	int FactorOf(Actor a) { return a ? FactorAt(a.pos.xy) : 0; }

	// what the zone slows
	static bool Kind(Actor a)
	{
		if (!a || a.player) return false;
		if (a is "Inventory" && Inventory(a).Owner) return false;
		// a monster or a missile, whatever its class (Ajar's own kinds of Doom's too: the end room's Revenant and
		// Cyberdemon, its Revenant's missile), a monster alive or still falling
		if (a.bIsMonster) return a.health > 0 || a.tics != -1;
		if (a.bMissile) return true;
		string n = a.GetClassName();
		if (n.Left(4) ~== "Ajar") return false;                 // Ajar's own things run
		return a.bNoBlockmap && !a.bSolid && !a.bShootable && a.tics != -1;     // puffs, smoke, a burst
	}

	int Find(Actor a) { for (int i = 0; i < who.Size(); i++) if (who[i] == a) return i; return -1; }
	bool IsSlowed(Actor a) { return Find(a) >= 0; }
	// held now (between its tics)
	bool IsParked(Actor a) { int i = Find(a); return i >= 0 && !running[i]; }

	// its next tic after the tic `after`, own tic number `n` coming: the first of the next run of f tics, or the second
	static int Due(int after, int n, int f)
	{
		int w = after / f + 1;
		return w * f + (n % 4 == 0 ? 0 : 1);
	}

	// to the list the engine does not tick, and back, with what goes with it
	void Park(Actor a)
	{
		a.ChangeStatNum(HELD_STAT);
		for (Inventory v = a.Inv; v; v = v.Inv) v.ChangeStatNum(HELD_STAT);
		if (a.bMissile) MoveWatch(a, Thinker.STAT_DEFAULT, HELD_STAT);
	}
	void Unpark(Actor a)
	{
		a.ChangeStatNum(Thinker.STAT_DEFAULT);
		for (Inventory v = a.Inv; v; v = v.Inv) v.ChangeStatNum(Thinker.STAT_INVENTORY);
		MoveWatch(a, HELD_STAT, Thinker.STAT_DEFAULT);
	}
	static void MoveWatch(Actor a, int from, int to)
	{
		Array<Thinker> found;
		let wi = ThinkerIterator.Create("AjarShotWatch", from);
		AjarShotWatch w;
		while (w = AjarShotWatch(wi.Next())) if (w.shot == a) found.Push(w);
		for (int i = 0; i < found.Size(); i++) found[i].ChangeStatNum(to);
	}

	// taken at the tic `now`: `ownDone` its own tics done (the tic it last thought at full speed); `first`: at its first
	// tic, which it thinks now (it is not parked: booked at the next tic)
	void Take(Actor a, int ownDone, int now, bool first = false)
	{
		who.Push(a);
		own.Push(ownDone);
		last.Push(now);
		dueAt.Push(Due(now, ownDone + 1, FactorOf(a)));
		running.Push(first ? 1 : 0);
		born.Push(first ? 1 : 0);
		fromX.Push(a.pos.x); fromY.Push(a.pos.y); fromZ.Push(a.pos.z);
		toX.Push(a.pos.x); toY.Push(a.pos.y); toZ.Push(a.pos.z);
		if (!first)
		{
			Park(a);
			a.ClearInterpolation();
		}
		takes++;
	}

	void Drop(int i)
	{
		who.Delete(i); own.Delete(i); last.Delete(i); dueAt.Delete(i); running.Delete(i); born.Delete(i);
		fromX.Delete(i); fromY.Delete(i); fromZ.Delete(i); toX.Delete(i); toY.Delete(i); toZ.Delete(i);
	}

	// let go for good (out of the zone, done, or the zone off): it runs on as it is, drawn on from `drawnFrom`
	void LetGo(int i, Vector3 drawnFrom)
	{
		let a = who[i];
		if (a)
		{
			if (!running[i]) Unpark(a);
			a.ClearInterpolation();
			a.Prev = drawnFrom;
			a.WorldOffset = (0, 0, 0);
			lets++;
		}
		Drop(i);
	}

	void LetAllGo()
	{
		for (int i = who.Size() - 1; i >= 0; i--) LetGo(i, who[i] ? who[i].pos : (0, 0, 0));
	}

	void SetOff(bool isOff)
	{
		if (isOff && !off) LetAllGo();
		off = isOff;
	}

	override void WorldLoaded(WorldEvent e)
	{
		if (!e.IsSaveGame && !ready) Setup();
	}

	// a thing is spawned: this is called just before its first tic (the engine's PostBeginPlay), in the pass of fresh
	// thinkers after the actors' and this handler's pass. Spawned in the zone, it thinks this first tic as at full speed
	// (its PostBeginPlay, and every handler's WorldThingSpawned, Ajar's own among them, need it: a thing parked before it
	// never gets them) and is slow from the next.
	override void WorldThingSpawned(WorldEvent e)
	{
		let a = e.thing;
		if (!ready || !a || !Kind(a) || FactorOf(a) <= 0 || Find(a) >= 0) return;
		// its own tics numbered on from the clock of the slowed thing that fired it on its tic; else from the level's
		int j = a.target ? Find(a.target) : -1;
		Take(a, j >= 0 && running[j] ? own[j] : level.maptime - 1, level.maptime, true);
	}

	override void NetworkProcess(ConsoleEvent e)
	{
		if (e.Name ~== "slow_off") SetOff(!off);
		else if (e.Name ~== "slow_rough") rough = !rough;
		else return;
		Console.Printf("The slow hall: the zone %s, pictures %s.", off ? "off" : "on", rough ? "where they are (jumping)" : "eased");
	}

	// before the actors: book what ran in the last tic, and put back what is due now
	override void WorldTick()
	{
		if (!ready) Setup();
		int now = level.maptime;
		for (int i = who.Size() - 1; i >= 0; i--)
		{
			let a = who[i];
			if (!a) { Drop(i); continue; }
			if (!running[i]) continue;
			int ranAt = now - 1;
			own[i]++;
			Vector3 was = born[i] ? a.pos : (toX[i], toY[i], toZ[i]);     // (its first step was drawn as the engine draws it)
			born[i] = 0;
			fromX[i] = was.x; fromY[i] = was.y; fromZ[i] = was.z;
			toX[i] = a.pos.x; toY[i] = a.pos.y; toZ[i] = a.pos.z;
			last[i] = ranAt;
			int f = FactorOf(a);
			if (f <= 0 || !Kind(a)) { LetGo(i, a.pos); continue; }     // (left on its tic, or done)
			dueAt[i] = Due(ranAt, own[i] + 1, f);
			for (int c = 0; c <= 7; c++) a.A_SoundPitch(c, SOUND_PITCH);
			Park(a);
			running[i] = 0;
		}
		for (int i = 0; i < who.Size(); i++)
		{
			let a = who[i];
			if (!a || running[i] || dueAt[i] > now) continue;
			Unpark(a);
			running[i] = 1;
			runs++;
		}
	}

	// after the actors
	void After()
	{
		passes++;
		int now = level.maptime;
		for (int i = who.Size() - 1; i >= 0; i--)
		{
			let a = who[i];
			if (!a) { Drop(i); continue; }
			if (running[i]) { DrawStep(i, now); continue; }
			if (FactorOf(a) <= 0 || !Kind(a)) { LetGo(i, a.pos); continue; }     // (moved out, or the zone off)
			Draw(i, now);
		}
		// what has come into the zone, or stood there from the start (not what was spawned this tic: WorldThingSpawned)
		Array<Actor> take;
		let it = ThinkerIterator.Create("Actor", Thinker.STAT_DEFAULT);
		Actor a;
		while (a = Actor(it.Next())) if (a.GetAge() > 0 && Kind(a) && FactorOf(a) > 0 && Find(a) < 0) take.Push(a);
		for (int k = 0; k < take.Size(); k++) Take(take[k], now, now);
	}

	// its picture eased from where its last step began to where it ended, over the tics until its next step
	void Draw(int i, int now)
	{
		Ease(who[i], (fromX[i], fromY[i], fromZ[i]), (toX[i], toY[i], toZ[i]), dueAt[i] - last[i], now - last[i]);
	}
	// on its own tic: the step it has just made, eased over the tics to its next (one that thinks in the pass of fresh
	// thinkers, after this, has not moved yet: drawn as the engine draws it)
	void DrawStep(int i, int now)
	{
		let a = who[i];
		Vector3 was = (toX[i], toY[i], toZ[i]);
		int f = FactorOf(a);
		if (f <= 0 || (a.pos - was).Length() < 0.001)
		{
			a.ClearInterpolation();
			a.Prev = was;                   // (drawn on from where the last frames left it)
			a.WorldOffset = (0, 0, 0);
			return;
		}
		Ease(a, was, a.pos, Due(now, own[i] + 2, f) - now, 0);
	}
	void Ease(Actor a, Vector3 from, Vector3 to, int span, int k)
	{
		Vector3 d = to - from;
		a.ClearInterpolation();
		if (rough || span <= 0 || k >= span || d.Length() > EASE_MAX || (a.pos - to).Length() > 0.001)
		{
			a.WorldOffset = (0, 0, 0);
			return;
		}
		a.Prev = to - d / span;
		a.WorldOffset = d * ((k + 1.) / span - 1);
	}

	// where it is drawn at the start of this tic's frames (the tests)
	Vector3 DrawnAt(Actor a, double frac = 0) { return a.Prev + (a.pos - a.Prev) * frac + a.WorldOffset; }
}

// The lab's own (map SLOW only): the player has the fist and nothing else.
class SlowLab : EventHandler
{
	bool armed;

	override void WorldTick()
	{
		if (armed) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		armed = true;
		Array<class<Inventory> > gone;
		for (Inventory i = mo.Inv; i; i = i.Inv) if ((i is "Weapon" && !(i is "Fist")) || i is "Ammo") gone.Push(i.GetClass());
		for (int i = 0; i < gone.Size(); i++) mo.TakeInventory(gone[i], 999);
		if (!mo.FindInventory("Fist")) mo.GiveInventory("Fist", 1);
		mo.A_SelectWeapon("Fist");
	}
}
