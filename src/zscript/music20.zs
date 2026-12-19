// MAP20 "High Water": the music by the fight (PLAN.md, "MAP20: music by the fight", 2026-12-03; before it "MAP20: music by
// place", 2026-12-02). Vadim, 2026-12-02: "map20 - could we change music for the second half to something more
// active?", and back again when the player returns for the secrets. Built that day by place: the fast piece only beyond
// the sluice. Vadim, 2026-12-03, playing it: "map20 - active music only plays in this room. When I go outside it switch
// back to slow." (the machine hall by the exit door); "it supposed to switch and play while I'm on the active battles,
// let's say started from here -" (the boiler house from its south doorway); "Only if I don't exit after some time, and
// start searching for secrets, it can switch back to the slow one".
// So the level has two halves. The first: the baths, the pump house, the cooling hall, their passages, the secret
// parts on that side (the swimming bath, its left-handed copy, the secret night room, the cell), the outfall and the
// reservoir. The second: the boiler house and everything reached only through it (the yards, the lock K, the squeeze
// stair and terrace, the wheel house with L, U and the spillway, the coal dock). Beyond the sluice: the tunnel, the
// machine hall, the exit strip, the night room. The sluice's own sector (the 32 between) is neither.
// The fights' part is beyond the sluice always, and the second half until the player has first stood in the machine
// hall (the latch `reached`, never cleared): once the hall is reached the yards' fights are behind him, and the yards
// count as away. The level's own slow piece (mapinfo's AJM_EGR5) plays from the load; the fast one on the same harmony,
// AJM_EGR1:
//   once the player has been in the fights' part FAST_WAIT tics (1 s) without a break,
//   back to the slow one once he has been out of it SLOW_WAIT tics (120 s) without a break (searching, not fetching),
//   and never before the piece playing has played MIN_PLAYED tics (10 s), but for the level's first change.
// Entering one side zeroes the other's count; in the sluice both hold; a dead player counts nothing and changes
// nothing. Both ways as often as it happens; the change is a plain S_ChangeMusic.
// The place is known by rectangles the generator checks and leaves as MapSpots (tools/map_highwater.py, its last
// block), args (x0, y0, x1, y1), x0 <= x < x1: 3153 the sluice, 3154 the tunnel with its inner gate, 3155 the hall, the
// exit strip and the night room; from 3156 on (until one is missing, at most 8) the second half's: 3156 the boiler
// house, the yards and the wheel, 3157 the coal dock. The first half is what is in none.
// A savegame keeps every field here, and GZDoom puts on again at a load the music that played when it was saved
// (classic.zs, AjarClassic; map25.zs MODE=7): HighWaterMusicTest saves and loads with the fast piece playing.
// AFTER THE PAIR'S COMPANY (PLAN.md, "MAP20: a second way out of the changing room, and the slow music after the Pair's
// company", 2026-12-17). Vadim, 2026-12-17, playing it: "when I decided not to exit via normal exit and started to search
// for a secret, music supposed to switch back to slow one. It didn't happen."; then, told that every step back into the
// hall or the night room starts the two minutes again: "ok then I know why, I had one half of a pair hanging there and
// returned there several times through that door. Maybe we apply different rule? We could change music just after the
// second ambush?" and "I mean the one when I returned with second part of pair door to the exit room": the Pair's
// company (AjarAmbush cause 66, the hall's and the tunnel's, the arch-vile with them), which comes when a leaf is first
// hung in a night room's brass frame. So: once the company has come (at least one of it spawned: AjarHandler.AmbushTick
// tells CompanyCame) and none of those that came has been alive for QUIET tics (10 s) in a row, the slow piece, for the
// rest of the level, wherever he goes (the latch `calm`, saved, never cleared): the fast one does not come back. One the
// arch-vile raises is alive again (the count starts anew). And QUIET_ANYWAY tics (2 min) after the first of it came the
// slow piece all the same, so that one lost somewhere does not keep the fast one for ever; that count is not begun again
// by anything. Before the company has come, and while it is not quiet, the rule above as it stands; MIN_PLAYED holds,
// and the dead player changes nothing (the company is counted all the same).
// The tests: HighWaterMusicTest below, MAP=MAP20 MODE=20 EXTRA=-nomonsters TIMEOUT=600 tools/smoke.sh (smoke_MAP20_20.cfg);
// MODE=21 and 22 (with the company: every other monster cleared; TIMEOUT=600) the company's rule.
class HighWaterMusic : EventHandler
{
	const FAST = "AJM_EGR1";        // the fast piece, on the slow one's harmony (tools/music.py)
	const FAST_WAIT = 35;           // tics in the fights' part without a break before the fast piece
	const SLOW_WAIT = 4200;         // tics out of it without a break before the slow one (2 min)
	const MIN_PLAYED = 350;         // tics the piece playing has played before any change but the first
	const QUIET = 350;              // tics none of the Pair's company that came has been alive, in a row: the slow piece for good
	const QUIET_ANYWAY = 4200;      // tics after the first of the company came: the slow piece for good all the same
	const SPOT = 3153;              // the MapSpots 3153 (the sluice), 3154 (the tunnel), 3155 (the hall and the night room)
	const SECOND_SPOT = 3156;       // ... and from 3156 on the second half's
	const MAX_SECOND = 8;
	enum EPlace { P_FIRST, P_SECOND, P_SLUICE, P_BEYOND };

