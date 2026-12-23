// MAP28's calibration room, and the lab QUARTER's (tools/check_frame.py; PLAN.md, "MAP28: the check frame and rig 2, as
// built"): what stands on and round the check frame and rig 2 that is no block of the map: models (tools/gfx_bench.py,
// src/modeldef.txt), nothing to touch. The hum while a door hangs in the check frame: quarter.zs, FrameHum.
//   args[0]  0 rig 2's cage, 1 the catch pole, 2 the check trays with the paper in IN (the 15th), 3 in OUT (the 13th),
//            4 the check frame's dials and cables (the 15th), 5 its open posts (the 13th), 6 its lamp, lit
class AjarBenchPart : Actor
{
	const LAMP = 6;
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
		AJ8R ABCDEFG 0;
	Stand:
		AJ8R # -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		SetStateLabel("Stand");
		frame = clamp(args[0], 0, LAMP);
		if (frame != LAMP) return;
		bBright = true;
		A_AttachLight('lamp', DynamicLight.PointLight, "ff b4 48", 40, 40, 0, (0, 0, 8));
	}
}
