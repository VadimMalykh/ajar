// MAP23 "Sleeping Dogs" (tools/map_sleepingdogs.py; PLAN.md, "MAP23 "Sleeping Dogs": the first version, as decided"
// and "... the first playable version"): the level's own script, and its checks (SleepingDogsTest, below). THEN is
// NOW + (0, -8192). Bones, their scales and steps: then.zs and kennel.zs.
//
// AjarStockGate (20194, THEN): a run's stock rig, a machine of the clock department's (tools/rig_body.py). The thing
// stands in the last part of the rig's dark throat and faces out. args[0]: the tag of the run's sectors (its pen's or
// stall's and the rig's own mouth and throat too: UDMF moreids); args[1]: the DoomEdNum of its kind (3002 demon, 69
// hell knight, 16 cyberdemon); args[2]: the tid it gives what it brings; args[3]: a keep tag (the crush): while a
// dead one of its kind lies in a sector of that tag it brings none; args[4]: the id of the line before the mouth, which
// keeps monsters out of it. When no monster of its kind is alive in the run (one led off out of it counts as gone) and
// WAIT tics have passed since the last one was, and nothing solid stands in the throat, one is put there, without fog
// or sound, and walks out by itself (WalkOut): asleep on its feet until it is clear of the machine, then as any
// other of the run. It counts for no kill total (a specimen), and while the times are apart its bones show NOW at
// once, as every specimen's do: before the machine, where it will come to stand (Stands: NOW there is no throat, and
// other rooms lie there). The first time: "There is always another."
class AjarStockGate : Actor
{
	const WAIT = 175;          // five seconds
	const STEP = 3;            // the walk out, a tic
	Array<int> secs, keep;
	class<Actor> kind;
	int lastHere;
	int brought;               // (the tests)
	double px1, py1, px2, py2; // the throat's last part
	Vector2 dir;               // out of the throat
	double toMouth;            // from here to the line before the mouth
	double halfWide;           // ... half its length
	Actor comer;               // what is on its way out
	int walked;                // the tics it has

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static class<Actor> KindOf(int ednum)
	{
		if (ednum == 3002) return "Demon";
		if (ednum == 69) return "HellKnight";
		if (ednum == 16) return "Cyberdemon";
		return null;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		kind = KindOf(args[1]);
		let si = level.CreateSectorTagIterator(args[0]);
		int s;
		while ((s = si.Next()) >= 0) secs.Push(s);
		if (args[3])
		{
			let ki = level.CreateSectorTagIterator(args[3]);
			while ((s = ki.Next()) >= 0) keep.Push(s);
		}
		Sector pad = level.PointInSector(pos.xy);
		px1 = py1 = 1e9; px2 = py2 = -1e9;
		for (int j = 0; j < pad.lines.Size(); j++)
		{
			Line l = pad.lines[j];
			px1 = min(px1, min(l.v1.p.x, l.v2.p.x)); py1 = min(py1, min(l.v1.p.y, l.v2.p.y));
			px2 = max(px2, max(l.v1.p.x, l.v2.p.x)); py2 = max(py2, max(l.v1.p.y, l.v2.p.y));
		}
		dir = (cos(angle), sin(angle));
		let li = level.CreateLineIdIterator(args[4]);
		while ((s = li.Next()) >= 0)
		{
			Line l = level.Lines[s];
			toMouth = (l.v1.p - pos.xy) dot dir;
			halfWide = (l.v2.p - l.v1.p).Length() / 2;
		}
		lastHere = level.maptime;
	}

	void Bar(bool shut)
	{
		let li = level.CreateLineIdIterator(args[4]);
		int s;
		while ((s = li.Next()) >= 0) level.Lines[s].flags = shut ? level.Lines[s].flags | Line.ML_BLOCKMONSTERS : level.Lines[s].flags & ~Line.ML_BLOCKMONSTERS;
	}

	// how far out the middle of a comes to stand, from here: clear of the line and of the towers beside it
	double Clear(Actor a) { return toMouth + a.radius + 8; }

	bool InThroat(Vector2 p)
	{
		Vector2 v = p - pos.xy;
		double along = v dot dir, across = abs(v.x * dir.y - v.y * dir.x);
		return along < toMouth && along > -128 && across <= halfWide && secs.Find(level.PointInSector(p).Index()) != secs.Size();
	}

	// where a stands, for its bones at another time: one in a rig's throat or mouth stands before the machine
	static Vector2 Stands(Actor a)
	{
		let it = ThinkerIterator.Create("AjarStockGate");
		AjarStockGate g;
		while (g = AjarStockGate(it.Next())) if (g.InThroat(a.pos.xy)) return g.pos.xy + g.dir * g.Clear(a);
		return a.pos.xy;
	}

	// one tic of the walk out: held in its standing state, its legs moved by hand; what hurts it or wakes it on the way
	// is remembered (its target) and acted on once it is out
	void WalkOut()
	{
		if (comer.health <= 0) { Bar(true); comer = null; return; }
		double left = Clear(comer) - ((comer.pos.xy - pos.xy) dot dir);
		if (left < 0.5)
		{
			let a = comer;
			comer = null;
			Bar(true);
			a.SetState(a.target ? a.SeeState : a.SpawnState);
			return;
		}
		if (comer.tics != -1 && !comer.InStateSequence(comer.CurState, comer.FindState("Pain")))
			comer.SetState(comer.SpawnState, true);
		else if (comer.tics != -1) return;                  // (it flinches: a moment)
		comer.tics = -1;
		if (comer.TryMove(comer.pos.xy + dir * min(STEP, left), 0)) { walked++; comer.frame = (walked / 6) % 4; }
	}

	bool InRun(Vector2 p) { return secs.Find(level.PointInSector(p).Index()) != secs.Size(); }

	// a dead one of its kind lies in the keep (the crush): the big one is where it was wanted
	bool Kept()
	{
		if (!args[3]) return false;
		let it = ThinkerIterator.Create(kind);
		Actor a;
		while (a = Actor(it.Next()))
			if (a.GetClass() == kind && a.health <= 0 && keep.Find(level.PointInSector(a.pos.xy).Index()) != keep.Size()) return true;
		return false;
	}

	int Alive()
	{
		int n = 0;
		let it = ThinkerIterator.Create(kind);
		Actor a;
		while (a = Actor(it.Next())) if (a.GetClass() == kind && a.health > 0 && InRun(a.pos.xy)) n++;
		return n;
	}

	bool PadClear(double r)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid) || a.bNoBlockmap || a == self) continue;
			if (a.pos.x + a.radius <= px1 - r || a.pos.x - a.radius >= px2 + r) continue;
			if (a.pos.y + a.radius <= py1 - r || a.pos.y - a.radius >= py2 + r) continue;
			return false;
		}
		return true;
	}

	override void Tick()
	{
		Super.Tick();
		if (comer) WalkOut();
		if (!kind || level.maptime % 5) return;
		if (Alive()) { lastHere = level.maptime; return; }
		if (level.maptime - lastHere < WAIT || Kept() || !PadClear(0)) return;
		let a = Actor.Spawn(kind, pos);
		if (!a) return;
		if (!a.TestMobjLocation()) { a.ClearCounters(); a.Destroy(); return; }
		a.angle = angle;
		a.ChangeTid(args[2]);
		a.ClearCounters();
		if (kind == "Cyberdemon") a.bAmbush = true;         // the big one wakes by sight (AjarSleepingDogs wakes it too)
		a.tics = -1;
		comer = a;
		walked = 0;
		Bar(false);
		lastHere = level.maptime;
		brought++;
		let th = AjarThenHandler.Get();
		if (th && th.ready && !th.wasLinked) th.OldCorpse(a, a);   // the times apart: its bones NOW at once
		let sd = AjarSleepingDogs.Get();
		if (sd) sd.Another();
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info a stock rig brought a %s at (%.0f,%.0f), t=%d (%d so far)", a.GetClassName(), pos.x, pos.y, level.maptime, brought);
	}
}

// AjarCrushPress (20209, THEN, in the crush; PLAN.md, "MAP23: the way out built, BLUE, the press"): args[0] the tag
// of the sector it presses (the crush). Its lever THEN (Thing_Activate on its tid) brings the crush's roof down: it
// stops on whatever lives in the crush and crushes it (Hexen's way: CRUSH every fourth tic, the roof held on its
// head), comes on down once nothing alive holds it, to BOTTOM over the floor, waits LOW_WAIT and goes up again. While
// the player stands in the crush it waits where it is: it never comes down on him. What it kills is not ground to
// gibs (+DONTGIB): an ordinary corpse, so its bones NOW are an ordinary big one's (a step, a weight: then.zs,
// kennel.zs) and the big one's stock rig keeps off (AjarStockGate.Kept). A pull while it moves does nothing.
class AjarCrushPress : Actor
{
	const BOTTOM = 40;
	const DOWN_SPEED = 2;
	const UP_SPEED = 2;
	const CRUSH = 120;
	const LOW_WAIT = 105;      // three seconds down
	const LONGEST = 700;       // it goes up after this long whatever it presses (nothing in the house outlasts it)
	Sector sec;
	double floorZ, topZ;
	int phase;                 // 0 up, 1 coming down and pressing, 2 down, 3 going up
	int phaseAt;
	Array<Actor> pressed;
	// (the tests)
	int pulls, cycles, kills, lastPull, lastKill, downAt, upAt, heldTics;

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		let si = level.CreateSectorTagIterator(args[0]);
		int k = si.Next();
		if (k >= 0)
		{
			sec = level.sectors[k];
			floorZ = sec.floorplane.ZAtPoint(sec.centerspot);
			topZ = sec.ceilingplane.ZAtPoint(sec.centerspot);
		}
		lastPull = lastKill = downAt = upAt = -1;
	}

	static AjarCrushPress Find()
	{
		let it = ThinkerIterator.Create("AjarCrushPress");
		return AjarCrushPress(it.Next());
	}

	double CeilZ() { return sec.ceilingplane.ZAtPoint(sec.centerspot); }
	bool Up() { return phase == 0 && abs(CeilZ() - topZ) < 0.01; }
	bool Within(Actor a) { return a && level.PointInSector(a.pos.xy) == sec; }
	bool PlayerIn()
	{
		for (int i = 0; i < MAXPLAYERS; i++)
			if (playeringame[i] && players[i].mo && Within(players[i].mo)) return true;
		return false;
	}

	override void Activate(Actor activator)
	{
		pulls++;
		if (!sec || phase != 0) return;
		phase = 1;
		phaseAt = lastPull = level.maptime;
		pressed.Clear();
		A_StartSound("plats/pt1_strt", CHAN_BODY);
		let sd = AjarSleepingDogs.Get();
		if (sd) sd.Say("The roof of the crush comes down.");
	}

	override void Tick()
	{
		Super.Tick();
		if (!sec || phase == 0) return;
		if (phase == 1)
		{
			// what lives in the crush: not to be ground to gibs, and counted when it dies
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || !Within(a)) continue;
				if (a.health > 0) { a.bDontGib = true; if (pressed.Find(a) == pressed.Size()) pressed.Push(a); }
			}
			for (int i = pressed.Size() - 1; i >= 0; i--)
			{
				if (pressed[i] && pressed[i].health > 0) continue;
				if (pressed[i])
				{
					kills++;
					lastKill = level.maptime;
					if (CVar.GetCVar("ajar_autotest").GetInt())
						Console.Printf("AJARTEST info the press killed a %s at (%.0f,%.0f), %d tics after the pull", pressed[i].GetClassName(), pressed[i].pos.x, pressed[i].pos.y, level.maptime - lastPull);
				}
				pressed.Delete(i);
			}
			if (PlayerIn()) { heldTics++; return; }        // never on the player
			double want = floorZ + BOTTOM;
			sec.MoveCeiling(DOWN_SPEED, sec.ceilingplane.PointToDist(sec.centerspot, want), CRUSH, -1, true);
			if (CeilZ() <= want + 0.01 || level.maptime - phaseAt > LONGEST)
			{
				phase = 2;
				phaseAt = downAt = level.maptime;
				A_StartSound("plats/pt1_stop", CHAN_BODY);
			}
		}
		else if (phase == 2)
		{
			if (level.maptime - phaseAt >= LOW_WAIT) { phase = 3; phaseAt = level.maptime; A_StartSound("plats/pt1_strt", CHAN_BODY); }
		}
		else
		{
			sec.MoveCeiling(UP_SPEED, sec.ceilingplane.PointToDist(sec.centerspot, topZ), -1, 1, false);
			if (CeilZ() >= topZ - 0.01)
			{
				phase = 0;
				upAt = level.maptime;
				cycles++;
				A_StartSound("plats/pt1_stop", CHAN_BODY);
			}
		}
	}
}

// AjarPenLever (20204, THEN; PLAN.md, "MAP23 "Sleeping Dogs": the third version, as decided"): the lever of pen 2's
// or pen 3's gate goes through it (Thing_Activate on its tid). args[0] the gate's cause (tid), args[1] the pen's
// tenant (tid). While any of that tid lives: "Occupied." and nothing moves; after, it steps the gate's cause as pen
// 1's lever does.
class AjarPenLever : Actor
{
	int pulls, refused;        // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	bool Occupied()
	{
		let it = level.CreateActorIterator(args[1]);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster && a.health > 0) return true;
		return false;
	}

	override void Activate(Actor activator)
	{
		pulls++;
		if (Occupied())
		{
			refused++;
			let sd = AjarSleepingDogs.Get();
			if (sd) sd.Say("Occupied.");
			return;
		}
		let it = level.CreateActorIterator(args[0], "AjarThenCause");
		let c = AjarThenCause(it.Next());
		if (c) c.Activate(activator);
	}
}

// The level's own: the specimens count for no kill total; the big one wakes when the player is in its keeper's
// passage THEN; the three lines, each once. The third version: the kennels' keeper's round runs one way THEN
// (Turnstiles, below).
class AjarSleepingDogs : EventHandler
{
	const KEN_DOGS = 2311;
	const STALL_DOGS = 2312;
	const BIG_ONE = 2313;
	const GUARDS = 2314;
	const TENANT2 = 2315;      // the tenants of pens 2 and 3 THEN (the third version)
	const TENANT3 = 2316;
	const OFF = -8192;
	bool saidLain, saidNotDead, saidAnother;
	int woke;                  // (the tests) the big one woken by the passage
	const BONE_REVS = 2319;    // the house bigger: the revenants among the bone room's cases, dormant (exhibits)
	const PRIZE = 2320;        // ... until its prize (a backpack, before the largest case) is taken
	bool exhibitsWoke;
	int exhibitsWokeAt;

	static AjarSleepingDogs Get() { return AjarSleepingDogs(EventHandler.Find("AjarSleepingDogs")); }
	static bool Here() { return level.mapname ~== "MAP23"; }
	static bool Specimen(Actor a) { return a && (a.tid == KEN_DOGS || a.tid == STALL_DOGS || a.tid == BIG_ONE || a.tid == GUARDS || a.tid == TENANT2 || a.tid == TENANT3); }

	// --- the one-way turnstiles (the third version; tools/map_sleepingdogs.py, turnstile(barred=)) -------------
	// Each is a line of a kennels' turnstile THEN (both its lines block monsters as ever): the player passes it from
	// one side only. It bars him (Line.ML_BLOCK_PLAYERS) once he is on its other side and clear of it by more than
	// his radius, and lets him by again once he is back on the side it lets through, clear of it as much: so he is
	// never caught in it, and whatever he carries does not matter. NOW's coordinates; THEN is y + OFF. West: the run's
	// side of the leg's turnstile (x -912), passed from the west (the leg); east: the leg's side of the east leg's
	// (y 944), passed from the north (the run). A player NOW leaves them as they are; at the start both bar him.
	static const int TURN_ID[] = { 2392, 2393 };
	static const int TURN_AXIS[] = { 0, 1 };              // 0 the line is x = TURN_AT, 1 y = TURN_AT
	static const int TURN_AT[] = { -912, 944 };
	static const int TURN_FROM[] = { -1, 1 };             // the side it lets through: -1 the lower, 1 the higher
	static const int TURN_MID[] = { 1088, -48 };          // the gap's middle along the line (64 wide)
	Array<Line> turnLine;
	bool turnBarred[2];
	bool turnSaid[2];
	int turnRefusals[2], turnBars[2], turnLets[2];     // (the tests)

	void Turnstiles(Actor mo, AjarThenHandler th)
	{
		if (!turnLine.Size())
		{
			for (int k = 0; k < 2; k++)
			{
				let li = level.CreateLineIdIterator(TURN_ID[k]);
				int n = li.Next();
				Line l = null;
				if (n >= 0) l = level.lines[n];
				turnLine.Push(l);
				turnBarred[k] = false;
				Bar(k, true);
			}
		}
		if (!mo || !th.when.InThen(mo.pos.xy)) return;
		Vector2 p = (mo.pos.x, mo.pos.y - OFF);
		for (int k = 0; k < 2; k++)
		{
			if (!turnLine[k]) continue;
			double across = TURN_AXIS[k] == 0 ? p.x : p.y, along = TURN_AXIS[k] == 0 ? p.y : p.x;
			double d = (across - TURN_AT[k]) * TURN_FROM[k];     // > 0 on the side it lets through
			double clear = mo.radius + 1;
			if (d > clear) Bar(k, false);
			else if (d < -clear || (d < 0 && abs(along - TURN_MID[k]) >= 32 + clear)) Bar(k, true);    // (or off the gap's mouth)
			// pushed the wrong way: against the barred line, in front of the gap
			bool against = turnBarred[k] && d <= 0 && d > -(clear + 2) && abs(along - TURN_MID[k]) < 32;
			if (against && !turnSaid[k])
			{
				turnSaid[k] = true;
				turnRefusals[k]++;
				Say("The turnstile turns one way.");
			}
			else if (!against && d < -(clear + 24)) turnSaid[k] = false;
		}
	}

	void Bar(int k, bool on)
	{
		if (turnBarred[k] == on || !turnLine[k]) return;
		turnBarred[k] = on;
		if (on) { turnLine[k].flags |= Line.ML_BLOCK_PLAYERS; turnBars[k]++; }
		else { turnLine[k].flags &= ~Line.ML_BLOCK_PLAYERS; turnLets[k]++; }
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info turnstile %s %s at t=%d", k ? "east" : "west", on ? "barred" : "let through", level.maptime);
	}

	void Say(string s)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(s);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info said at t=%d: %s", level.maptime, s);
	}

	// --- the bone room's exhibits (the house bigger; tools/map_sleepingdogs.py, BONE_REVS): revenants that stand
	// among the cases dormant (they neither move nor take harm) until the room's prize is taken, then come for him
	static bool PrizeThere()
	{
		let it = level.CreateActorIterator(PRIZE);
		Actor a;
		while (a = it.Next()) { let inv = Inventory(a); if (!inv || (!inv.owner && inv.bSpecial)) return true; }
		return false;
	}
	// Until then they are mounted: a dormant revenant shows its first walking frame, a stride (Vadim, 2026-12-10: "the
	// bone room's revenants show a walking pose"). EXHIBIT_FRAME is the frame of the revenant's own that stands upright
	// with its arms down and its feet together (SKEL B; chosen from a sheet of its front frames A to L, 2026-12-11).
	// A dormant actor does not tick, so the frame holds; waking sets its See state as before.
	const EXHIBIT_FRAME = 1;       // SKEL B
	void PoseExhibits()
	{
		let it = level.CreateActorIterator(BONE_REVS);
		Actor a;
		while (a = it.Next()) if (a.health > 0 && a.bDormant) a.frame = EXHIBIT_FRAME;
	}
	void Exhibits(Actor mo)
	{
		if (!exhibitsWoke && level.maptime % 35 == 1) PoseExhibits();
		if (exhibitsWoke || !mo || level.maptime % 5 || PrizeThere()) return;
		exhibitsWoke = true;
		exhibitsWokeAt = level.maptime;
		let it = level.CreateActorIterator(BONE_REVS);
		Actor a;
		while (a = it.Next())
		{
			if (a.health <= 0) continue;
			a.bDormant = false;
			a.bAmbush = false;
			a.target = mo;
			a.movedir = 8;
			a.movecount = 0;
			if (a.SeeState) a.SetState(a.SeeState);
			a.A_StartSound(a.SeeSound, CHAN_VOICE);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the exhibits woken at t=%d", level.maptime);
	}

	void Another()
	{
		if (saidAnother) return;
		saidAnother = true;
		Say("There is always another.");
	}

	override void WorldLoaded(WorldEvent e)
	{
		if (!Here() || e.IsSaveGame) return;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && Specimen(a)) a.ClearCounters();
	}

	override void WorldTick()
	{
		if (!Here()) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		if (!saidNotDead && th.wasLinked)
		{
			for (int i = 0; i < th.corpses.Size(); i++)
			{
				let c = th.corpses[i];
				if (c && c.of && c.of.health > 0) { saidNotDead = true; Say("Not dead yet."); break; }
			}
		}
		if (!saidLain && !th.wasLinked)
		{
			let si = ThinkerIterator.Create("AjarKennelScales");
			AjarKennelScales s;
			while (s = AjarKennelScales(si.Next())) if (s.Holds()) { saidLain = true; Say("It has lain there for forty years."); break; }
		}
		let mo = players[consoleplayer].mo;
		Exhibits(mo);
		Turnstiles(mo, th);
		if (!mo || !th.when.InThen(mo.pos.xy)) return;
		double y = mo.pos.y - OFF;
		if (mo.pos.x < 560 || mo.pos.x > 1072 || y < -1456 || y > -1312) return;
		let it = level.CreateActorIterator(BIG_ONE);
		Actor a;
		while (a = it.Next())
		{
			if (a.health <= 0 || a.target == mo) continue;
			a.bAmbush = false;
			a.target = mo;
			a.movedir = 8;          // DI_NODIR: its next A_Chase picks a direction toward him (else it starts east)
			a.movecount = 0;
			if (a.SeeState) a.SetState(a.SeeState);
			woke++;
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the big one woken by the passage at t=%d", level.maptime);
		}
	}
}