	bool ready;
	int box[12];             // the three rectangles, x0 y0 x1 y1 each
	int secondBox[32];       // the second half's, as many as nSecond
	int nSecond;
	string slow;             // the level's own (mapinfo), taken on the first tic
	string playing;          // "" before the first tic
	bool reached;            // the player has stood in the machine hall (box 3155): the yards are away from then on
	int inFor, outFor;       // tics in a row in the fights' part and out of it (both hold in the sluice)
	int changes;
	int musicAt;             // level.maptime of the last change (-1: none yet)
	Array<Actor> company;    // the Pair's company as it came (AjarAmbush cause 66; a corpse stays, and may be raised)
	int companyAt;           // level.maptime the first of it came (came 0: none yet)
	int came;                // how many came
	int quietFor;            // tics in a row none of them has been alive
	bool calm;               // the company has come and is quiet (or QUIET_ANYWAY has passed): slow for good

	// AjarHandler.AmbushTick: a monster of the Pair's company came (cause 66; MAP20's only, and with no handler here
	// on any other level, nothing)
	static void CompanyCame(Actor m)
	{
		let hm = Get();
		if (!hm || !m) return;
		if (!hm.came) hm.companyAt = level.maptime;
		hm.came++;
		hm.company.Push(m);
	}
	int CompanyAlive()
	{
		int n = 0;
		for (int i = 0; i < company.Size(); i++) if (company[i] && company[i].health > 0) n++;
		return n;
	}

	static HighWaterMusic Get() { return HighWaterMusic(EventHandler.Find("HighWaterMusic")); }

	bool InBox(int k, Vector2 p) { return p.x >= box[4 * k] && p.y >= box[4 * k + 1] && p.x < box[4 * k + 2] && p.y < box[4 * k + 3]; }
	bool InSecond(int k, Vector2 p) { return p.x >= secondBox[4 * k] && p.y >= secondBox[4 * k + 1] && p.x < secondBox[4 * k + 2] && p.y < secondBox[4 * k + 3]; }
	int PlaceOf(Vector2 p)
	{
		if (InBox(0, p)) return P_SLUICE;
		if (InBox(1, p) || InBox(2, p)) return P_BEYOND;
		for (int k = 0; k < nSecond; k++)
			if (InSecond(k, p)) return P_SECOND;
		return P_FIRST;
	}
	bool Hot(int at) { return at == P_BEYOND || at == P_SECOND && !reached; }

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
		for (nSecond = 0; nSecond < MAX_SECOND; nSecond++)
		{
			let s = level.CreateActorIterator(SECOND_SPOT + nSecond).Next();
			if (!s) break;
			for (int i = 0; i < 4; i++) secondBox[4 * nSecond + i] = s.args[i];
		}
		if (nSecond == 0)
		{
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info music by the fight: no MapSpot %d, the music stays", SECOND_SPOT);
			return;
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
		if (came && !calm)
		{
			quietFor = CompanyAlive() ? 0 : quietFor + 1;
			if (quietFor >= QUIET || level.maptime - companyAt >= QUIET_ANYWAY)
			{
				calm = true;
				if (CVar.GetCVar("ajar_autotest").GetInt())
					Console.Printf("AJARTEST info music: the Pair's company quiet at t=%d (%d came, quiet %d tics, %d since the first)",
						level.maptime, came, quietFor, level.maptime - companyAt);
			}
		}
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || mo.player.playerstate == PST_DEAD) return;
		Vector2 p = mo.pos.xy;
		if (InBox(2, p)) reached = true;
		int at = PlaceOf(p);
		if (at != P_SLUICE)
		{
			if (Hot(at)) { inFor++; outFor = 0; }
			else { outFor++; inFor = 0; }
		}
		string want = playing;
		if (calm) want = slow;
		else if (playing == FAST) { if (outFor >= SLOW_WAIT) want = slow; }
		else if (inFor >= FAST_WAIT) want = FAST;
		if (want == playing || musicAt >= 0 && level.maptime - musicAt < MIN_PLAYED) return;
		playing = want;
		musicAt = level.maptime;
		changes++;
		S_ChangeMusic(want);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST music=%s t=%d at=%d,%d", want, level.maptime, mo.pos.x, mo.pos.y);
	}
}

