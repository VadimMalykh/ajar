// MAP22's decor THEN (tools/look22.py places them, tools/gfx_look22_<n>.py paints them): sprites in one of three
// looks, args[0] the look (1 Working Day, 2 Holiday, 3 New Town): frame A, B, C. Only THEN, only in a look's build
// (AJAR_TOWN). Not solid, not shot, no tid, counted for nothing: the level plays as without them.
class AjarTownDecor : Actor
{
	Default
	{
		Radius 8;
		Height 16;
		+NOBLOCKMAP
		+DONTSPLASH
		+NOTAUTOAIMED
		+NOINTERACTION
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 1, 3) - 1;
	}
}

class AjarTownTub : AjarTownDecor           // something planted: between the benches, by the museum's door
{
	Default { Height 30; }
	States { Spawn: AJJT A -1; Stop; }
}

class AjarTownBin : AjarTownDecor           // a litter bin at a bench's outer end
{
	Default { Height 32; }
	States { Spawn: AJJB A -1; Stop; }
}

class AjarTownStand : AjarTownDecor         // a tall thing on a post, one at each stop
{
	Default { Height 100; }
	States { Spawn: AJJS A -1; Stop; }
	// args[0] 4: MAP10's stop by the shelter (tools/map_hinges10.py), look 1's post forty years on, its clock stopped at
	// a quarter to twelve (frame D, tools/gfx_square.py; PLAN.md, "Every stopped clock at 11:45"); 5: MAP28's last part,
	// the same stop on the night of the 13th, look 1's post new, its clock at a quarter to twelve, 23.45 (frame E,
	// tools/gfx_return_depot.py make_last)
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 4) frame = 3;
		else if (args[0] == 5) frame = 4;
	}
}

class AjarTownKit : AjarTownDecor           // the depot's: by the fitters' bench, and in its west half
{
	Default { Height 30; }
	States { Spawn: AJJK A -1; Stop; }
}

// The fitters' stand THEN under their tag in the depot's north wall (tools/map_dayreturn.py STAND22): MAP28 leaves the
// clocked door on it the night before (night.zs NightStand; tools/map_return_depot.py, the stand), so MAP22 shows the
// same rail and trestles (tools/gfx_night.py's drawings, sprites AJWS A and B). In every build, look or none; decor
// only: wall sprites, not solid, counted for nothing. args[0] 0 the rail from the front (112 wide, as MAP28's: facing
// the yard), 1 a trestle from the side (20 deep: from the rail back to the wall).
class Map22Stand : Actor
{
	Default { Radius 4; Height 72; +NOBLOCKMAP +NOGRAVITY +WALLSPRITE +DONTSPLASH +NOTAUTOAIMED +NOINTERACTION }
	States { Spawn: AJWS A -1; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = args[0] ? 1 : 0;
		scale.x = args[0] ? 20. / 24 : 112. / 128;
	}
}

// The old bones of MAP22's key-keepers in the early levels (tools/map_hinges2.py, 3, 6 and 10; ajarmap.BONES_T): a
// monster dead forty years, as AjarThenHandler.OldCorpse (then.zs) shows one: the last frame of its class's Death
// state, its scale, in AjarDust, on the floor where it is placed. args[0] whose (Whose()). Seen early, explained in
// MAP22 (PLAN.md, "Seen early, explained later"). A prop: not solid, not shot, not a monster, counted for nothing.
class AjarOldBones : Actor
{
	Default { Radius 8; Height 16; +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +DONTSPLASH +NOTAUTOAIMED }
	States { Spawn: TNT1 A -1; Stop; }

	static Class<Actor> Whose(int n)
	{
		switch (n)
		{
		case 1: return "BaronOfHell";
		case 2: return "Fatso";
		}
		return null;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		Class<Actor> cls = Whose(args[0]);
		if (!cls) { Destroy(); return; }
		let d = GetDefaultByType(cls);
		State s = d.FindState("Death");
		for (int k = 0; s && s.Tics != -1 && k < 64; k++) s = s.NextState;
		if (!s) { Destroy(); return; }
		sprite = s.sprite;
		frame = s.Frame;
		scale = d.Scale;
		A_SetTranslation('AjarDust');
		SetZ(CurSector.floorplane.ZAtPoint(pos.xy));
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info old bones of a %s at (%.0f,%.0f)", cls.GetClassName(), pos.x, pos.y);
	}
}
