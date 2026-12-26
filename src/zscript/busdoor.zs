// The bus's doorways (AJAR_BUSDOOR, tools/look_busdoor.py; PLAN.md, "Look: MAP28", "The bus's doorways"): what stands out of
// a bus's side round a fixed doorway in it (the rubber edge, the step's nosing, the grab rails; or the ring of black
// steel; or the mahogany frame): a Wavefront model each (tools/gfx_busdoor.py; their MODELDEF is made with them:
// modeldef.busdoor), at the mouth's middle 2 before the face, its angle the way the face looks. args[0] which. Nothing
// touches it: the way in is as wide as it was. With the switch unset no map has one.
class BusDoorBody : Actor
{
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
	}
}
