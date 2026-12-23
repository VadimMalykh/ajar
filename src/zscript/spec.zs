// The specimen lab (PLAN.md, "MAP34: Vadim's choice of 2026-12-08", "The specimen lab (map SPEC): what it has to
// show", and as built: "The specimen lab (built 2026-12-08)"; the map SPEC, tools/map_spec.py; the tests
// spectest.zs, MAP=SPEC MODE=n tools/smoke.sh). A room of goes in two times (a paradox room: pdox.zs) with a
// creature in it. Every rule here is switched on by the lab's own things only (editor numbers 20420..20424): no
// other map has them, and nothing in plate.zs, pdox.zs, time.zs or shut.zs is changed.
//
// Map contract:
//  * AjarSpecimen (20420): the creature, Doom's cyberdemon (deaf: it wakes by sight), whose rockets
//    (AjarSpecRocket) pass through earlier selves. Its tid is the cell's args[2].
//  * AjarSpecCell (20421), in the cell: args[0] the cause's tid (the valve's), args[1] the line id of the cell's
//    mouths (blocking monsters always, the player while the creature lives), args[2] the creature's tid, args[3]
//    the room of goes' fight number. It is the creature's keeper: its record, its play, starving and feeding.
//  * AjarBlast (20422): a blast shutter, a shutter (shut.zs, AjarShutter, ajartime.shutter: the same args) with
//    user_cause the cause's tid.
//  * AjarSpecValve (20423): the feed valve, a long cause of the room (an AjarPdoxCause: put back and done again
//    each go) of two settings, 0 fed and 1 starved; its lever a line with Thing_Activate on its tid (THEN).
//  * AjarSpecSphere (20424): a megasphere that lies there again at the start of every go (not counted).
//
// The rules (PLAN.md, the five):
//  1 THE CREATURE IN A ROOM OF GOES. Each go it is written down, tic by tic (AjarSpecTake: where, its turning,
//    its picture; and every rocket it fires, where and how fast). In the next go it is played with that record:
//    it stands, turns and looks as it did, and its rockets fly again for real at their tics (only while it is
//    there now). While played it has no eyes, nothing hurts it and nothing wakes it. When that record ends it
//    wakes and is after the player if it sees them (from anywhere, not only ahead: CheckSight), else it is
//    asleep and looks. Whenever it is a live monster (not played) it looks all round (LOOKALLAROUND: it stands in a
//    cell with a hall on each side, so a player behind it in F is seen as one before it in H) and it is deaf
//    (AMBUSH: no sound wakes it). In a first go (and after the plate that forgets) it is simply a monster. Only the last
//    go's record is played: it holds what the creature did with every earlier self about.
//    It fires only at one who is at its own time: a target gone through the clocked doorway ends its volley.
//  2 THE CAUSE, FED (0) OR STARVED (1). Starved: the creature is not there NOW, kept aside (not killed:
//    LIMBO_X/Y, out of every zone), and its bones lie in the cell. Fed again: the bones are gone and it stands
//    at home in the cell, whole, asleep (if it is played: at home until the record has it there). A player in
//    the cell at that tic is put clear, to the side of the cell's middle they are on. The valve's lines are its
//    own (SpecValveLog).
//  3 THE CELL IS SHUT TO THE PLAYER WHILE THE CREATURE LIVES: its mouths' lines block the player while the
//    cause is at fed, not while it is at starved. Added (a choice, PLAN.md): an earlier self in the cell while
//    the cell is shut now ends the universe, as one under a shut shutter does (SpecCellWatch).
//  4 THE BLAST SHUTTER (AjarBlast): whole at the start of every go; a rocket of the creature's bursting on its
//    face opens it (fast, BLAST_TICS) for the rest of the go, and nothing else does; it is open only while the
//    cause stands at fed: at the throw to starved it is whole again at once (the player in it is put clear on its
//    worked side; an earlier self in it meets pdox.zs's watch), and at fed again it is open again if a rocket
//    opened it in this go.
//  5 pdox.zs's watch (PdoxWatch) ends the universe when an earlier self walks where a shutter is whole now.
//
// The blast plate made general (the end room lab, map END: end.zs; PLAN.md, "The end room lab"): an AjarBlast with
// user_kinds is blown by any shot of those kinds bursting on its face, whoever fired it (KIND_*: Doom's rockets, a
// revenant's missiles, anything else that flies), seen by AjarBlastWatch; with user_time it sets itself again (shut
// at once, as at a throw to starved) that many tics after its last blast, a blast while it is blown starting its time
// again; AjarBlastLamp shows it: red while it holds, green while it is blown, amber in its last WARN tics. With
// user_kinds 0 and user_time 0 (the specimen's W1 and W2) it is as above, rule 4, unchanged.

