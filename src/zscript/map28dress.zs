// MAP28: the dressing of the goods cellar and the exit (task map28-dress-b, 2026-12-11; PLAN.md, "MAP28: the dressing of
// the goods cellar and the exit"; tools/map_return_square.py office_furniture). Things of the dressing alone.

// THEN, the line office: the night clerk's desk lamp on the desk's pedestal (a brass stem, its green shade lit), its
// pool of light the office's sectors' (sprite AJ8L, drawn at twice the size: tools/gfx_return_dressb.py desk_lamp)
class Map28DeskLamp : Actor
{
	Default { Radius 6; Height 16; Scale 0.5; +NOBLOCKMAP +NOINTERACTION +DONTSPLASH }
	States { Spawn: AJ8L A -1 Bright; Stop; }
}

// THEN, the theatre's foyer by night (task map28-mends, 2026-12-26; PLAN.md, "MAP28: the walk's mends";
// tools/map_return_theatre.py night_light): the standard lamp, a silk shade on a gilt column, to a body what the floor lamp
// it stands for was (Doom's 2028: 16 wide, 48 high, solid)
class Map28FoyerLamp : Actor
{
	Default { Radius 16; Height 48; ProjectilePassHeight -16; Scale 0.5; +SOLID }
	States { Spawn: AJ8M A -1 Bright; Stop; }
}

// ... and the gilt bracket on the walls, two shaded candle lamps (its height the map's)
class Map28WallLamp : Actor
{
	Default { Radius 2; Height 8; Scale 0.5; +NOGRAVITY +NOBLOCKMAP +NOINTERACTION +DONTSPLASH }
	States { Spawn: AJ8M B -1 Bright; Stop; }
}

// The porters' store in the cave (PLAN.md, "Look: MAP28"; tools/look28.py, tools/gfx_look28_goods.py): the barrels, the
// sacks, the coil of rope THEN (A..D) and what is left of them NOW (E..I), Wavefront models (their MODELDEF is made with
// them: modeldef.look28). args[0] which, args[1] the height of the store's floor, which the model is measured from: the
// low bodies that stop the player stand inside them. Nothing to touch.
class Map28Goods : Actor
{
	Default
	{
		Radius 8;
		Height 8;
		RenderRadius 64;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT
	}
	States
	{
	Spawn:
		AJ8Q ABCDEFGHI 0;
	Stand:
		AJ8Q # -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetStateLabel("Stand");
		frame = clamp(args[0], 0, 8);
		SetZ(args[1]);
		ClearInterpolation();
	}
}
