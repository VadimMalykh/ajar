// MAP25's decor (tools/look25.py places them, tools/gfx_look25.py and gfx_look25_<n>.py say what they are; the leak
// shows and hides them: leak.zs, AjarLeakHandler.Decor). Sprites only: not solid, not shot, no tid, no special,
// counted for nothing, so the level plays as without them. Only a look's build (AJAR_LOOK25 not 0) places them.
//   args[0]  what it is: AjarDecor25 the frame of AJ5Z (the Institute's own, painted by gfx_look25.py: A = 0);
//            AjarDecorDoom the index into KINDS below (the IWAD's own sprites, by name: never copied)
//   args[1]  when it stands: 0 always (THEN's things), 1 NOW only while its region is not taken (an Institute
//            wreck), 2 NOW only while its region is taken (Doom's)
// tools/look25.py reads the table KINDS (the names between quotes, in order) to number Doom's kinds: a kind is
// added at the end of all four arrays, never in the middle.
class AjarDecor25 : Actor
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
	States { Spawn: AJ5Z A -1; Stop; }
	int When() { return args[1]; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 25);
		if (args[1] == 2) bInvisible = true;          // Doom's, until the leak says its region is taken
	}
}

class AjarDecorDoom : AjarDecor25
{
	// Doom II's decorations by sprite name; ANIM their frames in turn (TICS each), HANG Doom's height of a thing
	// that hangs from the ceiling (its top at the ceiling), 0 for one on the floor
	static const name KINDS[] = {
		'TLMP', 'TLP2', 'COLU', 'ELEC', 'CAND', 'CBRA', 'TRED', 'TBLU', 'TGRN', 'SMRT', 'SMBT', 'SMGT',
		'COL1', 'COL2', 'COL3', 'COL4', 'COL5', 'COL6', 'CEYE', 'FSKU', 'TRE1', 'TRE2', 'SMIT', 'FCAN',
		'GOR1', 'GOR2', 'GOR3', 'GOR4', 'GOR5', 'HDB1', 'HDB2', 'HDB3', 'HDB4', 'HDB5', 'HDB6',
		'POL1', 'POL2', 'POL3', 'POL4', 'POL5', 'POL6', 'POB1', 'POB2', 'BRS1',
		'PLAY', 'POSS', 'SPOS', 'TROO', 'SARG', 'HEAD', 'BAR1'
	};
	static const string ANIM[] = {
		"ABCD", "ABCD", "A", "A", "A", "A", "ABCD", "ABCD", "ABCD", "ABCD", "ABCD", "ABCD",
		"A", "A", "A", "A", "AB", "A", "ABCB", "ABC", "A", "A", "A", "ABC",
		"ABCB", "A", "A", "A", "A", "A", "A", "A", "A", "A", "A",
		"A", "A", "AB", "A", "A", "AB", "A", "A", "A",
		"N", "L", "L", "M", "N", "L", "AB"
	};
	static const int TICS[] = {
		4, 4, 0, 0, 0, 0, 4, 4, 4, 4, 4, 4,
		0, 0, 0, 0, 14, 0, 6, 6, 0, 0, 0, 4,
		8, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
		0, 0, 6, 0, 0, 6, 0, 0, 0,
		0, 0, 0, 0, 0, 0, 6
	};
	static const int HANG[] = {
		0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
		0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
		68, 84, 84, 68, 52, 88, 88, 64, 64, 64, 64,
		0, 0, 0, 0, 0, 0, 0, 0, 0,
		0, 0, 0, 0, 0, 0, 0
	};
	int kind, step;
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		kind = clamp(args[0], 0, KINDS.Size() - 1);
		sprite = GetSpriteIndex(KINDS[kind]);
		frame = ANIM[kind].ByteAt(0) - 65;
		if (HANG[kind]) SetZ(ceilingz - HANG[kind]);
	}
	override void Tick()
	{
		int n = ANIM[kind].Length();
		if (n < 2 || TICS[kind] <= 0 || bInvisible || level.maptime % TICS[kind]) return;
		step = (step + 1) % n;
		frame = ANIM[kind].ByteAt(step) - 65;
	}
}
