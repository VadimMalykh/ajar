// MAP27's eve: its own things (PLAN.md, "MAP27: the eve's own things, the board (built 2026-12-06)"). tools/eve27.py
// places them by the switch AJAR_THINGS27 and its table (as chosen: none); tools/gfx_eve27.py draws their sprites.
// A build with every row off places none: the level is as it was.
//   args[0]  the thing's picture: sprite AJEA, AJEB, AJEC, AJED, AJEE by args[0] / 26, frame args[0] % 26 (gfx_eve27.ART's
//            order); -1: none (an unseen block, AjarEve27Solid only)
//   args[1]  its scale in hundredths (0: as drawn)
//   args[2], args[3]  AjarEve27Solid: its radius and height
//   args[4]  1: a thing of the door's tests (AJAR_DOORTEST27), not of the eve's rows (the tests count them by it)
// Its foot stands at its height over the floor (the thing's UDMF height). Not shot, no tid, counted for nothing.
class AjarEve27 : Actor            // a thing that stands free and turns to the eye (a sprite)
{
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+NOGRAVITY
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
	}
	States
	{
	Spawn:
		AJEA A -1;
		Stop;
	Sprites:           // only so that these sprites are loaded
		AJEB A -1;
		AJEC A -1;
		AJED A -1;
		AJEE A -1;
		AJHG A -1;         // (The Chasm's door with the gauges: hinge.zs ShowDoor, by AjarEve27Log.Tests)
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const name sprs[] = { 'AJEA', 'AJEB', 'AJEC', 'AJED', 'AJEE' };     // (gfx_eve27.SPRS)
		if (args[0] < 0) { bInvisible = true; return; }
		sprite = GetSpriteIndex(sprs[clamp(args[0] / 26, 0, sprs.Size() - 1)]);
		frame = args[0] % 26;
		if (args[1] > 0) Scale = (args[1] / 100., args[1] / 100.);
	}
}

class AjarEve27Wall : AjarEve27    // a thing on a wall or flat against it: a wall sprite, its angle away from the wall
{
	Default
	{
		+WALLSPRITE
	}
}

class AjarEve27Solid : AjarEve27   // a thing that stands in the way: solid, its size by args[2], args[3]
{
	Default
	{
		-NOBLOCKMAP
		-NOINTERACTION
		+SOLID
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_SetSize(args[2] > 0 ? args[2] : 16, args[3] > 0 ? args[3] : 56);
	}
}

// MAP27, The Chasm's door: the Institute's tests of it (PLAN.md, "MAP27: the door's tests, the board (built
// 2026-12-06)"; tools/eve27.py doortests, by the switch AJAR_DOORTEST27). The eve's start sector's user_doortest27 holds
// what is built: 1 A (the test station, its log page with text 1), 2 its log with text 2, 4 B (the gauges on The Chasm's
// door: hinge.zs ShowDoor and Hand show AJHG, AJHHG6 on the eve), 8 C (the time ruler), 16 D (the study: The Chasm's
// door leans in the console room, at user_doorleanx, user_doorleany of the same sector, MAP10's; A's station beside
// it); 0 in a level built without.
class AjarEve27Flat : AjarEve27    // a thing lying on the floor: a flat sprite, laid along its angle (the line, its coil)
{
	Default
	{
		+FLATSPRITE
	}
}

class AjarEve27Log : AjarEve27Wall // the log page (a wall thing): USE shows its entries in turn, the last then the first
{
	int reads;                     // USEs so far (the entry shown is reads % its entries)

	Default
	{
		Radius 14;
		Height 52;
		-NOBLOCKMAP
		-NOINTERACTION
	}
	clearscope static int Tests()
	{
		int v = 0;
		for (int i = 0; i < level.sectors.Size(); i++) v = max(v, level.sectors[i].GetUDMFInt('user_doortest27'));
		return v;
	}
	// D: where The Chasm's door leans on the eve as the level begins, in MAP10's numbers (eve27.py STUDY_LEAN); (0, 0)
	// when D is not built (it leans in the cave)
	clearscope static Vector2 StudyLean()
	{
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if (s.GetUDMFInt('user_doortest27') & 16) return (s.GetUDMFInt('user_doorleanx'), s.GetUDMFInt('user_doorleany'));
		}
		return (0, 0);
	}
	// the log's texts: version 1 four entries, version 2 one (args[2]); broken into lines for the screen only
	clearscope static int Entries(int v) { return v == 2 ? 1 : 4; }
	clearscope static string Entry(int v, int k)
	{
		static const string one[] = {
			"Door 5. Test 1. Two clocks set together.\nOne carried through and kept there an hour.\nBrought back, they agree.",
			"Test 2. The ten-year door moves the clock\nten years. This door does not move it at all.",
			"Test 3. Four hundred yards of line paid out\nthrough it. The line is not in the house,\nnor under it.",
			"So: not another year. Another place.\nIt has no date of ours."
		};
		if (v == 2) return "Door 5. We carried a clock through and back:\nit kept our time.\nThis door goes to no other year.\nIt goes somewhere else.";
		return one[k % 4];
	}
	override bool Used(Actor user)
	{
		let pm = PlayerPawn(user);
		if (!pm || !pm.player) return false;
		int v = args[2] == 2 ? 2 : 1;
		string s = Entry(v, reads % Entries(v));
		reads++;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(s);
		else Console.MidPrint(smallfont, s);
		return true;
	}
}

// D, the study: a work lamp on its stand (a free thing), its light a spot along its angle, a little down, on The
// Chasm's door; the jar of The Chasm's slime among the finds, glowing faintly green
class AjarEve27Lamp : AjarEve27
{
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_AttachLight('lamp', DynamicLight.PointLight, Color(255, 255, 234, 196), 240, 240, DynamicLight.LF_SPOT | DynamicLight.LF_ATTENUATE, (0, 0, 72), 0, 12, 28, 12);
	}
}

class AjarEve27Glow : AjarEve27
{
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_AttachLight('glow', DynamicLight.PointLight, Color(255, 88, 224, 64), 36, 36, DynamicLight.LF_ATTENUATE, (0, 0, 12));
	}
}
