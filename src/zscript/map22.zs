// MAP22 "Day Return" (tools/map_dayreturn.py; PLAN.md, "MAP22 "Day Return"" and "MAP22 bigger"): the level's own
// script, and its checks (DayReturnTest, below). THEN is NOW + (0, 12288). Frames NOW / THEN, every one of a bus
// twinned and taking any door: 101/121 door 2 of the 10 (RED hangs in 121 at the start), 102/122 door 7, 104/124
// door 4; 106/126 door 3 of the 20, at the other stop; 123 door 6 THEN (brass, any colour door, no twin); 190 HOME
// in the night room THEN (BLUE's alone), 105/125 the night room's south wall (the clocked door's alone; 125 east
// of the gate THEN). The gate THEN: a bolted door (sector tag 2202, its bolt side line 311) across the night room,
// opened by crossing the line north of frame 125. Far sides NOW / THEN: RED 201/221 the theatre's foyer, BLUE
// 202/222 the night room, GREEN 203/223 door 3 (there is no GREEN), YELLOW 204/224 the depot. Fixed doorways:
// 1 the hotel and 2 the station (THEN), 10 the hotel and 11 the station NOW (doors 1 and 5 of the old bus); door 8 of the 10 to door 1 of the 20, 3 NOW and 4 THEN; the pit under the
// stage door to door 2 of the 20, 5 and 6; door 4 of the 20 to the observatory's library, 7 and 8. Locked doors:
// the museum's on the square (key 1; mouth line 301 NOW, 321 THEN), the dome's (key 2; 302, 322), the shelter's
// brass door THEN (keys 3 and 4; 310). Key 3 lies on the dome's floor NOW.

// The clocked door hangs at the start in the fitters' trial frame 107/127 (twins, the clocked door's alone), in the
// depot's trial bay: the fitters found it on their stand and hung it to try it (task map22-start-now; PLAN.md, "MAP22: the
// door found hanging in the fitters' trial bay, the start as it was"). THEN the bay stands open onto the yard until the
// turn, when its door comes down for good (BayDoor, below); NOW it is a shut-in pocket behind the hung door.
//
// The turn: the first time the clocked door hangs in a twinned frame other than the trial frame. While it hangs in
// that one, the joining of the times (AjarThenHandler.joinedAt, then.zs) is not counted (Quiet, below). Once:
// the line on the screen; the music THEN from the quiet piece to the fight's; the square's company NOW (tid
// SQUARE_TID) woken and set on the player. What it brings THEN comes by ambush (cause 64, ajar.zs), each when the
// player is next there; two of those carry keys 2 and 4 (AjarKeyBearer). Taking the clocked door down undoes nothing.
class AjarDayReturn : EventHandler
{
	const SQUARE_TID = 2201;
	const PEACE = "AJM_EMY4";             // the mapinfo's `music` too: the level starts THEN, and that one plays before the first tic
	const FIGHT = "AJM_EMY5";
	const NOW_PIECE = "AJM_ENF2";         // NOW: Paradox Engine, Shuffle (theme 27)
	const TRIAL = 107;                    // the fitters' trial frame NOW (THEN + AjarThen.THEN_ID)
	bool turned;
	int turnedAt;
	int woken;                 // the square's company woken at the turn (the tests)

	static AjarDayReturn Get() { return AjarDayReturn(EventHandler.Find("AjarDayReturn")); }
	static bool Here() { return level.mapname ~== "MAP22"; }

	override void WorldLoaded(WorldEvent e)
	{
		if (!Here() || e.IsSaveGame) return;
		let th = AjarThenHandler.Get();
		if (th) { th.thenPiece = PEACE; th.nowPiece = NOW_PIECE; }
		for (int k = 0; k < 2; k++) Actor.Spawn(k ? "AjarFireStair" : "AjarFireStairNow", (128, 960 + k * 12288, 48));
		ShutFars();
	}

	// The far sides of the colours whose door is not in the level (GREEN's, door 3 of the bus). Every portal line is built
	// with a dummy target, a far side's its copy at the other time, and AjarHandler empties those of the frames and of the
	// doors it finds: left as built, such a far side shows a shut door and lets whoever pushes at it through to the other
	// time (PLAN.md, "MAP22: the bus's door 3 let him through to the other time"). Emptied here, at both times: a wall.
	static void ShutFars()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		for (int colour = 1; colour <= 6; colour++)
		{
			bool here = false;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == colour || d.oldColour == colour) here = true;
			if (here) continue;
			for (int id = 200 + colour; id <= 200 + colour + AjarThen.THEN_ID; id += AjarThen.THEN_ID)
				if (h.FindLine(id)) h.Link(id, 0, String.Format("AJDR%d", colour));
		}
	}

	// The peace's long causes (PLAN.md, "MAP22: the second version of the peace: the depot's gate and the first-aid
	// posts"; tools/map_dayreturn.py, DGATE and POSTS): the depot's bus gate (cause GATE) and the three first-aid posts
	// (POST, POST + 1, POST + 2: the stop, the depot, the other stop; their things are left.zs's AjarKept); and the
	// kiosk's shutter (KIOSK; PLAN.md, "MAP22: the kiosk's shutter, a long cause that opens a secret"). Each is said
	// on the screen at every change of its setting.
	const GATE = 2210;
	const POST = 2211;
	const KIOSK = 2214;
	const STAIR = 2215;        // the depot's fire stair up to PINK's room (tools/pinkroom22.py): 0 up, 1 down
	const ROUND = 2216;        // the bolt of the way round the dome's door (AjarRoundBolt, below): 0 shot, 1 drawn THEN
	const CAUSES = 7;
	int seen[CAUSES];               // each cause's changes when it was last said (AjarThenCause.timesSet)
	void SayCauses()
	{
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		for (int i = 0; i < CAUSES; i++)
		{
			let c = th.FindCause(GATE + i);
			if (!c || c.timesSet == seen[i]) continue;
			seen[i] = c.timesSet;
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (h) h.Say(LineFor(GATE + i, c.setting));
		}
	}
	static string LineFor(int tid, int s)
	{
		if (tid == GATE)
			return s == 1 ? "The gate was left up.\nForty years on, it still stands open." : "The gate was let down.\nForty years on, it is still shut.";
		if (tid == KIOSK)
			return s == 1 ? "The kiosk's shutter was left up.\nForty years on, it is still up." : "The kiosk was shut up.\nForty years on, it is still shut.";
		if (tid == STAIR)
			return s == 1 ? "The fire stair was left down.\nForty years on, it is still down." : "The fire stair was drawn up.\nForty years on, it still hangs there.";
		if (tid == ROUND) return "The bolt is drawn.\nForty years on, it is still drawn.";
		if (!AjarKept.LeftIn(tid)) return "The post is empty.";
		return s == 1 ? "The first aid was put away.\nForty years on, it is still there." : "The first aid was left out.\nForty years on, nothing is left of it.";
	}

	// The fire stair waits, at both times, while a body is in its way at either: under a tread that comes down on it, or
	// on one that would lift it against the canopy (tools/pinkstair22.py: the treads' places; 208 the canopy's underside)
	void HoldStair()
	{
		let th = AjarThenHandler.Get();
		let c = th ? th.FindCause(STAIR) : null;
		if (!c) return;
		c.held = false;
		if (c.arrived) return;
		static const int DOWN[] = { 72, 96, 120 };
		static const int UP[] = { 160, 154, 148 };
		for (int t = 0; t < 2; t++)
		{
			let it = BlockThingsIterator.CreateFromPos(128, 960 + t * 12288, 0, 400, 80, false);
			while (it.Next())
			{
				Actor a = it.thing;
				if (!(a.player || a.bSolid) || a.bNoClip || a.health <= 0) continue;
				if (abs(a.pos.y - 960 - t * 12288) >= 28 + a.radius) continue;
				for (int i = 0; i < 3; i++)
				{
					if (abs(a.pos.x - 96 - 32 * i) >= 16 + a.radius) continue;
					double top = AjarFireStair.TreadTop(i, t);
					if (c.setting == 1 ? a.pos.z < top - 8 && a.pos.z + a.height > max(DOWN[i], top - 4) - 8
						: a.pos.z > top - 2 && a.pos.x + a.radius > 176 && a.pos.z + a.height + 2 > 208 && top < UP[i]) c.held = true;
				}
			}
		}
	}

	// The fire stair heard: its control sectors lie off the map, so then.zs's rule (which sounds a cause from its
	// sectors) is kept silent (ownSound) and it sounds from the stair, at each time: a floor's start, its run, its stop
	Actor stairEmit[2];       // NOW, THEN
	int stairSeen;
	bool stairRuns;
	void StairSound()
	{
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		let c = th.FindCause(STAIR);
		if (!c) return;
		c.ownSound = true;
		bool starts = c.timesSet != stairSeen, stops = !starts && stairRuns && c.arrived;
		if (!starts && !stops) return;
		stairSeen = c.timesSet;
		stairRuns = starts;
		for (int k = 0; k < 2; k++)
		{
			if (!stairEmit[k]) stairEmit[k] = Actor.Spawn("AjarThenSound", (128, 960 + k * 12288, 144));
			if (!stairEmit[k]) continue;
			if (starts)
			{
				stairEmit[k].A_StartSound("plats/pt1_strt", CHAN_BODY);
				stairEmit[k].A_StartSound("plats/pt1_mid", CHAN_5, CHANF_LOOPING);
			}
			else
			{
				stairEmit[k].A_StopSound(CHAN_5);
				stairEmit[k].A_StartSound("plats/pt1_stop", CHAN_AUTO);
			}
			th.Count(c, starts ? AjarThenHandler.CS_START : AjarThenHandler.CS_STOP, k ? AjarThen.T_THEN : AjarThen.T_NOW);
		}
	}

	// The clocked door hangs in the trial frame: the times are joined, but in a shut-in bay NOW where nothing is
	bool InTrial()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return false;
		AjarFrame a = h.FindFrame(TRIAL), b = h.FindFrame(TRIAL + AjarThen.THEN_ID);
		return (a && a.door) || (b && b.door);
	}

	// That joining is no turn: joinedAt is put back each tic it hangs there, before anything asks for it (the ambushes
	// of cause 64 ask in the next tic's AjarHandler; the map's handlers run after AjarThenHandler, in mapinfo's order)
	void Quiet(AjarThenHandler th) { if (!turned && th.joinedAt >= 0 && InTrial()) th.joinedAt = -1; }

	// The found door's line (the game's own: found.zs, hinge.zs), the first time the clocked door is taken down
	bool foundSaid;
	void FoundLine()
	{
		if (foundSaid) return;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h || !h.carried || !h.carried.IsClocked()) return;
		foundSaid = true;
		h.Say("This door was found hanging.\nNobody has hung it yet.");
	}

	// The fitters' bay door THEN (map_dayreturn.py, BAY_DOOR_TAG): up at the start; from the turn on it comes down, with
	// a door's sound, and stays down, so that the clocked door cannot be left in there with the player shut out of the
	// depot (tools/puzzle22.py). At the turn the clocked door hangs on a bus, so the player is not in the bay; were he in
	// it (or under the door) all the same, it waits, up, until he is out. A body under it holds it where it is
	const BAY_DOOR = 2298;
	const BAY_SPEED = 3;
	int bayState;               // 0 up, 1 coming down, 2 down
	int bayHeld;               // the tics it waited for him (the tests)
	static bool InBayThen(Actor mo)
	{
		double y = mo.pos.y - 12288, r = mo.radius;
		return mo.pos.x > -256 - r && mo.pos.x < -120 + r && y > 992 - r && y < 1104;
	}
	void BayDoor()
	{
		if (bayState == 2) return;
		let it = level.CreateSectorTagIterator(BAY_DOOR);
		int i = it.Next();
		if (i < 0) { bayState = 2; return; }
		Sector s = level.sectors[i];
		if (bayState == 0)
		{
			let mo = players[consoleplayer].mo;
			if (mo && InBayThen(mo)) { bayHeld++; return; }
			bayState = 1;
			s.StartSoundSequence(2 /* the ceiling's channel */, 'DoorCloseNormal', 0);
		}
		double now = s.CenterCeiling(), to = s.CenterFloor();
		if (now > to) s.MoveCeiling(min(BAY_SPEED, now - to), s.ceilingplane.PointToDist(s.centerspot, to), -1, -1, false);
		if (s.CenterCeiling() <= to + 0.01) { bayState = 2; s.StopSoundSequence(2); }
	}

	override void WorldTick()
	{
		if (!Here()) return;
		SayCauses();
		HoldStair();
		StairSound();
		FoundLine();
		if (turned) { BayDoor(); return; }
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		Quiet(th);
		if (th.joinedAt < 0) return;
		turned = true;
		turnedAt = level.maptime;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say("The line runs to the same stop, forty years on.\nSomething is coming the other way.");
		th.SetThenMusic(FIGHT);
		let mo = players[consoleplayer].mo;
		let it = level.CreateActorIterator(SQUARE_TID);
		Actor a;
		while (a = it.Next())
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			woken++;
			a.bAmbush = false;
			if (!mo) continue;
			a.target = mo;
			if (a.SeeState) a.SetState(a.SeeState);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the turn at t=%d: %d of the square's company woken", level.maptime, woken);
	}
}

// The bolt on the way round the dome's door (tools/domeway.py; PLAN.md, "MAP22: key 2 is needed: the way round the
// dome's door is bolted on the dome's side"): the steel door in the library's west wall, at both times, opened from the
// passage behind it alone, so that the dome is come into by its own door, with key 2, and left by its stair. One thing
// for both leaves, THEN, a long cause (tid 2216) that is drawn and never shot again, as Map28Bolt: every USE at either
// face of either leaf comes here (Thing_Activate). From the library a shut door says that it is bolted; from the passage
// the bolt is drawn (its picture changes, a click) and DRAW tics on the leaf goes up for good, to hang at the opening's
// head with its foot in sight. Drawn THEN (the cause's setting 1) it is drawn NOW, and that leaf goes up too; drawn NOW
// it changes nothing THEN. Both leaves are moved here and are no sectors of the cause (no args[1]): then.zs puts a
// cause's sectors where its setting wants them every tic, and would let the leaf drawn NOW alone down again.
// MAP10 has the same door in the same place and one time only (no AjarThenHandler): the thing stands in that leaf, time 0,
// and there is no other.
class AjarRoundBolt : AjarThenCause
{
	const BOLTED = "Bolted on the other side.";
	const DRAWN = "The bolt is drawn.";
	const DRAW = 12;           // tics from the bolt to the leaf
	const SPEED = 2;
	const THEN_DY = 12288;
	const TOP = 96;            // the leaf's foot once it is up (tools/domeway.py, TOP)
	int wait[2];               // NOW, THEN: its bolt just drawn by hand, the tics left until the leaf goes
	bool goesUp[2];
	int byHand[2], refused;    // (the tests)

	override int Settings() { return 2; }
	// the level's times, null in a level that has one only
	static AjarThen TwoTimes() { let th = AjarThenHandler.Get(); return th ? th.when : null; }
	Sector Leaf(int t) { return level.PointInSector((pos.x, pos.y - (t || !TwoTimes() ? 0 : THEN_DY))); }
	bool Shut(int t) { Sector s = Leaf(t); return s.CenterCeiling() < s.CenterFloor() + 1; }
	// the leaf's face towards the passage shows its bolt drawn (the line's user_drawn)
	void Show(int t)
	{
		Sector s = Leaf(t);
		for (int i = 0; i < s.lines.Size(); i++)
		{
			string tex = s.lines[i].GetUDMFString('user_drawn');
			if (tex == "") continue;
			for (int k = 0; k < 2; k++)
				if (s.lines[i].sidedef[k] && s.lines[i].sidedef[k].sector != s)
					s.lines[i].sidedef[k].SetTexture(Side.top, TexMan.CheckForTexture(tex, TexMan.Type_Any));
		}
	}
	void GoUp(int t)
	{
		if (goesUp[t] || !Shut(t)) return;
		goesUp[t] = true;
		Show(t);
		Leaf(t).StartSoundSequence(2 /* the ceiling's channel */, 'DoorOpenNormal', 0);
	}
	override void Activate(Actor activator)
	{
		if (!activator || !activator.player) return;
		let when = TwoTimes();
		int t = when && when.InThen(activator.pos.xy) ? 1 : 0;
		if (wait[t] || goesUp[t] || !Shut(t)) return;
		if (activator.pos.x > pos.x)
		{
			refused++;
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (h) h.Say(BOLTED);
			activator.A_StartSound("*usefail", CHAN_AUTO);
			return;
		}
		byHand[t]++;
		wait[t] = DRAW;
		Show(t);
		activator.A_StartSound("switches/normbutn", CHAN_AUTO);
	}
	override void Tick()
	{
		Super.Tick();
		for (int t = 0; t < 2; t++)
		{
			if (wait[t] && --wait[t] == 0)
			{
				let th = AjarThenHandler.Get();
				let h = AjarHandler(EventHandler.Find("AjarHandler"));
				GoUp(t);
				if (t && th) { th.SetCause(self, 1, players[consoleplayer].mo); GoUp(0); }     // (said by AjarDayReturn.SayCauses)
				else if (h) h.Say(DRAWN);
			}
			if (!goesUp[t]) continue;
			Sector s = Leaf(t);
			double now = s.CenterCeiling(), to = s.CenterFloor() + TOP;
			if (now < to) s.MoveCeiling(min(SPEED, to - now), s.ceilingplane.PointToDist(s.centerspot, to), -1, 1, false);
			if (s.CenterCeiling() >= to - 0.01) goesUp[t] = false;
		}
	}
}

// A room key carried by a monster (an ambusher of the turn with args[4]: AjarHandler.AmbushTick): it shows over
// the bearer's head, the game's own key, and when the bearer dies (or is gone by any way) the key is the player's
// at once, wherever the body falls: no key can drop out of reach. (Key 1 lies in room 106 since 2026-12-22: PLAN.md, "MAP22:
// key 1 in room 106, the lobby's frame a secret under a hatch".)
class AjarKeyBearer : Actor
{
	Actor bearer;
	int key;
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +FORCEXYBILLBOARD }
	States
	{
	Spawn:
		AJK1 A -1 Bright;
		Stop;
	Key2:
		AJK2 A -1 Bright;
		Stop;
	Key3:
		AJK3 A -1 Bright;
		Stop;
	Key4:
		AJK4 A -1 Bright;
		Stop;
	}

	static AjarKeyBearer Bear(Actor m, int key)
	{
		let k = AjarKeyBearer(Actor.Spawn("AjarKeyBearer", m.pos + (0, 0, m.height + 10)));
		if (!k) return null;
		k.bearer = m;
		k.key = key;
		if (key == 2) k.SetStateLabel("Key2");
		else if (key == 3) k.SetStateLabel("Key3");
		else if (key == 4) k.SetStateLabel("Key4");
		return k;
	}

	override void Tick()
	{
		Super.Tick();
		if (bearer && bearer.health > 0)
		{
			SetOrigin(bearer.pos + (0, 0, bearer.height + 10), true);
			return;
		}
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = players[consoleplayer].mo;
		if (mo)
		{
			mo.GiveInventory(String.Format("AjarKey%d", key), 1);
			mo.A_StartSound("misc/k_pkup", CHAN_ITEM);
		}
		if (h) h.Say(String.Format("It carried key %d.", key));
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info key %d given at t=%d", key, level.maptime);
		Destroy();
	}
}

// The reception desk of the hotel THEN (tools/side22.py, slip: the desk's edge used by hand from the lobby's floor): what
// hook 1 of the key rack shows (gfx_hatch22.py, AJ2Y1N).
class AjarHookSlip : Actor
{
	int said;                      // (the tests)
	Default { +NOINTERACTION +NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOTONAUTOMAP }
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
	override void Activate(Actor activator)
	{
		// (from the gallery over it a USE reaches the desk's edge too: 2D)
		if (!activator || !activator.player || activator.pos.z > 40) return;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say("Hook 1 is empty.\nThe slip on it says 106.");
		said++;
	}
}

// The fitters' trial bay's furniture, models (tools/gfx_bay22.py, src/modeldef.txt; tools/map_dayreturn.py, trial_bay):
// nothing to touch; solid by the unseen AjarEve27Solid's under it.
//   args[0]  THEN: 0 the bench, 1 the trestle; NOW: 2, 3 the same two, forty years on; THEN in PINK's room over the
//            depot (tools/gfx_crew22.py): 4 its stair's handrail and lamp, 5 a lamp, 6 the rack, 7 the lockers;
//            8, 9 a sawhorse under a door rest's rail, MAP28's and MAP22's (tools/gfx_rest28.py; tools/dress28.py, rest)
class AjarBayPart : Actor
{
	Default
	{
		Radius 8;
		Height 8;
		RenderRadius 200;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT
	}
	States
	{
	Spawn:
		AJ8B ABCDEFGHIJ 0;
	Stand:
		AJ8B # -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetStateLabel("Stand");
		frame = clamp(args[0], 0, 9);
	}
}

// The fire stair's strings, handrail and counterweight (tools/gfx_firestair22.py, src/modeldef.txt), a pose for every
// place of its treads (3D floors, tools/pinkroom22.py): A down ... Q up. Nothing to touch.
class AjarFireStair : Actor
{
	Default
	{
		Radius 8;
		Height 8;
		RenderRadius 200;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT
	}
	States
	{
	Spawn:
		AJ8F ABCDEFGHIJKLMNOPQ 0;
	Stand:
		AJ8F # -1;
		Stop;
	}
	// The top of tread i (0..2, from the outer end) at time t (0 NOW, 1 THEN)
	static double TreadTop(int i, int t)
	{
		Vector2 at = (96 + 32 * i, 960 + t * 12288);
		double z; Sector sec; F3DFloor ff;
		[z, sec, ff] = level.PointInSector(at).NextLowestFloorAt(at.x, at.y, 204);
		return z;
	}
	virtual void Follow() { frame = clamp(int((TreadTop(0, pos.y > 6000) - 72) / 88 * 16 + 0.5), 0, 16); }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetStateLabel("Stand");
		Follow();
	}
	override void Tick() { Super.Tick(); Follow(); }
}
class AjarFireStairNow : AjarFireStair {}

// The same in a level where nobody lets it down (a thing of the map: tools/pinkyard22.py, iron(held=True)): held up for good
class AjarFireStairHeld : AjarFireStair
{
	override void Follow() { frame = 16; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetOrigin((pos.xy, CurSector.floorplane.ZatPoint(pos.xy)), false);     // (the ground under the treads)
	}
}
class AjarFireStairHeldNow : AjarFireStairHeld {}