// MODE=20 (EXTRA=-nomonsters; tools/smoke_MAP20_20.cfg saves and loads in the lower yard's long stay): the music by the
// fight, by posing the player (the doors and the water are not worked). At load the level's own, the boxes as built,
// the places read as meant. The cooling hall 400: nothing. The boiler house: not at 34 tics, the fast piece at 35 (the
// level's first change). Ten places of the second half, 100 each: still fast, counted in. The cooling hall 1000 and back
// to the boiler house: nothing, the count anew. Dead in the cooling hall 100: nothing counted. Before the hall is
// reached: the cooling hall, the secret night room, the left-handed bath (all away), the sluice 400 (both counts held),
// the cooling hall again: not at 4199 tics away, the slow piece at 4200. The boiler house at once: wanted after 35, not
// before the slow one has played 350, the fast one at 350. The machine hall: `reached`. The lower yard: away now, not
// at 4199, the slow piece at 4200 (saved and loaded on the way: the fast piece, `reached` and the counts come back).
// The boiler house and the upper yard: slow stays. The tunnel: not at 34, the fast one at 35. Under -nosound
// S_ChangeMusic's answer and the engine's music are not to be relied on (soundlab.zs): the handler's own state is
// checked, the engine's only where it says something. The count of changes is checked against the ones the test saw.
// MODE=21 and MODE=22 (with monsters: every other monster cleared by HighWaterTest at load; the player god and NOTARGET;
// AjarHandler.keepAmbushers, so that the company stays and fights; tools/smoke_MAP20_21.cfg saves and loads, _22.cfg
// not): the slow piece after the Pair's company (2026-12-17). Both: at load nothing of the company; the hall: the fast
// piece; a TEAL leaf hung in the south brass frame (by script): the company comes, and nothing changes; the ones still
// to come (the tunnel's, which wait for him nearer) taken away, all that came put down but one (not the arch-vile), kept
// still (Deactivate). MODE=21: one alive holds it (500); that one put down, 200 tics counted quiet, raised (RaiseActor):
// the count anew, alive; put down again: not at 349, the slow piece at 350 quiet; then the hall, the night room (saved
// and loaded there) and the tunnel: never the fast one again. MODE=22: the one kept alive throughout; the night room,
// the cooling hall, the hall, the night room, the tunnel, the night room, the hall: the fast piece until 4199 tics after
// the first came, the slow one at 4200 (the fallback), and not the fast one again.
class HighWaterMusicTest : EventHandler
{
	const MODE = 20;
	const START = 5;
	int tic, cur, tt, checks, fails;
	int seen;                       // the changes the test saw (the playing piece other than on the tic before)
	string lastSeen;
	int lastIn, lastOut;            // the handler's counts on the tic before (at a load: as saved)
	int markAt;                     // a change's maptime
	int loadedAt;                   // the test's tic of the load (0: none)
	bool finished;
	transient bool live;            // false again after a load (WorldLoaded is not called then for this check)
	HighWaterMusic hm;

	int tmode;
	bool Testing() { tmode = CVar.GetCVar("ajar_autotest").GetInt(); return (tmode == MODE || tmode == 21 || tmode == 22) && level.mapname ~== "MAP20"; }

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
		return String.Format("t=%d playing %s (the engine: %s), changes %d (seen %d), the last at %d, in %d, out %d, reached %d",
			level.maptime, hm.playing, musplaying.name, hm.changes, seen, hm.musicAt, hm.inFor, hm.outFor, hm.reached);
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

	static const string PLACES[] = { "first", "second", "sluice", "beyond" };
	void PlaceCheck(string name, double x, double y, int want)
	{
		int got = hm.PlaceOf((x, y));
		Check("place_" .. name, got == want, String.Format("(%.0f,%.0f) %s, meant %s", x, y, PLACES[got], PLACES[want]));
	}
	bool BoxIs(int k, int x0, int y0, int x1, int y1)
	{
		return hm.secondBox[4 * k] == x0 && hm.secondBox[4 * k + 1] == y0 && hm.secondBox[4 * k + 2] == x1 && hm.secondBox[4 * k + 3] == y1;
	}

