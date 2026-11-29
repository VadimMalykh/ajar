// MAP33's detail (tools/detail33.py places them, tools/gfx_detail33.py paints them): sprites only, not solid, not
// shot, no tid, no special, counted for nothing, so the level plays as without them. Only the detail's build
// (AJAR_DETAIL not 0) places them.
//   args[0]  the frame of AJ3D: A a floodlight on a wall, B a lamp hanging from a roof truss, C a valve wheel
class AjarDecor33 : Actor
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
	States { Spawn: AJ3D A -1 Bright; Stop; }
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 25);
	}
}