class AjarSpecimen : Cyberdemon
{
	// Speed 0: it stands where it is put. Penned in a cell that leaves it 8 a side, every step of its 16 failed, and
	// a monster that cannot step never fires (A_Chase: its movecount runs below 0 and stays non-zero).
	// LOOKALLAROUND: it sees F behind it as H before it; AMBUSH: deaf. (Played, it runs no states: no eyes at all.)
	Default { +AMBUSH +LOOKALLAROUND Speed 0; }
	States
	{
	Missile:
		CYBR E 6 A_SpecFace();
		CYBR F 12 A_SpecAttack;
		CYBR E 12 A_SpecFace();
		CYBR F 12 A_SpecAttack;
		CYBR E 12 A_SpecFace();
		CYBR F 12 A_SpecAttack;
		Goto See;
	}

	// Its target is at its own time. THEN is far to the north of NOW on the same map (8192 in MAP34): a shot aimed at
	// one who has gone through the clocked doorway in the middle of a volley flew north, through F, into W2, and W2 was
	// opened without its bait, in this go and (played again) in every later one (PLAN.md, "MAP34: the leftovers").
	bool AtItsTime()
	{
		let tn = AjarThenHandler.Get();
		return target && (!tn || !tn.when || tn.when.InThen(target.pos.xy) == tn.when.InThen(pos.xy));
	}

	// It turns to its target; one gone to the other time ends the volley.
	state A_SpecFace()
	{
		if (!AtItsTime()) return SeeState;
		A_FaceTarget();
		return null;
	}

	void A_SpecAttack()
	{
		if (!AtItsTime()) return;
		A_FaceTarget();
		Actor m = SpawnMissile(target, "AjarSpecRocket");
		let k = AjarSpecCell.Keeper();
		if (m && k) k.Fired(m);
	}
}

// The creature's rocket: it passes through earlier selves (they are not there for it); bursting on a blast
// shutter's face it opens it.
class AjarSpecRocket : Rocket
{
	const FACE = 24;            // its middle this near the face, and before the opening: on its face

	override bool CanCollideWith(Actor other, bool passive)
	{
		if (other is "AjarGhost") return false;
		return Super.CanCollideWith(other, passive);
	}

	States
	{
	Death:
		MISL B 8 Bright { A_SpecBurst(); A_Explode(); }
		MISL C 6 Bright;
		MISL D 4 Bright;
		Stop;
	}

	void A_SpecBurst()
	{
		if (!(target is "AjarSpecimen")) return;
		let it = ThinkerIterator.Create("AjarBlast");
		AjarBlast b;
		while (b = AjarBlast(it.Next()))
		{
			if (!b.user_kinds && b.OnFace(pos.xy, FACE)) b.Burst(self);     // (a plate with kinds of its own: AjarBlastWatch)
		}
	}
}

