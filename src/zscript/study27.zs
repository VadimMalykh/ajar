// MAP27's eve, the study (PLAN.md, "MAP27: the study, Doom's own things (Vadim, 2026-12-07; a board, nothing
// merged)" and its pick; tools/eve27.py study27 places it; tools/gfx_study27.py draws its parts).
// The Chasm's door leans in the console room, and round it stand Doom's own things that the Institute brought back
// through it, each on a plinth with a numbered tag: id's own actors (AjarStudy27 spawns them on their plinths, held
// there: NOGRAVITY), but the barrel (a copy that takes shots and does not explode); two fragments of Doom's walls on
// pallets (a switch, SW1COMP, its face AjarStudy27Switch; a marble block), boxes of parts; and on a trestle table the
// small things behind their cards (the POISON sign, a computer screen, the lost soul under its bell: AjarStudy27Part,
// sprites of id's pictures). The log page lies on the room's desk.
// MAP23's specimen room THEN is the same room before (tools/spec23.py): the same parts, AJYC's and its own log pages.
// Its three things (ROSIE's collar, DUKE's horn, TINY's prints, AJYC's) stand on the eve too, numbers 1 to 3 as there;
// the site's finds are 4 to 10 and 12 to 14 (since 2026-12-23; tools/eve27.py STUDY), the skull 11 in both.
// The eve's start sector says that it is built (user_study27 1) and where The Chasm's door leans (user_doorleanx,
// user_doorleany: MAP10's numbers; tools/map_vacant.py LEAN[5]).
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
	// where The Chasm's door leans on the eve as the level begins, in MAP10's numbers (map_vacant.py LEAN[5])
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

// a part of a plinth, the switch's slab, a tag: args[0] the picture (sprite AJYA, AJYB, AJYC by args[0] / 26, frame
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
		AJYC A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const name sprs[] = { 'AJYA', 'AJYB', 'AJYC' };     // (gfx_study27.SPRS; AJYC: MAP23's specimen room's, gfx_spec23)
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

class AjarStudy27Switch : AjarStudy27PartWall   // the switch's face (SW1COMP): USE throws it (SW2COMP), USE again back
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
{                                  // (args[2] 1: MAP23's: the same room and section, seventy years before)
	int reads;                     // USEs so far (the entry shown is reads % the entries: 6, MAP23's 4)

	Default
	{
		Radius 12;
		Height 24;
		-NOBLOCKMAP
		-NOINTERACTION
	}
	// the log's entries; broken into lines for the screen only. The fourth since 2026-12-08 (The Chasm shares our clock,
	// map27.zs; it said "It has no date of ours."): a first wording, Vadim's to change.
	// The fifth since 2026-12-22 (the fire door 166 burst by the leaf hung outside the wing: map27.zs); the sixth
	// too (the gate, which the row begun by the fifth's leaf makes: PLAN.md, the full version, part 2, point 3).
	clearscope static string Entry(int k)
	{
		static const string entries[] = {
			"Door 5. Test 1. Two clocks set together.\nOne carried through and kept there an hour.\nBrought back, they agree.",
			"Test 2. The ten-year door moves the clock\nten years. This door does not move it at all.",
			"Test 3. Four hundred yards of line paid out\nthrough it. The line is not in the house,\nnor under it.",
			"So: not another year. Another place.\nThe same day there as here.",
			"What comes through keeps to the rooms\nround its door. The fire door has held.\nNo door found on the site leaves this wing.",
			"The three doors are one gate. The row in the\ntrials hall was built for it. All three hung:\nnot tried. Not to be tried."
		};
		return entries[k % entries.Size()];
	}
	// MAP23's, the keepers' specimen room THEN (PLAN.md, "MAP23: the keepers' specimen room")
	clearscope static string Entry23(int k)
	{
		static const string entries[] = {
			"Specimens. We keep, weigh and number.\nWhat is kept of them stands on the row.\nThe row was built longer than we need.",
			"The skull under glass came through rig 2\nalight. Never alive, that we could tell.\nIt is on no intake board. It still burns.",
			"Rigs 3 to 5 give the run's own kind, always.\nEach comes through with our number on it\nalready. We have branded none of them.",
			"So: they were kept here. By us, it seems,\nand left. Nobody has asked when."
		};
		return entries[k % entries.Size()];
	}
	override bool Used(Actor user)
	{
		let pm = PlayerPawn(user);
		if (!pm || !pm.player) return false;
		string s = args[2] == 1 ? Entry23(reads) : Entry(reads);
		reads++;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(s);
		else Console.MidPrint(smallfont, s);
		return true;
	}
}
