// MAP29 "Second Fix", the third version, stage 1: the four new places' night and day (tools/map_secondfix_town.py).
//   * Map29TownClock (20580): the market's clock on its east wall, a wall sprite, faces of its own (AJ3N, AJ3Y:
//     gfx_secondfix.market_face; args[1]: per cent of the lobby's). It is no Map29Clock (Map29 counts those: three),
//     so Map29Town keeps it at the street clocks' minute.
//   * Map29Signal (20581): the signal lamp on the viaduct's deck, lit red by night (AJ2QA0), out by day (AJ2QB0).
//   * Map29CageLamp (20582, stage 2): the cold store's caged lamp, lit by night and by day.
//   * Map29Spool (20583, stage 2): a spool case of the projector, a wall sprite (AJ2SA0) on its north side.
//   * Map29Figure (stage 2, spawned, no editor number): one of the turn's first wave standing on NOW's square from
//     the level's start, to be seen on the picture house's screen: a figure of the monster its ambusher will make,
//     in its first pose, that neither sees nor hears nor blocks, and is gone the tic its ambusher makes the monster
//     (ajar.zs AmbushTick: the ambusher destroyed). The turn, its counts and its company are as they were.
//   Map29Town (stage 2) also: the camera on NOW's square whose view is the screen's texture (AJ29FM, ANIMDEFS:
//     gfx_secondfix_town), the projector's whirr in the box (ajar/hum, pitched up, looped), and the canopy's lamps:
//     under it lit by night (its control sector's light, the soffit's lamps AJ29SL, the fascia's bulbs AJ29CC), out
//     by day (CANOPY_DAY, AJ29SM, AJ29CQ) when the signal goes out.
//   * Map29Town: the market's hall and the arcade, under glass, come up with the day as the street does (Map29's
//     wait: from their night's light to their day's), the clock's minute, the signal put out with the street's lamps.
//     The picture house keeps its own lamps by night and by day.

class Map29TownClock : Actor
{
	const PX = 4;           // its picture is drawn this many times as fine as the lobby's (gfx_secondfix.MARKET_PX)
	int step;
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ3N A -1;
		Stop;
	Second:                 // (its faces from the 27th on: named here, so that the engine loads them)
		AJ3Y A 0;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		double sc = (args[1] > 0 ? args[1] / 100.0 : 1.0) / PX;
		scale = (sc, sc);
		Show(0);
	}
	void Show(int k)
	{
		step = clamp(k, 0, Map29.STEPS - 1);
		sprite = GetSpriteIndex(step < 26 ? 'AJ3N' : 'AJ3Y');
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
// the street's lamps, and this one is indoors, lit by night and by day. args[0] 1: the same fitting of brass (AJ29K0,
// its top L, its ends M), the two on the stair up to NOW's night room; an iron one hangs over the shelter's doorway there
class Map29CageLamp : Actor
{
	Default { Radius 4; Height 8; Scale 0.3333; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ29 C -1 Bright;
		Stop;
	Brass:
		AJ29 K -1 Bright;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		if (args[0] == 1) SetStateLabel("Brass");
		Vector2 fwd = Actor.AngleToVector(angle, 1), right = Actor.AngleToVector(angle - 90, 1);
		Vector2 mid = pos.xy - fwd * (Map29Bulkhead.DEPTH / 2.0);
		let top = Map29BulkheadPart(Spawn("Map29BulkheadPart", (mid, pos.z + Map29Bulkhead.TALL)));
		if (top)
		{
			top.angle = angle; top.bFlatSprite = true; top.bWallSprite = false;
			if (args[0] == 1) top.SetStateLabel("BrassTop"); else top.SetStateLabel("Top");
		}
		for (int s = -1; s <= 1; s += 2)
		{
			let e = Spawn("Map29BulkheadPart", (mid + right * (s * Map29Bulkhead.HALF), pos.z));
			if (!e) continue;
			e.angle = angle - 90 * s;
			if (args[0] == 1) e.SetStateLabel("BrassEnd");
		}
	}
}

class Map29Spool : Actor
{
	Default { Radius 4; Height 8; +NOGRAVITY +NOBLOCKMAP +WALLSPRITE +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		AJ2S A -1;
		Stop;
	}
}

class Map29Figure : Actor
{
	AjarAmbush src;
	state first, second;
	int kind;
	Default { Radius 4; Height 56; +NOBLOCKMAP +NOGRAVITY +NOTELEPORT +DONTTHRUST +NOINTERACTION }
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
	// its look: the monster's first pose (and its second, in turn, as it would stand looking about)
	void Pose(AjarAmbush a, class<Actor> cls)
	{
		src = a;
		kind = a.args[1];
		angle = a.angle;
		let def = GetDefaultByType(cls);
		first = def.SpawnState;
		second = first ? first.NextState : null;
		if (second && second.sprite != first.sprite) second = null;
		scale = def.scale;
		Show(first);
	}
	void Show(state st)
	{
		if (!st) return;
		sprite = st.sprite;
		frame = st.Frame;
	}
	override void Tick()
	{
		if (!src) { Destroy(); return; }
		if (second && level.maptime % 20 == 10) Show(level.maptime % 40 < 20 ? first : second);
	}
}

// (a sound in the projection box: the projector's whirr, looped)
class Map29Whirr : Actor
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOTELEPORT +NOINTERACTION +INVISIBLE }
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