// The blast shutter (rule 4), and the blast plate made general (the header).
class AjarBlast : AjarShutter
{
	const BLAST_TICS = 4;       // tics to open
	const KIND_ROCKET = 1;      // user_kinds: a rocket (Doom's, the specimen's)
	const KIND_TRACER = 2;      // ... a revenant's missile
	const KIND_OTHER = 4;       // ... any other missile
	const REACH = 40;           // a shot of its kinds bursting this near its face (and the wall of its alcove) blows it
	const WARN = 105;           // its lamp turns amber this long before it sets itself again
	int user_cause;             // the cause's tid: open only while it stands at fed (0); none: always
	int user_kinds;             // which shots blow it (KIND_*), whoever fired them; 0: the specimen's rule (a rocket of
	                            // an AjarSpecimen's, AjarSpecRocket.A_SpecBurst)
	int user_time;              // tics it stays blown after its last blast, then it sets itself again; 0: for the go
	bool blown;                  // a rocket of the creature's opened it in this go
	int openedAt;               // (the tests) the tic it was opened (level.maptime), and how often
	int bursts, slams;          // (the tests) rockets that opened it; throws to starved that shut it at once
	int sets;                   // (the tests) times it has set itself again (user_time)
	int setAt;                  // the tic it last set itself again, + 1 (0: never): it was still blown at the end of the
	                            // tic before
	int burstKind;              // (the tests) the kind of the shot that blew it last
	AjarTake goTake;            // the go it was opened in (a new go: whole again)
	AjarThenCause cause;
	AjarBlastWatch watch;

	AjarTake NowTake()
	{
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		return th && th.goes && th.takes.Size() ? th.takes[th.takes.Size() - 1] : null;
	}
	bool Fed()
	{
		if (!user_cause) return true;
		if (!cause) { let tn = AjarThenHandler.Get(); if (tn) cause = tn.FindCause(user_cause); }
		return !cause || cause.setting == 0;
	}
	// a new go (or every go forgotten): it is whole again (ShuttersShut has shut it)
	void Know2()
	{
		AjarTake t = NowTake();
		if (t && t != goTake) { goTake = t; blown = false; }     // (the room left by the way on: as it was)
	}
	// its time is over: it sets itself again
	void Expire()
	{
		if (!blown || !user_time || level.maptime - openedAt < user_time) return;
		blown = false;
		sets++;
		setAt = level.maptime + 1;
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info blast %d sets itself again at t=%d", args[0], level.maptime);
	}
	override bool Wants() { Know2(); Expire(); return blown && Fed(); }
	// tics left blown (0: holds; user_time 0 and blown: -1, for the go)
	int Left()
	{
		if (!blown) return 0;
		return user_time ? max(0, openedAt + user_time - level.maptime) : -1;
	}

	static int KindOf(Actor shot)
	{
		if (shot is "Rocket") return KIND_ROCKET;
		if (shot is "RevenantTracer") return KIND_TRACER;
		return KIND_OTHER;
	}
	bool Blows(Actor shot) { return user_kinds && (user_kinds & KindOf(shot)) != 0; }

	// p within `reach` of its face on the side it is worked from, and before its opening
	bool OnFace(Vector2 p, double reach)
	{
		double along, across;
		[along, across] = Rel(p);
		return along > -HalfThick() - 4 && along <= HalfThick() + reach && abs(across) <= HalfWidth();
	}

	void Burst(Actor by)
	{
		Know2();
		Expire();
		if (blown && !user_time) return;
		bool again = blown;
		blown = true;
		openedAt = level.maptime;
		bursts++;
		burstKind = KindOf(by);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info blast %d %s by a %s at t=%d (%d,%d)", args[0], again ? "blown again" : "opened", by.GetClassName(), level.maptime, by.pos.x, by.pos.y);
	}

	// whole at once: the player in it put clear on its worked side, then its ceiling down
	void Slam()
	{
		Know();
		Clear();
		slams++;
		for (int i = 0; i < secs.Size(); i++)
		{
			Sector s = level.sectors[secs[i]];
			double now = s.CenterCeiling();
			if (now > bottom[i]) s.MoveCeiling(now - bottom[i], bottom[i], 0, -1, false);
		}
		A_StartSound("doors/dr2_clos", CHAN_BODY);
	}

