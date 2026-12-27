// The bus's doorways (AJAR_BUSDOOR, tools/look_busdoor.py; PLAN.md, "Look: MAP28", "The bus's doorways"): what stands out of
// a bus's side round a fixed doorway in it (the rubber edge, the step's nosing, the grab rails; or the ring of black
// steel; or the mahogany frame): a Wavefront model each (tools/gfx_busdoor.py; their MODELDEF is made with them:
// modeldef.busdoor), at the mouth's middle 2 before the face, its angle the way the face looks. args[0] which. Nothing
// touches it: the way in is as wide as it was. With AJAR_BUSDOOR=0 no map has one.
//
// args[1]: the doorway has a shutter or a blind that is down at the map's start (MAP29's door 4 on the 13th, LINE 2 and
// LINE 5 in MAP28), its face this far behind the bus's. While it is not right up the doorway is as the bus's other doors:
// the body is not shown, and the bit of the way in before the shutter is as the map has it, the plain steel. Once it is up
// the body is there and that bit wears the look, which its sector and its walls carry (user_bd..., look_busdoor.py).
class BusDoorBody : Actor
{
	const UP = 90;                 // the room under a shutter that is up (96, the door's height)
	Sector room, shut;             // before the shutter, and the shutter's place
	Vector2 shutAt;
	bool worn;
	Array<int> walls;              // the room's sides that carry the look, and what they showed
	Array<String> wallWas;
	Array<double> xWas, yWas;
	String floorWas, soffitWas;
	double floorX, floorY;
	int lightWas;

	Default
	{
		Radius 8;
		Height 8;
		RenderRadius 128;
		+NOINTERACTION +NOBLOCKMAP +NOGRAVITY +DONTSPLASH +NOTELEPORT
	}
	States
	{
	Spawn:
		AJ8U ABCDEFGHIJKLMNOPQRSTUVWXYZ 0;
	Stand:
		AJ8U # -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetStateLabel("Stand");
		frame = clamp(args[0], 0, 25);
		ClearInterpolation();
		if (args[1] <= 0) return;
		bInvisible = true;
		Vector2 inward = -AngleToVector(angle);              // (the body stands 2 before the face)
		room = level.PointInSector(pos.xy + inward * (2 + args[1] / 2.));
		shutAt = pos.xy + inward * (4 + args[1]);
		shut = level.PointInSector(shutAt);
		for (int i = 0; i < room.lines.Size(); i++)
			for (int k = 0; k < 2; k++)
			{
				Side sd = room.lines[i].sidedef[k];
				if (!sd || sd.sector != room || sd.GetUDMFString('user_bdtex') == "") continue;
				walls.Push(sd.Index());
				wallWas.Push(TexMan.GetName(sd.GetTexture(Side.bottom)));
				xWas.Push(sd.GetTextureXOffset(Side.bottom));
				yWas.Push(sd.GetTextureYOffset(Side.bottom));
			}
		floorWas = TexMan.GetName(room.GetTexture(Sector.floor));
		floorX = room.GetXOffset(Sector.floor);
		floorY = room.GetYOffset(Sector.floor);
		if (room.Get3DFloorCount()) soffitWas = TexMan.GetName(room.Get3DFloor(0).model.GetTexture(Sector.floor));
		lightWas = room.lightlevel;
		if (ShutterUp()) Wear(true);
	}

	// The shutter is a head over its place (MAP29) or its place's own floor (MAP28's blinds): up when there is a door's
	// height between the two.
	bool ShutterUp()
	{
		double top = shut.ceilingplane.ZAtPoint(shutAt);
		for (int i = 0; i < shut.Get3DFloorCount(); i++) top = min(top, shut.Get3DFloor(i).bottom.ZAtPoint(shutAt));
		return top - shut.floorplane.ZAtPoint(shutAt) >= UP;
	}

	static TextureID Tex(String n) { return TexMan.CheckForTexture(n, TexMan.Type_Any); }

	void Wear(bool look)
	{
		worn = look;
		bInvisible = !look;
		for (int i = 0; i < walls.Size(); i++)
		{
			Side sd = level.sides[walls[i]];
			sd.SetTexture(Side.bottom, Tex(look ? sd.GetUDMFString('user_bdtex') : wallWas[i]));
			sd.SetTextureXOffset(Side.bottom, look ? sd.GetUDMFFloat('user_bdx') : xWas[i]);
			sd.SetTextureYOffset(Side.bottom, look ? sd.GetUDMFFloat('user_bdy') : yWas[i]);
		}
		room.SetTexture(Sector.floor, Tex(look ? room.GetUDMFString('user_bdfloor') : floorWas));
		room.SetXOffset(Sector.floor, look ? room.GetUDMFFloat('user_bdx') : floorX);
		room.SetYOffset(Sector.floor, look ? room.GetUDMFFloat('user_bdy') : floorY);
		// the soffit is the bottom of the bus over the room, a head of its own (ajarmap.bus_body)
		if (room.Get3DFloorCount())
			room.Get3DFloor(0).model.SetTexture(Sector.floor, Tex(look ? room.GetUDMFString('user_bdceil') : soffitWas));
		room.SetLightLevel(look ? room.GetUDMFInt('user_bdlight') : lightWas);
	}

	override void Tick()
	{
		Super.Tick();
		if (args[1] > 0 && shut && ShutterUp() != worn) Wear(!worn);
	}
}