class Map29Town : EventHandler
{
	const MARKET_TAG = 2962;               // map_secondfix_town: the market's hall, under its glass
	const ARCADE_TAG = 2963;               // the arcade
	const MARKET_DAY = 208;                // (map_secondfix_town.DAY)
	const ARCADE_DAY = 200;
	const SIGNAL_OUT = 0.8;                // the signal goes out with the street's lamps (Map29.LAMPS_AT / WAIT, about)
	const TURN = 69;                       // the turn's ambushers' cause (map_secondfix.TURN)
	const CAM_X = 2240;                    // the camera on NOW's square (map_secondfix's MAP22 (64, -600) + (NDX, NDY)):
	const CAM_Y = 8296;                    // south of door 4 in line with it, the first wave between (2208..2272, 8584..8840)
	const CAM_Z = 64;                      // a little over head height
	const CAM_FOV = 50;
	const CAM_PITCH = 5;
	const WHIRR_X = 1700;                  // the projector (map_secondfix_town.MECH)
	const WHIRR_Y = -3344;
	const CANOPY_TAG = 2960;
	const CANOPY_NIGHT = 232;              // (map_secondfix_town.CANOPY_LIGHT)
	const CANOPY_DAY = 192;
	const FILM = "AJ29FM";
	// the day's companies in the new places (map_secondfix_town.COMPANIES): AjarAmbush things of the turn (cause 69) whose
	// args[4] names the place; each comes when the turn's company is due and he is there (ajar.zs AmbushTick asks
	// CompanyHere). SEATED: the audience, put in its seats while he does not see them, no flash, not woken: they watch
	// the screen (west) until Doom's own rules wake them (a shot heard, he in front of them)
	const SEATED = 1;
	const KNIGHTS = 2;                     // the market's two hell knights: he 300 into the hall (behind him, the gateways)
	const LANE = 3;                        // the back lane's pinch: he in the middle of its long stretch
	const VIADUCT = 4;                     // the cacodemons over the parapet: he in the street south of the canopy
	const MARKET = 5;                      // the market's mancubi and imps: he in the hall
	const HALL_X1 = 2416; const HALL_Y1 = -3744; const HALL_X2 = 3216; const HALL_Y2 = -3104;    // (map_secondfix_town.HALL)
	const KNIGHTS_IN = 300;
	// the walk home's two (2026-12-24; map_secondfix_town.WALK_HOME), VIOLET in his hands: he in the street north of
	// STREET_COMES (a third of the way from X2's way out to the gate); he through the fallen gate, on the square
	const AHEAD = 6;
	const BEHIND = 7;                      // (three seconds after AHEAD, whose place it shares)
	const GUARD = 8;
	const STREET_COMES = -640;
	const NOT_NEARER = 192;                // none of them comes nearer to him than this: it waits
	const LANE_X1 = 1432; const LANE_Y1 = -2276; const LANE_X2 = 1560; const LANE_Y2 = -1876;  // (LANE_MIDDLE)
	const STREET_X1 = 2048; const STREET_Y1 = -3840; const STREET_X2 = 2400; const STREET_Y2 = -3472;  // (VIADUCT_REACH)
	// the supplies by day: the market's first-aid post's shutter goes up (tag AID_TAG), the fire point's glass in the foyer
	// is broken (line FIRE_GLASS: no longer blocking, its picture the broken pane)
	const AID_TAG = 2969;
	const FIRE_GLASS = 2976;

	Array<int> glazed, nightLight, dayLight;
	Array<Map29TownClock> clocks;
	Map29Signal signal;
	double was;
	Actor cam, whirr;
	bool whirring;                         // (its sound started: the tests run without sound)
	Array<Map29Figure> figures;
	int canopy;                            // the canopy's control sector (its 3D floor's), -1 none
	Line canopyLine;
	bool canopyOut;
	bool suppliesOut;                      // the first-aid post open, the fire point's glass broken (by day)

