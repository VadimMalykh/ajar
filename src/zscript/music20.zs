// MAP20 "High Water": the music by place (PLAN.md, "MAP20: music by place", 2026-12-02). Vadim: "map20 - could we
// change music for the second half to something more active?", and back again when the player returns for the
// secrets. The works (everything on the works' side of the sluice, the secret parts too) play the level's own slow
// piece (mapinfo's AJM_EGR5, from the load); beyond the sluice (the tunnel, the inner gate, the machine hall, the exit
// door's strip, the night room: Doom leaking in, the way out) the fast piece on the same harmony, AJM_EGR1.
// Each change waits, so that a step across the threshold changes nothing:
//   to the fast piece once the player has been beyond the sluice FAST_WAIT tics (1 s) without a break,
//   back to the slow one once he has been on the works' side SLOW_WAIT tics (6 s) without a break,
//   and never before the piece playing has played MIN_PLAYED tics (10 s), but for the level's first change.
// In the sluice's own sector (the 32 between the sides) both counts hold; a dead player changes nothing. As often
// as the player goes, both ways. The place is known by three rectangles the generator checks and leaves as MapSpots
// (tools/map_highwater.py, the music by place's block): 3153 the sluice, 3154 the tunnel with its inner gate, 3155
// the hall, the exit strip and the night room; args (x0, y0, x1, y1), x0 <= x < x1.
// A savegame keeps every field here, and GZDoom puts on again at a load the music that played when it was saved
// (classic.zs, AjarClassic; map25.zs MODE=7): HighWaterMusicTest saves and loads with the fast piece playing.
// The test: HighWaterMusicTest below, MAP=MAP20 MODE=20 EXTRA=-nomonsters tools/smoke.sh (smoke_MAP20_20.cfg).
class HighWaterMusic : EventHandler
{
	const FAST = "AJM_EGR1";        // the fast piece, on the slow one's harmony (tools/music.py)
	const FAST_WAIT = 35;           // tics beyond the sluice without a break before the fast piece
	const SLOW_WAIT = 210;          // tics on the works' side without a break before the slow one
	const MIN_PLAYED = 350;         // tics the piece playing has played before any change but the first
	const SPOT = 3153;              // the MapSpots 3153 (the sluice), 3154 (the tunnel), 3155 (the hall and the night room)
	enum EPlace { P_WORKS, P_BEYOND, P_SLUICE };

	bool ready;
	int box[12];             // the three rectangles, x0 y0 x1 y1 each
	string slow;             // the level's own (mapinfo), taken on the first tic
	string playing;          // "" before the first tic
	int beyondFor, worksFor; // tics in a row on each side (both hold in the sluice)
	int changes;
	int musicAt;             // level.maptime of the last change (-1: none yet)

	static HighWaterMusic Get() { return HighWaterMusic(EventHandler.Find("HighWaterMusic")); }

	bool InBox(int k, Vector2 p) { return p.x >= box[4 * k] && p.y >= box[4 * k + 1] && p.x < box[4 * k + 2] && p.y < box[4 * k + 3]; }
	int PlaceOf(Vector2 p)
	{
		if (InBox(0, p)) return P_SLUICE;
		return InBox(1, p) || InBox(2, p) ? P_BEYOND : P_WORKS;
	}

	void Setup()
	{
		for (int k = 0; k < 3; k++)
		{
			let s = level.CreateActorIterator(SPOT + k).Next();
			if (!s)
			{
				if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info music by place: no MapSpot %d, the music stays", SPOT + k);
				return;
			}
			for (int i = 0; i < 4; i++) box[4 * k + i] = s.args[i];
		}
		slow = level.Music;
		playing = slow;          // (it plays from the load: nothing to put on)
		musicAt = -1;
		ready = true;
	}

	override void WorldTick()
	{
		if (!ready)
		{
			if (playing != "") return;       // (no MapSpots: tried once)
			playing = "-";
			Setup();
			if (!ready) return;
		}
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || mo.player.playerstate == PST_DEAD) return;
		int at = PlaceOf(mo.pos.xy);
		if (at == P_BEYOND) { beyondFor++; worksFor = 0; }
		else if (at == P_WORKS) { worksFor++; beyondFor = 0; }
		string want = playing;
		if (playing == FAST) { if (worksFor >= SLOW_WAIT) want = slow; }
		else if (beyondFor >= FAST_WAIT) want = FAST;
		if (want == playing || musicAt >= 0 && level.maptime - musicAt < MIN_PLAYED) return;
		playing = want;
		musicAt = level.maptime;
		changes++;
		S_ChangeMusic(want);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST music=%s t=%d at=%d,%d", want, level.maptime, mo.pos.x, mo.pos.y);
	}
}

