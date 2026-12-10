// MAP28 "Return to Depot", stage 2: the hill (tools/map_return_hill.py; PLAN.md, "MAP28, stage 2: the hill, as built").
// The tests: map28hilltest.zs. Everything else of part 2 is the night lab's (night.zs: the stop's clock, PORTERS' line,
// the deck and its fall) and the then lab's (then.zs: causes, the locked doors' words).
//
// The cave's bolt (Map28Bolt, DoomEdNum 20387, THEN in the transit house; tid 2905): MAP07's lever of the cave, on the
// house's west wall, THEN draws the bolt of the cave door in the ravine, at both times (its sectors, tagged 2905, are
// raised as a long cause's: then.zs). Down only, as MAP07's (Door_Open). Pulled, it says what it did (DRAWN, with the
// bolt's sound); pulled again, ALREADY with the refusal sound. NOW the lever is rusted solid (Map28Voice 4, map28.zs).

class Map28Bolt : AjarThenCause
{
	const DRAWN = "A bolt is drawn, somewhere below.\nThe porters' store, down in the ravine.";
	const ALREADY = "The bolt is drawn already.";
	int refused;               // (the tests) pulls after the first
	override int Settings() { return 2; }
	// its own Activate speaks for it, and its tagged sectors are a 3D floor's control sectors: then.zs keeps silent
	override void BeginPlay() { Super.BeginPlay(); ownSound = true; }
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (setting == 0)
		{
			th.SetCause(self, 1, activator);
			// (Vadim, 2026-12-08: "cannot find what this switch is doing"): the bolt's sound, as an ajarmap.bolted door's
			// (Door_Open at speed 32: the engine's DoorOpenNormal, doors/dr1_open), and where
			if (activator) { activator.A_StartSound("switches/normbutn", CHAN_AUTO); activator.A_StartSound("doors/dr1_open", CHAN_AUTO, 0, 0.7); }
			if (h) h.Say(DRAWN);
			return;
		}
		refused++;
		if (h) h.Say(ALREADY);
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}

// The bridge is blown, not levered (Vadim, 2026-12-08: "It's very non-realistic"; he chose the blasting box). THEN the
// footbridge is condemned and wired: a blasting box on the hillside south of the deck (tools/map_return_hill.py BOX; it
// stood on the stump's porch until Vadim's note of 2026-12-09, "a little bit further from explosion"), its plunger
// (Map28Plunger, tid args[3]) on top, the cable to the deck, the charges on the trestle, a striped barrier with the
// notice across the deck's south end (line id args[1]). Pushed (a USE on the box's sides): the handle goes down with a
// click; half a second on, six charges go off along THEN's deck at its bents (Doom's rocket explosion and sound, 3 tics
// apart); with the first the cause is set (both decks fall, as the night lab's NightDeck) and the barrier is blown
// away (its mid texture, its blocking, its words); NOW its notice's fallen board (Map28Board) goes with it, by the
// cause's setting. The explosions are THEN only and hurt nobody: Map28Boom is no
// missile and calls no A_Explode or RadiusAttack, only shows the sprite and plays the sound. Pushed again: the
// charges are spent. args[2] the deck's length north from the barrier's line.
class Map28Blast : NightFelled
{
	const GOES = "The bridge goes down.\nForty years on, it is long gone.";
	const SPENT = "The charges are spent.\nNothing raises the bridge again.";
	const DELAY = 17;          // half a second from the click to the first charge
	const GAP = 3;
	const CHARGES = 6;
	static const int ALONG[] = { 8, 64, 64, 128, 128, 184 };
	int pushedAt, shots, firedAt;
	bool pushed;
	Actor by;
	Map28Plunger plunger;
	Line barrier;

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		let it = level.CreateLineIdIterator(args[1]);
		int i = it.Next();
		if (i >= 0) barrier = level.lines[i];
		if (barrier && barrier.sidedef[1])                 // its back, the card's blank side, on the deck's side
		{
			int k = Deckward(barrier, 0) ? 0 : 1;
			barrier.sidedef[k].SetTexture(Side.mid, TexMan.CheckForTexture("AJ28HBB", TexMan.Type_Any));
		}
		let pi = level.CreateActorIterator(args[3], "Map28Plunger");
		plunger = Map28Plunger(pi.Next());
	}

	// is side k of line l the side towards the deck (north of the barrier, where args[2] runs)?
	bool Deckward(Line l, int k)
	{
		Vector2 mid = (l.v1.p + l.v2.p) / 2;
		Sector s = k == 0 ? l.frontsector : l.backsector;
		return s && level.PointInSector(mid + (0, 8)) == s;
	}

	override void Activate(Actor activator)
	{
		if (pushed && shots < CHARGES) return;               // (the charges going off)
		if (!pushed && setting == 0)
		{
			pushed = true;
			pushedAt = level.maptime;
			by = activator;
			if (plunger) { plunger.frame = 1; plunger.A_StartSound("switches/normbutn", CHAN_AUTO); }
			return;
		}
		refused++;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(SPENT);
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}

	override void Tick()
	{
		Super.Tick();
		if (!pushed || shots >= CHARGES || !barrier) return;
		int t = level.maptime - pushedAt - DELAY;
		if (t < 0 || t % GAP) return;
		// the bents: both sides of the deck, at its ends and every 64 between (ALONG), the charges under the edge beam
		Vector2 a = barrier.v1.p, b = barrier.v2.p;
		double x = shots % 2 ? max(a.x, b.x) + 4 : min(a.x, b.x) - 4;
		Vector2 p = (x, a.y + ALONG[shots] * args[2] / 192.);
		Actor.Spawn("Map28Boom", (p, level.PointInSector(p).floorplane.ZAtPoint(p) - 24));
		if (shots == 0) Blow();
		shots++;
	}

	void Blow()
	{
		firedAt = level.maptime;
		let th = AjarThenHandler.Get();
		if (th) th.SetCause(self, 1, by);
		TextureID none;
		none.SetNull();
		for (int k = 0; k < 2; k++) if (barrier.sidedef[k]) barrier.sidedef[k].SetTexture(Side.mid, none);
		barrier.flags &= ~(Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_BLOCK_PLAYERS);
		barrier.special = 0;
		Vector2 mid = (barrier.v1.p + barrier.v2.p) / 2;
		for (int j = 0; j < 8; j++)                          // its boards and splinters thrown
		{
			Vector2 p = mid + (frandom(-50, 50), frandom(-4, 4));
			let d = Actor.Spawn("NightDebris", (p, level.PointInSector(p).floorplane.ZAtPoint(p) + frandom(8, 36)));
			if (!d) continue;
			d.vel = (frandom(-3, 3), frandom(-5, -1), frandom(2, 6));
			d.frame = random(0, 3);
		}
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(GOES);
	}
}

