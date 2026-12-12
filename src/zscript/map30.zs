// MAP30 "As You Were" (tools/map_asyouwere.py): what the level has of its own beside the times' rules (then.zs, leak.zs)
// and the end's (loop.zs, flood.zs).
//   * Map30SignalOut (20700): the viaduct's signal lamp by day (THEN, BEFORE), out: MAP29's Map29Signal in its "Out"
//     state from the start (MAP29 puts it out by its own night and day; MAP30 has none: each time one light).
//   * Map30Glow: a door in frame c glows at under half its colour (mapinfo: MAP30's EventHandlers).

class Map30SignalOut : Map29Signal
{
	States
	{
	Spawn:
		AJ2Q B -1;
		Stop;
	}
	override void PostBeginPlay() { Super.PostBeginPlay(); unlit = true; }
}

// A door in frame c (the market hall's east wall of white tiles, 107 / 127 / 147 / 167) glows dimmer: at a door's own
// glow the tiles round it went to blank white (the coordinator's look at MODE 11's view of c BEFORE, 2026-12-12).
// Re-attached every few tics, since AjarDoor.Show attaches its glow again whenever the door is shown.
class Map30Glow : EventHandler
{
	const STRENGTH = 0.45;
	static void Dim()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (!d.frame || d.bInvisible || d.glowR <= 0) continue;
			int id = d.frame.tid;
			if (id != 107 && id != 127 && id != 147 && id != 167) continue;
			Color g = AjarDoor.glow[d.Colour()];
			d.A_AttachLight('glow', DynamicLight.PointLight, Color(int(g.r * STRENGTH), int(g.g * STRENGTH), int(g.b * STRENGTH)), d.glowR, d.glowR, 0, (0, 0, 56));
		}
	}
	override void WorldTick()
	{
		if (level.mapname ~== "MAP30" && level.maptime % 4 == 0) Dim();
	}
}
