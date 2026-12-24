// MAP21 "In the Long Run" (tools/map_longrun.py; PLAN.md, "MAP21 "In the Long
// Run""): the level's own script, and its checks (LongRunTest, below).
// THEN is NOW + (0, 8192). Frames NOW / THEN: 102/122 the test frame in the
// machine hall (the clocked door's alone at both times; it hangs there at the
// start), 101 the machine's NOW, which takes no door (CLOCK_SHUT; THEN the
// machine's shutter is down, no frame), 103/123 the corridor's first stretch (NOW the
// clocked door's alone), 104/124 its south end (any door), 105/125 the cellar's
// landing, 108/128 the goods bay, 106/126 optics, 110/130 the lobby; 190 the
// brass frame HOME in the night room THEN (plain brass, any door since 2026-12-10, only GREEN makes the way out;
// no twin). A colour door
// hung leads to its far side at the frame's time: RED the lobby (both times),
// BLUE the vestibule NOW / the pass office THEN, GREEN the night room. Causes (then.zs): 11 the valve (0 shut,
// 1 open; found open), 12 the belt (0 standing, found; 1 running), 13 the beam
// (0 off, 1 A, 2 B, 3 C; found at C), 14 the goods lift (0 down, found; 1 up: the generator's section 7b), beside
// the main chain.

// The machine's desk (thing 20187, one, NOW; its panel's line does
// Thing_Activate on it at both times). NOW it is smashed. THEN it is locked off
// for the night: the machine stays dark all level and is first run in MAP25
// (PLAN.md, "MAP21: the forty-year door in a test frame, a rough version").
class AjarLongRunDesk : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		let w = AjarThen.Find();
		if (!h || !w || !activator) return;
		h.Say(w.InThen(activator.pos.xy) ? "Locked off for the night.\nExperiment 1 is tomorrow." : "The desk is smashed.\nNothing on it works now.");
	}
}

// The night keys' box (thing 20585, THEN, by the brass shutter in the hall's north wall: post21.key_box). With
// keys 1 and 2 both are turned and stay turned (`turned`), and the shutter goes up onto the night room for good,
// with its sound and nothing else (the graph's walk hallT <-> nightT, puzzle21.test_frame).
class AjarNightKeys : Actor
{
	const SHUTTER = 2101;
	const OPEN_H = 128;        // the shutter up: its ceiling over its floor (the night room is 160 high)
	const SPEED = 4;           // units a tic
	bool turned;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h || !activator) return;
		if (turned) { h.Say("Both keys are turned.\nThe shutter stays up."); return; }
		bool k1 = h.Has(activator, 1), k2 = h.Has(activator, 2);
		if (!k1 || !k2)
		{
			h.Say(!k1 && !k2 ? "Two keys turn here: 1 and 2." : !k1 ? "Key 1 is missing." : "Key 2 is missing.");
			A_StartSound("*usefail", CHAN_AUTO);
			return;
		}
		turned = true;
		ShowTurned();
		h.Say("You turn both keys.\nThe duty room's shutter goes up.");
		A_StartSound("doors/dr1_open", CHAN_AUTO, 0, 1, ATTN_NORM);
	}

	// the box's front: both keys in their locks, turned (the line has the thing's tid as its id)
	void ShowTurned()
	{
		TextureID tex = TexMan.CheckForTexture("AJ21KB1", TexMan.Type_Any);
		let li = level.CreateLineIDIterator(tid);
		int i;
		while ((i = li.Next()) >= 0)
			for (int k = 0; k < 2; k++)
			{
				Side sd = level.lines[i].sidedef[k];
				if (sd && TexMan.GetName(sd.GetTexture(Side.bottom)) ~== "AJ21KB0") sd.SetTexture(Side.bottom, tex);
			}
	}

	override void Tick()
	{
		Super.Tick();
		if (!turned) return;
		let si = level.CreateSectorTagIterator(SHUTTER);
		int i;
		while ((i = si.Next()) >= 0)
		{
			Sector s = level.sectors[i];
			double goal = s.floorplane.ZAtPoint(s.centerspot) + OPEN_H;
			if (s.ceilingplane.ZAtPoint(s.centerspot) < goal - 0.01)
				s.MoveCeiling(SPEED, s.ceilingplane.PointToDist(s.centerspot, goal), -1, 1, false);
		}
	}

	static AjarNightKeys Get() { return AjarNightKeys(ThinkerIterator.Create("AjarNightKeys").Next()); }
}

// The first time each long cause is changed, one line says it the long way.
class AjarLongRun : EventHandler
{
	const VALVE = 11; const BELT = 12; const BEAM = 13; const CARLIFT = 14;
	bool told[3];
	bool liftTold[2];          // the goods lift: each of its two lines once (down again is news too: what NOW has lost)

	static string LineFor(int tid, int s)
	{
		if (tid == VALVE) return s == 0 ? "The valve was never opened." : "The valve has stood open for forty years.";
		if (tid == BELT) return s == 1 ? "The belt has run for forty years." : "The belt has never run.";
		if (tid == CARLIFT) return s ? "The goods lift has stood at the landing for forty years." : "The goods lift was never called up.";
		if (s == 0) return "The beam was never switched on.";
		return String.Format("The beam has been on wall %s for forty years.", s == 1 ? "A" : s == 2 ? "B" : "C");
	}

	override void WorldTick()
	{
		if (!(level.mapname ~== "MAP21")) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		for (int i = 0; i < 3; i++)
		{
			if (told[i]) continue;
			let c = th.FindCause(VALVE + i);
			if (!c || !c.timesSet) continue;
			told[i] = true;
			if (h) h.Say(LineFor(c.tid, c.setting));
		}
		let g = th.FindCause(CARLIFT);
		if (g && g.timesSet && !liftTold[g.setting ? 1 : 0])
		{
			liftTold[g.setting ? 1 : 0] = true;
			if (h) h.Say(LineFor(CARLIFT, g.setting));
		}
	}
}

// === The causes made readable (PLAN.md, "MAP21: the causes made readable") ==========================
// THEN the device does the thing, small; NOW its wreck is at the same spot and the result where it was
// putting it. Things placed by tools/map_longrun.py (sections 4 to 6).

// A crate of the goods-in (AjarGoodsIn): THEN, on the belt.
class AjarGoodsCrate : AjarCrate
{
	AjarOldCrate twin;         // NOW: the same crate in dust, while the belt never ran
	int cameOut;               // the tic it came out of the flap into the bay (0: it stood there at the start)
	int fell;                  // the tic it went over the hatch's edge
}

// NOW: a crate that stood on the belt forty years ago and still does, grey-brown with dust. Solid, 32 high.
class AjarOldCrate : Actor
{
	Default { Radius 16; Height 32; Mass 1000; +SOLID +NOBLOOD +DONTTHRUST +NOTAUTOAIMED }
	States { Spawn: AJB0 A -1; Stop; }
	override void PostBeginPlay() { Super.PostBeginPlay(); A_SetTranslation('AjarDustCrate'); }
}

// The goods-in (thing 20188, THEN, in the dark alcove behind the bay's flap; args: the belt's cause, the
// crates standing on the belt at the start, their spacing along it, how far the flap's wall is east of it).
// THEN the crates stand on the belt as found; while it runs they ride east and drop into the hatch, where
// each is gone with a thud, and a new one comes out of the flap each time the last is `spacing` clear of
// it; the belt hums. NOW, while the belt stands (it never ran), each crate standing on it in the bay THEN
// stands on it NOW at the same spot, in dust (AjarOldCrate; it waits while something stands there NOW);
// while it runs there are none (they are in the heap).
class AjarGoodsIn : Actor
{
	const DROP = 24;           // a crate this far under the belt has gone over the hatch's edge
	const MOST = 8;
	AjarThenCause cause;
	AjarThen when;
	Array<AjarGoodsCrate> crates;
	AjarGoodsCrate last;
	int made, gone;            // (the tests) crates come out of the flap, crates gone into the hatch
	Array<int> rides;          // (the tests) tics from the flap to the hatch's edge, a crate each
	bool hum;

	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	double FlapX() { return pos.x + args[3]; }
	static AjarGoodsIn Get() { return AjarGoodsIn(ThinkerIterator.Create("AjarGoodsIn").Next()); }

	AjarGoodsCrate Make(double x)
	{
		let c = AjarGoodsCrate(Spawn("AjarGoodsCrate", (x, pos.y, pos.z)));
		if (c) { crates.Push(c); last = c; }
		return c;
	}

	// Is the crate's place NOW free of anything solid?
	bool Clear(Vector3 p)
	{
		let it = BlockThingsIterator.CreateFromPos(p.x, p.y, p.z, 32, 16, false);
		while (it.Next())
		{
			let a = it.thing;
			if (!a.bSolid || a is "AjarOldCrate") continue;
			if (abs(a.pos.x - p.x) < a.radius + 16 && abs(a.pos.y - p.y) < a.radius + 16 && a.pos.z < p.z + 32 && a.pos.z + a.height > p.z) return false;
		}
		return true;
	}

	override void Tick()
	{
		Super.Tick();
		if (!cause)
		{
			let th = AjarThenHandler.Get();
			if (!th || !th.ready) return;
			cause = th.FindCause(args[0]);
			when = th.when;
			if (!cause || !when) { cause = null; return; }
			for (int k = 1; k <= args[1]; k++) Make(pos.x + args[2] * k);
		}
		bool running = cause.setting == 1;
		if (running != hum)
		{
			hum = running;
			if (hum) A_StartSound("plats/pt1_mid", CHAN_BODY, CHANF_LOOPING, 0.45, ATTN_NORM, 0.6);
			else A_StopSound(CHAN_BODY);
		}
		if (running && crates.Size() < MOST && (!last || last.bDestroyed || last.pos.x - pos.x >= args[2]))
		{
			let c = Make(pos.x);
			if (c) { c.cameOut = -1; made++; }
		}
		bool autotest = CVar.GetCVar("ajar_autotest").GetInt() != 0;
		for (int i = crates.Size() - 1; i >= 0; i--)
		{
			let c = crates[i];
			if (!c || c.bDestroyed) { crates.Delete(i); continue; }
			if (c.cameOut == -1 && c.pos.x >= FlapX()) c.cameOut = max(level.maptime, 1);
			bool over = c.pos.z < pos.z - DROP;
			if (over && !c.fell)
			{
				c.fell = level.maptime;
				if (c.cameOut > 0) rides.Push(c.fell - c.cameOut);
				if (autotest) Console.Printf("AJARTEST info a crate over the hatch's edge at t=%d (%d tics from the flap)", level.maptime, c.cameOut > 0 ? c.fell - c.cameOut : -1);
			}
			if (over && c.pos.z <= c.floorz + 0.5)
			{
				c.A_StartSound("plats/pt1_stop", CHAN_AUTO, 0, 1, ATTN_NORM, 0.7);       // a thud, and it is gone
				if (c.twin) c.twin.Destroy();
				c.Destroy();
				crates.Delete(i);
				gone++;
				continue;
			}
			// NOW: on the belt in the bay, while it stands
			bool want = cause.setting == 0 && !over && c.pos.x - c.radius >= FlapX() && abs(c.pos.z - pos.z) < 1;
			if (want)
			{
				Vector3 p = (when.Now(c.pos.xy), c.pos.z);
				if (!c.twin) { if (Clear(p)) c.twin = AjarOldCrate(Spawn("AjarOldCrate", p)); }
				else if ((c.twin.pos.xy - p.xy).Length() > 0.01) c.twin.SetOrigin(p, true);
			}
			else if (c.twin) { c.twin.Destroy(); c.twin = null; }
		}
	}

	// (the tests) the crates THEN standing on the belt in the bay; and NOW's
	int OnBelt()
	{
		int n = 0;
		for (int i = 0; i < crates.Size(); i++)
			if (crates[i] && !crates[i].bDestroyed && crates[i].pos.x - 16 >= FlapX() && abs(crates[i].pos.z - pos.z) < 1) n++;
		return n;
	}
}

// NOW: the heap's rumble while the cause's sectors move (thing 20192; args: the cause).
class AjarRumble : Actor
{
	AjarThenCause cause;
	bool on;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }
	override void Tick()
	{
		Super.Tick();
		if (!cause)
		{
			let th = AjarThenHandler.Get();
			if (!th || !th.ready) return;
			cause = th.FindCause(args[0]);
			if (!cause) return;
			cause.ownSound = true;     // the rumble speaks for the heap: then.zs's general rule keeps silent
		}
		bool moving = !cause.arrived;
		if (moving == on) return;
		on = moving;
		if (on) A_StartSound("plats/pt1_mid", CHAN_BODY, CHANF_LOOPING, 1, ATTN_NORM, 0.5);
		else { A_StopSound(CHAN_BODY); A_StartSound("plats/pt1_stop", CHAN_AUTO, 0, 1, ATTN_NORM, 0.6); }
	}
}

// A thin stream of water from a pipe's mouth (thing 20191, at both times; args: the cause, the setting it
// falls in, the mouth's height over the floor here, and NOW the tag of the basin whose water it falls onto,
// THEN 0: it falls to the floor and leaves a wet patch 12 out the way the thing faces). MAP21: from the bore of
// the real pipe in the pit (PLAN.md, "MAP21: the pipe is real").
// Shown and hidden by the cause's setting at once; it trickles while shown.
class AjarStream : Actor
{
	AjarThenCause cause;
	AjarBasin basin;
	Actor patch;
	double floorAt;
	bool flowing;
	Default { +NOBLOCKMAP +NOGRAVITY +DONTSPLASH RenderStyle "Translucent"; Alpha 0.9; XScale 1.5; }	// 12 wide: thinner than the bore (14)
	States { Spawn: AJXS ABCD 3 Bright; Loop; }

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		floorAt = pos.z;
		bInvisible = true;
	}
	double Mouth() { return floorAt + args[2]; }
	double Bottom() { return basin && basin.w > floorAt ? basin.w : floorAt; }
	bool Shown() { return flowing; }

	override void Tick()
	{
		Super.Tick();
		if (!cause)
		{
			let th = AjarThenHandler.Get();
			if (!th || !th.ready) return;
			cause = th.FindCause(args[0]);
			if (!cause) return;
			if (args[3])
			{
				let wh = AjarWaterHandler.Get();
				if (wh) basin = wh.BasinOfTag(args[3]);
			}
			else
			{
				patch = Spawn("AjarStreamPatch", (pos.xy + (cos(angle), sin(angle)) * 12, floorAt + 0.3));
				if (patch) patch.bInvisible = true;
			}
		}
		bool on = cause.setting == args[1];
		if (on)
		{
			double b = Bottom();
			if (abs(pos.z - b) > 0.01) SetZ(b);
			scale.y = max(Mouth() - b, 1) / 64.;
		}
		bInvisible = !on;
		if (patch) patch.bInvisible = !on;
		if (on == flowing) return;
		flowing = on;
		if (on) A_StartSound("ajar/water", CHAN_BODY, CHANF_LOOPING, 0.3, ATTN_NORM);
		else A_StopSound(CHAN_BODY);
	}
}

class AjarStreamPatch : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +FLATSPRITE +NOINTERACTION RenderStyle "Translucent"; Alpha 0.85; }
	States { Spawn: AJXP A -1; Stop; }
}

class AjarTourCam21 : Actor        // the pipe views' eye (MODE=41): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}

// NOW: the emitter's wreck on its inlay (thing 20189), where THEN's stands. Not solid, as THEN's is not.
class AjarEmitterWreck : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY }
	// the apparatus's wreck of the emitter (tools/gfx_longrun.py, AJUE D, E, F) in the look args[0] (1 to 3)
	States { Spawn: AJUE D -1; Stop; }
	override void PostBeginPlay() { Super.PostBeginPlay(); frame = 3 + clamp(args[0], 1, 3) - 1; }
}