	override void Tick()
	{
		Know();
		if (user_kinds && !watch) watch = AjarBlastWatch.Get();
		bool w = Wants();
		if (w != want)
		{
			want = w;
			if (w)
			{
				A_StartSound("weapons/rocklx", CHAN_BODY);
				A_StartSound("doors/dr2_open", CHAN_VOICE);
			}
			else Slam();
		}
		// a blown plate's last seconds: a beep each second (as a keyed shutter's)
		int left = Left();
		if (user_time && left > 0 && left <= WARN && left % 35 == 0) A_StartSound("switches/exitbutn", CHAN_VOICE);
		Super.Tick();               // (want is as wanted: no sound there; a step of High / TICS)
		if (want) Move(High() / BLAST_TICS);
	}
}

// What blows a plate with kinds of its own (AjarBlast.user_kinds): every missile is looked at after the actors have
// moved (and after the slow hall's pass); one that was flying last time and has burst since (Doom's ExplodeMissile
// takes its MISSILE flag) blows each plate of its kind whose face it burst on. A shot taken away unburst blows nothing.
class AjarBlastWatch : Thinker
{
	const STAT = Thinker.STAT_DEFAULT + 21;     // after the actors and slow.zs's pass (+20)
	Array<Actor> shots;
	Array<AjarBlast> plates;

	static AjarBlastWatch Get()
	{
		let it = ThinkerIterator.Create("AjarBlastWatch", STAT);
		let w = AjarBlastWatch(it.Next());
		if (w) return w;
		w = new("AjarBlastWatch");
		w.ChangeStatNum(STAT);
		return w;
	}

	override void Tick()
	{
		if (!plates.Size())
		{
			let pi = ThinkerIterator.Create("AjarBlast");
			AjarBlast b;
			while (b = AjarBlast(pi.Next())) if (b.user_kinds) plates.Push(b);
		}
		for (int i = 0; i < shots.Size(); i++)
		{
			let s = shots[i];
			if (!s || s.bMissile) continue;
			for (int k = 0; k < plates.Size(); k++)
			{
				let b = plates[k];
				if (b && b.Blows(s) && b.OnFace(s.pos.xy, AjarBlast.REACH) && (!b.bottom.Size() || s.pos.z < b.bottom[0] + b.High() + 32)) b.Burst(s);
			}
		}
		shots.Clear();
		// the missiles now: those that think, and those the slow hall holds between their tics (slow.zs, STAT_INFO)
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bMissile) shots.Push(a);
		it = ThinkerIterator.Create("Actor", Thinker.STAT_INFO);
		while (a = Actor(it.Next())) if (a.bMissile) shots.Push(a);
	}
}

// A lamp for a blast plate (args[0] its tag), on a wall or over the door it holds: red while the plate holds, green
// while it is blown, amber in its last WARN tics (AjarBlast.user_time). args[1] 1, 2, 3: a plain round lamp with the
// letter A, B, C on it (AJOA, AJOB, AJOC: tools/gfx_end.py; the end room's latches); 0: AjarLamp's own.
// (Not AJEA..AJEC, MAP27's eve's sprites, eve27.zs: until 2026-12-11 the lamps were drawn over nine of its pictures.)
class AjarBlastLamp : AjarLamp
{
	AjarBlast plate;
	Default { Scale 1.5; }
	States
	{
	Letters:                    // only so that these are loaded: C green, D red, E amber
		AJOA CDE -1;
		AJOB CDE -1;
		AJOC CDE -1;
		Stop;
	}
	override void Tick()
	{
		Super.Tick();
		static const string letters[] = {"AJOA", "AJOB", "AJOC"};
		if (args[1] >= 1 && args[1] <= 3) sprite = GetSpriteIndex(letters[args[1] - 1]);
	}
	override int Shows()
	{
		if (!plate)
		{
			let it = ThinkerIterator.Create("AjarBlast");
			AjarBlast b;
			while (b = AjarBlast(it.Next())) if (b.args[0] == args[0]) plate = b;
		}
		if (!plate || !plate.blown) return RED;
		int left = plate.Left();
		return left > 0 && left <= AjarBlast.WARN ? AMBER : GREEN;
	}
}

