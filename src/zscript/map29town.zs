// MAP29 "Second Fix", the third version, stage 1: the four new places' night and day (tools/map_secondfix_town.py).
//   * Map29TownClock (20580): the market's clock on its east wall, a wall sprite, the lobby's faces (AJ2C, AJ2D:
//     gfx_secondfix.indoor_face) drawn larger (args[1]: per cent). It is no Map29Clock (Map29 counts those: three),
//     so Map29Town keeps it at the street clocks' minute.
//   * Map29Signal (20581): the signal lamp on the viaduct's deck, lit red by night (AJ2QA0), out by day (AJ2QB0).
//   * Map29CageLamp (20582, stage 2): the cold store's caged lamp, lit by night and by day.
//   * Map29Town: the market's hall and the arcade, under glass, come up with the day as the street does (Map29's
//     wait: from their night's light to their day's), the clock's minute, the signal put out with the street's lamps.
//     The picture house keeps its own lamps by night and by day.

class Map29TownClock : Actor
{
	int step;
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ2C A -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = args[1] > 0 ? args[1] / 100.0 : 1.0;
		scale = (sc, sc);
		Show(0);
	}
	void Show(int k)
	{
		step = clamp(k, 0, Map29.STEPS - 1);
		sprite = GetSpriteIndex(step < 26 ? 'AJ2C' : 'AJ2D');
		frame = step % 26;
	}
}

class Map29Signal : Actor
{
	bool unlit;
	Default { Radius 8; Height 128; +NOBLOCKMAP +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ2Q A -1 Bright;
		Stop;
	Out:
		AJ2Q B -1;
		Stop;
	}
	void PutOut() { if (unlit) return; unlit = true; SetStateLabel("Out"); }
}

// the cold store's caged lamp (stage 2), on its south wall: the light well's bulkhead fitting (map29.zs Map29Bulkhead's
// pictures, AJ29C0 lit, its top AJ29E0 and ends AJ29F0), but no Map29Bulkhead: Map29 puts every one of those out with
// the street's lamps, and this one is indoors, lit by night and by day
class Map29CageLamp : Actor
{
	Default { Radius 4; Height 8; Scale 0.3333; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ29 C -1 Bright;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		Vector2 fwd = Actor.AngleToVector(angle, 1), right = Actor.AngleToVector(angle - 90, 1);
		Vector2 mid = pos.xy - fwd * (Map29Bulkhead.DEPTH / 2.0);
		let top = Map29BulkheadPart(Spawn("Map29BulkheadPart", (mid, pos.z + Map29Bulkhead.TALL)));
		if (top) { top.angle = angle; top.bFlatSprite = true; top.bWallSprite = false; top.SetStateLabel("Top"); }
		for (int s = -1; s <= 1; s += 2)
		{
			let e = Spawn("Map29BulkheadPart", (mid + right * (s * Map29Bulkhead.HALF), pos.z));
			if (e) e.angle = angle - 90 * s;
		}
	}
}

class Map29Town : EventHandler
{
	const MARKET_TAG = 2962;               // map_secondfix_town: the market's hall, under its glass
	const ARCADE_TAG = 2963;               // the arcade
	const MARKET_DAY = 208;                // (map_secondfix_town.DAY)
	const ARCADE_DAY = 200;
	const SIGNAL_OUT = 0.8;                // the signal goes out with the street's lamps (Map29.LAMPS_AT / WAIT, about)

	Array<int> glazed, nightLight, dayLight;
	Array<Map29TownClock> clocks;
	Map29Signal signal;
	double was;

	static Map29Town Get() { return Map29Town(EventHandler.Find("Map29Town")); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		Gather(MARKET_TAG, MARKET_DAY);
		Gather(ARCADE_TAG, ARCADE_DAY);
		let ci = ThinkerIterator.Create("Map29TownClock");
		Map29TownClock c;
		while (c = Map29TownClock(ci.Next())) clocks.Push(c);
		let si = ThinkerIterator.Create("Map29Signal");
		signal = Map29Signal(si.Next());
		was = -1;
	}
	void Gather(int tag, int light)
	{
		let it = level.CreateSectorTagIterator(tag);
		int i;
		while ((i = it.Next()) >= 0) { glazed.Push(i); nightLight.Push(level.sectors[i].lightlevel); dayLight.Push(light); }
	}

	// how far the day is come: 0 the night, 1 the morning (Map29's wait: its outdoor light goes the same way)
	double Day()
	{
		let m = Map29.Get();
		if (!m) return 0;
		if (m.morning) return 1;
		if (m.waitFrom < 0) return 0;
		return min(1.0, (level.maptime - m.waitFrom) / double(Map29.WAIT));
	}

	override void WorldTick()
	{
		let m = Map29.Get();
		if (!m) return;
		double f = Day();
		if (f != was)
		{
			for (int i = 0; i < glazed.Size(); i++)
				level.sectors[glazed[i]].SetLightLevel(int(nightLight[i] + (dayLight[i] - nightLight[i]) * f + 0.5));
			was = f;
		}
		int step = m.clocks.Size() && m.clocks[0] ? m.clocks[0].step : 0;
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i] && clocks[i].step != step) clocks[i].Show(step);
		if (signal && f >= SIGNAL_OUT) signal.PutOut();
	}
}
