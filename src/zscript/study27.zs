// MAP27's eve, the study (PLAN.md, "MAP27: the study, Doom's own things (Vadim, 2026-12-07; a board, nothing
// merged)"; tools/eve27.py study27 places it, by the switch AJAR_DOORTEST27; tools/gfx_study27.py draws its parts).
// The Chasm's door leans in the console room, and round it stand Doom's own things that the Institute brought back
// through it, each on a plinth with a numbered tag: id's own actors (AjarStudy27 spawns them on their plinths, held
// there: NOGRAVITY), but the barrel (a copy that takes shots and does not explode); two fragments of Doom's walls on
// pallets (The Chasm's switch, its face AjarStudy27Switch; a marble block), boxes of parts; and on a trestle table the
// small things behind their cards (the POISON sign, a computer screen, the lost soul under its bell: AjarStudy27Part,
// sprites of id's pictures). The log page lies on the room's desk.
// The eve's start sector holds what is built (user_study27: 1 the study, 2 the log's second text, 4 no log page; 0 in
// a level built without) and where The Chasm's door leans (user_doorleanx, user_doorleany: MAP10's numbers).
class AjarStudy27 : Actor          // one of Doom's things on its plinth: args[0] which (gfx_study27.THINGS' order)
{
	Actor thing;                   // id's actor, standing on the plinth (the tests find it here)

	Default
	{
		Radius 4;
		Height 4;
		+NOBLOCKMAP
		+NOGRAVITY
		+NOINTERACTION
		+DONTSPLASH
		+NOTAUTOAIMED
		+INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
	clearscope static int Bits()
	{
		int v = 0;
		for (int i = 0; i < level.sectors.Size(); i++) v = max(v, level.sectors[i].GetUDMFInt('user_study27'));
		return v;
	}
	// where The Chasm's door leans on the eve as the level begins when the study is built, in MAP10's numbers
	// (eve27.py STUDY_LEAN); (0, 0) when it is not (the door leans in the cave)
	clearscope static Vector2 Lean()
	{
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if (s.GetUDMFInt('user_study27') & 1) return (s.GetUDMFInt('user_doorleanx'), s.GetUDMFInt('user_doorleany'));
		}
		return (0, 0);
	}
	clearscope static class<Actor> Kind(int k)
	{
		switch (k)
		{
		case 0: return "TechLamp";
		case 1: return "AjarStudy27Barrel";
		case 2: return "SkullColumn";
		case 3: return "GreenTorch";
		case 4: return "TallGreenColumn";
		case 5: return "ShortBlueTorch";
		}
		return null;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		class<Actor> c = Kind(args[0]);
		if (!c) return;
		thing = Spawn(c, pos, NO_REPLACE);
		if (!thing) return;
		thing.bNoGravity = true;          // (on the plinth: as placed)
		thing.angle = angle;
		thing.SpawnPoint = pos;
		// Doom's lamps and firesticks give light (as GZDoom's own lights for them): the techno lamp's on the door, a
		// spot along its angle, and a little glow round its head; the firesticks their flames' colour
		if (args[0] == 0)
		{
			thing.A_AttachLight('study', DynamicLight.PointLight, Color(255, 214, 226, 255), 340, 340, DynamicLight.LF_SPOT | DynamicLight.LF_ATTENUATE, (0, 0, 72), 0, 18, 34, 6);
			thing.A_AttachLight('head', DynamicLight.PointLight, Color(255, 200, 214, 255), 56, 56, DynamicLight.LF_ATTENUATE, (0, 0, 72));
		}
		else if (args[0] == 3) thing.A_AttachLight('flame', DynamicLight.PointLight, Color(255, 96, 255, 96), 80, 80, DynamicLight.LF_ATTENUATE, (0, 0, 80));
		else if (args[0] == 5) thing.A_AttachLight('flame', DynamicLight.PointLight, Color(255, 96, 128, 255), 60, 60, DynamicLight.LF_ATTENUATE, (0, 0, 60));
	}
}

class AjarStudy27Barrel : ExplosiveBarrel   // the barrel: id's own to look at; a shot hits it and nothing comes of it
{
	int hits;                      // the damage it was dealt, counted (the tests)

	override int DamageMobj(Actor inflictor, Actor source, int damage, Name mod, int flags, double angle)
	{
		hits++;
		return 0;
	}
}

// a part of a plinth, the switch's slab, a tag: args[0] the picture (sprite AJYA, AJYB by args[0] / 26, frame
// args[0] % 26: gfx_study27.index), args[1] its scale in hundredths (0: as drawn). Not shot, in nobody's way (a
// plinth's solid part is AjarEve27Solid, unseen).
class AjarStudy27Part : Actor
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
		AJYA A -1;
		Stop;
	Sprites:           // only so that these sprites are loaded
		AJYB A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const name sprs[] = { 'AJYA', 'AJYB' };     // (gfx_study27.SPRS)
		sprite = GetSpriteIndex(sprs[clamp(args[0] / 26, 0, sprs.Size() - 1)]);
		frame = args[0] % 26;
		if (args[1] > 0) Scale = (args[1] / 100., args[1] / 100.);
	}
}

class AjarStudy27PartWall : AjarStudy27Part
{
	Default
	{
		+WALLSPRITE
	}
}

class AjarStudy27PartFlat : AjarStudy27Part
{
	Default
	{
		+FLATSPRITE
	}
}

class AjarStudy27Switch : AjarStudy27PartWall   // the switch's face (SW1BLUE): USE throws it (SW2BLUE), USE again back
{
	int uses;

	Default
	{
		Radius 24;
		Height 128;
		-NOBLOCKMAP
		-NOINTERACTION
	}
	bool Thrown() { return frame == 1; }
	override bool Used(Actor user)
	{
		if (!PlayerPawn(user)) return false;
		uses++;
		frame = Thrown() ? 0 : 1;
		A_StartSound("switches/normbutn", CHAN_VOICE);
		return true;
	}
}

class AjarStudy27Log : AjarStudy27PartFlat     // the log page lying on the desk: USE shows its entries in turn
{
	int reads;                     // USEs so far (the entry shown is reads % its entries)

	Default
	{
		Radius 12;
		Height 24;
		-NOBLOCKMAP
		-NOINTERACTION
	}
	// the log's texts (args[2]: 1 four entries, 2 one); broken into lines for the screen only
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