	// places (the generator's: tools/map_highwater.py; the copy and the secret night room as map20.zs's)
	const YARD_X = 5100; const YARD_Y = 1000;           // the lower yard, dry at rest
	const TUN_X = 5300; const TUN_Y = 1312;             // the tunnel
	const HALL_X = 5824; const HALL_Y = 1184;           // the machine hall
	const NIGHT_X = 6208; const NIGHT_Y = 1312;         // the night room
	const SLUICE_X = 5200; const SLUICE_Y = 1312;       // the sluice's own sector
	const SNIGHT_X = -1216; const SNIGHT_Y = -1064;     // the secret night room
	const LBATH_X = -1024; const LBATH_Y = -1696;       // the left-handed bath (map20.zs: CX - (STEPS_FOOT + 24), 352 + CY)
	const BH_X = 3968; const BH_Y = 200;                // the boiler house's floor
	const COOL_X = 2816; const COOL_Y = 368;            // the cooling hall's floor
	const UY_X = 4400; const UY_Y = 2800;               // the upper yard
	// the second half wandered, 100 tics each, in this order
	const WANDERS = 10;
	static const string WANDER[] = { "lowerYard", "upperYard", "lock", "poolL", "poolU", "catwalk", "boilerHouseWest", "quay", "cut", "alcove" };
	static const int WANDER_X[] = { YARD_X, UY_X, 4032, 4768, 4600, 4208, 3800, 3000, 3000, 2536 };
	static const int WANDER_Y[] = { YARD_Y, UY_Y, 2080, 2000, 2192, 448, 560, 1440, 1584, 1700 };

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
		if (!h) h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (loaded && tmode == 21)
		{
			// saved and loaded in the night room's stay after the company is quiet: the slow piece, the latch, the company
			loadedAt = tic;
			Check("company_loadKeepsAll", Slow() && hm.calm && hm.changes == 2 && hm.came == cameSaved && hm.company.Size() == cameSaved
				&& hm.CompanyAlive() == 0 && hm.PlaceOf(mo.pos.xy) == HighWaterMusic.P_BEYOND && hm.inFor == lastIn + 1 && lastIn > 0
				&& (musplaying.name == "" || musplaying.name ~== "AJM_EGR5"),
				String.Format("test tic %d, in %d as saved, %d came", tic, lastIn, cameSaved));
		}
		else if (loaded)
		{
			// saved and loaded in the lower yard's stay after the hall (smoke_MAP20_20.cfg): the fast piece, the latch, the counts
			loadedAt = tic;
			Check("loadKeepsAll", Fast() && hm.reached && hm.changes == 3 && hm.PlaceOf(mo.pos.xy) == HighWaterMusic.P_SECOND
				&& hm.outFor == lastOut + 1 && lastOut > 0 && hm.inFor == 0 && lastIn == 0
				&& (musplaying.name == "" || musplaying.name ~== HighWaterMusic.FAST),
				String.Format("test tic %d, out %d as saved", tic, lastOut));
		}
		if (tmode == 21 || tmode == 22) Company(mo);
		else Steps(mo);
		cameSaved = hm.came;
		lastIn = hm.inFor;
		lastOut = hm.outFor;
	}

	void Steps(Actor mo)
	{
		cur = START;
		int S = HighWaterMusic.FAST_WAIT, W = HighWaterMusic.SLOW_WAIT, M = HighWaterMusic.MIN_PLAYED;
		int F = HighWaterMusic.P_FIRST, H = HighWaterMusic.P_SECOND, B = HighWaterMusic.P_BEYOND;

		if (At())
		{
			Check("loadLevelsOwn", hm.slow ~== "AJM_EGR5" && Slow() && hm.changes == 0 && hm.musicAt == -1 && !hm.reached
				&& (musplaying.name == "" || musplaying.name ~== "AJM_EGR5"));
			Check("bothPiecesThere", Wads.CheckNumForName("AJM_EGR5", Wads.ns_music) >= 0 && Wads.CheckNumForName(HighWaterMusic.FAST, Wads.ns_music) >= 0);
			Check("boxesAsBuilt", hm.box[0] == 5184 && hm.box[2] == 5216 && hm.box[4] == 5216 && hm.box[6] == 5600 && hm.box[8] == 5600
				&& hm.nSecond == 3 && BoxIs(0, 3584, 0, 5184, 3264) && BoxIs(1, 2368, 1408, 3584, 1760) && BoxIs(2, 4352, -240, 5184, 864),
				String.Format("sluice %d,%d..%d,%d tunnel %d,%d..%d,%d hall %d,%d..%d,%d; second half %d: %d,%d..%d,%d and %d,%d..%d,%d",
				hm.box[0], hm.box[1], hm.box[2], hm.box[3], hm.box[4], hm.box[5], hm.box[6], hm.box[7], hm.box[8], hm.box[9], hm.box[10], hm.box[11],
				hm.nSecond, hm.secondBox[0], hm.secondBox[1], hm.secondBox[2], hm.secondBox[3], hm.secondBox[4], hm.secondBox[5], hm.secondBox[6], hm.secondBox[7]));
			// as on 2026-12-02, by their meaning now
			PlaceCheck("start", mo.pos.x, mo.pos.y, F);
			PlaceCheck("lowerYard", YARD_X, YARD_Y, H);
			PlaceCheck("filterHouse", 4800, 300, H);                // (2026-12-19: its own box, the third)
			PlaceCheck("filterHouseTower", 5040, -100, H);
			PlaceCheck("wheelLamp", 5176, 1312, H);
			PlaceCheck("sluice", SLUICE_X, SLUICE_Y, HighWaterMusic.P_SLUICE);
			PlaceCheck("tunnelWest", 5220, 1312, B);
			PlaceCheck("tunnel", TUN_X, TUN_Y, B);
			PlaceCheck("innerGate", 5584, 1312, B);
			PlaceCheck("hall", HALL_X, HALL_Y, B);
			PlaceCheck("exitStrip", 6064, 1312, B);
			PlaceCheck("nightRoom", NIGHT_X, NIGHT_Y, B);
			PlaceCheck("nightRecessSouth", 6208, 1100, B);
			PlaceCheck("nightRecessNorth", 6208, 1520, B);
			PlaceCheck("outfall", 5400, 1664, F);
			PlaceCheck("reservoir", 5400, 2784, F);
			PlaceCheck("secretNightRoom", SNIGHT_X, SNIGHT_Y, F);
			PlaceCheck("leftHandedBath", LBATH_X, LBATH_Y, F);
			// the second half
			PlaceCheck("boilerHouse", BH_X, BH_Y, H);
			PlaceCheck("boilerHouseWest", 3800, 560, H);
			PlaceCheck("catwalk", 4208, 448, H);
			PlaceCheck("yardGate", 3648, 816, H);
			PlaceCheck("upperYard", UY_X, UY_Y, H);
			PlaceCheck("squeezeStair", 3672, 2100, H);
			PlaceCheck("lock", 4032, 2080, H);
			PlaceCheck("poolL", 4768, 2000, H);
			PlaceCheck("poolU", 4600, 2192, H);
			PlaceCheck("spillway", 4896, 2160, H);
			PlaceCheck("dockGateway", 3568, 1472, H);
			PlaceCheck("quay", 3000, 1440, H);
			PlaceCheck("cut", 3000, 1584, H);
			PlaceCheck("cutWestRecess", 2400, 1584, H);
			PlaceCheck("alcove", 2536, 1700, H);
			// the first half
			PlaceCheck("coolingHall", COOL_X, COOL_Y, F);
			PlaceCheck("coolingWalkway", 2816, 704, F);
			PlaceCheck("stairWalkwayToBoilerHouse", 3456, 416, F);
			PlaceCheck("pumpHouse", 2016, 384, F);
			PlaceCheck("pass", 3360, -448, F);
			PlaceCheck("stairPassToBoilerHouse", 3680, -200, F);
			PlaceCheck("plungeHall", 800, 200, F);
			PlaceCheck("changingRoom", 224, 192, F);
			PlaceCheck("poolside", -176, 320, F);
			PlaceCheck("cell", -800, -2224, F);
			Pose(mo, COOL_X, COOL_Y);
		}
		// the cooling hall: nothing
		if (End(400)) { Check("coolingHallNothing", Slow() && hm.changes == 0 && hm.inFor == 0 && hm.outFor >= 400); Pose(mo, BH_X, BH_Y); }
		// the boiler house: the fast piece at 35 tics, not before (the level's first change: no 10 s)
		if (End(S - 1)) Check("boilerHouseNotBefore35", Slow() && hm.changes == 0 && hm.inFor == S - 1 && hm.outFor == 0);
		if (At())
		{
			Check("boilerHouseFastAt35", Fast() && hm.changes == 1 && hm.musicAt == level.maptime && hm.inFor == S);
			Pose(mo, WANDER_X[0], WANDER_Y[0]);
		}
		// the second half wandered: still fast, counted in
		for (int k = 0; k < WANDERS; k++)
		{
			if (!End(100)) continue;
			Check("stillFast_" .. WANDER[k], Fast() && hm.changes == 1 && hm.outFor == 0 && hm.inFor == S + 100 * (k + 1)
				&& hm.PlaceOf(mo.pos.xy) == H, String.Format("at (%.0f,%.0f)", mo.pos.x, mo.pos.y));
			if (k + 1 < WANDERS) Pose(mo, WANDER_X[k + 1], WANDER_Y[k + 1]);
			else Pose(mo, COOL_X, COOL_Y);
		}
		// a hop of 1000 into the first half and back: nothing, the count anew
		if (End(1000)) { Check("hopFirstNothing", Fast() && hm.changes == 1 && hm.inFor == 0 && hm.outFor == 1000); Pose(mo, BH_X, BH_Y); }
		if (End(10))
		{
			Check("hopBackCountsAnew", Fast() && hm.changes == 1 && hm.outFor == 0 && hm.inFor == 10);
			Pose(mo, COOL_X, COOL_Y);
			mo.health = 0;              // (dead to the handler; nothing hurts him, nothing kills him)
			mo.player.health = 0;
		}
		// dead: nothing counted, nothing changed
		if (End(100))
		{
			Check("deadNothing", Fast() && hm.changes == 1 && hm.inFor == 10 && hm.outFor == 0);
			mo.health = 100;
			mo.player.health = 100;
		}
		// before the hall is reached: two minutes away in the first half (the secret parts count as away; the sluice holds)
		if (End(1000)) { Check("coolingHallCountsAway", Fast() && hm.changes == 1 && hm.outFor == 1000 && hm.inFor == 0 && !hm.reached); Pose(mo, SNIGHT_X, SNIGHT_Y); }
		if (End(500)) { Check("secretNightRoomAway", Fast() && hm.changes == 1 && hm.outFor == 1500 && hm.PlaceOf(mo.pos.xy) == F); Pose(mo, LBATH_X, LBATH_Y); }
		if (End(500))
		{
			Check("leftHandedBathAway", Fast() && hm.changes == 1 && hm.outFor == 2000 && hm.PlaceOf(mo.pos.xy) == F, String.Format("at (%.0f,%.0f)", mo.pos.x, mo.pos.y));
			Pose(mo, SLUICE_X, SLUICE_Y);
		}
		if (End(400)) { Check("sluiceHoldsBoth", Fast() && hm.changes == 1 && hm.outFor == 2000 && hm.inFor == 0); Pose(mo, COOL_X, COOL_Y); }
		if (End(W - 2000 - 1)) Check("coolingHallNotAt4199", Fast() && hm.changes == 1 && hm.outFor == W - 1 && !hm.reached);
		if (At())
		{
			Check("coolingHallSlowAt4200", Slow() && hm.changes == 2 && hm.musicAt == level.maptime && hm.outFor == W);
			markAt = hm.musicAt;
			Pose(mo, BH_X, BH_Y);
		}
		// the boiler house at once: wanted after 35, not before the slow one has played 350
		if (End(M - 1)) Check("boilerHouseNotBefore350", Slow() && hm.changes == 2 && hm.inFor == M - 1 && level.maptime - markAt == M - 1);
		if (At())
		{
			Check("boilerHouseFastAt350", Fast() && hm.changes == 3 && hm.musicAt - markAt == M && hm.inFor == M && !hm.reached);
			Pose(mo, HALL_X, HALL_Y);
		}
		// the machine hall: reached
		if (End(100)) { Check("hallReached", Fast() && hm.changes == 3 && hm.reached && hm.inFor == M + 100); Pose(mo, YARD_X, YARD_Y); }
		// the lower yard after it: away now; the slow piece at 4200 (saved and loaded in this stay)
		if (End(1)) Check("yardAwayAfterHall", Fast() && hm.changes == 3 && hm.inFor == 0 && hm.outFor == 1 && hm.PlaceOf(mo.pos.xy) == H);
		if (End(W - 2)) Check("yardNotAt4199", Fast() && hm.changes == 3 && hm.outFor == W - 1);
		if (At())
		{
			Check("yardSlowAt4200", Slow() && hm.changes == 4 && hm.musicAt == level.maptime && hm.outFor == W);
			markAt = hm.musicAt;
			Pose(mo, BH_X, BH_Y);
		}
		// the boiler house and the upper yard: slow stays
		if (End(200)) { Check("boilerHouseSlowStays", Slow() && hm.changes == 4 && hm.inFor == 0 && hm.outFor == W + 200); Pose(mo, UY_X, UY_Y); }
		if (End(200)) { Check("upperYardSlowStays", Slow() && hm.changes == 4 && hm.inFor == 0 && hm.outFor == W + 400); Pose(mo, TUN_X, TUN_Y); }
		// the tunnel: the fast piece at 35 (the slow one has played over 350)
		if (End(S - 1)) Check("tunnelNotBefore35", Slow() && hm.changes == 4 && hm.inFor == S - 1 && level.maptime - markAt >= M);
		if (At())
		{
			Check("tunnelFastAt35", Fast() && hm.changes == 5 && hm.musicAt == level.maptime && hm.inFor == S);
			Check("savedAndLoaded", loadedAt > 0, "the load came in the lower yard's stay (smoke_MAP20_20.cfg)");
			Check("changesAsMade", hm.changes == 5 && seen == 5, String.Format("the handler's %d, seen %d, meant 5", hm.changes, seen));
			Summary();
		}
	}

	// --- MODE=21 and 22: the slow piece after the Pair's company (2026-12-17) ------------------------------------------
	const BRASS_S = 194;                // the night room's south brass frame (map20.zs); the company's arg
	const COMPANY_CAUSE = 66;
	AjarHandler h;
	int cameSaved;                      // the company that came, as on the tic before (at a load: as saved)
	Actor kept;                         // the one of the company kept alive
	int killedAt;

	void KillAll(Actor but = null)
	{
		for (int i = 0; i < hm.company.Size(); i++)
		{
			let a = hm.company[i];
			if (a && a.health > 0 && a != but) a.DamageMobj(null, null, a.health + 1000, 'None', DMG_FORCED);
		}
		let mi = ThinkerIterator.Create("Actor");
		Actor m;
		while (m = Actor(mi.Next())) if (m.bMissile) m.Destroy();
	}
	string CompanyStr()
	{
		string s = "";
		for (int i = 0; i < hm.company.Size(); i++)
		{
			let a = hm.company[i];
			s = s .. (a ? String.Format(" %s%s", a.GetClassName(), a.health > 0 ? "" : "(dead)") : " gone");
		}
		return String.Format("%d came at %d, %d alive, quiet %d, calm %d:%s", hm.came, hm.companyAt, hm.CompanyAlive(), hm.quietFor, hm.calm, s);
	}
	// the company's start, both modes: the hall; the leaf; the company comes; all but one put down, the rest not to come
	void CompanyStart(Actor mo)
	{
		int S = HighWaterMusic.FAST_WAIT;
		if (At())
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			int left = 0;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) left++;
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			h.keepAmbushers = true;
			Check("company_atLoad", Slow() && hm.changes == 0 && !hm.came && !hm.calm && left == 0, String.Format("%d monsters left", left));
			Pose(mo, HALL_X, HALL_Y);
		}
		if (End(100))
		{
			Check("company_hallFast", Fast() && hm.changes == 1 && !hm.came);
			AjarDoor leaf = h.LabLeaf(8, 0);
			if (h.carried) h.BeltPutBack(h.carried);
			h.TakeLeaning(leaf, mo);
			h.UseFrame(h.FindFrame(BRASS_S), mo);
			Check("company_leafInTheSouthFrame", leaf && leaf.frame == h.FindFrame(BRASS_S), String.Format("said \"%s\"", h.said));
			Pose(mo, HALL_X, HALL_Y);
		}
		if (End(400))
		{
			Check("company_comesNothingChanges", Fast() && hm.changes == 1 && hm.came > 0 && hm.CompanyAlive() > 0 && !hm.calm
				&& hm.companyAt > 0, CompanyStr());
			// the ones still to come taken away; all but one put down (not the arch-vile: it would raise them), kept still
			int pending = 0;
			let it = ThinkerIterator.Create("AjarAmbush");
			Actor a;
			while (a = Actor(it.Next())) if (a.args[0] == COMPANY_CAUSE) { pending++; a.Destroy(); }
			for (int i = 0; !kept && i < hm.company.Size(); i++)
				if (hm.company[i] && hm.company[i].health > 0 && !(hm.company[i] is "Archvile")) kept = hm.company[i];
			KillAll(kept);
			if (kept) kept.Deactivate(null);
			Check("company_allButOneDown", kept && hm.CompanyAlive() == 1, String.Format("%d not yet come taken away; %s", pending, CompanyStr()));
			Pose(mo, HALL_X, HALL_Y);
		}
	}

	void Company(Actor mo)
	{
		cur = START;
		CompanyStart(mo);
		int Q = HighWaterMusic.QUIET, A = HighWaterMusic.QUIET_ANYWAY;
		int B = HighWaterMusic.P_BEYOND;
		if (tmode == 21)
		{
			if (End(500))
			{
				Check("company_oneAliveHolds", Fast() && !hm.calm && hm.quietFor == 0 && hm.CompanyAlive() == 1 && hm.changes == 1, CompanyStr());
				KillAll();
				killedAt = level.maptime;
				Pose(mo, NIGHT_X, NIGHT_Y);
			}
			if (End(200))
			{
				Check("company_quietCounting", Fast() && !hm.calm && hm.quietFor == level.maptime - killedAt && hm.CompanyAlive() == 0, CompanyStr());
				bool raised = kept && mo.RaiseActor(kept, 2 /* RF_NOCHECKPOSITION */);
				Check("company_oneRaised", raised && kept.health > 0, CompanyStr());
			}
			if (End(100))
			{
				Check("company_raisedHolds", Fast() && !hm.calm && hm.quietFor == 0 && hm.CompanyAlive() == 1, CompanyStr());
				KillAll();
				killedAt = level.maptime;
			}
			if (End(Q - 1)) Check("company_notAt349", Fast() && !hm.calm && hm.quietFor == Q - 1 && hm.changes == 1, CompanyStr());
			if (At())
			{
				Check("company_slowAt350", Slow() && hm.calm && hm.changes == 2 && hm.musicAt == level.maptime && level.maptime - killedAt == Q, CompanyStr());
				Pose(mo, HALL_X, HALL_Y);
			}
			if (End(400)) { Check("company_neverFastAgain_hall", Slow() && hm.changes == 2 && hm.inFor >= 400); Pose(mo, NIGHT_X, NIGHT_Y); }
			if (End(1500))
			{
				Check("company_neverFastAgain_nightRoom", Slow() && hm.changes == 2 && hm.PlaceOf(mo.pos.xy) == B);
				Check("company_savedAndLoaded", loadedAt > 0, "the load came in the night room's stay (smoke_MAP20_21.cfg)");
				Pose(mo, TUN_X, TUN_Y);
			}
			if (End(400))
			{
				Check("company_neverFastAgain_tunnel", Slow() && hm.changes == 2 && hm.calm);
				Check("company_changesAsMade", hm.changes == 2 && seen == 2, String.Format("the handler's %d, seen %d, meant 2", hm.changes, seen));
				Summary();
			}
			return;
		}
		// MODE=22: the one kept alive; steps in and out of the night room; the fallback 4200 after the first came
		static const string HOP[] = { "nightRoom", "coolingHall", "hall", "nightRoom2", "tunnel", "nightRoom3", "hall2" };
		static const int HOP_X[] = { NIGHT_X, COOL_X, HALL_X, NIGHT_X, TUN_X, NIGHT_X, HALL_X };
		static const int HOP_Y[] = { NIGHT_Y, COOL_Y, HALL_Y, NIGHT_Y, TUN_Y, NIGHT_Y, HALL_Y };
		static const int HOP_T[] = { 1000, 300, 1000, 1000, 400, 1000, 400 };
		if (hm.came && level.maptime == hm.companyAt + A - 1)
			Check("company_fallbackNotAt4199", Fast() && !hm.calm && hm.CompanyAlive() == 1 && hm.changes == 1, CompanyStr());
		if (hm.came && level.maptime == hm.companyAt + A)
			Check("company_fallbackSlowAt4200", Slow() && hm.calm && hm.musicAt == level.maptime && hm.CompanyAlive() == 1 && hm.changes == 2, CompanyStr());
		for (int k = 0; k < 7; k++)
		{
			if (tic == cur) Pose(mo, HOP_X[k], HOP_Y[k]);
			if (!End(HOP_T[k])) continue;
			if (level.maptime < hm.companyAt + A)
				Check("company_fastUntilTheFallback_" .. HOP[k], Fast() && !hm.calm && hm.CompanyAlive() == 1 && hm.changes == 1, CompanyStr());
			else
				Check("company_slowAfterTheFallback_" .. HOP[k], Slow() && hm.calm && hm.changes == 2 && hm.CompanyAlive() == 1, CompanyStr());
		}
		if (End(1))
		{
			Check("company_fallbackPassed", level.maptime > hm.companyAt + A && hm.calm, CompanyStr());
			Check("company_changesAsMade", hm.changes == 2 && seen == 2, String.Format("the handler's %d, seen %d, meant 2", hm.changes, seen));
			Summary();
		}
	}
}