// The checks: MAP=MAP23 MODE=n tools/smoke.sh.
//   1 the way through (tools/puzzle23.py's PUZZLE23), to the way out built: the guards, key 2, three demons penned
//     (key 1, BLUE not to be had with full hands), shot dead in the pen through its hatch, RED, the big one penned
//     and pressed, BLUE carried up its bones and hung in the brass frame, out; walked and by USE; ordinary company
//     removed, the specimens and the guards real; a lure that does not work in its time is finished by the script
//   2 the rules, posed: bones at the first tic; "Not dead yet."; three demons in pen 1 open both shutters (BLUE not
//     to be had with the door in hand); one killed there through the hatch holds the scales with the door hung;
//     all three dead: the second shutter open for good; a stock rig restocks; the big one killed outside the
//     crush: another, its bones a step; penned alive in the crush: its bones gone when the door hangs, unless
//     pressed; the press kills, goes up, waits for the player; the brass frame takes RED (any door since
//     2026-12-10) and makes no way out, BLUE swapped in for it makes it, and it refuses the clocked door;
//     RED hung THEN is an old RED NOW
//   3 measurements (nothing has to pass): three demons dead in pen 1 and the stock rig's next; knight into the
//     stall, the big one into the crush (and its rockets at the hatch and behind the pier), a specimen left with
//     its gate open and the player NOW, the guards led through; a demon at pen 1's hatch; the press (six trials:
//     its time to kill, the bones a step to the ledge)
//   4 views (tools/smoke_MAP23_4.cfg shoots every 70 tics; two a view)
//   5 the look board's tour (tools/board23_shots.sh; a camera of its own, THEN and NOW from the same spot)
//   6 the row and the round (the third version; tools/smoke_MAP23_6.cfg quits once it is through): the tenants of
//     pens 2 and 3 sleep through shots in the passage; the panes stop sight both ways and shots; a lever says
//     "Occupied." while its tenant lives; a shot at the west hatch (its noise, as the kennel lab) wakes both, three
//     demons penned in pen 1; the fight logged (`m6` lines), up to 4200 tics, else the script kills one; the dead
//     one's lever opens its gate, its bones for good NOW; the survivor killed by the script; both turnstiles refuse
//     the wrong way, with RED in hand and without; the round walked with RED in hand (in west, the prizes, the
//     secret, out east)
//   7 views of the third version (tools/smoke_MAP23_7.cfg shoots every 70 tics; two a view, as 4)
//   9 views of the house bigger (tools/smoke_MAP23_9.cfg; two a view, as 4): every new place from where a player
//     first sees it, the cupboard and the panel opened, THEN the run's north wall shuttered
//   10 the round of the house bigger (tools/smoke_MAP23_10.cfg quits once through): hall, north passage, lecture room
//     (up the tiers), surgery (the drug cupboard: a secret), bone room (the exhibits dormant until the prize is taken;
//     the panel beside the largest case: a secret), gallery (its windows: a shot and sight through, nobody), the
//     kennels' run by the gallery's doorway, the hall
//   11 views of where the animals came from (2026-12-20; tools/smoke_MAP23_11.cfg, two a view, as 4): the day
//     counter in the yard and in the isolation run, the intake board, the photograph, THEN and NOW from one spot
//   13 the keepers' specimen room (PLAN.md, "MAP23: the keepers' specimen room"; the plain package's stand-in and the
//     classic package's study alike; tools/smoke_MAP23_13.cfg: two shots a view, as 4, then quits once the checks are
//     through): views of the door and the room THEN and the sealed door NOW; the walk THEN from the passage by USE
//     through the door to the desk, the log's four pages in order; no animal through the doorway; NOW no USE opens the
//     door; nothing in the wing that the level counts
//   8 the row's fights, as the kennel lab's MODE 8 part D (tools/smoke_MAP23_8.cfg quits when through): a mancubus
//     in pen 2, a hell knight in pen 3 (asleep, deaf, facing east), three demons in pen 1 (its gate shut), the player
//     held at the west hatch's mouth (health 100000, no god mode); at t 0 the noise of a shot, the demons set on him.
//     Settings: ajar_m8fights (10), ajar_m8tics (4200), ajar_m8hang (1: the clocked door hung in 101, the times
//     joined, as when the player came THEN by it and left it hanging; 0: left where it is, the times apart, as MODE 6), ajar_m8own (1:
//     the map's own tenants and kennel demons, put back each fight; 0: new ones spawned). Logged, nothing checked:
//     a line m8fight and m8shots a fight, m8 samples every 35 tics (ajar_m8trace 1).
//  60 the fought walk (foughtwalk.zs): the walk of mode 1 with the ordinary company in and no god mode, the hand fighting
//     what it sees but the specimens and the guards, which the walk needs (Spares, below); the walk's own checks run with it
//     (tools/fought.sh MAP23 60)
class SleepingDogsTest : EventHandler
{
	const OFF = -8192;
	const WALKKEY = 0x1900;
	const KEN_DOGS = 2311;
	const STALL_DOGS = 2312;
	const BIG_ONE = 2313;
	const GUARDS = 2314;
	const LEVER_X = 840;       // THEN: where the player pulls the crush's lever (facing 60), the gate in sight through the glass
	const LEVER_Y = -1336;
	int tic, checks, fails;
	int step, cur, stepTic;
	bool entered;
	AjarHandler h;
	AjarThenHandler th;
	AjarKennel kh;
	AjarSleepingDogs sd;
	AjarDoor clocked, shadow, red, blue;
	AjarKennelScales sc1, sc2;
	int viewN;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP23"; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	bool S() { return cur++ == step; }
	void Next() { step++; entered = false; }
	bool First() { if (!entered) { entered = true; stepTic = tic; return true; } return false; }
	int Age() { return tic - stepTic; }