// MODE=20 (EXTRA=-nomonsters; tools/smoke_MAP20_20.cfg saves and loads near the end): the music by place, by posing the
// player (the doors and the water are not worked). At load the level's own; the tunnel: not before 35 tics, the fast
// piece at 35; the hall and the night room: no further change; the sluice: nothing however long, both counts held; the
// lower yard: not at 200, the slow piece at 210; a hop of 20 beyond and back: nothing; beyond again: not before the slow
// one has played 350, the fast one then; the lower yard at once: not at 210, the slow one at 350; the secret night room
// and the left-handed bath: slow, nothing; dead in the tunnel: nothing; alive there: the fast one at 35; saved, loaded:
// the fast one still, and the slow one 210 after in the lower yard. Under -nosound S_ChangeMusic's answer and the
// engine's music are not to be relied on (soundlab.zs): the handler's own state is checked, the engine's only where it
// says something. The count of changes is checked against the ones the test saw.
class HighWaterMusicTest : EventHandler
{
	const MODE = 20;
	const START = 5;
	const HOLD = 900;               // tics in the tunnel waiting for the cfg's save and load
	int tic, cur, tt, checks, fails;
	int seen;                       // the changes the test saw (the playing piece other than on the tic before)
	string lastSeen;
	int markAt, held;               // a change's maptime, the wait before the next; a count held over the sluice
	int wait1, wait2;
	int loadedAt;
	bool finished;
	transient bool live;            // false again after a load (WorldLoaded is not called then for this check)
	HighWaterMusic hm;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == MODE && level.mapname ~== "MAP20"; }

	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	bool End(int n) { return Seg(n) && tt == n - 1; }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d  %s%s%s", what, ok, info, info != "" ? "; " : "", Now());
	}
	string Now()
	{
		return String.Format("t=%d playing %s (the engine: %s), changes %d (seen %d), the last at %d, beyond %d, works %d",
			level.maptime, hm.playing, musplaying.name, hm.changes, seen, hm.musicAt, hm.beyondFor, hm.worksFor);
	}
	void Summary()
	{
		if (finished) return;
		finished = true;
		Console.Printf("AJARTEST highWaterMusicDone=1 checks=%d failed=%d", checks, fails);
	}

	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	bool Slow() { return hm.playing == hm.slow; }
	bool Fast() { return hm.playing == HighWaterMusic.FAST; }

	static const string PLACES[] = { "works", "beyond", "sluice" };
	void PlaceCheck(string name, double x, double y, int want)
	{
		int got = hm.PlaceOf((x, y));
		Check("place_" .. name, got == want, String.Format("(%.0f,%.0f) %s, meant %s", x, y, PLACES[got], PLACES[want]));
	}

	// places (the generator's: tools/map_highwater.py; the copy and the secret night room as map20.zs's)
	const YARD_X = 5100; const YARD_Y = 1000;           // the lower yard, dry at rest
	const TUN_X = 5300; const TUN_Y = 1312;             // the tunnel
	const HALL_X = 5824; const HALL_Y = 1184;           // the machine hall
	const NIGHT_X = 6208; const NIGHT_Y = 1312;         // the night room
	const SLUICE_X = 5200; const SLUICE_Y = 1312;       // the sluice's own sector
	const SNIGHT_X = -1216; const SNIGHT_Y = -1064;     // the secret night room
	const LBATH_X = -1024; const LBATH_Y = -1696;       // the left-handed bath (map20.zs: CX - (STEPS_FOOT + 24), 352 + CY)

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = players[consoleplayer].mo;
		hm = HighWaterMusic.Get();
		if (!mo || !hm || !hm.ready) return;
		bool loaded = !live && tic > 0;
		live = true;
		tic++;
		if (lastSeen != "" && hm.playing != lastSeen) seen++;
		lastSeen = hm.playing;
		if (loaded || loadedAt) { AfterLoad(mo, loaded); return; }
		cur = START;
		int S = HighWaterMusic.FAST_WAIT, W = HighWaterMusic.SLOW_WAIT, M = HighWaterMusic.MIN_PLAYED;

		if (At())
		{
			Check("loadLevelsOwn", hm.slow ~== "AJM_EGR5" && Slow() && hm.changes == 0 && hm.musicAt == -1 && (musplaying.name == "" || musplaying.name ~== "AJM_EGR5"));
			Check("bothPiecesThere", Wads.CheckNumForName("AJM_EGR5", Wads.ns_music) >= 0 && Wads.CheckNumForName(HighWaterMusic.FAST, Wads.ns_music) >= 0);
			Check("boxesAsBuilt", hm.box[0] == 5184 && hm.box[2] == 5216 && hm.box[4] == 5216 && hm.box[6] == 5600 && hm.box[8] == 5600,
				String.Format("sluice %d,%d..%d,%d tunnel %d,%d..%d,%d hall %d,%d..%d,%d", hm.box[0], hm.box[1], hm.box[2], hm.box[3],
				hm.box[4], hm.box[5], hm.box[6], hm.box[7], hm.box[8], hm.box[9], hm.box[10], hm.box[11]));
			PlaceCheck("start", mo.pos.x, mo.pos.y, HighWaterMusic.P_WORKS);
			PlaceCheck("lowerYard", YARD_X, YARD_Y, HighWaterMusic.P_WORKS);
			PlaceCheck("wheelLamp", 5176, 1312, HighWaterMusic.P_WORKS);
			PlaceCheck("sluice", SLUICE_X, SLUICE_Y, HighWaterMusic.P_SLUICE);
			PlaceCheck("tunnelWest", 5220, 1312, HighWaterMusic.P_BEYOND);
			PlaceCheck("tunnel", TUN_X, TUN_Y, HighWaterMusic.P_BEYOND);
			PlaceCheck("innerGate", 5584, 1312, HighWaterMusic.P_BEYOND);
			PlaceCheck("hall", HALL_X, HALL_Y, HighWaterMusic.P_BEYOND);
			PlaceCheck("exitStrip", 6064, 1312, HighWaterMusic.P_BEYOND);
			PlaceCheck("nightRoom", NIGHT_X, NIGHT_Y, HighWaterMusic.P_BEYOND);
			PlaceCheck("nightRecessSouth", 6208, 1100, HighWaterMusic.P_BEYOND);
			PlaceCheck("nightRecessNorth", 6208, 1520, HighWaterMusic.P_BEYOND);
			PlaceCheck("outfall", 5400, 1664, HighWaterMusic.P_WORKS);
			PlaceCheck("reservoir", 5400, 2784, HighWaterMusic.P_WORKS);
			PlaceCheck("secretNightRoom", SNIGHT_X, SNIGHT_Y, HighWaterMusic.P_WORKS);
			PlaceCheck("leftHandedBath", LBATH_X, LBATH_Y, HighWaterMusic.P_WORKS);
			Pose(mo, TUN_X, TUN_Y);
		}
		// the tunnel: the fast piece at 35 tics, not before (the level's first change: no 10 s)
		if (End(S - 1)) Check("tunnelNotBefore35", Slow() && hm.changes == 0 && hm.beyondFor == S - 1);
		if (At())
		{
			Check("tunnelFastAt35", Fast() && hm.changes == 1 && hm.musicAt == level.maptime && hm.beyondFor == S);
			Pose(mo, HALL_X, HALL_Y);
		}
		if (End(100)) { Check("hallStillFast", Fast() && hm.changes == 1); Pose(mo, NIGHT_X, NIGHT_Y); }
		if (End(100)) { Check("nightRoomStillFast", Fast() && hm.changes == 1); Pose(mo, SLUICE_X, SLUICE_Y); held = hm.beyondFor; }
		// the sluice: neither side, both counts held
		if (End(400)) { Check("sluiceNothing", Fast() && hm.changes == 1 && hm.beyondFor == held && hm.worksFor == 0, String.Format("beyond held at %d", held)); Pose(mo, YARD_X, YARD_Y); }
		// the lower yard: the slow piece at 210, not at 200 nor 209
		if (End(200)) Check("yardNotAt200", Fast() && hm.changes == 1 && hm.worksFor == 200);
		if (End(W - 201)) Check("yardNotBefore210", Fast() && hm.changes == 1 && hm.worksFor == W - 1);
		if (At())
		{
			Check("yardSlowAt210", Slow() && hm.changes == 2 && hm.musicAt == level.maptime && hm.worksFor == W);
			markAt = hm.musicAt;
			Pose(mo, TUN_X, TUN_Y);
		}
		// a hop of 20 beyond and back: nothing
		if (End(20)) { Check("hopBeyondNothing", Slow() && hm.changes == 2 && hm.beyondFor == 20); Pose(mo, YARD_X, YARD_Y); }
		if (End(10))
		{
			Check("hopBackCountsAnew", Slow() && hm.changes == 2 && hm.beyondFor == 0 && hm.worksFor == 10);
			Pose(mo, TUN_X, TUN_Y);
			wait1 = markAt + M - 1 - level.maptime;
		}
		// beyond again: wanted after 35, not before the slow piece has played 350
		if (End(wait1)) Check("beyondNotBefore350", Slow() && hm.changes == 2 && hm.beyondFor >= S && level.maptime - markAt == M - 1, String.Format("%d since the change", level.maptime - markAt));
		if (At())
		{
			Check("beyondFastAt350", Fast() && hm.changes == 3 && hm.musicAt == level.maptime && hm.musicAt - markAt == M);
			markAt = hm.musicAt;
			Pose(mo, YARD_X, YARD_Y);
			wait2 = M - 1;
		}
		// back in the yard at once: wanted after 210, not before the fast piece has played 350
		if (Seg(wait2) && tt == W - 1) Check("yardWantedAt210Waits", Fast() && hm.changes == 3 && hm.worksFor == W);
		if (tic == cur - 1) Check("yardNotBefore350", Fast() && hm.changes == 3 && level.maptime - markAt == M - 1);
		if (At())
		{
			Check("yardSlowAt350", Slow() && hm.changes == 4 && hm.musicAt - markAt == M);
			Pose(mo, SNIGHT_X, SNIGHT_Y);
		}
		// the secret parts: the works' side
		if (End(400)) { Check("secretNightRoomSlow", Slow() && hm.changes == 4 && hm.worksFor >= 400); Pose(mo, LBATH_X, LBATH_Y); }
		if (End(400))
		{
			Check("leftHandedBathSlow", Slow() && hm.changes == 4 && hm.worksFor >= 800, String.Format("at (%.0f,%.0f)", mo.pos.x, mo.pos.y));
			Pose(mo, TUN_X, TUN_Y);
			mo.health = 0;              // (dead to the handler; nothing hurts him, nothing kills him)
			mo.player.health = 0;
		}
		// dead: nothing changes, nothing is counted
		if (End(100))
		{
			Check("deadNothing", Slow() && hm.changes == 4 && hm.beyondFor == 0 && hm.worksFor >= 800);
			mo.health = 100;
			mo.player.health = 100;
		}
		if (End(S - 1)) Check("aliveNotBefore35", Slow() && hm.changes == 4 && hm.beyondFor == S - 1);
		if (At()) Check("aliveFastAt35", Fast() && hm.changes == 5 && hm.musicAt == level.maptime);
		// saved and loaded here (smoke_MAP20_20.cfg)
		if (End(HOLD))
		{
			Check("savedAndLoaded", false, "no load came (smoke_MAP20_20.cfg saves and loads in this wait)");
			Summary();
		}
	}

	// after the load: the fast piece still, the counts as saved; then the lower yard, the slow one 210 after
	void AfterLoad(Actor mo, bool loaded)
	{
		if (loaded)
		{
			Check("loadKeepsFast", Fast() && hm.changes == 5 && hm.PlaceOf(mo.pos.xy) == HighWaterMusic.P_BEYOND
				&& level.maptime - hm.musicAt >= HighWaterMusic.MIN_PLAYED - HighWaterMusic.SLOW_WAIT
				&& (musplaying.name == "" || musplaying.name ~== HighWaterMusic.FAST));
			loadedAt = tic;
			Pose(mo, YARD_X, YARD_Y);
			return;
		}
		int n = tic - loadedAt;
		if (n == HighWaterMusic.SLOW_WAIT - 1) Check("loadYardNotBefore210", Fast() && hm.changes == 5 && hm.worksFor == HighWaterMusic.SLOW_WAIT - 1);
		if (n < HighWaterMusic.SLOW_WAIT) return;
		Check("loadYardSlowAt210", Slow() && hm.changes == 6 && hm.musicAt == level.maptime);
		Check("changesAsMade", hm.changes == 6 && seen == 6, String.Format("the handler's %d, seen %d, meant 6", hm.changes, seen));
		Summary();
	}
}