// The checks: MAP=MAP22 MODE=n tools/smoke.sh.
//   1 the solver's way through (tools/puzzle22.py), to the way out (in the fitters' trial bay a look through the hung
//     door at the bay NOW, the door taken down and hung there again: no turn): through every door and doorway on foot and by
//     USE (hanging, taking, swapping, the brass door's lock), the walks inside a place posed (the excerpts are
//     walkable by construction: ajarmap.excerpt); the bearers killed by the script; checks on the way
//   2 the turn by itself (posed): the clocked door hung in 124 (an ordinary frame), the line, the music, the square's company woken, the
//     stop's two waves; taken down and hung again in 122: no second turn
//   3 views (tools/smoke_MAP22_3.cfg shoots every 70 tics; two a view)
//   8 the depot's bus gate: shut at both times at the start; runs from the lane up its ramp, THEN and NOW, by real
//     movement, kept out while it is down and let in while it is up; the wicket lets nobody in either way; the lever
//     THEN raises it at both times, NOW it is dead; the leaf held over the player standing under it; down again
//   9 the first-aid posts: at the start their things THEN and not NOW; put away (real USE on the handle), NOW and
//     not THEN; taken NOW by real movement, gone THEN once the post is opened again; taken THEN, gone NOW once it is
//     put away; nothing taken through the shutter THEN; the post emptied; the lines said
//   10 views of both, and of the kiosk's shutter (tools/smoke_MAP22_10.cfg shoots every 70 tics from tic 300; two a
//      view)
//   11 the kiosk's shutter: down at both times at the start; NOW a shot at the bell from before the window meets the
//      shutter; the handle THEN (real USE) raises it at both times, NOW it is dead; NOW a shot rings the bell, the
//      door opens, the player walks in (the secret, the soulsphere); the handle THEN lets it down at both times
//   8, 9, 11 also (2026-12-11, then.zs: long causes heard, levers that move): no cause sound at the start; each USE on
//      a handle THEN a click, the leaf's or shutter's open, or close and thud, at each time it moves, once; NOW's dead
//      handle silent; the handle's picture thrown (NAME + U) while its cause is not in setting 0
//   13 the gate's lever and the depot's post, each down and thrown (tools/smoke_MAP22_13.cfg; two shots a view)
//   15 the houses round the square THEN and the bus a block: views (tools/smoke_MAP22_15.cfg); the museum's cellar's
//      stock THEN on its crates' tops, each taken from the floor by real movement
//   16 the square NOW, the reference's area forty years on (task square-now; tools/square22.py): views NOW
//      (tools/smoke_MAP22_16.cfg); with the old bus a block, through door 8's doorway (3) both ways, from the lane to
//      the other stop and back: an imp walks through, a hitscan shot and an imp's fireball pass through and hit a
//      zombieman waiting on the far side
//   23 views of the start and of the fitters' trial bay at both times (tools/smoke_MAP22_23.cfg)
//   24 the lodgers of 101 and 102 NOW (every other monster and every ambush removed; the player posed, the doors hung
//      and taken down by USE): 101's gone from the first tic under old RED, back asleep and out once RED is taken down
//      THEN, gone at once when RED hangs there again; 102's untouched by it, out of its own frame, sent home from THEN;
//      what the clocked door in 122 does to it; both shot: the level's total unchanged, two kills more
//   25 the hotel NOW behind door 1 (Hotel25, below; TIMEOUT=600): its company, no door, key or frame; through the doorway
//      both ways; its rooms open and nailed; the side frames' traces; the gallery's bones by the law; views at the end
//   28 the station NOW behind door 5 (Station28, below; TIMEOUT=1200): lamp 5 lit; its company of nine where MAP10 has
//      them, not woken by the turn, each group met and shot; no door, key or frame, no YELLOW, no Stray door's place; walked
//      on foot, in by door 5 and out; the ambush THEN come and killed: its bones NOW where each fell; views on the way
//   29 the way round the dome's door (Round29, below; TIMEOUT=600): without key 2 the walk from the library to key 3 ends
//      at the bolted door, NOW and THEN, and USE there says so; with key 2 by the dome's door, the bolt drawn from the
//      passage NOW, out to the library and in again; THEN's still shut; then the same THEN, RED carried all the way
//   30 the same door, THEN first: drawn THEN it is open NOW; views of it, shut and open, from the library and from the
//      passage, at both times (a picture each)
//   58 the fought walk (foughtwalk.zs): the walk of mode 1 on foot with the monsters in and no god mode, the hand fighting
//      what it sees; the walk's own checks run with it, but for the posed ones (tools/fought.sh MAP22 58)
class DayReturnTest : EventHandler
{
	const OFF = 12288;
	const TY = -4480;
	const HX = -6400;
	const SX = 3200;
	const WALKKEY = 0x1900;
	int tic, checks, fails;
	int step, cur, stepTic;
	bool entered;
	AjarHandler h;
	AjarThenHandler th;
	AjarDoor clocked, shadow, red, blue, yellow;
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
	void KillThen(double x, double y)
	{
		Vector2 p = (x, y + OFF);
		bigOne = Actor.Spawn("HellKnight", (p, level.PointInSector(p).floorplane.ZatPoint(p)));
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
	string oldAtFirstTic;      // the old doors NOW at the test's first tic (the old door rule: PLAN.md, "The two laws")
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
	const GATE_X = 504;        // the middle of the gate's wall (map_dayreturn.py, GATE_X + 8), on the runner at y -432
	const GATE_TAG = 2202;
	bool GateOpen() { return CZ(GATE_X, OFF - 432) > FZ(GATE_X, OFF - 432) + 56; }
	bool GateShut() { return CZ(GATE_X, OFF - 432) <= FZ(GATE_X, OFF - 432) + 1; }
	bool InNightRoom(Actor mo) { double y = mo.pos.y - (InThen(mo) ? OFF : 0); return mo.pos.x > 304 && mo.pos.x < 624 && y > -560 && y < -304 && abs(mo.pos.z - 64) < 1; }

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP22"; }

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

	bool InThen(Actor mo) { return th.when.InThen(mo.pos.xy); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, InThen(mo) ? "THEN" : "NOW"); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double FZ(double x, double y) { Sector s = SectorAt(x, y); return s.floorplane.ZatPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	bool Said(string part) { return h.said.IndexOf(part) >= 0; }
	AjarDayReturn DR() { return AjarDayReturn.Get(); }
	int Left(int cause, int near = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == cause && (near < 0 || (a.args[3] != 0) == (near != 0))) n++;
		return n;
	}
	AjarKeyBearer Bearer(int key)
	{
		let it = ThinkerIterator.Create("AjarKeyBearer");
		AjarKeyBearer b;
		while (b = AjarKeyBearer(it.Next())) if (b.key == key) return b;
		return null;
	}
	int MonstersThen()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && th.when.InThen(a.pos.xy)) n++;
		return n;
	}
	int ItemsThen()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory a;
		while (a = Inventory(it.Next())) if (!a.owner && th.when.InThen(a.pos.xy)) n++;
		return n;
	}

	// --- the player's controls, as map21.zs ------------------------------------------------------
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
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = pushing = false;
		Keys();
	}
	void Put(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Next(); }
	void Go(Actor mo, double x, double y)
	{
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
			Check(String.Format("walkTo_%d_%d", x, y), false, Where(mo));
			walking = false; Keys(); Next();
		}
	}
	void Push(Actor mo, double ang, int n)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; }
		if (Age() >= n) { pushing = false; Keys(); Next(); }
	}
	void Through(Actor mo, double ang)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; last = mo.pos.xy; jumped = false; afterJump = 0; }
		if (!jumped && fought) { if (BackInLine(mo, ang)) return; pushing = true; }
		// (MODE=58: back from a fight to the door's very mouth he may slide through it again: then once more)
		if (fought && jumped && (mo.pos.xy - last).Length() > 100) { jumped = false; afterJump = 0; pushAngle = ang; Info("slid back through the door: again, " .. Where(mo)); }
		else if (!jumped && (mo.pos.xy - last).Length() > 100) { jumped = true; pushAngle = mo.angle; }
		last = mo.pos.xy;
		if (jumped && ++afterJump >= 14) { pushing = false; Keys(); Next(); return; }
		if (Age() > 140) { Check("walkThrough", false, Where(mo)); pushing = false; Keys(); Next(); }
	}
	void Use(Actor mo, double ang) { if (BackInLine(mo, ang)) return; mo.angle = ang; mo.pitch = 0; PressUse(mo); Next(); }
	void Wait(int n) { First(); if (Age() >= n) Next(); }
	// Wait until key's bearer has come (at most n tics), then kill it, as the player would
	void KillBearer(Actor mo, int key, int n)
	{
		if (fought) { BearerFought(mo, key); return; }
		First();
		let b = Bearer(key);
		if (b && b.bearer)
		{
			Info(String.Format("key %d's bearer: a %s at (%.0f,%.0f,%.0f) after %d tics", key, b.bearer.GetClassName(), b.bearer.pos.x, b.bearer.pos.y, b.bearer.pos.z, Age()));
			b.bearer.DamageMobj(mo, mo, b.bearer.health + 1000, 'None');
			Next();
			return;
		}
		if (Age() > n) { Check(String.Format("bearerOfKey%dCame", key), false, Where(mo)); Next(); }
	}
	// --- MODE=58, the fought walk (foughtwalk.zs): the walk of mode 1 with the monsters in and no god mode; while the hand
	// holds the walk its clock (tic) stands. As in map21.zs
	bool fought;
	int again, ledFor, pressedAt;      // a leg's tries more at a door, its tics led round, when he pressed
	bool FoughtHolds(PlayerPawn mo)
	{
		let fw = AjarFoughtWalk.Get();
		fw.area = FoughtArea(mo);
		return tic && fw.Holds(mo, String.Format("step %d, %s", step, fw.area));
	}
	// the part of the level he is in, by time, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		double x = mo.pos.x, y = mo.pos.y;
		string w = InThen(mo) ? "THEN, " : "NOW, ";
		if (InThen(mo)) y -= OFF;
		if (InT106(mo.pos)) return w .. "room 106 on its side";
		if (x < HX + 2400) return w .. (x > HX - 48 ? "the hotel's lobby" : y > 160 ? "the hotel's halls" : "the hotel's room 106");
		if (x > SX - 224) return w .. "the station";
		if (y < -2400) return w .. (x < 640 && y > TY + 840 ? "the theatre's foyer and the rooms behind" : x < 1060 ? "the theatre's house and pit" : "the theatre's stage");
		if (y > BY - 320) return w .. "the other stop";
		if (x > 1300) return w .. (y > 1392 || mo.pos.z < -40 ? "the dome" : "the library");
		if (x < -512) return mo.pos.z < -60 ? w .. "the museum's cellar" : y < -112 && x > -1200 ? w .. "the museum's hall" : x < -700 ? w .. "the museum's gallery" : w .. "the square";
		if (x > 256 && y < -216) return w .. "the night room and its stair";
		return w .. (y > 544 ? "the depot" : "the square");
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
	// a door's check after a fight before it (x, y its middle): shut again meanwhile, he goes back to where he pressed (the
	// last leg's end), presses again and waits; true: the check may be made
	int opens;
	bool Opened(Actor mo, double x, double y)
	{
		if (!fought || DoorOpen(x, y) || opens >= 8 * 40) { opens = 0; return true; }
		if (opens % 40 == 0 && (mo.pos.xy - walkGoal).Length() > 12 && Age() < 700) { AjarFoughtWalk.Get().Step(PlayerPawn(mo), walkGoal, 10); return false; }
		mo.angle = VectorAngle(x - mo.pos.x, y - mo.pos.y);
		if (opens++ % 40 == 0) { PressUse(mo); Info(String.Format("step %d: the door is shut again: USE, %s", step, Where(mo))); }
		return false;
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
	// before a door that he goes through or uses: a fight has left him beside its line (the last leg's end, facing `ang`):
	// back onto it first, by the hand's own step, or he pushes at the wall beside it; true: on the way
	int lineTics;
	bool BackInLine(Actor mo, double ang)
	{
		if (!fought) return false;
		Vector2 d = mo.pos.xy - walkGoal;
		double off = abs(d.x * sin(ang) - d.y * cos(ang));
		if (off <= 8 || d.Length() > 256 || lineTics > 350) { lineTics = 0; return false; }
		if (!lineTics++) Info(String.Format("step %d: %.0f beside the door's line: back, %s", step, off, Where(mo)));
		pushing = walking = false;
		Keys();
		if (AjarFoughtWalk.Get().Step(PlayerPawn(mo), walkGoal, 5)) mo.vel = (0, 0, mo.vel.z);
		stepTic = tic;
		return true;
	}
	// n steps of mode 1 that only a pose can make: left out here, and said; true: they are
	bool LeftOut(int n, string what)
	{
		if (!fought || cur != step) return false;
		step += n;
		entered = false;
		Info(String.Format("left out, %d steps: %s", n, what));
		return true;
	}
	// posed in mode 1, walked here
	void Leg(Actor mo, double x, double y, double ang) { if (fought) Go(mo, x, y); else Put(mo, x, y, ang); }
	// a key's bearer is the hand's: the walk waits here, a minute at most, until he is dead (his key is the player's then)
	void BearerFought(Actor mo, int key)
	{
		First();
		if (h.Has(mo, key)) { Info(String.Format("key %d's bearer dead, %d tics of the walk here", key, Age())); Next(); return; }
		let b = Bearer(key);
		if (Age() % 175 == 0) Info(String.Format("key %d's bearer %s; %s", key, b && b.bearer ? String.Format("a %s at (%.0f,%.0f,%.0f), health %d", b.bearer.GetClassName(), b.bearer.pos.x, b.bearer.pos.y, b.bearer.pos.z, b.bearer.health) : "has not come", Where(mo)));
		if (Age() > 35 * 60) { Check(String.Format("bearerOfKey%dFought", key), false, Where(mo)); Next(); }
	}
	// --- room 106 on its side (tools/side22.py: MAP02's room moved by (HX, OFF); T106: U's floor its wall at y T106Y, he comes
	// out of it southward)
	const T106Y = 16256;
	Vector2 shelfAt;
	bool InT106(Vector3 p) { return p.x > -8000 && p.x < -7200 && p.y > T106Y - 180 && p.y < T106Y + 80; }
	// walked back into the standing frame until the way back's span is over
	int backsWas;
	void BackOut(Actor mo, double ang)
	{
		let sd = AjarSide.Get();
		if (First()) { pushAngle = ang; pushing = true; walking = false; backsWas = sd.frameBacks; }
		if (pushing && sd.frameBacks == backsWas + 1) { pushing = false; Keys(); }
		if (!pushing && sd.spanLeft == 0) { Next(); return; }
		if (Age() > 300) { Check("backOutOfTheFrame", false, Where(mo)); pushing = false; Keys(); Next(); }
	}
	// walked (pushAngle) into a lying frame until its move is made (AjarSide.frameIns), then at rest where it puts him (on
	// the ledge after A, on the gallery after B); `slide`: at rest on the floor, his speed what it is (B's move keeps his fall)
	int insWas;
	void IntoFrame(Actor mo, double ang, bool slide)
	{
		let sd = AjarSide.Get();
		if (First()) { pushAngle = ang; pushing = true; walking = false; insWas = sd.frameIns; }
		if (pushing && sd.frameIns == insWas + 1) { pushing = false; Keys(); }
		if (!pushing && mo.pos.z <= mo.floorz + 0.01 && mo.vel.z == 0 && (mo.vel.xy.Length() < 0.001 || slide && Age() > 70)) { Next(); return; }
		if (Age() > 300) { Check("intoTheFrame", false, String.Format("ins %d (were %d): ", sd.frameIns, insWas) .. Where(mo)); pushing = false; Keys(); Next(); }
	}
	// the way round the bus, THEN (dy = OFF) or NOW (0): from in front of its south face to behind it, by its east end
	// (the walks of MODE 1 that cross the square are walked, not posed)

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
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
				else if (d.args[1] == 2) blue = d;
				else if (d.args[1] == 4) yellow = d;
			}
			if (!fought) mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			oldAtFirstTic = OldDoors();
			Check("nobodyThenInPeace", MonstersThen() == 0, String.Format("%d alive then", MonstersThen()));
			Info(String.Format("pick-ups lying then at the start: %d", ItemsThen()));
			if (mode == 25) Hotel25Start();                   // (its company counted before it is removed)
			if (mode == 28) Station28Start();                 // (its company stays)
			if (mode != 2 && mode != 14 && !fought)           // (14: the turn's companies come to the gate)
			{
				let mi = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(mi.Next())) if ((a.bIsMonster && !(mode == 24 && a is "AjarLodger") && !(mode == 28 && nine28.Find(a) < nine28.Size())) || (mode == 24 && a is "AjarAmbush")) a.Destroy();
			}
		}
		cur = 0;
		if (mode == 1) Walk(mo);
		else if (mode == 2) TheTurn(mo);
		else if (mode == 3) Views(mo);
		else if (mode == 7) { Tour(mo); return; }
		else if (mode == 8) Gate(mo);
		else if (mode == 9) Posts(mo);
		else if (mode == 10) Views10(mo);
		else if (mode == 11) Kiosk(mo);
		else if (mode == 12) Views28(mo);
		else if (mode == 13) Handles13(mo);
		else if (mode == 14) Gate14(mo);
		else if (mode == 15) Houses15(mo);
		else if (mode == 16) Now16(mo);
		else if (mode == 23) Bay23(mo);
		else if (mode == 26) Stair26(mo);
		else if (mode == 24) Lodgers24(mo);
		else if (mode == 25) Hotel25(mo);
		else if (mode == 27) Door3(mo);
		else if (mode == 28) Station28(mo);
		else if (mode == 29) Round29(mo);
		else if (mode == 30) Round30(mo);
		else if (mode == 31) Crew31(mo);
		if (mode == 14 && watching) GateWatch();
		Drive(mo);
		if (tic % 70 == 0 && mode != 3 && mode != 12 && mode != 14 && mode != 15 && mode != 16 && mode != 23 && mode != 26 && mode != 30) Info(String.Format("t=%d step %d %s carried %s", tic, step, Where(mo), h.carried ? h.carried.Label() : "-"));
	}

	void Done() { Console.Printf("AJARTEST dayReturnDone=1 checks=%d failed=%d", checks, fails); Next(); }

	// round the bus's east end, from its south face's pavement to the lane behind it (or back): at time dy
	void ToBack(Actor mo, int dy)
	{
		if (S()) Go(mo, 470, -24 + dy);
		if (S()) Go(mo, 470, 220 + dy);
	}
	void ToFront(Actor mo, int dy)
	{
		if (S()) Go(mo, 470, 220 + dy);
		if (S()) Go(mo, 470, -24 + dy);
	}

	// === MODE=1: the way through ===================================================================
	// The solver's way (tools/puzzle22.py), in one of its orders, with a look at every new thing on it: the peace
	// first (the museum, the brass door and the dome locked; door 8 to the other stop and its door 4 to the library);
	// YELLOW in the 20's frame 126 for the depot; the fitters' trial bay; the clocked door into 124 (the turn); key 2; the dome then with key
	// 2, out by its stair carrying nothing; RED to the theatre now, BLUE, out by the pit to the other stop; BLUE in
	// 104 for the night room now, the gate as before; key 1, the brass door shut with keys 1 and 2; the museum now
	// with key 1; key 3 in the dome now, out by its stair carrying BLUE; key 4 from the museum's mancubus then; the
	// brass door with keys 3 and 4, the last fight; HOME
	bool DoorOpen(double x, double y) { return CZ(x, y) > FZ(x, y) + 56; }
	bool DoorShut(double x, double y) { return CZ(x, y) <= FZ(x, y) + 1; }
	const BY = 3168;            // the 20's south face (map_dayreturn.py)
	const MUSEUM_X = -520;      // the middle of the museum's door, its mouth on the square at x -512, y -400..-336
	const DOME_Y = 1392;        // the middle of the dome's door, x 1824..1888
	string Shut(double x, double y) { return String.Format("ceiling %.0f over %.0f", CZ(x, y), FZ(x, y)); }
	bool InLibrary(Actor mo, bool then) { double y = mo.pos.y - (then ? OFF : 0); return InThen(mo) == then && mo.pos.x > 1600 && mo.pos.x < 2112 && y > 1000 && y < 1384 && abs(mo.pos.z) < 1; }
	bool AtStop2(Actor mo, bool then) { double y = mo.pos.y - (then ? OFF : 0); return InThen(mo) == then && abs(mo.pos.x) < 640 && y > BY - 288 && y < BY + 432; }
	bool InHall(Actor mo, bool then) { double y = mo.pos.y - (then ? OFF : 0); return InThen(mo) == then && mo.pos.x > -1168 && mo.pos.x < -528 && y > -640 && y < -128; }

	// the fitters' trial bay (map_dayreturn.py, BAY), its door's reveal with it
	bool InBay(Actor mo, bool then) { double y = mo.pos.y - (then ? OFF : 0); return InThen(mo) == then && mo.pos.x > -256 && mo.pos.x < -120 && y > 992 && y < 1104; }
	double BayGap() { Sector s = SectorAt(-192, OFF + 996); return s.CenterCeiling() - s.CenterFloor(); }
	bool BayShut() { return BayGap() < 0.01; }
	string BayInfo() { return String.Format("the bay door %.0f over the ground, held %d", BayGap(), DR().bayHeld); }
	bool ClockedInTrial() { return F(107) && F(127) && F(107).door && F(127).door && F(107).door.IsClocked() && F(127).door.IsClocked(); }

	void Walk(Actor mo)
	{
		if (S()) { Wait(2); }
		if (S())
		{
			Check("startsThen", InThen(mo), Where(mo));
			Check("redHungIn121", red && F(121).door == red && red.args[0] == 221, red ? String.Format("RED leads to %d", red.args[0]) : "no RED");
			// the old door rule (2026-11-28): every door hung THEN at the start has its old self NOW in the twin
			// from the first tic; here RED alone (121): old RED NOW in 101, forty years, onto RED's far side NOW
			Check("oldRedNowIn101FromTheFirstTic", oldAtFirstTic == "RED in 101 (40 years, onto 201)" && OldSelf(101, red, 40, 201), "at the first tic: " .. oldAtFirstTic);
			Check("clockedHangsInTheTrialFrame", ClockedInTrial() && clocked && clocked.frame, clocked && clocked.frame ? String.Format("in %d", clocked.frame.args[0]) : "not hung");
			Check("yellowLeansOnPlatformThen", yellow && !yellow.frame && InThen(yellow) && yellow.pos.x > SX);
			Check("blueLeansInTheatreNow", blue && !blue.frame && !InThen(blue) && blue.pos.y < 0);
			Check("noKeys", !h.Has(mo, 1) && !h.Has(mo, 2) && !h.Has(mo, 3) && !h.Has(mo, 4));
			Check("peaceMusicThen", th.musicThen == 1 && th.ThenMusic() == "AJM_EMY4", th.ThenMusic());
			// the piece the engine starts by itself, before any tic, is the peace's: nothing of NOW's is heard at the start
			Check("peaceMusicFromTheMapinfo", level.Music ~== "AJM_EMY4" && th.nowMusic == "AJM_ENF2" && (musplaying.name == "" || musplaying.name ~== "AJM_EMY4"), String.Format("mapinfo %s, now %s, playing %s", level.Music, th.nowMusic, musplaying.name));
			Check("notTurnedThoughTheTimesAreJoined", th.Linked() && !DR().turned && th.joinedAt < 0 && Left(64) > 0, String.Format("linked %d, joinedAt %d, %d of the turn's to come", th.Linked(), th.joinedAt, Left(64)));
			Check("gatesCompanyWaits", Left(62) > 0, String.Format("%d", Left(62)));
			Check("frame104Ordinary", F(104) && F(124) && F(104).args[4] == 0 && F(124).args[4] == 0, F(104) ? String.Format("only %d / %d", F(104).args[4], F(124).args[4]) : "no 104");
			Check("frames106And126", F(106) && F(126) && !F(106).door && !F(126).door);
			Check("key3LiesInTheDomeNow", Key3Lying());
			Next();
		}
		// bones as steps: a HellKnight killed THEN in the lane before the depot's gate; NOW its bones are a step there,
		// and the gate's sill NOW (56 over the lane since the two laws, tools/stepscan.py) is out of reach from it
		if (LeftOut(8, "the bones as a step at the depot's gate NOW")) return;
		if (S()) { KillThen(464, 400); Next(); }
		if (S()) Wait(10);
		if (S()) { let s = StepAt((464, 400)); Check("bonesOfAKnightKilledThenAStepNow", IsKnightsStep(s), StepInfo(s)); Next(); }
		if (S()) Put(mo, 464, 320, 90);
		if (S()) Go(mo, 464, 400);
		if (S()) { Check("upOnTheBonesNow", !InThen(mo) && abs(mo.pos.z - 24) < 1, Where(mo)); Next(); }
		if (S()) Push(mo, 90, 40);
		if (S()) { Check("noWayIntoTheDepotNowFromTheBones", !InThen(mo) && mo.pos.y < 448 && mo.pos.z < 25, Where(mo)); ClearBones(); Next(); }
		// the gate THEN, from its west side (posed: the way there needs keys 3 and 4): bolted, USE does nothing
		if (S()) { Check("gateShutAtStart", GateShut(), String.Format("ceiling %.0f", CZ(GATE_X, OFF - 432))); Next(); }
		if (LeftOut(4, "the night room's gate THEN, bolted from the west")) return;
		if (S()) Put(mo, 470, OFF - 432, 0);
		if (S()) Use(mo, 0);
		if (S()) Wait(40);
		if (S()) { Check("gateBoltedFromTheWest", GateShut(), String.Format("ceiling %.0f", CZ(GATE_X, OFF - 432))); Next(); }
		if (S()) Leg(mo, -64, OFF - 592, 90);
		// the museum THEN: locked, no key 1
		if (S()) Go(mo, -400, OFF - 368);
		if (S()) Go(mo, -470, OFF - 368);
		if (S()) Use(mo, 180);
		if (S()) Wait(30);
		if (S()) { Check("museumLockedThen", DoorShut(MUSEUM_X, OFF - 368), Shut(MUSEUM_X, OFF - 368)); Next(); }
		// the shelter's brass door THEN: locked, no keys
		if (S()) Go(mo, -420, OFF - 250);
		if (S()) Go(mo, 100, OFF - 200);
		if (S()) Go(mo, 320, OFF - 180);
		if (S()) Use(mo, 270);
		if (S()) Wait(30);
		if (S()) { Check("brassDoorLocked", DoorShut(320, OFF - 216), Shut(320, OFF - 216)); Next(); }
		// in peace: door 8 of the 10 to the other stop, its door 4 to the library, the dome locked; back by door 1
		if (S()) Go(mo, 320, OFF - 30);
		ToBack(mo, OFF);
		if (S()) Go(mo, -192, OFF + 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("door8ToTheOtherStopThen", AtStop2(mo, true) && abs(mo.pos.x + 320) < 40 && mo.pos.y < OFF + BY, Where(mo)); Next(); }
		ToBack(mo, OFF + BY);
		if (S()) Go(mo, 64, OFF + BY + 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("door4OfThe20ToTheLibraryThen", InLibrary(mo, true), Where(mo)); Next(); }
		if (S()) Go(mo, 1856, OFF + 1360);
		if (S()) Use(mo, 90);
		if (S()) Wait(30);
		if (S()) { Check("domeLockedThenWithoutKey2", DoorShut(1856, OFF + DOME_Y), Shut(1856, OFF + DOME_Y)); Next(); }
		if (S()) Go(mo, 1856, OFF + 1030);
		if (S()) Through(mo, 270);
		if (S()) { Check("backByDoor4ToTheOtherStopThen", AtStop2(mo, true) && abs(mo.pos.x - 64) < 40 && mo.pos.y > OFF + BY + 144, Where(mo)); Next(); }
		ToFront(mo, OFF + BY);
		if (S()) Go(mo, -320, OFF + BY - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("door1OfThe20BackToTheLaneThen", InThen(mo) && abs(mo.pos.x + 192) < 40 && mo.pos.y > OFF + 144 && mo.pos.y < OFF + 448, Where(mo)); Next(); }
		// line 5: the station; YELLOW from its far platform
		ToFront(mo, OFF);
		if (S()) Go(mo, 192, OFF - 30);
		if (S()) Through(mo, 90);
		if (S()) { Check("line5ToStation", InThen(mo) && mo.pos.x > SX && mo.pos.x < SX + 2100, Where(mo)); Next(); }
		if (fought)
		{
			if (S()) Go(mo, SX + 392, OFF + 466);
			if (S()) Go(mo, SX + 392, OFF + 1106);
			if (S()) Go(mo, SX + 520, OFF + 1154);
			if (S()) Go(mo, SX + 1000, OFF + 1250);
		}
		if (S()) Leg(mo, SX + 1640, OFF + 1250, 0);
		if (S()) Use(mo, 0);
		if (S()) { Check("tookYellow", h.carried == yellow, h.said); Next(); }
		if (fought)
		{
			if (S()) Go(mo, SX + 1000, OFF + 1250);
			if (S()) Go(mo, SX + 520, OFF + 1154);
			if (S()) Go(mo, SX + 392, OFF + 1106);
			if (S()) Go(mo, SX + 392, OFF + 466);
		}
		if (S()) Leg(mo, SX + 384, OFF + 70, 270);
		if (S()) Through(mo, 270);
		if (S()) { Check("backFromStation", InThen(mo) && abs(mo.pos.x - 192) < 40 && mo.pos.y < OFF && mo.pos.y > OFF - 64, Where(mo)); Next(); }
		// YELLOW in the 20's door 3 THEN (126): the depot THEN, the clocked door
		ToBack(mo, OFF);
		if (S()) Go(mo, -192, OFF + 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("yellowCarriedToTheOtherStop", AtStop2(mo, true) && h.carried == yellow, Where(mo)); Next(); }
		if (S()) Go(mo, 192, OFF + BY - 24);
		if (S()) Use(mo, 90);
		if (S()) { Check("yellowIn126", F(126).door == yellow && yellow.args[0] == 224 && OldSelf(106, yellow, 40, 204) && !h.carried, h.said .. "; old: " .. OldDoors()); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("yellowFrom126ToDepotThen", InThen(mo) && mo.pos.y > OFF + 544 && mo.pos.y < OFF + 700 && abs(mo.pos.z - 48) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, -96, OFF + 700);
		if (S()) Go(mo, -96, OFF + 900);
		if (S()) Go(mo, -192, OFF + 930);
		// the fitters' trial bay: in under its open door, through the hung door to the bay NOW, a shut-in pocket, and back;
		// the door taken down (the found door's line) and hung there again; nothing of it is the turn
		if (S()) Go(mo, -192, OFF + 1040);
		if (S()) { Check("inUnderTheBayDoorThen", InBay(mo, true) && abs(mo.pos.z - 48) < 1, Where(mo)); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("throughTheTrialFrameToTheBayNow", InBay(mo, false), Where(mo)); Next(); }
		if (S()) Go(mo, -192, 1030);
		if (S()) Push(mo, 270, 40);
		if (S()) { Check("theBayDoorIsShutNow", InBay(mo, false) && mo.pos.y > 1000, Where(mo)); Next(); }
		if (S()) Go(mo, -188, 1040);
		if (S()) Through(mo, 90);
		if (S()) { Check("backThroughTheTrialFrameToTheBayThen", InBay(mo, true), Where(mo)); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("stillPeaceMusicThen", th.musicThen == 1 && th.ThenMusic() == "AJM_EMY4", th.ThenMusic()); Next(); }
		if (S()) Go(mo, -192, OFF + 1064);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S())
		{
			Check("tookClockedFromTheTrialFrame", h.carried && h.carried.IsClocked() && !F(107).door && !F(127).door);
			Check("foundHangingSaid", h.said == "This door was found hanging.\nNobody has hung it yet.", h.said);
			h.said = "";
			Next();
		}
		if (S()) Use(mo, 90);
		if (S()) Wait(70);
		if (S())
		{
			Check("hungInTheTrialFrameAgain", !h.carried && ClockedInTrial(), h.said);
			Check("noTurnFromTheTrialFrame", !DR().turned && th.joinedAt < 0 && !Said("forty years on") && MonstersThen() == 0 && Left(64) > 0 && th.ThenMusic() == "AJM_EMY4", h.said);
			Next();
		}
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S()) { Check("tookClocked", h.carried && h.carried.IsClocked() && !F(107).door && !F(127).door && !Said("found hanging"), h.said); Next(); }
		if (S()) { Check("stillPeace", !DR().turned && MonstersThen() == 0); Next(); }
		// out by the gate: a step down, never in
		if (S()) Go(mo, -192, OFF + 930);
		if (S()) Go(mo, -96, OFF + 900);
		if (S()) Go(mo, -96, OFF + 700);
		if (S()) Go(mo, 464, OFF + 640);
		if (S()) Go(mo, 464, OFF + 420);
		if (S()) Wait(15);
		if (S()) { Check("downTheGate", abs(mo.pos.z) < 1 && mo.pos.y < OFF + 448, Where(mo)); Next(); }
		if (S()) Push(mo, 90, 40);
		if (S()) { Check("gateOneWay", mo.pos.y < OFF + 450, Where(mo)); Next(); }
		// the clocked door into door 4 THEN (124), an ordinary frame: the turn
		ToFront(mo, OFF);
		if (S()) Go(mo, 64, OFF - 24);
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S())
		{
			Check("clockedIn124", F(124).door == clocked && F(104).door == shadow && !h.carried, h.said);
			Check("theTurn", DR().turned && Said("forty years on"), h.said);
			Check("fightMusicThen", th.ThenMusic() == "AJM_EMY5" && th.musicThen == 1, th.ThenMusic());
			Next();
		}
		// the fitters' bay door has come down; with the clocked door in hand before it in the yard THEN (posed), there is
		// no way in and nothing to hang it in; back in 124: no second turn
		if (S()) Wait(70);
		if (S()) { Check("bayDoorDownAfterTheTurn", BayShut() && DR().bayState == 2 && DR().bayHeld == 0, BayInfo()); Next(); }
		if (LeftOut(11, "the clocked door before the fitters' shut bay in the yard THEN, and back in 124")) return;
		if (S()) Use(mo, 90);
		if (S()) Put(mo, -192, OFF + 960, 90);
		if (S()) Push(mo, 90, 40);
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S()) { Check("trialFrameOutOfReachAfterTheTurn", h.carried && h.carried.IsClocked() && !F(107).door && !F(127).door && mo.pos.y < OFF + 992 && BayShut(), Where(mo) .. " " .. BayInfo()); Next(); }
		if (S()) Put(mo, 64, OFF - 24, 90);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S()) { Check("backIn124NoSecondTurn", F(124).door && F(104).door && !h.carried && !Said("Something is coming"), h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("throughClockedToNow", !InThen(mo) && abs(mo.pos.x - 64) < 40 && mo.pos.y < 0 && mo.pos.y > -300, Where(mo)); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("nowMusicNow", th.musicThen == 0 && th.nowMusic == "AJM_ENF2" && (musplaying.name == "" || musplaying.name ~== "AJM_ENF2"), String.Format("now %s, playing %s", th.nowMusic, musplaying.name)); Next(); }
		// the old door rule: old RED in 101 is rusted to its frame, and leads to the theatre NOW (the short cut the
		// law gives: RED need not be carried across; PLAN.md, "The two laws in MAP21, MAP22 and MAP24")
		if (S()) Leg(mo, -192, -60, 90);
		if (S()) Go(mo, -192, -24);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 90);
		if (S()) { Check("oldRedRustedIn101", !h.carried && OldSelf(101, red, 40, 201) && Said("Rusted"), h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("oldRedNowLeadsToTheatreNow", !InThen(mo) && mo.pos.y > TY + 1000 && mo.pos.y < TY + 1700, Where(mo)); Next(); }
		// now, without keys (posed: the walks are later): the museum and the dome locked
		if (fought)
		{
			if (S()) Go(mo, -224, TY + 1024 + 48);        // (back by old RED, as he came)
			if (S()) Through(mo, 270);
			if (S()) { Check("backByOldRedNow", !InThen(mo) && abs(mo.pos.x + 192) < 40 && mo.pos.y < 0 && mo.pos.y > -300, Where(mo)); Next(); }
		}
		if (LeftOut(8, "the museum and the dome locked NOW without their keys")) return;
		if (S()) Put(mo, -470, -368, 180);
		if (S()) Use(mo, 180);
		if (S()) Wait(30);
		if (S()) { Check("museumLockedNow", DoorShut(MUSEUM_X, -368), Shut(MUSEUM_X, -368)); Next(); }
		if (S()) Put(mo, 1856, 1360, 90);
		if (S()) Use(mo, 90);
		if (S()) Wait(30);
		if (S()) { Check("domeLockedNowWithoutKey2", DoorShut(1856, DOME_Y), Shut(1856, DOME_Y)); Next(); }
		if (S()) Leg(mo, 64, -60, 90);
		if (S()) Go(mo, 64, -24);
		if (S()) Through(mo, 90);
		if (S()) { Check("backThen", InThen(mo) && mo.pos.y < OFF && abs(mo.pos.x - 64) < 40, Where(mo)); Next(); }
		// key 2: RED, where it hangs, to the theatre THEN; its bearer by the stage
		if (S()) Go(mo, -192, OFF - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("redToTheatreThen", InThen(mo) && mo.pos.y > OFF + TY + 1000 && mo.pos.y < OFF + TY + 1700, Where(mo)); Next(); }
		if (fought)
		{
			if (S()) Go(mo, 176, OFF + TY + 1088);
			if (S()) Go(mo, 176, OFF + TY + 880);
			if (S()) Go(mo, 816, OFF + TY + 880);
		}
		if (S()) Leg(mo, 950, OFF + TY + 680, 330);
		if (S()) KillBearer(mo, 2, 350);
		if (S()) Wait(5);
		if (S()) { Check("key2FromItsBearer", h.Has(mo, 2) && (Said("It carried key 2.") || fought), h.said); Next(); }
		if (fought)
		{
			if (S()) Go(mo, 816, OFF + TY + 880);
			if (S()) Go(mo, 176, OFF + TY + 880);
			if (S()) Go(mo, 176, OFF + TY + 1088);
		}
		if (S()) Leg(mo, -224, OFF + TY + 1024 + 48, 270);
		if (S()) Through(mo, 270);
		if (S()) { Check("backFromTheatreThen", InThen(mo) && abs(mo.pos.x + 192) < 40 && mo.pos.y < OFF, Where(mo)); Next(); }
		// the dome THEN with key 2, carrying nothing: door 8, the 20's door 4, the library, the dome; out by its stair
		if (S()) Go(mo, 470, OFF - 24);
		ToBack(mo, OFF);
		if (S()) Go(mo, -192, OFF + 200);
		if (S()) Through(mo, 270);
		ToBack(mo, OFF + BY);
		if (S()) Go(mo, 64, OFF + BY + 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("libraryThenAgain", InLibrary(mo, true) && !h.carried, Where(mo)); Next(); }
		if (S()) Go(mo, 1856, OFF + 1360);
		if (S()) Use(mo, 90);
		if (S()) Wait(30);
		if (S() && Opened(mo, 1856, OFF + DOME_Y)) { Check("domeOpensThenWithKey2", DoorOpen(1856, OFF + DOME_Y), Shut(1856, OFF + DOME_Y)); Next(); }
		if (S()) Go(mo, 1856, OFF + 1440);
		if (S()) Go(mo, 1856, OFF + 1500);
		if (S()) Wait(10);
		if (S()) { Check("downIntoTheDomeThen", InThen(mo) && abs(mo.pos.z + 96) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 1720, OFF + 1500);
		if (S()) Go(mo, 1700, OFF + 1736);
		if (S()) Wait(35 * 3);              // (a cacodemon behind the pier comes when the player is round it)
		if (S()) { Check("theDomeThensCompanyCame", ObsThenLeft() == 0, String.Format("%d still to come", ObsThenLeft())); Next(); }
		if (S()) Go(mo, 1440, OFF + 1732);
		if (S()) Go(mo, 1440, OFF + 1352);
		DrawBolt(mo, 1);
		if (S()) Go(mo, 1640, OFF + 1352);
		if (S()) { Check("outOfTheDomeThenByTheStairCarryingNothing", InLibrary(mo, true) && !h.carried, Where(mo)); Next(); }
		if (S()) Go(mo, 1856, OFF + 1100);
		if (S()) Go(mo, 1856, OFF + 1030);
		if (S()) Through(mo, 270);
		ToFront(mo, OFF + BY);
		if (S()) Go(mo, -320, OFF + BY - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("backToTheLaneThen", InThen(mo) && mo.pos.y > OFF + 144 && mo.pos.y < OFF + 448, Where(mo)); Next(); }
		// RED down from 121, carried through the clocked door (124) and hung in 101: the theatre NOW, BLUE
		ToFront(mo, OFF);
		if (S()) Go(mo, -192, OFF - 24);
		if (S()) Use(mo, 90);
		if (S()) { Check("redDownFrom121", h.carried == red && !F(121).door && !F(101).door, h.said .. "; old: " .. OldDoors()); Next(); }
		if (S()) Go(mo, 64, OFF - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("redCarriedToNow", !InThen(mo) && h.carried == red, Where(mo)); Next(); }
		if (S()) Go(mo, -192, -24);
		if (S()) Use(mo, 90);
		if (S()) { Check("redIn101", F(101).door == red && red.args[0] == 201 && !F(121).door, String.Format("RED leads to %d; ", red.args[0]) .. h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("redToTheatreNow", !InThen(mo) && mo.pos.y > TY + 1000 && mo.pos.y < TY + 1700, Where(mo)); Next(); }
		if (fought)
		{
			if (S()) Go(mo, 176, TY + 1312);
			if (S()) Go(mo, 176, TY + 1472);
			if (S()) Go(mo, 224, TY + 1504);
			if (S()) Go(mo, 512, TY + 1504);
		}
		if (S()) Leg(mo, 540, TY + 1450, 0);
		if (S()) Use(mo, 0);
		if (S()) { Check("tookBlue", h.carried == blue, h.said); Next(); }
		// out by the stage door's ledge (posed on it) and the pit: the other stop NOW; back by the 20's door 1
		if (fought)
		{
			if (S()) Go(mo, 220, TY + 1514);
			if (S()) Go(mo, 172, TY + 1450);
			if (S()) Go(mo, 172, TY + 874);
		}
		if (S()) Leg(mo, 256, TY + 960, 0);
		if (S()) Go(mo, 420, TY + 960);
		if (S()) { Check("downIntoThePitNow", !InThen(mo) && abs(mo.pos.z + 48) < 1 && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, 570, TY + 960);
		if (S()) Through(mo, 0);
		if (S()) { Check("thePitToTheOtherStopNow", AtStop2(mo, false) && abs(mo.pos.x + 64) < 40 && mo.pos.y < BY && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, -320, BY - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("door1OfThe20BackToTheLaneNow", !InThen(mo) && abs(mo.pos.x + 192) < 40 && mo.pos.y > 144 && mo.pos.y < 448, Where(mo)); Next(); }
		// BLUE swapped for the clocked door in 104: the night room NOW, whole; the hole shut
		ToFront(mo, 0);
		if (S()) Go(mo, 64, -24);
		if (S()) Use(mo, 90);
		if (S()) { Check("blueIn104", F(104).door == blue && blue.args[0] == 202 && !F(124).door && h.carried == clocked, String.Format("BLUE leads to %d; ", blue.args[0]) .. h.said); Next(); }
		if (S()) Through(mo, 90);
		if (S()) { Check("blueToNightRoomNow", !InThen(mo) && InNightRoom(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 416, -330);
		if (S()) Go(mo, 416, -260);
		if (S()) Push(mo, 90, 40);
		if (S()) { Check("noWayDownTheHoleNow", !InThen(mo) && abs(mo.pos.z - 64) < 1 && mo.pos.y > -304 && mo.pos.y < -240, Where(mo)); Next(); }
		// the clocked door in 105: the far side of the gate, THEN; the bolt drawn; the gate's company
		if (S()) Go(mo, 416, -330);
		if (S()) Go(mo, 552, -528);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(3);
		if (S())
		{
			Check("clockedIn105", h.carried == null && F(105).door && F(125).door && (F(105).door == clocked || F(125).door == clocked), h.said);
			Check("noSecondTurnAt105", DR().turned && !Said("forty years on") && th.ThenMusic() == "AJM_EMY5", h.said);
			Check("gateShutBefore", GateShut() && Left(62) > 0, String.Format("ceiling %.0f, %d of its company to come", CZ(GATE_X, OFF - 432), Left(62)));
			Next();
		}
		if (S()) Through(mo, 270);
		if (S()) Wait(50);
		if (S())
		{
			Check("throughClockedToTheGatesEastThen", InThen(mo) && InNightRoom(mo) && mo.pos.x > GATE_X + 8, Where(mo));
			Check("boltDrawnOnArriving", GateOpen(), String.Format("ceiling %.0f", CZ(GATE_X, OFF - 432)));
			Next();
		}
		if (S()) Wait(35 * 4);
		if (S()) { Check("gatesCompanyCame", Left(62) == 0, String.Format("%d still to come", Left(62))); Next(); }
		// the clocked door back to the bus: through it to NOW, down from 105, through BLUE, swapped for BLUE in 104
		if (S()) Go(mo, 552, OFF - 500);
		if (S()) Through(mo, 270);
		if (S()) { Check("backToNightRoomNow", !InThen(mo) && InNightRoom(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 552, -528);
		if (S()) Use(mo, 270);
		if (S()) { Check("clockedDownFrom105", h.carried == clocked && !F(105).door && !F(125).door, h.said); Next(); }
		if (S()) Go(mo, 340, -432);
		if (S()) Through(mo, 180);
		if (S()) { Check("throughBlueToTheSquareNow", !InThen(mo) && abs(mo.pos.x - 64) < 40 && mo.pos.y < 0 && mo.pos.y > -300, Where(mo)); Next(); }
		if (S()) Go(mo, 64, -24);
		if (S()) Use(mo, 90);
		if (S()) { Check("clockedBackIn104", h.carried == blue && F(104).door && F(124).door && (F(104).door == clocked || F(124).door == clocked), h.said); Next(); }
		// BLUE through the clocked door, THEN; line 1: the hotel, key 1
		if (S()) Through(mo, 90);
		if (S()) { Check("blueCarriedToThen", InThen(mo) && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, -320, OFF - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("line1ToHotel", InThen(mo) && mo.pos.x < HX + 600 && mo.pos.x > HX - 2000, Where(mo)); Next(); }
		// key 1 lies in room 106 (tools/side22.py): the slip on the rack read at the desk; west along the hall to its door
		// (the last on the south side: its mouth HX - 1152..-1088, y 160), in by its door, into the frame lying in its
		// floor (HX - 1144..-1080, y -84..69.6), the key taken in the turned room T106 (its shelf's twin), back by the
		// same frame, out, BLUE carried all the way
		if (S()) { h.said = ""; Go(mo, HX + 128, OFF + 386); }
		if (S()) Use(mo, 90);
		if (S()) { Check("hook1SaysRoom106", Said("Hook 1 is empty.") && Said("106"), h.said); Next(); }
		if (S()) Go(mo, HX + 128, OFF + 300);
		if (S()) Go(mo, HX + 40, OFF + 224);
		if (S()) Go(mo, HX - 1120, OFF + 224);
		if (S()) Go(mo, HX - 1120, OFF + 190);
		if (S()) Use(mo, 270);
		if (S()) Wait(40);
		if (S() && Opened(mo, HX - 1120, OFF + 152)) { Check("room106Opens", DoorOpen(HX - 1120, OFF + 152), Shut(HX - 1120, OFF + 152)); Next(); }
		if (S()) Go(mo, HX - 1120, OFF + 108);
		if (S()) { let sd = AjarSide.Get(); Check("key1InTheNicheOf106", sd.shelfU && sd.shelfT && sd.shelfU is "AjarKey1" && !h.Has(mo, 1), Where(mo)); Next(); }
		if (S()) IntoFrame(mo, 270, true);
		if (S()) { Check("key1RunIn106OnItsSide", InT106(mo.pos) && h.carried == blue && (mo.health == 100 || fought), Where(mo)); Next(); }
		if (S()) { let sd = AjarSide.Get(); if (sd.shelfT) shelfAt = sd.shelfT.pos.xy; Go(mo, shelfAt.x - 70, shelfAt.y); }      // (clear of the lamp out of the wall)
		if (S()) Go(mo, shelfAt.x, shelfAt.y);
		if (S()) { let sd = AjarSide.Get(); Check("key1TakenIn106OnItsSide", h.Has(mo, 1) && !sd.shelfU && !sd.shelfT && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, HX - 1112, T106Y - 90);
		if (S()) BackOut(mo, 90);
		if (S()) { Check("key1RunBackIn106", abs(mo.pos.z) < 0.01 && mo.pos.x > HX - 1248 && mo.pos.x < HX - 992 && mo.pos.y > OFF - 112 && mo.pos.y < OFF + 144 && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, HX - 1120, OFF + 120);
		if (S()) Go(mo, HX - 1120, OFF + 224);
		if (S()) { Check("key1RunOutOf106", h.Has(mo, 1) && h.carried == blue && mo.pos.y > OFF + 160, Where(mo)); Next(); }
		if (S()) Go(mo, HX + 100, OFF + 224);
		if (S()) Go(mo, HX + 256, OFF + 200);
		if (S()) Leg(mo, HX + 256, OFF + 60, 270);
		if (S()) Through(mo, 270);
		if (S()) { Check("backFromHotel", InThen(mo) && abs(mo.pos.x + 320) < 40 && mo.pos.y < OFF, Where(mo)); Next(); }
		// the brass door with keys 1 and 2 only: shut; the last fight waits for keys 3 and 4
		if (S()) Go(mo, -320, OFF - 200);
		if (S()) Go(mo, 100, OFF - 200);
		if (S()) Go(mo, 320, OFF - 180);
		if (S()) Use(mo, 270);
		if (S()) Wait(40);
		if (S())
		{
			Check("brassDoorShutWithKeys1And2", h.Has(mo, 1) && h.Has(mo, 2) && !h.Has(mo, 3) && DoorShut(320, OFF - 216), Shut(320, OFF - 216));
			Check("lastFightWaitsForKeys3And4", Left(65) > 0, String.Format("%d to come", Left(65)));
			Next();
		}
		// now through the clocked door (104), BLUE carried: the museum NOW opens with key 1
		if (S()) Go(mo, 320, OFF - 30);
		if (S()) Go(mo, 64, OFF - 30);
		if (S()) Through(mo, 90);
		if (S()) { Check("blueCarriedToNowAgain", !InThen(mo) && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, -400, -368);
		if (S()) Go(mo, -470, -368);
		if (S()) Use(mo, 180);
		if (S()) Wait(30);
		if (S() && Opened(mo, MUSEUM_X, -368)) { Check("museumOpensNowWithKey1", DoorOpen(MUSEUM_X, -368), Shut(MUSEUM_X, -368)); Next(); }
		if (S()) Go(mo, -580, -368);
		if (S()) { Check("intoTheMuseumNow", InHall(mo, false), Where(mo)); Next(); }
		if (S()) Go(mo, -470, -368);
		// door 8 NOW, the other stop, the 20's door 4, the library: the dome with key 2, key 3, out by the stair with BLUE
		if (S()) Go(mo, -420, -250);
		if (S()) Go(mo, -420, -60);
		if (S()) Go(mo, -520, 0);
		if (S()) Go(mo, -520, 220);
		if (S()) Go(mo, -192, 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("door8ToTheOtherStopNow", AtStop2(mo, false) && abs(mo.pos.x + 320) < 40 && mo.pos.y < BY && h.carried == blue, Where(mo)); Next(); }
		ToBack(mo, BY);
		if (S()) Go(mo, 64, BY + 200);
		if (S()) Through(mo, 270);
		if (S()) { Check("door4OfThe20ToTheLibraryNow", InLibrary(mo, false), Where(mo)); Next(); }
		if (S()) Go(mo, 1856, 1360);
		if (S()) Use(mo, 90);
		if (S()) Wait(30);
		if (S() && Opened(mo, 1856, DOME_Y)) { Check("domeOpensNowWithKey2", DoorOpen(1856, DOME_Y), Shut(1856, DOME_Y)); Next(); }
		if (S()) Go(mo, 1856, 1440);
		if (S()) Go(mo, 1856, 1500);
		if (S()) Wait(10);
		if (S()) { Check("downIntoTheDomeNow", !InThen(mo) && abs(mo.pos.z + 96) < 1 && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, 1990, 1500);
		if (S()) Go(mo, 1990, 1736);
		if (S()) Wait(5);
		if (S()) { Check("key3TakenInTheDomeNow", h.Has(mo, 3) && !Key3Lying() && h.carried == blue, Where(mo)); Next(); }
		if (S()) Wait(35 * 4);
		if (S()) { Check("theDomesAmbushCame", Left(3) == 0, String.Format("%d still to come", Left(3))); Next(); }
		if (S()) Go(mo, 1700, 1736);
		if (S()) Go(mo, 1440, 1732);
		if (S()) Go(mo, 1440, 1352);
		DrawBolt(mo, 0);
		if (S()) Go(mo, 1640, 1352);
		if (S()) { Check("outOfTheDomeNowByTheStairCarryingBlue", InLibrary(mo, false) && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, 1856, 1100);
		if (S()) Go(mo, 1856, 1030);
		if (S()) Through(mo, 270);
		ToFront(mo, BY);
		if (S()) Go(mo, -320, BY - 24);
		if (S()) Through(mo, 90);
		if (S()) { Check("backToTheLaneNow", !InThen(mo) && mo.pos.y > 144 && mo.pos.y < 448 && h.carried == blue, Where(mo)); Next(); }
		// THEN through the clocked door: the museum THEN with key 1, key 4's mancubus; down the hole, up the cellar's
		// stair with BLUE, out
		ToFront(mo, 0);
		if (S()) Go(mo, 64, -24);
		if (S()) Through(mo, 90);
		if (S()) { Check("blueAndKey3ToThen", InThen(mo) && h.carried == blue && h.Has(mo, 3), Where(mo)); Next(); }
		if (S()) Go(mo, -400, OFF - 368);
		if (S()) Go(mo, -470, OFF - 368);
		if (S()) Use(mo, 180);
		if (S()) Wait(30);
		if (S() && Opened(mo, MUSEUM_X, OFF - 368)) { Check("museumOpensThenWithKey1", DoorOpen(MUSEUM_X, OFF - 368), Shut(MUSEUM_X, OFF - 368)); Next(); }
		if (S()) Go(mo, -570, OFF - 368);
		if (S()) KillBearer(mo, 4, 350);
		if (S()) Wait(5);
		if (S()) { Check("key4FromTheMancubus", h.Has(mo, 4) && (Said("It carried key 4.") || fought), h.said); Next(); }
		if (S()) Go(mo, -700, OFF - 300);
		if (S()) Go(mo, -1120, OFF - 300);
		if (S()) Go(mo, -1120, OFF - 400);
		if (S()) Go(mo, -1220, OFF - 400);
		if (S()) Wait(10);
		if (S()) { Check("downTheHoleIntoTheCellarThen", InThen(mo) && abs(mo.pos.z + 128) < 1 && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, -1300, OFF - 480);
		if (S()) Go(mo, -1528, OFF - 480);
		if (S()) Go(mo, -1528, OFF - 140);
		if (S()) Go(mo, -1528, OFF + 176);
		if (S()) Go(mo, -1440, OFF + 176);
		if (S()) { Check("upTheCellarsStairCarryingBlue", InThen(mo) && abs(mo.pos.z) < 1 && mo.pos.x > -1480 && mo.pos.x < -720 && h.carried == blue, Where(mo)); Next(); }
		if (S()) Go(mo, -1440, OFF - 40);
		if (S()) Go(mo, -868, OFF - 40);
		if (S()) Go(mo, -868, OFF - 200);
		if (S()) Go(mo, -570, OFF - 368);
		if (S()) Use(mo, 0);
		if (S()) Wait(30);
		if (S() && Opened(mo, MUSEUM_X, OFF - 368)) { Check("museumOpensFromInsideWithKey1", DoorOpen(MUSEUM_X, OFF - 368), Shut(MUSEUM_X, OFF - 368)); Next(); }
		if (S()) Go(mo, -470, OFF - 368);
		if (S()) { Check("outOfTheMuseumThen", InThen(mo) && mo.pos.x > -512 && h.carried == blue, Where(mo)); Next(); }
		// the brass door: keys 3 and 4; the last fight; the stair; the gate; BLUE in HOME
		if (S()) Go(mo, -420, OFF - 250);
		if (S()) Go(mo, 100, OFF - 200);
		if (S()) Go(mo, 320, OFF - 180);
		if (S()) Use(mo, 270);
		if (S()) Wait(40);
		if (S() && Opened(mo, 320, OFF - 216))
		{
			Check("brassDoorOpensWithKeys3And4", DoorOpen(320, OFF - 216), Shut(320, OFF - 216));
			Check("lastFightCameWithKeys3And4", Left(65) == 0, String.Format("%d still to come", Left(65)));
			Next();
		}
		if (S()) Go(mo, 320, OFF - 296);
		if (S()) Go(mo, 400, OFF - 330);
		if (S()) { Check("upTheStair", abs(mo.pos.z - 64) < 1 && InThen(mo), Where(mo)); Next(); }
		if (S()) Go(mo, 460, OFF - 432);
		if (S()) Go(mo, 590, OFF - 432);
		if (S()) { Check("throughTheGate", InThen(mo) && InNightRoom(mo) && mo.pos.x > GATE_X + 8, Where(mo)); Next(); }
		if (S()) Use(mo, 0);
		if (S()) { Check("blueIn190", F(190).door == blue && blue.args[0] == 222 && h.wayOutBuilt, String.Format("BLUE leads to %d; ", blue.args[0]) .. h.said); Next(); }
		if (S()) Done();
		if (S()) Push(mo, 0, 60);
	}
	// key 3 still lying on the dome's floor now
	bool Key3Lying()
	{
		let it = ThinkerIterator.Create("AjarKey3");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.owner) return true;
		return false;
	}
	// the turn's company of the observatory then still to come (ambushers of cause 64 in its box)
	int ObsThenLeft()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.args[0] == 64 && a.pos.x > 1600 && a.pos.x < 2112 && a.pos.y > OFF + 1000 && a.pos.y < OFF + 1784) n++;
		return n;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing() || (CVar.GetCVar("ajar_autotest").GetInt() != 1 && !fought)) return;
		Console.Printf("AJARTEST outByTheWayOut=%d  (step %d, %s)", h && h.wayOutBuilt, step, e.NextMap);
	}

	// === MODE=2: the turn by itself (posed) ========================================================
	int wavesAt;
	void TheTurn(Actor mo)
	{
		if (S()) Wait(2);
		if (S())
		{
			Check("noAmbushersYet", Left(64) > 0 && Left(65) > 0, String.Format("%d of the turn, %d of the keys", Left(64), Left(65)));
			Check("squareCompanyStands", Standing() > 0, String.Format("%d", Standing()));
			Next();
		}
		if (S()) Put(mo, -192, OFF + 1064, 90);         // (from the fitters' trial frame)
		if (S()) Use(mo, 90);
		if (S()) { Check("tookClocked", h.carried == clocked, h.said); Next(); }
		if (S()) Put(mo, 64, OFF - 120, 90);
		if (S()) Go(mo, 64, OFF - 28);
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S())
		{
			Check("clockedIn124", F(124).door == clocked && F(104).door == shadow, h.said);
			Check("theTurn", DR().turned && Said("forty years on"), h.said);
			Check("fightMusicThen", th.ThenMusic() == "AJM_EMY5");
			Check("squareCompanyWoken", DR().woken > 0 && DR().woken == Hunting(mo), String.Format("woken %d, hunting %d, %d of them by a door", DR().woken, Hunting(mo), Led()));
			wavesAt = tic;
			Next();
		}
		if (S()) Wait(35 * 8);
		if (S()) { Check("theStopsFirstWave", Wave(3) == 0, String.Format("%d of it to come", Wave(3))); Check("theSecondWaveWaits", Wave(30) > 0, String.Format("%d", Wave(30))); Next(); }
		if (S()) Wait(35 * 26);
		if (S()) { Check("theStopsSecondWave", Wave(30) == 0, String.Format("%d of it to come", Wave(30))); Check("theDistrictsWait", Left(64, 1) > 0, String.Format("%d near", Left(64, 1))); Next(); }
		// taken down and hung again elsewhere: no second turn. The square's company, woken and hunting, has come
		// through door 4 by now and may stand in the walk to it (the walk failed in two runs of three): it is
		// removed first, its part of the test done
		if (S()) { Info(String.Format("%d of the square's company removed", RemoveSquareCompany())); Next(); }
		if (S()) Put(mo, 64, OFF - 120, 90);
		if (S()) Go(mo, 64, OFF - 28);
		if (S()) Use(mo, 90);
		if (S()) { Check("clockedTakenDown", h.carried == clocked && !F(124).door && !F(104).door, h.said); Next(); }
		if (S()) { h.said = ""; Next(); }
		if (S()) Put(mo, 192, OFF + 280, 270);     // clear of the lane's bench (a body since task square-now: its end 28 high)
		if (S()) Go(mo, 192, OFF + 200);
		if (S()) Use(mo, 270);
		if (S()) Wait(5);
		if (S()) { Check("noSecondTurn", F(122).door == clocked && !Said("forty years on") && DR().turnedAt < level.maptime - 100, h.said); Next(); }
		if (S()) Done();
	}
	int Standing()
	{
		int n = 0;
		let it = level.CreateActorIterator(AjarDayReturn.SQUARE_TID);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster && a.health > 0) n++;
		return n;
	}
	int RemoveSquareCompany()
	{
		Array<Actor> all;
		let it = level.CreateActorIterator(AjarDayReturn.SQUARE_TID);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster) all.Push(a);
		for (int i = 0; i < all.Size(); i++) { all[i].ClearCounters(); all[i].Destroy(); }
		return all.Size();
	}
	int Hunting(Actor mo)
	{
		int n = 0;
		let it = level.CreateActorIterator(AjarDayReturn.SQUARE_TID);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster && a.health > 0 && (a.target == mo || a.target is "AjarLure")) n++;
		return n;
	}
	// ... of them led to him through a door they see him in (enemies.zs AjarSense: the target is its lure meanwhile)
	int Led()
	{
		int n = 0;
		let it = level.CreateActorIterator(AjarDayReturn.SQUARE_TID);
		Actor a;
		while (a = it.Next()) if (a.bIsMonster && a.health > 0 && a.target is "AjarLure") n++;
		return n;
	}
	// the stop's waves still to come (ambushers of the turn with no `near`, holding back `after` seconds)
	int Wave(int after)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == 64 && !a.args[3] && a.args[2] == after) n++;
		return n;
	}

	// === MODE=3: views, 140 tics each (a screenshot every 70 tics: tools/smoke_MAP22_3.cfg; two a view) ============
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
		V(mo, "THEN from the start: the square by day, the new bus, the day sky", -64, OFF - 592, 90, -6);
		V(mo, "NOW from the start: MAP10's square at night, the old bus", -64, -592, 90, -6);
		V(mo, "THEN the bus nearer: plates 1 to 6, RED in door 2", -64, OFF - 300, 90);
		V(mo, "NOW the bus nearer: the station in 5, frame 101, the plate of 4 lost", -64, -300, 90);
		V(mo, "THEN along the bus from its west end", -360, OFF - 160, 20);
		V(mo, "THEN door 6 (frame 123, brass) from the shelter", 320, OFF - 180, 90);
		V(mo, "NOW door 6: brass, stone in it", 320, -180, 90);
		V(mo, "THEN the shelter: the brass door, LINE 6, the timetable", 320, OFF - 40, 270, 4);
		V(mo, "NOW the shelter: stone in the brass frame; no hole over it now", 320, -40, 270, -10);
		V(mo, "THEN the bus's back: doors 7 and 8, the lane, the depot's gate", 620, OFF + 420, 200);
		V(mo, "NOW the bus's back", 620, 420, 200);
		V(mo, "THEN the bus's front", -620, OFF + 72, 0);
		V(mo, "THEN the depot from YELLOW's far side: the new buses", 0, OFF + 620, 90, -4);
		V(mo, "THEN the fitters' corner: their stand, empty", 40, OFF + 900, 15, -6);
		V(mo, "THEN the fitters' trial bay: the clocked door hung, the tag FOUND IN THE YARD. NOT OURS.", -192, OFF + 884, 90, -5);
		V(mo, "NOW the depot: the old buses, the cache in the far corner", 300, 700, 135, -4);
		V(mo, "NOW the cache", -448, 940, 90);
		V(mo, "THEN the night room's east part from HOME: the gate's bolt side, the bars", 600, OFF - 432, 180);
		V(mo, "THEN the east part: HOME, frame 125, the gate's bolt side", 540, OFF - 340, 293);
		V(mo, "THEN the gate from the west part: the bolted door, frame 125 through the south bars", 340, OFF - 432, 0);
		V(mo, "THEN at the north bars, from the west part: HOME", 476, OFF - 330, 325);
		V(mo, "THEN at the south bars, from the west part: frame 125", 470, OFF - 470, 312);
		V(mo, "THEN the stair from the night room", 400, OFF - 360, 90, 8);
		V(mo, "NOW the night room from BLUE's far side: the wall's two stubs, stone where HOME is", 340, -432, 0);
		V(mo, "NOW the east end: frame 105 by the south stub, stone where HOME is", 540, -340, 293);
		V(mo, "NOW the night room from the east: the stubs, BLUE's far side", 610, -432, 180);
		V(mo, "NOW the passage north of the night room: Doom's stone where the hole was", 416, -330, 90);
		V(mo, "THEN the hotel's lobby, by day", -6144, OFF + 40, 90);
		V(mo, "THEN the hotel's corridor", -6440, OFF + 224, 180);
		V(mo, "THEN the station's concourse", 3350, OFF + 500, 90);
		V(mo, "THEN the far platform: YELLOW", 3520, OFF + 1250, 0);
		V(mo, "THEN the near platform, the tracks, the sky", 3520, OFF + 290, 20, -10);
		V(mo, "THEN the theatre's foyer from RED's far side", -224, OFF + TY + 1080, 60);
		V(mo, "NOW the theatre's foyer from RED's far side", -224, TY + 1080, 60);
		V(mo, "THEN the house", 40, OFF + TY + 780, 315);
		V(mo, "NOW the house", 40, TY + 780, 315);
		V(mo, "THEN the stage door: the ledge, the pit, door 8's doorway", 256, OFF + TY + 940, 0, 10);
		V(mo, "NOW the rooms behind the foyer: BLUE", 300, TY + 1400, 20);
		// (the kiosk's shutter is down at the start: up for this view and after it; its line kept off the screen)
		if (S()) { SetNow(KCAUSE, 1); View(mo, "NOW the kiosk behind its bars, its shutter up", -288, -560, 270); Next(); }
		if (S()) { Console.MidPrint(smallfont, ""); Wait(139); }
		V(mo, "NOW the lane from its corner", 620, 420, 215);
		// MAP22 bigger: the other stop, the observatory, the museum, door 4, the timetable
		V(mo, "THEN door 4 of the bus: an ordinary frame, its blank plate", 64, OFF - 200, 90);
		V(mo, "NOW door 4 of the bus: frame 104, the plate lost", 64, -200, 90);
		V(mo, "THEN the timetable in the shelter: line 4 a dash", 480, OFF - 140, 270);
		V(mo, "THEN the shelter's brass door: locks 3 and 4", 320, OFF - 120, 270);
		V(mo, "THEN the other stop: the new 20 (livery F), doors 1 to 3", 0, OFF + 2930, 90, -4);
		V(mo, "NOW the other stop: the old 20, frame 106 in door 3", 0, 2930, 90, -4);
		V(mo, "THEN the 20's back: door 4, the observatory", 64, OFF + 3560, 270, -4);
		V(mo, "NOW the 20's back", 64, 3560, 270, -4);
		V(mo, "THEN the 20's front from the west", -620, OFF + 3240, 0);
		V(mo, "THEN the library from door 4 of the 20", 1856, OFF + 1040, 90);
		V(mo, "NOW the library", 1856, 1040, 90);
		V(mo, "THEN the dome's door from the library: the plate 2", 1856, OFF + 1250, 90);
		V(mo, "NOW the dome from the ledge: the pier, the telescope", 1856, 1440, 90, 12);
		V(mo, "THEN the dome from the ledge", 1856, OFF + 1440, 90, 12);
		V(mo, "NOW the dome's floor: key 3, the stair out", 1900, 1700, 0, 4);
		V(mo, "NOW the stair out of the dome, from its foot", 1700, 1732, 180, -8);
		V(mo, "NOW the top of the dome's stair: a plain opening", 1440, 1560, 90);
		V(mo, "THEN the museum's door on the square: the plate 1", -380, OFF - 368, 180);
		V(mo, "NOW the museum's door on the square", -380, -368, 180);
		V(mo, "THEN the great hall from its door", -580, OFF - 368, 180, -8);
		V(mo, "NOW the great hall from its door", -580, -368, 180, -8);
		V(mo, "THEN the hall's way down to the cellar", -1000, OFF - 400, 180);
		V(mo, "THEN the gallery", -760, OFF + 150, 180);
		V(mo, "NOW the gallery: PINK's store behind its bars", -1068, 300, 90);
		V(mo, "THEN the gallery's north wall: shut", -1068, OFF + 300, 90);
		V(mo, "THEN the cellar from the bay", -1220, OFF - 400, 180);
		V(mo, "NOW the cellar's stair", -1528, -300, 90, -10);
		V(mo, "NOW the top of the cellar's stair: a plain opening to the gallery", -1528, 120, 90);
		V(mo, "THEN the gallery from the cellar's stair", -1528, OFF + 176, 0);
		// the two laws (2026-11-28): RED hangs THEN in 121 from the start, so old RED hangs NOW in 101
		V(mo, "NOW door 2 of the old bus close: old RED in 101, forty years (RED hangs THEN in 121)", -192, -110, 90, 2);
		// the fitters' stand THEN (MAP28 leaves the clocked door on it the night before; here the fitters have it). It stands in a
		// pocket 64 deep (x 128..320) between the north wall and a parked bus (y 928), open to the west only: from the
		// west, from inside the pocket, and from the front off the bus's roof (z 192), looking down
		V(mo, "THEN the fitters' stand from the west, along the wall: a trestle's side, the rail", 104, OFF + 950, 8, -4);
		V(mo, "THEN the fitters' stand from inside the pocket: the rail, both trestles", 150, OFF + 940, 22, -8);
		V(mo, "THEN the fitters' stand from the front, off the bus's roof: the rail, the trestles", 256, OFF + 922, 90, 50);
		if (S()) { Info("views done"); Next(); }
	}

	// === The peace's long causes (PLAN.md, "MAP22: the second version of the peace"; map_dayreturn.py, DGATE and
	// POSTS): MODE=8, 9 and 10 ========================================================================================
	const DGATE = 2210;        // the bus gate's cause (AjarDayReturn.GATE)
	const LEAF_X = 192;        // the middle of its leaf (x 128..256, y 448..464 NOW)
	const LEAF_Y = 456;
	const RUN_X = 208;         // the runs up its ramp: from the lane at y 360 north (clear of the lane's bench)
	const WICKET_X = 464;      // the wicket's middle (x 432..496)
	void NoAmbush()            // nothing is to come in these tests
	{
		Array<Actor> all;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) all.Push(a);
		for (int i = 0; i < all.Size(); i++) all[i].Destroy();
	}
	AjarThenCause Cause(int tid) { return th.FindCause(tid); }
	// --- the causes heard, their handles moved (then.zs; PLAN.md, "Long causes are heard; MAP22's handles move and
	// click", 2026-12-11): sounds counted by kind since a mark (the level's tic), the handle's picture THEN
	const SND_OPEN = 0;        // (AjarThenHandler.CS_*)
	const SND_CLOSE = 1;
	const SND_THUD = 2;
	const SND_CLICK = 5;
	int heardFrom;
	void Mark() { heardFrom = level.maptime; }
	int Heard(int tid, int kind, int t) { return th.HeardOf(tid, kind, t, heardFrom); }
	string HeardSince() { return String.Format("since t=%d: %d sounds (open %d, close %d, thud %d, click %d)", heardFrom, th.HeardOf(0, -1, -1, heardFrom), th.HeardOf(0, SND_OPEN, -1, heardFrom), th.HeardOf(0, SND_CLOSE, -1, heardFrom), th.HeardOf(0, SND_THUD, -1, heardFrom), th.HeardOf(0, SND_CLICK, -1, heardFrom)); }
	int LeverLine(int tid)     // the cause's lever THEN (Thing_Activate on its tid)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 130 && l.args[0] == tid && th.when.TimeOf(l.v1.p) == AjarThen.T_THEN) return i;
		}
		return -1;
	}
	string LeverPic(int tid) { return th.LeverShows(LeverLine(tid)); }
	bool Thrown(int tid) { string p = LeverPic(tid); return p.Length() > 1 && p.Mid(p.Length() - 1) ~== "U"; }
	// the handle THEN thrown or not, and the same picture less its U
	bool HandleAt(int tid, bool up, string plain) { return up ? LeverPic(tid) ~== plain .. "U" : LeverPic(tid) ~== plain; }
	string gatePic, postPic, kioskPic;     // the handles' pictures at the start
	// a cause set at once (posed: the tests' views, and the leaf held over the player)
	void SetNow(int tid, int n, bool snap = true)
	{
		let c = Cause(tid);
		if (!c) return;
		th.SetCause(c, n, null);
		if (snap) th.Snap(c);
	}
	// (since task depot-fence the leaf is a floor under the open sky: shut its top at the fence's 144, open sunk into the
	// ground THEN, 16 over it NOW; map_dayreturn.DGATE_FLOORS)
	double LeafTop(int t) { return FZ(LEAF_X, LEAF_Y + t * OFF); }
	bool LeafShut(int t) { return LeafTop(t) >= 143; }
	bool LeafOpen(int t) { return LeafTop(t) <= (t ? 1 : 17); }
	string Leaves() { return String.Format("leaf's top THEN %.0f, NOW %.0f; gate cause %d", LeafTop(1), LeafTop(0), Cause(DGATE) ? Cause(DGATE).setting : -1); }
	bool InDepot(Actor mo, int t) { return mo.pos.y > t * OFF + 560 && abs(mo.pos.z - 48) < 1; }

	// a run from the lane north at x, at time t (1 THEN, 0 NOW), real movement for 105 tics; in the depot or not
	void RunIn(Actor mo, int t, double x, bool expect, string what)
	{
		if (S()) Put(mo, x, t * OFF + 360, 90);
		if (S()) Push(mo, 90, 105);
		if (S()) { Check(what, InDepot(mo, t) == expect, Where(mo) .. "; " .. Leaves()); Next(); }
	}

	// === MODE=8: the depot's bus gate =================================================================================
	void Gate(Actor mo)
	{
		if (S()) { NoAmbush(); Wait(3); }
		if (S())
		{
			Check("gateShutThenAtStart", LeafShut(1), Leaves());
			Check("gateShutNowAtStart", LeafShut(0), Leaves());
			gatePic = LeverPic(DGATE);
			Check("noCauseSoundAtStart", th.CauseSounds() == 0, String.Format("%d cause sounds", th.CauseSounds()));
			Check("gateLeverDownAtStart", gatePic != "" && !Thrown(DGATE) && TexMan.CheckForTexture(gatePic .. "U", TexMan.Type_Any).IsValid(), gatePic);
			Next();
		}
		RunIn(mo, 1, RUN_X, false, "gateDownKeepsOutThen");
		RunIn(mo, 0, RUN_X, false, "gateDownKeepsOutNow");
		RunIn(mo, 1, WICKET_X, false, "wicketLetsNobodyInThen");
		RunIn(mo, 0, WICKET_X, false, "wicketLetsNobodyInNow");
		// the lever THEN, inside the depot (real USE): up at both times
		if (S()) { Put(mo, 288, OFF + 584, 270); Mark(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(90);
		if (S())
		{
			Check("leverRaisesGateThen", LeafOpen(1), Leaves());
			Check("gateStandsOpenNow", LeafOpen(0), Leaves());
			Check("saidGateUp", Said("The gate was left up.\nForty years on, it still stands open."), h.said);
			// heard: the lever's click, the leaf opening at each time, once; nothing else
			Check("gateLeverClicks", Heard(DGATE, SND_CLICK, 1) == 1, HeardSince());
			Check("gateOpensHeardThen", Heard(DGATE, SND_OPEN, 1) == 1, HeardSince());
			Check("gateOpensHeardNow", Heard(DGATE, SND_OPEN, 0) == 1, HeardSince());
			Check("gateOpensNothingElse", th.HeardOf(0, -1, -1, heardFrom) == 3, HeardSince());
			Check("gateLeverThrown", HandleAt(DGATE, true, gatePic), LeverPic(DGATE));
			Next();
		}
		// NOW the same lever is dead
		if (S()) { Put(mo, 288, 584, 270); Mark(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(90);
		if (S())
		{
			Check("leverDeadNow", LeafOpen(0) && LeafOpen(1) && Cause(DGATE).setting == 1, Leaves());
			Check("deadLeverSilentNow", th.HeardOf(0, -1, -1, heardFrom) == 0, HeardSince());
			Check("gateLeverStillThrown", HandleAt(DGATE, true, gatePic), LeverPic(DGATE));
			Next();
		}
		RunIn(mo, 1, RUN_X, true, "gateUpLetsInThen");
		RunIn(mo, 0, RUN_X, true, "gateUpLetsInNow");
		RunIn(mo, 1, WICKET_X, false, "wicketStillShutThen");
		RunIn(mo, 0, WICKET_X, false, "wicketStillShutNow");
		// the player under the leaf THEN while it is let down (posed: the lever is in the depot): it waits
		if (S()) Put(mo, LEAF_X, OFF + LEAF_Y, 90);
		if (S()) { h.said = ""; Mark(); SetNow(DGATE, 0, false); Next(); }
		if (S()) Wait(110);
		if (S())
		{
			Check("leafHeldOverPlayer", LeafTop(1) <= mo.pos.z + 1 && LeafTop(1) <= 1 && mo.health > 0, Where(mo) .. "; " .. Leaves());
			Check("leafDownNowMeanwhile", LeafShut(0), Leaves());
			Check("saidGateDown", Said("The gate was let down.\nForty years on, it is still shut."), h.said);
			// NOW's leaf heard closing and landing; THEN's, held, not yet; the lever down again (set by no USE: no click)
			Check("heldLeafNotHeardYetThen", Heard(DGATE, -1, 1) == 0, HeardSince());
			Check("leafClosesHeardNow", Heard(DGATE, SND_CLOSE, 0) == 1 && Heard(DGATE, SND_THUD, 0) == 1 && Heard(DGATE, -1, 0) == 2, HeardSince());
			Check("gateLeverDownAgain", HandleAt(DGATE, false, gatePic), LeverPic(DGATE));
			Next();
		}
		if (S()) Put(mo, LEAF_X, OFF + 660, 270);
		if (S()) Wait(110);
		if (S())
		{
			Check("leafDownOnceClear", LeafShut(1) && LeafShut(0), Leaves());
			Check("heldLeafHeardOnceThen", Heard(DGATE, SND_CLOSE, 1) == 1 && Heard(DGATE, SND_THUD, 1) == 1 && Heard(DGATE, -1, 1) == 2, HeardSince());
			Next();
		}
		RunIn(mo, 1, RUN_X, false, "gateDownAgainKeepsOutThen");
		RunIn(mo, 0, RUN_X, false, "gateDownAgainKeepsOutNow");
		if (S()) Done();
	}

	// === MODE=9: the first-aid posts ==================================================================================
	// Post 0 the stop (its niche in the square's wall x 224, y -320..-256, facing west; its handle y -384..-320), 1 the
	// depot (the east wall x 512, y 672..736; handle y 736..800), 2 the other stop (the south fence y 2880, x 192..256;
	// handle x 256..320). Its things (NOW's x, y): 16 into the niche, 12, 26, 40, 54 along it from the handle's side:
	// a medikit, a stimpack, a medikit, a stimpack.
	static const double HANDLE[] = { 190, -352, 0,    480, 768, 0,    288, 2912, 270 };     // where USE works it
	static const double SHUTTER[] = { 232, -288,   520, 704,   224, 2872 };               // the THEN shutter's middle
	AjarKept KeptAt(double x, double y)
	{
		let it = ThinkerIterator.Create("AjarKept");
		AjarKept k;
		while (k = AjarKept(it.Next())) if (abs(k.pos.x - x) < 1 && abs(k.pos.y - OFF - y) < 1) return k;
		return null;
	}
	int ThereIn(int post, int t)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarKept");
		AjarKept k;
		while (k = AjarKept(it.Next())) if (k.args[0] == AjarDayReturn.POST + post && k.ThereAt(t)) n++;
		return n;
	}
	string PostInfo(int post)
	{
		let c = Cause(AjarDayReturn.POST + post);
		double sx = SHUTTER[post * 2], sy = SHUTTER[post * 2 + 1] + OFF;
		return String.Format("post %d: setting %d; THEN %d there, NOW %d, %d left; its shutter THEN %.0f high", post, c ? c.setting : -1,
			ThereIn(post, 1), ThereIn(post, 0), AjarKept.LeftIn(AjarDayReturn.POST + post), CZ(sx, sy) - FZ(sx, sy));
	}
	bool ShutterDown(int post) { double sx = SHUTTER[post * 2], sy = SHUTTER[post * 2 + 1] + OFF; return CZ(sx, sy) <= FZ(sx, sy) + 1; }
	// (the depot's niche 56 high since task depot-fence, its plate on the garage's ground storey; the others 80)
	bool ShutterUp(int post) { double sx = SHUTTER[post * 2], sy = SHUTTER[post * 2 + 1] + OFF; return CZ(sx, sy) >= FZ(sx, sy) + (post == 1 ? 55 : 79); }
	// USE on post p's handle THEN (real: posed before it, the key pressed), and the shutter's time
	void Work(Actor mo, int post)
	{
		if (S()) Put(mo, HANDLE[post * 3], HANDLE[post * 3 + 1] + OFF, HANDLE[post * 3 + 2]);
		if (S()) Use(mo, HANDLE[post * 3 + 2]);
		if (S()) Wait(90);
	}
	// take what lies before (x, y) at time t: posed 34 out from the stop's wall, pushed into it (real movement)
	int healthBefore;
	void TakeAt(Actor mo, double y, int t)
	{
		if (S()) { mo.A_SetHealth(30); healthBefore = mo.health; Put(mo, 190, y + t * OFF, 0); }
		if (S()) Push(mo, 0, 24);
		if (S()) Wait(4);
	}
	// (the square's medikit NOW that lay at (160, -280), before the stop's post, is moved off in the map: the takes
	// below get the post's things only, and the health checks would fail on a stray one)
	void Posts(Actor mo)
	{
		if (S()) { NoAmbush(); Next(); }
		if (S()) Wait(3);
		if (S())
		{
			for (int p = 0; p < 3; p++)
			{
				Check(String.Format("post%dThingsThenAtStart", p), ThereIn(p, 1) == 4 && ThereIn(p, 0) == 0, PostInfo(p));
				Check(String.Format("post%dShutterUpAtStart", p), ShutterUp(p), PostInfo(p));
			}
			Next();
		}
		// the stop's post put away: NOW and not THEN
		if (S())
		{
			postPic = LeverPic(AjarDayReturn.POST);
			Check("noCauseSoundAtStart", th.CauseSounds() == 0, String.Format("%d cause sounds", th.CauseSounds()));
			Check("post0HandleDownAtStart", postPic != "" && !Thrown(AjarDayReturn.POST) && TexMan.CheckForTexture(postPic .. "U", TexMan.Type_Any).IsValid(), postPic);
			Mark();
			Next();
		}
		Work(mo, 0);
		if (S())
		{
			Check("post0PutAway", ThereIn(0, 1) == 0 && ThereIn(0, 0) == 4 && ShutterDown(0), PostInfo(0));
			Check("saidPutAway", Said("The first aid was put away.\nForty years on, it is still there."), h.said);
			// heard THEN: the click, the shutter closing and landing, once each (NOW's stub does not move)
			int P = AjarDayReturn.POST;
			Check("post0Clicks", Heard(P, SND_CLICK, 1) == 1, HeardSince());
			Check("post0ClosesHeardThen", Heard(P, SND_CLOSE, 1) == 1 && Heard(P, SND_THUD, 1) == 1, HeardSince());
			Check("post0NothingElse", th.HeardOf(0, -1, -1, heardFrom) == 3, HeardSince());
			Check("post0HandleThrown", HandleAt(P, true, postPic), LeverPic(P));
			Next();
		}
		// behind the shutter THEN nothing is to be had
		TakeAt(mo, -288, 1);
		if (S()) { Check("nothingThroughTheShutterThen", mo.health == healthBefore && AjarKept.LeftIn(AjarDayReturn.POST) == 4, String.Format("health %d, was %d; ", mo.health, healthBefore) .. PostInfo(0)); Next(); }
		// taken NOW (the medikit at the handle's end: the player at the niche's end, touching it alone)
		TakeAt(mo, -336, 0);
		if (S())
		{
			let k = KeptAt(240, -308);
			Check("takenNow", k && k.gone && k.takenAt == 0 && mo.health == healthBefore + 25, String.Format("health %d, was %d; ", mo.health, healthBefore) .. PostInfo(0));
			Check("takenNowGoneThenToo", k && !k.thenOne && !k.nowOne, PostInfo(0));
			Next();
		}
		// opened again: THEN what is left, and not what was taken NOW
		if (S()) { Mark(); Next(); }
		Work(mo, 0);
		if (S())
		{
			Check("post0LeftOutAgain", ThereIn(0, 1) == 3 && ThereIn(0, 0) == 0 && ShutterUp(0), PostInfo(0));
			Check("saidLeftOut", Said("The first aid was left out.\nForty years on, nothing is left of it."), h.said);
			int P = AjarDayReturn.POST;
			Check("post0OpensHeardThen", Heard(P, SND_CLICK, 1) == 1 && Heard(P, SND_OPEN, 1) == 1 && th.HeardOf(0, -1, -1, heardFrom) == 2, HeardSince());
			Check("post0HandleDownAgain", HandleAt(P, false, postPic), LeverPic(P));
			Next();
		}
		// taken THEN (the stimpack at the far end)
		TakeAt(mo, -240, 1);
		if (S())
		{
			let k = KeptAt(240, -266);
			Check("takenThen", k && k.gone && k.takenAt == 1 && mo.health == healthBefore + 10, String.Format("health %d, was %d; ", mo.health, healthBefore) .. PostInfo(0));
			Next();
		}
		// put away again: NOW the two left, not the one taken THEN
		Work(mo, 0);
		if (S())
		{
			let k = KeptAt(240, -266);
			Check("takenThenGoneNow", k && k.gone && !k.nowOne && ThereIn(0, 0) == 2 && ThereIn(0, 1) == 0, PostInfo(0));
			Next();
		}
		// the two left taken NOW, the post opened: it is empty
		TakeAt(mo, -287, 0);
		if (S()) { Check("bothTakenNow", AjarKept.LeftIn(AjarDayReturn.POST) == 0 && mo.health == healthBefore + 35, String.Format("health %d, was %d; ", mo.health, healthBefore) .. PostInfo(0)); Next(); }
		Work(mo, 0);
		if (S()) { Check("saidPostEmpty", Said("The post is empty."), h.said); Next(); }
		// the depot's post and the other stop's, by their handles: put away and left out again
		for (int p = 1; p < 3; p++)
		{
			Work(mo, p);
			if (S())
			{
				Check(String.Format("post%dPutAway", p), ThereIn(p, 1) == 0 && ThereIn(p, 0) == 4 && ShutterDown(p), PostInfo(p));
				Check(String.Format("post%dSaidPutAway", p), Said("put away"), h.said);
				Next();
			}
			Work(mo, p);
			if (S()) { Check(String.Format("post%dLeftOut", p), ThereIn(p, 1) == 4 && ThereIn(p, 0) == 0 && ShutterUp(p), PostInfo(p)); Next(); }
		}
		// NOW a handle is dead
		if (S()) { Put(mo, HANDLE[0], HANDLE[1], HANDLE[2]); Mark(); }
		if (S()) Use(mo, HANDLE[2]);
		if (S()) Wait(20);
		if (S())
		{
			Check("handleDeadNow", Cause(AjarDayReturn.POST).setting == 0, PostInfo(0));
			Check("deadHandleSilentNow", th.HeardOf(0, -1, -1, heardFrom) == 0, HeardSince());
			Next();
		}
		if (S()) Done();
	}

	// === MODE=12: MAP28's last part's views (map28depottest.zs Views12: MAP28 MODE 12) posed here THEN, by day, for the
	// pairs (tools/smoke_MAP22_12.cfg: as MODE 3's, a screenshot every 70 tics, two a view)
	void Views28(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V(mo, "THEN (by day), the wicket's foot under the DEPOT porch, toward the bus", 464, OFF + 396, 225);
		V(mo, "THEN (by day), the lane west, from its east end", 524, OFF + 320, 180);
		V(mo, "THEN (by day), the lane east, from its west end", -576, OFF + 320, 0);
		V(mo, "THEN (by day), round the bus's east end, toward the square", 524, OFF + 232, 270);
		V(mo, "THEN (by day), round the bus's west end, toward the square", -526, OFF + 232, 270);
		V(mo, "THEN (by day), the square from the bus, toward the kiosk", 64, OFF - 38, 235);
		V(mo, "THEN (by day), the square from the bus, toward the museum and the shelter", -176, OFF - 38, 300);
		V(mo, "THEN (by day), door 4 close: its plate and the door in it", 64, OFF - 108, 90, -12);
		V(mo, "THEN (by day), door 5's blind close", 240, OFF - 104, 115, -4);
		V(mo, "THEN (by day), the shelter: the timetable and the brass door", 384, OFF - 100, 270);
		V(mo, "THEN (by day), the stop's post and its clock", 124, OFF - 148, 315, -6);
		V(mo, "THEN (by day), the kiosk's front and its paper", -352, OFF - 536, 270, -4);
		V(mo, "THEN (by day), the museum's door", -420, OFF - 368, 180);
		V(mo, "THEN (by day), the stair from its landing, down to the brass door", 368, OFF - 296, 90, 12);
		V(mo, "THEN (by day), the night room from its west end", 330, OFF - 432, 0);
		V(mo, "THEN (by day), the night room from its east end", 596, OFF - 432, 180);
		V(mo, "THEN (by day), the route board", 440, OFF - 128, 0);
		if (S()) Done();
	}

	// === MODE=14: the gate in the square's south side (PLAN.md, "MAP22: the town THEN behind the square's gate";
	// tools/map_dayreturn.py, THE GATE AND THE HIGH STREET; tools/smoke_MAP22_14.cfg shoots every 70 tics from tic 85).
	// First the views, THEN and the same spots NOW, each posed for 140 tics (two shots, the later kept), Vadim's view
	// first: from before door 4 toward the gate, as his picture of MAP29's square by day looks at its gate. Then, by
	// real movement, the gate holds a walk at it at both times (straight on and at a slant into either end), THEN also
	// with RED in the hand, and USE at it does nothing. Then the turn (the clocked door in 124) with the player posed
	// THEN behind the gate in the forecourt and seen: from the turn on, every tic, no monster comes south of the gate's
	// line (GateWatch), while the square's companies come to it.
	const GATE_MID = 112;      // the gate's middle (x 48..176)
	const GATE_LINE = -640;    // the square's south side; the bars at -656, the passage between
	bool watching;
	double gateDeepest;        // the furthest south (NOW's y) a monster came in the street's x, after the turn
	string gateDeepWho;
	int gateMost, gateSeen;    // the most monsters at once within 128 of the gate; how many ever came there
	Array<Actor> gateCame;
	string said14;
	void GateWatch()
	{
		int near = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			bool then = InThen(a);
			double y = a.pos.y - (then ? OFF : 0);
			if (a.pos.x < -330 || a.pos.x > 420 || y > -400 || y < -2100) continue;
			if (y < gateDeepest)
			{
				gateDeepest = y;
				gateDeepWho = String.Format("a %s at (%.1f,%.1f) %s, t=%d", a.GetClassName(), a.pos.x, y, then ? "THEN" : "NOW", tic);
			}
			if (then && y < GATE_LINE + 128 && abs(a.pos.x - GATE_MID) < 128)
			{
				near++;
				if (gateCame.Find(a) == gateCame.Size()) gateCame.Push(a);
			}
		}
		gateMost = max(gateMost, near);
		gateSeen = gateCame.Size();
	}
	// each view held 210 tics (V's 140 and 70 more), so that of the cfg's shots every 70 the third of each is in it
	void V14(Actor mo, bool then, string what, double x, double y, double ang, double pitch = 0)
	{
		V(mo, (then ? "THEN " : "NOW ") .. what, x, y + (then ? OFF : 0), ang, pitch);
		if (S()) Wait(70);
	}
	void Views14(Actor mo, bool then)
	{
		V14(mo, then, "Vadim's view: from before door 4 toward the gate, as his picture of MAP29's square", 112, -120, 270);
		V14(mo, then, "from the square's middle toward the gate", 0, -330, 289);
		V14(mo, then, "close to the gate, looking up through it", 112, -600, 270, -30);
		V14(mo, then, "the gate close, straight on", 112, -540, 270, -6);
		V14(mo, then, "at a slant, from before the first-aid post by the shelter", 214, -260, 252);
		V14(mo, then, "from the west, by the museum's door", -470, -470, 343);
		V14(mo, then, "from door 4 of the bus", 64, -24, 274);
		V14(mo, then, "from the east pocket past the bus's end", 520, 60, 240);
		V14(mo, then, "from the west pocket past the bus's end", -520, 60, 312);
		V14(mo, then, "from the lane's east end", 600, 320, 243);
		V14(mo, then, "from the lane's west end", -600, 320, 306);
		V14(mo, then, "the bus's south face, its route plates", 0, -150, 90);
		V14(mo, then, "the bus's north face, its route plates", 0, 330, 270);
		V14(mo, then, "the shelter's timetable", 480, -90, 270);
	}
	// a walk at the gate from 80 before it, facing `ang`, at x: held at the gate's line
	void HoldAt(Actor mo, bool then, double x, double ang, string what)
	{
		double dy = then ? OFF : 0;
		if (S()) Put(mo, x, dy + GATE_LINE + 80, ang);
		if (S()) Push(mo, ang, 70);
		if (S()) { Check(what, InThen(mo) == then && mo.pos.y >= dy + GATE_LINE - 0.5 && mo.pos.y < dy + GATE_LINE + 40, Where(mo)); Next(); }
	}
	// USE at the gate, facing it from its line: nothing is said, nothing moves, the door carried stays carried
	void UseAtGate(Actor mo, bool then, AjarDoor carrying, string what)
	{
		double dy = then ? OFF : 0;
		if (S()) Put(mo, GATE_MID, dy + GATE_LINE + 2, 270);
		if (S()) { h.said = ""; said14 = Where(mo); Use(mo, 270); }
		if (S()) Wait(35);
		if (S())
		{
			// (the passage under the street's sky at both times: THEN since task map22-square2, NOW since task square-now,
			// 2026-12-13: the gateway is the same piers with no lintel in every map at every time)
			bool still = abs(FZ(GATE_MID, dy - 648)) < 0.5 && abs(CZ(GATE_MID, dy - 648) - 512) < 0.5;
			bool held = carrying ? h.carried == carrying && carrying.carried && !carrying.frame : !h.carried;
			Check(what, h.said == "" && still && held && mo.pos.y >= dy + GATE_LINE - 0.5, String.Format("said \"%s\"; the passage %.0f..%.0f; carried %s; before %s, now %s", h.said, FZ(GATE_MID, dy - 648), CZ(GATE_MID, dy - 648), h.carried ? h.carried.Label() : "-", said14, Where(mo)));
			Next();
		}
	}
	void Gate14(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		Views14(mo, true);
		Views14(mo, false);
		if (S()) { mo.bInvisible = false; Next(); }
		// the walk, at both times, empty-handed
		HoldAt(mo, true, GATE_MID, 270, "gateHoldsAWalkThen");
		HoldAt(mo, true, 64, 250, "gateHoldsAWalkAtItsWestEndThen");
		HoldAt(mo, true, 150, 280, "gateHoldsAWalkAtItsEastEndThen");      // (the square's lamp at (192, -608))
		UseAtGate(mo, true, null, "useAtTheGateDoesNothingThen");
		HoldAt(mo, false, GATE_MID, 270, "walledUpGatewayHoldsAWalkNow");
		HoldAt(mo, false, 64, 250, "walledUpGatewayHoldsAtItsWestEndNow");
		HoldAt(mo, false, 150, 280, "walledUpGatewayHoldsAtItsEastEndNow");
		UseAtGate(mo, false, null, "useAtTheWalledUpGatewayDoesNothingNow");
		// with RED in the hand (down from 121), THEN; then RED back in 121
		if (S()) Put(mo, -192, OFF - 24, 90);
		if (S()) Use(mo, 90);
		if (S()) { Check("tookRedForTheGate", h.carried == red, h.said); Next(); }
		HoldAt(mo, true, GATE_MID, 270, "gateHoldsAWalkWithADoorThen");
		HoldAt(mo, true, 64, 250, "gateHoldsAWalkWithADoorAtItsWestEndThen");
		UseAtGate(mo, true, red, "useAtTheGateWithADoorDoesNothingThen");
		if (S()) Put(mo, -192, OFF - 24, 90);
		if (S()) Use(mo, 90);
		if (S()) { Check("redBackIn121", F(121).door == red && !h.carried, h.said); Next(); }
		if (S()) Wait(35);
		// the turn: the clocked door from the fitters' trial frame into 124
		if (S()) Put(mo, -192, OFF + 1064, 90);         // (from the fitters' trial frame)
		if (S()) Use(mo, 90);
		if (S()) { Check("tookClockedForTheTurn", h.carried == clocked, h.said); h.keepAmbushers = true; Next(); }   // they stay and come, as in play
		if (S()) Put(mo, 64, OFF - 120, 90);
		if (S()) Go(mo, 64, OFF - 28);
		if (S()) Use(mo, 90);
		if (S()) Wait(10);
		if (S())
		{
			Check("turnedForTheGate", DR().turned && F(124).door == clocked, h.said);
			gateDeepest = 0;
			watching = true;
			Next();
		}
		// the player behind the gate, in the forecourt THEN, seen, facing it: the square's companies come to it
		if (S()) { Put(mo, GATE_MID, OFF - 760, 90); mo.player.cheats &= ~CF_NOTARGET; }
		if (S()) Wait(1575);
		if (S())
		{
			Check("noMonsterSouthOfTheGate", gateDeepest >= GATE_LINE - 0.5, gateDeepWho != "" ? "the furthest south: " .. gateDeepWho : "none came near");
			Check("theCompaniesCameToTheGate", gateSeen > 0, String.Format("%d came within 128 of it, %d at once at the most; %d alive THEN", gateSeen, gateMost, MonstersThen()));
			Info(String.Format("the furthest south a monster came: %s", gateDeepWho != "" ? gateDeepWho : "-"));
			Check("playerStillBehindTheGate", InThen(mo) && mo.pos.y < OFF + GATE_LINE - 16 - 0.5 && mo.pos.y > OFF - 2100, Where(mo));
			Next();
		}
		if (S()) Done();
	}

	// === MODE=15: the houses round the square THEN, the bus a block; the cellar's stock (task map22-square2,
	// 2026-12-13; tools/map_dayreturn.py, HOUSES ROUND THE SQUARE THEN; tools/smoke_MAP22_15.cfg shoots every 70 tics
	// from tic 85, each view held 210 tics as MODE 14's: view n is the (3n + 3)th shot, counted from 1). First the views
	// THEN (his standpoint by the gate, the square's middle facing each side, the lane over the bus and along it, the
	// pockets, the bus's doors close, the gate, the depot's side of the lane, from inside the depot's yard, the museum's
	// cellar from where he stood), then a few NOW (nothing changed there). Then, by real movement THEN, the cellar's
	// stock: the three things on the crates' tops, each taken by walking into its crate from the floor
	Inventory StockAt(double x, double y, Name cls)
	{
		let it = ThinkerIterator.Create(cls);
		Inventory a;
		while (a = Inventory(it.Next())) if (!a.owner && (a.pos.xy - (x, y + OFF)).Length() < 2) return a;
		return null;
	}
	int stockBefore;
	// walk into the crate from (sx, sy), facing ang, for the thing at (x, y): `what` (Health or an ammo) goes up and the
	// thing is gone
	void TakeStock(Actor mo, double x, double y, double sx, double sy, double ang, Name cls, Name what, string check)
	{
		if (S()) { Put(mo, sx, sy + OFF, ang); stockBefore = what == 'Health' ? mo.health : mo.CountInv(what); }
		if (S()) Push(mo, ang, 35);
		if (S())
		{
			int now = what == 'Health' ? mo.health : mo.CountInv(what);
			Check(check, now > stockBefore && !StockAt(x, y, cls), String.Format("%s %d before, %d now; %s", what, stockBefore, now, Where(mo)));
			Next();
		}
	}
	void Houses15(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V14(mo, true, "his standpoint: the square's east part, facing the gate (his picture of 2026-12-13)", 190, -470, 250, 0);
		V14(mo, true, "the square's middle facing south: the kiosk's side, the gate, the street over it", -100, -330, 270);
		V14(mo, true, "the square's middle facing west: the museum's side", -100, -330, 180);
		V14(mo, true, "the square's middle facing east: the first-aid post, the shelter, the east house", -100, -330, 0);
		V14(mo, true, "the square's middle facing north: the bus, the houses behind it over its roof", -100, -330, 90);
		V14(mo, true, "the lane's middle facing south over the bus", 0, 400, 270);
		V14(mo, true, "the lane from its west end, facing east", -600, 320, 0);
		V14(mo, true, "the lane from its east end, facing west", 600, 320, 180);
		V14(mo, true, "the west pocket facing south", -520, 170, 270);
		V14(mo, true, "the west pocket facing north into the lane", -520, -30, 90);
		V14(mo, true, "the east pocket facing south: the shelter's arcade", 520, 170, 270);
		V14(mo, true, "the east pocket facing north into the lane", 520, -30, 90);
		V14(mo, true, "door 2 close: RED in 121, its plate, the head over it", -192, -70, 90, -8);
		V14(mo, true, "doors 4 and 5 close from the south-east: door 4's blank plate, 5's doorway", 260, -60, 140, -8);
		V14(mo, true, "door 6 close: the brass frame 123", 320, -70, 90, -8);
		V14(mo, true, "doors 7 and 8 from the lane", 0, 330, 270, -6);
		V14(mo, true, "the gate close: through the bars and over them down the street", 112, -580, 270, -12);
		V14(mo, true, "the gate from the west along the square's south side, past the kiosk", -80, -590, 345);
		V14(mo, true, "the gate's east pier and the east house's corner", 120, -560, 300);
		V14(mo, true, "the lane's north side, the depot's range: facing north", -100, 300, 90, -10);
		V14(mo, true, "the depot's porch and wicket, its gate's leaf", 280, 330, 60, -6);
		V14(mo, true, "the bus's west end square-on from the west pocket's far side", -628, 72, 0);
		V14(mo, true, "the bus's east end square-on from the east pocket's far side", 628, 72, 180);
		V14(mo, true, "the depot's range from the square's south side over the bus", -100, -560, 90, -8);
		V14(mo, true, "inside the depot's yard, toward the square over its south wall", 0, 760, 270, -12);
		V14(mo, true, "the depot's yard from its north end, its south wall's top against the sky", 0, 900, 270, -25);
		V14(mo, true, "the museum's cellar from the bay he drops into: the crates, their stock", -1230, -400, 180);
		V14(mo, true, "the museum's cellar from its south-east, facing north-west", -1300, -520, 125);
		V14(mo, true, "the museum's cellar from its south-west, facing north", -1560, -520, 70);
		V14(mo, true, "the museum's cellar from the foot of its stair: his picture of the room (2026-12-13)", -1528, -124, 320);
		V14(mo, false, "the square's middle facing south (as before)", -100, -330, 270);
		V14(mo, false, "the square's middle facing north (as before)", -100, -330, 90);
		V14(mo, false, "the lane's middle facing south (as before)", 0, 400, 270);
		V14(mo, false, "the museum's cellar from the bay (as before: no stock NOW)", -1230, -400, 180);
		if (S()) { mo.bInvisible = false; Info("views done"); Next(); }
		// the cellar's stock THEN: there on the crates' tops (48 over the floor), each taken from the floor
		if (S())
		{
			let mk = StockAt(-1356, -324, 'Medikit'), sh = StockAt(-1356, -384, 'ShellBox'), bu = StockAt(-1216, -164, 'ClipBox');
			Check("cellarStockThen", mk && sh && bu && abs(mk.pos.z + 80) < 0.5 && abs(sh.pos.z + 80) < 0.5 && abs(bu.pos.z + 80) < 0.5,
				String.Format("medikit %s, shells %s, bullets %s", mk ? String.Format("z %.0f", mk.pos.z) : "none", sh ? String.Format("z %.0f", sh.pos.z) : "none", bu ? String.Format("z %.0f", bu.pos.z) : "none"));
			Check("noCellarStockNow", !StockAt(-1356, -324 - OFF, 'Medikit') && !StockAt(-1356, -384 - OFF, 'ShellBox') && !StockAt(-1216, -164 - OFF, 'ClipBox'));
			mo.A_SetHealth(27);
			Next();
		}
		TakeStock(mo, -1356, -324, -1320, -324, 180, 'Medikit', 'Health', "cellarMedikitTakenFromTheFloor");
		TakeStock(mo, -1356, -384, -1320, -384, 180, 'ShellBox', 'Shell', "cellarShellsTakenFromTheFloor");
		TakeStock(mo, -1216, -164, -1216, -200, 90, 'ClipBox', 'Clip', "cellarBulletsTakenFromTheFloor");
		if (S()) Done();
	}

	// === MODE=16: the square NOW (task square-now, 2026-12-13; PLAN.md, "The square NOW: the same place forty years
	// on"): the views of mode 15 NOW, and with the old bus a block (its door rooms' heads 3D floors, as THEN's) door 8's
	// doorway (3; its line 153 in the 10 at y 128, x -224..-160, its far end 253 in the 20 at y 3184, x -352..-288)
	// both ways: an imp walks through it (moved by TryMove, as any walker), a hitscan (LineAttack) and an imp's
	// fireball pass through it and hit a zombieman standing on the far side (not dormant: a dormant monster takes no
	// damage; not an imp: an imp's fireball does not hurt an imp; the player is not a target, so it stands). The lane's side A (-192, 232) facing south;
	// the other stop's side B (-320, 3080) facing north
	Actor walker, shooter, target, ball;
	Vector3 ballAt;
	int targetHealth;
	Actor Imp(double x, double y, double ang, bool dormant = true, class<Actor> kind = "DoomImp")
	{
		let a = Actor.Spawn(kind, (x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))));
		if (a) { a.angle = ang; a.bDormant = dormant; a.bNoPain = true; a.health = 1000; a.ClearCounters(); }
		return a;
	}
	void Clear16()
	{
		if (walker) walker.Destroy();
		if (shooter) shooter.Destroy();
		if (target) target.Destroy();
		let it = ThinkerIterator.Create("DoomImpBall");
		Actor b;
		Array<Actor> gone;
		while (b = Actor(it.Next())) gone.Push(b);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
	}
	// one way: from (x0, y0) facing ang, the far side's spot (x1, y1); far(y): whether y is on the far side
	void Way16(Actor mo, string way, double x0, double y0, double ang, double x1, double y1, bool fromLane)
	{
		if (S()) { Clear16(); walker = Imp(x0, y0, ang); Next(); }
		if (S())
		{
			First();
			if (walker)
			{
				Vector2 d = (cos(ang) * 4, sin(ang) * 4);
				walker.TryMove(walker.pos.xy + d, 0);
			}
			bool there = walker && (fromLane ? walker.pos.y > 2000 : walker.pos.y < 1000);
			if (there || Age() > 105)
			{
				Check("impWalksThroughDoor8_" .. way, there, walker ? String.Format("the imp at (%.0f,%.0f,%.0f) after %d tics", walker.pos.x, walker.pos.y, walker.pos.z, Age()) : "no imp");
				Next();
			}
		}
		if (S()) { Clear16(); shooter = Imp(x0, y0, ang); target = Imp(x1, y1, ang + 180, false, "ZombieMan"); targetHealth = target ? target.health : 0; Next(); }
		if (S())
		{
			if (shooter) shooter.LineAttack(ang, 2048, 0, 10, 'Hitscan', "BulletPuff");
			Next();
		}
		if (S())
		{
			Check("shotPassesDoor8_" .. way, target && target.health < targetHealth, target ? String.Format("the one beyond: health %d of %d", target.health, targetHealth) : "no target");
			if (target) target.Destroy();   // (the shot woke it: a fresh one, where it stood)
			target = Imp(x1, y1, ang + 180, false, "ZombieMan");
			targetHealth = target ? target.health : 0;
			if (shooter) ball = shooter.SpawnMissileAngle("DoomImpBall", ang, 0);
			if (ball) ballAt = ball.pos;
			Next();
		}
		if (S())
		{
			First();
			if (ball && !ball.InStateSequence(ball.curState, ball.FindState("Death"))) ballAt = ball.pos;
			bool hit = target && target.health < targetHealth;
			if (hit || Age() > 140)
			{
				Check("fireballPassesDoor8_" .. way, hit, target ? String.Format("the one beyond: health %d of %d after %d tics; the fireball last flying at (%.0f,%.0f,%.0f)", target.health, targetHealth, Age(), ballAt.x, ballAt.y, ballAt.z) : "no target");
				Clear16();
				Next();
			}
		}
	}
	void Now16(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V14(mo, false, "the square's east part, facing the gate", 190, -470, 250, 0);
		V14(mo, false, "the square's middle facing south: the kiosk's side, the gate closed by a panel, the street over it", -100, -330, 270);
		V14(mo, false, "the square's middle facing west: the museum's side, its storeys dead and boarded", -100, -330, 180);
		V14(mo, false, "the square's middle facing east: the first-aid post, the shelter, the east house", -100, -330, 0);
		V14(mo, false, "the square's middle facing north: the old bus a block, the depot's range over its roof", -100, -330, 90);
		V14(mo, false, "the lane's middle facing south over the bus", 0, 400, 270);
		V14(mo, false, "the lane from its west end, facing east", -600, 320, 0);
		V14(mo, false, "the lane from its east end, facing west", 600, 320, 180);
		V14(mo, false, "the west pocket facing south", -520, 170, 270);
		V14(mo, false, "the east pocket facing south: the shelter's arcade", 520, 170, 270);
		V14(mo, false, "the gate close: the panel between the weathered piers, the street over it", 112, -580, 270, -12);
		V14(mo, false, "the gate from the west along the square's south side, past the kiosk", -80, -590, 345);
		V14(mo, false, "the lane's north side, the depot's range NOW: facing north", -100, 260, 90, -10);
		V14(mo, false, "the depot's porch, its gate's leaf down", 280, 330, 60, -6);
		V14(mo, false, "the bus's west end square-on from the west pocket's far side", -628, 72, 0);
		V14(mo, false, "the museum's storeys from the square's south-west, looking up", -300, -560, 150, -25);
		V14(mo, false, "door 8 from the lane: its doorway", -192, 260, 270, -4);
		if (S()) { mo.bInvisible = false; Pose(mo, 400, -400, 90); Info("views done"); Next(); }
		Way16(mo, "fromTheLane", -192, 232, 270, -320, 3080, true);
		Way16(mo, "fromTheOtherStop", -320, 3080, 90, -192, 232, false);
		if (S()) Done();
	}

	// === MODE=23: views of the start, the fitters' trial bay at both times (tools/smoke_MAP22_23.cfg; three shots a view)
	void Bay23(Actor mo)
	{
		if (S()) { mo.bInvisible = true; Wait(15); }
		V14(mo, true, "the first view, at the start on the square", -64, -592, 90);
		V14(mo, true, "the yard looking at the open bay", -192, 884, 90, -5);
		V14(mo, true, "the bay THEN from the yard, a little to the west: the bench", -224, 940, 62, 4);
		V14(mo, true, "the trial frame and its tag from under the bay door, NOW through it", -188, 1000, 90, -8);
		V14(mo, true, "the bay THEN from just out of the frame, looking out to the yard", -192, 1072, 270);
		V14(mo, true, "the bench THEN", -196, 1048, 0, 18);
		V14(mo, true, "the trestle THEN", -182, 1020, 160, 18);
		V14(mo, false, "the bay NOW from just out of the frame, looking south at the shut door", -192, 1072, 270);
		V14(mo, false, "the bay NOW: the frame, the day THEN through it", -188, 1018, 90);
		V14(mo, false, "the bay NOW from before the frame, up at the roof", -192, 1076, 285, -50);
		V14(mo, false, "the bench NOW", -196, 1048, 0, 18);
		V14(mo, false, "the trestle NOW", -182, 1020, 160, 18);
		V14(mo, true, "the yard's north side from YELLOW's canopy", 0, 640, 110, -5);
		V14(mo, true, "the stand, empty", 110, 944, 3, 8);
		V14(mo, false, "the yard looking at the shut bay door", -192, 884, 90, -5);
		// the turn, the player put into the bay THEN in the same tic: the bay door waits for him; out, it comes down
		if (S()) Put(mo, -192, OFF + 1064, 90);
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S()) Put(mo, 64, OFF - 24, 90);
		if (S()) Use(mo, 90);
		if (S()) Put(mo, -192, OFF + 1040, 270);
		if (S()) Wait(70);
		if (S()) { Check("bayDoorWaitsWhileHeIsInTheBay", DR().turned && BayGap() > 100 && DR().bayState == 0 && DR().bayHeld > 60, BayInfo()); Next(); }
		if (S()) Put(mo, -192, OFF + 920, 90);
		if (S()) Wait(18);
		if (S()) { Check("bayDoorComingDown", DR().bayState == 1 && BayGap() > 8 && BayGap() < 100, BayInfo()); Next(); }
		if (S()) Wait(50);
		if (S()) { Check("bayDoorDownOnceHeIsOut", BayShut() && DR().bayState == 2, BayInfo()); Next(); }
		if (S()) { Info(String.Format("after the turn's views from tic %d", tic)); Next(); }
		V14(mo, true, "after the turn: the bay door down, its two neighbours", -192, 884, 90, -5);
		V14(mo, true, "after the turn: the yard's north side from YELLOW's canopy", 0, 640, 110, -5);
		if (S()) { mo.bInvisible = false; Info("views done"); Next(); }
		if (S()) Done();
	}

	// === MODE=26: PINK's room over the depot and the fire stair (tools/pinkroom22.py; PLAN.md, "MAP22: PINK's room over
	// the depot, finished") ===============================================================================	// The views first (V14: a view every 210 tics; tools/smoke_MAP22_26.cfg), the stair set and snapped for them; then
	// THEN on foot in by the garage's doorway and up inside, the catch, down the stair and up it; NOW up the stair to the
	// room, its secret, its dead ends, out by the hole; NOW with the stair up, runs at it that must not get him up
	const STAIR = 2215;
	int secrets26;
	bool InRoom26(Actor mo, int t) { double y = mo.pos.y - t * OFF; return mo.pos.x > 96 && mo.pos.x < 416 && y > 1072 && y < 1328 && mo.pos.z > 143; }
	bool InHole26(Actor mo, int t) { double y = mo.pos.y - t * OFF; return mo.pos.x > 224 && mo.pos.x < 288 && y > 992 && y < 1072 && abs(mo.pos.z - 144) < 1; }
	bool StairAt(int t, int up) { for (int i = 0; i < 3; i++) if (abs(AjarFireStair.TreadTop(i, t) - (up ? 160 - 6 * i : 72 + 24 * i)) > 0.1) return false; return true; }
	string StairInfo()
	{
		string a = "treads THEN, NOW:";
		for (int t = 1; t >= 0; t--) for (int i = 0; i < 3; i++) a = a .. String.Format(" %.1f", AjarFireStair.TreadTop(i, t));
		return a .. String.Format("; cause %d, arrived %d, held %d", Cause(STAIR).setting, Cause(STAIR).arrived, Cause(STAIR).held);
	}
	void AtZ(Actor mo, string what, double z) { if (S()) { Check(what, abs(mo.pos.z - z) < 1, Where(mo) .. "; " .. StairInfo()); Next(); } }
	void Set26(int n) { if (S()) { h.said = ""; SetNow(STAIR, n); Next(); } }
	void RunAt(Actor mo, string what, double x, double y, double ang)      // NOW, 80 tics of running: he stays on the ground
	{
		if (S()) Put(mo, x, y, ang);
		if (S()) Push(mo, ang, 80);
		if (S()) { Check("stairUp_" .. what, mo.pos.z < 49 && !InRoom26(mo, 0) && !InHole26(mo, 0), Where(mo)); Next(); }
	}
	void Stair26(Actor mo)
	{
		if (S()) { NoAmbush(); mo.bInvisible = true; Wait(15); }
		V14(mo, true, "the yard from YELLOW's far side, the stair up", 0, 560, 75, -4);
		V14(mo, false, "the yard from YELLOW's far side, the stair up", 0, 560, 75, -4);
		V14(mo, true, "the yard from the bus gate, the stair up", 192, 560, 102, -4);
		V14(mo, false, "the yard from the bus gate, the stair up", 192, 560, 102, -4);
		V14(mo, true, "the stair from near, the stair up", 30, 850, 42, -6);
		V14(mo, false, "the stair from near, the stair up", 30, 850, 42, -6);
		V14(mo, true, "the garage's doorway", -88, 830, 90, -4);
		V14(mo, true, "the room from its doorway", 112, 1130, 12, 4);
		V14(mo, true, "the room to the south-west", 390, 1270, 215, 4);
		V14(mo, true, "the stairwell from its foot", -96, 1060, 40, -14);
		V14(mo, true, "the stairwell from its head", 70, 1130, 190, 14);
		V14(mo, true, "the counter, the rack behind it", 260, 1160, 115, 2);
		V14(mo, false, "the room NOW, its west wall", 300, 1160, 175, 0);
		V14(mo, true, "the first-aid post, the stair up", 380, 740, 350, -4);
		V14(mo, false, "the first-aid post NOW, the stair up", 380, 740, 350, -4);
		V14(mo, true, "the yard from the first-aid post, the stair up", 480, 700, 140, -6);
		V14(mo, true, "the hole and its catch", 270, 1100, 250, 2);
		V14(mo, false, "the hole and its catch", 270, 1100, 250, 2);
		Set26(1);
		V14(mo, true, "the yard from YELLOW's far side, the stair down", 0, 560, 75, -4);
		V14(mo, false, "the yard from YELLOW's far side, the stair down", 0, 560, 75, -4);
		V14(mo, true, "the yard from the bus gate, the stair down", 192, 560, 102, -4);
		V14(mo, false, "the yard from the bus gate, the stair down", 192, 560, 102, -4);
		V14(mo, true, "the stair from near, the stair down", 30, 850, 42, -6);
		V14(mo, false, "the stair from near, the stair down", 30, 850, 42, -6);
		V14(mo, false, "the stair down, from between the buses", 40, 740, 66, 2);
		V14(mo, true, "the first-aid post, the stair down", 480, 960, 262, -4);
		Set26(0);
		if (S()) { mo.bInvisible = false; Info("views done"); Next(); }

		// GREEN's far side, door 3 of the bus, at both times: a wall
		for (int t = 1; t >= 0; t--)
		{
			if (S()) Put(mo, -64, t * OFF - 60, 90);
			if (S()) Push(mo, 90, 120);
			if (S()) { Check(t ? "greensFarSideShutThen" : "greensFarSideShutNow", InThen(mo) == (t == 1) && mo.pos.y - t * OFF < 24, Where(mo)); Next(); }
		}
		// THEN, up inside the garage
		if (S())
		{
			Check("fiveSecrets", level.total_secrets == 5, String.Format("%d", level.total_secrets));
			Check("stairFoundUp", StairAt(1, 1) && StairAt(0, 1), StairInfo());
			secrets26 = level.found_secrets;
			Next();
		}
		if (S()) Put(mo, -88, OFF + 860, 90);
		if (S()) Go(mo, -88, OFF + 1050);
		AtZ(mo, "thenInByTheDoorway", 48);
		if (S()) Go(mo, -80, OFF + 1120);
		if (S()) Go(mo, 64, OFF + 1120);
		AtZ(mo, "thenUpTheInsideStair", 144);
		if (S()) Go(mo, 140, OFF + 1140);
		if (S()) { Check("thenInTheRoom", InRoom26(mo, 1) && level.found_secrets == secrets26, Where(mo)); Next(); }
		// the catch
		if (S()) Go(mo, 256, OFF + 1100);
		if (S()) Go(mo, 256, OFF + 1032);
		if (S()) { h.said = ""; Mark(); Next(); }
		if (S()) Use(mo, 180);
		if (S()) Wait(100);
		if (S())
		{
			Check("catchLetsItDown", StairAt(1, 0) && StairAt(0, 0), StairInfo());
			Check("saidStairDown", Said("The fire stair was left down.\nForty years on, it is still down."), h.said);
			Check("stairHeard", Heard(STAIR, 3, 1) == 1 && Heard(STAIR, 4, 1) == 1 && Heard(STAIR, 3, 0) == 1 && Heard(STAIR, 4, 0) == 1, HeardSince());
			Next();
		}
		// THEN down the stair, up it again
		if (S()) Go(mo, 256, OFF + 960);
		AtZ(mo, "thenOnTheLanding", 144);
		if (S()) Go(mo, 96, OFF + 960);             // (over the treads one by one: a body stands on the highest under it)
		if (S()) Go(mo, 96, OFF + 860);
		AtZ(mo, "thenInTheYard", 48);
		if (S()) Go(mo, 96, OFF + 960);
		if (S()) Go(mo, 256, OFF + 960);
		if (S()) Go(mo, 256, OFF + 1032);
		if (S()) { Check("thenUpTheStair", InHole26(mo, 1), Where(mo)); Next(); }

		// NOW, the stair as he left it
		if (S()) Put(mo, 96, 760, 90);
		if (S()) Go(mo, 96, 860);
		if (S()) Go(mo, 96, 960);
		if (S()) Go(mo, 256, 960);
		if (S()) Go(mo, 256, 1032);
		if (S()) { Check("nowUpTheStair", InHole26(mo, 0) && level.found_secrets == secrets26, Where(mo)); Next(); }
		if (S()) Use(mo, 180);
		if (S()) Wait(20);
		if (S()) { Check("catchDeadNow", Cause(STAIR).setting == 1 && StairAt(0, 0), StairInfo()); Next(); }
		if (S()) Go(mo, 256, 1110);
		if (S()) Go(mo, 256, 1200);
		if (S()) { Check("nowTheSecret", InRoom26(mo, 0) && level.found_secrets == secrets26 + 1, String.Format("%d of %d; ", level.found_secrets, level.total_secrets) .. Where(mo)); Next(); }
		if (S()) Go(mo, 130, 1200);
		if (S()) Use(mo, 180);
		if (S()) Push(mo, 180, 40);
		if (S()) { Check("pinksFarSideShut", !InThen(mo) && mo.pos.x > 80 && abs(mo.pos.z - 144) < 1 && !h.carried, Where(mo)); Next(); }
		if (S()) Go(mo, 130, 1138);                      // (clear of the candelabra)
		if (S()) Push(mo, 180, 40);
		if (S()) { Check("filledDoorwayShut", !InThen(mo) && mo.pos.x > 80 && abs(mo.pos.z - 144) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 256, 1200);
		if (S()) Go(mo, 385, 1200);
		if (S()) Use(mo, 0);
		if (S()) Push(mo, 0, 40);
		if (S()) { Check("brassFrameShut", !InThen(mo) && mo.pos.x < 432 && !h.carried, Where(mo)); Next(); }
		// the stair drawn up while he is in the room: out by the hole, down into the yard
		if (S()) { SetNow(STAIR, 0, false); Next(); }
		if (S()) Wait(100);
		if (S()) { Check("stairUpAgain", StairAt(0, 1) && StairAt(1, 1), StairInfo()); Next(); }
		if (S()) Go(mo, 256, 1200);
		if (S()) Go(mo, 256, 1032);
		if (S()) Go(mo, 256, 950);
		AtZ(mo, "nowOutByTheHole", 144);
		if (S()) Go(mo, 400, 960);
		if (S()) Go(mo, 480, 960);
		if (S()) Go(mo, 480, 700);
		AtZ(mo, "nowOutInTheYard", 48);
		RunAt(mo, "fromTheYard", 96, 640, 90);
		RunAt(mo, "fromTheYardSlanting", -20, 860, 40);
		RunAt(mo, "fromTheBenchsPlace", 470, 960, 180);
		RunAt(mo, "underThePorchNorth", 256, 950, 90);
		RunAt(mo, "fromThePorchsWestSide", 90, 960, 0);
		// THEN the same, and the inside stair the way back up
		if (S()) Put(mo, 96, OFF + 700, 90);
		if (S()) Push(mo, 90, 80);
		AtZ(mo, "thenStairUpKeepsHimDown", 48);
		// ... and PINK's far side THEN; the shutter in the brass frame
		if (S()) Go(mo, -88, OFF + 860);
		if (S()) Go(mo, -88, OFF + 1050);
		if (S()) Go(mo, -80, OFF + 1120);
		if (S()) Go(mo, 160, OFF + 1120);
		if (S()) Go(mo, 160, OFF + 1200);
		if (S()) Use(mo, 180);
		if (S()) Push(mo, 180, 60);
		if (S()) { Check("pinksFarSideShutThen", InThen(mo) && mo.pos.x > 80 && abs(mo.pos.z - 144) < 1 && !h.carried, Where(mo)); Next(); }
		if (S()) Go(mo, 200, OFF + 1200);
		if (S()) Push(mo, 0, 60);
		if (S()) { Check("brassFrameShutThen", InThen(mo) && mo.pos.x < 432 && !h.carried, Where(mo)); Next(); }
		Untried26(mo);
		if (S()) Done();
	}

	// === MODE=31: PINK's room, what the crew left there (tools/pinkyard22.py, crew_left; the spots: map10test.zs, AjarCrewLeft):
	// each view THEN and NOW; then NOW up the stair and in by the hole, every thing in it taken on foot, out again
	string Room31(Actor mo) { return String.Format("%d lie; %d secrets; ", AjarCrewLeft.Goods(), level.found_secrets) .. Where(mo); }
	void Crew31(Actor mo)
	{
		if (S()) { NoAmbush(); mo.bInvisible = true; secrets26 = level.found_secrets; Next(); }
		if (S()) Put(mo, 120, 1200, 0);                  // (the secret's message, and the start's, gone before the views)
		if (S()) Wait(260);
		for (int k = 0; k < AjarCrewLeft.Views(); k++) for (int t = 1; t >= 0; t--)
		{
			string what; double x, y, ang, pitch;
			[what, x, y, ang, pitch] = AjarCrewLeft.View(k);
			if (S()) { View(mo, (t ? "THEN " : "NOW ") .. what, x, y + t * OFF, ang, pitch); Next(); }
			if (S()) Wait(50);
			if (S()) { level.MakeScreenShot(); Next(); }
			if (S()) Wait(20);
		}
		if (S()) { mo.bInvisible = false; Next(); }
		Set26(1);
		if (S()) Put(mo, 96, 760, 90);
		if (S()) { Check("fourThingsLie", AjarCrewLeft.Goods() == 4, Room31(mo)); Next(); }
		if (S()) Go(mo, 96, 960);
		if (S()) Go(mo, 256, 960);
		if (S()) Go(mo, 256, 1032);
		if (S()) Go(mo, 200, 1140);                      // (past the megasphere, which lies before the hole: taken)
		if (S()) Go(mo, 200, 1200);
		if (S()) { Check("inByTheHoleTheSecret", InRoom26(mo, 0) && AjarCrewLeft.Goods() == 3 && level.found_secrets == secrets26 + 1, Room31(mo)); Next(); }
		if (S()) Go(mo, 272, 1200);
		if (S()) Go(mo, 272, 1288);
		if (S()) Go(mo, 120, 1288);
		if (S()) { Check("theSphereBehindTheCounter", AjarCrewLeft.Goods() == 2 && abs(mo.pos.z - 144) < 1, Room31(mo)); Next(); }
		if (S()) Push(mo, 270, 30);
		if (S()) { Check("counterSolid", mo.pos.y > 1279 && abs(mo.pos.z - 144) < 1, Where(mo)); Next(); }
		if (S()) Push(mo, 90, 30);
		if (S()) { Check("rackSolid", mo.pos.y < 1297, Where(mo)); Next(); }
		if (S()) Go(mo, 272, 1288);
		if (S()) Go(mo, 272, 1240);
		if (S()) Go(mo, 340, 1236);
		if (S()) Go(mo, 352, 1296);
		if (S()) { Check("theCellsOnTheCrate", AjarCrewLeft.Goods() == 1 && abs(mo.pos.z - 168) < 1, Room31(mo)); Next(); }
		if (S()) Go(mo, 344, 1236);
		if (S()) Go(mo, 385, 1200);
		if (S()) Push(mo, 0, 30);
		if (S()) { Check("toTheBrassFrame", mo.pos.x > 395 && abs(mo.pos.z - 144) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 352, 1200);
		if (S()) Go(mo, 340, 1130);
		if (S()) Push(mo, 270, 30);
		if (S()) { Check("lockersSolidTheCellsBeforeThem", AjarCrewLeft.Goods() == 0 && mo.pos.y > 1100, Room31(mo)); Next(); }
		if (S()) Go(mo, 340, 1180);
		if (S()) Go(mo, 256, 1180);
		if (S()) Go(mo, 256, 1112);
		if (S()) { Check("allTaken", AjarCrewLeft.Goods() == 0, Room31(mo)); Next(); }
		if (S()) Go(mo, 256, 1032);
		if (S()) Go(mo, 256, 1032);
		if (S()) { Check("theSecretOnce", level.found_secrets == secrets26 + 1, Room31(mo)); Next(); }
		if (S()) Go(mo, 256, 950);
		if (S()) Go(mo, 96, 960);
		if (S()) Go(mo, 96, 860);
		AtZ(mo, "outAndDownTheStair", 48);
		if (S()) { Done(); CVar.FindCVar("ajar_done").SetInt(1); }
	}

	// Riding the stair, the first-aid post with it down, bodies in its way
	Actor imp26;
	double high26;
	int post26;
	int PostSetting() { return Cause(2212).setting; }
	void SpawnImp26(double x, int t, double z) { imp26 = Actor.Spawn("DoomImp", (x, 960 + t * OFF, z)); imp26.tics = -1; }
	void Untried26(Actor mo)
	{
		// the catch used from the landing, THEN: he is not lifted; the stair goes up beside him
		if (S()) { SetNow(STAIR, 1); Next(); }
		if (S()) Put(mo, 262, OFF + 978, 90);
		if (S()) { mo.SetOrigin((262, OFF + 978, 144), false); Next(); }
		if (S()) Wait(10);
		if (S()) Use(mo, 140);
		if (S()) Wait(100);
		if (S()) { Check("catchFromTheLanding", StairAt(1, Cause(STAIR).setting == 0 ? 1 : 0) && abs(mo.pos.z - 144) < 1, Where(mo) .. "; " .. StairInfo()); Next(); }
		// riding each tread up THEN, then a run off it each way: never over the treads' own height, never in the room
		for (int i = 0; i < 3; i++) for (int k = 0; k < 4; k++)
		{
			if (S()) { SetNow(STAIR, 1); Next(); }
			if (S()) { mo.SetOrigin((96 + 32 * i, OFF + 960, 74 + 24 * i), false); mo.vel = (0, 0, 0); Next(); }
			if (S()) Wait(8);
			if (S()) { SetNow(STAIR, 0, false); high26 = 0; Next(); }
			if (S()) Wait(90);
			if (S()) { Check(String.Format("rodeTread%d_%d", i, k), StairAt(1, 1) && mo.pos.z < 161 && mo.pos.z > 147, Where(mo) .. "; " .. StairInfo()); Next(); }
			if (S()) { high26 = max(high26, mo.pos.z); Push(mo, 90 * k, 60); }
			if (S()) { Check(String.Format("offTread%d_%d", i, k), high26 < 161 && mo.pos.z < 161, Where(mo) .. String.Format("; highest %.0f", high26)); Next(); }
		}
		// THEN the first-aid post (the yard's east wall since 2026-12-25): its handle and its four things, on foot, the
		// stair up and the stair down: two of them each time, what is taken is gone
		for (int up = 1; up >= 0; up--)
		{
			if (S()) { SetNow(STAIR, 1 - up); SetNow(2212, 0); Next(); }
			if (S()) Put(mo, 480, OFF + 640, 90);
			if (S()) Go(mo, 480, OFF + 768);
			if (S()) { post26 = PostSetting(); Use(mo, 0); }
			if (S()) Wait(60);
			if (S()) { Check(up ? "postsHandleStairUp" : "postsHandleStairDown", PostSetting() != post26, Where(mo) .. String.Format("; %d, was %d", PostSetting(), post26)); Next(); }
			if (S()) { SetNow(2212, 0); mo.health = mo.player.health = 20; Next(); }
			if (S()) Go(mo, 480, OFF + (up ? 738 : 661));
			if (S()) Push(mo, 0, 30);
			if (S()) { Check(up ? "firstAidStairUp" : "firstAidStairDown", mo.health == 55 && ThereIn(1, 1) == (up ? 2 : 0), String.Format("health %d; ", mo.health) .. PostInfo(1) .. "; " .. Where(mo)); mo.health = mo.player.health = 100; Next(); }
		}
		// the furniture is solid, and no way is lost by it: behind the counter and out again
		if (S()) Put(mo, 480, OFF + 900, 0);
		if (S()) { mo.SetOrigin((272, OFF + 1200, 144), false); Next(); }
		if (S()) Go(mo, 272, OFF + 1288);
		if (S()) Go(mo, 120, OFF + 1288);
		if (S()) Push(mo, 90, 20);
		if (S()) { Check("behindTheCounter", InRoom26(mo, 1) && mo.pos.y < OFF + 1297 && mo.pos.y > OFF + 1279 && mo.pos.z == 144, Where(mo)); Next(); }
		if (S()) Go(mo, 272, OFF + 1288);
		if (S()) Go(mo, 272, OFF + 1180);
		if (S()) Go(mo, 336, OFF + 1130);
		if (S()) Push(mo, 270, 40);
		if (S()) { Check("lockersSolid", mo.pos.y > OFF + 1100, Where(mo)); Next(); }
		if (S()) Put(mo, 480, OFF + 900, 0);
		// a body under each tread as the stair comes down, then as it goes up; a body on one as it goes up
		for (int t = 1; t >= 0; t--) for (int i = 0; i < 3; i++)
		{
			if (S()) { SetNow(STAIR, 0); Next(); }
			if (S()) { SpawnImp26(96 + 32 * i, t, 48); Next(); }
			if (S()) { SetNow(STAIR, 1, false); Next(); }
			if (S()) Wait(110);
			if (S()) { Check(String.Format("impUnderTread%d_%s", i, t ? "Then" : "Now"), imp26.health == 60 && abs(imp26.pos.z - 48) < 1, StairInfo()); Next(); }
			if (S()) { imp26.SetOrigin((-300, 640 + t * OFF, 48), false); Next(); }
			if (S()) Wait(80);
			if (S()) { Check(String.Format("thenDown%d_%s", i, t ? "Then" : "Now"), StairAt(1, 0) && StairAt(0, 0), StairInfo()); Next(); }
			if (S()) { imp26.SetOrigin((96 + 32 * i, 960 + t * OFF, 72 + 24 * i), false); Next(); }
			if (S()) { SetNow(STAIR, 0, false); Next(); }
			if (S()) Wait(90);
			// (on the third its head would meet the canopy: the stair waits for it)
			if (S()) { Check(String.Format("impOnTread%d_%s", i, t ? "Then" : "Now"), imp26.health == 60 && (i == 2 ? Cause(STAIR).held : StairAt(1, 1) && StairAt(0, 1) && abs(imp26.pos.z - 160) < 1), String.Format("imp z %.1f; ", imp26.pos.z) .. StairInfo()); Next(); }
			if (S()) { imp26.SetOrigin((-300, 640 + t * OFF, 48), false); Next(); }
			if (S()) Wait(50);
			if (S()) { Check(String.Format("thenUp%d_%s", i, t ? "Then" : "Now"), StairAt(1, 1) && StairAt(0, 1), StairInfo()); Next(); }
			if (S()) { imp26.Destroy(); Next(); }
		}
	}

	// === MODE=27: door 3 of the bus, GREEN's far side (there is no GREEN): pushed at for five seconds THEN, then NOW, it is
	// a wall: he stands before it, in his own time (PLAN.md, "MAP22: the bus's door 3 let him through to the other time")
	void Door3(Actor mo)
	{
		if (S()) { NoAmbush(); Wait(5); }
		for (int t = 1; t >= 0; t--)
		{
			if (S()) Put(mo, -64, t * OFF - 60, 90);
			if (S()) Push(mo, 90, 175);
			if (S()) { Check(t ? "door3ShutThen" : "door3ShutNow", InThen(mo) == (t == 1) && abs(mo.pos.x + 64) < 1 && abs(mo.pos.y - t * OFF) < 1, Where(mo)); Next(); }
		}
		if (S()) Done();
	}

	// === MODE=24: the lodgers of 101 and 102 NOW (enemies.zs, AjarLodger.TimesLaw; PLAN.md, "MAP22's lodgers"; as
	// MAP21's MODE=48) =================================================================================================
	AjarLodger lodgerIn[2];    // 0: 101's (door 2), 1: 102's (door 7)
	bool lodgerWasThen[2];
	int lodgersSeen, lodgersThen, lodgerBad, lodgerStirs, monsTotal, monsKilled;
	bool blunder;              // (the test itself put one THEN)
	Vector3 deadAt;
	// the frame's mouth (its line 16 into the room): the middle, and which way the room is
	Vector2 MouthN(AjarFrame f) { Vector2 dir = h.FindLine(f.args[0]).delta.Unit(); return (dir.y, -dir.x); }
	Vector2 MouthMid(AjarFrame f) { Line l = h.FindLine(f.args[0]); return l.v1.p + l.delta / 2 + MouthN(f) * 16; }
	// the player in front of a frame, a door in his hands or what he carries: USE
	void UseAt(Actor mo, int f, AjarDoor d = null)
	{
		if (d) { if (d.frame) h.Unhang(d.frame); h.carried = d; d.carried = true; d.Hide(); }
		Vector2 at = MouthMid(F(f)), p = at + MouthN(F(f)) * 40;
		Pose(mo, p.x, p.y, VectorAngle(at.x - p.x, at.y - p.y));
		PressUse(mo);
	}
	string Kills() { return String.Format("monsters %d (were %d), killed %d (were %d)", level.total_monsters, monsTotal, level.killed_monsters, monsKilled); }
	string LodgerIs(AjarLodger l)
	{
		return l ? String.Format("%d's lodger: inside %d, awake %d, gone %d, hole %d, wait %d, health %d, at %s", l.args[1], l.inside, l.awake,
			l.lawGone, l.hole ? l.hole.args[0] : 0, l.wait, l.health, Where(l)) : "no lodger";
	}
	bool LodgerHome(AjarLodger l)
	{
		return l && l.health > 0 && l.inside && !l.awake && !l.hole && l.bInvisible && !l.bSolid && !l.bShootable && (l.pos.xy - l.SpawnPoint.xy).Length() < 1;
	}
	// before door 2 and door 7 NOW: near enough to wake, with the frame in view
	void Before2(Actor mo) { Pose(mo, -192, -260, 90); }
	void Before7(Actor mo) { Pose(mo, 192, 280, 270); }      // (in front of the lane's bench)
	// until it is out of its own frame NOW (`still`: or was out already, shut out, so with no frame to go back to)
	void LodgerOut(AjarLodger l, string what, bool still = false)
	{
		First();
		bool isOut = l.health > 0 && !l.inside;
		if (!isOut && Age() < 700) return;
		Check(what, isOut && (still || l.hole == F(l.args[1])) && !InThen(l), String.Format("after %d tics, at t=%d; %s", Age(), tic, LodgerIs(l)));
		Next();
	}
	// n tics under an old door: it is not out and does not knock
	void LodgerStaysGone(AjarLodger l, string what, int n)
	{
		if (First()) lodgerStirs = 0;
		if (!LodgerHome(l)) lodgerStirs++;
		if (Age() < n) return;
		Check(what, lodgerStirs == 0 && l.lawGone && F(l.args[1]).door && F(l.args[1]).door.IsOld(), String.Format("%d tics of %d not at home; %s; %s", lodgerStirs, n, OldDoors(), LodgerIs(l)));
		Next();
	}
	void LodgerShot(Actor mo, AjarLodger l) { l.DamageMobj(mo, mo, l.health, 'Hitscan', DMG_FORCED); }

	void Lodgers24(Actor mo)
	{
		if (S())
		{
			let it = ThinkerIterator.Create("AjarLodger");
			AjarLodger l;
			while (l = AjarLodger(it.Next()))
			{
				lodgersSeen++;
				if (InThen(l)) lodgersThen++;
				if (l.args[1] == 101) lodgerIn[0] = l;
				if (l.args[1] == 102) lodgerIn[1] = l;
			}
			monsTotal = level.total_monsters;
			monsKilled = level.killed_monsters;
			Check("twoLodgersNowNoneThen", lodgersSeen == 2 && !lodgersThen && lodgerIn[0] && lodgerIn[1],
				String.Format("%d, %d THEN; %s; %s", lodgersSeen, lodgersThen, LodgerIs(lodgerIn[0]), LodgerIs(lodgerIn[1])));
			Next();
		}
		let two = lodgerIn[0], seven = lodgerIn[1];         // (door 2's, door 7's)
		if (!two || !seven) { if (S()) Done(); return; }
		// all the way: only its own frame, and never two tics running out THEN (walked through a door: home the next)
		for (int i = 0; i < 2; i++)
		{
			let l = lodgerIn[i];
			bool then = l.health > 0 && !l.inside && InThen(l) && !blunder;
			if ((l.hole && l.hole != F(l.args[1])) || (then && lodgerWasThen[i])) lodgerBad++;
			if (then && !lodgerWasThen[i]) Info(String.Format("out THEN by itself at t=%d: %s", tic, LodgerIs(l)));
			lodgerWasThen[i] = then;
		}
		if (S()) Wait(1);          // (the test's first tic comes before the monsters' own first)
		if (S())
		{
			Check("goneAtItsFirstTicUnderOldRed", oldAtFirstTic.IndexOf("RED in 101") >= 0 && OldSelf(101, red, 40, 201) && LodgerHome(two) && two.lawGone, "the first tic: " .. oldAtFirstTic .. "; " .. LodgerIs(two));
			Check("oneFrameEachCountedNotTheSquares", !two.args[2] && !seven.args[2] && two.args[0] == 320 && seven.args[0] == 320 && two.bCountKill && seven.bCountKill && !two.tid && !seven.tid, Kills());
			Before2(mo);
			Next();
		}

		// --- door 2 as he first finds it NOW: old RED in it, and nobody
		if (S()) LodgerStaysGone(two, "notSeenUnderOldRed", 500);

		// --- RED taken down THEN: it is back at home, asleep while he is there; NOW it comes out
		if (S()) { UseAt(mo, 121); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("backAsleepAsOldRedGoes", h.carried == red && !F(121).door && !F(101).door && LodgerHome(two) && !two.lawGone, h.said .. "; old: " .. OldDoors() .. "; " .. LodgerIs(two)); Next(); }
		if (S()) Wait(140);
		if (S()) { Check("asleepWhileHeIsThen", LodgerHome(two) && LodgerHome(seven), LodgerIs(two) .. "; " .. LodgerIs(seven)); Before2(mo); Next(); }
		if (S()) LodgerOut(two, "comesOutOf101");
		if (S()) Wait(35);

		// --- RED hung THEN again while it is out: gone at once, and stays gone
		if (S()) { Check("stillOutBeforeTheOldDoor", !two.inside, LodgerIs(two)); UseAt(mo, 121); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("outAndGoneAsOldRedHangsIn101", F(121).door == red && OldSelf(101, red, 40, 201) && LodgerHome(two) && two.lawGone, h.said .. "; " .. OldDoors() .. "; " .. LodgerIs(two)); Before2(mo); Next(); }
		if (S()) LodgerStaysGone(two, "staysGoneFrom101", 500);

		// --- door 7's: untouched by all that; it comes out of its own frame; put THEN by script it is home at once
		if (S()) { Check("door7sSleptOn", LodgerHome(seven) && !seven.lawGone && !F(102).door, LodgerIs(seven)); Before7(mo); Next(); }
		if (S()) LodgerOut(seven, "comesOutOf102");
		if (S()) Wait(35);
		if (S()) { Check("stillOutBeforeItIsPutThen", !seven.inside, LodgerIs(seven)); blunder = true; seven.SetOrigin((300, OFF + 380, seven.pos.z), false); Next(); }
		if (S()) Wait(1);
		if (S()) { blunder = false; Check("sentHomeFromThen", LodgerHome(seven) && !InThen(seven), LodgerIs(seven)); Next(); }

		// --- the clocked door hung in 122: its other self stands in 102 NOW, no old door. The law does not hold; the
		// frame is shut as any with a door in it. First with the lodger at home ...
		if (S()) { UseAt(mo, 122, clocked); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("clockedIn122NoOldDoorIn102", F(122).door == clocked && F(102).door == shadow && !F(102).door.IsOld() && !seven.lawGone, h.said .. "; " .. LodgerIs(seven)); Before7(mo); lodgerStirs = 0; Next(); }
		if (S())
		{
			First();
			if (!seven.inside || seven.hole) lodgerStirs++;
			if (Age() >= 400) { Check("doesNotComeOutOf102UnderTheClockedDoor", lodgerStirs == 0, String.Format("%d tics of 400 out or knocking; %s", lodgerStirs, LodgerIs(seven))); Next(); }
		}
		if (S()) { UseAt(mo, 122); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("clockedTakenDown", h.carried == clocked && !F(122).door && !F(102).door, h.said .. "; " .. LodgerIs(seven)); Before7(mo); Next(); }
		if (S()) LodgerOut(seven, "outOf102OnceTheClockedDoorIsGone");
		// ... then with the lodger out: the door is in the player's hands still
		if (S()) { UseAt(mo, 122); Next(); }
		if (S()) Wait(3);
		if (S()) { Check("clockedIn122WhileItIsOut", F(122).door == clocked && F(102).door == shadow, h.said .. "; " .. LodgerIs(seven)); Before7(mo); lodgerStirs = 0; Next(); }
		if (S())
		{
			First();
			if (seven.inside) lodgerStirs++;
			if (Age() == 100) seven.DamageMobj(mo, mo, 25, 'Hitscan', DMG_FORCED);      // hurt it would go back in
			if (Age() >= 500) { Check("outItIsShutOutByTheClockedDoor", lodgerStirs == 0, String.Format("%d tics of 500 inside; %s", lodgerStirs, LodgerIs(seven))); Next(); }
		}
		if (S()) { h.Unhang(clocked.frame); h.carried = null; h.Hang(clocked, F(127)); Before7(mo); Next(); }

		// --- every kill can be had: both met and shot; dead they stay, whatever hangs in the frame
		if (S()) LodgerOut(seven, "door7sOutToBeShot", true);
		if (S()) { LodgerShot(mo, seven); UseAt(mo, 121); Next(); }
		if (S()) Wait(1);
		if (S()) { Check("backAsleepOnceMore", h.carried == red && !F(101).door && LodgerHome(two) && !two.lawGone, LodgerIs(two)); Before2(mo); Next(); }
		if (S()) LodgerOut(two, "door2sOutToBeShot");
		if (S()) { LodgerShot(mo, two); Next(); }
		if (S()) Wait(35);
		if (S()) { Check("bothKillsCounted", level.total_monsters == monsTotal && level.killed_monsters == monsKilled + 2, Kills()); deadAt = two.pos; UseAt(mo, 121); Next(); }
		if (S()) Wait(70);
		if (S())
		{
			Check("deadStaysDeadUnderOldRed", OldSelf(101, red, 40, 201) && two.health <= 0 && !two.inside && !two.bInvisible && (two.pos - deadAt).Length() < 1, LodgerIs(two));
			Check("ownFrameAndNowAllAlong", lodgerBad == 0, String.Format("%d tics at another frame or time", lodgerBad));
			Next();
		}
		if (S()) { CVar.FindCVar("ajar_done").SetInt(1); Done(); }
	}

	// === MODE=25: the hotel NOW behind door 1 of the old bus (PLAN.md, "MAP22: the hotel NOW behind door 1") ==========
	const HALL_N = 288;        // MAP02's hall between these two (map_hinges2.HALL)
	const HALL_S = 160;
	const GALLERY_Z = 112;
	bool InHotelNow(Vector2 p) { return p.x > HX - 2100 && p.x < HX + 2400 && p.y > -320 && p.y < 1000; }
	bool GalleryAmbusher(Actor a) { return a.args[1] == 3003 && (a.pos.xy - (HX + 336, OFF + 512)).Length() < 1; }
	void Hotel25Start()
	{
		int zombies, sergeants, imps, others, squares, doors, keys, frames, props;
		string what = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!InHotelNow(a.pos.xy)) continue;
			if (a is "AjarFrame") { frames += a.args[0] != 260; what = what .. String.Format(" frame %d", a.args[0]); }
			if (a is "AjarDoor") { doors += !(a.args[3] == 1); what = what .. String.Format(" door (%d, %d, %d, %d)", a.args[0], a.args[1], a.args[2], a.args[3]); }
			if (a is "Key") keys++;
			if (a is "AjarOldBones") props++;
			if (!a.bIsMonster) continue;
			if (a.tid == AjarDayReturn.SQUARE_TID) squares++;
			if (a.GetClassName() == "ZombieMan") zombies++;
			else if (a.GetClassName() == "ShotgunGuy") sergeants++;
			else if (a.GetClassName() == "DoomImp") imps++;
			else others++;
		}
		Check("hotelCompanyAsMap10s", zombies == 5 && imps == 5 && sergeants == 2 && others == 0, String.Format("%d zombies, %d imps, %d sergeants, %d others", zombies, imps, sergeants, others));
		Check("notTheSquaresCompany", squares == 0);
		Check("noDoorNoKeyNoFrame", doors == 0 && keys == 0 && frames == 0, String.Format("%d doors, %d keys, %d frames but the doorway's;", doors, keys, frames) .. what);
		Check("noFixedBones", props == 0, String.Format("%d", props));
		int portals = 0;
		for (int i = 0; i < level.lines.Size(); i++)
			if (level.lines[i].special == 156 && InHotelNow(level.lines[i].v1.p)) portals++;
		Check("oneWayInOnly", portals == 1, String.Format("%d portal lines in the hotel NOW", portals));
	}
	// the bones lying NOW in the hotel, and the steps on them
	int HotelBones()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarThenCorpse");
		Actor a;
		while (a = Actor(it.Next())) if (InHotelNow(a.pos.xy)) n++;
		it = ThinkerIterator.Create("AjarKennelStep");
		while (a = Actor(it.Next())) if (InHotelNow(a.pos.xy)) n++;
		return n;
	}
	string FlatAt(double x, double y) { return TexMan.GetName(SectorAt(x, y).GetTexture(Sector.floor)); }
	// room 10n's door, `u` its room's west wall in MAP02: USE from the hall, then walked at: into the room, or stopped by it
	void RoomDoor25(Actor mo, int n, double u, bool north, bool opens)
	{
		double x = HX + u + 128, ang = north ? 90 : 270;
		if (S()) Put(mo, x, north ? HALL_N - 24 : HALL_S + 24, ang);
		if (S()) Use(mo, ang);
		if (S()) Wait(40);
		if (S()) Push(mo, ang, 40);
		if (S())
		{
			bool isIn = north ? mo.pos.y > HALL_N + 32 : mo.pos.y < HALL_S - 32;
			Check(String.Format(opens ? "room10%dOpens" : "room10%dNailedUp", n), isIn == opens && !InThen(mo), Where(mo));
			Next();
		}
	}
	void V25(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		if (S()) { Console.MidPrint(smallfont, ""); View(mo, what, x, y, ang, pitch); Next(); }
		if (S()) Wait(50);
		if (S()) { level.MakeScreenShot(); Next(); }
		if (S()) Wait(20);
	}
	Actor baron25;
	Vector2 baronAt;
	void Hotel25(Actor mo)
	{
		if (S())                                               // of what the turn brings only the gallery's baron is to come
		{
			Array<Actor> all;
			let it = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			int kept = 0;
			while (a = Actor(it.Next())) { if (GalleryAmbusher(a)) kept++; else all.Push(a); }
			for (int i = 0; i < all.Size(); i++) all[i].Destroy();
			h.keepAmbushers = true;                            // (a scripted run removes an ambusher as it comes)
			Check("theGallerysBaronToCome", kept == 1, String.Format("%d", kept));
			Next();
		}
		// in by door 1 of the old bus, out again
		if (S()) Put(mo, -320, -64, 90);
		if (S()) Through(mo, 90);
		if (S()) { Check("inByDoor1", InHotelNow(mo.pos.xy) && !InThen(mo) && abs(mo.pos.x - (HX + 256)) < 32 && mo.pos.y > 0 && mo.pos.z == 0, Where(mo)); Next(); }
		if (S()) Go(mo, HX + 256, 100);
		if (S()) Through(mo, 270);
		if (S()) { Check("outByDoor1", abs(mo.pos.x + 320) < 32 && mo.pos.y < 0 && mo.pos.y > -200 && !InThen(mo), Where(mo)); Next(); }
		// the rooms
		RoomDoor25(mo, 1, -352, true, true);
		RoomDoor25(mo, 2, -352, false, true);
		RoomDoor25(mo, 3, -800, true, true);
		RoomDoor25(mo, 4, -800, false, true);
		RoomDoor25(mo, 5, -1248, true, false);
		RoomDoor25(mo, 6, -1248, false, false);
		// frame A's rectangle poured full: its floor whole, walked over; frame B's doorway blind
		if (S()) Put(mo, HX + 384, 236, 90);
		if (S())
		{
			Check("frameAPoured", FlatAt(HX + 384, 343) == "AJ2VF1" && FlatAt(HX + 384, 268) == "AJTRIMF" && FZ(HX + 384, 343) == 0, FlatAt(HX + 384, 343) .. ", its rim " .. FlatAt(HX + 384, 268));
			Next();
		}
		if (S()) Push(mo, 90, 70);
		if (S()) { Check("walkedOverFrameA", mo.pos.y > 420 && mo.pos.z == 0 && !InThen(mo) && InHotelNow(mo.pos.xy), Where(mo)); Next(); }
		if (S()) Put(mo, HX + 128, 540, 90);                    // (put on the gallery: nobody gets there NOW)
		if (S()) Push(mo, 90, 60);
		if (S()) { Check("frameBBlind", mo.pos.y < 600 && mo.pos.z == GALLERY_Z && !InThen(mo) && InHotelNow(mo.pos.xy), Where(mo)); Next(); }
		// the bones: none before the turn; none while the baron THEN lives (the times joined); killed there, his at his twin's place
		if (S()) { Check("noBonesBeforeTheTurn", HotelBones() == 0, String.Format("%d", HotelBones())); Next(); }
		if (S()) Put(mo, -192, OFF + 1064, 90);         // (from the fitters' trial frame)
		if (S()) Use(mo, 90);
		if (S()) Put(mo, 64, OFF - 120, 90);
		if (S()) Go(mo, 64, OFF - 28);
		if (S()) Use(mo, 90);
		if (S()) Wait(3);
		if (S()) { Check("theTurn", DR().turned && F(124).door == clocked, h.said); Next(); }
		if (S()) Put(mo, HX + 256, OFF + 100, 90);
		if (S())
		{
			First();
			if (!baron25)
			{
				let it = ThinkerIterator.Create("BaronOfHell");
				Actor a;
				while (a = Actor(it.Next())) if (a.health > 0 && a.pos.x > HX && a.pos.x < HX + 512 && a.pos.y > OFF) baron25 = a;
			}
			if (baron25) Next();
			else if (Age() > 700) { Check("baronOnTheGalleryThen", false, "none came"); Next(); }
		}
		if (S()) Wait(70);
		if (S())
		{
			Check("baronOnTheGalleryThen", baron25 && baron25.health > 0 && baron25.pos.z == GALLERY_Z, baron25 ? Where(baron25) : "none");
			Check("aliveThenNoBonesNow", HotelBones() == 0 && !StepAt((HX + 336, 512)), String.Format("%d", HotelBones()));
			Next();
		}
		V25(mo, "NOW the gallery from the lobby, the baron THEN not killed: no bones", HX + 256, 180, 76, -14);
		if (S())
		{
			if (baron25) { baronAt = baron25.pos.xy; baron25.DamageMobj(mo, mo, baron25.health + 1000, 'None'); }
			Next();
		}
		if (S()) Wait(35);
		if (S())
		{
			let st = StepAt(baron25.pos.xy - (0, OFF));      // (by its body, which the blow throws)
			Check("killedThenBonesNow", st && st.bones && st.bones.who == baron25 && st.pos.z == GALLERY_Z && HotelBones() == 2, StepInfo(st) .. String.Format("; he died at (%.0f,%.0f), lies at (%.0f,%.0f)", baronAt.x, baronAt.y, baron25.pos.x, baron25.pos.y));
			Next();
		}
		if (S()) Wait(35);
		// the bones open no way: a big one's in the lobby under the gap in the gallery's rail, the highest it gets him
		if (S()) { KillThen(HX + 256, 420); Next(); }
		if (S()) Wait(10);
		if (S()) Put(mo, HX + 256, 340, 90);
		if (S()) Push(mo, 90, 90);
		if (S())
		{
			let st = StepAt((HX + 256, 420));
			Check("lobbyBonesNoWayUp", st && st.bSolid && mo.pos.z == 24 && mo.pos.y < 448, StepInfo(st) .. "; he " .. Where(mo));
			ClearBones();
			Next();
		}
		if (S()) { mo.bInvisible = true; Next(); }
		V25(mo, "NOW door 1 from the square", -320, -150, 90);
		V25(mo, "NOW the old bus from the square: doors 1 and 5 open", -120, -300, 100);
		V25(mo, "NOW the route board: 1 and 5 lit", 440, -130, 0);
		V25(mo, "NOW the lobby from its doorway: frame A's rectangle poured full", HX + 256, 60, 66, 10);
		V25(mo, "NOW frame A's rectangle close", HX + 384, 210, 90, 30);
		V25(mo, "NOW the gallery from the lobby: the baron's bones", HX + 256, 180, 76, -14);
		V25(mo, "NOW the bones on the gallery (put there)", HX + 200, 520, 357, 14);
		V25(mo, "NOW frame B's outline over the blind doorway, from the lobby", HX + 128, 230, 90, -25);
		V25(mo, "NOW frame B's outline from the gallery (put there)", HX + 128, 470, 90, -14);
		V25(mo, "NOW the hall from the lobby's end", HX - 700, 224, 180);
		V25(mo, "NOW 105's door nailed up", HX - 1120, 190, 90);
		V25(mo, "NOW 106's door nailed up", HX - 1120, 262, 270);
		V25(mo, "NOW from the lobby back through the doorway: the square", HX + 256, 130, 270);
		if (S()) { mo.bInvisible = false; Info("views done"); Next(); }
		if (S()) Done();
	}

	// === MODE=29 and 30: the way round the dome's door (AjarRoundBolt; tools/domeway.py; PLAN.md, "MAP22: key 2 is needed:
	// the way round the dome's door is bolted on the dome's side") ======================================================
	const ROUND_X = 1592;      // the middle of its leaf, y 1320..1384
	const ROUND_Y = 1352;
	AjarRoundBolt RB()
	{
		let it = ThinkerIterator.Create("AjarRoundBolt");
		return AjarRoundBolt(it.Next());
	}
	bool RoundShut(int t) { return DoorShut(ROUND_X, t * OFF + ROUND_Y); }
	bool RoundUp(int t) { return abs(CZ(ROUND_X, t * OFF + ROUND_Y) - FZ(ROUND_X, t * OFF + ROUND_Y) - 96) < 0.01; }
	string RoundInfo(int t) { return Shut(ROUND_X, t * OFF + ROUND_Y) .. "; face " .. RoundFace(t); }
	// the picture of the leaf's face towards the passage
	string RoundFace(int t)
	{
		Sector s = SectorAt(ROUND_X, t * OFF + ROUND_Y);
		for (int i = 0; i < s.lines.Size(); i++)
		{
			let l = s.lines[i];
			if (l.v1.p.x != 1584 || l.v2.p.x != 1584) continue;
			for (int k = 0; k < 2; k++) if (l.sidedef[k] && l.sidedef[k].sector != s) return TexMan.GetName(l.sidedef[k].GetTexture(Side.top));
		}
		return "none";
	}
	// at the passage's end, time t: the bolt drawn by USE; as it stands when it was drawn THEN before (mode 1, NOW)
	int refusedWas;
	void DrawBolt(Actor mo, int t)
	{
		if (S()) Go(mo, 1556, t * OFF + ROUND_Y);
		if (S()) { Check(t ? "roundDoorBoltedThen" : "roundDoorDrawnThenIsOpenNow", t ? RoundShut(1) : RoundUp(0), RoundInfo(t)); Next(); }
		if (S()) Use(mo, 0);
		if (S()) Wait(90);
		if (S()) { Check(t ? "theBoltDrawnThen" : "roundDoorStaysOpenNow", RoundUp(t), RoundInfo(t)); Next(); }
	}
	// the walk that showed the bug (Vadim, 2026-12-25: "it looks like key 2 is not actually needed"), as far as it goes
	void WithoutKey2(Actor mo, int t)
	{
		string w = t ? "Then" : "Now";
		if (S()) Put(mo, 1856, t * OFF + 1100, 90);
		if (S()) { Check("noKey2" .. w, !h.Has(mo, 2) && InLibrary(mo, t == 1) && RoundShut(t), RoundInfo(t)); Next(); }
		if (S()) Go(mo, 1640, t * OFF + ROUND_Y);
		if (S()) Push(mo, 180, 70);
		if (S()) { Check("theWayRoundEndsAtTheShutDoor" .. w, InLibrary(mo, t == 1), Where(mo)); Next(); }
		bool past = mo.pos.x < 1584 || mo.pos.z < -8;                    // (never, since the door)
		if (S()) { if (past) Go(mo, 1440, t * OFF + ROUND_Y); else Next(); }
		if (S()) { if (past) Go(mo, 1440, t * OFF + 1732); else Next(); }
		if (S()) { if (past) Go(mo, 1700, t * OFF + 1736); else Next(); }
		if (S()) { if (past) Go(mo, 1990, t * OFF + 1736); else Next(); }
		if (S()) Wait(5);
		if (S()) { Check("theDomeNotReachedWithoutKey2" .. w, InLibrary(mo, t == 1) && !h.Has(mo, 3), Where(mo) .. (h.Has(mo, 3) ? ", key 3 in hand" : ", no key 3")); Next(); }
		if (S()) Put(mo, 1632, t * OFF + ROUND_Y, 180);
		if (S()) { h.said = ""; let b = RB(); refusedWas = b ? b.refused : 0; Next(); }
		if (S()) Use(mo, 180);
		if (S()) Wait(60);
		if (S()) { let b = RB(); Check("boltedFromTheLibrary" .. w, RoundShut(t) && b && b.refused == refusedWas + 1 && Said("Bolted on the other side."), h.said .. "; " .. RoundInfo(t)); Next(); }
	}
	// in by the dome's door with key 2, out by the stair, the passage and the bolt, in again and out
	void WithKey2(Actor mo, int t)
	{
		string w = t ? "Then" : "Now";
		if (S()) { mo.GiveInventory("AjarKey2", 1); Next(); }
		if (S()) Put(mo, 1856, t * OFF + 1340, 90);
		if (S()) Go(mo, 1856, t * OFF + 1360);
		if (S()) Use(mo, 90);
		if (S()) Wait(30);
		if (S()) { Check("domeOpensWithKey2" .. w, DoorOpen(1856, t * OFF + DOME_Y), Shut(1856, t * OFF + DOME_Y)); Next(); }
		if (S()) Go(mo, 1856, t * OFF + 1440);
		if (S()) Go(mo, 1720, t * OFF + 1500);
		if (S()) Go(mo, 1700, t * OFF + 1736);
		if (S()) Go(mo, 1440, t * OFF + 1732);
		if (S()) Go(mo, 1440, t * OFF + ROUND_Y);
		if (S()) Go(mo, 1556, t * OFF + ROUND_Y);
		if (S()) { Check("theBoltShot" .. w, RoundShut(t) && RoundFace(t) ~== (t ? "AJ22VTS" : "AJ22VNS"), RoundInfo(t)); h.said = ""; Next(); }
		if (S()) Use(mo, 0);
		if (S()) Wait(90);
		if (S()) { Check("theBoltDrawnFromThePassage" .. w, RoundUp(t) && RoundFace(t) ~== (t ? "AJ22VTD" : "AJ22VND") && Said("The bolt is drawn."), h.said .. "; " .. RoundInfo(t)); Next(); }
		if (S()) Go(mo, 1640, t * OFF + ROUND_Y);
		if (S()) { Check("outToTheLibrary" .. w, InLibrary(mo, t == 1), Where(mo)); Next(); }
		if (S()) { h.said = ""; Use(mo, 180); }
		if (S()) Go(mo, 1440, t * OFF + ROUND_Y);
		if (S()) Go(mo, 1440, t * OFF + 1732);
		if (S()) Go(mo, 1700, t * OFF + 1736);
		if (S()) { Check("andInAgainFromTheLibrary" .. w, abs(mo.pos.z + 96) < 1 && RoundUp(t) && h.said == "", Where(mo) .. "; " .. RoundInfo(t)); Next(); }
	}
	void Round29(Actor mo)
	{
		if (S()) { NoAmbush(); Wait(5); }
		WithoutKey2(mo, 0);
		WithoutKey2(mo, 1);
		WithKey2(mo, 0);
		if (S()) { Check("drawnNowChangesNothingThen", RoundShut(1) && RoundFace(1) ~== "AJ22VTS" && RB().setting == 0, RoundInfo(1)); Next(); }
		// THEN with RED in hand all the way, from door 2 of the bus: the bolt is drawn whatever he carries
		if (S()) Put(mo, -192, OFF - 24, 90);
		if (S()) Use(mo, 90);
		if (S()) Wait(5);
		if (S()) { Check("redInHand", h.carried == red, h.said); Next(); }
		WithKey2(mo, 1);
		if (S()) { Check("redStillInHand", h.carried == red, Where(mo)); Next(); }
		if (S()) { Check("bothOpenAtTheEnd", RoundUp(0) && RoundUp(1) && RB().setting == 1, RoundInfo(0)); Next(); }
		if (S()) { CVar.FindCVar("ajar_done").SetInt(1); Done(); }
	}
	void Views30(Actor mo, string how)
	{
		for (int t = 1; t >= 0; t--)
		{
			string w = t ? "THEN " : "NOW ";
			V25(mo, w .. "the library's west wall, the way round's door " .. how, 1780, t * OFF + 1290, 160);
			V25(mo, w .. "the same door from near " .. how, 1690, t * OFF + 1340, 175);
			V25(mo, w .. "the door from the passage " .. how, 1470, t * OFF + ROUND_Y, 0);
			V25(mo, w .. "the door from the passage, near, " .. how, 1530, t * OFF + 1346, 5, 8);
		}
	}
	void Round30(Actor mo)
	{
		if (S()) { NoAmbush(); Wait(5); }
		if (S()) Wait(100);
		Views30(mo, "shut");
		WithKey2(mo, 1);
		if (S()) { Check("drawnThenIsOpenNow", RoundUp(0) && RoundUp(1) && RoundFace(0) ~== "AJ22VND" && RB().byHand[0] == 0, RoundInfo(0)); Next(); }
		if (S()) Put(mo, 1640, ROUND_Y, 180);
		if (S()) Go(mo, 1440, ROUND_Y);
		if (S()) Go(mo, 1640, ROUND_Y);
		if (S()) { Check("walkedInAndOutNow", InLibrary(mo, false), Where(mo)); Next(); }
		Views30(mo, "open");
		if (S()) { CVar.FindCVar("ajar_done").SetInt(1); Done(); }
	}

	// === MODE=28: the station NOW behind door 5 of the old bus (PLAN.md, "MAP22: the station NOW behind door 5") =======
	Array<Actor> nine28, came28;
	bool InStationNow(Vector2 p) { return p.x > SX - 300 && p.x < SX + 2700 && p.y > -120 && p.y < 2700; }
	bool InStationThen(Vector2 p) { return InStationNow(p - (0, OFF)); }
	// one of the nine: the class at its place in MAP05's coordinates, asleep
	int NineAt(string cls, double x, double y)
	{
		int n = 0;
		for (int i = 0; i < nine28.Size(); i++)
			if (nine28[i] && nine28[i].GetClassName() == cls && (nine28[i].pos.xy - (SX + x, y)).Length() < 1) n++;
		return n;
	}
	int NineAtTheirPlaces()
	{
		return NineAt("ZombieMan", 256, 460) + NineAt("ZombieMan", 120, 1100) + NineAt("ZombieMan", 400, 1100)
			+ NineAt("DoomImp", 460, 320) + NineAt("DoomImp", 128, 768) + NineAt("Spectre", 900, 640) + NineAt("Spectre", 1300, 700)
			+ NineAt("HellKnight", 1440, 1150) + NineAt("Cacodemon", 1000, 1160);
	}
	int NineAsleep()
	{
		int n = 0;
		for (int i = 0; i < nine28.Size(); i++) n += nine28[i] && nine28[i].health > 0 && !nine28[i].target;
		return n;
	}
	// the group a place of the station belongs to: 0 the concourse, 1 the tracks, 2 the far platform (the nine's places)
	int Group28(Actor a) { return a.SpawnPoint.x < SX + 512 ? 0 : a.SpawnPoint.y < 1024 ? 1 : 2; }
	void Station28Start()
	{
		int doors, keys, frames, props, squares, berserks, packs;
		string what = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!InStationNow(a.pos.xy)) continue;
			if (a is "AjarFrame") { frames += a.args[0] != 261; what = what .. String.Format(" frame %d", a.args[0]); }
			if (a is "AjarDoor") { doors += !(a.args[3] == 1); what = what .. String.Format(" door (%d, %d, %d, %d)", a.args[0], a.args[1], a.args[2], a.args[3]); }
			keys += a is "Key";
			props += a is "AjarOldBones";
			berserks += a is "Berserk";
			packs += a is "Backpack";
			if (!a.bIsMonster) continue;
			nine28.Push(a);
			squares += a.tid == AjarDayReturn.SQUARE_TID;
		}
		Check("nineWhereMap10HasThem", nine28.Size() == 9 && NineAtTheirPlaces() == 9, String.Format("%d monsters, %d at their places", nine28.Size(), NineAtTheirPlaces()));
		Check("notTheSquaresCompany", squares == 0);
		Check("noDoorNoKeyNoFrame", doors == 0 && keys == 0 && frames == 0, String.Format("%d doors, %d keys, %d frames but the doorway's;", doors, keys, frames) .. what);
		Check("noFixedBones", props == 0, String.Format("%d", props));
		Check("berserkAndBackpack", berserks == 1 && packs == 1, String.Format("%d and %d", berserks, packs));
		Check("yellowLeansThenOnly", yellow && InStationThen(yellow.pos.xy) && !yellow.frame, yellow ? Where(yellow) : "no YELLOW");
		int portals = 0;
		for (int i = 0; i < level.lines.Size(); i++)
			if (level.lines[i].special == 156 && InStationNow(level.lines[i].v1.p)) portals++;
		Check("noStrayPlaceOneWayIn", portals == 1, String.Format("%d portal lines in the station NOW", portals));
	}
	// the route board NOW: lamp n's picture (16 of the wall each, from (512, -56) southwards)
	string Lamp(int n)
	{
		double y = -56 - 16 * (n - 1) - 8;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			let l = level.lines[i];
			if (l.v1.p.x != 512 || l.v2.p.x != 512 || min(l.v1.p.y, l.v2.p.y) > y || max(l.v1.p.y, l.v2.p.y) < y) continue;
			for (int k = 0; k < 2; k++)
			{
				if (!l.sidedef[k]) continue;
				string t = TexMan.GetName(l.sidedef[k].GetTexture(Side.mid));
				if (t.Left(3) == "AJR") return t;
			}
		}
		return "none";
	}
	int StationBones(class<Actor> cls)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) n += InStationNow(a.pos.xy);
		return n;
	}
	// seen by group g with no cheat on him: every one of it wakes; then what is left of it is shot (they hit one another)
	void Meet28(Actor mo, int g, int n, string what)
	{
		if (S())
		{
			if (First()) mo.player.cheats &= ~CF_NOTARGET;
			int up = 0, dead = 0;
			for (int i = 0; i < nine28.Size(); i++)
			{
				let a = nine28[i];
				if (a && Group28(a) == g) up += a.target || a.health <= 0;
			}
			if (up < n && Age() < 700) return;
			for (int i = 0; i < nine28.Size(); i++)
			{
				let a = nine28[i];
				if (!a || Group28(a) != g) continue;
				if (a.health > 0) a.DamageMobj(mo, mo, a.health + 1000, 'None');
				dead += a.health <= 0;
			}
			Check(what .. "MetAndShot", up == n && dead == n, String.Format("%d of %d awake in %d tics, %d dead", up, n, Age(), dead));
			mo.player.cheats |= CF_NOTARGET;
			Next();
		}
	}
	// the ambushers still to come whose place is in the box (MAP05's coordinates), THEN
	int ToCome28(double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next()))
			n += a.pos.x >= SX + x1 && a.pos.x <= SX + x2 && a.pos.y >= OFF + y1 && a.pos.y <= OFF + y2;
		return n;
	}
	void Come28(Actor mo, double x1, double y1, double x2, double y2, double x, double y, double ang)
	{
		if (S()) Put(mo, SX + x, OFF + y, ang);
		if (S())
		{
			First();
			if (ToCome28(x1, y1, x2, y2) && Age() < 700) return;
			Check(String.Format("allComeAt_%d_%d", x1, y1), !ToCome28(x1, y1, x2, y2), String.Format("%d still to come after %d tics", ToCome28(x1, y1, x2, y2), Age()));
			Next();
		}
	}
	void Station28(Actor mo)
	{
		if (S())                                               // of what the turn brings only the station's company is to come
		{
			Array<Actor> all;
			let it = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			int kept = 0;
			while (a = Actor(it.Next())) { if (InStationThen(a.pos.xy)) kept++; else all.Push(a); }
			for (int i = 0; i < all.Size(); i++) all[i].Destroy();
			h.keepAmbushers = true;
			Check("sixteenToComeThen", kept == 16, String.Format("%d", kept));
			Next();
		}
		if (S())
		{
			Check("lamp5Lit", Lamp(5) == "AJR57" && Lamp(1) == "AJR17" && Lamp(3) == "AJR30" && Lamp(6) == "AJR60", String.Format("1 %s, 3 %s, 5 %s, 6 %s", Lamp(1), Lamp(3), Lamp(5), Lamp(6)));
			mo.bInvisible = true;
			Next();
		}
		V25(mo, "NOW door 5 open and the route board from the square", 60, -200, 33);
		V25(mo, "NOW the concourse, its company", SX + 256, 60, 90);
		V25(mo, "NOW the tracks from platform 1, two spectres", SX + 560, 460, 20, 4);
		V25(mo, "NOW the far platform, its company, plain wall behind it", SX + 640, 1110, 10);
		V25(mo, "NOW the far platform: the wall where MAP10 has a Stray door's place, and where YELLOW leaned THEN", SX + 1080, 1060, 38);
		V25(mo, "NOW the vestibule's doorway: the square", SX + 384, 100, 270);
		// the turn does not wake them (nobody has been at door 5 yet: they see through it as through any open door)
		if (S()) { mo.bInvisible = false; Put(mo, -192, OFF + 1064, 90); }       // (from the fitters' trial frame)
		if (S()) Use(mo, 90);
		if (S()) Put(mo, 64, OFF - 120, 90);
		if (S()) Go(mo, 64, OFF - 28);
		if (S()) Use(mo, 90);
		if (S()) Wait(70);
		if (S())
		{
			Check("theTurn", DR().turned && F(124).door == clocked, h.said);
			Check("theTurnDoesNotWakeThem", NineAsleep() == 9 && NineAtTheirPlaces() == 9, String.Format("%d asleep, %d at their places", NineAsleep(), NineAtTheirPlaces()));
			Check("noBonesBeforeAnyoneFell", StationBones("AjarThenCorpse") == 0, String.Format("%d", StationBones("AjarThenCorpse")));
			Next();
		}
		// in by door 5 of the old bus; each group met and shot
		if (S()) Put(mo, 192, -64, 90);
		if (S()) Through(mo, 90);
		if (S()) { Check("inByDoor5", InStationNow(mo.pos.xy) && !InThen(mo) && abs(mo.pos.x - (SX + 384)) < 32 && mo.pos.y > 0 && mo.pos.z == 0, Where(mo)); Next(); }
		if (S()) Go(mo, SX + 384, 180);
		Meet28(mo, 0, 5, "concourse");
		if (S()) Put(mo, SX + 600, 660, 0);
		Meet28(mo, 1, 2, "tracks");
		if (S()) Put(mo, SX + 720, 1130, 0);
		Meet28(mo, 2, 2, "farPlatform");
		// the whole of it on foot: the concourse, the far platform, down on to the tracks, up the steps, out by door 5
		if (S()) Put(mo, SX + 384, 90, 90);
		if (S()) Go(mo, SX + 392, 466);
		if (S()) Go(mo, SX + 392, 1106);
		if (S()) Go(mo, SX + 520, 1154);
		if (S()) Go(mo, SX + 1120, 1200);
		if (S()) Push(mo, 90, 40);
		if (S()) { Check("noStrayPlaceButWall", mo.pos.y <= 1264.1 && mo.pos.y > 1250 && !InThen(mo) && InStationNow(mo.pos.xy), Where(mo)); Next(); }
		if (S()) Go(mo, SX + 1640, 1250);
		if (S()) Use(mo, 0);
		if (S()) { Check("noYellowOnTheFarPlatform", !h.carried && abs(mo.pos.x - (SX + 1640)) < 24 && abs(mo.pos.y - 1250) < 24, Where(mo)); Next(); }
		if (S()) Go(mo, SX + 740, 1100);
		if (S()) Go(mo, SX + 740, 700);
		if (S()) { Check("downOnTheTracks", mo.pos.z == -64 && InStationNow(mo.pos.xy), Where(mo)); Next(); }
		if (S()) Go(mo, SX + 1952, 580);
		if (S()) Go(mo, SX + 1952, 400);
		if (S()) { Check("upTheStepsToPlatform1", mo.pos.z == 0 && InStationNow(mo.pos.xy), Where(mo)); Next(); }
		if (S()) Go(mo, SX + 560, 400);
		if (S()) Go(mo, SX + 392, 400);
		if (S()) Go(mo, SX + 384, 90);
		if (S()) Through(mo, 270);
		if (S()) { Check("outByDoor5", abs(mo.pos.x - 192) < 32 && mo.pos.y < 0 && mo.pos.y > -200 && !InThen(mo), Where(mo)); Next(); }
		// the ambush THEN: all sixteen come, live a while, are killed; NOW the bones of each where its body lies
		Come28(mo, 520, 10, 820, 200, 690, 205, 270);
		Come28(mo, 520, 512, 2040, 815, 1280, 660, 180);
		Come28(mo, 520, 1025, 1600, 1200, 1060, 1100, 180);
		if (S()) Wait(70);
		if (S())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			int dead = 0;
			while (a = Actor(it.Next())) if (a.bIsMonster && InStationThen(a.pos.xy)) { came28.Push(a); dead += a.health <= 0; }
			Check("sixteenCameThen", came28.Size() == 16, String.Format("%d", came28.Size()));
			Check("theLivingLeaveNoBonesNow", StationBones("AjarThenCorpse") == dead, String.Format("%d bones, %d dead already", StationBones("AjarThenCorpse"), dead));
			for (int i = 0; i < came28.Size(); i++)
			{
				a = came28[i];
				if (a is "ShotgunGuy") a.vel.x += 8;           // (thrown as by a blow, dead or alive: its body slides on, its bones with it)
				if (a.health > 0) a.DamageMobj(null, null, a.health + 1000, 'None');
			}
			Next();
		}
		if (S()) Wait(105);
		if (S())
		{
			int right = 0, arach = 0;
			double far = 0;
			string bad = "";
			let it = ThinkerIterator.Create("AjarThenCorpse");
			AjarThenCorpse c;
			while (c = AjarThenCorpse(it.Next()))
			{
				if (!InStationNow(c.pos.xy)) continue;
				int i = came28.Find(c.who);
				if (i >= came28.Size()) continue;
				double d = (c.pos.xy + (0, OFF) - c.who.pos.xy).Length();       // (from its body at rest THEN, not from where it was killed)
				far = max(far, d);
				if (d < 2 && c.who.vel.Length() == 0 && c.pos.z == FZ(c.pos.x, c.pos.y)) right++;
				else bad = bad .. String.Format(" %s off by %.1f", c.who.GetClassName(), d);
				if (c.who.GetClassName() == "Arachnotron") { arach++; Info(String.Format("the arachnotron's bones at (%.0f,%.0f,%.0f)", c.pos.x, c.pos.y, c.pos.z)); }
			}
			Check("bonesNowWhereEachFell", right == 16 && StationBones("AjarThenCorpse") == 16, String.Format("%d of 16 at their twins, the furthest %.1f off;", right, far) .. bad);
			Check("theArachnotronsAmongThem", arach == 1);
			Check("noneOfThemAStep", StationBones("AjarKennelStep") == 0, String.Format("%d steps", StationBones("AjarKennelStep")));
			mo.bInvisible = true;
			Next();
		}
		V25(mo, "NOW the bones on the tracks, from platform 1", SX + 1000, 440, 45, 12);
		V25(mo, "NOW the bones on the far platform", SX + 560, 1110, 5, 6);
		V25(mo, "NOW the bones in the waiting room", SX + 760, 40, 125, 20);
		V25(mo, "THEN the concourse, from the same spot", SX + 256, OFF + 60, 90);
		V25(mo, "THEN the far platform, from the same spot: YELLOW", SX + 1080, OFF + 1060, 38);
		if (S()) { mo.bInvisible = false; CVar.FindCVar("ajar_done").SetInt(1); Info("views done"); Next(); }
		if (S()) Done();
	}

	// === MODE=10: views of the gate and the posts (tools/smoke_MAP22_10.cfg: a screenshot every 70 tics from tic 300,
	// at 370 + 70 j). View k is posed at tic 305 + 140 k, its causes set (and snapped) in the same tic, so that its two
	// shots fall at 65 and 135 tics into it (the later kept). The clocked door is hung in 124 first (the turn; nothing
	// comes: NoAmbush); what the causes say is kept off the screen
	int view10;
	void V10(Actor mo, string what, double x, double y, double ang, double pitch = 0, int tid = 0, int n = 0, int tid2 = 0, int tid3 = 0)
	{
		if (S())
		{
			Console.MidPrint(smallfont, "");
			if (tic < 305 + 140 * view10) return;
			if (tid) SetNow(tid, n);
			if (tid2) SetNow(tid2, n);
			if (tid3) SetNow(tid3, n);
			View(mo, what, x, y, ang, pitch);
			Info(String.Format("  from %s", Where(mo)));
			view10++;
			Next();
		}
	}
	void Views10(Actor mo)
	{
		if (S()) { NoAmbush(); Next(); }
		if (S()) Put(mo, -192, OFF + 1064, 90);         // (from the fitters' trial frame)
		if (S()) Use(mo, 90);
		if (S()) Put(mo, 64, OFF - 120, 90);
		if (S()) Go(mo, 64, OFF - 28);
		if (S()) Use(mo, 90);
		if (S()) { Check("clockedIn124", F(124).door == clocked && F(104).door == shadow, h.said); mo.bInvisible = true; Next(); }
		// the stop's post NOW, seen THEN through the clocked door in 124 (its mouth at (64, 0); the way through turns the
		// view about the mouth, so a look from (144, -144) at 119 runs on NOW from the mouth towards the post's niche)
		int P0 = AjarDayReturn.POST, P1 = P0 + 1, P2 = P0 + 2;
		V10(mo, "THEN before door 4, the clocked door in it: through it the stop's post NOW, full (put away)", 144, OFF - 144, 119, 0, P0, 1);
		V10(mo, "THEN further back: the post NOW through the clocked door, full", 180, OFF - 209, 119);
		V10(mo, "THEN before door 4: through the clocked door the post NOW, empty (left out)", 144, OFF - 144, 119, 0, P0, 0);
		// the gate, down, then up
		V10(mo, "THEN the bus gate from inside the depot: down, its lever beside it", 224, OFF + 760, 265, -4);
		V10(mo, "NOW the bus gate from inside the depot: shut, the dead lever", 224, 760, 265, -4);
		V10(mo, "THEN the bus gate from the lane: down", 192, OFF + 250, 90, -4);
		V10(mo, "NOW the bus gate from the lane: shut", 192, 250, 90, -4);
		V10(mo, "THEN the bus gate from inside the depot: up", 224, OFF + 760, 265, -4, DGATE, 1);
		V10(mo, "NOW the bus gate from inside the depot: open, rusted", 224, 760, 265, -4);
		V10(mo, "THEN the bus gate from the lane: up, the ramp", 192, OFF + 250, 90, -4);
		V10(mo, "NOW the bus gate from the lane: open", 192, 250, 90, -4);
		V10(mo, "THEN the gate's lever close", 288, OFF + 610, 270, -15);
		V10(mo, "NOW the gate's lever close: dead", 288, 610, 270, -15);
		// the posts: left out THEN and NOW (empty), then put away THEN and NOW (full)
		V10(mo, "THEN the stop's post, left out", 74, OFF - 300, 0, -12);
		V10(mo, "NOW the stop's post, empty", 74, -300, 0, -12);
		V10(mo, "THEN the depot's post on the yard's east wall, left out", 390, OFF + 750, 340, -6);
		V10(mo, "NOW the depot's post, empty", 390, 750, 340, -6);
		V10(mo, "THEN the other stop's post, left out", 240, OFF + 3030, 270, -12);
		V10(mo, "NOW the other stop's post, empty", 240, 3030, 270, -12);
		V10(mo, "THEN the stop's post, put away", 74, OFF - 300, 0, -12, P0, 1, P1, P2);
		V10(mo, "NOW the stop's post, full", 74, -300, 0, -12);
		V10(mo, "THEN the depot's post, put away", 390, OFF + 750, 340, -6);
		V10(mo, "NOW the depot's post, full", 390, 750, 340, -6);
		V10(mo, "THEN the other stop's post, put away", 240, OFF + 3030, 270, -12);
		V10(mo, "NOW the other stop's post, full", 240, 3030, 270, -12);
		// the kiosk's shutter (MODE=11): down (the start), then up
		V10(mo, "THEN the kiosk's front: the shutter down behind the bars, its handle on the fence", -256, OFF - 520, 270, -4);
		V10(mo, "NOW the kiosk's front: shut, the dead handle", -256, -520, 270, -4);
		V10(mo, "THEN the kiosk's window close: the shutter down", -288, OFF - 590, 270, -4);
		V10(mo, "NOW the kiosk's window close: shut, rusted slats", -288, -590, 270, -4);
		V10(mo, "THEN the kiosk's handle close", -224, OFF - 570, 270, -20);
		V10(mo, "NOW the kiosk's handle close: dead, rusted", -224, -570, 270, -20);
		V10(mo, "THEN the kiosk's front: the shutter up, the bare room behind the bars", -256, OFF - 520, 270, -4, KCAUSE, 1);
		V10(mo, "NOW the kiosk's front: open, the rusted edge, the bell through the bars", -256, -520, 270, -4);
		V10(mo, "THEN the kiosk's window close: up, the room bare", -288, OFF - 590, 270, -4);
		V10(mo, "NOW the kiosk's window close: the bell through the bars", -272, -596, 268, -4);
		if (S()) { Console.MidPrint(smallfont, ""); if (tic >= 305 + 140 * view10) Next(); }
		if (S()) { Info("views done"); Next(); }
	}

	// === MODE=13: the handles down and thrown, from about where Vadim's play note's pictures were taken (PLAN.md, "Long
	// causes are heard; MAP22's handles move and click"): the gate's lever with the gate beside it, the depot's post with
	// its shutter. As MODE=10 (tools/smoke_MAP22_13.cfg: a shot every 70 tics from tic 370; two a view, the later kept)
	void Handles13(Actor mo)
	{
		if (S()) { NoAmbush(); mo.bInvisible = true; Next(); }
		int P1 = AjarDayReturn.POST + 1;
		V10(mo, "THEN the gate's lever down, the gate shut beside it", 268, OFF + 720, 270, 0, DGATE, 0);
		V10(mo, "THEN the gate's lever thrown, the gate open beside it", 268, OFF + 720, 270, 0, DGATE, 1);
		V10(mo, "THEN the depot's post: its handle down, left out (the shutter up)", 385, OFF + 740, 0, 0, P1, 0);
		V10(mo, "THEN the depot's post: its handle thrown, put away (the shutter down)", 385, OFF + 740, 0, 0, P1, 1);
		if (S()) { Console.MidPrint(smallfont, ""); if (tic >= 305 + 140 * view10) { Info("views done"); Next(); } }
	}

	// === MODE=11: the kiosk's shutter (PLAN.md, "MAP22: the kiosk's shutter, a long cause that opens a secret") ========
	// The window x -320..-256 at y -640 (NOW's): bars 8 deep, then the shutter (y -648..-656: cause KCAUSE, sector tag
	// 2207), its sill at 32, up THEN at 96 and NOW at 88; its handle on the fence x -256..-192. NOW behind it the
	// kiosk's front room and the back room (the secret sector), the bell on the back wall (y -848), the bolted door
	// x -448..-384 (tag 401), the soulsphere at (-352, -784)
	const KCAUSE = 2214;       // AjarDayReturn.KIOSK
	const KDOOR_X = -416;      // the bolted door's middle (y -648)
	const KDOOR_Y = -648;
	double ShutterRoom(int t) { double y = -652 + t * OFF; return CZ(-288, y) - FZ(-288, y); }
	string Kiosk11() { return String.Format("shutter THEN %.0f high, NOW %.0f; cause %d; the door %.0f high; secrets %d of %d", ShutterRoom(1), ShutterRoom(0), Cause(KCAUSE) ? Cause(KCAUSE).setting : -1, CZ(KDOOR_X, KDOOR_Y) - FZ(KDOOR_X, KDOOR_Y), level.found_secrets, level.total_secrets); }
	bool KioskDoorShut() { return DoorShut(KDOOR_X, KDOOR_Y); }
	// a shot at the bell, NOW, from before the window (a real hitscan from the player, as the fire button's)
	void ShootBell(Actor mo)
	{
		if (S()) { Put(mo, -288, -592, 270); h.said = ""; }
		if (S()) { mo.angle = 270; mo.pitch = -4; mo.LineAttack(270, 4096, -4, 10, 'Hitscan', "BulletPuff"); Next(); }
		if (S()) Wait(70);
	}
	// the handle THEN (real USE), and the shutter's time
	void KioskHandle(Actor mo, int t)
	{
		if (S()) { Put(mo, -224, -610 + t * OFF, 270); h.said = ""; Mark(); }
		if (S()) Use(mo, 270);
		if (S()) Wait(90);
	}
	int secretsBefore, healthBefore11;
	void Kiosk(Actor mo)
	{
		if (S()) { NoAmbush(); Wait(3); }
		if (S())
		{
			Check("kioskShutterDownThenAtStart", ShutterRoom(1) <= 1, Kiosk11());
			Check("kioskShutterDownNowAtStart", ShutterRoom(0) <= 1, Kiosk11());
			Check("kioskBoltedAtStart", KioskDoorShut(), Kiosk11());
			secretsBefore = level.found_secrets;
			kioskPic = LeverPic(KCAUSE);
			Check("noCauseSoundAtStart", th.CauseSounds() == 0, String.Format("%d cause sounds", th.CauseSounds()));
			Check("kioskHandleDownAtStart", kioskPic != "" && !Thrown(KCAUSE) && TexMan.CheckForTexture(kioskPic .. "U", TexMan.Type_Any).IsValid(), kioskPic);
			Next();
		}
		// NOW, down: the shot meets the shutter
		ShootBell(mo);
		if (S()) { Check("shotMeetsShutterNow", KioskDoorShut() && !Said("The bell rings"), Kiosk11() .. "; said: " .. h.said); Next(); }
		// the handle THEN: up at both times
		KioskHandle(mo, 1);
		if (S())
		{
			Check("handleRaisesShutterThen", abs(ShutterRoom(1) - 64) < 1, Kiosk11());
			Check("shutterStandsUpNow", abs(ShutterRoom(0) - 56) < 1, Kiosk11());
			Check("saidKioskUp", Said("The kiosk's shutter was left up.\nForty years on, it is still up."), h.said);
			Check("kioskOpensHeard", Heard(KCAUSE, SND_CLICK, 1) == 1 && Heard(KCAUSE, SND_OPEN, 1) == 1 && Heard(KCAUSE, SND_OPEN, 0) == 1 && th.HeardOf(0, -1, -1, heardFrom) == 3, HeardSince());
			Check("kioskHandleThrown", HandleAt(KCAUSE, true, kioskPic), LeverPic(KCAUSE));
			Next();
		}
		// NOW the same handle is dead
		KioskHandle(mo, 0);
		if (S())
		{
			Check("kioskHandleDeadNow", Cause(KCAUSE).setting == 1 && abs(ShutterRoom(0) - 56) < 1 && abs(ShutterRoom(1) - 64) < 1, Kiosk11());
			Check("kioskDeadHandleSilent", th.HeardOf(0, -1, -1, heardFrom) == 0, HeardSince());
			Next();
		}
		// NOW, up: the shot rings the bell, the door opens
		ShootBell(mo);
		if (S())
		{
			Check("bellRingsNow", Said("The bell rings"), h.said);
			Check("kioskDoorOpensNow", DoorOpen(KDOOR_X, KDOOR_Y), Kiosk11());
			Next();
		}
		// walked in by real movement: through the door, the front room, into the back room to the soulsphere
		if (S()) { mo.A_SetHealth(50); healthBefore11 = mo.health; Next(); }
		if (S()) Go(mo, KDOOR_X, -600);
		if (S()) Go(mo, KDOOR_X, -690);
		if (S()) Go(mo, -352, -784);
		if (S()) Wait(4);
		if (S())
		{
			Check("walkedIntoKiosk", mo.pos.y < -720 && !InThen(mo), Where(mo));
			Check("kioskSecretFound", level.found_secrets == secretsBefore + 1, Kiosk11());
			Check("soulsphereHis", mo.health == healthBefore11 + 100, String.Format("health %d, was %d", mo.health, healthBefore11));
			Next();
		}
		// the handle THEN again: down at both times
		KioskHandle(mo, 1);
		if (S())
		{
			Check("handleLowersShutterThen", ShutterRoom(1) <= 1, Kiosk11());
			Check("shutterDownNowToo", ShutterRoom(0) <= 1, Kiosk11());
			Check("saidKioskDown", Said("The kiosk was shut up.\nForty years on, it is still shut."), h.said);
			Check("kioskClosesHeard", Heard(KCAUSE, SND_CLICK, 1) == 1 && Heard(KCAUSE, SND_CLOSE, 1) == 1 && Heard(KCAUSE, SND_THUD, 1) == 1 && Heard(KCAUSE, SND_CLOSE, 0) == 1 && Heard(KCAUSE, SND_THUD, 0) == 1 && th.HeardOf(0, -1, -1, heardFrom) == 5, HeardSince());
			Check("kioskHandleDownAgain", HandleAt(KCAUSE, false, kioskPic), LeverPic(KCAUSE));
			Next();
		}
		if (S()) Done();
	}

	// === MODE=7: the tour of the look board (tools/look22.py; tools/board22_shots.sh, whose header numbers the
	// shots) ============================================================================================================
	// A camera of its own (AjarTourCam22) at each view for 70 tics from tic 20 (tools/smoke_MAP22_7.cfg shoots every
	// 35: two a shot, the later kept). The player stays at the start, not drawn; run with EXTRA=-nomonsters. A view
	// is x, y (NOW's), angle, pitch, when: 0 THEN and then NOW from the same spot (THEN is y + OFF), 1 THEN only,
	// 2 NOW only.
	static const double PLACES7[] = {
		-64, -592, 90, -6, 0,      // the square from the start
		-64, -300, 90, 0, 1,       // the bus nearer
		-360, -160, 20, 0, 1,      // along the bus from its west end
		-300, -300, 180, -4, 1,    // the museum's side and door
		-352, -420, 270, -4, 0,    // the kiosk's front, the south fence
		0, -150, 270, -6, 1,       // the benches, a poster on the fence behind them
		600, 400, 180, 0, 0,       // the lane
		420, 230, 330, 0, 1,       // the square's east end
		0, 2930, 90, -4, 0,        // the other stop, wide
		-480, 3420, 80, 0, 1,      // the 20's back, the north fence
		-620, 3240, 0, 0, 1,       // the 20's front from the west
		100, -100, 0, 0, 1,        // the shelter from outside, west
		320, -40, 270, 4, 0,       // the shelter inside
		-352, -560, 270, 0, 1,     // the kiosk close
		0, 620, 90, -4, 1,         // the depot from YELLOW's far side
		40, 900, 15, -6, 1,        // the fitters' corner
		-100, 600, 150, 0, 1,      // the depot's west half
		300, 700, 135, -4, 2,      // the depot NOW
		-520, 72, 0, 0, 1,         // the 10's front close
		200, -90, 60, 0, 1,        // the 10's side close
		200, 3058, 90, 0, 1,       // the 20's side close
		0, 640, 150, -4, 1,        // the parked bus
		-300, -500, 60, -12, 1,    // the sky from the square
		3520, 290, 20, -4, 1,      // the sky from the station's near platform
		-160, -490, 270, -6, 1,    // notice (the square's south fence)
		-416, 260, 90, -6, 1,      // bill (the lane's north fence, west)
		288, 260, 90, -6, 1,       // hotel (the lane's north fence, east)
		500, 96, 0, -6, 1,         // museum (the square's east fence)
		-288, 3030, 270, -6, 1,    // planet (the other stop's south fence)
		-352, -500, 270, -4, 1,    // paper (the kiosk's front)
		400, 640, 0, -10, 1,       // nosmoke (the depot's east wall)
		-400, 672, 180, -10, 1,    // bays (the depot's west wall)
		0, -120, 270, 10, 1,       // a tub and the bins by a bench
		120, -120, 315, 0, 1,      // the stand by the shelter
		480, 760, 90, 10, 1,       // a kit by the fitters' bench
		-456, TY + 528, 243, 26, 0,    // in the booth's window over the house: MAP03's rusted toolbox NOW, none THEN
		700, TY + 528, 180, -12, 0     // the same window from the house, where he can stand
	};
	AjarTourCam22 tourCam;

	void Tour(Actor mo)
	{
		if (tic == 2) mo.A_SetRenderStyle(1.0, STYLE_None);
		if (tic == 18) Console.MidPrint(smallfont, "");       // the level's opening hint, off the first view
		if (tic < 20 || (tic - 20) % 70) return;
		int i = (tic - 20) / 70, k = 0;
		for (int v = 0; v * 5 < PLACES7.Size(); v++)
		{
			int when = int(PLACES7[v * 5 + 4]);
			int times = when == 0 ? 2 : 1;
			for (int t = 0; t < times; t++)
			{
				k++;
				if (k - 1 != i) continue;
				bool early = when == 1 || (when == 0 && t == 0);
				double x = PLACES7[v * 5], y = PLACES7[v * 5 + 1] + (early ? OFF : 0);
				if (!tourCam) tourCam = AjarTourCam22(Actor.Spawn("AjarTourCam22", (x, y, 0)));
				tourCam.SetOrigin((x, y, FZ(x, y) + 41), false);
				tourCam.angle = PLACES7[v * 5 + 2];
				tourCam.pitch = PLACES7[v * 5 + 3];
				tourCam.ClearInterpolation();
				mo.player.camera = tourCam;
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d place=%d %s (%d,%d) %d", i, v, early ? "THEN" : "NOW", x, y - (early ? OFF : 0), PLACES7[v * 5 + 2]);
				return;
			}
		}
		if (i == k) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", k);
	}
}

class AjarTourCam22 : Actor        // the tour's eye (MODE=7): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}
