// MAP01's first second, and the end's (PLAN.md, "The end of MAP30", 1 "The same first second"; "MAP30: the end's small
// things and the skills", 3; task map30-end). MAP01 does not simply begin: the screen is black from its first tic, at
// SOUND_AT a door is heard set down against a brick wall (RED leaning on the cell's wall: the game's own sound for a
// door leant somewhere, AjarHandler.PlaySet, as a door leant on a fitters' or a night stand makes it), then silence,
// and from UP_AT the picture comes up over UP_TICS. He can move throughout. The first-time hint ("USE a door ...") is
// said when the picture is up (AjarHandler.PlayerSpawned leaves it to AjarMap01). The level's music starts at once, as
// it always did, and plays through the dark; nothing else of MAP01 changes (its map, its things, its company).
//
// The end of MAP30 (and LOOP) is the same first second: through the night room's dark doorway into the true cell he is
// set on MAP01's start spot facing MAP01's start angle, and the same AjarDark runs (loop.zs AjarLoop.IntoTheCell): the
// same black, the same sound at the same tic from RED leaning at the same place, the same silence, the same fade. One
// class, so that the two ends cannot drift apart.
//
// Not on loading a saved game (a game saved in the dark keeps its dark), not on the title, not under the autotest but in
// MAP01's mode 6 (MAP=MAP01 MODE=6 tools/smoke.sh: the black at its tic 3 held for a picture, the sound's tic, the
// picture when the fade is over; ajar.zs's MAP01 script leaves mode 6 to this file). LOOP's mode 20 and MAP30's mode 39
// test the end's.

class AjarDark play
{
	const SOUND_AT = 6;             // the door leant on brick, this many tics in
	const UP_AT = 40;               // the picture begins to come up
	const UP_TICS = 20;             // ... and is up
	// MAP01's start (tools/map_hinges1.py START), from MAP01's (0, 0) of the cell it is in
	const START_X = 128;
	const START_Y = -1420;
	const START_ANGLE = 90;

	int t;                          // its tics: 1 the tic it is begun in (MAP01: the level's first; the end: the tic he comes
	                                // through the mouth), so the sound is 5 of the level's tics after Begin, the picture up 59
	bool on, up;
	int begunAt, soundAt, upAt;     // the level's tics: begun, the sound played (-1: not yet), the picture up
	AjarDoor door;                  // what is heard leant on the brick
	bool hold;                      // (the tests) held at its tic, for a picture

	// The dark begun at once. `mo` set on MAP01's start spot of the cell whose MAP01 (0, 0) is `origin`, facing MAP01's
	// start angle, still; `door` is where the sound comes from (RED, leaning on the cell's wall).
	static AjarDark Begin(PlayerPawn mo, AjarDoor door, Vector2 origin, bool place)
	{
		let d = new("AjarDark");
		d.on = true;
		d.door = door;
		d.begunAt = level.maptime;
		d.soundAt = -1;
		if (mo && place)
		{
			Vector2 p = origin + (START_X, START_Y);
			mo.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
			mo.angle = START_ANGLE;
			mo.pitch = 0;
			mo.vel = (0, 0, 0);
			if (mo.player) mo.player.vel = (0, 0);
			mo.ClearInterpolation();
		}
		return d;
	}

	// a tic of it (from the tic after Begin); true the tic the picture is up
	bool Tick(PlayerPawn mo)
	{
		if (!on || hold) return false;
		t++;
		if (t == SOUND_AT)
		{
			soundAt = level.maptime;
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			Actor from = door ? Actor(door) : Actor(mo);
			if (h) h.PlaySet(from);
			if (CVar.GetCVar("ajar_autotest").GetInt())
				Console.Printf("AJARTEST info the dark: a door leant on brick at its tic %d (level tic %d), from %s", t, level.maptime, door ? door.Label() .. " leaning" : "him");
		}
		if (t >= UP_AT + UP_TICS)
		{
			on = false;
			up = true;
			upAt = level.maptime;
			return true;
		}
		return false;
	}

	clearscope double Black(double frac)
	{
		if (!on) return 0;
		if (hold || t < UP_AT) return 1;
		return clamp(1 - (t + frac - UP_AT) / UP_TICS, 0, 1);
	}

	ui void Draw(RenderEvent e)
	{
		double b = Black(e.FracTic);
		if (b > 0) Screen.Dim(0, b, 0, 0, Screen.GetWidth(), Screen.GetHeight());
	}
}

