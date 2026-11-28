// MAP24's decor (tools/look24.py places them, tools/gfx_look24_<n>.py paints them): sprites in one of four looks,
// args[0] the look (1 The Proving House, 2 The Long Watch, 3 The Exposure Station, 4 The Institute), args[1] the time
// (0 NOW, 1 THEN, 2 BEFORE). Frames A, B, C (BEFORE, THEN, NOW) in look 1, D, E, F in look 2, G, H, I in look 3,
// J, K, L in look 4 (it has no BEFORE: J is never drawn). Not solid, not
// shot, no tid, counted for nothing: the level plays as without them. Only a look's build places them.
class AjarHangingDecor : Actor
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
		frame = (clamp(args[0], 1, 4) - 1) * 3 + (2 - clamp(args[1], 0, 2));
	}
}

class AjarHangingWatcher : AjarHangingDecor     // the instrument that watches a frame
{
	Default { Height 72; }
	States { Spawn: AJ47 A -1; Stop; }
}

class AjarHangingHeap : AjarHangingDecor        // materials BEFORE, stores THEN, what is left NOW
{
	Default { Height 40; }
	States { Spawn: AJ48 A -1; Stop; }
}

class AjarHangingBarrow : AjarHangingDecor      // something on wheels
{
	Default { Height 48; }
	States { Spawn: AJ49 A -1; Stop; }
}