	bool InThen(Actor a) { return th.when.InThen(a.pos.xy); }
	double NowY(Actor a) { return InThen(a) ? a.pos.y - OFF : a.pos.y; }
	string Where(Actor a) { return a ? String.Format("(%.1f,%.1f,%.1f) %s", a.pos.x, NowY(a), a.pos.z, InThen(a) ? "THEN" : "NOW") : "(gone)"; }
	AjarFrame F(int id) { return h.FindFrame(id); }
	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZatPoint((x, y)); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZatPoint(s.centerspot); }
	bool Said(string part) { return h.said.IndexOf(part) >= 0; }
	bool Inside(Actor a, double x1, double y1, double x2, double y2, bool then)
	{
		if (!a || InThen(a) != then) return false;
		double y = NowY(a);
		return a.pos.x > x1 + a.radius - 1 && a.pos.x < x2 - a.radius + 1 && y > y1 + a.radius - 1 && y < y2 - a.radius + 1;
	}
	bool InPen1(Actor a) { return Inside(a, -880, 688, -640, 944, true); }
	bool InStall(Actor a) { return Inside(a, 1240, 304, 1320, 496, true); }
	bool InCrush(Actor a) { return Inside(a, 720, -1296, 848, -1040, true); }
	bool InIsoPen(Actor a) { return Inside(a, 784, 1280, 1024, 1472, true); }
	double Gate(double x, double y) { return CZ(x, y + OFF); }        // a gate's ceiling THEN (0: shut)

	// --- the player's controls, as map22.zs ------------------------------------------------------
	int fwd;
	Vector2 walkGoal;
	bool walking;
	double pushAngle;
	bool pushing;
	double best;
	int bestAt;
	Vector2 last;
	bool jumped;
	int afterJump;

	void Keys(int f = 0) { fwd = f; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			double l = d.Length(), v = mo.vel.xy.Length();
			if (l < 8 && v < 1.5) { walking = false; Keys(); }
			else if (LedRound(pp)) return;
			else
			{
				if (l > 2) mo.angle = VectorAngle(d.x, d.y);
				double along = l > 0.01 ? (mo.vel.xy dot d) / l : 0;
				fwd = l < along * 10 + 4 ? (along > 0.5 ? -WALKKEY : 0) : WALKKEY;
			}
		}
		else if (pushing) { mo.angle = pushAngle; fwd = WALKKEY; }
		if (!fwd && !walking) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = pushing = false;
		Keys();
	}
	void Put(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Next(); }
	// walk to x, y (NOW's coordinates; `then`: at THEN)
	void Go(Actor mo, double x, double y, bool then = false)
	{
		if (then) y += OFF;
		if (First())
		{
			walkGoal = (x, y); walking = true; pushing = false;
			best = 1e9; bestAt = tic; again = ledFor = 0;
		}
		double d = (walkGoal - mo.pos.xy).Length();
		if (d < best - 4) { best = d; bestAt = tic; }
		if (!walking) { Next(); return; }
		if (fought && again < 8 && tic - bestAt > 20 && DoorAgain(mo)) { again++; bestAt = pressedAt = tic; }
		if (tic - bestAt > 105)
		{
			Check(String.Format("walkTo_%d_%d", x, then ? y - OFF : y), false, Where(mo));
			walking = false; Keys(); Next();
		}
	}
	void GoT(Actor mo, double x, double y) { Go(mo, x, y, true); }
	void Push(Actor mo, double ang, int n)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; }
		if (Age() >= n) { pushing = false; Keys(); Next(); }
	}
	void Through(Actor mo, double ang)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; last = mo.pos.xy; jumped = false; afterJump = 0; }
		crossStep = step;
		if (!jumped && fought) { if (BackInLine(mo, ang)) return; pushing = true; }
		// (MODE=60: back from a fight to the door's very mouth he may slide through it again: then once more)
		if (fought && jumped && (mo.pos.xy - last).Length() > 100) { jumped = false; afterJump = 0; pushAngle = ang; Info("slid back through the door: again, " .. Where(mo)); }
		else if (!jumped && (mo.pos.xy - last).Length() > 100) { jumped = true; pushAngle = mo.angle; }
		last = mo.pos.xy;
		if (jumped && ++afterJump >= 14) { pushing = false; Keys(); Next(); return; }
		if (Age() > 140) { Check("walkThrough", false, Where(mo)); pushing = false; Keys(); Next(); }
	}
	void Use(Actor mo, double ang) { if (BackInLine(mo, ang, true)) return; mo.angle = ang; mo.pitch = 0; PressUse(mo); quick = 6; Next(); }
	void Wait(int n) { First(); if (Age() >= n) Next(); }

	// --- MODE=60, the fought walk (foughtwalk.zs): the walk of mode 1 with the ordinary company in and no god mode; while the
	// hand holds the walk its clock (tic) stands. As in map22.zs
	bool fought;
	int again, ledFor, pressedAt;      // a leg's tries more at a door, its tics led round, when he pressed
	int quick;                         // the tics after a USE in which the hand is not asked: the walk looks at what the USE did
	int crossStep;                     // the last leg through a door
	Vector2 was;
	bool hasWas;
	const JUMP = 400;                  // farther in a tic: through a door (no two sides of one lie nearer)
	// what the hand leaves alone: the level's specimens and the guards, by their tids (a stock rig gives its animals the same)
	void Spares(AjarFoughtWalk fw, int but = 0)
	{
		static const int TIDS[] = { 2311, 2312, 2313, 2314, 2315, 2316 };
		fw.spare.Clear();
		for (int i = 0; i < 6; i++) if (TIDS[i] != but) fw.spare.Push(TIDS[i]);
	}
	// the fought walk's switch for its own test, off (0) else: 1 the case that woke the guards too early is forced: he comes to
	// the front of their passage with room for shells, and one hell knight more comes at him over the hall as soon as a
	// guard wakes, or else as he is about to go in; the run ends once he has led the guards THEN
	bool Forced() { let c = CVar.FindCVar("ajar_m23fought"); return fought && c && c.GetInt(); }
	bool forcedFight, guardsSaid;
	void ForceCase(Actor mo)
	{
		if (!Forced()) return;
		int n = mo.CountInv("Shell") - 20;
		if (step == HALLSTEP && n > 0 && (mo.pos.xy - (128, 1150)).Length() < 200) { mo.TakeInventory("Shell", n); Info(String.Format("forced: %d shells taken from him, %s", n, Where(mo))); }
		if (forcedFight || (step != HALLSTEP && step != HALLSTEP + 1)) return;
		Array<Actor> l;
		Of(GUARDS, l);
		bool woke = step > HALLSTEP;
		for (int i = 0; i < l.Size(); i++) if (AjarFoughtWalk.Awake(l[i])) woke = true;
		if (!woke) return;
		forcedFight = true;
		let a = Actor.Spawn("HellKnight", (480, 960, FZ(480, 960)));
		Wake(a, mo);
		AjarFoughtWalk.Get().Know(a);      // (at once: the hand looks for new ones only every 35 tics)
		Info(String.Format("forced: a hell knight more in the hall, %s, room for it %d; he %s; %s", Where(a), a.TestMobjLocation(), Where(mo), GuardsNow()));
	}
	// a guard that wakes before he goes in to them walks out and stands in his way: said here, not as a leg that failed
	void GuardsAsleep()
	{
		Array<Actor> l;
		Of(GUARDS, l);
		int awake = 0;
		for (int i = 0; i < l.Size(); i++) if (AjarFoughtWalk.Awake(l[i])) awake++;
		Check("guardsAsleepUntilHeGoesIn", l.Size() == 3 && !awake, String.Format("%d awake: %s", awake, GuardsNow()));
	}
	string GuardsNow()
	{
		Array<Actor> l;
		Of(GUARDS, l);
		string s = "";
		for (int i = 0; i < l.Size(); i++) s.AppendFormat("%s%s %s %s", i ? "; " : "", l[i].GetClassName(), AjarFoughtWalk.Awake(l[i]) ? "awake" : "asleep", Where(l[i]));
		return s;
	}
	const HALLSTEP = 10;               // the walk's step to the front of the guards' passage
	bool FoughtHolds(PlayerPawn mo)
	{
		let fw = AjarFoughtWalk.Get();
		if (!fw.spare.Size())
		{
			Spares(fw);
			fw.KeepOut(0, 1216, 1024, 1472);      // the guards' passage and rooms, until he stands in them (Walk)
		}
		ForceCase(mo);
		if (hasWas && crossStep != step && (mo.pos.xy - was).Length() > JUMP)
		{
			fw.Note(String.Format("through a door out of turn, to (%.0f,%.0f): set back to (%.0f,%.0f)", mo.pos.x, mo.pos.y, was.x, was.y));
			mo.SetOrigin((was, level.PointInSector(was).floorplane.ZatPoint(was)), false);
			mo.vel = (0, 0, 0);
		}
		was = mo.pos.xy;
		hasWas = true;
		if (quick > 0) { quick--; return false; }
		fw.area = FoughtArea(mo);
		bool waits = tic > 3 && fw.Holds(mo, String.Format("step %d, %s", step, fw.area));
		was = mo.pos.xy;
		return waits;
	}
	// the part of the level he is in, by time, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		double x = mo.pos.x, y = NowY(mo);
		bool then = InThen(mo);
		string w = then ? "THEN, " : "NOW, ";
		if (y < -1308) return w .. "the big run's passage";
		if (x > 912 && x < 1400 && y < -760) return w .. "the night room";
		if (x > 648 && y < 576 && x < 1000) return w .. (y < -1032 ? "the crush" : "the big run");
		if (x < -16 && y < 1232) return w .. (y < 540 ? "the kennels' closets" : y < 680 || x < -912 ? "the kennels' passage" : y < 952 ? "the pens" : "the kennels' run");
		if (x < 640 && y < 592) return w .. "the yard";
		if (x > 1136 && y < 1930) return w .. (x > 1416 || y < 296 && (then || mo.pos.z < 20) ? "the stalls' passage" : y < 500 ? "the stall" : "the stalls' run");
		if (y < (x < 1040 ? 1276 : 1216)) return w .. "the hall";
		if (y > 1276 && y < 1620 && x < 1040) return w .. (then ? (y > 1480 ? "the isolation run's passage" : "the isolation run") : x < 264 ? "the guards' antechamber" : "the guard room");
		return w .. "the north rooms";
	}
	// a door that shut again while he fought before it or in it: USE at it, as a player would; true: pressed
	bool DoorAgain(Actor mo)
	{
		FLineTraceData t;
		mo.LineTrace(mo.angle, 64, 0, TRF_THRUACTORS, 28, data: t);
		if (t.HitType != TRACE_HitWall || !t.HitLine || (t.HitLine.special != 12 && t.HitLine.special != 13)) return false;
		PressUse(mo);
		Info(String.Format("step %d: the door ahead is shut: USE, %s", step, Where(mo)));
		return true;
	}
	// a leg that gets nowhere is walked round on foot (foughtwalk.zs, Round); not while a door he pressed goes up; and
	// the leg's own patience (Go) stands meanwhile, for so long at most
	bool LedRound(PlayerPawn mo)
	{
		if (!fought || ledFor > 700 || (again && tic - pressedAt < 70) || !AjarFoughtWalk.Get().Round(mo, walkGoal)) return false;
		ledFor++;
		bestAt = tic;
		return true;
	}
	// before a door or a lever: a fight has left him beside its line (the last leg's end, facing `ang`; `whole`: or short of
	// that end): back onto it first, by the hand's own step; true: on the way
	int lineTics;
	bool BackInLine(Actor mo, double ang, bool whole = false)
	{
		if (!fought) return false;
		Vector2 d = mo.pos.xy - walkGoal;
		double off = whole ? d.Length() : abs(d.x * sin(ang) - d.y * cos(ang));
		if (off <= (whole ? 10 : 8) || d.Length() > 256 || lineTics > 350) { lineTics = 0; return false; }
		if (!lineTics++) Info(String.Format("step %d: %.0f off the place before the door: back, %s", step, off, Where(mo)));
		pushing = walking = false;
		Keys();
		if (AjarFoughtWalk.Get().Step(PlayerPawn(mo), walkGoal, 5)) mo.vel = (0, 0, mo.vel.z);
		stepTic = tic;
		return true;
	}
	// up the bones to a ledge at 48: a blow that throws him down on the way sends him back to the bones (the step after
	// `climb`), so often at most; the key had, he needs the ledge no more
	int climb, climbKey, falls;
	void Climbs(int key) { climb = step; climbKey = key; falls = 0; }
	void FellDown(Actor mo)
	{
		if (!fought || !climb || step < climb + 2 || mo.pos.z > 20 || mo.pos.z > mo.floorz + 1) return;
		if (climbKey && h.Has(mo, climbKey)) { if (step < climb + 7) { step = climb + 7; entered = walking = false; Keys(); } climb = 0; return; }
		if (++falls > 8) return;
		Info(String.Format("step %d: thrown down off the bones or the ledge: up them again, %s", step, Where(mo)));
		step = climb + 1;
		entered = walking = pushing = false;
		Keys();
	}
	// the brass door shut again while he fought before it: USE again; true: its check may be made
	int opens;
	bool BrassOpened(Actor mo)
	{
		if (!fought || CZ(920, -1104) > 48 + 64 || opens >= 8 * 40) { opens = 0; return true; }
		if (opens % 40 == 0 && (mo.pos.xy - walkGoal).Length() > 10 && Age() < 700) { AjarFoughtWalk.Get().Step(PlayerPawn(mo), walkGoal, 8); return false; }
		mo.angle = 0;
		if (opens++ % 40 == 0) { PressUse(mo); Info(String.Format("step %d: the brass door is shut again: USE, %s", step, Where(mo))); }
		return false;
	}
	// the three penned demons are the hand's from here on, through the hatch (nothing before it was: the scales weighed them alive);
	// what it has not killed in 1050 tics of the walk's own the script kills, as in mode 1
	void PenFought(Actor mo)
	{
		let fw = AjarFoughtWalk.Get();
		if (First()) Spares(fw, KEN_DOGS);
		mo.angle = 90;
		int n = 0;
		for (int i = 0; i < pen3.Size(); i++) if (pen3[i] && pen3[i].health > 0) n++;
		if (n && Age() < 1050) return;
		for (int i = 0; i < pen3.Size(); i++) Kill(pen3[i], mo);
		Info(String.Format("the three fought through the hatch: %d killed by the script, %d tics of the walk here", n, Age()));
		Spares(fw);
		Next();
	}

	// --- monsters ---------------------------------------------------------------------------------
	// set on the player with no stale direction: DI_NODIR (8) makes its next A_Chase pick one toward him (a woken
	// monster's movedir is 0, east, and it walked that way first: the caco-through-doors session's warning)
	void Wake(Actor a, Actor mo) { if (!a || a.health <= 0) return; a.bAmbush = false; a.target = mo; a.movedir = 8; a.movecount = 0; if (a.SeeState) a.SetState(a.SeeState); }
	// put a monster at x, y (NOW's coordinates; `then`), after the player, with no door in its head
	void Bring(Actor a, Actor mo, double x, double y, bool then = true)
	{
		if (!a) return;
		if (then) y += OFF;
		a.SetOrigin((x, y, FZ(x, y)), false);
		a.ClearInterpolation();
		a.vel = (0, 0, 0);
		let sense = AjarSense(a.FindInventory("AjarSense"));
		if (sense) { sense.via = null; sense.Unmute(); if (sense.lure) sense.lure.Destroy(); }
		a.target = mo;
		a.movedir = 8;
		a.movecount = 0;
	}
	void Kill(Actor a, Actor by) { if (a && a.health > 0) a.DamageMobj(by, by, a.health + 1000, 'None', DMG_FORCED); }
	void Of(int tid, Array<Actor> found, bool alive = true)
	{
		found.Clear();
		let it = level.CreateActorIterator(tid);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster && (!alive || a.health > 0)) found.Push(a);
	}
	Actor OneOf(int tid, class<Actor> cls = null)
	{
		let it = level.CreateActorIterator(tid);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster && a.health > 0 && (!cls || a.GetClass() == cls)) return a;
		return null;
	}
	int CountAlive(int tid) { Array<Actor> l; Of(tid, l); return l.Size(); }
	// ordinary company out of the way (every tic of MODE 1 and 4: the ambushes too); the specimens and guards kept
	void ClearOrdinary(bool keepExhibits = false)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> gone;
		while (a = Actor(it.Next())) if (a.bIsMonster && !AjarSleepingDogs.Specimen(a) && !(keepExhibits && a.tid == AjarSleepingDogs.BONE_REVS && a.health > 0)) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) { gone[i].Destroy(); cleared++; }
	}
	int cleared;

	// --- bones ------------------------------------------------------------------------------------
	AjarThenCorpse BonesOf(Actor a, bool forGood)
	{
		for (int i = 0; i < th.corpses.Size(); i++)
		{
			let c = th.corpses[i];
			if (c && !c.bDestroyed && c.who == a && (c.of == null) == forGood) return c;
		}
		return null;
	}
	int StandIns()
	{
		int n = 0;
		for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && !th.corpses[i].bDestroyed && th.corpses[i].of) n++;
		return n;
	}
	AjarKennelStep StepOf(AjarThenCorpse c) { return kh && c ? kh.StepOf(c) : null; }
	string Readout(AjarKennelScales s)
	{
		string r = "";
		for (int i = 0; i < s.digits.Size(); i++)
		{
			int f = s.digits[i].frame;
			r = r .. (f == 10 ? " " : String.Format("%d", f % 11));
		}
		return r .. (s.digits.Size() && s.digits[s.digits.Size() - 1].frame >= 11 ? " green" : " amber");
	}
	bool Reads(AjarKennelScales s, int w)
	{
		string want = String.Format("%4d", w) .. (w >= s.Threshold() ? " green" : " amber");
		return s.weight == w && Readout(s) == want;
	}
	string ScaleInfo(AjarKennelScales s) { return String.Format("weight %d, reads '%s', shutter %.1f%s", s.weight, Readout(s), s.shutter ? s.CeilZ() : -1, s.held ? " (held)" : ""); }
	void SetGate(int cause, int n)
	{
		let c = th.FindCause(cause);
		if (!c) return;
		th.SetCause(c, n, null);
		th.Snap(c);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		if (AjarFoughtWalk.On())
		{
			fought = true;
			if (FoughtHolds(PlayerPawn(mo))) return;     // (the walk waits)
		}
		tic++;
		int mode = fought ? 1 : CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			kh = AjarKennel.Get();
			sd = AjarSleepingDogs.Get();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
			}
			sc1 = AjarKennelScales.OfTag(81);
			let si = ThinkerIterator.Create("AjarKennelScales");
			AjarKennelScales s;
			while (s = AjarKennelScales(si.Next())) if (s.args[1] == 1000) sc2 = s;
			if (mode != 3 && !fought) mo.player.cheats |= CF_GODMODE;
			if (mode == 4 || mode == 5 || mode == 7 || mode == 9 || mode == 11 || mode == 12 || mode == 13) mo.player.cheats |= CF_NOTARGET;
			Info(String.Format("clocked %d shadow %d red %d blue %d; scales %d %d; monsters to kill %d", clocked != null, shadow != null, red != null, blue != null, sc1 != null, sc2 != null, level.total_monsters));
		}
		if ((mode == 1 && !fought) || mode == 4 || mode == 5 || mode == 6 || mode == 7 || (mode == 8 && tic == 1)) ClearOrdinary();
		if (mode == 9 || mode == 10 || mode == 11 || mode == 12 || mode == 13) ClearOrdinary(true);       // (the bone room's exhibits kept: they are part of it)
		cur = 0;
		if (mode == 1) Walk(mo);
		else if (mode == 9) Views9(mo);
		else if (mode == 11) Views11(mo);
		else if (mode == 12) Views12(mo);
		else if (mode == 13) Specimens(mo);
		else if (mode == 10) Round(mo);
		else if (mode == 6) Row(mo);
		else if (mode == 7) Views3(mo);
		else if (mode == 8) Fights(mo);
		else if (mode == 2) Rules(mo);
		else if (mode == 3) Measure(mo);
		else if (mode == 4) Views(mo);
		else if (mode == 5) { Tour(mo); return; }
		Drive(mo);
		if (tic % 140 == 0 && mode != 4 && mode != 7 && mode != 9 && mode != 11) Info(String.Format("t=%d step %d %s carried %s", tic, step, Where(mo), h.carried ? h.carried.Label() : "-"));
	}

	void Done() { Console.Printf("AJARTEST sleepingDogsDone=1 checks=%d failed=%d", checks, fails); Next(); }

	// === MODE=1: the way through ===================================================================
	// a lure: the player stands where he is; `who` (tid) come until `inside` holds for one or the time is up;
	// then the script puts the first that did not in (logged). Returns through `lured` how many came by themselves.
	int lured, luredAt;
	bool LureInto(Actor mo, int tid, int which, int limit, double bx, double by)
	{
		First();
		Array<Actor> l;
		Of(tid, l);
		for (int i = 0; i < l.Size(); i++)
		{
			bool inside = which == 1 ? InPen1(l[i]) : which == 2 ? InStall(l[i]) : which == 3 ? InCrush(l[i]) && NowY(l[i]) < -1150 : InIsoPen(l[i]);
			if (inside)
			{
				lured = 1; luredAt = Age();
				Info(String.Format("a %s came in by itself after %d tics, at %s", l[i].GetClassName(), Age(), Where(l[i])));
				return true;
			}
		}
		if (Age() % 70 == 0) for (int i = 0; i < l.Size(); i++) Info(String.Format("t+%d %s %s", Age(), l[i].GetClassName(), Where(l[i])));
		if (Age() >= limit)
		{
			lured = 0;
			if (l.Size())
			{
				Bring(l[0], mo, bx, by);
				Info(String.Format("no %s came in within %d tics: one put in by the script", l[0].GetClassName(), limit));
			}
			return true;
		}
		return false;
	}
	int brought1, came1;
	void Woken(Actor mo, int tid, int wait)
	{
		First();
		Array<Actor> l;
		Of(tid, l);
		int awake = 0;
		for (int i = 0; i < l.Size(); i++) if (l[i].target == mo) awake++;
		if (awake && Age() >= 20) { Info(String.Format("%d of %d (tid %d) awake by themselves after %d tics", awake, l.Size(), tid, Age())); Next(); return; }
		if (Age() >= wait)
		{
			for (int i = 0; i < l.Size(); i++) Wake(l[i], mo);
			Info(String.Format("none of %d (tid %d) woke in %d tics: woken by the script", l.Size(), tid, wait));
			Next();
		}
	}
	int guardsCame, guardsBrought, guardsPenned, guardsLoose;

	void Walk(Actor mo)
	{
		FellDown(mo);
		if (S()) Wait(2);
		if (S())
		{
			Check("startsNowInTheYard", !InThen(mo) && mo.pos.x > 0 && mo.pos.x < 640 && mo.pos.y < 512, Where(mo));
			Check("bonesAtTheStart", StandIns() == 8, String.Format("%d stand-ins", StandIns()));
			Check("clockedLeansInTheShelter", clocked && !clocked.frame && !InThen(clocked) && clocked.pos.x < 192 && clocked.pos.y > 128 && clocked.pos.y < 320);
			Check("redLeansInTheGuardRoom", red && !red.frame && red.pos.x > 784 && red.pos.y > 1280 && red.pos.y < 1472, red ? Where(red) : "none");
			Check("blueLeansInItsRoom", blue && !blue.frame && InBlueRoom(blue) && F(109) && !F(109).door && !h.wayOutBuilt, blue ? Where(blue) : "none");
			int counted = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && AjarSleepingDogs.Specimen(a) && a.bCountKill) counted++;
			Check("specimensNotCounted", counted == 0, String.Format("%d counted; the level's kill total %d", counted, level.total_monsters));
			Next();
		}
		// the clocked door, the house's door, the hall, the antechamber
		if (S()) Go(mo, 176, 224);
		if (S()) Use(mo, 180);
		if (S()) { Check("tookClocked", h.carried == clocked, h.said); Next(); }
		if (S()) Go(mo, 320, 470);
		if (S()) Use(mo, 90);
		if (S()) Wait(35);
		if (S()) Go(mo, 320, 660);
		if (S()) { Check("intoTheHall", mo.pos.y > 592 && !InThen(mo), Where(mo)); Next(); }
		// --- the guards: the clocked door in 104; they are led THEN and penned; the door down
		if (S()) Go(mo, 128, 1150);
		// (MODE=60: his errands may take him about the guards' rooms once he stands in them, not before: from the hall he would
		// wake the guards, walk back out and meet them in the passage)
		if (fought && step == HALLSTEP + 1 && !entered) GuardsAsleep();
		if (fought && step == HALLSTEP + 2) AjarFoughtWalk.Get().KeepOutOver();
		if (S()) Go(mo, 128, 1320);
		if (S()) Go(mo, 40, 1376);
		if (fought && step == HALLSTEP + 3 && !guardsSaid) { guardsSaid = true; Info("before the clocked door hangs: " .. GuardsNow()); }
		if (S()) Use(mo, 180);
		if (S()) { Check("clockedIn104", F(104).door == clocked && F(124).door == shadow, h.said); Next(); }
		if (S()) Wait(2);
		if (S()) { Check("notDeadYet", Said("Not dead yet.") || (fought && sd.saidNotDead), h.said); Next(); }
		if (S()) { mo.angle = 0; Woken(mo, GUARDS, 140); }
		if (S()) Wait(fought ? 2 : 50);
		if (S()) Through(mo, 180);
		if (S())
		{
			Check("guardsWingThen", InThen(mo) && mo.pos.x < 400 && NowY(mo) > 1280 && NowY(mo) < 1472, Where(mo));
			Next();
			if (Forced()) { Console.Printf("AJARTEST cut short: checks=%d fails=%d", checks, fails); AjarFoughtWalk.Get().Finish(PlayerPawn(mo), "cut short"); }
		}
		if (S()) GoT(mo, 208, 1440);
		// (MODE=60: he can be hurt, so he does not wait among them: sideways through the turnstile at once, and waits in the
		// passage, out of its line; and at the pen's lever, beside the hatch, not before it)
		if (fought)
		{
			if (S()) GoT(mo, 208, 1540);
			if (S()) GoT(mo, 420, 1560);
		}
		if (S())
		{
			First();
			mo.angle = 180;
			Array<Actor> l;
			Of(GUARDS, l);
			int n = 0;
			for (int i = 0; i < l.Size(); i++) if (InThen(l[i])) n++;
			if (n == l.Size() || Age() >= 350)
			{
				guardsCame = n;
				for (int i = 0; i < l.Size(); i++) if (!InThen(l[i])) { Bring(l[i], mo, 400 + 100 * guardsBrought, 1340 + 40 * (guardsBrought % 2)); guardsBrought++; }
				Info(String.Format("guards: %d of %d followed through the clocked door by themselves in %d tics; %d brought by the script", n, l.Size(), Age(), guardsBrought));
				Next();
			}
		}
		if (!fought && S()) GoT(mo, 208, 1540);
		if (S()) GoT(mo, fought ? 984 : 904, 1540);
		if (S()) GoT(mo, fought ? 984 : 904, fought ? 1530 : 1515);
		if (S())
		{
			First();
			mo.angle = 270;
			Array<Actor> l;
			Of(GUARDS, l);
			int n = 0;
			for (int i = 0; i < l.Size(); i++) if (InIsoPen(l[i])) n++;
			if (Age() % 70 == 0) for (int i = 0; i < l.Size(); i++) Info(String.Format("t+%d %s %s", Age(), l[i].GetClassName(), Where(l[i])));
			if (n == l.Size() || Age() >= 700)
			{
				guardsPenned = n;
				int put = 0;
				for (int i = 0; i < l.Size(); i++) if (!InIsoPen(l[i])) { Bring(l[i], mo, 860 + 60 * put, 1330 + 30 * (put % 2)); put++; }
				Info(String.Format("guards: %d of %d came into the pen by themselves in %d tics; %d put in by the script", n, l.Size(), Age(), put));
				Next();
			}
		}
		if (S()) Wait(20);
		if (S()) GoT(mo, 984, 1530);
		if (S()) Use(mo, 270);
		if (S()) Wait(100);
		if (S()) { Check("guardsShutIn", Gate(776, 1376) < 1, String.Format("gate %.1f", Gate(776, 1376))); Next(); }
		if (S()) GoT(mo, 904, 1540);
		if (S()) GoT(mo, 208, 1540);
		if (S()) GoT(mo, 208, 1440);
		if (S()) GoT(mo, 60, 1376);
		if (S()) Through(mo, 180);
		if (S()) { Check("backNowAntechamber", !InThen(mo) && mo.pos.x < 256 && mo.pos.y > 1280, Where(mo)); Next(); }
		if (S()) Go(mo, 40, 1376);
		if (S()) Use(mo, 180);
		if (S()) Wait(2);
		if (S())
		{
			int bones = 0;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && th.corpses[i].who && th.corpses[i].who.tid == GUARDS) bones++;
			Check("clockedDownFrom104", h.carried == clocked && !F(104).door, h.said);
			Check("guardsAreBonesNow", bones == 3 && (fought || CountAlive(GUARDS) == 3), String.Format("%d bones, %d of them alive THEN", bones, CountAlive(GUARDS)));
			Next();
		}
		// --- the stalls: the clocked door in 103; a knight into the stall; the door down; up its bones: key 2
		if (S()) Go(mo, 128, 1320);
		if (S()) Go(mo, 128, 1150);
		if (S()) Go(mo, 700, 1088);
		if (S()) Go(mo, 1120, 1088);
		if (S()) Go(mo, 1300, 1376);
		if (S()) Go(mo, 1480, 1376);
		if (S()) Go(mo, 1480, 192);
		if (S()) Go(mo, 1184, 200);
		if (S()) Use(mo, 270);
		if (S()) { Check("clockedIn103", F(103).door == clocked && F(123).door == shadow, h.said); Next(); }
		if (S()) Through(mo, 270);
		if (S()) { Check("stallsPassageThen", InThen(mo) && NowY(mo) > 160 && NowY(mo) < 288, Where(mo)); Next(); }
		if (S()) GoT(mo, 1480, 224);
		if (S()) GoT(mo, 1480, 1376);
		if (S()) GoT(mo, 1360, 1376);
		if (S()) { mo.angle = 180; Woken(mo, STALL_DOGS, 105); }
		if (S()) GoT(mo, 1480, 1376);
		if (S()) GoT(mo, 1480, 240);
		if (S()) GoT(mo, fought ? 1344 : 1280, fought ? 240 : 250);      // (MODE=60: by the lever, beside the hatch, out of the line of what they throw)
		if (S()) { mo.angle = 90; if (LureInto(mo, STALL_DOGS, 2, 1050, 1280, 420)) { came1 += lured; Next(); } }
		if (S()) Wait(35);
		if (S()) GoT(mo, 1360, 250);
		if (S()) Use(mo, 90);
		if (S()) Wait(100);
		if (S())
		{
			Check("stallGateShut", Gate(1280, 504) < 1, String.Format("gate %.1f", Gate(1280, 504)));
			Array<Actor> l;
			Of(STALL_DOGS, l);
			int n = 0;
			for (int i = 0; i < l.Size(); i++) if (InStall(l[i])) n++;
			Info(String.Format("knights in the stall when its gate came down: %d", n));
			if (!n && l.Size()) { Bring(l[0], mo, 1280, 420); l[0].target = null; Info("one put into the stall by the script"); }
			Next();
		}
		if (S()) GoT(mo, 1184, 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("backNowStallsPassage", !InThen(mo) && mo.pos.y > 160 && mo.pos.y < 224, Where(mo)); Next(); }
		if (S()) Go(mo, 1184, 200);
		if (S()) Use(mo, 270);
		if (S()) Wait(3);
		if (S()) { Check("clockedDownFrom103", h.carried == clocked && !F(103).door, h.said); Next(); }
		if (S()) Go(mo, 1480, 192);
		if (S()) Go(mo, 1480, 1376);
		if (S()) Go(mo, 1300, 1376);
		if (S()) Go(mo, 1280, 700);
		if (S()) Go(mo, 1280, 560);
		if (S()) { Climbs(2); knight = StallBones(); Check("knightsBonesInTheStall", knight != null, knight ? String.Format("(%.0f,%.0f)", knight.pos.x, knight.pos.y) : "none"); Next(); }
		if (S()) { if (knight) Go(mo, knight.pos.x, knight.pos.y); else Next(); }
		if (S()) { Check("onTheKnightsBones", abs(mo.pos.z - 24) < 1, Where(mo)); Next(); }
		if (S()) { if (knight) Go(mo, knight.pos.x < 1280 ? 1216 : 1344, knight.pos.y); else Next(); }
		if (S()) { Check("upOnTheLedge", abs(mo.pos.z - 48) < 1, Where(mo)); Next(); }
		if (S()) { if (knight) Go(mo, knight.pos.x < 1280 ? 1208 : 1352, 272); else Next(); }
		if (S()) Go(mo, 1280, 272);
		if (S()) { Check("key2FromTheLedge", h.Has(mo, 2), Where(mo)); climb = 0; Next(); }
		if (S()) Go(mo, 1280, 420);
		if (S()) Go(mo, 1280, 600);
		// --- the kennels: the clocked door in 102, left hung; all three demons into pen 1
		if (S()) Go(mo, 1280, 1088);
		if (S()) Go(mo, 700, 1088);
		if (S()) Go(mo, 40, 632);
		if (S()) Go(mo, -368, 620);
		if (S()) Go(mo, -368, 584);
		if (S()) Use(mo, 270);
		if (S()) { Check("clockedIn102", F(102).door == clocked && F(122).door == shadow, h.said); Next(); }
		if (S()) Through(mo, 270);
		if (S()) { Check("kennelsPassageThen", InThen(mo) && NowY(mo) > 544 && NowY(mo) < 672, Where(mo)); Next(); }
		if (S()) GoT(mo, -368, 610);
		if (S()) GoT(mo, -984, 610);
		if (S()) GoT(mo, -960, 1088);
		if (S()) { mo.angle = 0; Woken(mo, KEN_DOGS, 105); }          // through the west turnstile, from the leg
		if (S()) GoT(mo, -984, 1088);
		if (S()) GoT(mo, -984, 610);
		if (S()) GoT(mo, -760, 640);
		if (S()) { mo.angle = 90; if (LureInto(mo, KEN_DOGS, 1, 1050, -760, 820)) { came1 += lured; Next(); } }
		// ... and the other two: they come after him to the hatch too; those that do not by 350 tics are put in
		if (S())
		{
			First();
			mo.angle = 90;
			Array<Actor> l;
			Of(KEN_DOGS, l);
			int n = 0;
			for (int i = 0; i < l.Size(); i++) if (InPen1(l[i])) n++;
			if (n == l.Size() || Age() >= 350)
			{
				demonsCame = n;
				int put = 0;
				for (int i = 0; i < l.Size(); i++) if (!InPen1(l[i])) { Bring(l[i], mo, -820 + 60 * put, 800 + 50 * (put % 2)); put++; }
				Info(String.Format("demons: %d of %d in pen 1 by themselves %d tics after the first; %d put in by the script", n, l.Size(), Age(), put));
				Next();
			}
		}
		if (S()) Wait(35);
		if (S()) GoT(mo, -680, 640);
		if (S()) Use(mo, 90);
		if (S()) Wait(100);
		if (S())
		{
			Check("pen1GateShut", Gate(-760, 952) < 1, String.Format("gate %.1f", Gate(-760, 952)));
			Of(KEN_DOGS, pen3);
			int n = 0;
			for (int i = 0; i < pen3.Size(); i++) if (InPen1(pen3[i])) n++;
			Info(String.Format("demons in pen 1 when its gate came down: %d of %d", n, pen3.Size()));
			for (int i = 0; i < pen3.Size(); i++) if (!InPen1(pen3[i])) { Bring(pen3[i], mo, -820 + 60 * i, 800); pen3[i].target = null; Info("one put into pen 1 by the script (the gate shut)"); }
			Next();
		}
		if (S()) Wait(5);
		if (S())
		{
			int n = 0;
			for (int i = 0; i < pen3.Size(); i++) if (InPen1(pen3[i])) n++;
			Check("threeDemonsPenned", n == 3 && pen3.Size() == 3, String.Format("%d of %d in pen 1", n, pen3.Size()));
			Next();
		}
		if (S()) GoT(mo, -368, 600);
		if (S()) Through(mo, 270);
		if (S()) { Check("backNowKennels", !InThen(mo) && mo.pos.y > 544 && mo.pos.y < 672, Where(mo)); Next(); }
		if (S()) Wait(70);
		if (S()) { Check("scalesEmptyWhileJoined", sc1.weight == 0, ScaleInfo(sc1)); Next(); }
		// the clocked door down: the times apart, the three penned weigh 1200, both shutters open, the hands full
		if (S()) Go(mo, -368, 584);
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S())
		{
			Check("clockedDownFrom102", h.carried == clocked && !F(102).door, h.said);
			Check("threePennedWeigh1200", Reads(sc1, 1200), ScaleInfo(sc1));
			Check("s1Open", sc1.IsOpen(), ScaleInfo(sc1));
			Check("secondShutterOpenWithFullHands", sc2.IsOpen() && h.carried == clocked, ScaleInfo(sc2));
			Check("lainForty", Said("forty years") || (fought && sd.saidLain), h.said);
			Next();
		}
		if (S()) Go(mo, -760, 600);
		if (S()) Go(mo, -760, 520);
		if (S()) Go(mo, -760, 476);
		if (S()) { Check("key1FromTheCloset", h.Has(mo, 1), Where(mo)); Next(); }
		if (S()) Go(mo, -790, 488);
		if (S()) Go(mo, -840, 488);
		if (S()) { h.said = ""; Use(mo, 180); }
		if (S()) { Check("blueNotToBeHadWithFullHands", h.carried == clocked && blue && !blue.carried && !blue.frame && mo.pos.x < -824 && !InThen(mo) && Said("only carry one door"), h.said .. "; " .. Where(mo)); Next(); }
		if (S()) Go(mo, -790, 488);
		if (S()) Go(mo, -760, 520);
		if (S()) Go(mo, -760, 600);
		if (S()) Go(mo, -368, 600);
		if (S()) Go(mo, -368, 584);
		if (S()) Use(mo, 270);
		if (S()) Wait(100);
		if (S()) { Check("joinedTheShuttersShut", F(102).door == clocked && sc1.weight == 0 && sc1.IsShut() && sc2.IsShut(), ScaleInfo(sc1) .. "; " .. ScaleInfo(sc2)); Next(); }
		// THEN: the three shot dead in the pen through its hatch
		if (S()) Through(mo, 270);
		if (S()) GoT(mo, -368, 610);
		if (S()) GoT(mo, -760, 640);
		if (fought) { if (S()) PenFought(mo); }
		else if (S())
		{
			int shots = 0, scripted = 0;
			for (int i = 0; i < pen3.Size(); i++)
			{
				int k = ShootDead(mo, pen3[i], 40);
				shots += k;
				if (pen3[i] && pen3[i].health > 0) { Kill(pen3[i], mo); scripted++; }
			}
			Info(String.Format("the three shot through the hatch: %d shots of 100; %d killed by the script", shots, scripted));
			Next();
		}
		if (S()) Wait(40);
		if (S())
		{
			int n = 0;
			for (int i = 0; i < pen3.Size(); i++) { let b = BonesOf(pen3[i], true); if (b && b.pos.x > -880 && b.pos.x < -640 && b.pos.y > 688 && b.pos.y < 944) n++; }
			Check("threeDeadInPen1ForGood", n == 3, String.Format("%d bones for good in pen 1", n));
			Next();
		}
		if (S()) GoT(mo, -368, 600);
		if (S()) Through(mo, 270);
		if (S()) Wait(80);
		if (S())
		{
			Check("threeDeadHold1200WithTheDoorHung", clocked.frame == F(102) && Reads(sc1, 1200) && sc1.IsOpen() && sc2.IsOpen(), ScaleInfo(sc1) .. "; " .. ScaleInfo(sc2));
			Info(String.Format("the kennels' stock rig: %d brought; demons alive THEN %d", KenGateBrought(), CountAlive(KEN_DOGS)));
			Next();
		}
		// --- RED, from the guard room (its guards are bones in the pen's place); the clocked door stays in 102
		if (S()) Go(mo, 40, 632);
		if (S()) Go(mo, 128, 1150);
		if (S()) Go(mo, 128, 1320);
		if (S()) Go(mo, 200, 1376);
		if (S()) Go(mo, 600, 1376);
		if (S()) Go(mo, 920, 1376);
		if (S()) Use(mo, 0);
		if (S()) { Check("tookRed", h.carried == red, h.said); Next(); }
		if (S()) Go(mo, 600, 1376);
		if (S()) Go(mo, 200, 1376);
		if (S()) Go(mo, 128, 1320);
		if (S()) Go(mo, 128, 1150);
		if (S()) Go(mo, 40, 632);
		if (S()) Go(mo, -368, 620);
		if (S()) Go(mo, -368, 584);
		// RED for the clocked door in 102: the times apart; the dead still weigh 1200, no more
		if (S()) Use(mo, 270);
		if (S()) { Check("redSwappedInto102", F(102).door == red && h.carried == clocked && !F(122).door, h.said); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("deadWeighTheSameApart", Reads(sc1, 1200) && sc1.IsOpen() && sc2.IsOpen(), ScaleInfo(sc1)); Next(); }
		if (S()) Go(mo, -368, 600);
		if (S()) Go(mo, -368, 584);
		// RED to the big run's passage; the clocked door in 105; the big one into the crush; the press
		if (S()) Through(mo, 270);
		if (S()) { Check("redToBigRunsPassage", !InThen(mo) && mo.pos.x > 560 && mo.pos.x < 1072 && mo.pos.y > -1456 && mo.pos.y < -1360, Where(mo)); Next(); }
		if (S()) Go(mo, 600, -1408);
		if (S()) Use(mo, 180);
		if (S()) { Check("clockedIn105", F(105).door == clocked && F(125).door == shadow, h.said); Next(); }
		if (S()) Through(mo, 180);
		if (S()) { Check("bigRunsPassageThen", InThen(mo) && NowY(mo) > -1456 && NowY(mo) < -1312, Where(mo)); Next(); }
		// at the lever beside the glass: it comes by scent; the gate pulled without moving
		if (S()) GoT(mo, LEVER_X, LEVER_Y);
		if (S()) { mo.angle = 60; if (LureInto(mo, BIG_ONE, 3, 1050, 784, -1170)) { came1 += lured; Next(); } }
		if (S()) Use(mo, 60);
		if (S()) Wait(100);
		if (S())
		{
			let a = OneOf(BIG_ONE);
			Check("crushGateShut", Gate(784, -1032) < 1, String.Format("gate %.1f", Gate(784, -1032)));
			Info(String.Format("the big one %s the crush when its gate came down: %s", InCrush(a) ? "was in" : "had backed out of", Where(a)));
			if (!InCrush(a)) { Bring(a, mo, 784, -1170); a.target = null; Info("put into the crush by the script"); }
			bigOne = a;
			Next();
		}
		// the press: its lever beside the gate's
		if (S()) GoT(mo, PRESS_X, LEVER_Y);
		if (S()) { press = AjarCrushPress.Find(); Use(mo, 90); }
		if (S())
		{
			First();
			if (!bigOne || press.kills > 0 || Age() > 400)
			{
				Check("pressKillsWithinFiveSeconds", bigOne && bigOne.health <= 0 && press.lastKill - press.lastPull <= 175 && press.kills == 1, String.Format("%d tics after the pull; press %s", Age(), PressInfo()));
				Next();
			}
		}
		if (S()) { First(); if (press.Up() || Age() > 500) { Check("pressGoesUpAgain", press.Up() && press.cycles == 1, PressInfo()); Next(); } }
		if (S())
		{
			let b = CrushBones();
			Check("pressedCorpseWhole", bigOne && !bigOne.bDestroyed && bigOne.health <= 0 && InCrush(bigOne) && bigOne.bDontGib, Where(bigOne));
			Check("pressedBonesForGood", b && !b.of && StepOf(b) && b.weight == 1000, b ? String.Format("(%.0f,%.0f) weight %d step %d", b.pos.x, b.pos.y, b.weight, StepOf(b) != null) : "none");
			Check("playerNotHurtByThePress", mo.health >= 100 || fought, String.Format("health %d", mo.health));
			Next();
		}
		// back NOW, the clocked door left hung in 105 (the times joined): the pressed one's bones stay
		if (S()) GoT(mo, 600, -1408);
		if (S()) Through(mo, 180);
		if (S()) { Check("backNowBigRunsPassage", !InThen(mo) && mo.pos.y > -1456 && mo.pos.y < -1360, Where(mo)); Next(); }
		if (S()) Wait(200);
		if (S())
		{
			let b = CrushBones();
			Check("pressedBonesStayWithTheDoorHung", F(105).door == clocked && b && !b.of && StepOf(b), b ? String.Format("(%.0f,%.0f)", b.pos.x, b.pos.y) : "none");
			Check("noneAfterThePress", !OneOf(BIG_ONE), Where(OneOf(BIG_ONE)));
			Next();
		}
		// out by RED; BLUE from its room (the shutters open for good)
		if (S()) Go(mo, 896, -1420);
		if (S()) Through(mo, 270);
		if (S()) { Check("redBackToKennels", !InThen(mo) && mo.pos.y > 544 && mo.pos.y < 672, Where(mo)); Next(); }
		if (S()) Go(mo, -760, 600);
		if (S()) Go(mo, -760, 520);
		if (S()) Go(mo, -760, 488);
		if (S()) Go(mo, -790, 488);
		if (S()) Go(mo, -840, 488);
		if (S()) Use(mo, 180);
		if (S()) { Check("tookBlue", h.carried == blue && F(102).door == red && F(105).door == clocked && sc2.IsOpen(), h.said .. "; " .. ScaleInfo(sc2)); Next(); }
		if (S()) Go(mo, -790, 488);
		if (S()) Go(mo, -760, 520);
		if (S()) Go(mo, -760, 600);
		if (S()) Go(mo, -368, 620);
		if (S()) Go(mo, 40, 632);
		if (S()) Go(mo, 320, 640);
		if (S()) Use(mo, 270);
		if (S()) Wait(35);
		if (S()) Go(mo, 320, 420);
		if (S()) Go(mo, 600, 440);
		if (S()) Go(mo, 720, 440);
		if (S()) Go(mo, 784, -800);
		if (S()) Go(mo, 784, -1000);
		if (S()) { Climbs(0); big = CrushBones(); Check("bigOnesBonesInTheCrush", big != null && !big.of, big ? String.Format("(%.0f,%.0f), step %d", big.pos.x, big.pos.y, StepOf(big) != null) : "none"); Next(); }
		if (S()) { if (big) Go(mo, big.pos.x, big.pos.y); else Next(); }
		if (S()) { Check("onTheBigOnesBonesWithBlue", abs(mo.pos.z - 24) < 1 && h.carried == blue, Where(mo)); Next(); }
		// to the nearer side (the arithmetic: one side is always in reach), round the end to the east ledge
		if (S()) { if (big) Go(mo, big.pos.x < 784 ? 688 : 880, big.pos.y); else Next(); }
		if (S()) { Check("upOnTheCrushsLedgeWithBlue", abs(mo.pos.z - 48) < 1 && h.carried == blue, Where(mo)); Next(); }
		if (S()) { if (big && big.pos.x < 784) Go(mo, 688, -1320); else Next(); }
		if (S()) { if (big && big.pos.x < 784) Go(mo, 880, -1320); else Next(); }
		if (S()) Go(mo, 880, -1104);
		if (S()) Use(mo, 0);
		if (S()) Wait(40);
		if (S() && BrassOpened(mo)) { Check("brassDoorOpens", CZ(920, -1104) > 48 + 64, String.Format("ceiling %.0f", CZ(920, -1104))); Next(); }
		if (S()) Go(mo, 1000, -1104);
		if (S()) Go(mo, 1168, -1104);
		if (S()) Go(mo, 1168, -1000);
		if (S()) Go(mo, 1296, -928);
		if (S()) { climb = 0; Check("inTheNightRoomWithBlue", InNightRoom(mo) && h.carried == blue && !h.wayOutBuilt, Where(mo)); Next(); }
		if (S()) Use(mo, 0);
		if (S()) { Check("blueInTheBrassFrame", F(109).door == blue && !h.carried && h.wayOutBuilt, h.said); Next(); }
		if (S())
		{
			Info(String.Format("lures that worked by themselves: %d of 3 (knight, demon, big one); demons in the pen by themselves %d of 3; guards: %d of 3 followed, %d penned by themselves; ordinary company cleared %d",
				came1, demonsCame, guardsCame, guardsPenned, cleared));
			Done();
		}
		if (S()) Push(mo, 0, 200);
	}
	AjarThenCorpse knight, big;
	Array<Actor> pen3;
	int demonsCame;
	Actor bigOne;
	AjarCrushPress press;
	const PRESS_X = 1032;      // THEN: where the player pulls the press's lever (facing 90)
	bool InBlueRoom(Actor a) { return Inside(a, -920, 440, -824, 536, false); }
	bool InNightRoom(Actor a) { return Inside(a, 1008, -1056, 1328, -800, false); }
	string PressInfo() { return press ? String.Format("pulls %d cycles %d kills %d, roof %.0f, phase %d, held %d", press.pulls, press.cycles, press.kills, press.CeilZ() - press.floorZ, press.phase, press.heldTics) : "no press"; }
	int KenGateBrought()
	{
		let it = ThinkerIterator.Create("AjarStockGate");
		AjarStockGate g;
		while (g = AjarStockGate(it.Next())) if (g.args[0] == 2321) return g.brought;
		return -1;
	}
	// shot through whatever is between (a hatch): aimed at its middle, 100 a shot, up to `most`; the shots it took
	int ShootDead(Actor mo, Actor d, int most)
	{
		int k = 0;
		for (; k < most && d && d.health > 0; k++)
		{
			Vector2 v = d.pos.xy - mo.pos.xy;
			mo.angle = VectorAngle(v.x, v.y);
			double dz = d.pos.z + d.height / 2 - (mo.pos.z + PlayerPawn(mo).AttackZOffset + mo.height / 2);
			mo.pitch = -atan2(dz, v.Length());
			mo.LineAttack(mo.angle, 4096, mo.pitch, 100, 'Hitscan', "BulletPuff");
		}
		mo.pitch = 0;
		return k;
	}
	// a door in the hands, by script (what was in them put back where the map put it)
	void InHand(AjarDoor d)
	{
		if (h.carried && h.carried != d) PutBack(h.carried);
		if (d.frame) h.carried = h.Unhang(d.frame);
		d.carried = true;
		d.Hide();
		h.carried = d;
	}
	void PutBack(AjarDoor d)
	{
		if (d.frame) h.carried = h.Unhang(d.frame);
		d.carried = false;
		d.SetOrigin(d.SpawnPoint, false);
		d.Show();
		if (h.carried == d) h.carried = null;
	}
	AjarThenCorpse StallBones()
	{
		for (int i = 0; i < th.corpses.Size(); i++)
		{
			let c = th.corpses[i];
			if (c && !c.bDestroyed && c.who is "HellKnight" && c.pos.x > 1240 && c.pos.x < 1320 && c.pos.y > 304 && c.pos.y < 496) return c;
		}
		return null;
	}
	AjarThenCorpse CrushBones()
	{
		for (int i = 0; i < th.corpses.Size(); i++)
		{
			let c = th.corpses[i];
			if (c && !c.bDestroyed && c.who is "Cyberdemon" && c.pos.x > 720 && c.pos.x < 848 && c.pos.y > -1296 && c.pos.y < -1040) return c;
		}
		return null;
	}

	// === MODE=2: the rules, posed =====================================================================
	Array<Actor> dogs;
	Actor cyber, cyber2;
	AjarThenCorpse cyberBones;
	void HangIn(int id) { if (h.carried == clocked) h.carried = null; else if (clocked.frame) return; h.Hang(clocked, F(id)); }
	void TakeDown() { if (clocked.frame) h.carried = h.Unhang(clocked.frame); }
	Actor rigged;              // what a stock rig has just brought
	bool fogSeen;
	int fogNow;
	int rigsOut;
	// what came is watched out of the throat: clear of the machine (its middle past `at`, its y NOW's, or x) in three
	// seconds, no teleport fog THEN anywhere meanwhile (NOW the ordinary ambushers arrive in theirs)
	void OutOfItsRig(string name, double at, bool alongX = false)
	{
		if (!S()) return;
		First();
		let it = ThinkerIterator.Create("TeleportFog");
		Actor f;
		while (f = Actor(it.Next())) { if (InThen(f)) { fogSeen = true; Info("teleport fog THEN at " .. Where(f)); } else fogNow++; }
		bool done = rigged && (alongX ? rigged.pos.x > at : NowY(rigged) < at);
		if (!done && Age() <= 105) return;
		Check(name, done && rigged.health > 0, String.Format("after %d tics: %s", Age(), Where(rigged)));
		rigsOut++;
		Next();
	}
	void Rules(Actor mo)
	{
		if (S()) Wait(1);
		if (S())
		{
			Check("bonesAtTheFirstTic", StandIns() == 8, String.Format("%d stand-ins", StandIns()));
			bool whole = true;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && (th.corpses[i].fading || th.corpses[i].alpha < 1)) whole = false;
			Check("bonesThereAtOnce", whole);
			cyber = OneOf(BIG_ONE);
			let b = BonesOf(cyber, false);
			let st = StepOf(b);
			Check("bigOnesBonesAStep", b && st && st.bSolid && abs(b.pos.x - 784) < 1 && abs(b.pos.y - 96) < 1, b ? String.Format("(%.0f,%.0f) step %d solid %d", b.pos.x, b.pos.y, st != null, st && st.bSolid) : "none");
			Check("scalesEmpty", sc1 && sc1.weight == 0 && sc1.IsShut() && sc2 && sc2.IsShut(), sc1 ? ScaleInfo(sc1) : "none");
			int counted = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && AjarSleepingDogs.Specimen(a) && a.bCountKill) counted++;
			Check("specimensCountForNoKill", counted == 0, String.Format("%d counted", counted));
			Check("nothingSaidYet", !Said("Not dead") && !Said("forty years") && !Said("always another"), h.said);
			Next();
		}
		if (S()) Put(mo, 320, 800, 90);
		if (S()) { HangIn(102); Next(); }
		if (S()) Wait(2);
		if (S())
		{
			Check("notDeadYet", Said("Not dead yet."), h.said);
			int leaving = 0;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && th.corpses[i].Leaving()) leaving++;
			Check("standInsFadeWhenJoined", leaving == 8, String.Format("%d fading out", leaving));
			Next();
		}
		// three demons in pen 1, shut in; the door down: 1200, both shutters
		if (S())
		{
			Of(KEN_DOGS, dogs);
			Check("threeDemons", dogs.Size() == 3);
			for (int i = 0; i < dogs.Size(); i++) { Bring(dogs[i], null, -820 + 60 * i, 780 + 50 * (i % 2)); dogs[i].target = null; }
			SetGate(21, 0);
			Next();
		}
		if (S()) Wait(40);
		if (S()) { int n = 0; for (int i = 0; i < dogs.Size(); i++) if (InPen1(dogs[i])) n++; Check("threeInPen1", n == 3, String.Format("%d", n)); TakeDown(); Next(); }
		if (S()) Wait(80);
		if (S())
		{
			Check("threeDemonsWeigh1200", Reads(sc1, 1200) && Reads(sc2, 1200), ScaleInfo(sc1) .. "; " .. ScaleInfo(sc2));
			Check("s1Open", sc1.IsOpen(), ScaleInfo(sc1));
			Check("secondShutterOpenAt1000", sc2.IsOpen(), ScaleInfo(sc2));
			Check("lainForty", Said("It has lain there for forty years."), h.said);
			Next();
		}
		// BLUE not to be had while they live: the shutter at 1000 lets the player in with the clocked door in his
		// hands, and one door is carried at a time
		if (S()) Put(mo, -840, 488, 180);
		if (S()) { h.said = ""; Use(mo, 180); }
		if (S()) { Check("blueNotToBeHadWhileTheyLive", h.carried == clocked && blue && !blue.carried && !blue.frame, h.said .. "; " .. Where(mo)); Next(); }
		if (S()) Put(mo, 320, 800, 90);
		// the door hung again: no bones; one killed in the pen through the hatch: its bones hold the scales
		if (S()) { HangIn(102); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("joinedThePenWeighsNothing", sc1.weight == 0, ScaleInfo(sc1)); Next(); }
		if (S()) { First(); if (sc2.IsShut() || Age() > 200) { Check("secondShutterShutWhileJoined", sc2.IsShut(), ScaleInfo(sc2)); Next(); } }
		if (S()) Put(mo, -760, 640 + OFF, 90);
		if (S())
		{
			let d = dogs[1];
			Vector2 v = d.pos.xy - mo.pos.xy;
			mo.angle = VectorAngle(v.x, v.y);
			double dz = d.pos.z + d.height / 2 - (mo.pos.z + PlayerPawn(mo).AttackZOffset + mo.height / 2);
			mo.pitch = -atan2(dz, v.Length());
			for (int k = 0; k < 20 && d.health > 0; k++) mo.LineAttack(mo.angle, 4096, mo.pitch, 100, 'Hitscan', "BulletPuff");
			Check("killedThroughTheHatch", d.health <= 0, String.Format("health %d at %s", d.health, Where(d)));
			Kill(d, mo);
			Next();
		}
		if (S()) Wait(80);
		if (S())
		{
			let b = BonesOf(dogs[1], true);
			Check("itsBonesForGoodInPen1", b && b.pos.x > -880 && b.pos.x < -640 && b.pos.y > 688 && b.pos.y < 944 && StandIns() == 0, b ? String.Format("(%.0f,%.0f); %d stand-ins", b.pos.x, b.pos.y, StandIns()) : "none");
			Check("holdsTheScalesWithTheDoorHung", clocked.frame == F(102) && Reads(sc1, 400) && sc1.IsOpen(), ScaleInfo(sc1));
			Check("secondShutterShutAgain", sc2.IsShut() || sc2.held, ScaleInfo(sc2));
			Next();
		}
		// the other two killed: the run's stock rig brings another
		if (S()) { Kill(dogs[0], mo); Kill(dogs[2], mo); Next(); }
		if (S())
		{
			First();
			let a = OneOf(KEN_DOGS);
			if (a || Age() > 300)
			{
				Check("aDoomGateRestocks", a && InThen(a) && a.pos.x > -112 && a.pos.x < -48 && NowY(a) > 1184 && NowY(a) < 1296 && !a.bCountKill, String.Format("after %d tics: %s", Age(), Where(a)));
				Check("alwaysAnother", Said("There is always another."), h.said);
				rigged = a;
				Next();
			}
		}
		OutOfItsRig("rig3sDemonOutOfItsThroat", 1168 - 30);
		// all three dead in the pen: 1200 for good, the second shutter open with the door hung and the hands empty
		if (S()) Wait(80);
		if (S())
		{
			Check("threeDeadOpenTheSecondShutterForGood", clocked.frame == F(102) && !h.carried && Reads(sc1, 1200) && sc2.IsOpen(), ScaleInfo(sc1) .. "; " .. ScaleInfo(sc2));
			Next();
		}
		// the big one killed where it stands: another comes; its bones in the run stay a step
		if (S()) { cyber = OneOf(BIG_ONE); Kill(cyber, mo); Next(); }
		if (S()) Wait(3);
		if (S())
		{
			cyberBones = BonesOf(cyber, true);
			let st = StepOf(cyberBones);
			Check("bigOnesBonesForGood", cyberBones && (cyberBones.pos.xy + (0, OFF) - cyber.pos.xy).Length() < 2 && st != null, cyberBones ? String.Format("(%.0f,%.0f), its body THEN at (%.0f,%.0f)", cyberBones.pos.x, cyberBones.pos.y, cyber.pos.x, cyber.pos.y - OFF) : "none");      // (by its body, which the blow throws: then.zs, KeepByBodies)
			Next();
		}
		if (S())
		{
			First();
			cyber2 = OneOf(BIG_ONE);
			if (cyber2 || Age() > 300)
			{
				Check("anotherBigOne", cyber2 && InThen(cyber2) && NowY(cyber2) > 536 && NowY(cyber2) < 664 && !cyber2.bCountKill, String.Format("after %d tics: %s", Age(), Where(cyber2)));
				rigged = cyber2;
				Next();
			}
		}
		OutOfItsRig("rig5sBigOneOutOfItsThroat", 512 - 40);
		if (S()) Wait(20);
		if (S()) { let st = StepOf(cyberBones); Check("itsBonesStayAStep", st && st.bSolid, st ? String.Format("solid %d", st.bSolid) : "none"); Next(); }
		if (S()) { TakeDown(); Next(); }
		if (S()) Wait(3);
		if (S()) { let b = BonesOf(cyber2, false); Check("theNewOnesBonesNow", b && StepOf(b) && b.pos.y > 416 && b.pos.y < 512, b ? String.Format("(%.0f,%.0f)", b.pos.x, b.pos.y) : "none"); Next(); }
		// killed in the crush: none comes
		if (S()) { Bring(cyber2, null, 784, -1168); cyber2.target = null; Next(); }
		if (S()) Wait(5);
		if (S()) { Check("secondInTheCrush", InCrush(cyber2), Where(cyber2)); Pose(mo, LEVER_X, LEVER_Y + OFF, 60); Next(); }
		if (S())
		{
			Check("glassBlocksSightBothWays", !cyber2.CheckSight(mo) && !mo.CheckSight(cyber2), String.Format("it sees him %d, he it %d", cyber2.CheckSight(mo), mo.CheckSight(cyber2)));
			// a shot of his from the lever: the glass takes it
			int h0 = cyber2.health;
			Vector2 v = cyber2.pos.xy - mo.pos.xy;
			mo.angle = VectorAngle(v.x, v.y);
			mo.LineAttack(mo.angle, 4096, 0, 100, 'Hitscan', "BulletPuff");
			Check("glassStopsShots", cyber2.health == h0, String.Format("health %d of %d", cyber2.health, h0));
			SetGate(24, 0);
			Next();
		}
		// penned alive in the crush: its bones NOW a step while the times are apart, gone when the door hangs (the
		// door hung and taken down again: a stand-in is made where its monster is when the times part)
		if (S()) Wait(40);
		if (S()) { HangIn(102); Next(); }
		if (S()) Wait(60);
		if (S()) { TakeDown(); Next(); }
		if (S()) Wait(40);
		if (S())
		{
			let b = BonesOf(cyber2, false);
			Check("crushBonesWhileApart", InCrush(cyber2) && b && StepOf(b) && b.pos.y < -1040 && !b.Leaving(), b ? String.Format("(%.0f,%.0f)", b.pos.x, b.pos.y) : "none");
			Next();
		}
		if (S()) { HangIn(102); Next(); }
		if (S()) Wait(60);
		if (S())
		{
			let b = BonesOf(cyber2, false);
			Check("crushBonesGoneWhenTheDoorHangs", !b || b.Leaving(), b ? String.Format("(%.0f,%.0f) leaving %d", b.pos.x, b.pos.y, b.Leaving()) : "none");
			Next();
		}
		// ... unless pressed: the press, from its lever; a second pull while it moves does nothing
		if (S()) { press = AjarCrushPress.Find(); Check("pressUpAtFirst", press && press.Up() && press.pulls == 0, PressInfo()); Put(mo, PRESS_X, LEVER_Y + OFF, 90); }
		if (S()) { h.said = ""; Use(mo, 90); }
		if (S()) Wait(10);
		if (S()) Use(mo, 90);
		if (S())
		{
			First();
			if (press.kills > 0 || Age() > 400)
			{
				Check("pressKillsWhatIsPenned", cyber2.health <= 0 && press.kills == 1 && press.lastKill - press.lastPull <= 175, PressInfo() .. String.Format("; killed %d tics after the pull", press.lastKill - press.lastPull));
				Check("pressSaysSo", Said("The roof of the crush comes down."), h.said);
				Next();
			}
		}
		if (S()) { First(); if (press.Up() || Age() > 500) { Check("pressGoesUpAgainOnce", press.Up() && press.cycles == 1 && press.pulls == 2, PressInfo()); Next(); } }
		if (S()) Wait(300);
		if (S())
		{
			let b = BonesOf(cyber2, true);
			Check("noneAfterThePress", !OneOf(BIG_ONE), Where(OneOf(BIG_ONE)));
			Check("pressedNotGibbed", !cyber2.bDestroyed && cyber2.bDontGib && InCrush(cyber2), Where(cyber2));
			Check("pressedBonesStayWithTheDoorHung", clocked.frame == F(102) && b && StepOf(b) && b.pos.y < -1040 && b.weight == 1000, b ? String.Format("(%.0f,%.0f) weight %d", b.pos.x, b.pos.y, b.weight) : "none");
			Next();
		}
		if (S()) { TakeDown(); Next(); }
		if (S()) Wait(20);
		if (S())
		{
			int n = 0;
			for (int i = 0; i < th.corpses.Size(); i++) if (th.corpses[i] && !th.corpses[i].bDestroyed && th.corpses[i].who == cyber2 && !th.corpses[i].Leaving()) n++;
			Check("pressedBonesOnceApart", n == 1 && BonesOf(cyber2, true), String.Format("%d", n));
			Next();
		}
		// the press never comes down on the player: he stands in the crush, it waits; he steps out, it comes
		if (S()) Put(mo, 784, -1120 + OFF, 270);
		if (S()) { press.Activate(mo); Next(); }
		if (S()) Wait(70);
		if (S())
		{
			Check("pressWaitsForThePlayer", press.CeilZ() - press.floorZ > 159 && press.heldTics >= 60 && mo.health >= 100, PressInfo());
			Pose(mo, PRESS_X, LEVER_Y + OFF, 90);
			Next();
		}
		if (S()) { First(); if (press.Up() && press.cycles == 2 || Age() > 500) { Check("pressComesOnceHeIsOut", press.cycles == 2, PressInfo()); Next(); } }
		// the brass frame takes any door (since 2026-12-10; BLUE alone until then): RED hangs there and makes no way out,
		// BLUE swapped in for it makes it; both put back by script; the clocked door is still refused (109 has no other
		// time)
		if (S()) { InHand(red); Put(mo, 1296, -928, 0); }
		if (S()) { h.said = ""; Use(mo, 0); }
		if (S()) { Check("brassFrameTakesRedNoWayOut", !h.carried && F(109).door == red && !h.wayOutBuilt, h.said); Next(); }
		if (S()) Wait(5);                       // (use let go first: a press held on is no new press)
		if (S()) { InHand(blue); h.said = ""; Use(mo, 0); }
		if (S()) { Check("blueSwappedInForRedTheWayOut", F(109).door == blue && h.carried == red && h.wayOutBuilt, h.said); Next(); }
		if (S()) { PutBack(red); PutBack(blue); Next(); }
		if (S()) { Check("brassFrameEmptyAgain", !F(109).door && !h.carried && !h.wayOutBuilt, h.said); Next(); }
		if (S()) { InHand(clocked); h.said = ""; Use(mo, 0); }
		if (S()) { Check("brassFrameRefusesTheClockedDoor", h.carried == clocked && !F(109).door && !h.wayOutBuilt, h.said); Next(); }
		// the old door rule is on: RED hung THEN in 122 (102 empty) is an old RED NOW in 102, rusted there
		if (S()) { InHand(red); h.carried = null; h.Hang(red, F(122)); Next(); }
		if (S()) Wait(5);
		if (S())
		{
			let o = F(102).door;
			Check("redHungThenIsAnOldRedNow", F(122).door == red && o && o.IsOld() && o.oldOf == red, o ? String.Format("102: %s old %d", o.Label(), o.IsOld()) : "102 empty");
			Put(mo, -368, 584, 270);
		}
		if (S()) { h.said = ""; Use(mo, 270); }
		if (S()) { Check("oldRedRustedNow", !h.carried && F(102).door && F(102).door.IsOld(), h.said); Next(); }
		// the brass door shut, the player in the passage east of it with keys 1 and 2: USE opens it from inside
		// (2026-11-28: it did not, as MAP24's did not)
		if (S()) { mo.GiveInventory("AjarKey1", 1); mo.GiveInventory("AjarKey2", 1); Put(mo, 960, -1104, 180); }
		if (S()) { Check("brassDoorShut", CZ(920, -1104) == 48, String.Format("ceiling %.0f", CZ(920, -1104))); Next(); }
		if (S()) Wait(35);                  // the key let go: USE a few tics after the last press is still held (usedown)
		if (S()) { Check("brassDoorUseKeyUp", !mo.player.usedown, Where(mo)); Use(mo, 180); }
		if (S()) Wait(40);
		if (S()) { Check("brassDoorOpensFromInside", CZ(920, -1104) > 48 + 64, String.Format("ceiling %.0f", CZ(920, -1104))); Next(); }
		// the stalls' run emptied: rig 4 brings a knight, and it walks out (it looks east: its x)
		if (S()) { Of(STALL_DOGS, dogs); for (int i = 0; i < dogs.Size(); i++) Kill(dogs[i], mo); Next(); }
		if (S())
		{
			First();
			rigged = OneOf(STALL_DOGS);
			if (rigged || Age() > 300)
			{
				Check("rig4RestocksTheStalls", rigged && InThen(rigged) && rigged.pos.x > 1072 && rigged.pos.x < 1176 && abs(NowY(rigged) - 1472) < 1 && !rigged.bCountKill, String.Format("after %d tics: %s", Age(), Where(rigged)));
				Next();
			}
		}
		OutOfItsRig("rig4sKnightOutOfItsThroat", 1200 + 24, true);
		if (S()) { Check("noTeleportFogFromTheRigs", !fogSeen, String.Format("%d walks watched; NOW, the ambushers' own: seen in %d looks", rigsOut, fogNow)); Done(); }
	}

	// === MODE=3: measurements ==========================================================================
	int trial, entered3, sumTics, dmgHatch, dmgPier, left3, shut3, seen3, sightTics;
	Actor sub;
	string results;
	void Setup3(Actor mo)
	{
		let it = ThinkerIterator.Create("AjarStockGate");
		Array<Actor> g;
		Actor a;
		while (a = Actor(it.Next())) g.Push(a);
		for (int i = 0; i < g.Size(); i++) g[i].Destroy();
		ClearOrdinary();
		Info(String.Format("MODE 3: the stock rigs taken away (%d), ordinary company cleared", g.Size()));
	}
	void Heal(Actor mo) { mo.health = 100000; mo.player.health = 100000; }
	int Hurt(Actor mo) { return 100000 - mo.health; }
	void Clear(class<Actor> cls) { Array<Actor> l; let it = ThinkerIterator.Create(cls); Actor a; while (a = Actor(it.Next())) if (a.GetClass() == cls) l.Push(a); for (int i = 0; i < l.Size(); i++) l[i].Destroy(); }
	Actor Spawn3(class<Actor> cls, double x, double y, bool then, int tid)
	{
		if (then) y += OFF;
		let a = Actor.Spawn(cls, (x, y, FZ(x, y)));
		if (a) { a.ChangeTid(tid); a.ClearCounters(); a.bAmbush = false; }
		return a;
	}

	void Measure(Actor mo)
	{
		// H (first, while the stock rigs stand): three demons penned in pen 1 and shot dead through its hatch with
		// the door hung: what the scales read for good; the kennels' stock rig brings another: can it get at the
		// player, at the hatch and by the turnstile?
		if (S())
		{
			ClearOrdinary();
			Heal(mo);
			HangIn(102);
			Of(KEN_DOGS, pen3);
			for (int i = 0; i < pen3.Size(); i++) { Bring(pen3[i], null, -820 + 60 * i, 760 + 70 * (i % 2)); pen3[i].target = null; }
			SetGate(21, 0);
			Pose(mo, -760, 655 + OFF, 90);
			Next();
		}
		if (S()) Wait(20);
		if (S())
		{
			int shots = 0, scripted = 0;
			for (int i = 0; i < pen3.Size(); i++) { shots += ShootDead(mo, pen3[i], 40); if (pen3[i] && pen3[i].health > 0) { Kill(pen3[i], mo); scripted++; } }
			Info(String.Format("H: %d demons in pen 1 shot through its hatch: %d shots of 100; %d killed by the script", pen3.Size(), shots, scripted));
			Next();
		}
		if (S()) Wait(80);
		if (S())
		{
			int n = 0;
			for (int i = 0; i < pen3.Size(); i++) { let b = BonesOf(pen3[i], true); if (b && b.pos.x > -880 && b.pos.x < -640 && b.pos.y > 688 && b.pos.y < 944) n++; }
			Info(String.Format("H: three dead in pen 1, the door hung, the hands empty: %d bones for good in the pen; S1 %s; the second shutter (1000): %s", n, ScaleInfo(sc1), sc2.IsOpen() ? "open" : "shut"));
			Next();
		}
		if (S())
		{
			First();
			newDog = OneOf(KEN_DOGS);
			if (newDog || Age() > 600)
			{
				Info(String.Format("H: the kennels' stock rig after the three: %s after %d tics", newDog ? "another demon at " .. Where(newDog) : "nothing", Age()));
				if (newDog) Wake(newDog, mo);
				closest = 1e9;
				Next();
			}
		}
		for (int spot = 0; spot < 2; spot++)
		{
			if (S())
			{
				if (First()) { Heal(mo); if (spot == 0) Pose(mo, -760, 655 + OFF, 90); else Pose(mo, -984, 1088 + OFF, 0); if (newDog) Wake(newDog, mo); closest = 1e9; }
				if (newDog && newDog.health > 0) closest = min(closest, (newDog.pos.xy - mo.pos.xy).Length());
				if (Age() >= 525)
				{
					Info(String.Format("H: the new demon, woken, the player %s for 525 tics: hurt %d; it came within %.0f; it is at %s", spot == 0 ? "at pen 1's hatch" : "by the run's turnstile, in the passage", Hurt(mo), closest, Where(newDog)));
					Next();
				}
			}
		}
		if (S()) { if (newDog) newDog.Destroy(); TakeDown(); Next(); }
		if (S()) { Setup3(mo); Next(); }
		// A: a knight in the run, the player at the stall's hatch: does it come into the stall, how fast; then the
		// player steps to the lever and pulls it: is it shut in?
		if (S()) { trial = entered3 = sumTics = shut3 = 0; Next(); }
		if (S())
		{
			if (First())
			{
				Clear("HellKnight");
				SetGate(22, 1);
				Pose(mo, 1280, 250 + OFF, 90);
				Heal(mo);
				sub = Spawn3("HellKnight", 1184 + (trial * 37) % 192, 900 + (trial * 113) % 560, true, STALL_DOGS);
				Wake(sub, mo);
			}
			bool inside = InStall(sub);
			if (inside || Age() >= 525)
			{
				if (inside) { entered3++; sumTics += Age(); }
				Info(String.Format("knight trial %d: %s after %d tics; at %s; the player hurt %d", trial, inside ? "in the stall" : "NOT in", Age(), Where(sub), Hurt(mo)));
				Next();
			}
		}
		if (S()) GoT(mo, 1360, 250);
		if (S()) Use(mo, 90);
		if (S())
		{
			First();
			if (Age() >= 100)
			{
				bool shut = Gate(1280, 504) < 1 && InStall(sub);
				if (shut) shut3++;
				Info(String.Format("knight trial %d: the lever pulled; %s; it at %s", trial, shut ? "shut in" : "NOT shut in", Where(sub)));
				if (++trial < 10) { step -= 3; entered = false; } else Next();
			}
		}
		if (S()) { results = String.Format("knight into the stall: %d of 10, %d tics on average; shut in by the lever after: %d of 10", entered3, entered3 ? sumTics / entered3 : 0, shut3); Info(results); Next(); }
		// B: the big one in its run, a fresh one (asleep, as a stock rig brings it); the player stands at the lever
		// beside the crush's glass THEN and does not move: the level's handler wakes it by scent; does it come into
		// the crush, how fast, does it ever see him (CheckSight, either way through the glass), is he hurt; the
		// lever pulled from where he stands: is it shut in?
		if (S()) { trial = entered3 = sumTics = dmgHatch = shut3 = seen3 = 0; Next(); }
		if (S())
		{
			if (First())
			{
				Clear("Cyberdemon");
				SetGate(24, 1);
				Pose(mo, LEVER_X, LEVER_Y + OFF, 60);
				Heal(mo);
				sub = Spawn3("Cyberdemon", 700 + (trial * 41) % 168, -500 + (trial * 157) % 900, true, BIG_ONE);
				sub.bAmbush = true;
				sub.angle = 90 + (trial * 67) % 180;
				sightTics = 0;
			}
			if (sub.CheckSight(mo) || mo.CheckSight(sub)) sightTics++;
			bool inside = InCrush(sub) && NowY(sub) < -1150;
			if (inside || Age() >= 700)
			{
				if (inside) { entered3++; sumTics += Age(); }
				Info(String.Format("big one trial %d: %s after %d tics; at %s; target %s", trial, inside ? "deep in the crush" : "NOT in", Age(), Where(sub), sub.target == mo ? "the player" : "none"));
				mo.angle = 60; mo.pitch = 0;
				PressUse(mo);
				Next();
			}
		}
		if (S())
		{
			First();
			if (sub.CheckSight(mo) || mo.CheckSight(sub)) sightTics++;
			if (Age() >= 100)
			{
				bool shut = Gate(784, -1032) < 1 && InCrush(sub);
				if (shut) shut3++;
				if (sightTics) seen3++;
				dmgHatch += Hurt(mo);
				Info(String.Format("big one trial %d: the lever pulled from where he stood: %s; it at %s; sight %d tics; the player hurt %d, at %s",
					trial, shut ? "shut in" : "NOT shut in", Where(sub), sightTics, Hurt(mo), Where(mo)));
				if (++trial < 10) { step -= 1; entered = false; } else Next();
			}
		}
		if (S()) { Info(String.Format("big one by scent into the crush: %d of 10, %d tics on average; shut in from the lever: %d of 10; trials with any sight: %d; the player hurt %d in all", entered3, entered3 ? sumTics / entered3 : 0, shut3, seen3, dmgHatch)); Next(); }
		// C: left with its gate open, the player NOW: does it leave the pen's end of the run?
		if (S()) { trial = left3 = 0; Next(); }
		if (S())
		{
			if (First())
			{
				Clear("HellKnight"); Clear("Cyberdemon");
				bool big3 = trial >= 10;
				SetGate(22, 1); SetGate(24, 1);
				if (big3) { sub = Spawn3("Cyberdemon", 784, -1170, true, BIG_ONE); Pose(mo, 700, -1408, 0); }
				else { sub = Spawn3("HellKnight", 1270 + (trial % 3) * 10, 380 + (trial % 4) * 25, true, STALL_DOGS); Pose(mo, 1300, 192, 0); }
				Heal(mo);
				Wake(sub, mo);
				leftAt = -1;
			}
			bool big3 = trial >= 10;
			bool gone = big3 ? NowY(sub) > -896 : NowY(sub) > 640;
			if (gone && leftAt < 0) leftAt = Age();
			if (Age() >= 350)
			{
				if (leftAt >= 0) left3++;
				Info(String.Format("%s trial %d, gate open, the player NOW: %s; at %s after 350 tics", big3 ? "big one" : "knight", trial, leftAt >= 0 ? String.Format("left the end of its run after %d tics", leftAt) : "stayed at the end of its run", Where(sub)));
				trial++;
				if (trial == 10) { Info(String.Format("knights that left: %d of 10", left3)); left3 = 0; }
				if (trial < 15) entered = false; else { Info(String.Format("big ones that left: %d of 5", left3)); Next(); }
			}
		}
		// D: a real lead of the guards through the clocked door in 104
		if (S()) { Clear("HellKnight"); Clear("Cyberdemon"); trial = guardsCame = 0; HangIn(104); Next(); }
		if (S())
		{
			if (First())
			{
				Clear("BaronOfHell"); Clear("Archvile");
				Pose(mo, 60, 1376, 0);
				Heal(mo);
				g3.Clear();
				g3.Push(Spawn3("BaronOfHell", 600, 1328, false, GUARDS));
				g3.Push(Spawn3("BaronOfHell", 600, 1424, false, GUARDS));
				g3.Push(Spawn3("Archvile", 760, 1376, false, GUARDS));
				for (int i = 0; i < 3; i++) { g3[i].angle = 180; Wake(g3[i], mo); }
			}
			if (Age() == 50) { pushAngle = 180; pushing = true; last = mo.pos.xy; }
			if (pushing && (mo.pos.xy - last).Length() > 100) { pushing = false; Keys(); Pose(mo, 208, 1440 + OFF, 180); crossedAt = Age(); }
			if (pushing) last = mo.pos.xy;
			if (First3()) { came3[0] = came3[1] = came3[2] = -1; }
			for (int i = 0; i < 3; i++) if (came3[i] < 0 && g3[i] && InThen(g3[i])) came3[i] = Age();
			if (Age() >= 50 + 525)
			{
				pushing = false; Keys();
				int n = 0;
				for (int i = 0; i < 3; i++) if (g3[i] && g3[i].health > 0 && InThen(g3[i])) n++;
				guardsCame += n;
				Info(String.Format("guards trial %d: %d of 3 followed through the clocked door in 525 tics (the player through at +%d, then posed at the turnstile's mouth; %s); first THEN at +%d +%d +%d",
					trial, n, crossedAt, Where(mo), came3[0], came3[1], came3[2]));
				if (++trial < 10) entered = false; else Next();
			}
		}
		if (S()) { Info(String.Format("guards that followed: %d of 30 in 10 trials", guardsCame)); Next(); }
		// G: a demon alive in pen 1, its gate shut, woken, the player at the hatch (3 trials of 350 tics): does
		// it reach him through it, what does it cost him?
		if (S()) { Clear("Demon"); trial = 0; dmgHatch = 0; SetGate(21, 0); Next(); }
		if (S())
		{
			if (First())
			{
				Clear("Demon");
				Pose(mo, -760, 655 + OFF, 90);
				Heal(mo);
				sub = Spawn3("Demon", -840 + (trial * 41) % 160, 720 + (trial * 67) % 200, true, KEN_DOGS);
				Wake(sub, mo);
				closest = 1e9;
			}
			if (sub && sub.health > 0) closest = min(closest, (sub.pos.xy - mo.pos.xy).Length());
			if (Age() >= 350)
			{
				dmgHatch += Hurt(mo);
				Info(String.Format("G: demon trial %d: the player at the hatch hurt %d; it came within %.0f (its radius 30, his 16); it ends %s", trial, Hurt(mo), closest, Where(sub)));
				if (++trial < 3) entered = false; else Next();
			}
		}
		if (S()) { Info(String.Format("G: a demon at pen 1's hatch: the player hurt %d in all, 3 trials of 350 tics", dmgHatch)); Clear("Demon"); Next(); }
		// E: the press: a fresh big one in the crush (its gate shut), woken; the press's lever pulled from where it
		// stands; how long it takes to kill, where it dies; then NOW: up its bones, and from them to the nearer ledge
		if (S()) { Clear("Cyberdemon"); ClearCrushBones(); trial = sumTics = 0; reached = 0; press = AjarCrushPress.Find(); SetGate(24, 0); Next(); }
		if (S())
		{
			if (First())
			{
				Heal(mo);
				Pose(mo, PRESS_X, LEVER_Y + OFF, 90);
				sub = Spawn3("Cyberdemon", 760 + 48 * (trial % 2), -1250 + 80 * (trial / 2), true, BIG_ONE);
				Wake(sub, mo);
				c0 = press.cycles;
				k0 = press.kills;
			}
			if (Age() >= 15) Next();
		}
		if (S()) Use(mo, 90);
		if (S())
		{
			First();
			if (press.kills > k0 || Age() > 600)
			{
				int k = press.kills > k0 ? press.lastKill - press.lastPull : -1;
				if (k >= 0) sumTics += k;
				diedAt = sub.pos.xy;
				Info(String.Format("E: press trial %d: the big one from (%.0f,%.0f) %s; it died at (%.0f,%.0f); the player hurt %d",
					trial, 760 + 48 * (trial % 2), -1250 + 80 * (trial / 2), k >= 0 ? String.Format("killed %d tics after the pull", k) : "NOT killed in 600 tics", diedAt.x, NowY(sub), Hurt(mo)));
				Next();
			}
		}
		if (S()) { First(); if (press.cycles > c0 || Age() > 600) { Info(String.Format("E: the press up again %d tics after the kill; %s", Age(), PressInfo())); Next(); } }
		if (S())
		{
			let b = BonesOf(sub, true);
			if (b) { bonesAt = b.pos.xy; Info(String.Format("E: its bones NOW at (%.0f,%.0f), radius %.0f, weight %d, a step %d", b.pos.x, b.pos.y, b.bodyRadius, b.weight, StepOf(b) != null)); }
			else { bonesAt = (784, -1170); Info("E: NO bones for good"); }
			Pose(mo, 784, -1000, 270);
			Next();
		}
		if (S()) Go(mo, bonesAt.x, bonesAt.y);
		if (S()) { onStep = abs(mo.pos.z - 24) < 1; Next(); }
		if (S()) Go(mo, bonesAt.x < 784 ? 688 : 880, bonesAt.y);
		if (S())
		{
			bool up = abs(mo.pos.z - 48) < 1;
			if (onStep && up) reached++;
			Info(String.Format("E: press trial %d: on the bones %d, up on the %s ledge %d (%s)", trial, onStep, bonesAt.x < 784 ? "west" : "east", up, Where(mo)));
			Clear("Cyberdemon");
			ClearCrushBones();
			if (++trial < 6) { step -= 8; entered = false; } else Next();
		}
		if (S()) { Info(String.Format("E: the press killed in %d tics on average after the pull; from its bones the ledge reached %d of 6", sumTics / 6, reached)); Next(); }
		if (S()) Done();
	}
	int leftAt, crossedAt;
	Actor newDog;
	double closest;
	int c0, k0, reached;
	bool onStep;
	Vector2 diedAt, bonesAt;
	// the big ones' bones in the crush, and their steps, gone (the trials of E one after another)
	void ClearCrushBones()
	{
		for (int i = th.corpses.Size() - 1; i >= 0; i--)
		{
			let c = th.corpses[i];
			if (c && !c.bDestroyed && c.pos.x > 690 && c.pos.x < 880 && c.pos.y > -1300 && c.pos.y < -1030) { th.Forget(c); c.Destroy(); }
		}
	}
	Array<Actor> g3;
	int came3[3];
	int g3trial;
	bool First3() { if (g3trial != trial + 1) { g3trial = trial + 1; return true; } return false; }

	// === MODE=6: the row and the round (PLAN.md, "MAP23 "Sleeping Dogs": the third version, as decided") ========
	const TENANT2 = 2315;
	const TENANT3 = 2316;
	const ROWY = 816;
	static const int PMID[] = { -760, -488, -216 };
	Actor t2, t3, tDead, tLeft, tKiller;
	bool fighting;
	int fightTic, firstDeathAt, fightStart, dogsDead, scriptKilled;
	int tDmg[4];               // damage: 0 t2 by t3, 1 t3 by t2, 2 the player by t2, 3 the player by t3
	Actor lastT2, lastT3;
	string m6log;
	int cells0;
	bool InPen(Actor a, int n, bool then) { return Inside(a, PMID[n] - 120, 688, PMID[n] + 120, 944, then); }
	int PenOf(Actor a) { for (int n = 0; n < 3; n++) if (InPen(a, n, true)) return n + 1; return 0; }
	// asleep: still in its spawn state (Doom's A_Look sets an ambusher's target to the noise's maker before it asks
	// whether it sees him, so a target alone says nothing)
	bool Asleep(Actor a) { return a && a.health > 0 && a.InStateSequence(a.CurState, a.SpawnState); }
	string Tenant(Actor a) { return !a ? "none" : a == t2 ? "pen 2's " .. a.GetClassName() : a == t3 ? "pen 3's " .. a.GetClassName() : "" .. a.GetClassName(); }
	string WhoM6(Actor a) { return !a ? "none" : a.player ? "the player" : (a == t2 || a == t3) ? Tenant(a) : a.tid == KEN_DOGS ? "a demon" : "" .. a.GetClassName(); }
	AjarPenLever LeverOf(int n) { let it = level.CreateActorIterator(n == 2 ? 2317 : 2318, "AjarPenLever"); return AjarPenLever(it.Next()); }
	int CauseSetting(int tid) { let c = th.FindCause(tid); return c ? c.setting : -1; }
	// a USE at a pen's lever (n 2 or 3), from the passage facing it
	void AtLever(Actor mo, int n) { Pose(mo, PMID[n - 1] + 80, 640 + OFF, 90); }
	void ShootAt(Actor mo, Actor d)
	{
		Vector2 v = d.pos.xy - mo.pos.xy;
		mo.angle = VectorAngle(v.x, v.y);
		double dz = d.pos.z + d.height / 2 - (mo.pos.z + PlayerPawn(mo).AttackZOffset + mo.height / 2);
		mo.pitch = -atan2(dz, v.Length());
		mo.LineAttack(mo.angle, 4096, mo.pitch, 100, 'Hitscan', "BulletPuff");
		mo.pitch = 0;
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (m8on) { M8Damaged(e); return; }
		if (!fighting || !e.thing) return;
		let src = e.damageSource;
		if (e.thing == t2 && src == t3) tDmg[0] += e.damage;
		else if (e.thing == t3 && src == t2) tDmg[1] += e.damage;
		else if (e.thing.player && src == t2) tDmg[2] += e.damage;
		else if (e.thing.player && src == t3) tDmg[3] += e.damage;
		if ((e.thing == t2 && src == t3 || e.thing == t3 && src == t2) && !(tDmg[0] + tDmg[1] - e.damage))
			Info(String.Format("m6 t+%d the fight starts: %s hit by %s (%d)", fightTic, Tenant(e.thing), Tenant(src), e.damage));
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (m8on) { M8Died(e); return; }
		if (!fighting || !e.thing || !e.thing.bIsMonster) return;
		let a = e.thing;
		if (a.tid == KEN_DOGS) dogsDead++;
		Info(String.Format("m6 t+%d %s died at %s (killed by %s)%s", fightTic, WhoM6(a), Where(a), WhoM6(e.inflictor),
			a.tid == KEN_DOGS ? String.Format(", in pen %d; %d demons dead", PenOf(a), dogsDead) : ""));
		if ((a == t2 || a == t3) && !tDead) { tDead = a; tLeft = a == t2 ? t3 : t2; firstDeathAt = fightTic; tKiller = e.inflictor && e.inflictor.bMissile ? e.inflictor.target : e.inflictor; }
	}

	// === MODE=8: the row's fights (the kennel lab's part D, in the map) =========================================
	bool m8on, m8hang, m8own, m8trace;
	int m8fights, m8tics, m8n, m8t, m8deadWho, m8deadAt, m8end;
	Actor kx, ky;                   // X the mancubus (pen 2), Y the knight (pen 3)
	Array<Actor> kd;                // the demons in pen 1
	Array<int> dAt;                 // ... their deaths (tics from the noise; -1 alive)
	Array<Actor> kxShots;           // X's missiles, each counted once
	Array<int> kxEnd;               // ... where it ended: -1 not yet, 0 Y, 1 a demon, 2 the player, 3 elsewhere
	Array<Actor> mine;              // everything a fight spawned
	Vector3 m8hold;
	int m8pd[3], m8dmgXbyY, m8dmgYbyX, m8yShots, m8yOnDemons;
	string m8order;
	Array<Actor> ownDogs;
	int M8Cvar(string n, int d) { let c = CVar.FindCVar(n); return c && c.GetString() != "" ? c.GetString().ToInt() : d; }
	int M8Role(Actor a) { if (!a) return -1; if (a == kx) return 0; if (a == ky) return 1; if (kd.Find(a) != kd.Size()) return 2; if (a.player) return 3; return -1; }
	string M8Who(Actor a)
	{
		if (!a) return "none";
		if (a.player) return "player";
		if (a == kx) return "X";
		if (a == ky) return "Y";
		int n = kd.Find(a);
		if (n != kd.Size()) return String.Format("D%d", n + 1);
		if (a.bMissile && a.target) return M8Who(a.target) .. "'s " .. a.GetClassName();
		return a.GetClassName();
	}
	void M8Damaged(WorldEvent e)
	{
		int src = M8Role(e.damageSource), vic = M8Role(e.thing);
		if (vic == 3 && src >= 0 && src <= 2) m8pd[src] += e.damage;
		if (vic == 0 && src == 1) m8dmgXbyY += e.damage;
		if (vic == 1 && src == 0) m8dmgYbyX += e.damage;
		if (src == 1 && vic == 2) m8yOnDemons++;
		if (src == 0 && e.inflictor && e.inflictor != e.damageSource)
		{
			int i = kxShots.Find(e.inflictor);
			if (i == kxShots.Size()) { kxShots.Push(e.inflictor); kxEnd.Push(-1); }
			if (kxEnd[i] < 0) kxEnd[i] = vic == 1 ? 0 : vic == 2 ? 1 : vic == 3 ? 2 : 3;
		}
	}
	void M8Died(WorldEvent e)
	{
		int r = M8Role(e.thing);
		if (r < 0) return;
		Info(String.Format("m8 fight %d t%+d %s died at %s (by %s)", m8n + 1, m8t, M8Who(e.thing), Where(e.thing), M8Who(e.inflictor)));
		if (r == 0 || r == 1) { if (!m8deadWho) { m8deadWho = r + 1; m8deadAt = m8t; } m8order = m8order .. (r == 0 ? " X" : " Y"); }
		if (r == 2) { int n = kd.Find(e.thing); dAt[n] = m8t; m8order = m8order .. String.Format(" D%d", n + 1); }
	}
	int M8DogsAlive() { int n = 0; for (int i = 0; i < kd.Size(); i++) if (kd[i] && kd[i].health > 0) n++; return n; }
	void M8Clean()
	{
		for (int i = 0; i < mine.Size(); i++)
		{
			let a = mine[i];
			if (!a) continue;
			for (int k = th.corpses.Size() - 1; k >= 0; k--)
			{
				let c = th.corpses[k];
				if (c && (c.who == a || c.of == a)) { th.Forget(c); c.Destroy(); }
			}
			a.Destroy();
		}
		mine.Clear();
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> gone;
		while (a = Actor(it.Next())) if (a.bMissile) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) if (gone[i]) gone[i].Destroy();
	}
	Actor M8Spawn(class<Actor> cls, double x, double y)
	{
		let a = Actor.Spawn(cls, (x, y + OFF, FZ(x, y + OFF)));
		if (a) { a.angle = 0; mine.Push(a); }
		return a;
	}
	void M8Sample(Actor mo)
	{
		string s = String.Format("m8 fight %d t%+d", m8n + 1, m8t);
		if (kx && kx.health > 0)
			s = s .. String.Format(" X %d at (%.0f,%.0f) after %s sees him %d state %s;", kx.health, kx.pos.x, NowY(kx), M8Who(kx.target), kx.CheckSight(mo),
				kx.InStateSequence(kx.CurState, kx.MissileState) ? "missile" : kx.InStateSequence(kx.CurState, kx.SeeState) ? "see" : kx.InStateSequence(kx.CurState, kx.SpawnState) ? "spawn" : "other");
		if (ky && ky.health > 0) s = s .. String.Format(" Y %d at (%.0f,%.0f) after %s;", ky.health, ky.pos.x, NowY(ky), M8Who(ky.target));
		for (int i = 0; i < kd.Size(); i++)
			if (kd[i] && kd[i].health > 0) s = s .. String.Format(" D%d %d at (%.0f,%.0f) after %s sees him %d;", i + 1, kd[i].health, kd[i].pos.x, NowY(kd[i]), M8Who(kd[i].target), kd[i].CheckSight(mo));
		s = s .. String.Format(" times %s", th.Linked() ? "joined" : "apart");
		Info(s);
	}
	void Fights(Actor mo)
	{
		if (S())
		{
			m8fights = M8Cvar("ajar_m8fights", 10);
			m8tics = M8Cvar("ajar_m8tics", 4200);
			m8hang = M8Cvar("ajar_m8hang", 1) != 0;
			m8own = M8Cvar("ajar_m8own", 1) != 0;
			m8trace = M8Cvar("ajar_m8trace", 0) != 0;
			let it = ThinkerIterator.Create("AjarStockGate");
			AjarStockGate g;
			while (g = AjarStockGate(it.Next())) if (g.args[0] == 2321) { g.Destroy(); break; }
			Of(KEN_DOGS, ownDogs);
			SetGate(21, 0);
			if (m8hang) HangIn(101);
			mo.player.cheats &= ~CF_GODMODE;
			mo.bDontThrust = true;
			m8on = true;
			Info(String.Format("m8: %d fights of %d tics; the door %s; %s tenants and demons; kennel demons in the map %d", m8fights, m8tics,
				m8hang ? "hung in 101 (times joined)" : "carried (times apart)", m8own ? "the map's own" : "new", ownDogs.Size()));
			Next();
		}
		if (S()) { Info(String.Format("m8: the times %s; the clocked door %s", th.Linked() ? "joined" : "apart", clocked.frame ? "hung" : h.carried == clocked ? "carried" : "elsewhere")); Next(); }
		if (S())
		{
			if (First())
			{
				M8Clean();
				kd.Clear(); dAt.Clear(); kxShots.Clear(); kxEnd.Clear();
				m8deadWho = 0; m8deadAt = -1; m8order = ""; m8pd[0] = m8pd[1] = m8pd[2] = 0; m8dmgXbyY = m8dmgYbyX = m8yShots = m8yOnDemons = 0;
				Pose(mo, -944, ROWY + OFF, 0);
				m8hold = mo.pos;
				mo.health = 100000; mo.player.health = 100000;
				static const int DX[] = { -824, -752, -688 };
				static const int DY[] = { 880, 752, 880 };
				if (m8own && m8n == 0)
				{
					kx = t2 = OneOf(TENANT2);
					ky = t3 = OneOf(TENANT3);
					for (int i = 0; i < 3 && i < ownDogs.Size(); i++)
					{
						let d = ownDogs[i];
						Bring(d, null, DX[i], DY[i]); d.target = null; d.bAmbush = true; d.SetState(d.SpawnState);
						kd.Push(d); dAt.Push(-1);
					}
				}
				else
				{
					kx = M8Spawn("Fatso", PMID[1], ROWY); kx.bAmbush = true;
					ky = M8Spawn("HellKnight", PMID[2], ROWY); ky.bAmbush = true;
					for (int i = 0; i < 3; i++) { let d = M8Spawn("Demon", DX[i], DY[i]); d.bAmbush = m8own; kd.Push(d); dAt.Push(-1); }
				}
			}
			m8t = Age() - 35;
			if ((mo.pos - m8hold).Length() > 0.5) mo.SetOrigin(m8hold, false);
			mo.vel = (0, 0, 0);
			if (m8t == 0)
			{
				mo.SoundAlert(mo);
				for (int i = 0; i < kd.Size(); i++) Wake(kd[i], mo);
			}
			// X's missiles, each counted once
			if (m8t >= 0)
			{
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next()))
				{
					if (!a.bMissile || !a.target) continue;
					if (a.target == kx && kxShots.Find(a) == kxShots.Size()) { kxShots.Push(a); kxEnd.Push(-1); }
					if (a.target == ky && mine.Find(a) == mine.Size()) { mine.Push(a); m8yShots++; }
				}
			}
			if (m8trace && m8t >= 0 && m8t % 35 == 0) M8Sample(mo);
			int lastDog = -1;
			for (int i = 0; i < dAt.Size(); i++) lastDog = max(lastDog, dAt[i]);
			bool over = (M8DogsAlive() == 0 && m8deadWho && m8t >= max(lastDog, m8deadAt) + 105) || m8t >= m8tics;
			if (over)
			{
				int ends[4];
				for (int i = 0; i < 4; i++) ends[i] = 0;
				for (int i = 0; i < kxEnd.Size(); i++) ends[kxEnd[i] < 0 ? 3 : kxEnd[i]]++;
				string dl = "";
				for (int i = 0; i < dAt.Size(); i++) dl = dl .. String.Format(" d%d=%d", i + 1, dAt[i]);
				Console.Printf("AJARTEST info m8fight n=%d hang=%d own=%d dead=%s deadat=%d xhp=%d yhp=%d ddead=%d order=%s;%s pdx=%d pdy=%d pdd=%d xdmgbyy=%d ydmgbyx=%d end=%d",
					m8n + 1, m8hang, m8own, m8deadWho == 1 ? "X" : m8deadWho == 2 ? "Y" : "none", m8deadAt, kx ? kx.health : 0, ky ? ky.health : 0,
					kd.Size() - M8DogsAlive(), m8order == "" ? "-" : m8order.Mid(1), dl, m8pd[0], m8pd[1], m8pd[2], m8dmgXbyY, m8dmgYbyX, m8t);
				Console.Printf("AJARTEST info m8shots n=%d xn=%d xony=%d xondemons=%d xonplayer=%d xelse=%d yn=%d yondemons=%d", m8n + 1, kxShots.Size(), ends[0], ends[1], ends[2], ends[3], m8yShots, m8yOnDemons);
				string at = "";
				for (int i = 0; i < kd.Size(); i++) if (kd[i] && kd[i].health > 0) at = at .. String.Format(" D%d (%.0f,%.0f) after %s;", i + 1, kd[i].pos.x, NowY(kd[i]), M8Who(kd[i].target));
				if (kx && kx.health > 0) at = at .. String.Format(" X (%.0f,%.0f) after %s", kx.pos.x, NowY(kx), M8Who(kx.target));
				Info(String.Format("m8 fight %d over at t%+d; alive at the end:%s", m8n + 1, m8t, at));
				// the map's own: the survivors killed off the record and their bones forgotten as a new fight's are not
				if (m8own && m8n == 0) { if (kx) mine.Push(kx); if (ky) mine.Push(ky); for (int i = 0; i < kd.Size(); i++) if (kd[i]) mine.Push(kd[i]); }
				m8n++;
				if (m8n < m8fights) entered = false;
				else
				{
					M8Clean();
					m8on = false;
					Console.Printf("AJARTEST sleepingDogsFights=1");
					let c = CVar.FindCVar("ajar_done");
					if (c) c.SetInt(1);
					Next();
				}
			}
		}
	}

	void Row(Actor mo)
	{
		if (S()) Wait(2);
		if (S())
		{
			t2 = OneOf(TENANT2);
			t3 = OneOf(TENANT3);
			Info(String.Format("m6: pen 2 %s, pen 3 %s", Tenant(t2), Tenant(t3)));
			Check("tenantsInTheirPens", t2 && t3 && InPen(t2, 1, true) && InPen(t3, 2, true) && abs(t2.pos.x - PMID[1]) < 1 && abs(NowY(t2) - ROWY) < 1 && abs(t3.pos.x - PMID[2]) < 1 && abs(NowY(t3) - ROWY) < 1, Where(t2) .. "; " .. Where(t3));
			Check("tenantsAsleepDeafFacingEast", Asleep(t2) && Asleep(t3) && t2.bAmbush && t3.bAmbush && t2.angle == 0 && t3.angle == 0);
			Check("tenantsNotCounted", !t2.bCountKill && !t3.bCountKill, String.Format("the level's kill total %d", level.total_monsters));
			let b2 = BonesOf(t2, false), b3 = BonesOf(t3, false);
			Check("tenantsBonesNowFromTheFirstTic", StandIns() == 8 && b2 && b3 && abs(b2.pos.x - PMID[1]) < 1 && abs(b2.pos.y - ROWY) < 1 && abs(b3.pos.x - PMID[2]) < 1 && abs(b3.pos.y - ROWY) < 1 && b2.alpha >= 1 && b3.alpha >= 1,
				String.Format("%d stand-ins; %s; %s", StandIns(), b2 ? String.Format("(%.0f,%.0f)", b2.pos.x, b2.pos.y) : "none", b3 ? String.Format("(%.0f,%.0f)", b3.pos.x, b3.pos.y) : "none"));
			Check("pens23GatesShutAtTheStart", Gate(PMID[1], 952) < 1 && Gate(PMID[2], 952) < 1 && Gate(PMID[0], 952) > 100, String.Format("gates %.0f %.0f %.0f", Gate(PMID[0], 952), Gate(PMID[1], 952), Gate(PMID[2], 952)));
			// the kennels' stock rig away (the round is walked in the run); the three demons penned in pen 1, asleep
			let it = ThinkerIterator.Create("AjarStockGate");
			AjarStockGate g;
			while (g = AjarStockGate(it.Next())) if (g.args[0] == 2321) { g.Destroy(); break; }
			Of(KEN_DOGS, pen3);
			static const int DX[] = { -824, -752, -688 };
			static const int DY[] = { 880, 752, 880 };
			for (int i = 0; i < pen3.Size() && i < 3; i++) { Bring(pen3[i], null, DX[i], DY[i]); pen3[i].target = null; pen3[i].bAmbush = true; pen3[i].SetState(pen3[i].SpawnState); }
			SetGate(21, 0);
			Info(String.Format("m6: the kennels' stock rig taken away; %d demons put in pen 1, its gate shut", pen3.Size()));
			Next();
		}
		// shots in the passage: at pen 1's hatch and at each tenant through its pane (the noise of each, as a shot's)
		if (S()) Put(mo, PMID[0], 640 + OFF, 90);
		if (S())
		{
			for (int k = 0; k < 3; k++) { mo.SoundAlert(mo); mo.LineAttack(90, 4096, 30, 100, 'Hitscan', "BulletPuff"); }      // into the hatch's sill
			Pose(mo, PMID[1], 640 + OFF, 90);
			for (int k = 0; k < 3; k++) { mo.SoundAlert(mo); ShootAt(mo, t2); }
			Pose(mo, PMID[2], 640 + OFF, 90);
			for (int k = 0; k < 3; k++) { mo.SoundAlert(mo); ShootAt(mo, t3); }
			Next();
		}
		if (S()) Wait(105);
		if (S())
		{
			Check("tenantsSleepThroughShotsInThePassage", Asleep(t2) && Asleep(t3) && t2.health == t2.SpawnHealth() && t3.health == t3.SpawnHealth(),
				String.Format("in their spawn states %d, %d (targets %s, %s: the noise's maker, unseen); health %d, %d", Asleep(t2), Asleep(t3), WhoM6(t2.target), WhoM6(t3.target), t2.health, t3.health));
			int awake = 0;
			for (int i = 0; i < pen3.Size(); i++) if (!Asleep(pen3[i])) awake++;
			Info(String.Format("m6: demons in pen 1 awake after the passage's shots: %d of %d", awake, pen3.Size()));
			Next();
		}
		// the panes: no sight either way, no shot through
		for (int n = 1; n <= 2; n++)
		{
			if (S()) Put(mo, PMID[n], 640 + OFF, 90);
			if (S())
			{
				Actor t = n == 1 ? t2 : t3;
				Check(String.Format("pane%dStopsSightBothWays", n + 1), !t.CheckSight(mo) && !mo.CheckSight(t), String.Format("it sees him %d, he it %d", t.CheckSight(mo), mo.CheckSight(t)));
				int h0 = t.health;
				for (int k = 0; k < 3; k++) ShootAt(mo, t);
				Check(String.Format("pane%dStopsShots", n + 1), t.health == h0, String.Format("health %d of %d", t.health, h0));
				Next();
			}
		}
		// "Occupied." while the tenant lives
		for (int n = 2; n <= 3; n++)
		{
			if (S()) { AtLever(mo, n); Next(); }
			if (S()) { h.said = ""; Use(mo, 90); }
			if (S()) Wait(40);
			if (S())
			{
				Check(String.Format("lever%dSaysOccupied", n), Said("Occupied.") && CauseSetting(n == 2 ? 26 : 27) == 0 && Gate(PMID[n - 1], 952) < 1 && LeverOf(n) && LeverOf(n).refused == 1,
					String.Format("said '%s'; cause %d; gate %.0f", h.said, CauseSetting(n == 2 ? 26 : 27), Gate(PMID[n - 1], 952)));
				Next();
			}
		}
		// the fight: the player at the west hatch's mouth, held, not in god mode (his damage counted); the noise of a
		// shot; the demons in pen 1 woken by it too (the kennel lab's part D)
		if (S())
		{
			Pose(mo, -944, ROWY + OFF, 0);
			mo.player.cheats &= ~CF_GODMODE;
			mo.bDontThrust = true;
			Heal(mo);
			Next();
		}
		if (S()) Wait(35);
		if (S())
		{
			fighting = true;
			fightTic = 0;
			fightStart = tic;
			firstDeathAt = -1;
			mo.SoundAlert(mo);
			for (int i = 0; i < pen3.Size(); i++) Wake(pen3[i], mo);
			Info(String.Format("m6 t+0 the noise of a shot at the west hatch, the player at %s", Where(mo)));
			m8trace = M8Cvar("ajar_m8trace", 0) != 0;
			kx = t2; ky = t3; kd.Clear(); for (int i = 0; i < pen3.Size(); i++) kd.Push(pen3[i]);
			Next();
		}
		if (S())
		{
			fightTic = tic - fightStart;
			mo.vel = (0, 0, 0);
			if (m8trace && fightTic % 35 == 0) { m8t = fightTic; M8Sample(mo); }
			if (t2.target != lastT2 && t2.health > 0) { lastT2 = t2.target; Info(String.Format("m6 t+%d %s targets %s", fightTic, Tenant(t2), WhoM6(t2.target))); }
			if (t3.target != lastT3 && t3.health > 0) { lastT3 = t3.target; Info(String.Format("m6 t+%d %s targets %s", fightTic, Tenant(t3), WhoM6(t3.target))); }
			if (fightTic == 35)
				Check("aShotAtTheWestHatchWakesBoth", !Asleep(t2) && !Asleep(t3), String.Format("%s targets %s; %s targets %s", Tenant(t2), WhoM6(t2.target), Tenant(t3), WhoM6(t3.target)));
			if (fightTic % 700 == 0 && fightTic) Info(String.Format("m6 t+%d health: %s %d, %s %d; demons alive %d; the player hurt %d", fightTic, Tenant(t2), t2.health, Tenant(t3), t3.health, CountAlive(KEN_DOGS), Hurt(mo)));
			// after the first death the player stays at the hatch while the survivor lives and demons do (1400 tics at
			// most): whether the survivor, back on the player, kills the penned demons through pen 1 is logged, not checked
			bool over = tDead ? fightTic >= firstDeathAt + 105 && (tLeft.health <= 0 || dogsDead >= pen3.Size() || fightTic >= firstDeathAt + 1400) : fightTic >= 4200;
			if (over)
			{
				if (!tDead)
				{
					// nobody died in the time: the script kills the one with less of its health left
					Actor k = double(t2.health) / t2.SpawnHealth() <= double(t3.health) / t3.SpawnHealth() ? t2 : t3;
					scriptKilled = 1;
					Info(String.Format("m6 t+%d nobody died in 4200 tics: %s (health %d) killed by the script", fightTic, Tenant(k), k.health));
					Kill(k, mo);
				}
				fighting = false;
				m6log = String.Format("the fight: %s; %s died at t+%d%s; damage: %s by %s %d, %s by %s %d; the player hurt %d (by %s %d, by %s %d); demons dead %d of %d; %s left with %d",
					tDmg[0] + tDmg[1] ? "it started" : "it never started", Tenant(tDead), firstDeathAt, scriptKilled ? " (by the script)" : String.Format(" (killed by %s)", WhoM6(tKiller)),
					Tenant(t2), Tenant(t3), tDmg[0], Tenant(t3), Tenant(t2), tDmg[1], Hurt(mo), Tenant(t2), tDmg[2], Tenant(t3), tDmg[3], dogsDead, pen3.Size(), Tenant(tLeft), tLeft.health);
				Info("m6 " .. m6log);
				mo.player.cheats |= CF_GODMODE;
				Heal(mo);
				mo.health = 100;
				mo.player.health = 100;
				mo.bDontThrust = false;
				Next();
			}
		}
		if (S()) Wait(20);
		// the dead one: its bones for good NOW (with the door hung too); its lever opens its gate; the other's says Occupied.
		if (S())
		{
			let b = BonesOf(tDead, true);
			int n = tDead == t2 ? 2 : 3;
			bool inPen = b && b.pos.x > PMID[n - 1] - 120 && b.pos.x < PMID[n - 1] + 120 && b.pos.y > 688 && b.pos.y < 944;
			Check("deadOnesBonesForGoodNow", b && !b.Leaving() && inPen && b.alpha >= 1, b ? String.Format("(%.0f,%.0f) in pen %d: %d", b.pos.x, b.pos.y, n, inPen) : "none");
			Next();
		}
		if (S()) { HangIn(102); Next(); }
		if (S()) Wait(80);
		if (S())
		{
			let b = BonesOf(tDead, true);
			let s = BonesOf(tLeft, false);
			Check("deadOnesBonesStayWithTheDoorHung", b && !b.Leaving() && (!s || s.Leaving()), String.Format("bones %d leaving %d; the survivor's stand-in %s", b != null, b && b.Leaving(), s ? (s.Leaving() ? "fading" : "there") : "gone"));
			TakeDown();
			Next();
		}
		if (S()) Wait(20);
		if (S()) { AtLever(mo, tDead == t2 ? 2 : 3); Next(); }
		if (S()) { h.said = ""; Use(mo, 90); }
		if (S()) Wait(100);
		if (S())
		{
			int n = tDead == t2 ? 2 : 3;
			Check("deadOnesLeverOpensItsGate", Gate(PMID[n - 1], 952) > 100 && !Said("Occupied."), String.Format("pen %d's gate %.0f; said '%s'", n, Gate(PMID[n - 1], 952), h.said));
			Next();
		}
		if (S()) { AtLever(mo, tLeft == t2 ? 2 : 3); Next(); }
		if (S()) { h.said = ""; Use(mo, 90); }
		if (S()) Wait(40);
		if (S())
		{
			int n = tLeft == t2 ? 2 : 3;
			Check("survivorsLeverStillOccupied", Said("Occupied.") && Gate(PMID[n - 1], 952) < 1, String.Format("pen %d's gate %.0f; said '%s'", n, Gate(PMID[n - 1], 952), h.said));
			// the survivor killed by the script, for the round
			Info(String.Format("m6: %s (health %d, at %s) killed by the script for the round", Tenant(tLeft), tLeft.health, Where(tLeft)));
			Kill(tLeft, mo);
			Next();
		}
		if (S()) Wait(10);
		if (S()) { h.said = ""; Use(mo, 90); }
		if (S()) Wait(100);
		if (S())
		{
			Check("bothGatesOpen", Gate(PMID[1], 952) > 100 && Gate(PMID[2], 952) > 100, String.Format("gates %.0f %.0f", Gate(PMID[1], 952), Gate(PMID[2], 952)));
			for (int i = 0; i < pen3.Size(); i++) if (pen3[i] && pen3[i].health > 0) { Info(String.Format("m6: a demon left alive in pen 1 at %s, its gate shut", Where(pen3[i]))); }
			Next();
		}
		// the turnstiles refuse the wrong way, with empty hands and with RED in hand
		for (int r = 0; r < 2; r++)
		{
			if (S()) { if (r) InHand(red); Put(mo, -880, 1088 + OFF, 180); }
			if (S()) { h.said = ""; Next(); }
			if (S()) Push(mo, 180, 50);
			if (S())
			{
				Check(r ? "westTurnstileRefusesTheWayBackWithRed" : "westTurnstileRefusesTheWayBack", InThen(mo) && mo.pos.x > -912 && Said("The turnstile turns one way.") && (!r || h.carried == red), Where(mo) .. "; " .. h.said);
				Next();
			}
			if (S()) { Put(mo, -48, 880 + OFF, 90); }
			if (S()) { h.said = ""; Next(); }
			if (S()) Push(mo, 90, 50);
			if (S())
			{
				Check(r ? "eastTurnstileRefusesTheWayInWithRed" : "eastTurnstileRefusesTheWayIn", InThen(mo) && NowY(mo) < 944 && Said("The turnstile turns one way.") && (!r || h.carried == red), Where(mo) .. "; " .. h.said);
				Next();
			}
		}
		// the round, RED in hand: in at the west, across the run, into pen 2 and pen 3 (the prizes, the secret), out at
		// the east
		if (S()) { cells0 = mo.CountInv("Cell"); Put(mo, -984, 640 + OFF, 90); }
		if (S()) GoT(mo, -984, 1088);
		if (S()) GoT(mo, -870, 1088);
		if (S()) { Check("inAtTheWest", InThen(mo) && mo.pos.x > -912 && NowY(mo) > 960 && h.carried == red, Where(mo)); Next(); }
		if (S()) GoT(mo, PMID[1], 1040);
		if (S()) GoT(mo, PMID[1], 930);
		if (S()) GoT(mo, PMID[1] - 96, 904);
		if (S()) GoT(mo, PMID[1] + 96, 904);
		if (S()) GoT(mo, PMID[1], 1000);
		if (S()) { Check("pen2sPrizeTaken", mo.CountInv("Cell") >= cells0 + 40, String.Format("cells %d (from %d)", mo.CountInv("Cell"), cells0)); Next(); }
		if (S()) GoT(mo, PMID[2], 1040);
		if (S()) GoT(mo, PMID[2], 930);
		if (S()) GoT(mo, PMID[2] - 72, 904);
		if (S()) GoT(mo, PMID[2] + 72, 904);
		if (S()) { Check("pen3sBFGAndTheSecret", mo.FindInventory("BFG9000") != null && level.found_secrets >= 1, String.Format("BFG %d; secrets %d of %d; cells %d", mo.FindInventory("BFG9000") != null, level.found_secrets, level.total_secrets, mo.CountInv("Cell"))); Next(); }
		if (S()) GoT(mo, PMID[2], 1000);
		if (S()) GoT(mo, -48, 1040);
		if (S()) GoT(mo, -48, 880);
		if (S()) { Check("outAtTheEast", InThen(mo) && NowY(mo) < 944 && mo.pos.x > -80 && h.carried == red, Where(mo)); Next(); }
		if (S()) GoT(mo, -48, 610);
		if (S()) { Check("backInThePassage", InThen(mo) && NowY(mo) < 672, Where(mo)); PutBack(red); Next(); }
		if (S())
		{
			let sd = AjarSleepingDogs.Get();
			Info(String.Format("m6: turnstiles: refusals west %d east %d; barred west %d east %d times, let through west %d east %d times", sd.turnRefusals[0], sd.turnRefusals[1], sd.turnBars[0], sd.turnBars[1], sd.turnLets[0], sd.turnLets[1]));
			let c = CVar.FindCVar("ajar_done");
			if (c) c.SetInt(1);
			Done();
		}
	}

	// === MODE=4: views, 140 tics each (a screenshot every 70 tics: tools/smoke_MAP23_4.cfg; two a view) ============
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void V(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		if (S()) { View(mo, what, x, y, ang, pitch); Next(); }
		if (S()) Wait(139);
	}
	void Views(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V(mo, "NOW from the start: the yard, the glass, the big one's bones beyond", 320, 32, 10);
		V(mo, "THEN from the start: the yard by day, the big one alive beyond the glass", 320, 32 + OFF, 10);
		V(mo, "NOW the shelter, the clocked door", 330, 224, 180);
		V(mo, "NOW the house's front: its door, frame 101", 420, 280, 90);
		V(mo, "NOW the hall from its door", 320, 620, 90);
		V(mo, "NOW the kennels' run from the hall: pens on the south side", -40, 1120, 200);
		V(mo, "THEN the kennels' run from the turnstile: the demons, the stock rig", -880, 1088 + OFF, 0);
		V(mo, "THEN pen 1 through its hatch, the lever", -760, 600 + OFF, 80);
		V(mo, "NOW the kennels' passage: frame 102, the readout, S1", -560, 610, 190);
		V(mo, "NOW the stalls' run from its north end: the knights' bones, the funnel", 1280, 1500, 270);
		V(mo, "THEN the stalls' run from the turnstile: the knights", 1400, 1376 + OFF, 210);
		V(mo, "THEN the stall through its hatch", 1280, 230 + OFF, 90);
		V(mo, "NOW the stall from the funnel: the ledges, key 2, the soul sphere", 1280, 620, 270, 10);
		V(mo, "NOW the guard room from the antechamber: RED beyond", 100, 1376, 0);
		V(mo, "THEN the isolation run from frame 124", 40, 1376 + OFF, 0);
		V(mo, "THEN the passage over the isolation pen", 600, 1550 + OFF, 0);
		V(mo, "NOW the big run from the gateway: the big one's bones", 680, 440, 280);
		V(mo, "THEN the big run from its stock rig: the big one", 784, 400 + OFF, 270);
		V(mo, "NOW the crush from the funnel: the ledges, the brass door", 784, -900, 270, 10);
		V(mo, "NOW the brass door from the big run's floor, at the funnel", 700, -880, 313, 4);
		V(mo, "THEN the crush through its glass, from the lever", LEVER_X, LEVER_Y + OFF, 95, -4);
		V(mo, "THEN the passage from frame 125: the glass, the lever, RED's far side", 600, -1408 + OFF, 20);
		V(mo, "NOW the big run's passage: RED's far side, frame 105", 1040, -1400, 190);
		V(mo, "THEN the secret behind the shelter", 40, 224 + OFF, 180);
		// the way out (PLAN.md, "MAP23: the way out built, BLUE, the press")
		V(mo, "NOW BLUE's room behind the second shutter: BLUE, the plasma rifle, the blue armour", -830, 500, 200, 6);
		V(mo, "NOW the closet: the second shutter (shut), BLUE's room behind it", -730, 488, 180);
		V(mo, "THEN the big run's passage: the gate's lever, the press's lever, the press's notice", 880, -1404 + OFF, 30);
		V(mo, "THEN the press's notice by its lever", 1000, -1390 + OFF, 0, -8);
		V(mo, "NOW the big run's passage: the dead levers, the press's notice", 880, -1420, 30);
		V(mo, "NOW the brass door's passage, east to the night room's neck", 936, -1104, 0);
		V(mo, "NOW the night room unbuilt: the brass frame (plain brass, any door) at its east end", 1040, -928, 0);
		V(mo, "NOW the night room unbuilt: BLUE's far side at its west end", 1296, -928, 180);
		V(mo, "THEN the night room's place: a sealed store, BLUE's far side", 1296, -928 + OFF, 180);
		// the press: the big one put into the crush, its gate shut, the press's lever pulled, seen through the glass
		if (S())
		{
			let a = OneOf(BIG_ONE);
			if (a) { Bring(a, mo, 784, -1170); a.target = null; }
			SetGate(24, 0);
			press = AjarCrushPress.Find();
			if (press) press.Activate(mo);
			View(mo, "THEN the press coming down on the big one, through the glass", LEVER_X, LEVER_Y + OFF, 95, -4);
			Next();
		}
		if (S()) Wait(139);
		V(mo, "THEN the press down, the big one dead under it", LEVER_X, LEVER_Y + OFF, 95, -4);
		V(mo, "THEN the crush from the passage's east end: the press's face over the glass", 1040, -1360 + OFF, 160, -6);
		V(mo, "NOW the crush from the funnel: the pressed big one's bones by the ledges", 784, -900, 270, 10);
		V(mo, "NOW the crush from the east ledge: the bones a step", 880, -1250, 120, 20);
		if (S())
		{
			InHand(blue);
			h.carried = null;
			h.Hang(blue, F(109));
			View(mo, "NOW the night room built: BLUE in the brass frame, from the west end", 1040, -928, 0);
			Next();
		}
		if (S()) Wait(139);
		V(mo, "NOW the night room built: from the east end", 1296, -928, 180);
		if (S()) { Info("views done"); Console.Printf("AJARTEST sleepingDogsViews=1"); Next(); }
	}

	// === MODE=7: views of the third version (two a view, as MODE=4) ===========================================
	void Views3(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V(mo, "NOW the start, its first view: the glass, the big one's bones beyond", 320, 32, 10);
		V(mo, "NOW the yard's south wall, whole again (the bus and its road taken out)", 320, 200, 270);
		V(mo, "THEN the yard's south wall by day", 320, 200 + OFF, 270);
		V(mo, "THEN the west hatch from the leg: pen 1, both tenants in line beyond", -1024, ROWY + OFF, 0);
		V(mo, "THEN pane 2 from the passage: its tenant and the prize", PMID[1] - 20, 600 + OFF, 80);
		V(mo, "THEN pane 3 from the passage: its tenant, the BFG", PMID[2] + 20, 600 + OFF, 100);
		V(mo, "THEN the passage: pens 2 and 3's panes and levers", -620, 610 + OFF, 20);
		V(mo, "THEN the leg: the hint, the west hatch, the turnstile, IN", -1024, 720 + OFF, 60);
		V(mo, "NOW the leg: the hint aged, the west hatch", -1024, 720, 60);
		V(mo, "THEN the east turnstile from the run: OUT", -60, 1150 + OFF, 280);
		if (S()) { SetGate(27, 1); SetGate(26, 1); View(mo, "THEN pen 3, its gate open, the BFG (its tenant asleep)", PMID[2], 1150 + OFF, 270, 8); Next(); }
		if (S()) Wait(139);
		V(mo, "THEN pen 2, its gate open, the prize", PMID[1], 1150 + OFF, 270, 8);
		V(mo, "NOW pens 2 and 3 from the run: the tenants' bones", -350, 1150, 250, 8);
		if (S()) { Info("views done"); Console.Printf("AJARTEST sleepingDogsViews3=1"); Next(); }
	}

	// === MODE=11: where the animals came from (two a view, as MODE=4; tools/smoke_MAP23_11.cfg) =====================
	// The day counter, the intake board and the photograph (tools/dogs23.py, hang, 9): from the frame the player
	// arrives by, then close, THEN and NOW from the same spot.
	void Views11(Actor mo)
	{
		if (S())                    // the guards NOW stand in front of the intake board: out of the pictures
		{
			mo.bInvisible = true;
			let it = level.CreateActorIterator(GUARDS);
			Array<Actor> g;
			Actor a;
			while (a = it.Next()) if (a.bIsMonster) g.Push(a);
			for (int i = 0; i < g.Size(); i++) g[i].Destroy();
			Wait(15);
		}
		V(mo, "THEN the yard from frame 121: the day counter on the south wall", 512, 470 + OFF, 270);
		V(mo, "NOW the yard from frame 101: the day counter on the south wall", 512, 470, 270);
		V(mo, "THEN the day counter (yard), close", 512, -96 + OFF, 270, -8);
		V(mo, "NOW the day counter (yard), close", 512, -96, 270, -8);
		V(mo, "THEN the yard from frame 121 toward the house's door: the photograph on the west wall", 480, 470 + OFF, 195);
		V(mo, "NOW the yard from frame 101 toward the house's door: the photograph on the west wall", 480, 470, 195);
		V(mo, "THEN the photograph, close", 132, 416 + OFF, 180, -4);
		V(mo, "NOW the photograph, close", 132, 416, 180, -4);
		V(mo, "THEN the isolation run from frame 124: the counter and the intake board on its north wall", 40, 1376 + OFF, 30);
		V(mo, "THEN the day counter (isolation), close", 368, 1340 + OFF, 90, -6);
		V(mo, "NOW the day counter (the guard room), close", 368, 1340, 90, -6);
		V(mo, "THEN the intake board, close", 592, 1360 + OFF, 90, -6);
		V(mo, "NOW the intake board (the guard room), close", 592, 1360, 90, -6);
		if (S()) { Info("views done"); Console.Printf("AJARTEST sleepingDogsViews11=1"); Next(); }
	}

	// === MODE=12: views of the stock rigs (two shots a view as MODE=4; tools/smoke_MAP23_12.cfg) =====================
	// Each rig from its run THEN and NOW, from a slant and before it; a plate close, new and old; then each run emptied
	// and its rig watched for 280 tics, four shots: the animal comes about five seconds after the last one died, walks out
	// and stands before the machine.
	void Emptied(Actor mo, string what, int tid, double x, double y, double ang, double pitch = 0)
	{
		if (S())
		{
			Array<Actor> l;
			Of(tid, l);
			for (int i = 0; i < l.Size(); i++) { l[i].bNoBlood = true; Kill(l[i], mo); }
			View(mo, what, x, y + OFF, ang, pitch);
			Next();
		}
		if (S()) Wait(279);
	}
	void Views12(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V(mo, "THEN rig 3 from the kennels' run", -250, 1020 + OFF, 45, -6);
		V(mo, "NOW rig 3 from the kennels' run", -250, 1020, 45, -6);
		V(mo, "THEN rig 4 from the stalls' run", 1370, 1340 + OFF, 148, -6);
		V(mo, "NOW rig 4 from the stalls' run", 1370, 1340, 148, -6);
		V(mo, "THEN rig 5 from the big run", 700, 200 + OFF, 75, -8);
		V(mo, "NOW rig 5 from the big run", 700, 200, 75, -8);
		V(mo, "THEN rig 3's plate, close", -80, 1090 + OFF, 90, -32);
		V(mo, "NOW rig 3's plate, close", -80, 1090, 90, -32);
		V(mo, "THEN rig 4 across the run", 1390, 1472 + OFF, 180, -6);
		V(mo, "NOW rig 3 and the doorway from the hall", 120, 1110, 170, -2);
		Emptied(mo, "THEN rig 3 brings a demon", KEN_DOGS, -230, 1030, 48, -4);
		Emptied(mo, "THEN rig 4 brings a hell knight", STALL_DOGS, 1380, 1400, 158, -4);
		Emptied(mo, "THEN rig 5 brings the big one", BIG_ONE, 690, 180, 72, -8);
		if (S()) { Info("views done"); Console.Printf("AJARTEST sleepingDogsViews12=1"); Next(); }
	}

	// === MODE=9: views of the house bigger (two a view, as MODE=4; tools/smoke_MAP23_9.cfg) =========================
	// Each new place from where a player first sees it; the cupboard and the panel opened by USE; THEN the run's north
	// wall shuttered. The bone room's exhibits are kept (they stand among the cases); the rest of NOW's company cleared.
	void UseAt(Actor mo, string what, double x, double y, double ang, double vx, double vy, double vang, double pitch = 0)
	{
		if (S()) { Pose(mo, x, y, ang); PressUse(mo); Info(String.Format("view %d: (opening)", viewN++)); Next(); }
		if (S()) Wait(139);         // (a cycle of two shots, as a view: the views keep their phase)
		V(mo, what, vx, vy, vang, pitch);
	}
	void Views9(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V(mo, "NOW the hall's east half from the old hall: the piers", 560, 900, 0);
		V(mo, "NOW the visitors' desk by the front door, from the hall", 330, 860, 310);
		V(mo, "NOW the north passage from the hall's north-east corner", 1088, 1120, 90);
		V(mo, "NOW the lecture room from the passage's mouth: the tiers, the aisle", 1088, 1520, 140);
		V(mo, "NOW the lecture room from the top tier: the lectern, the board", 900, 1860, 260, 10);
		V(mo, "NOW the surgery from the lecture room's aisle, through its doorway", 620, 1680, 180);
		V(mo, "NOW the surgery: the table, the cabinets, the drug cupboard's panel", 450, 1600, 125);
		V(mo, "NOW the drug cupboard's panel close", 288, 1824, 90);
		UseAt(mo, "NOW the drug cupboard open: the berserk pack, the medikits", 288, 1840, 90, 288, 1836, 90, 6);
		V(mo, "NOW the corridor west from the surgery", 40, 1680, 180);
		V(mo, "NOW the bone room from its east door: the cases, the exhibits among them", -410, 1680, 165);
		V(mo, "NOW the bone room's north end: the largest case, the prize before it, the panel", -720, 1700, 90);
		V(mo, "NOW a case close: the demon's bones (west wall)", -900, 1600, 185, 4);
		V(mo, "NOW the east case close: the knight's bones", -520, 1856, 0, 4);
		V(mo, "NOW the south wall's cases", -560, 1660, 270, 6);
		V(mo, "NOW the panel beside the largest case, close", -544, 1880, 90);
		UseAt(mo, "NOW the panel open: the room behind the largest case", -544, 1900, 90, -544, 1904, 100, 4);
		V(mo, "NOW the room behind the largest case: the green armour, the shells", -500, 2048, 180, 6);
		V(mo, "NOW the gallery's corridor from the bone room", -848, 1540, 270);
		V(mo, "NOW the gallery from its east end: the windows onto the run", -170, 1300, 180);
		V(mo, "NOW the run through a window, from the gallery", -592, 1280, 270, 4);
		V(mo, "NOW the kennels' run's north wall: the gallery's windows and its doorway", -500, 1010, 90);
		V(mo, "THEN the kennels' run's north wall: the windows and the doorway shuttered", -500, 1010 + OFF, 90);
		V(mo, "NOW the kennels' name board, between the gates of pens 2 and 3", -352, 1100, 270, -10);
		V(mo, "NOW the stalls' run from its old north end, the new length beyond", 1280, 1400, 90);
		V(mo, "THEN the stalls' run from the rig, the new length beyond", 1280, 1420 + OFF, 90);
		V(mo, "NOW the hall's east half from the opening to the stalls' run", 1128, 1088, 200);
		V(mo, "NOW the lectern on its dais under the board, from the first tier", 832, 1660, 270, 6);
		V(mo, "NOW the surgery's west cabinet and the table, close", 200, 1700, 110, 8);
		V(mo, "NOW the visitors' desk close: its front, the plate", 470, 780, 270, 10);
		if (S()) { Info("views done"); Console.Printf("AJARTEST sleepingDogsViews9=1"); Next(); }
	}

	// === MODE=10: the round of the house bigger (tools/smoke_MAP23_10.cfg quits once it is through) ===================
	// Walked from the hall: the north passage, the lecture room (up its tiers), the surgery (the drug cupboard opened
	// by USE: a secret), the bone room (its exhibits dormant and untouched by shots until the prize is taken, then
	// awake; the panel beside the largest case opened by USE: a secret), the gallery (its windows let a shot and sight
	// through and no body), the kennels' run by the gallery's doorway, the hall. The rest of NOW's company cleared.
	Actor exhibit;
	Vector3 exhibitAt, shotFrom;
	int secretsAt;
	Array<Actor> exhibits;
	bool ExhibitsAre(bool dormant)
	{
		Of(AjarSleepingDogs.BONE_REVS, exhibits);
		if (!exhibits.Size()) return false;
		for (int i = 0; i < exhibits.Size(); i++) if (exhibits[i].bDormant != dormant) return false;
		return true;
	}
	void Round(Actor mo)
	{
		if (S()) Wait(2);
		if (S())
		{
			Check("fourSecretsInTheLevel", level.total_secrets == 4, String.Format("%d secrets", level.total_secrets));
			Check("exhibitsDormantAtTheStart", ExhibitsAre(true), String.Format("%d exhibits", exhibits.Size()));
			Check("prizeThere", AjarSleepingDogs.PrizeThere());
			Put(mo, 320, 700, 90);
		}
		if (S()) Go(mo, 600, 1088);
		if (S()) Go(mo, 1088, 1088);
		if (S()) { Check("hallsEastHalf", mo.pos.x > 1000 && mo.pos.y > 1024 && mo.pos.y < 1152, Where(mo)); Next(); }
		if (S()) Go(mo, 1088, 1300);
		if (S()) Go(mo, 1088, 1530);
		if (S()) { Check("lectureRoomByThePassage", mo.pos.y > 1504 && mo.pos.x > 1040, Where(mo)); Next(); }
		if (S()) Go(mo, 900, 1860);
		if (S()) { Check("upTheTiers", abs(mo.pos.z - 64) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 600, 1860);
		if (S()) Go(mo, 600, 1680);
		if (S()) Go(mo, 450, 1680);
		if (S()) { Check("surgeryByItsDoorway", mo.pos.x < 496 && mo.pos.y > 1632 && mo.pos.y < 1728, Where(mo)); Next(); }
		// the drug cupboard: its panel opens by USE, the secret counted
		if (S()) Go(mo, 420, 1832);
		if (S()) Go(mo, 288, 1832);
		if (S()) { secretsAt = level.found_secrets; Use(mo, 90); }
		if (S()) Wait(50);
		if (S()) { Check("cupboardOpens", CZ(288, 1896) > 56, String.Format("its head %.0f", CZ(288, 1896))); Next(); }
		if (S()) Go(mo, 288, 1944);
		if (S()) Wait(5);
		if (S()) { Check("cupboardSecretCounted", level.found_secrets == secretsAt + 1 && mo.FindInventory("PowerStrength") != null, String.Format("secrets %d of %d; berserk %d; %s", level.found_secrets, level.total_secrets, mo.FindInventory("PowerStrength") != null, Where(mo))); Next(); }
		if (S()) Go(mo, 288, 1832);
		if (S()) Go(mo, 160, 1832);
		if (S()) Go(mo, 120, 1680);
		if (S()) Go(mo, 40, 1680);
		if (S()) Go(mo, -420, 1680);
		if (S()) { Check("boneRoomByItsCorridor", mo.pos.x < -400 && mo.pos.y > 1504, Where(mo)); Next(); }
		// the exhibits: dormant, a shot does them no harm; the prize taken wakes them
		if (S())
		{
			ExhibitsAre(true);
			exhibit = exhibits.Size() ? exhibits[0] : null;
			int before = exhibit ? exhibit.health : -1;
			if (exhibit) { exhibitAt = exhibit.pos; shotFrom = mo.pos; mo.angle = mo.AngleTo(exhibit); mo.LineAttack(mo.angle, 4096, 0, 100, 'Hitscan', "BulletPuff"); }
			Check("exhibitUnharmedWhileDormant", exhibit && exhibit.health == before && exhibit.bDormant, exhibit ? String.Format("health %d of %d at %s", exhibit.health, before, Where(exhibit)) : "none");
			Next();
		}
		if (S()) Go(mo, -720, 1820);
		if (S()) { Check("exhibitsStillDormantBeforeThePrize", ExhibitsAre(true) && !AjarSleepingDogs.Get().exhibitsWoke); Next(); }
		if (S()) Go(mo, -720, 1900);
		if (S()) Wait(12);
		if (S())
		{
			let sh = mo.FindInventory("Shell");
			Check("prizeTaken", !AjarSleepingDogs.PrizeThere() && sh && sh.MaxAmount > 50, String.Format("shells to %d", sh ? sh.MaxAmount : -1));
			bool awake = ExhibitsAre(false);
			for (int i = 0; i < exhibits.Size(); i++) if (exhibits[i].target != mo) awake = false;
			string zs = "";
			for (int i = 0; i < exhibits.Size(); i++) zs = zs .. String.Format(" %.0f", exhibits[i].pos.z);
			Check("exhibitsWakeWithThePrize", awake, String.Format("%d exhibits; woke at t=%d, now t=%d; their z%s", exhibits.Size(), AjarSleepingDogs.Get().exhibitsWokeAt, level.maptime, zs));
			Next();
		}
		// each walks off its plinth (8 high: a step) once awake
		if (S())
		{
			First();
			int off = 0;
			for (int i = 0; i < exhibits.Size(); i++) if (!exhibits[i] || exhibits[i].health <= 0 || exhibits[i].pos.z < 1) off++;
			if (off == exhibits.Size() || Age() >= 280)
			{
				Check("exhibitsWalkOffTheirPlinths", off == exhibits.Size() && exhibits.Size() == 4, String.Format("%d of %d off at t+%d", off, exhibits.Size(), Age()));
				Next();
			}
		}
		if (S())
		{
			// the same shot as at the start, from the same place, now hurts it (so the first did reach it)
			if (exhibit && exhibit.health > 0)
			{
				Vector3 was = mo.pos;
				int before = exhibit.health;
				exhibit.SetOrigin(exhibitAt, false);
				exhibit.vel = (0, 0, 0);
				mo.SetOrigin(shotFrom, false);
				mo.angle = mo.AngleTo(exhibit);
				mo.LineAttack(mo.angle, 4096, 0, 100, 'Hitscan', "BulletPuff");
				Check("theSameShotHurtsItAwake", exhibit.health < before, String.Format("health %d of %d", exhibit.health, before));
				mo.SetOrigin(was, false);
			}
			for (int i = 0; i < exhibits.Size(); i++) Kill(exhibits[i], mo);
			Next();
		}
		// the panel beside the largest case: opens by USE, the room behind it a secret
		if (S()) Go(mo, -544, 1920);
		if (S()) { secretsAt = level.found_secrets; Use(mo, 90); }
		if (S()) Wait(50);
		if (S()) { Check("panelOpens", CZ(-544, 1960) > 56, String.Format("its head %.0f", CZ(-544, 1960))); Next(); }
		if (S()) Go(mo, -544, 1976);
		if (S()) Go(mo, -544, 2016);
		if (S()) Go(mo, -680, 2040);
		if (S()) Wait(5);
		if (S()) { Check("behindTheLargestCaseCounted", level.found_secrets == secretsAt + 1 && mo.CountInv("BasicArmor") >= 100, String.Format("secrets %d of %d; armour %d; %s", level.found_secrets, level.total_secrets, mo.CountInv("BasicArmor"), Where(mo))); Next(); }
		if (S()) Go(mo, -544, 2016);
		if (S()) Go(mo, -544, 1976);
		if (S()) Go(mo, -544, 1900);
		if (S()) Go(mo, -848, 1620);
		if (S()) Go(mo, -848, 1430);
		if (S()) Go(mo, -784, 1290);
		if (S()) { Check("galleryByItsCorridor", mo.pos.y > 1232 && mo.pos.y < 1360, Where(mo)); Next(); }
		// the windows: a shot through, sight through, nobody through (the player pushed at one; a monster's move)
		if (S())
		{
			Pose(mo, -784, 1260, 270);
			// the player at the west window shoots a zombie in the run; an imp at the middle window looks at another
			// and tries to walk through
			let z = Actor.Spawn("ZombieMan", (-784, 1100, FZ(-784, 1100)));
			let z2 = Actor.Spawn("ZombieMan", (-592, 1100, FZ(-592, 1100)));
			let imp = Actor.Spawn("DoomImp", (-592, 1290, FZ(-592, 1290)));
			int before = z ? z.health : -1;
			mo.LineAttack(270, 4096, 0, 10, 'Hitscan', "BulletPuff");
			Check("aShotThroughTheWindow", z && z.health < before, z ? String.Format("health %d of %d", z.health, before) : "none");
			Check("sightThroughTheWindow", imp && z2 && imp.CheckSight(z2, SF_IGNOREVISIBILITY), "");
			for (int k = 0; imp && k < 16; k++) if (!imp.TryMove((imp.pos.x, imp.pos.y - 8), 0)) break;     // (in steps: a line is met)
			Check("noMonsterThroughTheWindow", imp && imp.pos.y > 1232, imp ? Where(imp) : "none");
			if (z) z.Destroy();
			if (z2) z2.Destroy();
			if (imp) imp.Destroy();
			Next();
		}
		if (S()) Push(mo, 270, 70);
		if (S()) { Check("noPlayerThroughTheWindow", mo.pos.y > 1232, Where(mo)); Next(); }
		// out by the gallery's doorway into the kennels' run, and back to the hall
		if (S()) Go(mo, -224, 1290);
		if (S()) Go(mo, -224, 1150);
		if (S()) { Check("intoTheRunByTheGallerysDoorway", mo.pos.y < 1216 && mo.pos.y > 960 && !InThen(mo), Where(mo)); Next(); }
		if (S()) Go(mo, -60, 1120);
		if (S()) Go(mo, 120, 1120);
		if (S())
		{
			Check("roundClosedInTheHall", mo.pos.x > 0 && mo.pos.y > 592 && mo.pos.y < 1216 && !InThen(mo), Where(mo));
			Check("bothNewSecretsFound", level.found_secrets == 2, String.Format("%d of %d", level.found_secrets, level.total_secrets));
			let c = CVar.FindCVar("ajar_done");
			if (c) c.SetInt(1);
			Done();
		}
	}

	// === MODE=13: the keepers' specimen room (tools/map_sleepingdogs.py, section 8; tools/spec23.py) ==================
	// Its places are MAP27's study's (MAP10's coordinates + (-1408, 1280), THEN), the same in both packages.
	const SPEC_DOOR = 2398;
	const SPEC_WAY = 2399;
	const SPX = -1408;
	const SPY = 1280;
	AjarStudy27Log specPage;
	int specMon, specItems, specSecrets;
	bool InWing(Actor a) { double y = a.pos.y - OFF; return InThen(a) && a.pos.x < -1040 && a.pos.x > -1600 && y > 400 && y < 1400; }
	double LeafZ(bool then) { return CZ(then ? -1056 : -1052, 608 + (then ? OFF : 0.0)); }
	Line LineOf(int id)
	{
		let it = level.CreateLineIdIterator(id);
		int i = it.Next();
		if (i < 0) return null;
		return level.Lines[i];
	}
	// a new monster of the kind walks west at the open door from the passage: how far west it comes
	double Tried(string kind)
	{
		Actor a = Actor.Spawn(kind, (-980, 608 + OFF, FZ(-980, 608 + OFF)));
		if (!a) return -9999;
		for (int i = 0; i < 60; i++) if (!a.TryMove((a.pos.x - 4, a.pos.y), true)) break;
		double x = a.pos.x;
		a.Destroy();
		return x;
	}
	void SV(Actor mo, string what, double x, double y, double ang, double pitch = 0) { V(mo, "THEN " .. what, x + SPX, y + SPY + OFF, ang, pitch); }
	void ReadPage(Actor mo, int n)
	{
		if (S()) { h.said = ""; Use(mo, 90); }
		if (S()) Wait(6);
		if (S())
		{
			string want = AjarStudy27Log.Entry23(n);
			Check(String.Format("logPage%d", n + 1), h.said == want && want != "", h.said);
			Next();
		}
		if (S()) Wait(36);
	}
	void Specimens(Actor mo)
	{
		if (S())
		{
			mo.bInvisible = true;
			let pi = ThinkerIterator.Create("AjarStudy27Log");
			specPage = AjarStudy27Log(pi.Next());
			Info(String.Format("the room: %s", level.PointInSector((-1312, 700 + OFF)).GetUDMFInt('user_piece') ? "the study cut from MAP27" : "the stand-in"));
			Info(String.Format("the level counts %d monsters, %d items, %d secrets", level.total_monsters, level.total_items, level.total_secrets));
			Wait(15);
		}
		V(mo, "THEN the kennels' passage, looking west: the door at its end", -560, 608 + OFF, 180);
		V(mo, "THEN the door and the section's plate", -880, 608 + OFF, 180, -4);
		V(mo, "THEN the door, close", -950, 608 + OFF, 180, -2);
		if (S()) { Pose(mo, -1010, 608 + OFF, 180); PressUse(mo); View(mo, "THEN through the open door", -960, 608 + OFF, 180); Next(); }
		if (S()) Wait(139);
		SV(mo, "the room from its way in", 246, -640, 150, 6);
		SV(mo, "the row from the south", 96, -690, 90, 8);
		SV(mo, "place 1: ROSIE's collar", 208, -640, 90, 22);
		SV(mo, "place 2: DUKE's horn", 96, -640, 90, 22);
		SV(mo, "place 3: TINY's prints", -16, -640, 90, 22);
		SV(mo, "place 3 from a slant", -40, -520, 295, 22);
		SV(mo, "place 1 from a slant", 160, -625, 45, 20);
		SV(mo, "the bare places 4 to 6", 96, -520, 100, 18);
		SV(mo, "the bare pallets 7 and 8", 90, -400, 100, 16);
		SV(mo, "the finds' table: cards 9 to 11, the skull under its bell", 150, -232, 0, 12);
		SV(mo, "place 11 close", 196, -190, 0, 14);
		SV(mo, "the desk and the page", 205, -152, 90, 32);
		SV(mo, "the room from the desk", 200, -150, 250, 6);
		V(mo, "NOW the kennels' passage, looking west: the sealed door, its light", -560, 608, 180);
		V(mo, "NOW the sealed door", -900, 608, 180, 2);
		V(mo, "NOW the sealed door, close", -960, 620, 190, 0);
		V(mo, "NOW the light at its foot", -976, 600, 180, 24);
		// --- the checks
		if (S())
		{
			Check("fourSecretsStill", level.total_secrets == 4, String.Format("%d", level.total_secrets));
			int beings = 0, things = 0, frames = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (a == mo || !InWing(a)) continue;
				if (a.bIsMonster) beings++;
				else if (a is "Inventory" || a.bCountItem || a.bCountSecret) things++;
				else if (a is "AjarFrame" || a is "AjarDoor") frames++;
			}
			int sec = 0;
			for (int i = 0; i < level.sectors.Size(); i++)
			{
				Vector2 c = level.sectors[i].centerspot;
				if (c.x < -1040 && c.y < OFF / 2 && level.sectors[i].IsSecret()) sec++;
			}
			Check("nothingCountedInTheWing", !beings && !things && !frames && !sec, String.Format("monsters %d, pick-ups %d, frames and doors %d, secrets %d", beings, things, frames, sec));
			let l = LineOf(SPEC_WAY);
			Check("theDoorwayBarsMonsters", l && (l.flags & Line.ML_BLOCKMONSTERS));
			l = LineOf(SPEC_DOOR);
			Check("noMonsterOpensTheDoor", l && !(l.activation & SPAC_MUse) && (l.activation & SPAC_Use));
			Check("theLogOnTheDesk", specPage && InWing(specPage) && specPage.reads == 0);
			// the door is shut again (it shuts by itself after its views)
			Check("theDoorShut", LeafZ(true) < 1, String.Format("%.0f", LeafZ(true)));
			Put(mo, -700, 608 + OFF, 180);
		}
		if (S()) GoT(mo, -1012, 608);
		if (S()) Use(mo, 180);
		if (S()) Wait(50);
		if (S())
		{
			Check("theDoorOpensByUse", LeafZ(true) >= 88, String.Format("its head %.0f", LeafZ(true)));
			Vector3 at = mo.pos;
			mo.SetOrigin((-700, at.y, at.z), false);                 // (out of their way)
			double d = Tried("Demon"), k = Tried("HellKnight"), i = Tried("LostSoul");
			mo.SetOrigin(at, false);
			Check("noAnimalThroughTheDoorway", d > -1040 && k > -1040 && i > -1040 && d < -1000 && k < -1000 && i < -1000, String.Format("a demon came to x %.0f, a knight to %.0f, a lost soul to %.0f", d, k, i));
			Next();
		}
		if (S()) GoT(mo, -1100, 608);
		if (S()) { Check("throughTheDoor", mo.pos.x < -1064 && InThen(mo), Where(mo)); Next(); }
		if (S()) GoT(mo, -1108, 640);
		if (S()) GoT(mo, 160 + SPX, -640 + SPY);
		if (S()) { Check("inTheRoom", mo.pos.x < -1152 - 16, Where(mo)); Next(); }
		if (S()) GoT(mo, 152 + SPX, -519 + SPY);
		if (S()) GoT(mo, 96 + SPX, -519 + SPY);
		if (S()) GoT(mo, 96 + SPX, -407 + SPY);
		if (S()) GoT(mo, 84 + SPX, -400 + SPY);
		if (S()) GoT(mo, 84 + SPX, -300 + SPY);
		if (S()) GoT(mo, 120 + SPX, -230 + SPY);
		if (S()) GoT(mo, 212 + SPX, -147 + SPY);
		if (S()) { Check("atTheDesk", specPage && specPage.Distance2D(mo) < 64, Where(mo)); Next(); }
		ReadPage(mo, 0);
		ReadPage(mo, 1);
		ReadPage(mo, 2);
		ReadPage(mo, 3);
		if (S()) { h.said = ""; Use(mo, 90); }
		if (S()) Wait(6);
		if (S()) { Check("thenTheFirstAgain", h.said == AjarStudy27Log.Entry23(0)); Next(); }
		// and out again, the door opened from inside
		if (S()) GoT(mo, 120 + SPX, -230 + SPY);
		if (S()) GoT(mo, 84 + SPX, -300 + SPY);
		if (S()) GoT(mo, 84 + SPX, -400 + SPY);
		if (S()) GoT(mo, 96 + SPX, -519 + SPY);
		if (S()) GoT(mo, 152 + SPX, -519 + SPY);
		if (S()) GoT(mo, 160 + SPX, -640 + SPY);
		if (S()) GoT(mo, -1108, 640);
		if (S()) GoT(mo, -1090, 608);
		if (S()) { if (LeafZ(true) < 56) Use(mo, 0); else Next(); }
		if (S()) Wait(50);
		if (S()) GoT(mo, -990, 608);
		if (S()) { Check("outAgain", mo.pos.x > -1040 && InThen(mo), Where(mo)); Next(); }
		// NOW: shut for good
		if (S()) Put(mo, -940, 608, 180);
		if (S()) Go(mo, -1000, 608);
		if (S()) { h.said = ""; Use(mo, 180); }
		if (S()) Wait(50);
		if (S())
		{
			Check("theSealedDoorDoesNotOpen", abs(LeafZ(false) - 2) < 0.1 && h.said == "", String.Format("its gap %.1f; said '%s'", LeafZ(false), h.said));
			Next();
		}
		if (S()) Push(mo, 180, 50);
		if (S())
		{
			Check("nobodyThroughTheSealedDoor", mo.pos.x > -1040 && !InThen(mo), Where(mo));
			let c = CVar.FindCVar("ajar_done");
			if (c) c.SetInt(1);
			Done();
		}
	}

	// === MODE=5: the tour of the look board (tools/dogs23.py; tools/board23_shots.sh, whose header numbers the
	// shots) ============================================================================================================
	// A camera of its own (AjarTourCam23) at each view for 70 tics from tic 20 (tools/smoke_MAP23_5.cfg shoots every
	// 35: two a shot, the later kept). The player stays at the start, not drawn, no target; NOW's ordinary company is
	// cleared (ClearOrdinary), the specimens THEN and their bones NOW kept. A view is x, y (NOW's), angle, pitch,
	// when: 0 THEN and then NOW from the same spot (THEN is y + OFF), 1 THEN only, 2 NOW only.
	static const double PLACES5[] = {
		600, -200, 110, 0, 0,      // yard: the front, the door, the shelter
		120, 40, 15, 0, 0,         // yard: the glass, the gateway
		300, 224, 180, 0, 0,       // yard: the shelter straight on
		60, 640, 45, 0, 2,         // hall
		700, 1180, 225, 0, 2,      // hall
		-60, 1088, 180, 0, 0,      // runs: the kennels' run
		1280, 1500, 270, 0, 0,     // runs: the stalls' run to its funnel
		784, 520, 270, 0, 0,       // runs: the big run
		40, 1376, 0, 0, 0,         // runs: the isolation run THEN, the antechamber NOW
		-760, 1100, 270, 0, 0,     // pens: into pen 1
		-420, 1180, 250, 0, 0,     // pens: the gates of pens 2 and 3
		1280, 600, 270, 0, 0,      // pens: the stall
		784, -900, 270, 0, 0,      // pens: the crush
		700, 1376, 0, 0, 0,        // pens: the isolation pen THEN, the guard room's end NOW
		-60, 608, 180, 0, 0,       // passages: the kennels' passage
		-700, 600, 90, 0, 0,       // passages: pen 1's hatch, lever and readout
		1500, 200, 180, 0, 0,      // passages: the stalls' passage
		1040, -1400, 180, 0, 0,    // passages: the big run's passage
		40, 1552, 0, 0, 1,         // passages: the isolation passage (THEN)
		600, 224, 180, -14, 0,     // plates 1: LINE 6, THE INSTITUTE
		320, 352, 90, -16, 0,      // plates 2: ANIMAL HOUSE
		144, 352, 90, -20, 0,      // plates 2: the plan (yard)
		496, 752, 270, -12, 2,     // plates 2: the plan (hall)
		-608, 668, 270, -10, 0,    // plates 4: the rules (kennels' passage)
		1376, 218, 270, -28, 0,    // plates 4: the rules (stalls' passage)
		480, 1492, 90, -10, 1,     // plates 4: the rules (isolation passage)
		736, -1364, 270, -12, 0,   // plates 4: the rules (big run's passage)
		-928, 668, 270, -10, 0,    // plates 5: the weigh record
		480, 32, 0, -24, 0,        // plates 6: DO NOT TAP ON THE GLASS
		-1030, 1088, 0, -8, 0,     // plates 6: KEEPERS ONLY (kennels)
		1530, 1376, 180, -8, 0,    // plates 6: KEEPERS ONLY (stalls)
		208, 1610, 270, -8, 1,     // plates 6: KEEPERS ONLY (isolation)
		-352, 1100, 270, -12, 0,   // plates 7: the kennels' name board (between the gates of pens 2 and 3 since rig 3 stands where it was)
		1248, 1024, 0, -12, 0,     // plates 7: the stalls' name board
		480, 1440, 270, -12, 0,    // plates 7: the isolation run's name board
		752, 288, 0, -12, 0,       // plates 7: the big run's name board
		-488, 860, 270, 8, 0,      // things: a bowl at pen 2's hatch, from inside the pen
		-760, 610, 180, 4, 0       // things: a bucket and a store in the kennels' passage
	};
	AjarTourCam23 tourCam;

	void Tour(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (tic == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70, k = 0;
		for (int v = 0; v * 5 < PLACES5.Size(); v++)
		{
			int when = int(PLACES5[v * 5 + 4]);
			int times = when == 0 ? 2 : 1;
			for (int t = 0; t < times; t++)
			{
				k++;
				if (k - 1 != i) continue;
				bool early = when == 1 || (when == 0 && t == 0);
				double x = PLACES5[v * 5], y = PLACES5[v * 5 + 1] + (early ? OFF : 0);
				if (!tourCam) tourCam = AjarTourCam23(Actor.Spawn("AjarTourCam23", (x, y, 0)));
				tourCam.SetOrigin((x, y, FZ(x, y) + 41), false);
				tourCam.angle = PLACES5[v * 5 + 2];
				tourCam.pitch = PLACES5[v * 5 + 3];
				tourCam.ClearInterpolation();
				mo.player.camera = tourCam;
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=%d %s (%d,%d) %d", i, v, early ? "THEN" : "NOW", x, y - (early ? OFF : 0), PLACES5[v * 5 + 2]);
				return;
			}
		}
		if (i == k) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", k);
	}
}

class AjarTourCam23 : Actor        // the tour's eye (MODE=5): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}
