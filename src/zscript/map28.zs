// MAP28 "Return to Depot" (tools/map_return.py; PLAN.md, "MAP28, stage 1: the hall, as built"). The tests: map28test.zs.
//
// The 15th's minute (Map28Scene, named in MAP28's MAPINFO; on quarter.zs QuarterScene's pattern): at the level's start
// the cast in the machine hall on the 15th (SIDE, y + 8192) is set going as it was at 11.45, each with the player as its
// target, and the stillness (quarter.zs AjarStillness) takes it at once, before anything of it has moved:
//   the mancubus's row of three on its way west to f1 (the hall's west wall, south of the doorways),
//   a rocket (the revenant's, by the scene's word) and the revenant's homing missile on their way east to f2,
//   two imp balls, one east over the desk, one into the machine's flank,
//   a lost soul in mid-charge at the mouth, the demons and imps in mid-stride round the desk, a cacodemon in the air;
//   the baron stands with his back to BLUE's far side (the south wall, east of the clock), the hell knight by f2.
// BLUE hung in f1 (or f2): the shots come out of BLUE's far side into the baron's back, and he turns on the one whose
// shot it was. Monsters missing at a lower skill are left out; their shots with them.
// Coordinates are the hall's own (map_return.py's L(): MAP25's local frame, its south-west corner at (OX, OY) NOW).

class Map28Scene : EventHandler
{
	const OX = -128;
	const OY = 3584;
	const SY = 8192;            // SIDE's y, from NOW's
	// the cast's tids (map_return.CAST_PLACES, in that order)
	const IMP1 = 2801;          // (348,400) east, (720,400) west, (250,90) north-east, (760,610) south-west
	const IMP2 = 2802;
	const IMP3 = 2803;
	const IMP4 = 2804;
	const DEMON1 = 2805;        // (300,280) east, (690,250) west, (512,70) north
	const DEMON2 = 2806;
	const DEMON3 = 2807;
	const SOUL1 = 2808;         // (512,250) charging the mouth; (640,560) in the air
	const SOUL2 = 2809;
	const CACO = 2810;          // (180,620) in the air
	const KNIGHT = 2811;        // (940,300) facing west
	const BARON = 2812;         // (840,72) facing north, his back to BLUE's far side (out of the rocket's splash at f2)
	const FATSO = 2813;         // (330,192) facing west, his row on its way to f1
	const REV = 2814;           // (780,240) facing east, his missile and a rocket on their way to f2
	const FIRST = 2801;
	const LAST = 2814;
	bool staged;
	Array<Actor> missiles;      // what was fired: the mancubus's three, the rocket, the tracer, the imps' balls (those that were fired)
	Actor rocket, tracer;
	Array<Actor> row;           // the mancubus's three
	// the cast as the map placed it (Restage puts it back)
	Array<int> castTid;
	Array<String> castKind;
	Array<double> castX, castY, castZ, castAngle;

