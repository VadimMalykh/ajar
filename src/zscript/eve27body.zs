// MAP27's eve: its furniture as bodies (PLAN.md, "MAP27: the eve's furniture with depth, the signs smaller (built
// 2026-12-06, from Vadim's play notes)"). tools/eve27.py (furn) places them, tools/gfx_eve27body.py draws them: a
// piece is a top lying flat, a front, a back and ends standing upright with fixed directions, and the small things on
// it free sprites turning to the eye (the store's workbench's technique, tools/store27.zs, made general: these are in
// the package always, as eve27.zs's are).
//   args[0]  the part's picture: sprite AJEP, AJEQ, AJER, AJET, AJEW by args[0] / 26, frame args[0] % 26
//            (gfx_eve27body.PARTS)
//   args[1]  its scale in hundredths (0: as drawn)
//   args[2]  its width alone in hundredths (0: as args[1]): a picture that is the same down every column stretched to
//            a length (the boiler house's feed along a wall, a rail; eve27.pipe_run, rail)
// Its foot (a flat one: its middle) stands at its height over the floor (the thing's UDMF height). Masked, lit by its
// sector; not shot, no tid, counted for nothing, in nobody's way (the piece's solid part is AjarEve27Solid, unseen).
class AjarEve27Part : Actor            // a thing standing free, turning to the eye (a lamp, a mug, the urn)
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
		AJEP A -1;
		Stop;
	Sprites:           // only so that these sprites are loaded
		AJEQ A -1;
		AJER A -1;
		AJET A -1;
		AJEW A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		static const name sprs[] = { 'AJEP', 'AJEQ', 'AJER', 'AJET', 'AJEW' };     // (gfx_eve27body.SPRS)
		sprite = GetSpriteIndex(sprs[clamp(args[0] / 26, 0, sprs.Size() - 1)]);
		frame = args[0] % 26;
		if (args[1] > 0) Scale = (args[1] / 100., args[1] / 100.);
		if (args[2] > 0) Scale.X = args[2] / 100.;
	}
}

class AjarEve27PartWall : AjarEve27Part    // a plane standing upright, facing its angle (a front, a back, an end)
{
	Default
	{
		+WALLSPRITE
	}
}

class AjarEve27PartFlat : AjarEve27Part    // a plane lying flat, laid across its angle (a top, a seat, a shelf)
{
	Default
	{
		+FLATSPRITE
	}
}