class Map28Boom : Actor        // one charge going off: Doom's rocket explosion, its sound; no damage to anyone
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +DONTSPLASH }
	States { Spawn: MISL B 8 Bright; MISL C 6 Bright; MISL D 4 Bright; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_StartSound("weapons/rocklx", CHAN_AUTO, 0, 1.0, 0.5);
	}
}

class Map28Plunger : Actor     // the box's plunger, turning to the eye: frame A up, B pushed down (by Map28Blast)
{
	Default { Scale 0.5; +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +DONTSPLASH }
	States { Spawn: AJBP A -1; Stop; Sprites: AJBP B -1; Stop; }
}

// NOW: the barrier's notice forty years on, at the deck's south end where the barrier stands THEN (Vadim, 2026-12-09:
// "Still demolition sign on the wrong side of the bridge in the future."; tools/map_return_hill.py BOARD_AT): its board
// fallen from the east post, lying east along the hillside's edge beside the deck's mouth; a wall sprite each way:
// args[0] 0 its face (south, to the hillside), 1 its back (north, to the deck). args[1] the bridge's cause (Map28Blast):
// once it is set the barrier was blown away on the 13th, and nothing of it lies here forty years on: the board is not
// shown while the cause stands set (each tic, from the setting: so after a save and load too). Nothing at the knoll end.
class Map28Board : Actor
{
	AjarThenCause cause;
	Default { Scale 0.5; +WALLSPRITE +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +DONTSPLASH }
	States { Spawn: AJBW A -1; Stop; Sprites: AJBW B -1; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 1);
	}
	override void Tick()
	{
		Super.Tick();
		if (!cause && args[1])
		{
			let th = AjarThenHandler.Get();
			if (th) cause = th.FindCause(args[1]);
		}
		bInvisible = cause && cause.setting != 0;
	}
}