	static Map29Town Get() { return Map29Town(EventHandler.Find("Map29Town")); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) { if (cam) TexMan.SetCameraToTexture(cam, FILM, CAM_FOV); return; }
		MakeFilm();
		FindCanopy();
		Gather(MARKET_TAG, MARKET_DAY);
		Gather(ARCADE_TAG, ARCADE_DAY);
		let ci = ThinkerIterator.Create("Map29TownClock");
		Map29TownClock c;
		while (c = Map29TownClock(ci.Next())) clocks.Push(c);
		let si = ThinkerIterator.Create("Map29Signal");
		signal = Map29Signal(si.Next());
		was = -1;
	}
	static bool Within(Actor mo, double x1, double y1, double x2, double y2)
	{
		return mo.pos.x >= x1 && mo.pos.x <= x2 && mo.pos.y >= y1 && mo.pos.y <= y2;
	}
	// a turn's ambusher (cause 69) may come now: args[4] names its place (0: door 4's company, as ever)
	static bool CompanyHere(Actor a, Actor mo)
	{
		switch (a.args[4])
		{
		case SEATED: return !a.CheckSight(mo);
		case KNIGHTS: return Within(mo, HALL_X1 + KNIGHTS_IN, HALL_Y1, HALL_X2, HALL_Y2);
		case LANE: return Within(mo, LANE_X1, LANE_Y1, LANE_X2, LANE_Y2);
		case VIADUCT: return Within(mo, STREET_X1, STREET_Y1, STREET_X2, STREET_Y2);
		case MARKET: return Within(mo, HALL_X1, HALL_Y1, HALL_X2, HALL_Y2);
		case AHEAD:
		case BEHIND: return VioletInHand() && Within(mo, 2048, STREET_COMES, 2400, 48);
		case GUARD: return VioletInHand() && Within(mo, 1536, 64, 2816, 704);
		}
		return true;
	}
	// VIOLET taken: by day no frame but the night room's NOW takes it, so it is in his hands from then on
	static bool VioletInHand()
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		return h && h.carried && h.carried.Colour() == 5;
	}
	static bool WalkHome(Actor a) { return a.args[4] == AHEAD || a.args[4] == BEHIND || a.args[4] == GUARD; }
	static bool TooNear(Actor a, Actor mo) { return WalkHome(a) && a.Distance2D(mo) < NOT_NEARER; }
	// by day: the first-aid post open, the fire point's glass broken
	void Supplies()
	{
		level.ExecuteSpecial(11 /* Door_Open */, null, null, false, AID_TAG, 16);
		let it = level.CreateLineIdIterator(FIRE_GLASS);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			l.flags &= ~(Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING);
			for (int k = 0; k < 2; k++)
				if (l.sidedef[k]) l.sidedef[k].SetTexture(Side.mid, TexMan.CheckForTexture("AJ29FH", TexMan.Type_Any));
		}
		suppliesOut = true;
	}

	// the screen's camera on NOW's square, and the first wave standing there to be seen; the projector's whirr
	void MakeFilm()
	{
		Vector2 at = (CAM_X, CAM_Y);
		cam = Actor.Spawn("AjarCam", (at, level.PointInSector(at).floorplane.ZatPoint(at) + CAM_Z));
		if (cam) { cam.angle = 90; cam.pitch = CAM_PITCH; TexMan.SetCameraToTexture(cam, FILM, CAM_FOV); }
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
		{
			// door 4's first wave alone: not the town's companies, nor the roofs' and the yard's five, which stand THEN on the
			// same cause (until 2026-12-24 they had their figures too, standing there all night: mode 47)
			if (a.args[0] != TURN || a.args[2] != 0 || a.args[4] != 0 || a.pos.y < Map29.NOW_Y) continue;
			class<Actor> cls = AjarHandler.AmbushClass(a.args[1]);
			if (!cls) continue;
			let f = Map29Figure(Actor.Spawn("Map29Figure", (a.pos.xy, a.floorz)));
			if (f) { f.Pose(a, cls); figures.Push(f); }
		}
		whirr = Actor.Spawn("Map29Whirr", (WHIRR_X, WHIRR_Y, 184));
		if (whirr) { whirr.A_StartSound("ajar/hum", CHAN_BODY, CHANF_LOOPING, 0.3, ATTN_NORM, 1.8); whirring = true; }
	}
	void FindCanopy()
	{
		// (the 3D floor's line loses its special at load: the control sector is found from a sector under the canopy)
		canopy = -1;
		let it = level.CreateSectorTagIterator(CANOPY_TAG);
		int i = it.Next();
		if (i < 0 || level.sectors[i].Get3DFloorCount() < 1) return;
		F3DFloor ff = level.sectors[i].Get3DFloor(0);
		canopy = ff.model.Index();
		canopyLine = ff.master;
	}
	void CanopyTick(double f)
	{
		if (canopy < 0) return;
		level.sectors[canopy].SetLightLevel(int(CANOPY_NIGHT + (CANOPY_DAY - CANOPY_NIGHT) * f + 0.5));
		bool unlit = f >= SIGNAL_OUT;
		if (unlit == canopyOut) return;
		canopyOut = unlit;
		level.sectors[canopy].SetTexture(Sector.floor, TexMan.CheckForTexture(unlit ? "AJ29SM" : "AJ29SL", TexMan.Type_Any));
		if (canopyLine) canopyLine.sidedef[0].SetTexture(Side.mid, TexMan.CheckForTexture(unlit ? "AJ29CQ" : "AJ29CC", TexMan.Type_Any));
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
			CanopyTick(f);
			was = f;
		}
		int step = m.clocks.Size() && m.clocks[0] ? m.clocks[0].step : 0;
		for (int i = 0; i < clocks.Size(); i++) if (clocks[i] && clocks[i].step != step) clocks[i].Show(step);
		if (signal && f >= SIGNAL_OUT) signal.PutOut();
		if (f >= SIGNAL_OUT && !suppliesOut) Supplies();
	}
}
