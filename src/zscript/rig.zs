// The rig lab (PLAN.md, "The rig lab (built 2026-12-09)"; the map RIG, tools/map_rig.py; the model
// tools/puzzle34.py; the tests rigtest.zs, MAP=RIG MODE=1, 3..9 tools/smoke.sh). A manned room (crew.zs) of six
// posts, one of them THEN, and a limit of four goes, whose minute waits for START (crew.zs, AjarCrewStart: a START
// lever on N's west wall north of the board and one on F's east wall between W and time door 1; PLAN.md, "MAP34: the
// rig's minute waits for START (built 2026-12-10)"). What is here is only what the player reads: the crew board and
// the plates. The rules are crew.zs's.
//
// Map contract:
//  * AjarCrewBoard thing (20450): a wall sprite (AJKB, tools/gfx_rig.py), its bottom at the thing's height, facing
//    its angle; args[0] a manned room's fight number. A row for each of the room's posts in the order of their
//    times (the picture's rows are puzzle34.ORDER, which is that order): the name it is shown by
//    (puzzle34.NAMES: STAIR, BRIDGE 2, BRIDGE 1, SPAN, SHUTTER, BOOTH DOOR), its time, and a lamp
//    (AjarCrewLamp, spawned over the row's socket) that reads the post's state in this go: dark before its time
//    (and while the room is not on), white while a figure holds it, green while a real self holds it and once it
//    was held to its end, red once it was left, grey once a figure held it to its end and is gone.
//  * AjarRigPlate thing (20451): a brass plate (AJKP), a wall sprite, its bottom at the thing's height. args[0]
//    0: TEST RIG. CREW OF FOUR (frame A); 7: START, over a START lever (frame H; crew.zs AjarCrewStart), no lamp;
//    1..6: the name plate of the post of that place in puzzle34.ORDER (E, P1,
//    P5, P4, P2, P3: frames B..G), at its post, at the post's time; then args[1] and args[2] where its post's own
//    lamp stands (the lamp's middle along the plate's right, as one facing it sees it, from the plate's middle; the
//    lamp's foot over the plate's) and args[3] the manned room's fight number. The lamp (an AjarCrewLamp, LAMP_SCALE)
//    shows what the post's row on the room's crew boards shows, set by the board in the same tic (AjarCrewBoard.Tick):
//    the two cannot differ. The plates TEST RIG and START have none.
//  While the room's minute waits for START (crew.zs), every lamp shows how the last go left its post
//  (AjarPost.lastState; dark at the first entry and after the plate that forgets); once it runs, this go's states.

class AjarCrewBoard : Actor
{
	const W = 184;              // the picture (tools/gfx_rig.py: BOARD_W, BOARD_H, LAMP_X, LAMP_D, ROW0, ROW_H, SCALE;
	const H = 116;              // gfx_rig.make asserts that these are its own)
	const LAMP_X = 170;
	const LAMP_D = 12;
	const ROW0 = 24;
	const ROW_H = 15;
	const ROWS = 6;
	Array<AjarCrewLamp> lamps;
	Array<AjarRigPlate> plates;     // the posts' name plates of this room (their lamps show the rows')

	Default { Radius 8; Height 16; Scale 1.25; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States { Spawn: AJKB A -1; Stop; }

	// the board's layout, in its own units (Unit(): a unit's size in the map): this picture's; a larger board says its own
	// (map34look.zs, Map34FarBoard)
	virtual double, double BoardSize() { return W, H; }
	virtual double, double RowsAt() { return ROW0, ROW_H; }
	virtual double, double LampAt() { return LAMP_X, LAMP_D; }
	virtual double RowMiddle() { return 5; }
	virtual double Unit() { return scale.x; }

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = Unit(), w, h, lampX, lampD, row0, rowH;
		[w, h] = BoardSize();
		[row0, rowH] = RowsAt();
		[lampX, lampD] = LampAt();
		Vector2 right = (cos(angle + 90), sin(angle + 90));     // the board's right, as one facing it sees it
		Vector2 fwd = (cos(angle), sin(angle));
		for (int i = 0; i < ROWS; i++)
		{
			double ly = row0 + rowH * i + RowMiddle();          // the lamp's middle, down from the top
			Vector2 xy = pos.xy + right * (lampX - w / 2) * sc + fwd * 0.75;
			double z = pos.z + (h - ly - lampD / 2) * sc;
			let l = AjarCrewLamp(Spawn("AjarCrewLamp", (xy, z)));
			if (!l) continue;
			l.angle = angle;
			l.scale = (sc * lampD / LAMP_D, sc * lampD / LAMP_D);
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
		if (!plates.Size())
		{
			let it = ThinkerIterator.Create("AjarRigPlate");
			AjarRigPlate pl;
			while (pl = AjarRigPlate(it.Next())) if (pl.args[0] >= 1 && pl.args[0] <= ROWS && pl.args[3] == args[0]) plates.Push(pl);
		}
		int n = 0;
		for (int i = 0; i < th.crewPosts.Size() && n < lamps.Size(); i++)
		{
			let p = th.crewPosts[i];
			if (!p || p.args[0] != args[0]) continue;
			int f = on ? Lamp(th, th.crewWait ? p.lastState : p.state) : AjarCrewLamp.DARK;    // (crew.zs: the last go's while it waits)
			if (lamps[n]) lamps[n].Show(f);
			n++;
			for (int j = 0; j < plates.Size(); j++) if (plates[j] && plates[j].args[0] == n && plates[j].lamp) plates[j].lamp.Show(f);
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
	const LAMP_SCALE = 1.875;   // its post's lamp: 1.5 times the board's (tools/gfx_rig.py: POST_LAMP_SCALE)
	const START = 7;            // args[0] (and its frame, H): the plate START (tools/map_rig.py: START_PLATE)
	AjarCrewLamp lamp;

	Default { Radius 8; Height 16; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States
	{
	Spawn:
		AJKP A -1;
		Stop;
	Names:                      // only so that these are loaded
		AJKP BCDEFGH -1;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == START) { frame = START; return; }
		if (args[0] < 1 || args[0] > 6) return;
		frame = args[0];
		Vector2 right = (cos(angle + 90), sin(angle + 90));     // the plate's right, as one facing it sees it
		Vector2 fwd = (cos(angle), sin(angle));
		lamp = AjarCrewLamp(Spawn("AjarCrewLamp", (pos.xy + right * args[1] + fwd * 0.75, pos.z + args[2])));
		if (lamp) { lamp.angle = angle; lamp.scale = (LAMP_SCALE, LAMP_SCALE); }
	}

	// (the tests) its lamp's frame, -1 if none
	int LampFrame() { return lamp ? lamp.frame : -1; }
}