// The goods cellar on the low road (tools/map_return_hill.py cellar(); PLAN.md, "MAP28: the goods cellar, as built"). The
// porters' goods hoist: a car too small and too low to ride, holding one frame (129 THEN; its twin 109 NOW in the car's
// wreck). THEN's car and NOW's wreck are one sector tag (args[0]), so lift.zs's rule moves them as one: whatever stands
// at the landing or at home THEN, the wreck stands there NOW at the same moment (as the bridge's fall in this level),
// and LiftTick keeps the frames and a hung door on their floors. Map28Hoist is the call button on the landing THEN (an
// AjarLiftButton, so that lift.zs finds the car's sectors): a press brings the car up to the landing (args[1]) unless it
// is on its way or there already; at the landing it stands args[3] tics and goes home (args[2]) by itself; args[4] the
// speed (FloorAndCeiling_RaiseByValue / LowerByValue: lift.zs's LiftSend at a speed of its own). It does not set off home
// while anybody stands in its mouth at either time (THEN's car and NOW's wreck would part: the engine holds a car only
// where something stands in it); whatever steps into the mouth as it leaves holds that copy there (the engine's doing,
// as lift.zs says) until the mouth is clear, and the two meet again at home. lift.zs keeps the frames and the door hung
// in them on the car's floor, and refuses a press at the frame from a floor the car is not at (reach.zs).
class Map28Hoist : AjarLiftButton
{
	const ON_ITS_WAY = "The hoist is on its way.";
	const HERE = "The hoist is here.\nIt goes back down to the cellar by itself.";
	int upSince;               // the tic (+ 1) the car came to stand at the landing; 0 while it is anywhere else
	Array<int> cars;           // the car's sectors (both times)
	Array<AjarFrame> frames;   // the frames in them
	int calls, refused, sentHome;      // (the tests)

	AjarHandler H() { return AjarHandler(EventHandler.Find("AjarHandler")); }
	double At() { let h = H(); return h ? h.LiftAt(args[0]) : 0; }
	bool Moving() { let h = H(); return h && h.LiftMoving(args[0]); }
	bool Up() { return !Moving() && abs(At() - args[1]) < 0.5; }
	bool Home() { return !Moving() && abs(At() - args[2]) < 0.5; }

	bool Send(double z)
	{
		let h = H();
		if (!h || Moving()) return false;
		double d = z - At();
		if (abs(d) < 0.5) return false;
		level.ExecuteSpecial(d > 0 ? 96 : 95, null, null, false, args[0], args[4] > 0 ? args[4] : AjarHandler.LIFT_SPEED, int(abs(d) + 0.5));
		A_StartSound("plats/pt1_strt", CHAN_AUTO);
		return true;
	}

	override void Activate(Actor activator)
	{
		let h = H();
		if (!h) return;
		if (Up())
		{
			refused++;
			h.Say(HERE);
			return;
		}
		if (!Home())                // on its way (or held in its shaft by something in its mouth)
		{
			refused++;
			h.Say(ON_ITS_WAY);
			if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
			return;
		}
		calls++;
		Send(args[1]);
		if (activator) activator.A_StartSound("switches/normbutn", CHAN_AUTO);
	}

	// is a's body in one of the car's sectors, at the car's height?
	bool InTheMouth(Actor a)
	{
		for (int i = 0; i < 4; i++)
		{
			Vector2 c = a.pos.xy + ((i & 1) ? a.radius : -a.radius, (i & 2) ? a.radius : -a.radius);
			Sector s = level.PointInSector(c);
			if (cars.Find(s.Index()) < cars.Size() && a.pos.z < s.ceilingplane.ZatPoint(c) && a.pos.z + a.height > s.floorplane.ZatPoint(c)) return true;
		}
		return false;
	}

	bool MouthClear()
	{
		for (int k = 0; k < frames.Size(); k++)
		{
			let it = BlockThingsIterator.Create(frames[k], 96);
			while (it.Next())
			{
				let a = it.thing;
				if (a && a.health > 0 && (a.player || a.bIsMonster) && InTheMouth(a)) return false;
			}
		}
		return true;
	}

	override void Tick()
	{
		Super.Tick();
		if (!cars.Size())
		{
			let it = level.CreateSectorTagIterator(args[0]);
			int i;
			while ((i = it.Next()) >= 0) cars.Push(i);
			let fi = ThinkerIterator.Create("AjarFrame");
			AjarFrame f;
			while (f = AjarFrame(fi.Next())) if (cars.Find(f.CurSector.Index()) < cars.Size()) frames.Push(f);
		}
		if (Up())
		{
			if (!upSince) upSince = level.maptime + 1;
			else if (level.maptime + 1 - upSince >= args[3] && MouthClear() && Send(args[2])) { sentHome++; upSince = 0; }
		}
		else upSince = 0;
	}
}