	static Map28Scene Get() { return Map28Scene(EventHandler.Find("Map28Scene")); }
	static Actor Tid(int tid) { let it = level.CreateActorIterator(tid); return it.Next(); }
	static Vector2 P(double x, double y) { return (OX + x, OY + y + SY); }     // a point of the hall on the 15th

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || staged) return;
		for (int tid = FIRST; tid <= LAST; tid++)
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

	// a shot from the hall's point (x, y) at height z toward (tx, ty), its shooter `by`; none when `by` is not there
	Actor Fire(class<Actor> kind, Actor by, double x, double y, double z, double tx, double ty, Actor homes = null)
	{
		if (!by) return null;
		let s = Actor.Spawn(kind, (P(x, y), z), ALLOW_REPLACE);
		if (!s) return null;
		s.angle = VectorAngle(tx - x, ty - y);
		s.Vel3DFromAngle(s.Speed, s.angle, 0);
		s.target = by;
		s.tracer = homes;
		missiles.Push(s);
		return s;
	}

	void Stage(Actor player)
	{
		staged = true;
		missiles.Clear();
		row.Clear();
		let fatso = Tid(FATSO), rev = Tid(REV), imp3 = Tid(IMP3), imp4 = Tid(IMP4);
		QuarterScene.Walking(Tid(IMP1), player, 1);
		QuarterScene.Walking(Tid(IMP2), player, 3);
		QuarterScene.Walking(imp3, player, 2);
		QuarterScene.Walking(imp4, player, 0);
		QuarterScene.Walking(Tid(DEMON1), player, 3, 0, 10);      // east, mid-stride
		QuarterScene.Walking(Tid(DEMON2), player, 1, 4, 10);      // west
		QuarterScene.Walking(Tid(DEMON3), player, 2, 2, 8);       // north, toward the desk
		QuarterScene.Walking(Tid(SOUL2), player, 0);
		QuarterScene.Walking(Tid(CACO), player, 0);
		QuarterScene.Walking(Tid(KNIGHT), player, 1);
		QuarterScene.Walking(Tid(BARON), player, 2, 1, 8);        // north-east, across BLUE's far side (and clear of f2's splash)
		QuarterScene.Walking(fatso, player, 2);
		QuarterScene.Walking(rev, player, 1);
		let soul = Tid(SOUL1);
		if (soul)                                // in mid-charge at the mouth: A_SkullAttack's flight
		{
			soul.target = player;
			Vector2 m = P(512, 330);
			soul.angle = VectorAngle(m.x - soul.pos.x, m.y - soul.pos.y);
			soul.bSkullFly = true;
			soul.Vel3DFromAngle(20, soul.angle, 0);
			State s = soul.MissileState;
			if (s && s.NextState && s.NextState.NextState) soul.SetState(s.NextState.NextState);
			soul.bAmbush = false;
		}
		for (int k = 0; k < 3; k++)              // the row, west to f1 (y 160..224)
		{
			let s = Fire("FatShot", fatso, 70 + 80 * k, 192, 28, -200, 192);
			if (s) row.Push(s);
		}
		rocket = Fire("Rocket", rev, 950, 192, 32, 1200, 192);                  // east to f2 (y 160..224)
		tracer = Fire("RevenantTracer", rev, 870, 200, 40, 1200, 200, player);  // east, homing on him
		Fire("DoomImpBall", imp3, 290, 112, 32, 1100, 112);                     // east over the dais, at nothing
		Fire("DoomImpBall", imp4, 730, 580, 32, 512, 300);                      // south-west, into the machine's flank
		// held at once, before anything of it has moved a step (the clocked door hangs in the machine from the start)
		let still = AjarStillness.Get();
		if (still)
		{
			if (!still.ready) still.Setup();
			still.Update();
		}
	}
}

// The goods door's words (map_return.py: VOICE_T 20386; the lines of the door's faces set it off, Thing_Activate):
// args[0] 1 the 13th's, bolted on the post's side (said from the corridor while it is shut; args[1] its sector tag),
// 2 the 15th's, sealed for the experiment (said from either side); 3 the check frame's room's door, held (said while it is shut);
// 4 the cave's lever in the transit house NOW (map_return_hill.py, tid 2907): rusted solid; 5 the barrier across the
// footbridge's south end THEN (tid 2908): condemned, wired to be blown (the blast takes the barrier, map28hill.zs);
// NOW in the court (Vadim's notes of 2026-12-09): 6 the gate across the roof steps' head (tid 2918), rusted shut, 8 the
// stile's door (tid 2916), nailed shut; 7 the blasting box on the hillside (tid 2917), rusted through.
class Map28Voice : Actor
{
	const BOLTED = "Bolted on the other side.\nIt opens from the post.";
	const SEALED = "Sealed for the experiment.\nIt stays shut today.";
	const HELD = "The door is held while the frame is live.\nIt opens when the frame is empty.";
	const RUSTED = "The lever is rusted solid.";
	const CONDEMNED = "The footbridge is condemned.\nIt is wired to be blown on the 16th.";
	// NOW (Vadim's notes of 2026-12-09): the court's gate (6), the rusted blasting box (7), the stile's door (8)
	const GATE_RUSTED = "The gate is rusted shut.";
	const BOX_RUSTED = "The blasting box is rusted through.";
	const NAILED = "The door is nailed shut.";
	int said;                  // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	bool Open()
	{
		let it = level.CreateSectorTagIterator(args[1]);
		int n = it.Next();
		if (n < 0) return false;
		Sector s = level.sectors[n];
		return s.ceilingplane.ZAtPoint(s.centerspot) > s.floorplane.ZAtPoint(s.centerspot) + 8;
	}

	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		if ((args[0] == 1 || args[0] == 3) && Open()) return;     // (4 to 8 have no door: args[1] 0 would find any sector)
		said++;
		h.Say(args[0] == 1 ? BOLTED : args[0] == 3 ? HELD : args[0] == 4 ? RUSTED : args[0] == 5 ? CONDEMNED
			: args[0] == 6 ? GATE_RUSTED : args[0] == 7 ? BOX_RUSTED : args[0] == 8 ? NAILED : SEALED);
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}