// The checks: MAP=MAP21 MODE=n tools/smoke.sh.
//   1 the way through, walked: every stage on foot, through the doors, by USE
//     (nothing posed, nothing ridden by script), with the checks on the way
//   2 the three causes set by shots from NOW through the clocked door (posed)
//   3 views (tools/smoke_MAP21_3.cfg shoots every 70 tics)
//   5 the wall over every frame and far side, THEN and NOW (tools/smoke_MAP21_5.cfg shoots every 35 tics)
//  41 the pipe in the pit, real: views from an eye held still (tools/smoke_MAP21_41.cfg shoots every 70 tics)
//  42 the lobby and the gallery THEN as designed: RED's cage, the key board, the street doors' evening light, the
//     board of honour, at both times (views as 41; tools/smoke_MAP21_42.cfg)
//   9 doors beside walls and levers (leaf.zs): the clocked door's leaf in the test frame, at both
//     times alike; real USE presses at each cause's lever with a door hung beside it (RED, the clocked door hung
//     THEN, the clocked door hung NOW and its shadow THEN) from in front of the lever, of its end nearer the frame
//     and of the frame: the leaf (hung on the jamb away from the lever) is not between, the lever moves and the
//     door stays; aimed at the leaf the door comes down, aimed at the empty frame it is hung; NOW
//     the same levers are dead (said what a press does);
//     the desk's panel at both times with the clocked door in the test frame (posed; tools/smoke_MAP21_9.cfg)
//  45 the test frame, the machine shut and the night keys' box: views (tools/smoke_MAP21_45.cfg shoots every 70 tics)
//  46 the goods lift, walked: THEN called, ridden, the stores and the office; NOW the bridge (a secret), the
//     car sent down by a shot through 104, the shaft not run across, the door in
//     hand through the stores and up the stair (TIMEOUT=1200)
//  50 the fought walk (foughtwalk.zs): the walk of mode 1 with the monsters in and no god mode, the hand fighting what it
//     sees; the walk's own checks run with it (tools/fought.sh MAP21 50)
//  47 the goods lift: views (tools/smoke_MAP21_47.cfg shoots every 35 tics, two a view)
//  48 the lodgers of 105 and 108 NOW (every other monster removed; the player posed, the doors hung by USE): each comes
//     out of its frame, is gone while an old door hangs there, back when it goes, never THEN; the kill count (TIMEOUT=600)
class LongRunTest : EventHandler
{
	// MODE=50, the fought walk (foughtwalk.zs): the walk of mode 1 with the monsters in and no god mode; while the hand
	// holds the walk its clock (tic) stands, `played` goes on (the same as tic in every other mode)
	bool fought;
	int played;
	string FoughtPlace(Actor mo) { return String.Format("step %d, %s", step, FoughtArea(mo)); }
	// the part of the level he is in, by time, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		double x = mo.pos.x, y = mo.pos.y;
		string w = InThen(mo) ? "THEN, " : "NOW, ";
		if (InThen(mo)) y -= OFF;
		if (x > LX - 224) return w .. "the lobby";
		if (x < 1032 && y < 784) return w .. "the hall";
		if (x < 1032 && y < 1088) return w .. "the night room";
		if (x < 1304 && y < 784) return w .. "the vestibule";
		if (x < 1312 && y < 1088) return w .. "between rooms";
		if (y > 2240) return w .. "optics";
		if (x < 1312) return w .. (mo.pos.z < -60 ? "the cellar's pit and store" : "the cellar's landing");
		if (x < (y < 864 ? 1524 : 1512)) return w .. (y < 700 ? "the pocket, the corridor's south end" : y < 1400 ? "the corridor's middle" : "the corridor's north end");
		if (y > 864) return w .. (mo.pos.z > 40 ? "the goods bay's gallery" : mo.pos.z < -60 ? "the bay cellar" : "the goods bay");
		return w .. "the goods lift";
	}
	// a door that shut again while he fought before it or in it: USE at it, as a player would; true: pressed
	bool DoorAgain(Actor mo)
	{
		FLineTraceData t;
		mo.LineTrace(mo.angle, 64, 0, TRF_THRUACTORS, 28, data: t);
		if (t.HitType != TRACE_HitWall || !t.HitLine || t.HitLine.special != 12) return false;
		PressUse(mo);
		Info(String.Format("step %d: the door ahead is shut: USE, %s", step, Where(mo)));
		return true;
	}
	int again;                 // the tries more of a leg (MODE=50)
	// a leg that gets nowhere is walked round on foot (foughtwalk.zs, Round), as in MAP30; not while a door he pressed
	// goes up; and the leg's own patience (Go) stands meanwhile, for so long at most
	int led, pressedAt;
	bool LedRound(PlayerPawn mo)
	{
		if (!fought || led > 700 || (again && tic - pressedAt < 70) || !AjarFoughtWalk.Get().Round(mo, walkGoal)) return false;
		led++;
		bestAt = tic;
		return true;
	}

	const OFF = 8192;
	const LX = 2560;
	const WALKKEY = 0x1900;
	const VALVE = 11; const BELT = 12; const BEAM = 13; const CARLIFT = 14;
	const BASIN = 2110;
	const PIT = -200;
	int tic, checks, fails;
	int step, cur, stepTic;
	bool entered;
	AjarHandler h;
	AjarThenHandler th;
	AjarDoor clocked, shadow, red, blue, green;
	AjarNightKeys keyBox;
	int viewN;
	// --- bones as steps (kennel.zs, AjarKennel; on here since "The two laws in MAP21, MAP22 and MAP24"): a HellKnight
	// killed THEN by script, and its bones NOW a step, solid
	Actor bigOne;
	AjarKennelStep StepAt(Vector2 p)
	{
		let it = ThinkerIterator.Create("AjarKennelStep");
		AjarKennelStep s;
		while (s = AjarKennelStep(it.Next())) if ((s.pos.xy - p).Length() < 2) return s;
		return null;
	}
	string StepInfo(AjarKennelStep s)
	{
		if (!s) return "no step";
		string who = s.bones && s.bones.who ? "" .. s.bones.who.GetClassName() : "nothing";
		return String.Format("step at (%.0f,%.0f,%.0f), radius %.0f, height %.0f, solid %d, the bones of a %s", s.pos.x, s.pos.y, s.pos.z, s.radius, s.height, s.bSolid, who);
	}
	bool IsKnightsStep(AjarKennelStep s) { return s && s.bSolid && abs(s.height - 24) < 0.01 && abs(s.radius - 24) < 0.01 && s.bones && s.bones.who == bigOne; }
	// a HellKnight THEN at x, y + OFF (x, y NOW's), killed at once
	void KillThen(double x, double y, class<Actor> kind = "HellKnight")
	{
		Vector2 p = (x, y + OFF);
		bigOne = Actor.Spawn(kind, (p, level.PointInSector(p).floorplane.ZatPoint(p)));
		if (bigOne) bigOne.DamageMobj(null, null, bigOne.health + 1000, 'None');
	}
	// its body THEN and its bones NOW gone again (the step goes with its bones)
	void ClearBones()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("AjarThenCorpse");
		AjarThenCorpse c;
		while (c = AjarThenCorpse(it.Next())) if (c.who == bigOne) gone.Push(c);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		if (bigOne) { bigOne.ClearCounters(); bigOne.Destroy(); }
	}
	string oldAtFirstTic;      // the old doors at the test's first tic (the old door rule: PLAN.md, "The two laws")
	// the old door rule: frame f holds the old self of d, `years` old, open onto `far`
	bool OldSelf(int f, AjarDoor d, int years, int far)
	{
		let o = F(f) ? F(f).door : null;
		return o && o.IsOld() && o.oldOf == d && o.oldYears == years && o.args[0] == far;
	}
	string OldDoors()
	{
		string olds = "";
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
			if (d.IsOld() && d.frame) olds = olds .. String.Format("%s%s in %d (%d years, onto %d)", olds != "" ? ", " : "", d.Label(), d.frame.args[0], d.oldYears, d.args[0]);
		return olds;
	}

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP21"; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	// --- the steps: each `if (S()) {...}` is one, done in turn; Next() moves on --------------------------
	bool S() { return cur++ == step; }
	void Next() { step++; entered = false; }
	bool First() { if (!entered) { entered = true; stepTic = tic; return true; } return false; }
	int Age() { return tic - stepTic; }

	bool InThen(Actor mo) { return th.when.InThen(mo.pos.xy); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, InThen(mo) ? "THEN" : "NOW"); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double FZ(double x, double y) { Sector s = SectorAt(x, y); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	bool Open(double x, double y) { return CZ(x, y) > FZ(x, y) + 56; }
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	double Water() { let wh = AjarWaterHandler.Get(); let b = wh ? wh.BasinOfTag(BASIN) : null; return b ? b.w : -9999; }
	bool Said(string part) { return h.said.IndexOf(part) >= 0; }
	int Ambushers(int cause)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == cause) n++;
		return n;
	}
	// key 1's cyberdemon (PLAN.md, "MAP21: a cyberdemon in key 1's ambush"): on Resident and up, its last wave
	const CYBER_X = LX + 512; const CYBER_Y = 96;
	// its ambush, before key 1 is taken: one, a cyberdemon, 6 s on, at the street doors THEN
	bool CyberAmbush()
	{
		int n = 0, at = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == 1 && a.args[1] == 16)
		{
			n++;
			if ((a.pos.xy - (CYBER_X, OFF + CYBER_Y)).Length() < 4 && a.args[2] == 6) { at++; cyberWave = a; }
		}
		return n == 1 && at == 1;
	}
	string CyberAmbushInfo()
	{
		string s = String.Format("skill %d (1 Just visiting .. 4 Night shift):", G_SkillPropertyInt(SKILLP_ACSReturn) + 1);
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == 1)
			s = s .. String.Format(" %d at (%.0f,%.0f) after %d;", a.args[1], a.pos.x, a.pos.y, a.args[2]);
		return s;
	}
	// ... after: it came in there, as the last wave. A walkthrough's ambushers are gone the tic they come (ajar.zs,
	// AmbushTick), before any event sees them; an ambush thing goes once its monster stands at its spot (one whose
	// place is taken stays and tries again), so the cyberdemon's ambush thing gone is the cyberdemon come in there
	Actor cyberWave;
	bool watchCyber;
	int keyTic, cyberCame;      // the tic it came (`played`, which counts from 1), 0 not yet
	void SeeCyberCome() { if (watchCyber && !cyberCame && !cyberWave) cyberCame = played; }
	bool CyberIn() { return cyberCame > 0 && cyberCame - keyTic > 150 && Ambushers(1) == 0; }
	string CyberInInfo()
	{
		return !cyberCame ? "its ambush thing still there" : String.Format("came in %d tics after key 1's check (6 s: 210 after the key)", cyberCame - keyTic);
	}
	AjarPressureDoor PDoor() { return AjarPressureDoor(ThinkerIterator.Create("AjarPressureDoor").Next()); }

	// --- the lobby and the gallery THEN as designed (PLAN.md, "MAP21: the lobby and the gallery THEN as designed") -----
	// key 1 THEN hangs on the porter's key board (tools/map_longrun.py, KEY1_AT, KEY1_Z): under hook 1, 17 off the
	// lobby's north wall, held up (the thing's gravity 0)
	const KEY1_X = LX + 340; const KEY1_Y = 623; const KEY1_Z = 47;
	Inventory Key1Thing() { return Inventory(ThinkerIterator.Create("AjarKey1").Next()); }
	bool Key1Hangs()
	{
		let k = Key1Thing();
		return k && !k.owner && (k.pos.xy - (KEY1_X, OFF + KEY1_Y)).Length() < 0.5 && abs(k.pos.z - KEY1_Z) < 0.5 && k.bNoGravity;
	}
	string Key1Info()
	{
		let k = Key1Thing();
		return k ? String.Format("key 1 at (%.1f,%.1f,%.1f), nogravity %d, the level %d tics on", k.pos.x, k.pos.y, k.pos.z, k.bNoGravity, level.maptime) : "no key 1";
	}
	// RED's cage on the gallery: its box, and the line between two points (either way round)
	bool InCage(Actor mo) { return mo.pos.x > 2032 && mo.pos.x < 2160 && mo.pos.y > 1440 && mo.pos.y < 1536 && !InThen(mo); }
	Line LineBetween(Vector2 a, Vector2 b)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (((l.v1.p - a).Length() < 0.5 && (l.v2.p - b).Length() < 0.5) || ((l.v1.p - b).Length() < 0.5 && (l.v2.p - a).Length() < 0.5)) return l;
		}
		return null;
	}
	// a mesh line (or the gate's): blocks players and monsters, two-sided, not shots
	bool Blocks(Line l) { return l && (l.flags & Line.ML_BLOCKING) && (l.flags & Line.ML_TWOSIDED) && !(l.flags & Line.ML_BLOCKHITSCAN) && !(l.flags & Line.ML_BLOCKPROJECTILE); }
	bool Free(Line l) { return l && (l.flags & Line.ML_TWOSIDED) && !(l.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_BLOCK_PLAYERS)); }
	bool CageMesh(double dy)
	{
		return Blocks(LineBetween((2032, dy + 1440), (2064, dy + 1440))) && Blocks(LineBetween((2128, dy + 1440), (2160, dy + 1440)))
			&& Blocks(LineBetween((2032, dy + 1440), (2032, dy + 1488))) && Blocks(LineBetween((2032, dy + 1488), (2032, dy + 1536)));
	}
	string CageInfo(double dy)
	{
		Line g = LineBetween((2064, dy + 1440), (2128, dy + 1440));
		return String.Format("gate line %s flags %x; mesh %d", g ? "found" : "missing", g ? g.flags : 0, CageMesh(dy));
	}

	// --- the player's controls, as thentest.zs ---------------------------------------------------
	int fwd;
	Vector2 walkGoal;
	bool walking;
	double pushAngle;
	bool pushing;
	bool running;              // a push at a run (MODE=46)
	const RUNKEY = 0x3200;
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
			// toward the goal; back on the keys in time to stop on it (Doom's friction leaves 9.6 tics' worth of
			// speed to slide), and done once there and still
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
		else if (pushing) { mo.angle = pushAngle; fwd = running ? RUNKEY : WALKKEY; }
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
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = pushing = false;
		Keys();
	}

	// Walk to x, y (a real walk: the engine's own movement, keys "held"); stuck: a failed check, and on.
	void Go(Actor mo, double x, double y)
	{
		if (First())
		{
			walkGoal = (x, y); walking = true; pushing = false;
			best = 1e9; bestAt = tic; again = led = 0;
		}
		double d = (walkGoal - mo.pos.xy).Length();
		if (d < best - 4) { best = d; bestAt = tic; }
		if (!walking) { Next(); return; }
		if (fought && again < 8 && tic - bestAt > 20 && DoorAgain(mo)) { again++; bestAt = pressedAt = tic; }
		if (tic - bestAt > 105)
		{
			Check(String.Format("walkTo_%d_%d", x, y), false, Where(mo));
			walking = false; Keys(); Next();
		}
	}
	// Walk on facing `ang` for n tics.
	void Push(Actor mo, double ang, int n)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; }
		if (Age() >= n) { pushing = false; Keys(); Next(); }
	}
	// Walk on facing `ang` through a hung door (until the player is carried elsewhere), and 14 tics out of it.
	void Through(Actor mo, double ang)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; last = mo.pos.xy; jumped = false; afterJump = 0; }
		// (MODE=50: back from a fight to the door's very mouth he may slide through it again: then once more)
		if (fought && jumped && (mo.pos.xy - last).Length() > 100) { jumped = false; afterJump = 0; pushAngle = ang; Info("slid back through the door: again, " .. Where(mo)); }
		else if (!jumped && (mo.pos.xy - last).Length() > 100) { jumped = true; pushAngle = mo.angle; }
		last = mo.pos.xy;
		if (jumped && ++afterJump >= 14) { pushing = false; Keys(); Next(); return; }
		if (Age() > 140) { Check("walkThrough", false, Where(mo)); pushing = false; Keys(); Next(); }
	}
	void Use(Actor mo, double ang) { mo.angle = ang; mo.pitch = 0; PressUse(mo); Next(); }
	void Wait(int n) { First(); if (Age() >= n) Next(); }

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		played++;
		if (AjarFoughtWalk.On())
		{
			fought = true;
			mode = 1;
			let fw = AjarFoughtWalk.Get();
			fw.area = FoughtArea(mo);
			SeeCyberCome();
			if (tic && fw.Holds(PlayerPawn(mo), FoughtPlace(mo))) return;     // (the walk waits)
		}
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			keyBox = AjarNightKeys.Get();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 3) green = d;
			}
			if (!fought) mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			oldAtFirstTic = OldDoors();
			let mi = ThinkerIterator.Create("Actor");          // (mode 1's are gone already: ajar.zs)
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && !fought && !(mode == 48 && a is "AjarLodger")) a.Destroy();
			Info(String.Format("causes %d, cause sectors %d, emitters %d, belts %d, targets %d; clocked %d shadow %d red %d blue %d keys' box %d",
				th.causes.Size(), th.secIdx.Size(), th.emitters.Size(), th.belts.Size(), th.targets.Size(),
				clocked != null, shadow != null, red != null, blue != null, keyBox != null));
		}
		cur = 0;
		SeeCyberCome();
		if (mode == 1) Walk(mo);
		else if (mode == 2) Shots(mo);
		else if (mode == 3) Views(mo);
		else if (mode == 4) Causes(mo);
		else if (mode == 5) FrameViews(mo);
		else if (mode == 9) Doors(mo);
		else if (mode == 41) PipeViews(mo);
		else if (mode == 42) LobbyViews(mo);
		else if (mode == 43) NoteViews(mo);
		else if (mode == 44) HeapWalks(mo);
		else if (mode == 45) TestFrameViews(mo);
		else if (mode == 46) LiftWalk(mo);
		else if (mode == 47) LiftViews(mo);
		else if (mode == 48) Lodgers(mo);
		Drive(mo);
		if (tic % 70 == 0 && mode != 3) Info(String.Format("t=%d step %d %s carried %s", tic, step, Where(mo), h.carried ? h.carried.Label() : "-"));
	}

	void Done() { Console.Printf("AJARTEST longRunDone=1 checks=%d failed=%d", checks, fails); Next(); }

	// === MODE=1: the way through, on foot ==============================================================
	void Walk(Actor mo)
	{
		if (S()) { Wait(2); }
		if (S())
		{
			Check("clockedFoundInTheTestFrame", F(102).door == clocked && F(122).door == shadow && clocked.frame == F(102), h.said);
			Check("machineHasNoDoor", MachineDark(), MachineInfo());
			Check("valveFoundOpen", Cause(VALVE).setting == 1 && abs(Water() - (-72)) < 1, String.Format("water %.1f", Water()));
			Check("beltFoundStanding", Cause(BELT).setting == 0 && abs(FZ(2000, 1150) + 112) < 1);
			Check("beamFoundAtC", Cause(BEAM).setting == 3 && CZ(1672, 2576) > 50 && CZ(1144, 2576) < -39);
			Check("nowMusicAtStart", th.musicThen == 0);
			Check("shutterShutAtStart", !keyBox.turned && Shutter() < 1, String.Format("shutter %.0f", Shutter()));
			// the old door rule (2026-11-28): no colour door hangs THEN at the start, so there is no old door
			Check("noOldDoorAtTheStart", oldAtFirstTic == "" && OldDoors() == "", oldAtFirstTic);
			Check("frame104NowTheClockedDoorsAlone", F(104) && F(124) && F(104).args[4] == 6 && F(124).args[4] != 6 && F(103).args[4] == 6 && F(123).args[4] != 6,
				String.Format("only: 103 %d, 123 %d, 104 %d, 124 %d", F(103).args[4], F(123).args[4], F(104).args[4], F(124).args[4]));
			Check("greenLeansInBayCellar", green && !green.frame && !green.carried && FZ(green.pos.x, green.pos.y) < -100, green ? String.Format("(%.0f,%.0f)", green.pos.x, green.pos.y) : "no GREEN");
			Next();
		}
		// bones as steps: a HellKnight killed THEN in the lobby, where its own knight stands; its bones NOW a step
		// (MODE=50 leaves both out: monsters set and killed by script, nothing of the walk)
		if (fought && cur == step) { step += 6; entered = false; Info("the two bodies of the bones' checks left out"); return; }
		if (S()) { KillThen(3456, 448); Next(); }
		if (S()) Wait(10);
		if (S()) { let s = StepAt((3456, 448)); Check("bonesOfAKnightKilledThenAStepNow", IsKnightsStep(s), StepInfo(s)); ClearBones(); Next(); }
		// ... and a cyberdemon killed THEN where key 1's ambush brings it in (PLAN.md, "MAP21: a cyberdemon in key 1's ambush"):
		// its bones NOW a step 24 high of its radius, 40, where it died
		if (S()) { KillThen(CYBER_X, CYBER_Y, "Cyberdemon"); Next(); }
		if (S()) Wait(10);
		if (S()) { let s = StepAt((CYBER_X, CYBER_Y)); Check("bonesOfACyberdemonKilledThenAStepNow", s && s.bSolid && abs(s.height - 24) < 0.01 && abs(s.radius - 40) < 0.01 && s.bones && s.bones.who == bigOne, StepInfo(s)); ClearBones(); Next(); }
		// the hall is sealed NOW: its one door is bolted on the vestibule's side
		if (S()) Go(mo, 300, 80);
		if (S()) Go(mo, 700, 80);
		if (S()) Go(mo, 990, 384);
		if (S()) Use(mo, 0);
		if (S()) Push(mo, 0, 35);
		if (S()) { Check("hallSealedNow", !Open(1032, 384) && mo.pos.x < 1024, Where(mo)); Next(); }
		// the desk NOW is smashed
		if (S()) Go(mo, 700, 232);
		if (S()) Go(mo, 512, 222);
		if (S()) Use(mo, 270);
		if (S()) { Check("deskSmashedNow", Said("smashed"), h.said); Next(); }
		// the machine NOW refuses the clocked door: taken from the test frame, carried to it, and hung back
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 256, 300);
		if (S()) Use(mo, 90);
		if (S()) { Check("tookClockedFromTheTestFrameNow", h.carried == clocked && !F(102).door && !F(122).door, h.said); Next(); }
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 512, 232);
		if (S()) Go(mo, 512, 280);
		if (S()) Use(mo, 90);
		if (S()) { Check("machineRefusesTheClockedDoor", h.carried == clocked && MachineDark() && h.said == "At the other time the machine is shut.\nThe clocked door cannot open onto it.", h.said); Next(); }
		if (S()) Go(mo, 512, 232);
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 256, 300);
		if (S()) Use(mo, 90);
		if (S()) { Check("clockedHungBackInTheTestFrame", F(102).door == clocked && F(122).door == shadow && !h.carried, h.said); Next(); }
		// through the clocked door into the hall THEN
		if (S()) Through(mo, 90);
		if (S()) { Check("walkedIntoHallThen", InThen(mo) && mo.pos.y < OFF + 352 && abs(mo.pos.x - 256) < 24 && abs(Actor.DeltaAngle(mo.angle, 270)) < 2, Where(mo)); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("thenMusicThen", th.musicThen == 1); Next(); }
		if (S()) Go(mo, 340, OFF + 232);
		if (S()) Go(mo, 512, OFF + 222);
		if (S()) Use(mo, 270);
		if (S()) { Check("deskLockedOffThen", h.said == "Locked off for the night.\nExperiment 1 is tomorrow.", h.said); Next(); }
		// the night keys' box by the brass shutter, without its keys (round the test frame's east side: 80 wide)
		if (S()) Go(mo, 344, OFF + 232);
		if (S()) Go(mo, 344, OFF + 600);
		if (S()) Go(mo, 440, OFF + 712);
		if (S()) Use(mo, 90);
		if (S()) Wait(20);
		if (S()) { Check("keysBoxWantsKeys", h.said == "Two keys turn here: 1 and 2." && !keyBox.turned && Shutter() < 1, h.said); Next(); }
		if (S()) Go(mo, 344, OFF + 600);
		if (S()) Go(mo, 344, OFF + 232);
		// take it THEN: both frames empty
		if (S()) Go(mo, 256, OFF + 300);
		if (S()) Use(mo, 90);
		if (S()) { Check("tookClockedThen", h.carried == clocked && !F(102).door && !F(122).door, h.said); Next(); }
		// to the vestibule THEN; the turnstile lets no door through
		if (S()) Go(mo, 340, OFF + 232);
		if (S()) Go(mo, 700, OFF + 232);
		if (S()) Go(mo, 700, OFF + 384);
		if (S()) Go(mo, 1250, OFF + 384);
		if (S()) Go(mo, 1250, OFF + 472);
		if (S()) Push(mo, 0, 35);
		if (S()) { Check("noDoorPastTurnstile", mo.pos.x < 1296 && h.carried == clocked, Where(mo) .. " " .. h.said); Next(); }
		// out over the goods edge into the pocket, door in hand; not back up
		if (S()) Go(mo, 1250, OFF + 320);
		if (S()) Push(mo, 0, 30);
		if (S()) { Check("downTheGoodsEdge", mo.pos.x > 1316 && abs(mo.pos.z + 40) < 1 && h.carried == clocked, Where(mo)); Next(); }
		if (S()) Push(mo, 180, 40);
		if (S()) { Check("goodsEdgeOneWay", mo.pos.x > 1312, Where(mo)); Next(); }
		// hang it in 123 (THEN, any door): its shadow in 103 NOW
		if (S()) Go(mo, 1470, OFF + 480);
		if (S()) Use(mo, 0);
		if (S()) { Check("hungIn123", F(123).door == clocked && F(103).door == shadow && !h.carried, h.said); Next(); }
		if (S()) Through(mo, 0);
		if (S()) { Check("outOf103Now", !InThen(mo) && mo.pos.x > 1312 && mo.pos.x < 1504, Where(mo)); Next(); }
		if (S()) Go(mo, 1470, 480);
		if (S()) Use(mo, 0);
		if (S()) { Check("tookClockedNow", h.carried == clocked && !F(103).door && !F(123).door, h.said); Next(); }

		// --- the cellar: hang it in 105, shut the valve THEN, the pit drains, the store, key 2 ------------
		if (S()) Go(mo, 1408, 520);
		if (S()) Go(mo, 1408, 1472);
		if (S()) Go(mo, 1340, 1472);
		if (S()) Use(mo, 180);
		if (S()) Wait(40);
		if (S()) Go(mo, 1180, 1472);
		if (S()) Go(mo, 1200, 1280);
		if (S()) Use(mo, 0);
		if (S()) { Check("hungIn105", F(105).door == clocked && F(125).door == shadow, h.said); Next(); }
		if (S()) Through(mo, 0);
		if (S()) { Check("inCellarThen", InThen(mo) && mo.pos.x < 1232 && mo.pos.x > 1056, Where(mo)); Next(); }
		if (S()) Go(mo, 1200, OFF + 1360);                                         // the lever, beside 125
		if (S()) Use(mo, 0);
		if (S()) Wait(3);
		if (S())
		{
			Check("valveShutThen", Cause(VALVE).setting == 0, String.Format("setting %d", Cause(VALVE).setting));
			Check("valveLine", h.said == "The valve was never opened.", h.said);
			Next();
		}
		if (S()) Go(mo, 1200, OFF + 1280);
		if (S()) Through(mo, 0);
		if (S()) Wait(80);
		if (S()) { Check("dryPit", !InThen(mo) && Water() <= PIT + 1, String.Format("water %.1f %s", Water(), Where(mo))); Next(); }
		if (S()) Go(mo, 1200, 1280);
		if (S()) Use(mo, 0);
		if (S()) { Check("tookClockedFrom105", h.carried == clocked, h.said); Next(); }
		if (S()) Go(mo, 1080, 1136);
		if (S()) Go(mo, 816, 1136);
		if (S()) { Check("downThePitStair", abs(mo.pos.z - PIT) < 2, Where(mo)); Next(); }
		if (S()) Go(mo, 800, 1540);
		if (S()) Go(mo, 672, 1560);
		if (S()) Use(mo, 90);
		if (S()) Wait(40);
		if (S()) { let pd = PDoor(); Check("storeOpens", pd && pd.IsOpen(), h.said); Next(); }
		if (S()) Go(mo, 672, 1700);
		if (S()) { Check("key2", h.Has(mo, 2), Where(mo)); Next(); }
		if (S()) Go(mo, 672, 1560);
		if (S()) Go(mo, 800, 1540);
		if (S()) Go(mo, 860, 1136);
		if (S()) Go(mo, 1080, 1136);
		if (S()) { Check("upThePitStair", abs(mo.pos.z + 40) < 2, Where(mo)); Next(); }
		if (S()) Go(mo, 1180, 1472);
		if (S()) Go(mo, 1215, 1472);
		if (S()) Use(mo, 0);
		if (S()) Wait(40);
		if (S()) Go(mo, 1408, 1472);

		// --- the goods bay: hang it in 108, start the belt THEN, up the heap, RED ------------------------
		if (S()) Go(mo, 1408, 1312);
		if (S()) Go(mo, 1480, 1312);
		if (S()) Use(mo, 0);
		if (S()) Wait(40);
		if (S()) Go(mo, 1600, 1312);
		if (S()) Go(mo, 1936, 1500);
		if (S()) Use(mo, 90);
		if (S()) { Check("hungIn108", F(108).door == clocked && F(128).door == shadow, h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("inBayThen", InThen(mo) && mo.pos.x > 1568, Where(mo)); Next(); }
		if (S()) Go(mo, 1872, OFF + 1500);                                         // the lever, beside 128
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S())
		{
			Check("beltRunsThen", Cause(BELT).setting == 1);
			Check("beltLine", h.said == "The belt has run for forty years.", h.said);
			Next();
		}
		if (S()) Go(mo, 1936, OFF + 1500);
		if (S()) Through(mo, 90);
		if (S()) Wait(80);
		if (S()) { Check("heapUp", abs(FZ(1918, 1119) - 2) < 1 && abs(FZ(1964, 1117) - 20) < 1 && abs(FZ(2002, 1125) - 38) < 1 && !InThen(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 1800, 1260);
		Legs(mo, 7, 0, false);                                  // up the heap by its west line (MODE=44)
		if (S()) { Check("galleryOnFoot", abs(mo.pos.z - 56) < 1, Where(mo)); Next(); }
		// RED's cage (PLAN.md, "MAP21: the lobby and the gallery THEN as designed"): NOW its gate's leaf is gone, THEN
		// it is shut; its mesh stops the player at both times. In through the gate, RED taken inside
		if (S())
		{
			Line g = LineBetween((2064, 1440), (2128, 1440)), gt = LineBetween((2064, OFF + 1440), (2128, OFF + 1440));
			Check("cageGateFreeNow", Free(g) && CageMesh(0), CageInfo(0));
			Check("cageShutThen", Blocks(gt) && CageMesh(OFF), CageInfo(OFF));
			Next();
		}
		if (S()) Go(mo, 2096, 1400);
		if (S()) Go(mo, 2096, 1452);
		if (S()) Use(mo, 90);
		if (S()) { Check("tookRed", h.carried == red, h.said); Check("redTakenFromItsCage", h.carried == red && InCage(mo), Where(mo)); Next(); }
		// the mesh on the gallery's edge stops the player inside the cage: west, at the bay, he stays on the gallery
		if (S()) Go(mo, 2096, 1496);
		if (S()) Push(mo, 180, 35);
		if (S()) { Check("cageMeshHoldsOverTheBay", InCage(mo) && abs(mo.pos.z - 56) < 1 && abs(mo.pos.x - (2032 + 16)) < 2, Where(mo)); Next(); }
		// down off the gallery (south of the cage) to 108; through the clocked door with RED; the belt stopped THEN
		if (S()) Go(mo, 2096, 1496);
		if (S()) Go(mo, 2096, 1400);
		if (S()) Go(mo, 1990, 1400);
		if (S()) Go(mo, 1936, 1500);
		if (S()) Through(mo, 90);
		if (S()) { Check("redIntoBayThen", InThen(mo) && h.carried == red, Where(mo)); Next(); }
		if (S()) Go(mo, 1872, OFF + 1500);
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S()) { Check("beltStoppedThen", Cause(BELT).setting == 0, String.Format("setting %d", Cause(BELT).setting)); Next(); }
		// RED swapped in for the clocked door in 128 (THEN): it opens on its far side THEN, the lobby THEN
		if (S()) Go(mo, 1936, OFF + 1500);
		if (S()) Use(mo, 90);
		if (S()) { Check("redSwappedInAt128", h.carried == clocked && F(128).door == red && red.args[0] == 221
			&& h.said == "You swap the clocked door for the RED one.", String.Format("RED leads to %d; ", red.args[0]) .. h.said); Next(); }
		// the old door rule: RED hung THEN in 128 is old RED NOW in 108, forty years, onto RED's far side NOW
		if (S()) { Check("oldRedNowIn108", OldSelf(108, red, 40, 201), OldDoors()); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("intoLobbyThen", InThen(mo) && mo.pos.x > LX && mo.pos.x < LX + 1024, Where(mo)); Next(); }
		// key 1 hangs on the porter's key board behind the desk's west end, held at the hook's height (not fallen)
		if (S()) { Check("key1HangsOnTheBoard", Key1Hangs() && level.maptime > 70, Key1Info()); Next(); }
		if (S()) Go(mo, LX + 330, OFF + 320);
		if (S()) Go(mo, LX + 330, OFF + 470);
		// key 1's ambush on Resident holds one cyberdemon, its last wave, 6 s on, at the street doors THEN
		if (S()) { Check("key1AmbushOneCyberdemonAtTheStreetDoors", CyberAmbush(), CyberAmbushInfo()); Next(); }
		if (S()) Go(mo, KEY1_X, OFF + 600);                                         // up to the wall, under the board
		if (S()) { Check("key1", h.Has(mo, 1), Where(mo)); watchCyber = true; keyTic = played; Next(); }
		if (S()) Wait(350);                                                         // (the cyberdemon is in 227 to 251 tics after the key)
		if (S()) { Check("key1Ambush", Ambushers(1) == 0, String.Format("%d still to come", Ambushers(1))); Next(); }
		if (S()) { Check("key1CyberdemonCameInAtTheStreetDoors", CyberIn(), CyberInInfo()); Next(); }
		if (S()) Go(mo, LX + 330, OFF + 470);
		if (S()) Go(mo, LX + 330, OFF + 320);
		if (S()) Go(mo, LX + 40, OFF + 320);
		if (S()) Through(mo, 180);
		if (S()) { Check("backFromLobbyThen", InThen(mo) && mo.pos.x > 1568 && mo.pos.x < 2160 && mo.pos.y < OFF + 1536, Where(mo)); Next(); }
		// the clocked door swapped back in for RED: through it NOW, and RED swapped in for it in 108: the lobby NOW
		if (S()) Go(mo, 1936, OFF + 1500);
		if (S()) Use(mo, 90);
		// (the clocked door swaps in for RED although old RED fills 108: all that fills the twin is RED's own old
		// self, which comes down with it: "The old door rule, mended")
		if (S()) { Check("clockedSwappedInAt128", h.carried == red && F(128).door && F(128).door.IsClocked() && F(108).door && F(108).door.IsClocked() && red.args[0] == 201 && OldDoors() == "", h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) Wait(60);
		if (S()) { Check("heapDown", !InThen(mo) && abs(FZ(2000, 1150) + 112) < 1 && abs(FZ(1872, 1150) + 64) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 1936, 1500);
		if (S()) Use(mo, 90);
		if (S()) { Check("redSwappedInAt108", h.carried == clocked && F(108).door == red && !F(128).door && red.args[0] == 201, h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("redNowLeadsToLobbyNow", !InThen(mo) && mo.pos.x > LX && mo.pos.x < LX + 1024, Where(mo)); Next(); }
		if (S()) Go(mo, LX + 40, 320);
		if (S()) Through(mo, 180);
		if (S()) { Check("backFromLobbyNow", !InThen(mo) && mo.pos.x > 1568 && mo.pos.x < 2160, Where(mo)); Next(); }

		// --- the clocked door to 106: optics, the beam to A, BLUE --------------------------------------
		if (S()) Go(mo, 1600, 1312);
		if (S()) Use(mo, 180);
		if (S()) Wait(40);
		if (S()) Go(mo, 1408, 1312);
		if (S()) Go(mo, 1408, 2228);
		if (S()) Use(mo, 90);
		if (S()) Wait(40);
		if (S()) Go(mo, 1408, 2380);
		if (S()) Go(mo, 1568, 2360);
		if (S()) Use(mo, 270);
		if (S()) { Check("hungIn106", F(106).door == clocked && F(126).door == shadow, h.said); Next(); }
		if (S()) Through(mo, 270);
		if (S()) { Check("inOpticsThen", InThen(mo) && mo.pos.y > OFF + 2320, Where(mo)); Next(); }
		if (S()) Go(mo, 1632, OFF + 2352);                                         // the lever, beside 126
		if (S()) Use(mo, 270);
		if (S()) Wait(2);
		if (S()) { Check("beamOffAtOnce", BeamAt(0), BeamInfo()); Check("beamLine", h.said == "The beam was never switched on.", h.said); Next(); }
		if (S()) Wait(10);
		if (S()) Use(mo, 270);
		if (S()) Wait(2);
		if (S()) { Check("beamAThen", BeamAt(1), BeamInfo()); Next(); }
		if (S()) Go(mo, 1568, OFF + 2360);
		if (S()) Through(mo, 270);
		if (S()) Wait(2);
		if (S()) { Check("holeAAlone", CZ(1144, 2576) > 50 && CZ(1408, 2840) < -39 && CZ(1672, 2576) < -39 && !InThen(mo),
			String.Format("A %.0f B %.0f C %.0f", CZ(1144, 2576), CZ(1408, 2840), CZ(1672, 2576))); Next(); }
		if (S()) Go(mo, 1200, 2576);
		if (S()) Go(mo, 1090, 2576);
		if (S()) Use(mo, 180);
		if (S()) { Check("tookBlue", h.carried == blue, h.said); Next(); }

		// --- BLUE swapped in for the clocked door in 106: the vestibule NOW; the bolts drawn; the hall wakes ---
		if (S()) Go(mo, 1200, 2576);
		if (S()) Go(mo, 1568, 2360);
		if (S()) Use(mo, 270);
		if (S()) { Check("blueSwappedInAt106", h.carried == clocked && F(106).door == blue && !F(126).door && blue.args[0] == 202, h.said); Next(); }
		if (S()) Through(mo, 270);
		if (S()) Go(mo, 1168, 300);
		if (S()) Wait(40);
		if (S()) { Check("boltsDrawn", Open(1032, 384) && Open(1304, 304) && mo.pos.x > 1040 && mo.pos.x < 1296 && !InThen(mo), Where(mo)); Next(); }
		if (S()) Wait(300);
		if (S()) { Check("hallWakes", Ambushers(62) == 0, String.Format("%d still to come", Ambushers(62))); Next(); }
		// the clocked door back into the test frame
		if (S()) Go(mo, 1100, 384);
		if (S()) Go(mo, 960, 384);
		if (S()) { Check("hallNowFromVestibule", mo.pos.x < 1024 && !InThen(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 700, 232);
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 256, 300);
		if (S()) Use(mo, 90);
		if (S()) { Check("clockedBackInTheTestFrame", F(102).door == clocked && F(122).door == shadow && !keyBox.turned && Shutter() < 1, h.said); Next(); }

		// --- BLUE hung THEN leads to the pass office THEN (the booth; the secret); the keys turned; the shutter --
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 700, 232);
		if (S()) Go(mo, 960, 384);
		if (S()) Go(mo, 1100, 384);
		if (S()) Go(mo, 1250, 304);
		if (S()) Go(mo, 1408, 304);
		if (S()) Go(mo, 1408, 2228);
		if (S()) Use(mo, 90);
		if (S()) Wait(40);
		if (S()) Go(mo, 1408, 2380);
		if (S()) Go(mo, 1568, 2360);
		if (S()) Use(mo, 270);
		if (S()) { Check("tookBlueFrom106", h.carried == blue && blue.args[0] == 202, h.said); Next(); }
		if (S()) Go(mo, 1408, 2345);
		if (S()) Use(mo, 270);
		if (S()) Wait(40);
		if (S()) Go(mo, 1408, 2200);
		if (S()) Go(mo, 1408, 304);
		if (S()) Go(mo, 1250, 304);
		if (S()) Go(mo, 1100, 384);
		if (S()) Go(mo, 960, 384);
		if (S()) Go(mo, 700, 232);
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 256, 300);
		if (S()) Through(mo, 90);
		if (S()) { Check("blueIntoHallThen", InThen(mo) && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, 344, OFF + 300);
		if (S()) Go(mo, 344, OFF + 600);
		if (S()) Go(mo, 440, OFF + 712);
		if (S()) { hallLight = SectorAt(760, OFF + 600).lightlevel; Next(); }
		if (S()) Use(mo, 90);
		if (S()) Wait(5);
		if (S()) { Check("bothKeysTurned", keyBox.turned && Said("shutter goes up"), h.said); Next(); }
		if (S()) Wait(60);
		if (S()) { Check("shutterOpen", Shutter() > 100 && Open(512, OFF + 776), String.Format("shutter %.0f", Shutter())); Next(); }
		if (S()) { Check("machineStaysDark", MachineDark() && SectorAt(760, OFF + 600).lightlevel == hallLight, MachineInfo() .. String.Format(", the hall's light %d (before the keys %d)", SectorAt(760, OFF + 600).lightlevel, hallLight)); Next(); }
		if (S()) Go(mo, 700, OFF + 600);
		if (S()) Go(mo, 700, OFF + 384);
		if (S()) Go(mo, 1250, OFF + 384);
		if (S()) Go(mo, 1250, OFF + 320);
		if (S()) Push(mo, 0, 30);
		if (S()) Go(mo, 1470, OFF + 480);
		if (S()) Use(mo, 0);
		// the old door rule: BLUE hung THEN in 123 is old BLUE NOW in 103, although 103 NOW takes only the clocked
		// door: an old door is hung by no one (PLAN.md, "The two laws in MAP21, MAP22 and MAP24")
		if (S()) { Check("blueHungIn123", F(123).door == blue && blue.args[0] == 222 && OldSelf(103, blue, 40, 202), String.Format("BLUE leads to %d; ", blue.args[0]) .. h.said .. "; old: " .. OldDoors()); Next(); }
		if (S()) { secretsWere = level.found_secrets; Next(); }
		if (S()) Through(mo, 0);
		if (S()) Wait(10);
		if (S())
		{
			Check("blueThenLeadsToTheBooth", InThen(mo) && mo.pos.x > 1112 && mo.pos.x < 1224 && mo.pos.y > OFF + 224 && mo.pos.y < OFF + 280, Where(mo));
			Check("megasphereIsTheSecret", level.found_secrets == secretsWere + 1 && mo.health >= 200, String.Format("secrets %d -> %d of %d, health %d", secretsWere, level.found_secrets, level.total_secrets, mo.health));
			Next();
		}
		if (S()) Through(mo, 270);
		if (S()) { Check("backFromTheBooth", InThen(mo) && mo.pos.x > 1312 && mo.pos.x < 1504 && mo.pos.y < OFF + 640, Where(mo)); Next(); }
		// the same in 124 / 104 (104 NOW the clocked door's alone since the two laws): BLUE from 123 to 124 and back
		if (S()) Go(mo, 1470, OFF + 480);
		if (S()) Use(mo, 0);
		if (S()) { Check("tookBlueFrom123", h.carried == blue && !F(123).door && !F(103).door, h.said .. "; old: " .. OldDoors()); Next(); }
		if (S()) Go(mo, 1376, OFF + 260);
		if (S()) Go(mo, 1376, OFF + 200);
		if (S()) Use(mo, 270);
		if (S()) { Check("blueHungIn124", F(124).door == blue && blue.args[0] == 222 && !h.carried, h.said); Next(); }
		if (S()) { Check("oldBlueNowIn104ThoughTheClockedDoorsAlone", OldSelf(104, blue, 40, 202) && F(104).args[4] == 6, OldDoors()); Next(); }
		if (S()) Wait(35);
		if (S()) Go(mo, 1376, OFF + 200);
		if (S()) Use(mo, 270);
		if (S()) { Check("tookBlueFrom124", h.carried == blue && !F(124).door && !F(104).door, h.said .. "; old: " .. OldDoors()); Next(); }
		if (S()) Go(mo, 1376, OFF + 260);
		if (S()) Go(mo, 1470, OFF + 480);
		if (S()) Use(mo, 0);
		if (S()) { Check("blueBackIn123", F(123).door == blue && OldSelf(103, blue, 40, 202) && !h.carried, h.said); Next(); }
		// BLUE stays in 123; up the turnstile, empty-handed
		if (S()) Go(mo, 1340, OFF + 472);
		if (S()) Push(mo, 180, 30);
		if (S()) { Check("upTheTurnstile", mo.pos.x < 1296 && InThen(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 1250, OFF + 384);
		if (S()) Go(mo, 700, OFF + 384);
		if (S()) Go(mo, 700, OFF + 232);
		if (S()) Go(mo, 340, OFF + 232);
		if (S()) Go(mo, 256, OFF + 300);
		// the clocked door out of the test frame: the shutter stays up; and back
		if (S()) Use(mo, 90);
		if (S()) Wait(60);
		if (S()) { Check("clockedOutShutterStaysUp", h.carried == clocked && !F(102).door && !F(122).door && Shutter() > 100, String.Format("shutter %.0f; ", Shutter()) .. h.said); Next(); }
		if (S()) Use(mo, 90);
		if (S()) Wait(60);
		if (S()) { Check("clockedBackThen", F(122).door == clocked && F(102).door == shadow && Shutter() > 100, String.Format("shutter %.0f; ", Shutter()) .. h.said); Next(); }

		// --- GREEN from the bay cellar (the belt standing); its ambush in the bay ----------------------------
		if (S()) Through(mo, 90);
		if (S()) { Check("backInHallNow", !InThen(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 700, 232);
		if (S()) Go(mo, 960, 384);
		if (S()) Go(mo, 1100, 384);
		if (S()) Go(mo, 1250, 304);
		if (S()) Go(mo, 1408, 304);
		if (S()) Go(mo, 1408, 1312);
		if (S()) Go(mo, 1480, 1312);
		if (S()) Use(mo, 0);
		if (S()) Wait(40);
		if (S()) Go(mo, 1600, 1312);
		// (MODE=50: the belt was stopped at another tic than in mode 1, and a crate that stood at its end THEN stands there
		// NOW, over the first step's west part, as far as x 1872: he goes down and up by the step's east part)
		int hx = fought ? 1896 : 1872;
		if (S()) Go(mo, hx, 1260);
		if (S()) Go(mo, hx, 1150);
		if (S()) Go(mo, 1936, 1150);
		if (S()) Go(mo, 2000, 1150);
		if (S()) Go(mo, 2000, 1050);
		if (S()) { Check("downTheHatchStair", abs(mo.pos.z + 112) < 1, Where(mo)); Next(); }
		if (S()) { Check("greenAmbushWaitsInBay", Ambushers(13) == 4 && InBay(13) == 4, String.Format("%d to come, %d of them in the bay", Ambushers(13), InBay(13))); Next(); }
		if (S()) Go(mo, 1975, 952);
		if (S()) Use(mo, 180);
		if (S()) { Check("tookGreen", h.carried == green, h.said); Next(); }
		if (S()) Wait(210);
		if (S()) { Check("greenAmbushCame", Ambushers(13) == 0, String.Format("%d still to come", Ambushers(13))); Next(); }
		if (S()) Go(mo, 2000, 1050);
		if (S()) Go(mo, 2000, 1150);
		if (S()) Go(mo, 1936, 1150);
		if (S()) Go(mo, hx, 1150);
		if (S()) Go(mo, hx, 1260);
		if (S()) { Check("upTheHatchStair", abs(mo.pos.z + 40) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 1600, 1312);
		if (S()) Use(mo, 180);
		if (S()) Wait(40);
		if (S()) Go(mo, 1408, 1312);
		// GREEN at 104, the corridor's south end: since the two laws (2026-11-28) 104 NOW takes only the clocked door,
		// as 103, so GREEN is refused there. The walk used to hang GREEN in 104 here and visit the night room NOW,
		// dead (its armour bonuses); now it goes the solver's way: GREEN carried straight to the hall and THEN
		if (S()) Go(mo, 1408, 260);
		if (S()) Go(mo, 1376, 200);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 270);
		if (S()) { Check("greenRefusedAt104Now", h.carried == green && !F(104).door && !F(124).door && h.said == "This frame takes only the clocked door.", h.said); Next(); }

		// --- GREEN to the hall THEN, through the shutter into the night room; GREEN in 190; out ---------------
		if (S()) Go(mo, 1408, 304);
		if (S()) Go(mo, 1250, 304);
		if (S()) Go(mo, 1100, 384);
		if (S()) Go(mo, 960, 384);
		if (S()) Go(mo, 700, 232);
		if (S()) Go(mo, 340, 232);
		if (S()) Go(mo, 256, 300);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 90);                                                       // 102 takes only the clocked door
		if (S()) { Check("plainRefusedAtTheTestFrame", h.carried == green && F(102).door && F(102).door.IsClocked() && h.said == "This frame takes only the clocked door.", h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) Go(mo, 344, OFF + 300);
		if (S()) Go(mo, 344, OFF + 600);
		if (S()) Go(mo, 512, OFF + 700);
		if (S()) Go(mo, 512, OFF + 860);
		if (S()) { Check("throughTheShutter", InThen(mo) && mo.pos.y > OFF + 784 && h.carried == green, Where(mo)); Next(); }
		if (S()) Go(mo, 630, OFF + 912);
		if (S()) Use(mo, 0);
		if (S()) { Check("greenHungIn190", F(190).door == green && green.args[0] == 223 && h.wayOutBuilt, String.Format("GREEN leads to %d; ", green.args[0]) .. h.said); Next(); }
		// the brass frame takes any door since 2026-12-10 (PLAN.md, "The way out's brass frame takes any door"): BLUE
		// fetched from 123 (from afar, by script), swapped in for GREEN: hung, and no way out; GREEN back in: the way out.
		// Both swaps by script as well (as MAP12's): with the way out made, a press from where GREEN was hung reaches
		// no line of the frame (nothing said, 2026-12-12)
		if (S()) { F(123).Activate(mo); Check("blueFetchedForTheBrassFrame", h.carried == blue && !F(123).door, h.said); Next(); }
		if (S()) { h.said = ""; F(190).Activate(mo); Next(); }
		if (S()) { Check("brassFrameTakesBlueNoWayOut", F(190).door == blue && h.carried == green && !h.wayOutBuilt, h.said); Next(); }
		if (S()) { h.said = ""; F(190).Activate(mo); Next(); }
		if (S()) { Check("greenSwappedInTheWayOut", F(190).door == green && h.carried == blue && h.wayOutBuilt, h.said); Next(); }
		if (S()) Done();
		// out: into the brass frame's mouth (WorldUnloaded says it)
		if (S()) Push(mo, 0, 60);
	}
	int secretsWere, hallLight;
	// the machine: NOW its frame empty, THEN no frame, its own shutter 96 high before its mouth
	bool MachineDark() { return F(101) && !F(101).door && !F(121) && abs(FZ(512, OFF + 316) - 96) < 0.01; }
	string MachineInfo() { return String.Format("101 %s, 121 %s, its shutter THEN %.0f high", !F(101) ? "none" : F(101).door ? "a door" : "empty", F(121) ? "a frame" : "none", FZ(512, OFF + 316)); }
	double Shutter() { return CZ(512, OFF + 776) - FZ(512, OFF + 776); }
	// the ambush of `cause` still to come that stands in the goods bay (NOW)
	int InBay(int cause)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == cause && a.pos.x > 1568 && a.pos.x < 2160 && a.pos.y > 1088 && a.pos.y < 1536) n++;
		return n;
	}
	// the armour bonuses left in the dead night room NOW
	int Bonuses()
	{
		int n = 0;
		let it = ThinkerIterator.Create("ArmorBonus");
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.x > 352 && a.pos.x < 672 && a.pos.y > 784 && a.pos.y < 1040) n++;
		return n;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing() || (CVar.GetCVar("ajar_autotest").GetInt() != 1 && !fought)) return;
		Console.Printf("AJARTEST outByTheWayOut=%d  (step %d, %s)", h && h.wayOutBuilt && keyBox && keyBox.turned && th && players[consoleplayer].mo && th.when.InThen(players[consoleplayer].mo.pos.xy), step, e.NextMap);
	}

	// === MODE=2: the causes set by shots from NOW through the clocked door (posed) ===========================
	double AimThrough(Actor mo, int src, int dst, Vector2 p)
	{
		Vector2 img = AjarSight.ImageThrough(h.FindLine(src), h.FindLine(dst), p);
		return VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y);
	}
	void Shoot(Actor mo, double ang, double pitch = 0)
	{
		mo.angle = ang; mo.pitch = pitch;
		FTranslatedLineTarget t;
		let puff = mo.LineAttack(ang, 4096, pitch, 10, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ, t);
		Info(String.Format("shot from (%.0f,%.0f) at %.1f pitch %.1f: puff %s, hit %s", mo.pos.x, mo.pos.y, ang, pitch,
			puff ? String.Format("(%.0f,%.0f,%.0f)", puff.pos.x, puff.pos.y, puff.pos.z) : "none", t.linetarget ? t.linetarget.GetClassName() : 'none'));
	}
	// A shot through the hung door src (its far side dst) at the point p (THEN), z its height: aimed as a player
	// aims, angle and pitch, from where the player stands.
	void ShootAt(Actor mo, int src, int dst, Vector3 p)
	{
		Vector2 img = AjarSight.ImageThrough(h.FindLine(src), h.FindLine(dst), p.xy);
		double dist = (img - mo.pos.xy).Length();
		double sz = mo.pos.z + mo.height * 0.5 - mo.floorclip + PlayerPawn(mo).AttackZOffset * mo.player.crouchfactor;
		Shoot(mo, VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y), -atan2(p.z - sz, dist));
	}
	string Holes() { return String.Format("A %.0f B %.0f C %.0f", CZ(1144, 2576), CZ(1408, 2840), CZ(1672, 2576)); }
	bool HoleOpen(int n) { return n == 1 ? CZ(1144, 2576) > 50 : n == 2 ? CZ(1408, 2840) > 50 : CZ(1672, 2576) > 50; }
	bool HoleShut(int n) { return n == 1 ? CZ(1144, 2576) < -39 : n == 2 ? CZ(1408, 2840) < -39 : CZ(1672, 2576) < -39; }
	bool OnlyHole(int n) { for (int k = 1; k <= 3; k++) if (k == n ? !HoleOpen(k) : !HoleShut(k)) return false; return true; }
	// The beam's change whole at both times within 2 tics of it (PLAN.md, "MAP21: the beam's holes at once"): the
	// setting n, NOW hole n alone open (none for off), THEN the emitter's beam on wall n (none for off).
	bool BeamAt(int n)
	{
		let c = Cause(BEAM);
		if (c.setting != n || level.maptime - c.changedAt > 2) return false;
		if (n == 0 ? !(HoleShut(1) && HoleShut(2) && HoleShut(3)) : !OnlyHole(n)) return false;
		let em = th.emitters.Size() ? th.emitters[0] : null;
		if (!em) return false;
		return n == 0 ? em.dots.Size() == 0 : em.dots.Size() > 5 && abs(Actor.DeltaAngle(em.angle, em.args[n])) < 0.5;
	}
	string BeamInfo()
	{
		let c = Cause(BEAM);
		let em = th.emitters.Size() ? th.emitters[0] : null;
		return String.Format("setting %d, %d tics after the change; NOW %s; THEN %d dots at %.0f", c.setting,
			level.maptime - c.changedAt, Holes(), em ? em.dots.Size() : -1, em ? em.angle : -1);
	}
	Actor holder;              // (MODE=2) something solid standing in hole C while the beam leaves it
	int shimmersAt;

	void Shots(Actor mo)
	{
		if (S()) Wait(2);
		if (S()) { Pose(mo, 256, 312, 90); PressUse(mo); Next(); }
		if (S()) Wait(20);
		if (S()) { Check("tookClocked", h.carried == clocked, h.said); Next(); }
		// the valve, from the landing through 105: the target on the ledge, across the pit
		if (S()) { Pose(mo, 1200, 1280, 0); PressUse(mo); Next(); }
		if (S()) Wait(20);
		if (S()) { Check("hungIn105", F(105).door == clocked, h.said); Next(); }
		if (S()) { ShootAt(mo, 105, 125, (588, OFF + 1376, -2)); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("valveShotShut", Cause(VALVE).setting == 0, String.Format("setting %d", Cause(VALVE).setting)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("shotPitDry", Water() <= PIT + 1, String.Format("water %.1f", Water())); Next(); }
		if (S()) Wait(40);
		if (S()) { ShootAt(mo, 105, 125, (588, OFF + 1376, -2)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("valveShotOpenAgain", Cause(VALVE).setting == 1 && abs(Water() + 72) < 1, String.Format("water %.1f", Water())); Next(); }
		if (S()) Wait(200);
		if (S()) { Check("fullAgainAmbush", Ambushers(63) == 0, String.Format("%d still to come", Ambushers(63))); Next(); }
		if (S()) { Pose(mo, 1200, 1280, 0); PressUse(mo); Next(); }
		if (S()) Wait(20);
		// the belt, from the bay through 108, which looks straight at the hatch: the target over it
		if (S()) { Pose(mo, 1936, 1500, 90); PressUse(mo); Next(); }
		if (S()) Wait(20);
		if (S()) { Check("hungIn108", F(108).door == clocked, h.said); Next(); }
		if (S()) { ShootAt(mo, 108, 128, (1936, OFF + 1100, 16)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("beltShotRunning", Cause(BELT).setting == 1 && abs(FZ(2002, 1125) - 38) < 1, String.Format("setting %d top crate %.1f", Cause(BELT).setting, FZ(2002, 1125))); Next(); }
		if (S()) { ShootAt(mo, 108, 128, (1936, OFF + 1100, 16)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("beltShotStanding", Cause(BELT).setting == 0 && abs(FZ(2000, 1150) + 112) < 1, String.Format("setting %d step3 %.1f", Cause(BELT).setting, FZ(2000, 1150))); Next(); }
		if (S()) { Pose(mo, 1936, 1500, 90); PressUse(mo); Next(); }
		if (S()) Wait(20);
		// the beam, from optics through 106, which looks straight at the plan board: each of its four targets from
		// one place, the middle of 106's mouth, a step out of it
		if (S()) { Pose(mo, 1568, 2360, 270); PressUse(mo); Next(); }
		if (S()) Wait(20);
		if (S()) { Check("hungIn106", F(106).door == clocked, h.said); Next(); }
		// (the holes are at once: each change whole at both times 2 tics after the shot, PLAN.md "MAP21: the beam's
		// holes at once"; the shimmer NOW, as MAP34's)
		if (S()) { shimmersAt = th.shimmers; ShootAt(mo, 106, 126, (1504, OFF + 2820, 72)); Next(); }
		if (S()) Wait(2);
		if (S()) { Check("beamShotA", BeamAt(1), BeamInfo()); Check("beamShimmerNow", th.shimmers == shimmersAt + 1, String.Format("%d shimmers", th.shimmers - shimmersAt)); Next(); }
		if (S()) Wait(30);
		if (S()) { ShootAt(mo, 106, 126, (1580, OFF + 2820, 136)); Next(); }
		if (S()) Wait(2);
		if (S()) { Check("beamShotB", BeamAt(2), BeamInfo()); Next(); }
		if (S()) Wait(30);
		if (S()) { ShootAt(mo, 106, 126, (1556, OFF + 2820, 72)); Next(); }
		if (S()) Wait(2);
		if (S()) { Check("beamShotOff", BeamAt(0), BeamInfo()); Next(); }
		if (S()) Wait(30);
		if (S()) { ShootAt(mo, 106, 126, (1632, OFF + 2820, 72)); Next(); }
		if (S()) Wait(2);
		if (S()) { Check("beamShotC", BeamAt(3), BeamInfo()); Next(); }
		// something solid in hole C (a barrel) while the beam goes to A: A opens at once, C waits for it (nobody is shut
		// in a wall), and shuts the tic it is out
		if (S()) { if (First()) holder = Actor.Spawn("ExplosiveBarrel", (1672, 2576, -40)); Wait(30); }
		if (S()) { ShootAt(mo, 106, 126, (1504, OFF + 2820, 72)); Next(); }
		if (S()) Wait(10);
		if (S())
		{
			Check("beamHoleWaitsForWhoStandsInIt", Cause(BEAM).setting == 1 && HoleOpen(1) && HoleShut(2) && HoleOpen(3) && holder
				&& holder.health > 0 && abs(holder.pos.x - 1672) < 1 && abs(holder.pos.z + 40) < 1, BeamInfo());
			if (holder) holder.Destroy();
			Next();
		}
		if (S()) Wait(2);
		if (S()) { Check("beamHoleShutWhenClear", Cause(BEAM).setting == 1 && OnlyHole(1), BeamInfo()); Next(); }
		if (S()) Done();
	}

	// === MODE=3: views, 140 tics each (a screenshot every 70 tics: tools/smoke_MAP21_3.cfg; two a view) ===========
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Pose(mo, x, y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void SetNow(int tid, int s) { let c = Cause(tid); th.SetCause(c, s, null); th.Snap(c); }
	// the clocked door taken from where it hangs and hung in frame n (the player posed in front of each, NOW),
	// a step each: then a view; 139 tics in all, as any view
	void Hang(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); PressUse(mo); Next(); }
	void Views(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		if (S()) { View(mo, "the start NOW: the dark machine and its desk; west of it the test frame, through 102 the hall THEN", 512, 64, 90); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the same spot THEN: the machine's shutter down; through 122 the hall NOW", 512, OFF + 64, 90); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "hall NOW from the north-east: the machine, Doom's stone, the benches' footprints", 980, 740, 215, 8); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "hall THEN from the north-east: the brass shutter, the benches", 980, OFF + 740, 215, 8); Next(); }
		if (S()) Wait(139);
		// --- the machine's faces (PLAN.md, "MAP21: the machine's faces"), THEN and NOW from the same spot
		if (S()) { View(mo, "the machine THEN from the north (as Vadim's screenshot): the works, the port, MACHINE 7", 512, OFF + 744, 270, -8); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine NOW from the north: the same, dead", 512, 744, 270, -8); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine THEN from the north-west: the north and west faces, their corner", 200, OFF + 660, 311, -4); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine NOW from the north-west", 200, 660, 311, -4); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine THEN from the east: the power side, the wing's corner", 980, OFF + 340, 180, -4); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine NOW from the east", 980, 340, 180, -4); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine THEN from the south at 300: the front, the towers, the alcove, its shutter", 512, OFF + 24, 90, -8); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the machine NOW from the south at 300: the front, 101", 512, 24, 90, -8); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "THEN in the alcove before its shutter, looking up: the piece over it, the inner faces", 512, OFF + 240, 90, -45); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "NOW in the alcove before 101, looking up", 512, 240, 90, -45); Next(); }
		if (S()) Wait(139);
		// the run card on the east tower (face B), from the dais behind the desk (2026-12-20: PLAN.md, "The story's
		// experiment: the run card at the machine and the door left for the morning"); NOW its holder empty
		if (S()) { View(mo, "THEN from the dais: the run card on the east tower, EXPERIMENT 1", 500, OFF + 200, 30, -6); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "NOW from the dais: the run card's holder on the east tower, empty", 500, 200, 30, -6); Next(); }
		if (S()) Wait(139);
		// MAP28's CALIBRATION doorway at the north end of the east wall, shut (2026-12-20, section 9 of map_longrun)
		if (S()) { View(mo, "THEN the east wall's north end: CALIBRATION over the shut doorway", 880, OFF + 736, 0); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "NOW the same: the doorway shut, forty years on", 880, 736, 0); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "vestibule NOW: bolted both ways, BLUE's far side", 1060, 530, 315); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "vestibule THEN: the porter's desk, the goods edge, the turnstile", 1060, OFF + 530, 315); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the corridor NOW from its south end", 1408, 176, 90); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the pocket THEN: the night grille, NO DOORS BEYOND THIS POINT, frame 123", 1480, OFF + 610, 200); Next(); }
		if (S()) Wait(139);
		// --- the pocket is the corridor (PLAN.md, "MAP21: the pocket is the corridor"): the two times one place
		if (S()) { View(mo, "the pocket THEN looking north: through the night grille the corridor at night, its night lamps, its doors shut", 1408, OFF + 420, 90); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the same spot NOW: the grille's wreck (stubs in the walls, the floor and the ceiling, a piece of rail hanging, bars on the floor), the corridor", 1408, 420, 90); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the pocket THEN facing west from 123: the turnstile, the clock", 1460, OFF + 470, 180); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the same spot NOW: the turnstile's wreck in its choked opening, the clock", 1460, 470, 180); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "frame 123 THEN from in front, empty: the wall over it", 1376, OFF + 480, 0, -14); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "frame 103 NOW from in front, empty: the wall over it", 1376, 480, 0, -14); Next(); }
		if (S()) Wait(139);
		if (S()) Hang(mo, 256, 312, 90);                    // the clocked door from 102 ...
		if (S()) Wait(8);
		if (S()) Hang(mo, 1470, 480, 0);                    // ... into 103 (its shadow in 123)
		if (S()) Wait(8);
		if (S()) { Info(String.Format("the clocked door in 103: %d", F(103).door == clocked));
			View(mo, "the pocket THEN through the clocked door in 123 (as Vadim's screenshot): the corridor NOW, the clock and the turnstile's wreck", 1390, OFF + 380, 32); Next(); }
		if (S()) Wait(119);
		if (S()) { View(mo, "the corridor NOW through the clocked door in 103: the pocket THEN, the goods edge", 1390, 380, 32); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the pocket THEN straight at the clocked door in 123: opposite 103 NOW the turnstile's wreck, the clock's wall", 1390, OFF + 480, 0); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the corridor NOW straight at the clocked door in 103: opposite 123 THEN the turnstile, the clock's wall", 1390, 480, 0); Next(); }
		if (S()) Wait(139);
		if (S()) Hang(mo, 1470, 480, 0);                    // the clocked door back into 102
		if (S()) Wait(8);
		if (S()) Hang(mo, 256, 312, 90);
		if (S()) Wait(8);
		if (S()) { Info(String.Format("the clocked door in 102: %d", F(102).door == clocked));
			View(mo, "the start NOW again, the clocked door back in 102", 512, 64, 90); Next(); }
		if (S()) Wait(119);
		// --- the cellar: the valve (found open)
		if (S()) { View(mo, "the cellar NOW, the valve open (found): the pit full, the stream from the pipe onto the water, the dead lever VALVE", 1076, 1540, 212, 16); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the cellar THEN, the valve open: the stream from the pipe to the pit's floor, its wet patch, the tanks, the target on the ledge", 1076, OFF + 1540, 212, 16); Next(); }
		if (S()) Wait(139);
		if (S()) { SetNow(VALVE, 0); View(mo, "the cellar NOW, the valve shut: the pit dry, the pipe dry, the store's pressure door", 1076, 1540, 212, 16); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the cellar THEN, the valve shut: no stream", 1076, OFF + 1540, 212, 16); Next(); }
		if (S()) Wait(139);
		if (S()) { SetNow(VALVE, 1); Hang(mo, 256, 312, 90); }
		if (S()) Wait(8);
		if (S()) Hang(mo, 1200, 1280, 0);
		if (S()) Wait(8);
		if (S()) { Info(String.Format("the clocked door in 105: %d", F(105).door == clocked));
			View(mo, "the cellar THEN by the lever, the valve open: through 125 the cellar NOW, the stream onto the water", 1130, OFF + 1300, 352); Next(); }
		if (S()) Wait(119);
		if (S()) { View(mo, "the cellar NOW in front of 105 (where its target is shot from): through it the cellar THEN, the ledge's target, the stream", 1190, 1280, 0); Next(); }
		if (S()) Wait(139);
		// --- the goods bay: the belt (found standing)
		if (S()) { View(mo, "the goods bay NOW, the belt standing (found): the dead belt, its crates in dust, the hatch stair, the gallery", 1640, 1320, 300, 12); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the goods bay THEN, the belt standing: four crates on it, the flap, the railed hatch, the target over it", 1640, OFF + 1320, 300, 12); Next(); }
		if (S()) Wait(139);
		if (S()) { SetNow(BELT, 1); View(mo, "the goods bay THEN, the belt running: crates ride into the hatch, new ones out of the flap", 1640, OFF + 1320, 300, 12); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the goods bay NOW, the belt running: the heap up to the gallery, no crates on the belt", 1640, 1320, 300, 12); Next(); }
		if (S()) Wait(139);
		if (S()) Hang(mo, 1200, 1280, 0);
		if (S()) Wait(8);
		if (S()) Hang(mo, 1936, 1500, 90);
		if (S()) Wait(8);
		if (S()) { Info(String.Format("the clocked door in 108: %d", F(108).door == clocked));
			View(mo, "the goods bay THEN by the lever, the belt running: through 128 the bay NOW, the heap", 1904, OFF + 1430, 70); Next(); }
		if (S()) Wait(119);
		if (S()) { SetNow(BELT, 0); View(mo, "the goods bay NOW in front of 108, the belt standing: through it THEN, the hatch and its target, the crates", 1936, 1440, 90, 4); Next(); }
		if (S()) Wait(139);
		// --- optics: the beam (found at C)
		if (S()) { View(mo, "optics NOW, the beam at C (found): hole C open under its plate, the plates A and B, the emitter's wreck, the board faded", 1180, 2340, 40); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "optics THEN, the beam at C: the emitter, the beam to C under its plate, the plan board and its targets", 1180, OFF + 2340, 40); Next(); }
		if (S()) Wait(139);
		if (S()) { SetNow(BEAM, 1); View(mo, "optics NOW, the beam at A: hole A open, C shut", 1640, 2340, 145); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "optics THEN, the beam at A", 1640, OFF + 2340, 145); Next(); }
		if (S()) Wait(139);
		if (S()) { SetNow(BEAM, 3); Hang(mo, 1936, 1500, 90); }
		if (S()) Wait(8);
		if (S()) Hang(mo, 1568, 2360, 270);
		if (S()) Wait(8);
		if (S()) { Info(String.Format("the clocked door in 106: %d", F(106).door == clocked));
			View(mo, "optics THEN by the lever, the beam at C: through 126 optics NOW, hole C", 1600, OFF + 2420, 240); Next(); }
		if (S()) Wait(119);
		if (S()) { View(mo, "optics NOW in front of 106 (where the targets are shot from): through it THEN, the plan board and its four targets", 1568, 2380, 270, -6); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the lobby THEN: RED's far side, the desk, the clock", LX + 990, OFF + 600, 215); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the lobby NOW: dust, RED's far side as THEN, the blue armour (no secret now)", LX + 990, 600, 215); Next(); }
		if (S()) Wait(139);
		// --- the pass office: THEN a booth against the vestibule's south wall, BLUE's far side in it; NOW its footprint
		if (S()) { View(mo, "the vestibule NOW: the booth's footprint, BLUE's far side", 1168, 420, 270, 6); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the vestibule THEN: the pass office, PASSES, the megasphere behind the glass", 1168, OFF + 420, 270, 6); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "inside the booth THEN: out through the glass to the vestibule", 1130, OFF + 236, 60); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "inside the booth THEN: BLUE's far side", 1214, OFF + 246, 200); Next(); }
		if (S()) Wait(139);
		// --- the second pocket frame, 104 NOW and 124 THEN, at the corridor's south end
		if (S()) { View(mo, "the corridor's south end NOW: frame 104", 1376, 320, 270); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the pocket's south end THEN: frame 124", 1376, OFF + 320, 270); Next(); }
		if (S()) Wait(139);
		// --- GREEN, and the night room's two times
		if (S()) { View(mo, "the bay cellar NOW: GREEN leaning on the west wall, the super shotgun", 2080, 990, 190); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the night room NOW, dead: GREEN's far side, the armour bonuses on the runner", 660, 912, 180); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the night room NOW, dead: stone where the brass frame is THEN", 380, 912, 0); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the night room THEN: the brass frame HOME, the candelabra", 380, OFF + 912, 0); Next(); }
		if (S()) Wait(139);
		// --- the night keys' box: shut, then both keys turned (by script): the shutter up for good
		if (S()) { View(mo, "the hall THEN: the brass shutter down, the night keys' box beside it", 512, OFF + 600, 90); Next(); }
		if (S()) Wait(139);
		if (S()) { keyBox.turned = true; keyBox.ShowTurned(); View(mo, "the hall THEN, both keys turned: the shutter up, the night room", 512, OFF + 600, 90); Next(); }
		if (S()) Wait(139);
		// --- the two laws (2026-11-28): 104 NOW the clocked door's alone (its trim); BLUE hung THEN in 124 by script,
		// so its old self hangs NOW in 104 all the same (PLAN.md, "The two laws in MAP21, MAP22 and MAP24")
		if (S()) { HangIn(blue, F(124)); Info(String.Format("old BLUE in 104: %d", F(104).door && F(104).door.IsOld()));
			View(mo, "the corridor's south end NOW: old BLUE in 104 (BLUE hung THEN in 124), the clocked door's trim", 1376, 320, 270); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "old BLUE in 104 NOW, close", 1376, 236, 270, 4); Next(); }
		if (S()) Wait(139);
		// --- the painting THE FIRST DOOR in MAP11's lobby (PLAN.md, "The first door's loop made readable"): NOW aged
		// (Post Box), THEN fresh (Thaw), on the north wall between the way north and the clock
		if (S()) { View(mo, "the lobby NOW: the painting THE FIRST DOOR (aged)", 3264, 380, 90, -15); Next(); }
		if (S()) Wait(139);
		if (S()) { View(mo, "the lobby THEN: the painting THE FIRST DOOR (fresh)", 3264, OFF + 380, 90, -15); Next(); }
		if (S()) Wait(139);
	}

	// === MODE=45: the test frame, the machine shut, the night keys' box (a view each 70 tics, shot at its end) ==========
	void TestFrameViews(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		if (S()) { View(mo, "the start NOW, as the player stands", 512, 64, 90); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "the start NOW, turned to the test frame", 512, 64, 131); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "NOW before the test frame, the hall THEN through it", 256, 200, 90); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "NOW the test frame from behind", 330, 560, 250); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "NOW the machine's empty frame", 512, 236, 90); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN before the test frame: the plate and the tag", 256, OFF + 200, 90, -8); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN close: the tag", 256, OFF + 280, 90, -36); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN the test frame from the south-east", 370, OFF + 210, 125); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN the test frame from behind", 340, OFF + 560, 245); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN the machine, its shutter down", 512, OFF + 60, 90); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN the machine's shutter, near", 512, OFF + 230, 90); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN the brass shutter and the night keys' box", 480, OFF + 610, 90); Next(); }
		if (S()) Wait(69);
		if (S()) { View(mo, "THEN the night keys' box, near", 440, OFF + 690, 90, 5); Next(); }
		if (S()) Wait(69);
		if (S()) { keyBox.turned = true; keyBox.ShowTurned(); View(mo, "THEN both keys turned, the shutter up", 480, OFF + 660, 90, 3); Next(); }
		if (S()) Wait(69);
		if (S()) Hang(mo, 256, 312, 90);
		if (S()) { View(mo, "NOW the test frame empty", 330, 200, 115); Next(); }
		if (S()) Wait(68);
		if (S()) { View(mo, "THEN the test frame empty", 330, OFF + 200, 115); Next(); }
		if (S()) Wait(69);
		if (S()) Done();
	}

	// === MODE=5: the wall over every frame and far side, from in front, THEN and NOW (PLAN.md, "MAP21: the pocket
	// is the corridor"; tools/smoke_MAP21_5.cfg shoots every 35 tics, two a view, the later one kept) ===========
	static const double FV[] = {
		// x, y (NOW's), angle, pitch
		256, 232, 90, -14,              //  0 102 / 122, the test frame
		1376, 480, 0, -14,              //  1 103 / 123, the corridor's (the pocket's) east wall
		1376, 330, 270, -14,            //  2 104 / 124, its south end
		1090, 1280, 0, -14,             //  3 105 / 125, the landing's east wall
		1568, 2470, 270, -14,           //  4 106 / 126, optics' south wall
		1936, 1400, 90, -14,            //  5 108 / 128, the goods bay's north wall
		LX + 880, 320, 0, -14,          //  6 110 / 130, the lobby's east wall
		LX + 150, 320, 180, -14,        //  7 RED's far side, the lobby's west wall
		1168, 400, 270, -14,            //  8 BLUE's far side, the vestibule's south wall (THEN in the pass office)
		1214, 246, 200, -14,            //  9 ... THEN from inside the pass office
		520, 912, 180, -10,             // 10 GREEN's far side, the night room's west end
		500, 912, 0, -10,               // 11 the brass frame HOME (190) THEN, its east end (NOW stone)
		1260, 304, 0, -14,              // 12 the vestibule's bolted door NOW, the goods edge and NO DOORS THEN
		1440, 1310, 0, -14,             // 13 GOODS' door from the corridor (THEN beyond the grille)
		1380, 1472, 180, -14,           // 14 CELLAR's door from the corridor
		1408, 2120, 90, -14,            // 15 OPTICS' door at the corridor's north end
		860, 384, 0, -14,               // 16 the hall's doorway to the vestibule
		LX + 150, 160, 180, -14,        // 17 the lobby's way to the cloakroom
		160, 384, 180, -14              // 18 the hall's west wall: MAP25's doors THEN (a face only), Doom's stone NOW
	};
	void FrameViews(Actor mo)
	{
		if (tic == 10) mo.bInvisible = true;
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70, k = i / 2;
		if (k * 4 >= FV.Size()) { if (k * 4 == FV.Size() && !(i % 2)) Console.Printf("AJARTEST frameViewsDone=1"); return; }
		Pose(mo, FV[k * 4], FV[k * 4 + 1] + (i % 2 ? 0 : OFF), FV[k * 4 + 2], FV[k * 4 + 3]);
		Info(String.Format("frame view %d (%s): row %d", i, i % 2 ? "NOW" : "THEN", k));
	}

	// === MODE=4: the causes shown (posed): the crates, the streams, the levers beside their frames =========
	int OldCrates()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarOldCrate");
		Actor a;
		while (a = Actor(it.Next())) n++;
		return n;
	}
	// every crate standing on the belt THEN has its dusty twin NOW at the same spot, solid, and there are no others
	bool TwinsRight(AjarGoodsIn gi, out string info)
	{
		int twins = 0;
		bool ok = true;
		for (int i = 0; i < gi.crates.Size(); i++)
		{
			let c = gi.crates[i];
			if (!c || c.bDestroyed || c.pos.x - 16 < gi.FlapX() || abs(c.pos.z - gi.pos.z) >= 1) continue;
			twins++;
			Vector2 want = (c.pos.x, c.pos.y - OFF);
			if (!c.twin || (c.twin.pos.xy - want).Length() > 0.5 || !c.twin.bSolid) ok = false;
			info = info .. String.Format(" (%.0f,%.0f)%s", want.x, want.y, c.twin ? String.Format("=(%.0f,%.0f)", c.twin.pos.x, c.twin.pos.y) : "-");
		}
		return ok && twins == OldCrates();
	}
	AjarStream Stream(bool then)
	{
		let it = ThinkerIterator.Create("AjarStream");
		AjarStream s;
		while (s = AjarStream(it.Next())) if (th.when.InThen(s.pos.xy) == then) return s;
		return null;
	}
	Array<double> xs;
	Array<AjarGoodsCrate> seen;
	void Remember(AjarGoodsIn gi)
	{
		xs.Clear(); seen.Clear();
		for (int i = 0; i < gi.crates.Size(); i++) if (gi.crates[i]) { seen.Push(gi.crates[i]); xs.Push(gi.crates[i].pos.x); }
	}
	// how far the crates remembered have moved since, the least or the most (those gone over the edge left out)
	double Moved(bool least)
	{
		double r = least ? 1e9 : 0;
		for (int i = 0; i < seen.Size(); i++)
		{
			if (!seen[i] || seen[i].bDestroyed || seen[i].fell) continue;
			double d = abs(seen[i].pos.x - xs[i]);
			r = least ? min(r, d) : max(r, d);
		}
		return r;
	}
	// USE on a cause's lever from the spot 32 out from the wall where the lever and its frame meet
	void UseBeside(Actor mo, double x, double y, Vector2 lever)
	{
		Pose(mo, x, y, VectorAngle(lever.x - x, lever.y - y));
		PressUse(mo);
	}
	AjarGoodsIn gi;
	int was;
	void Causes(Actor mo)
	{
		if (S()) Wait(3);
		if (S())
		{
			gi = AjarGoodsIn.Get();
			string info = "";
			Check("fourCratesStandOnTheBelt", gi && gi.crates.Size() == 4 && gi.OnBelt() == 4 && Cause(BELT).setting == 0, gi ? String.Format("%d crates, %d on the belt", gi.crates.Size(), gi.OnBelt()) : "no goods-in");
			bool twins = gi && TwinsRight(gi, info);
			Check("dustyCratesNowWhereThenStand", twins && OldCrates() == 4, String.Format("%d old crates:%s", OldCrates(), info));
			let sn = Stream(false), st = Stream(true);
			Check("streamsShownValveOpen", sn && st && sn.Shown() && st.Shown() && !sn.bInvisible && !st.bInvisible && st.patch && !st.patch.bInvisible,
				sn && st ? String.Format("now %d then %d", sn.Shown(), st.Shown()) : "no streams");
			Check("streamFallsOntoTheWaterNow", sn && abs(sn.pos.z - Water()) < 1 && abs(sn.pos.z + sn.scale.y * 64 - (-16)) < 1, sn ? String.Format("from %.1f to %.1f, water %.1f", sn.pos.z + sn.scale.y * 64, sn.pos.z, Water()) : "");
			Check("streamFallsToTheFloorThen", st && abs(st.pos.z - PIT) < 1 && abs(st.pos.z + st.scale.y * 64 - (-16)) < 1, st ? String.Format("from %.1f to %.1f", st.pos.z + st.scale.y * 64, st.pos.z) : "");
			// the pipe is real (PLAN.md, "MAP21: the pipe is real"): over the stream the pipe's ceiling, its mouth at
			// -16; 20 east of it the room's (216); the stream's top is that ceiling
			for (int k = 0; k < 2; k++)
			{
				AjarStream s = k ? st : sn;
				double y = PIPE_Y + (k ? OFF : 0);
				double c = CZ(PIPE_X, y), room = CZ(PIPE_X + 20, y);
				Check(k ? "pipeIsRealThen" : "pipeIsRealNow", abs(c - (-16)) < 0.01 && abs(room - 216) < 0.01
					&& s && (s.pos.xy - (PIPE_X, y)).Length() < 0.5 && abs(s.pos.z + s.scale.y * 64 - CZ(s.pos.x, s.pos.y)) < 1,
					String.Format("ceiling over the stream %.1f, 20 east %.1f; the stream at (%.1f,%.1f), its top %.1f",
						c, room, s ? s.pos.x : 0, s ? s.pos.y : 0, s ? s.pos.z + s.scale.y * 64 : 0));
			}
			Next();
		}
		// the valve's lever, beside 125: shut, and both streams stop at once; open again, both run
		if (S()) { UseBeside(mo, 1200, OFF + 1320, (1232, OFF + 1360)); Next(); }
		if (S()) Wait(1);
		if (S())
		{
			Check("valveLeverBesideItsFrame", Cause(VALVE).setting == 0, String.Format("setting %d", Cause(VALVE).setting));
			Check("streamsStopAtOnce", !Stream(false).Shown() && !Stream(true).Shown() && Stream(false).bInvisible && Stream(true).bInvisible && Stream(true).patch.bInvisible);
			Next();
		}
		if (S()) { UseBeside(mo, 1200, OFF + 1320, (1232, OFF + 1360)); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("streamsRunAgain", Cause(VALVE).setting == 1 && Stream(false).Shown() && Stream(true).Shown()); Next(); }
		// the belt's lever, beside 128: it runs; the crates ride, the dusty ones are gone at once
		if (S()) { Remember(gi); UseBeside(mo, 1904, OFF + 1504, (1872, OFF + 1536)); Next(); }
		if (S()) Wait(1);
		if (S())
		{
			Check("beltLeverBesideItsFrame", Cause(BELT).setting == 1, String.Format("setting %d", Cause(BELT).setting));
			Check("noDustyCratesWhileItRuns", OldCrates() == 0, String.Format("%d", OldCrates()));
			Next();
		}
		if (S()) Wait(35);
		if (S()) { Check("cratesRide", Moved(true) > 20, String.Format("the least moved %.1f", Moved(true))); Next(); }
		if (S()) Wait(300);
		if (S())
		{
			string rides = "";
			bool fair = gi.rides.Size() > 0;
			for (int i = 0; i < gi.rides.Size(); i++) { rides = rides .. " " .. gi.rides[i]; if (gi.rides[i] < 105 || gi.rides[i] > 175) fair = false; }
			Check("cratesGoneIntoTheHatch", gi.gone >= 3, String.Format("%d gone", gi.gone));
			Check("newCratesComeOutOfTheFlap", gi.made >= 3, String.Format("%d made", gi.made));
			Check("aboutFourOnTheBelt", gi.OnBelt() >= 3 && gi.OnBelt() <= 5, String.Format("%d on the belt", gi.OnBelt()));
			Check("flapToHatchIn3To5s", fair, "tics:" .. rides);
			Check("noDustyCratesStill", OldCrates() == 0);
			Next();
		}
		// stopped: they stand where they are, THEN and (in dust) NOW
		if (S()) { UseBeside(mo, 1904, OFF + 1504, (1872, OFF + 1536)); Next(); }
		if (S()) Wait(60);                                                          // (what rides slides a little: Doom's friction)
		if (S()) { Check("beltStopped", Cause(BELT).setting == 0); Remember(gi); was = gi.made; Next(); }
		if (S()) Wait(70);
		if (S())
		{
			string info = "";
			Check("cratesStand", Moved(false) < 0.5 && gi.made == was, String.Format("the most moved %.2f, %d made", Moved(false), gi.made - was));
			Check("dustyCratesNowWhereThenStopped", TwinsRight(gi, info) && OldCrates() == gi.OnBelt() && OldCrates() >= 3, String.Format("%d old, %d on the belt:%s", OldCrates(), gi.OnBelt(), info));
			Next();
		}
		// the beam's lever, beside 126: C to off
		if (S()) { UseBeside(mo, 1600, OFF + 2352, (1632, OFF + 2320)); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("beamLeverBesideItsFrame", Cause(BEAM).setting == 0, String.Format("setting %d", Cause(BEAM).setting)); Check("beamOffAtOnceByTheLever", BeamAt(0), BeamInfo()); Next(); }
		if (S()) Done();
	}

	// === MODE=41: the pipe in the pit, real (PLAN.md, "MAP21: the pipe is real"; tools/smoke_MAP21_41.cfg shoots
	// every 70 tics, two a view): the valve as found (open, the streams running), from an eye held still ===========
	const PIPE_X = 592; const PIPE_Y = 1248;
	AjarTourCam21 cam;
	static const double PV[] = {
		// the eye x, y (NOW's), z; where it looks: x, y, z; THEN (1) or NOW (0)
		650, 1320, -15,   592, 1248, 24,  0,     // 0 NOW from the ledge, close: along the wall at the pipe
		606, 1284, -62,   592, 1248, -16, 0,     // 1 NOW its mouth from below, low at the ledge's edge
		1200, 1280, 1,    592, 1248, 40,  0,     // 2 NOW from the landing by 105, west across the pit
		610, 1430, -15,   592, 1248, 60,  0,     // 3 NOW from the north, along the wall: the pipe clear of it
		650, 1320, -15,   592, 1248, 24,  1,     // 4 THEN from the ledge, close
		612, 1252, -159,  592, 1248, -16, 1,     // 5 THEN its mouth from the pit's floor under it
		1200, 1280, 1,    592, 1248, 40,  1      // 6 THEN from the landing by 125
	};
	void PipeViews(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		for (int v = 0; v * 7 < PV.Size(); v++)
		{
			if (S())
			{
				double dy = PV[v * 7 + 6] ? OFF : 0;
				Vector3 eye = (PV[v * 7], PV[v * 7 + 1] + dy, PV[v * 7 + 2]);
				Vector3 at = (PV[v * 7 + 3], PV[v * 7 + 4] + dy, PV[v * 7 + 5]);
				if (!cam) cam = AjarTourCam21(Actor.Spawn("AjarTourCam21", eye));
				cam.SetOrigin(eye, false);
				Vector3 d = at - eye;
				cam.angle = VectorAngle(d.x, d.y);
				cam.pitch = -atan2(d.z, d.xy.Length());
				cam.ClearInterpolation();
				mo.player.camera = cam;
				Info(String.Format("pipe view %d (%s): eye (%.0f,%.0f,%.0f) angle %.1f pitch %.1f; valve %d", v, dy ? "THEN" : "NOW",
					eye.x, eye.y, eye.z, cam.angle, cam.pitch, Cause(VALVE).setting));
				Next();
			}
			if (S()) Wait(139);
		}
		if (S()) Done();
	}

	// === MODE=42: the lobby and the gallery THEN as designed (PLAN.md, "MAP21: the lobby and the gallery THEN as
	// designed"): views from an eye held still, as MODE=41 (tools/smoke_MAP21_42.cfg shoots every 70 tics). RED's cage
	// on the gallery at both times; the lobby THEN from RED's far side, the key board with key 1 and after it is taken,
	// the street doors' evening light, the board of honour; the same places NOW.
	static const double LV[] = {
		// the eye x, y (NOW's), z; where it looks: x, y, z; THEN (1) or NOW (0)
		1800, 1300, 1,     2096, 1488, 100,  0,   //  0 NOW the cage from the bay's floor: torn, the gate's leaf gone, RED
		2096, 1200, 97,    2096, 1500, 100,  0,   //  1 NOW the cage from the gallery: the open gate, RED inside
		1800, 1300, 1,     2096, 1488, 100,  1,   //  2 THEN the cage from the bay's floor: clean, the gate shut, padlocked
		2096, 1200, 97,    2096, 1500, 100,  1,   //  3 THEN the cage from the gallery (nobody comes here THEN): the gate
		1880, 1330, 1,     2040, 1450, 70,   0,   //  4 NOW the torn corner from the bay's floor
		2070, 1526, 97,    2034, 1442, 140,  0,   //  5 NOW within the cage along its west mesh: the tear from inside
		2154, 1504, 97,    2126, 1440, 100,  0,   //  6 NOW within the cage: the hinge post from inside
		2600, 320, 41,     3584, 320, 60,    1,   //  7 THEN the lobby from RED's far side, looking east
		2900, 470, 41,     2900, 640, 50,    1,   //  8 THEN the key board behind the desk's west end, key 1 on it
		2900, 584, 46,     2900, 640, 50,    1,   //  9 THEN the key board close: key 1 on hook 1
		3072, 330, 41,     3072, 0, 60,      1,   // 10 THEN the street doors, the evening light on the floor before them
		3328, 140, 80,     3328, 0, 170,     1,   // 11 THEN the board of honour, every photograph up
		3072, 560, 41,     3300, 0, 80,      1,   // 12 THEN from behind the desk: the doors, their light and the board
		2900, 470, 41,     2900, 640, 50,    0,   // 13 NOW where the key board hung
		3072, 330, 41,     3072, 0, 60,      0,   // 14 NOW the street doors (as they are)
		3328, 140, 80,     3328, 0, 170,     0,   // 15 NOW where the board of honour hung
		2600, 320, 41,     3584, 320, 60,    0,   // 16 NOW the lobby from RED's far side
		2900, 584, 46,     2900, 640, 50,    1    // 17 THEN the key board close, key 1 taken (by touch): hook 1 empty
	};
	void LobbyViews(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		for (int v = 0; v * 7 < LV.Size(); v++)
		{
			if (S())
			{
				if (v * 7 + 7 == LV.Size())             // the last: key 1 taken (touched by the player, there)
				{
					let k = Key1Thing();
					mo.SetOrigin((KEY1_X, OFF + 600, 0), false);
					if (k) k.Touch(mo);
					Info(String.Format("key 1 taken: %d", h.Has(mo, 1)));
				}
				double dy = LV[v * 7 + 6] ? OFF : 0;
				Vector3 eye = (LV[v * 7], LV[v * 7 + 1] + dy, LV[v * 7 + 2]);
				Vector3 at = (LV[v * 7 + 3], LV[v * 7 + 4] + dy, LV[v * 7 + 5]);
				if (!cam) cam = AjarTourCam21(Actor.Spawn("AjarTourCam21", eye));
				cam.SetOrigin(eye, false);
				Vector3 d = at - eye;
				cam.angle = VectorAngle(d.x, d.y);
				cam.pitch = -atan2(d.z, d.xy.Length());
				cam.ClearInterpolation();
				mo.player.camera = cam;
				Info(String.Format("lobby view %d (%s): eye (%.0f,%.0f,%.0f) angle %.1f pitch %.1f", v, dy ? "THEN" : "NOW",
					eye.x, eye.y, eye.z, cam.angle, cam.pitch));
				Next();
			}
			if (S()) Wait(139);
		}
		if (S()) Done();
	}

	// === MODE=44: the heap of crates (tools/heap21.py; Vadim, 2026-12-16, image1: "Can we make it more realistic, so
	// they are here, but in more mess?"). The belt running NOW: up the heap to the gallery and down again by two lines
	// (heap21.CLIMB_WEST, CLIMB_NORTH: the model proves them at the build), the clocked door in hand; round its foot
	// on the bay's floor (ROUND_FOOT); the crates' tops where the model has them. The belt standing: the hatch's steps
	// as ever, and no way up (a push east from the top step stays in the hatch).
	static const double CLIMB_WEST[] = { 1800, 1260, 1820, 1200, 1860, 1150, 1900, 1140, 1944, 1140, 2000, 1140, 2096, 1140 };
	static const double CLIMB_NORTH[] = { 1856, 1340, 1880, 1290, 1880, 1240, 1912, 1200, 1950, 1192, 2000, 1196, 2096, 1196 };
	static const double ROUND_FOOT[] = { 1800, 1150, 1800, 1260, 1830, 1304, 1900, 1304, 1990, 1300 };
	// walk the points of a line, forward (back = false) or back: a step each
	void Legs(Actor mo, int n, int which, bool back)
	{
		for (int k = 0; k < n; k++)
		{
			int i = back ? n - 1 - k : k;
			double x = which == 0 ? CLIMB_WEST[2 * i] : which == 1 ? CLIMB_NORTH[2 * i] : ROUND_FOOT[2 * i];
			double y = which == 0 ? CLIMB_WEST[2 * i + 1] : which == 1 ? CLIMB_NORTH[2 * i + 1] : ROUND_FOOT[2 * i + 1];
			if (S()) Go(mo, x, y);
		}
	}
	void HeapWalks(Actor mo)
	{
		if (S())
		{
			if (clocked.frame) h.Unhang(clocked.frame);
			h.carried = clocked; clocked.carried = true; clocked.Hide();
			SetNow(BELT, 1);
			Wait(5);
		}
		if (S())
		{
			Check("heapTops", abs(FZ(1918, 1119) - 2) < 1 && abs(FZ(1964, 1117) - 20) < 1 && abs(FZ(2002, 1125) - 38) < 1
				&& abs(FZ(1996, 1183) - 34) < 1 && abs(FZ(1884, 1254) + 16) < 1 && abs(FZ(1937, 1346) + 8) < 1
				&& abs(FZ(1869, 1161) + 16) < 1 && abs(FZ(1864, 1108) + 8) < 1,
				String.Format("%.1f %.1f %.1f %.1f %.1f %.1f %.1f %.1f", FZ(1918, 1119), FZ(1964, 1117), FZ(2002, 1125), FZ(1996, 1183), FZ(1884, 1254), FZ(1937, 1346), FZ(1869, 1161), FZ(1864, 1108)));
			Check("doorInHand", h.carried == clocked);
			Pose(mo, 1800, 1260, 0);
			Next();
		}
		Legs(mo, 7, 0, false);
		if (S()) { Check("upByTheWestLine", abs(mo.pos.z - 56) < 1 && h.carried == clocked, Where(mo)); Next(); }
		Legs(mo, 7, 0, true);
		if (S()) { Check("downByTheWestLine", abs(mo.pos.z + 40) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 1856, 1340);
		Legs(mo, 7, 1, false);
		if (S()) { Check("upByTheNorthLine", abs(mo.pos.z - 56) < 1, Where(mo)); Next(); }
		Legs(mo, 7, 1, true);
		if (S()) { Check("downByTheNorthLine", abs(mo.pos.z + 40) < 1, Where(mo)); Next(); }
		Legs(mo, 5, 2, true);
		if (S()) { Check("roundTheFoot", mo.pos.z < -23 && mo.pos.x < 1840 && abs(mo.pos.y - 1150) < 8, Where(mo)); Next(); }     // on the belt by the heap's west foot
		Legs(mo, 5, 2, false);
		if (S()) { Check("roundTheFootBack", abs(mo.pos.z + 40) < 1 && mo.pos.x > 1980, Where(mo)); Next(); }
		if (S()) { SetNow(BELT, 0); Wait(5); }
		if (S())
		{
			Check("hatchStepsStanding", abs(FZ(1872, 1150) + 64) < 1 && abs(FZ(1936, 1150) + 88) < 1 && abs(FZ(2000, 1150) + 112) < 1
				&& abs(FZ(1884, 1254) + 40) < 1, String.Format("%.1f %.1f %.1f %.1f", FZ(1872, 1150), FZ(1936, 1150), FZ(2000, 1150), FZ(1884, 1254)));
			Pose(mo, 1872, 1150, 0);
			Next();
		}
		if (S()) Push(mo, 0, 105);
		if (S()) { Check("noWayUpStanding", mo.pos.z < -100 && mo.pos.x < 2032, Where(mo)); Next(); }
		if (S()) Done();
	}

	// === MODE=43: the places of Vadim's notes of 2026-12-16 (PLAN.md, "MAP21: three notes of 2026-12-16"), NOW: the
	// grille's wreck (image13), the heap (image1), the beam's holes changing (image19). 70 tics a view, a screenshot
	// every 35 (tools/smoke_MAP21_43.cfg: two a view, the first about 35 tics into it). Per view: eye x, y, z, looking at x, y, z, what is done first: 0
	// nothing, 1 the belt running, 2 standing, 3 the beam at C and then set to A (as a shot does: no snap), 4 set to C.
	static const double NV[] = {
		1408, 540, 1,      1408, 640, -50,   0,   //  0 the grille's wreck near, looking down (as image13)
		1408, 420, 1,      1408, 640, 1,     0,   //  1 ... from 220
		1408, 200, 1,      1408, 640, 20,    0,   //  2 ... from far, the corridor's south end
		1440, 580, 1,      1400, 640, 110,   0,   //  3 ... near, looking up at its head
		1408, 800, 1,      1408, 640, -20,   0,   //  4 ... from its north side
		1330, 560, 1,      1490, 640, 0,     0,   //  5 ... at a slant
		1930, 1330, 1,     1930, 1150, -30,  1,   //  6 the heap, the belt running: from the bay's floor north of it
		1640, 1320, 1,     1960, 1150, -10,  0,   //  7 ... from the north-west, the belt and the gallery
		2070, 1190, 97,    1900, 1160, -30,  0,   //  8 ... from the gallery's edge, down onto it
		1730, 1250, 1,     1950, 1140, 0,    0,   //  9 ... from the west
		1990, 1290, 1,     1890, 1140, -20,  0,   // 10 ... from its north-east foot
		1930, 1330, 1,     1930, 1150, -30,  2,   // 11 the belt standing: the hatch stair, as found
		1640, 1320, 1,     1960, 1150, -10,  0,   // 12 ... from the north-west
		1560, 2576, 1,     1680, 2576, 0,    3,   // 13 optics: hole C 35 tics after the beam left it for A
		1260, 2576, 1,     1130, 2576, 0,    4,   // 14 ... hole A (the beam at A) 35 tics after it left it for C
		1690, 1196, 1,     1960, 1210, -5,   1    // 15 the heap, the belt running, from the belt's west end (image1's spot)
	};
	void NoteViews(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(49); }
		for (int v = 0; v * 7 < NV.Size(); v++)
		{
			if (S())
			{
				int act = int(NV[v * 7 + 6]);
				if (act == 1 || act == 2) SetNow(BELT, act == 1 ? 1 : 0);
				if (act == 3) { SetNow(BEAM, 3); th.SetCause(Cause(BEAM), 1, null); }
				if (act == 4) { SetNow(BEAM, 1); th.SetCause(Cause(BEAM), 3, null); }
				Vector3 eye = (NV[v * 7], NV[v * 7 + 1], NV[v * 7 + 2]);
				Vector3 at = (NV[v * 7 + 3], NV[v * 7 + 4], NV[v * 7 + 5]);
				if (!cam) cam = AjarTourCam21(Actor.Spawn("AjarTourCam21", eye));
				cam.SetOrigin(eye, false);
				Vector3 d = at - eye;
				cam.angle = VectorAngle(d.x, d.y);
				cam.pitch = -atan2(d.z, d.xy.Length());
				cam.ClearInterpolation();
				mo.player.camera = cam;
				Info(String.Format("note view %d: eye (%.0f,%.0f,%.0f) angle %.1f pitch %.1f", v, eye.x, eye.y, eye.z, cam.angle, cam.pitch));
				Next();
			}
			if (S()) Wait(34);
			if (S()) { if (v == 13 || v == 14) Info(String.Format("note view %d at its first shot: %s", v, BeamInfo())); Next(); }
			if (S()) Wait(34);
		}
		if (S()) Done();
	}

	// === MODE=46: the goods lift, walked (tools/map_longrun.py, section 7b) ==================================
	// the car at both times: down -200, up -40
	bool CarAt(double z) { return abs(FZ(1900, 620) - z) < 0.01 && abs(FZ(1900, OFF + 620) - z) < 0.01; }
	string CarInfo() { return String.Format("setting %d, the car NOW %.1f THEN %.1f", Cause(CARLIFT).setting, FZ(1900, 620), FZ(1900, OFF + 620)); }
	int secretsWas;
	void LiftWalk(Actor mo)
	{
		if (S()) Wait(2);
		if (S())
		{
			Check("carFoundDownAtBothTimes", Cause(CARLIFT).setting == 0 && CarAt(-200), CarInfo());
			HangIn(clocked, F(103));
			Pose(mo, 1408, 480, 0);
			Next();
		}
		if (S()) Through(mo, 0);
		if (S()) { Check("inThePocketThen", InThen(mo) && mo.pos.x < 1504, Where(mo)); Next(); }
		// --- THEN: through the doorway, the car called from the landing
		if (S()) Go(mo, 1440, OFF + 584);
		if (S()) Go(mo, 1560, OFF + 584);
		if (S()) Go(mo, 1744, OFF + 568);
		if (S()) Use(mo, 270);
		if (S()) Wait(3);
		if (S()) { Check("lineUp", h.said == "The goods lift has stood at the landing for forty years.", h.said); Next(); }
		if (S()) Wait(75);
		if (S()) { Check("carUpAtBothTimes", Cause(CARLIFT).setting == 1 && CarAt(-40), CarInfo()); Next(); }
		// ridden down by the post's lever; the stores, their lever calls it away and back
		if (S()) Go(mo, 1744, OFF + 624);
		if (S()) Go(mo, 1904, OFF + 624);
		if (S()) Go(mo, 1904, OFF + 576);
		if (S()) Use(mo, 270);
		if (S()) Wait(3);
		if (S()) { Check("lineDown", h.said == "The goods lift was never called up.", h.said); Next(); }
		if (S()) Wait(75);
		if (S()) { Check("rodeDown", CarAt(-200) && abs(mo.pos.z + 200) < 0.01, CarInfo() .. " " .. Where(mo)); Next(); }
		if (S()) Go(mo, 1904, OFF + 640);
		if (S()) Go(mo, 1904, OFF + 784);
		if (S()) Go(mo, 1846, OFF + 784);
		if (S()) Use(mo, 180);
		if (S()) Wait(3);
		if (S()) { Check("backDoorLockedThen", h.said == "Locked for the night.", h.said); Next(); }
		if (S()) Go(mo, 2000, OFF + 784);
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S()) { Check("sentUpFromTheStores", CarAt(-40) && abs(mo.pos.z + 200) < 0.01 && mo.pos.y > OFF + 736, CarInfo() .. " " .. Where(mo)); Next(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S()) { Check("calledBackToTheStores", CarAt(-200), CarInfo()); Next(); }
		if (S()) Go(mo, 1904, OFF + 784);
		if (S()) Go(mo, 1904, OFF + 640);
		if (S()) Go(mo, 1904, OFF + 576);
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S()) { Check("rodeUp", CarAt(-40) && abs(mo.pos.z + 40) < 0.01, CarInfo() .. " " .. Where(mo)); Next(); }
		// the office THEN: its lever (away and back)
		if (S()) Go(mo, 1904, OFF + 624);
		if (S()) Go(mo, 2064, OFF + 576);
		if (S()) { Check("inTheOfficeThen", InThen(mo) && abs(mo.pos.z + 40) < 0.01 && mo.pos.x > 2032, Where(mo)); Next(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S()) { Check("sentDownFromTheOffice", CarAt(-200), CarInfo()); Next(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S()) { Check("calledBackToTheOffice", CarAt(-40), CarInfo()); Next(); }
		// back over the car and out to 123, NOW
		if (S()) Go(mo, 2100, OFF + 624);
		if (S()) Go(mo, 1744, OFF + 624);
		if (S()) Go(mo, 1560, OFF + 584);
		if (S()) Go(mo, 1440, OFF + 584);
		if (S()) Go(mo, 1420, OFF + 480);
		if (S()) Through(mo, 0);
		if (S()) { Check("outOf103Now", !InThen(mo) && mo.pos.x < 1504, Where(mo)); Next(); }
		// --- NOW, the car left up: the dead lever, the bridge, the office's secret
		if (S()) Go(mo, 1440, 584);
		if (S()) Go(mo, 1560, 584);
		if (S()) Go(mo, 1744, 568);
		if (S()) Use(mo, 270);
		if (S()) Wait(80);
		if (S()) { Check("leverDeadNow", Cause(CARLIFT).setting == 1 && CarAt(-40), CarInfo()); secretsWas = level.found_secrets; Next(); }
		if (S()) Go(mo, 1744, 624);
		if (S()) Go(mo, 2150, 624);
		if (S()) { Check("overTheBridgeNow", !InThen(mo) && abs(mo.pos.z + 40) < 0.01 && mo.pos.x > 2100, Where(mo)); Check("officeSecretCounted", level.found_secrets == secretsWas + 1, String.Format("%d then %d", secretsWas, level.found_secrets)); Next(); }
		if (S()) Go(mo, 2100, 624);
		if (S()) Go(mo, 1744, 624);
		if (S()) { Check("backOverTheBridge", abs(mo.pos.z + 40) < 0.01, Where(mo)); Next(); }
		// --- the car sent down from NOW: a shot through the clocked door in 104 at the landing's target
		if (S()) { HangIn(clocked, F(104)); Pose(mo, 1376, 200, 270); Next(); }
		if (S()) Wait(20);
		// from three places before the door, the car down, up, down: the leaves on the landing are clear of the shot
		// (measured from y 200: x 1374 to 1401 hit, 1371 and less miss, the doorway's south jamb in the way)
		if (S()) { Pose(mo, 1380, 200, 270); ShootAt(mo, 104, 124, (1549, OFF + 708, 14)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("shotFrom1380", Cause(CARLIFT).setting == 0 && CarAt(-200), CarInfo()); Pose(mo, 1396, 200, 270); ShootAt(mo, 104, 124, (1549, OFF + 708, 14)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("shotFrom1396", Cause(CARLIFT).setting == 1 && CarAt(-40), CarInfo()); Pose(mo, 1376, 200, 270); ShootAt(mo, 104, 124, (1549, OFF + 708, 14)); Next(); }
		if (S()) Wait(80);
		if (S()) { Check("shotDownThrough104", Cause(CARLIFT).setting == 0 && CarAt(-200), CarInfo()); Next(); }
		if (S()) { Pose(mo, 1376, 200, 270); PressUse(mo); Next(); }
		if (S()) Wait(20);
		if (S()) { Check("doorInHand", h.carried == clocked, h.said); Next(); }
		// --- NOW, the car left down, the door in hand: a run at the shaft does not cross it
		if (S()) Go(mo, 1440, 584);
		if (S()) Go(mo, 1560, 624);
		if (S()) { running = true; Next(); }
		if (S()) Push(mo, 0, 60);
		if (S()) { running = false; Check("shaftNotRunAcross", abs(mo.pos.z + 200) < 0.01 && mo.pos.x < 2032, Where(mo)); Next(); }
		// the stores, the back door from inside, the stair, the corridor
		if (S()) Go(mo, 1904, 640);
		if (S()) Go(mo, 1904, 784);
		if (S()) Go(mo, 1846, 784);
		if (S()) Use(mo, 180);
		if (S()) Wait(40);
		if (S()) Go(mo, 1752, 784);
		if (S()) Go(mo, 1546, 784);
		if (S()) { Check("upTheBackStair", abs(mo.pos.z + 40) < 0.01, Where(mo)); Next(); }
		if (S()) Use(mo, 180);
		if (S()) Wait(40);
		if (S()) Go(mo, 1440, 784);
		if (S()) { Check("outInTheCorridorDoorInHand", mo.pos.x < 1504 && abs(mo.pos.z + 40) < 0.01 && !InThen(mo) && h.carried == clocked, Where(mo)); Next(); }
		if (S()) Wait(250);
		if (S()) Go(mo, 1470, 784);
		if (S()) Use(mo, 0);
		if (S()) Wait(40);
		if (S()) { Check("stairShutFromTheCorridor", !Open(1512, 784) && !Open(1784, 784), String.Format("top %.0f, foot %.0f", CZ(1512, 784), CZ(1784, 784))); Next(); }
		if (S()) Done();
	}

	// === MODE=47: the goods lift, views: eye x, y, z, looking at x, y, z (y + 8192: THEN), the car's setting, 2: the
	// stair's top door opened ============================================================================
	static const double GV[] = {
		1350, 8680, 1,     1512, 8790, 5,     0,   //  0 THEN the doorway from the pocket
		1550, 8792, 1,     1900, 8826, -60,   0,   //  1 THEN the landing, the car down
		1550, 8792, 1,     1900, 8826, -60,   1,   //  2 THEN the car up
		2060, 8880, 1,     2352, 8800, -20,   1,   //  3 THEN the office
		1550, 600, 1,      1900, 634, -60,    1,   //  4 NOW the car up
		1550, 600, 1,      1900, 634, -60,    0,   //  5 NOW the car down
		1826, 770, -159,   2150, 800, -185,   0,   //  6 NOW the stores
		1380, 660, 1,      1512, 784, -5,     2,   //  7 NOW the stair's top in the corridor, its door open
		1826, 8962, -159,  2150, 8992, -185,  0,   //  8 THEN the stores
		1960, 8890, -159,  1880, 8736, -170,  0,   //  9 THEN on the car, down: its post
		2060, 688, 1,      2352, 608, -20,    1,   // 10 NOW the office
		1740, 784, -159,   1540, 784, -60,    0,   // 11 NOW the stair from its foot
		1700, 8850, 1,     1750, 8720, 0,     1,   // 12 THEN the landing's lever
		1380, 660, 1,      1512, 784, -5,     0,   // 13 NOW the stair's top shut, flush
		2010, 640, 1,      1900, 720, -120,   0,   // 14 NOW down the shaft to the stores' way in
		2300, 8800, 1,     2060, 8860, 0,     1,   // 15 THEN the office, looking back at the clock and the shaft
		1380, 500, 1,      1520, 590, -30,    0,   // 16 NOW the doorway from the corridor: its threshold
		2100, 640, 1,      2352, 624, 0,      1,   // 17 NOW the office's east wall, plain
		1345, 8672, 1,     1510, 8780, 5,     1,   // 18 THEN the doorway from the pocket: MAP25 MODE 23's view of it
		1345, 480, 1,      1510, 588, 5,      1,   // 19 NOW the same
		1640, 8800, 1,     1520, 8786, -5,    1,   // 20 THEN the doorway from the landing: its two leaves open
		1640, 608, 1,      1520, 594, -5,     1    // 21 NOW the same
	};
	void LiftViews(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(49); }
		for (int v = 0; v * 7 < GV.Size(); v++)
		{
			if (S())
			{
				int act = int(GV[v * 7 + 6]);
				SetNow(CARLIFT, act == 1 ? 1 : 0);
				Line top = LineBetween((1520, 752), (1520, 816));
				if (act == 2 && top) top.Activate(mo, 0, SPAC_Use);
				Vector3 eye = (GV[v * 7], GV[v * 7 + 1], GV[v * 7 + 2]);
				Vector3 at = (GV[v * 7 + 3], GV[v * 7 + 4], GV[v * 7 + 5]);
				if (!cam) cam = AjarTourCam21(Actor.Spawn("AjarTourCam21", eye));
				cam.SetOrigin(eye, false);
				Vector3 d = at - eye;
				cam.angle = VectorAngle(d.x, d.y);
				cam.pitch = -atan2(d.z, d.xy.Length());
				cam.ClearInterpolation();
				mo.player.camera = cam;
				h.said = "";
				Info(String.Format("lift view %d: eye (%.0f,%.0f,%.0f) angle %.1f pitch %.1f; %s", v, eye.x, eye.y, eye.z, cam.angle, cam.pitch, CarInfo()));
				Next();
			}
			if (S()) Wait(69);
		}
		if (S()) Done();
	}
	// === MODE=48: the lodgers (enemies.zs, AjarLodger.TimesLaw; PLAN.md, "MAP21's lodgers") ================
	AjarLodger lodgerIn[2];    // 0: 108's, 1: 105's
	int lodgersSeen, lodgersThen, lodgerBad, lodgerStirs, monsTotal, monsKilled;
	string LodgerIs(AjarLodger l)
	{
		return l ? String.Format("%d's lodger: inside %d, awake %d, gone %d, hole %d, wait %d, health %d, at %s", l.args[1], l.inside, l.awake,
			l.lawGone, l.hole ? l.hole.args[0] : 0, l.wait, l.health, Where(l)) : "no lodger";
	}
	bool LodgerHome(AjarLodger l)
	{
		return l && l.health > 0 && l.inside && !l.awake && !l.hole && l.bInvisible && !l.bSolid && !l.bShootable && (l.pos.xy - l.SpawnPoint.xy).Length() < 1;
	}
	bool LodgerKnocks(AjarLodger l) { return l.inside && l.hole && l.InStateSequence(l.CurState, l.FindState("Knock")); }
	// until it is out of its own frame NOW
	void LodgerOut(AjarLodger l, string what)
	{
		First();
		bool isOut = l.health > 0 && !l.inside;
		if (!isOut && Age() < 700) return;
		Check(what, isOut && l.hole == F(l.args[1]) && !InThen(l), String.Format("after %d tics; %s", Age(), LodgerIs(l)));
		Next();
	}
	// the player in front of a frame, a door in his hands or none: USE
	void UseAt(Actor mo, int f, AjarDoor d = null)
	{
		if (d) { if (d.frame) h.Unhang(d.frame); h.carried = d; d.carried = true; d.Hide(); }
		Aim(mo, FrontOf(F(f)), MouthMid(F(f)));
		PressUse(mo);
	}
	// n tics under an old door: it is not out and does not knock
	void LodgerStaysGone(AjarLodger l, string what, int n)
	{
		if (First()) lodgerStirs = 0;
		if (!LodgerHome(l)) lodgerStirs++;
		if (Age() < n) return;
		Check(what, lodgerStirs == 0 && F(l.args[1]).door && F(l.args[1]).door.IsOld(), String.Format("%d tics of %d not at home; %s; %s", lodgerStirs, n, OldDoors(), LodgerIs(l)));
		Next();
	}
	void LodgerShot(Actor mo, AjarLodger l) { l.DamageMobj(mo, mo, l.health, 'Hitscan', DMG_FORCED); }

	void Lodgers(Actor mo)
	{
		if (S())
		{
			let it = ThinkerIterator.Create("AjarLodger");
			AjarLodger l;
			while (l = AjarLodger(it.Next()))
			{
				lodgersSeen++;
				if (InThen(l)) lodgersThen++;
				if (l.args[1] == 108) lodgerIn[0] = l;
				if (l.args[1] == 105) lodgerIn[1] = l;
			}
			monsTotal = level.total_monsters;
			monsKilled = level.killed_monsters;
			Check("twoLodgersNowNoneThen", lodgersSeen == 2 && !lodgersThen && lodgerIn[0] && lodgerIn[1],
				String.Format("%d, %d THEN; %s; %s", lodgersSeen, lodgersThen, LodgerIs(lodgerIn[0]), LodgerIs(lodgerIn[1])));
			Next();
		}
		let bay = lodgerIn[0], cellar = lodgerIn[1];
		if (!bay || !cellar) { if (S()) Done(); return; }
		// all the way: out NOW only, and only its own frame
		for (int i = 0; i < 2; i++)
		{
			let l = lodgerIn[i];
			if ((l.hole && l.hole != F(l.args[1])) || (l.health > 0 && !l.inside && InThen(l) && !blunder)) lodgerBad++;
		}
		if (S())
		{
			Check("oneFrameEachCounted", bay.args[2] == 0 && cellar.args[2] == 0 && bay.bCountKill && cellar.bCountKill, String.Format("monsters in the level %d", monsTotal));
			Pose(mo, 512, 64, 90);
			Next();
		}
		if (S()) Wait(140);
		if (S()) { Check("asleepWhileThePlayerIsAway", LodgerHome(bay) && LodgerHome(cellar), LodgerIs(bay) .. "; " .. LodgerIs(cellar)); Next(); }

		// --- 108: it comes out; RED left THEN in 128 while it is out: gone at once, and stays gone
		if (S()) { Pose(mo, 1700, 1440, 0); Next(); }
		if (S()) LodgerOut(bay, "comesOutOf108");
		if (S()) Wait(35);
		if (S())
		{
			Check("stillOutBeforeTheOldDoor", !bay.inside, LodgerIs(bay));
			UseAt(mo, 128, red);
			Next();
		}
		if (S()) Wait(1);
		if (S()) { Check("outAndGoneAsOldRedHangsIn108", OldSelf(108, red, 40, 201) && LodgerHome(bay) && bay.lawGone, h.said .. "; " .. OldDoors() .. "; " .. LodgerIs(bay)); Pose(mo, 1700, 1440, 0); Next(); }
		if (S()) LodgerStaysGone(bay, "staysGoneFrom108", 700);

		// --- 105: untouched by 108's old door; it comes out, and the same with BLUE in 125
		if (S()) { Check("theOtherSleptOn", LodgerHome(cellar) && !cellar.lawGone, LodgerIs(cellar)); Pose(mo, 1100, 1440, 300); Next(); }
		if (S()) LodgerOut(cellar, "comesOutOf105");
		if (S()) Wait(35);
		if (S()) { Check("stillOutBeforeTheOldDoorIn105", !cellar.inside, LodgerIs(cellar)); UseAt(mo, 125, blue); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("outAndGoneAsOldBlueHangsIn105", OldSelf(105, blue, 40, 202) && LodgerHome(cellar) && cellar.lawGone, h.said .. "; " .. OldDoors() .. "; " .. LodgerIs(cellar)); Pose(mo, 1100, 1440, 300); Next(); }
		if (S()) LodgerStaysGone(cellar, "staysGoneFrom105", 700);
		if (S()) { Check("bothGoneStillCounted", level.total_monsters == monsTotal && level.killed_monsters == monsKilled && bay.health > 0 && cellar.health > 0, Kills()); Next(); }

		// --- BLUE taken down again THEN: back at home, asleep; it knocks; BLUE hung while it knocks: gone
		if (S()) { UseAt(mo, 125); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("backAsleepAsOldBlueGoes", h.carried == blue && !F(105).door && LodgerHome(cellar) && !cellar.lawGone, OldDoors() .. "; " .. LodgerIs(cellar)); Pose(mo, 1100, 1440, 300); Next(); }
		if (S())
		{
			First();
			if (LodgerKnocks(cellar) || Age() > 700)
			{
				Check("knocksAt105Again", LodgerKnocks(cellar), String.Format("after %d tics; ", Age()) .. LodgerIs(cellar));
				UseAt(mo, 125, blue);
				Next();
			}
		}
		if (S()) Wait(1);
		if (S()) { Check("knockingAndGone", OldSelf(105, blue, 40, 202) && LodgerHome(cellar), LodgerIs(cellar)); Pose(mo, 1100, 1440, 300); Next(); }
		if (S()) LodgerStaysGone(cellar, "staysGoneAfterKnocking", 200);
		if (S()) { UseAt(mo, 125); HangIn(blue, F(126)); Pose(mo, 1100, 1440, 300); Next(); }

		// --- out again; put THEN by script: home at once
		if (S()) LodgerOut(cellar, "outOf105Again");
		if (S()) { blunder = true; cellar.SetOrigin((1150, OFF + 1200, cellar.pos.z), false); Next(); }
		if (S()) Wait(1);
		if (S()) { blunder = false; Check("sentHomeFromThen", LodgerHome(cellar) && !InThen(cellar), LodgerIs(cellar)); Next(); }

		// --- every kill can be had: both met again and shot; dead they stay, whatever hangs in the frame
		if (S()) LodgerOut(cellar, "outOf105ToBeShot");
		if (S()) { LodgerShot(mo, cellar); UseAt(mo, 128); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("backAsleepAsOldRedGoes", h.carried == red && !F(108).door && LodgerHome(bay) && !bay.lawGone, OldDoors() .. "; " .. LodgerIs(bay)); Pose(mo, 1700, 1440, 0); Next(); }
		if (S()) LodgerOut(bay, "outOf108ToBeShot");
		if (S()) { LodgerShot(mo, bay); Next(); }
		if (S()) Wait(35);
		if (S()) { Check("bothKillsCounted", level.total_monsters == monsTotal && level.killed_monsters == monsKilled + 2, Kills()); deadAt = bay.pos; UseAt(mo, 128, red); Next(); }
		if (S()) Wait(70);
		if (S())
		{
			Check("deadStaysDeadUnderAnOldDoor", OldSelf(108, red, 40, 201) && bay.health <= 0 && !bay.inside && !bay.bInvisible && (bay.pos - deadAt).Length() < 1, LodgerIs(bay));
			UseAt(mo, 128);
			Next();
		}
		if (S()) Wait(140);
		if (S())
		{
			Check("andWhenItGoes", !F(108).door && bay.health <= 0 && !bay.inside && (bay.pos - deadAt).Length() < 1 && level.killed_monsters == monsKilled + 2, LodgerIs(bay) .. "; " .. Kills());
			Check("ownFrameAndNowAllAlong", lodgerBad == 0, String.Format("%d tics at another frame or time", lodgerBad));
			Next();
		}
		if (S()) Done();
	}
	bool blunder;
	Vector3 deadAt;
	string Kills() { return String.Format("monsters %d (were %d), killed %d (were %d)", level.total_monsters, monsTotal, level.killed_monsters, monsKilled); }

	// === MODE=9: doors beside walls and levers =========================================================
	// The three causes' levers THEN (NOW the same pictures are dead: no special), each beside its frame: the
	// lever's middle, which way it faces, its frame THEN, the cause.
	static const double LEVER_X[] = { 1232, 1872, 1632 };
	static const double LEVER_Y[] = { 9552, 9728, 10512 };
	static const double LEVER_OX[] = { -1, 0, 0 };
	static const double LEVER_OY[] = { 0, -1, 1 };
	static const int LEVER_FRAME[] = { 125, 128, 126 };
	static const int LEVER_CAUSE[] = { 11, 12, 13 };
	static const string LEVER_NAME[] = { "valve", "belt", "beam" };
	int leverWas;

	// the frame's mouth (its line 16 into the room): the middle, and which way the room is
	Vector2 MouthN(AjarFrame f) { Vector2 dir = h.FindLine(f.args[0]).delta.Unit(); return (dir.y, -dir.x); }
	Vector2 MouthMid(AjarFrame f) { Line l = h.FindLine(f.args[0]); return l.v1.p + l.delta / 2 + MouthN(f) * 16; }
	Vector2 FrontOf(AjarFrame f) { return MouthMid(f) + MouthN(f) * 40; }
	void Aim(Actor mo, Vector2 p, Vector2 at) { Pose(mo, p.x, p.y, VectorAngle(at.x - p.x, at.y - p.y)); }
	// the door d hung in f (by script), both of a lever's frames emptied first
	void HangIn(AjarDoor d, AjarFrame f)
	{
		AjarFrame tf = h.TwinFrame(f);
		if (d.frame) h.Unhang(d.frame);
		if (f.door) h.Unhang(f);
		if (tf && tf.door) h.Unhang(tf);
		h.carried = null;
		h.Hang(d, f);
	}
	// the two ends of a hung leaf
	Vector2 End(AjarDoor d, int sign) { return d.pos.xy + Actor.AngleToVector(d.angle - 90) * 32 * sign; }
	string LeafAt(AjarDoor d) { Vector2 a = End(d, -1), b = End(d, 1); return String.Format("leaf (%.1f,%.1f)-(%.1f,%.1f) angle %.2f", a.x, a.y, b.x, b.y, d.angle); }

	void Doors(Actor mo)
	{
		if (tic < 3 || tic % 3) return;
		int i = tic / 3 - 1;
		if (i == 0) { FrameLeaf(); return; }
		i--;
		if (i < 54) { LeverStep(mo, i / 18, (i / 6) % 3, i % 6); return; }
		i -= 54;
		if (i < 9) { DeadLever(mo, i / 3, i % 3); return; }
		i -= 9;
		if (i < 3) { DeskPanel(mo, i); return; }
		if (i == 3) Done();
	}

	// the clocked door as found, in the test frame (102), and its shadow THEN (122): both leaves alike (until 2026-12-23
	// it hung between the machine's wings, and this checked that the leaf kept off them)
	void FrameLeaf()
	{
		Check("clockedInTheTestFrame", clocked.frame == F(102) && shadow.frame == F(122), LeafAt(clocked));
		Check("bothLeavesAlike", (shadow.pos - clocked.pos - (0, OFF, 0)).Length() < 0.001 && abs(Actor.DeltaAngle(shadow.angle, clocked.angle)) < 0.001,
			LeafAt(clocked) .. "; " .. LeafAt(shadow));
	}

	// lever L; which: 0 RED hung THEN, 1 the clocked door hung THEN, 2 the clocked door hung NOW (its shadow THEN).
	// Steps: 0 hang it; 1 fromLever, 40 out from the lever's middle, facing it; 2 fromLeverEnd, 40 out from the
	// lever's end by the frame, turned to its middle; 3 fromFrame, 40 out from the frame's middle, turned to the
	// lever's middle; 4 atLeaf, from there aimed at the leaf's middle; 5 atFrame, aimed at the empty frame's middle.
	// Where the aim to the lever passes through the leaf as it stands (the leaf swings out over the lever's side of
	// the frame), the door is in front of the lever and the press is the door's; else it is the lever's and the
	// door stays.
	bool LeafBetween(AjarDoor d, Vector2 p, Vector2 q) { return AjarLeafRoom.Crosses(p, q, End(d, -1), End(d, 1)); }
	void LeverStep(Actor mo, int L, int which, int step)
	{
		AjarFrame ft = F(LEVER_FRAME[L]), fn = F(LEVER_FRAME[L] - 20);
		AjarDoor hand = which == 0 ? red : clocked;              // the door taken down and hung
		AjarDoor seen = which == 2 ? shadow : hand;              // the door in the frame THEN
		Vector2 lever = (LEVER_X[L], LEVER_Y[L]), o = (LEVER_OX[L], LEVER_OY[L]);
		string what = String.Format("%s_%s", LEVER_NAME[L], which == 0 ? "red" : which == 1 ? "clockedThen" : "clockedNow");
		let c = Cause(LEVER_CAUSE[L]);
		if (step == 0 || ft.door != seen) HangIn(hand, which == 2 ? fn : ft);
		if (step == 0)
		{
			Info(String.Format("%s: %s hung, %s", what, hand.Label(), LeafAt(seen)));
			return;
		}
		if (step <= 3)
		{
			// the lever's end by the frame: the one nearer the frame's mouth
			Vector2 along = (o.y, -o.x), e1 = lever + along * 32, e2 = lever - along * 32;
			Vector2 near = (e1 - MouthMid(ft)).Length() < (e2 - MouthMid(ft)).Length() ? e1 : e2;
			// from the frame: 24 out from its mouth's middle, aimed at the lever 8 in from its end by the frame (its
			// middle is 89 from 40 out, past the use range of 64, door or no door)
			Vector2 p = step == 1 ? lever + o * 40 : step == 2 ? near + o * 40 : MouthMid(ft) + MouthN(ft) * 24;
			Vector2 at = step == 3 ? near + (lever - near).Unit() * 8 : lever;
			Aim(mo, p, at);
			bool behind = LeafBetween(seen, p, at);
			leverWas = c.setting;
			PressUse(mo);
			bool moved = c.setting == (leverWas + 1) % c.Settings(), stays = ft.door == seen && !h.carried;
			Check(String.Format("%s_%s", step == 1 ? "fromLever" : step == 2 ? "fromLeverEnd" : "fromFrame", what),
				!behind && moved && stays,
				String.Format("%s: the leaf %s; setting %d to %d; frame THEN %s; hands %s; %s", Where(mo),
				behind ? "BETWEEN" : "not between", leverWas, c.setting,
				ft.door ? ft.door.Label() .. (ft.door.IsShadow() ? "(shadow)" : "") : "empty", h.carried ? h.carried.Label() : "-", h.said));
			return;
		}
		if (step == 4)
		{
			Aim(mo, FrontOf(ft), seen.pos.xy);
			PressUse(mo);
			Check("atLeaf_" .. what, h.carried == hand && !ft.door && !fn.door, String.Format("%s: %s", Where(mo), h.said));
			return;
		}
		if (h.carried != hand) { if (ft.door) h.Unhang(ft); h.carried = hand; }
		Aim(mo, FrontOf(ft), MouthMid(ft));
		PressUse(mo);
		Check("atFrame_" .. what, ft.door == hand && !h.carried, String.Format("%s: %s", Where(mo), h.said));
	}

	// NOW: RED hung in the lever's frame NOW, beside the dead lever (the same picture, no special)
	void DeadLever(Actor mo, int L, int step)
	{
		AjarFrame fn = F(LEVER_FRAME[L] - 20);
		Vector2 lever = (LEVER_X[L], LEVER_Y[L] - OFF), o = (LEVER_OX[L], LEVER_OY[L]);
		if (step == 0) { HangIn(red, fn); return; }
		if (step == 1) Aim(mo, FrontOf(fn), lever);
		else Aim(mo, lever + o * 40, lever);
		h.said = "";
		PressUse(mo);
		Info(String.Format("dead lever NOW, %s, %s: %s", LEVER_NAME[L], step == 1 ? "from the frame" : "from the lever",
			fn.door == red ? "RED stays hung" : h.carried == red ? "RED taken down" : "?"));
		if (h.carried == red) { h.carried = null; h.Hang(red, fn); }
	}

	// the desk's panel (y 176, facing the machine), the clocked door back in the test frame
	void DeskPanel(Actor mo, int step)
	{
		if (step == 0) { HangIn(clocked, F(102)); return; }
		bool then = step == 1;
		Aim(mo, (512, (then ? OFF : 0) + 224), (512, (then ? OFF : 0) + 176));
		h.said = "";
		PressUse(mo);
		Check(then ? "deskPanelThen" : "deskPanelNow", (then ? h.said.IndexOf("Locked off for the night") >= 0 : h.said.IndexOf("smashed") >= 0)
			&& F(102).door == clocked && F(122).door == shadow && !h.carried, String.Format("%s: %s", Where(mo), h.said));
	}
}
