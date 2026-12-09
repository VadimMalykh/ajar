// The rig lab (PLAN.md, "The rig lab (built 2026-12-09)"; the map RIG, tools/map_rig.py; the model
// tools/puzzle34.py; the tests rigtest.zs, MAP=RIG MODE=1, 3..7 tools/smoke.sh). A manned room (crew.zs) of six
// posts, one of them THEN, and a limit of four goes. What is here is only what the player reads: the crew board
// and the plate. The rules are crew.zs's, unchanged.
//
// Map contract:
//  * AjarCrewBoard thing (20450): a wall sprite (AJKB, tools/gfx_rig.py), its bottom at the thing's height, facing
//    its angle; args[0] a manned room's fight number. A row for each of the room's posts in the order of their
//    times (the picture's rows are puzzle34.ORDER, which is that order): its name, its time, and a lamp
//    (AjarCrewLamp, spawned over the row's socket) that reads the post's state in this go: dark before its time
//    (and while the room is not on), white while a figure holds it, green while a real self holds it and once it
//    was held to its end, red once it was left, grey once a figure held it to its end and is gone.
//  * AjarRigPlate thing (20451): the plate TEST RIG. CREW OF FOUR (AJKP), a wall sprite, its bottom at the
//    thing's height.

class AjarCrewBoard : Actor
{
	const W = 160;              // the picture (tools/gfx_rig.py: BOARD_W, BOARD_H, LAMP_X, LAMP_D, ROW0, ROW_H)
	const H = 116;
	const LAMP_X = 140;
	const LAMP_D = 12;
	const ROW0 = 24;
	const ROW_H = 15;
	const ROWS = 6;
	Array<AjarCrewLamp> lamps;

	Default { Radius 8; Height 16; Scale 1.25; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States { Spawn: AJKB A -1; Stop; }

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = scale.x;
		Vector2 right = (cos(angle + 90), sin(angle + 90));     // the board's right, as one facing it sees it
		Vector2 fwd = (cos(angle), sin(angle));
		for (int i = 0; i < ROWS; i++)
		{
			double ly = ROW0 + ROW_H * i + 5;                   // the lamp's middle, down from the top
			Vector2 xy = pos.xy + right * (LAMP_X - W / 2) * sc + fwd * 0.75;
			double z = pos.z + (H - ly - LAMP_D / 2) * sc;
			let l = AjarCrewLamp(Spawn("AjarCrewLamp", (xy, z)));
			if (!l) continue;
			l.angle = angle;
			l.scale = (sc, sc);
			lamps.Push(l);
		}
	}

	override void Tick()
	{
		Super.Tick();
		let th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		if (!th) return;
		th.CrewKnow();
		bool on = th.goes && th.fight == args[0] && !th.paradox;
		int n = 0;
		for (int i = 0; i < th.crewPosts.Size() && n < lamps.Size(); i++)
		{
			let p = th.crewPosts[i];
			if (!p || p.args[0] != args[0]) continue;
			if (lamps[n]) lamps[n].Show(on ? Lamp(th, p.state) : AjarCrewLamp.DARK);
			n++;
		}
	}

	static int Lamp(AjarTimeHandler th, int state)
	{
		switch (state)
		{
		case AjarTimeHandler.CREW_FIGURE: return AjarCrewLamp.WHITE;
		case AjarTimeHandler.CREW_HELD:
		case AjarTimeHandler.CREW_PAID: return AjarCrewLamp.GREEN;
		case AjarTimeHandler.CREW_LEFT: return AjarCrewLamp.RED;
		case AjarTimeHandler.CREW_GONE: return AjarCrewLamp.GREY;
		}
		return AjarCrewLamp.DARK;
	}

	// (the tests) the lamp of row n (from 1): its frame
	int LampOf(int n) { return n >= 1 && n <= lamps.Size() && lamps[n - 1] ? lamps[n - 1].frame : -1; }
}

class AjarCrewLamp : Actor
{
	const DARK = 0;
	const WHITE = 1;
	const GREEN = 2;
	const RED = 3;
	const GREY = 4;

	Default { Radius 4; Height 8; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION +BRIGHT }
	States
	{
	Spawn:
		AJKL A -1;
		Stop;
	Lamps:                      // only so that these are loaded
		AJKL BCDE -1;
		Stop;
	}

	void Show(int f) { if (frame != f) frame = f; }
}

class AjarRigPlate : Actor
{
	Default { Radius 8; Height 16; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States { Spawn: AJKP A -1; Stop; }
}