// The wing's watcher (named in MAP28's MAPINFO): the checkpoint's words, and the interlock of the check frame's room (map_return.py:
// the room's door, sector tag 2870 on both days):
// the door stands open (its head at OPEN_Z) while the check frame is empty, and is held shut on the 15th and the 13th alike while
// anything hangs in it (the clocked door in 142, its leaf in 122). It moves as Ceiling_MoveToValue moves a ceiling,
// which does not crush: it waits while something stands under it, and goes on when that has gone.
class Map28Rig : EventHandler
{
	const TAG = 2870;
	const OPEN_Z = 92;          // the corridor's and the room's floor is -20; the doorway 112 high
	const SHUT_Z = -20;
	const SPEED = 32;           // (eighths of a unit a tic: 4 a tic, the door shut in 28 tics)
	AjarHandler h;
	int going;                  // what it was last told: 1 open, -1 shut, 0 nothing yet
	int shuts, opens;           // (the tests)

	static Map28Rig Get() { return Map28Rig(EventHandler.Find("Map28Rig")); }

	bool Live()
	{
		AjarFrame a = h.FindFrame(142), b = h.FindFrame(122);
		return (a && a.door) || (b && b.door);
	}

	// the door's head now, at the copy dy (4096 the 13th, 8192 the 15th)
	static double HeadAt(double dy)
	{
		Vector2 p = (1384, 4352 + dy);
		Sector s = level.PointInSector(p);
		return s.ceilingplane.ZAtPoint(p);
	}
	static bool Shut(double dy) { return HeadAt(dy) <= SHUT_Z + 0.5; }
	static bool Open(double dy) { return HeadAt(dy) >= OPEN_Z - 0.5; }

	// The checkpoint's words (the turnstile, a squeeze: x 1168..1184, y 4384..4432 on both days): ajar.zs Squeeze says
	// them only when the engine leaves the squeeze's line as the player's BlockingLine, which a player walking straight
	// in does not (theatre25.zs StileTick found the same): so they are said here, in ajar.zs's words.
	int squeezeSaidAt, squeezeSays;
	void Checkpoint()
	{
		let mo = players[consoleplayer].mo;
		if (!mo || !h.carried || (squeezeSaidAt && level.maptime - squeezeSaidAt < 105)) return;
		if (mo.pos.x < 1168 - mo.radius - 8 || mo.pos.x > 1184 + mo.radius + 8) return;
		double y = mo.pos.y - 4096 * (mo.pos.y > 4096 + 4944 ? 2 : 1);
		if (mo.pos.y < 4096 + 848 || y < 4384 - 8 || y > 4432 + 8) return;
		squeezeSaidAt = level.maptime ? level.maptime : 1;
		squeezeSays++;
		h.Say("The " .. h.carried.Label() .. " door will not go through here.\nYou would have to leave it behind.");
	}