// The feed valve: a cause of the room of goes whose throws are written down as a lever's (pdox.zs), with its own
// words.
class AjarSpecValve : AjarPdoxCause
{
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		int found = setting, made = (setting + 1) % Settings();
		if (activator && activator.player)
		{
			let tm = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
			if (tm) tm.SpecValveLog(self, found, made);
			activator.A_StartSound("switches/normbutn", CHAN_AUTO);
		}
		th.SetCause(self, made, activator);
	}
}

// Health by the start, there again in every go (AjarSpecCell.SphereBack).
class AjarSpecSphere : Megasphere
{
	Default { -COUNTITEM }
}

// The creature's bones in the cell while it is starved.
class AjarSpecBones : Actor
{
	Default { Radius 40; Height 16; +NOBLOCKMAP +NOTELEPORT +DONTTHRUST }
	States { Spawn: CYBR P -1; Stop; }
}

// One go of the creature: tic by tic from the go's start (sf -1: not there), and its rockets.
class AjarSpecTake play
{
	Array<double> x, y, z, ang;
	Array<int> sf;
	Array<int> evTic;
	Array<double> ex, ey, ez, evx, evy, evz;
	int len, next;
}

class AjarSpecCell : Actor
{
	const CLEAR = 1;            // a player put clear of the cell: this far past its mouth, beyond their radius
	const LIMBO_X = -896;       // where the starved creature is kept aside (map_spec.LIMBO's middle; a room placed
	const LIMBO_Y = -896;       // elsewhere, MAP34's: user_limbox, user_limboy)
	int user_limbox, user_limboy;   // (0, 0: LIMBO_X, LIMBO_Y)
	int user_keeparms;          // 1: the level keeps the player's arms itself (MAP34, map34.zs), the cell takes nothing
	Vector2 Limbo() { return user_limbox || user_limboy ? (user_limbox, user_limboy) : (LIMBO_X, LIMBO_Y); }
	const GRACE = 3;            // tics after a feed in which an earlier self still in the cell is no paradox (its
	                            // record has it put clear the next tic)

	AjarThenCause cause;
	AjarSpecimen it;
	AjarSpecBones bones;
	Vector3 home;
	double homeA;
	Vector2 c1, c2;             // the cell (its mouths' lines' ends)
	bool ready, starved, played, firstTic;
	int setting;
	AjarSpecTake rec, demo;
	int n;                      // this go's tic, from its start
	AjarTake goTake;
	int fedAt;
	// health by the start
	Vector3 sphereAt;
	bool haveSphere;
	// (the tests)
	int wakes, starves, feeds, putClear, replayed, firedRec, cellEnds;
	int wokeAt;

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static AjarSpecCell Keeper()
	{
		let it = ThinkerIterator.Create("AjarSpecCell");
		return AjarSpecCell(it.Next());
	}

