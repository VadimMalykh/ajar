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
	// tools/gfx_return_depot.py make_last); 6: MAP30 THEN, the afternoon of MAP29's day, look 1's post, its clock at half
	// past three (frame L, tools/gfx_asyouwere.py stand_then)
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 4) frame = 3;
		else if (args[0] == 5) frame = 4;
		else if (args[0] == 6) frame = 11;
	}
}

class AjarTownKit : AjarTownDecor           // the depot's: by the fitters' bench, and in its west half
{
	Default { Height 30; }
	States { Spawn: AJJK A -1; Stop; }
}

// (MAP22's fitters' stand under the tag THEN, Map22Stand: since 2026-12-11 a body of sectors and 3D floors, MAP28's
// door rest, tools/dress28.py; tools/map_dayreturn.py STAND22)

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
