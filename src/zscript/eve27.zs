// MAP27's eve: its own things (PLAN.md, "MAP27: the eve's own things, the board (built 2026-12-06)"). tools/eve27.py
// places them by the switch AJAR_THINGS27 and its table (as chosen: none); tools/gfx_eve27.py draws their sprites.
// A build with every row off places none: the level is as it was.
//   args[0]  the thing's picture: sprite AJEA, AJEB, AJEC, AJED by args[0] / 26, frame args[0] % 26 (gfx_eve27.ART's
//            order); -1: none (an unseen block, AjarEve27Solid only)
//   args[1]  its scale in hundredths (0: as drawn)
//   args[2], args[3]  AjarEve27Solid: its radius and height
// Its foot stands at its height over the floor (the thing's UDMF height). Not shot, no tid, counted for nothing.
class AjarEve27 : Actor            // a thing that stands free and turns to the eye (a sprite)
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
		AJEA A -1;
		Stop;
	Sprites:           // only so that these sprites are loaded
		AJEB A -1;
		AJEC A -1;
		AJED A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const name sprs[] = { 'AJEA', 'AJEB', 'AJEC', 'AJED' };     // (gfx_eve27.SPRS)
		if (args[0] < 0) { bInvisible = true; return; }
		sprite = GetSpriteIndex(sprs[clamp(args[0] / 26, 0, sprs.Size() - 1)]);
		frame = args[0] % 26;
		if (args[1] > 0) Scale = (args[1] / 100., args[1] / 100.);
	}
}

class AjarEve27Wall : AjarEve27    // a thing on a wall or flat against it: a wall sprite, its angle away from the wall
{
	Default
	{
		+WALLSPRITE
	}
}

class AjarEve27Solid : AjarEve27   // a thing that stands in the way: solid, its size by args[2], args[3]
{
	Default
	{
		-NOBLOCKMAP
		-NOINTERACTION
		+SOLID
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		A_SetSize(args[2] > 0 ? args[2] : 16, args[3] > 0 ? args[3] : 56);
	}
}