	AjarTimeHandler Th() { return AjarTimeHandler(EventHandler.Find("AjarTimeHandler")); }
	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0; }
	void Info(string s) { if (Testing()) Console.Printf("AJARTEST info spec: %s", s); }

	void Setup()
	{
		ready = true;
		let ti = level.CreateActorIterator(args[2], "AjarSpecimen");
		it = AjarSpecimen(ti.Next());
		if (it) { home = it.pos; homeA = it.angle; }
		c1 = (1e9, 1e9); c2 = (-1e9, -1e9);
		let li = level.CreateLineIdIterator(args[1]);
		int i;
		while ((i = li.Next()) >= 0)
		{
			Line l = level.lines[i];
			for (int v = 0; v < 2; v++)
			{
				Vector2 p = v ? l.v2.p : l.v1.p;
				c1 = (min(c1.x, p.x), min(c1.y, p.y)); c2 = (max(c2.x, p.x), max(c2.y, p.y));
			}
		}
		let si = ThinkerIterator.Create("AjarSpecSphere");
		Actor s = Actor(si.Next());
		if (s) { sphereAt = s.pos; haveSphere = true; }
		rec = new("AjarSpecTake");
	}

	AjarThenCause TheCause()
	{
		if (!cause) { let tn = AjarThenHandler.Get(); if (tn) cause = tn.FindCause(args[0]); }
		return cause;
	}

	// The cell's mouths block the player (true) or not.
	void Mouths(bool shut)
	{
		let li = level.CreateLineIdIterator(args[1]);
		int i;
		while ((i = li.Next()) >= 0)
		{
			if (shut) level.lines[i].flags |= Line.ML_BLOCK_PLAYERS;
			else level.lines[i].flags &= ~Line.ML_BLOCK_PLAYERS;
		}
	}
	bool MouthsShut()
	{
		let li = level.CreateLineIdIterator(args[1]);
		int i = li.Next();
		return i >= 0 && (level.lines[i].flags & Line.ML_BLOCK_PLAYERS) != 0;
	}
	bool InCell(Vector2 p) { return p.x > c1.x && p.x < c2.x && p.y > c1.y && p.y < c2.y; }

	// The fist only: everything else the player carries is taken (the start of the map).
	void FistOnly(PlayerPawn mo)
	{
		Array<class<Inventory> > drop;
		for (Inventory i = mo.Inv; i; i = i.Inv)
			if ((i is "Weapon" && !(i is "Fist")) || i is "Ammo") drop.Push(i.GetClass());
		if (!mo.FindInventory("Fist")) mo.GiveInventory("Fist", 1);
		mo.A_SelectWeapon("Fist");
		for (int j = 0; j < drop.Size(); j++) mo.TakeInventory(drop[j], 0x7fffffff);
	}

	// --- the record --------------------------------------------------------------------------------------
	// A rocket of the creature's has been fired (by it, or again from the record): written down at this tic.
	void Fired(Actor m)
	{
		if (!rec || !Th() || !Th().goes) return;
		rec.evTic.Push(n);
		rec.ex.Push(m.pos.x); rec.ey.Push(m.pos.y); rec.ez.Push(m.pos.z);
		rec.evx.Push(m.vel.x); rec.evy.Push(m.vel.y); rec.evz.Push(m.vel.z);
		firedRec++;
	}

	void Record()
	{
		if (!rec || !it) return;
		bool there = !starved;
		rec.x.Push(it.pos.x); rec.y.Push(it.pos.y); rec.z.Push(it.pos.z); rec.ang.Push(it.angle);
		rec.sf.Push(there ? (it.sprite << 8) | (it.frame & 127) | (it.bBright ? 128 : 0) : -1);
		rec.len = rec.sf.Size();
	}

	// --- the play -----------------------------------------------------------------------------------------
	// Played: no eyes, nothing hurts it, it does nothing by itself.
	void Hold()
	{
		it.bInvulnerable = true;
		it.target = null;
		it.vel = (0, 0, 0);
		it.tics = -1;
	}

	void Pose(int i)
	{
		Hold();
		if (i >= demo.sf.Size() || demo.sf[i] < 0)
		{
			// the record has it not there (starved in that go) and it is fed now: it stands at home, asleep
			it.SetOrigin(home, true);
			it.angle = homeA;
			it.sprite = it.SpawnState.sprite;
			it.frame = it.SpawnState.Frame;
			it.bBright = false;
			return;
		}
		int f = demo.sf[i];
		it.SetOrigin((demo.x[i], demo.y[i], demo.z[i]), true);
		it.angle = demo.ang[i];
		it.sprite = f >> 8;
		it.frame = f & 127;
		it.bBright = (f & 128) != 0;
	}

	void FireAgain()
	{
		for (; demo.next < demo.evTic.Size() && demo.evTic[demo.next] <= n; demo.next++)
		{
			int e = demo.next;
			if (starved || !it) continue;           // not there now: it fires nothing
			let m = Actor.Spawn("AjarSpecRocket", (demo.ex[e], demo.ey[e], demo.ez[e]), ALLOW_REPLACE);
			if (!m) continue;
			m.target = it;
			m.vel = (demo.evx[e], demo.evy[e], demo.evz[e]);
			m.angle = VectorAngle(m.vel.x, m.vel.y);
			m.A_StartSound(m.SeeSound, CHAN_VOICE);
			replayed++;
			Fired(m);
		}
	}

	// The record is over: it is a monster again, after the player if it sees them.
	void Wake()
	{
		played = false;
		wokeAt = n;
		wakes++;
		if (!it || starved) { Info(String.Format("the record ends at tic %d; the creature is kept aside", n)); return; }
		it.bInvulnerable = false;
		it.bBright = false;
		let mo = players[consoleplayer].mo;
		if (mo && mo.health > 0 && it.CheckSight(mo))
		{
			it.target = mo;
			it.SetState(it.SeeState);
			Info(String.Format("the record ends at tic %d: it wakes and sees the player", n));
		}
		else
		{
			it.target = null;
			it.SetState(it.SpawnState);
			Info(String.Format("the record ends at tic %d: it wakes and sees nobody", n));
		}
	}

	// --- the cause -----------------------------------------------------------------------------------------
	void Starve()
	{
		starved = true;
		starves++;
		if (it)
		{
			it.bInvulnerable = true;
			it.bInvisible = true;
			it.bSolid = false;
			it.bShootable = false;
			it.target = null;
			it.vel = (0, 0, 0);
			it.tics = -1;
			it.SetOrigin((Limbo(), 0), false);
		}
		if (!bones) bones = AjarSpecBones(Actor.Spawn("AjarSpecBones", home));
		if (bones) bones.angle = homeA;
		Mouths(false);
		Info(String.Format("starved at tic %d", n));
	}

	void Feed(bool quiet = false)
	{
		starved = false;
		if (!quiet) feeds++;
		fedAt = n;
		if (bones) { bones.Destroy(); bones = null; }
		// a player in the cell: put clear, to the side of its middle they are on
		let mo = players[consoleplayer].mo;
		if (mo)
		{
			double r = mo.radius;
			if (mo.pos.x + r > c1.x && mo.pos.x - r < c2.x && mo.pos.y + r > c1.y && mo.pos.y - r < c2.y)
			{
				double mid = (c1.y + c2.y) / 2;
				mo.SetOrigin((mo.pos.x, mo.pos.y >= mid ? c2.y + r + CLEAR : c1.y - r - CLEAR, mo.pos.z), true);
				mo.vel = (0, 0, 0);
				putClear++;
				Info(String.Format("the player put clear of the cell at (%d,%d)", mo.pos.x, mo.pos.y));
			}
		}
		Mouths(true);
		if (!it) return;
		let d = GetDefaultByType(it.GetClass());
		it.bInvisible = false;
		it.bSolid = d.bSolid;
		it.bShootable = d.bShootable;
		it.bInvulnerable = false;
		it.SetOrigin(home, false);
		it.angle = homeA;
		it.vel = (0, 0, 0);
		it.health = it.SpawnHealth();
		it.target = null;
		it.ClearInterpolation();
		if (played) Pose(n);
		else it.SetState(it.SpawnState);    // asleep: it wakes when it sees somebody
		if (!quiet) Info(String.Format("fed at tic %d", n));
	}

	// --- a go begins ---------------------------------------------------------------------------------------
	void NewGo(AjarTimeHandler th)
	{
		bool fresh = th.takes.Size() < 2;           // the first go, or every go forgotten
		if (!fresh && rec && rec.len > 0) { demo = rec; demo.next = 0; }
		else demo = null;
		rec = new("AjarSpecTake");
		n = 0;
		// what is in the air from the go before is gone with it
		let ri = ThinkerIterator.Create("AjarSpecRocket");
		Actor r;
		Array<Actor> gone;
		while (r = Actor(ri.Next())) gone.Push(r);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		played = demo != null;
		SphereBack();
		let c = TheCause();
		setting = c ? c.setting : 0;
		// as when first come in: at home, whole, asleep (or starved, if the cause stands so: it never does here)
		if (setting == 1) Starve();
		else Feed(true);
		if (played) Pose(0);
		Info(String.Format("go %d begins: %s", th.takes.Size(), played ? String.Format("the creature played from a record of %d tics, %d rockets", demo.len, demo.evTic.Size()) : "the creature a monster"));
	}

	void SphereBack()
	{
		if (!haveSphere) return;
		let si = ThinkerIterator.Create("AjarSpecSphere");
		Inventory s;
		while (s = Inventory(si.Next())) if (!s.Owner) return;
		Actor.Spawn("AjarSpecSphere", sphereAt);
		Info("the megasphere lies by the start again");
	}

	// An earlier self in the cell while it is shut (the creature fed): it could not have walked there.
	void SpecCellWatch(AjarTimeHandler th)
	{
		if (starved || n < fedAt + GRACE || th.paradox) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo) return;
		for (int i = 0; i < th.takes.Size() - 1 && i < th.ghosts.Size(); i++)
		{
			AjarGhost g = th.ghosts[i];
			if (!g || th.ot >= th.takes[i].x.Size() || !InCell(g.pos.xy)) continue;
			cellEnds++;
			Info(String.Format("go %d's self in the cell at ot %d while the creature is there", i + 1, th.ot));
			th.EndUniverse(mo, i, "You changed the past, and where your earlier self walked through the cell\nthe creature stood. This timeline cannot be.", true);
			return;
		}
	}

	override void Tick()
	{
		Super.Tick();
		let th = Th();
		if (!th) return;
		if (!ready) Setup();
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!firstTic && mo) { firstTic = true; if (!user_keeparms) FistOnly(mo); }
		if (!it || th.paradox) return;
		bool inRoom = th.goes && th.fight == args[3] && th.takes.Size() > 0;
		AjarTake t = inRoom ? th.takes[th.takes.Size() - 1] : null;
		if (!inRoom)
		{
			// out of the room of goes (before it, or left by the way on): a monster, as the cause stands
			if (played) Wake();
			goTake = null;
			return;
		}
		if (t != goTake) { goTake = t; NewGo(th); }
		let c = TheCause();
		int s = c ? c.setting : 0;
		if (s != setting)
		{
			setting = s;
			if (s == 1) Starve();
			else Feed();
		}
		if (played)
		{
			if (n < demo.len)
			{
				if (!starved) Pose(n);
				FireAgain();
			}
			else Wake();
		}
		SpecCellWatch(th);
		Record();
		n++;
	}
}

extend class AjarTimeHandler
{
	// The player has turned the valve (AjarSpecValve.Activate): written down as a lever's throw (PdoxLeverLog's
	// record, so that an earlier self does it again), with the valve's own words.
	void SpecValveLog(AjarThenCause c, int found, int made)
	{
		if (!goes || phase != LIVE || !logs.Size() || !PdoxRoom(fight)) return;
		int k, b;
		[k, b] = Where(c.pos.xy);
		if (k != fight) return;
		AjarGoLog lg = logs[logs.Size() - 1];
		lg.cTic.Push(ot); lg.cTid.Push(c.tid); lg.cFound.Push(found); lg.cMade.Push(made);
		if (PdoxTesting()) Console.Printf("AJARTEST info pdox lever: go %d ot %d cause %d %d to %d", logs.Size(), ot, c.tid, found, made);
		if (made == 1) Say(String.Format("The valve is shut at %d:%02d of this go.\nIt starved in its tank, forty years ago.", ot / 35 / 60, ot / 35 % 60));
		else Say(String.Format("The valve is open at %d:%02d of this go.\nIt was fed after all.", ot / 35 / 60, ot / 35 % 60));
	}
}