class AjarMap01 : EventHandler
{
	const TEST_MODE = 6;

	AjarDark dark;
	AjarHandler h;
	int testTic;
	// (mode 6) the picture held at the dark's tic 3, then when it is up
	const HOLD_AT = 3;
	const HOLD_TICS = 300;
	const HELD_UP = 250;
	int heldAt, heldFor;
	bool upHeld;

	// the dark on a fresh entry of MAP01: not on the title, not under the autotest but its mode 6
	clearscope static bool Wanted()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		return level.mapname ~== "MAP01" && gamestate != GS_TITLELEVEL && (m == 0 || m == TEST_MODE);
	}
	// (AjarHandler.PlayerSpawned) is the first-time hint ours to say, when the picture is up?
	static bool SaysHint() { return EventHandler.Find("AjarMap01") != null && Wanted(); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || !Wanted()) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		// MAP01's own start: he is on it already; RED leans on the cell's wall
		dark = AjarDark.Begin(PlayerPawn(players[consoleplayer].mo), h ? h.DoorOf(1) : null, (0, 0), false);
	}

	override void WorldTick()
	{
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!dark || !mo) return;
		bool test = CVar.GetCVar("ajar_autotest").GetInt() == TEST_MODE;
		if (test) TestTick(mo);
		if (dark.Tick(mo) && h) h.SayFirstHint();
	}

	override void RenderOverlay(RenderEvent e)
	{
		if (dark) dark.Draw(e);
	}

	// --- MAP01 mode 6: the first second, held for pictures (tools/smoke_MAP01_6.cfg) ---------------------------------
	void TestTick(PlayerPawn mo)
	{
		testTic++;
		if (testTic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			Console.Printf("AJARTEST info the dark begun at level tic %d: on %d, black %.2f, %s at (%.0f,%.0f) facing %.0f", dark.begunAt, dark.on, dark.Black(0),
				mo.GetClassName(), mo.pos.x, mo.pos.y, mo.angle);
		}
		if (!heldAt && dark.on && dark.t == HOLD_AT)
		{
			dark.hold = true;
			heldAt = testTic;
			Console.Printf("AJARTEST info the dark held at its tic %d (level tic %d): black %.2f", dark.t, level.maptime, dark.Black(0));
		}
		if (dark.hold)
		{
			heldFor++;
			if (heldFor == 2) Check("darkNoHintInTheDark", h && h.said == "", h ? "said: " .. h.said : "no handler");
			if (testTic >= heldAt + HOLD_TICS) dark.hold = false;
		}
		if (dark.up && !upHeld)
		{
			upHeld = true;
			mo.player.cheats |= CF_TOTALLYFROZEN;
			level.SetFrozen(true);
			// the level's tics from the dark's beginning, less those it was held: the sound at its tic 6, the picture up at 60
			// (the tic it was let go is counted but not held; the beginning is its tic 1: the sound 5 in, up 59 in, as at
			// the end, loop.zs, within the tic the level's first is counted from)
			int held = heldFor - 1;
			int sound = dark.soundAt - dark.begunAt - held, up = dark.upAt - dark.begunAt - held;
			Check("darkFirstSecond", dark.soundAt >= 0 && abs(sound - (AjarDark.SOUND_AT - 1)) <= 1 && up - sound == AjarDark.UP_AT + AjarDark.UP_TICS - AjarDark.SOUND_AT && !dark.on && dark.Black(0) == 0,
				String.Format("begun at level tic %d, held %d tics at its tic %d; the sound %d tics in, the picture up %d tics in", dark.begunAt, held, HOLD_AT, sound, up));
			Check("darkUpOnTheStartSpot", abs(mo.pos.x - AjarDark.START_X) < 0.5 && abs(mo.pos.y - AjarDark.START_Y) < 0.5 && abs(Actor.DeltaAngle(mo.angle, AjarDark.START_ANGLE)) < 0.5,
				String.Format("(%.2f,%.2f) facing %.2f", mo.pos.x, mo.pos.y, mo.angle));
			Check("darkHintWhenUp", h && h.said.IndexOf("USE a door") == 0, h ? h.said : "no handler");
			Console.Printf("AJARTEST info the picture is up at level tic %d: held for the picture", level.maptime);
		}
		if (upHeld && level.maptime == dark.upAt + HELD_UP) Console.Printf("AJARTEST darkDone=1");
	}

	void Check(string what, bool ok, string info = "")
	{
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
}
