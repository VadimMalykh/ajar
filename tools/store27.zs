// MAP27's store, idea 1, the fitters' shop (PLAN.md, "MAP27: the store, two other ideas, the board (built
// 2026-12-06)"): the workbench in each bay as a body of sprites with fixed directions. Not in src/: tools/gfx_eve27.py
// puts this file into the package as zscript/store27.zs (and its include and editor numbers, 20310 to 20312) only
// when the store's idea asks for it (eve27.store() 1), so that idea 0's package is main's file for file.
//   args[0]  the frame of sprite AJES (gfx_eve27.BODY's order)
// Its foot (a flat one: its middle) at its height over the floor (the thing's UDMF height). Not shot, no tid, counted
// for nothing; nothing in the way (the bench's solid part is AjarEve27Solid, unseen).
class AjarStore27 : Actor              // a thing standing free, turning to the eye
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
		AJES A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 25);
	}
}

class AjarStore27Wall : AjarStore27    // a plane standing upright, facing its angle (the bench's front, back, ends)
{
	Default
	{
		+WALLSPRITE
	}
}

class AjarStore27Flat : AjarStore27    // a plane lying flat (the bench's top, its shelf)
{
	Default
	{
		+FLATSPRITE
	}
}