	// MAP28's music (Vadim, 2026-12-08: "music - could you arrange two random pieces? If I don't like we try other
	// ones."): AJM_ENF4 where Doom's company is, AFTER, on the 15th and NOW (the mapinfo's, for NOW and AFTER; SIDE by
	// SetSideMusic), AJM_ENS4 on the night of the 13th, THEN. then.zs changes it with the time, at once (a change by
	// event: PLAN.md, "Music: a change by place waits until the one playing has had 30 seconds"); nothing changes it
	// by place here.
	const NIGHT_MUSIC = "AJM_ENS4";
	const DAY_MUSIC = "AJM_ENF4";
	bool musicSet;

	// The arrival (task map28-night-company, 2026-12-25; map_return.py ARRIVAL): the first tic he stands THEN the long cause
	// is set, on which the company that came through the check frame after him comes in its room (ajarmap.ambush cause 63,
	// as MAP24's: map24.zs COMPANY), 20 to 45 tics later; when the first of it is there the level says so, once.
	const ARRIVAL = 2996;
	const CAME_THROUGH = "Something came through after you.";
	bool arrivalSet, arrivalSaid, arrivalTogether;
	int arrivalN;               // its ambushers when the cause was set
	int arrivalSays, arrivalSetAt, arrivalSaidAt;     // (the tests)
	// They come in one tic, the first one's: each had its own 20 to 45, and in this small room one that was there already
	// stood on another's place, which then came only when that was free (measured 2026-12-25)
	bool SameTic()
	{
		int least = -1;
		for (int pass = 0; pass < 2; pass++)
		{
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next()))
			{
				if (a.args[0] != 63 || a.args[4] != ARRIVAL * 16 + 1) continue;
				if (!a.armed) return false;
				if (pass) a.wait = least;
				else if (least < 0 || a.wait < least) least = a.wait;
			}
		}
		return true;
	}
	static int ArrivalWaiting()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) if (a.args[0] == 63 && a.args[4] == ARRIVAL * 16 + 1) n++;
		return n;
	}
	void ArrivalTick()
	{
		if (arrivalSaid) return;
		if (arrivalSet)
		{
			if (!arrivalTogether) arrivalTogether = SameTic();
			if (ArrivalWaiting() >= arrivalN) return;
			arrivalSaid = true;
			arrivalSays++;
			arrivalSaidAt = level.maptime;
			h.Say(CAME_THROUGH);
			return;
		}
		let th = AjarThenHandler.Get();
		let mo = players[consoleplayer].mo;
		if (!th || !th.ready || !mo || mo.health <= 0 || th.when.TimeOf(mo.pos.xy) != AjarThen.T_THEN) return;
		let c = th.FindCause(ARRIVAL);
		if (!c) return;
		arrivalN = ArrivalWaiting();
		arrivalSetAt = level.maptime;
		th.SetCause(c, 1, null);
		arrivalSet = true;
	}

	override void WorldTick()
	{
		if (!musicSet)
		{
			let th = AjarThenHandler.Get();
			if (th) { th.SetThenMusic(NIGHT_MUSIC); th.SetSideMusic(DAY_MUSIC); musicSet = true; }
		}
		if (!h) h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		ArrivalTick();
		Checkpoint();
		int want = Live() ? -1 : 1;
		let it = level.CreateSectorTagIterator(TAG);
		int n;
		bool busy = false, there = true;
		while ((n = it.Next()) >= 0)
		{
			Sector s = level.sectors[n];
			double z = s.ceilingplane.ZAtPoint(s.centerspot);
			if (want != going && s.ceilingdata) { s.ceilingdata.Destroy(); }     // (turned round mid-way)
			if (s.ceilingdata) busy = true;
			if (want < 0 ? z > SHUT_Z + 0.5 : z < OPEN_Z - 0.5) there = false;
		}
		if (want == going && (busy || there)) return;
		if (there) { going = want; return; }
		level.ExecuteSpecial(47 /* Ceiling_MoveToValue */, null, null, false, TAG, SPEED, abs(want < 0 ? SHUT_Z : OPEN_Z), want < 0 && SHUT_Z < 0 ? 1 : 0);
		if (want != going) { if (want < 0) shuts++; else opens++; }
		going = want;
	}
}
