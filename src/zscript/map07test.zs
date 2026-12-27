// MAP07's ravine, its east end (tools/map_hinges7.py: the way up out of the east half, MAP28 NOW's worn path, and what
// is left of the low road's mouth beside it, map_return_hill.east_path(); Vadim's notes of 2026-12-18): MODE 3.  MAP=MAP07 MODE=3 tools/smoke.sh <dir>
// Since 2026-12-26 also the cave under the far bank and the building's front over it (Cave()): the leaf shut, drawn by
// crossing the cave from the Stray place and by the house's lever, walked through; the front, its blinds, the banks.
// (tools/smoke_MAP07_3.cfg shoots at 70 n; MODE 90: the hill's pictures paired with MAP28's, MODE 91: the lane's garden wall, at the end). First the views (the same spots before and after: each view's line says
// what it shows), then by real walks: the player from the ravine's floor up the path onto the hillside and down it
// again, and a body as wide as the ravine's demons and spectres (radius 30) moved up it a step of 8 at a time
// (TryMove: the steps it can climb, the bodies it cannot pass) and down again.
// Scaffolding: god mode and no target; every monster taken away at the start (the views are of the places, and
// nothing is to stand in the walks' way); the player posed from one part to the next.

class SmallHoursPathTest : EventHandler
{
	const WALKKEY = 0x1900;
	const PIT = -128;
	int tic, cur, tt, checks, fails, viewN;
	bool finished;
	Actor body;

	bool walling;                      // MODE 91, the garden wall between the lane and the court (Wall07); the same way
	bool rounding;                     // MODE 92, the garden walls round the grounds (Grounds07); the same way
	bool pairing;                      // MODE 90, the paired pictures (Pairs07); then ajar_autotest is 3 (below)
	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 3 && level.mapname ~== "MAP07"; }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	// a slot of 70 tics: its view posed at its first tic, shot by the cfg 54 tics on
	bool Slot() { if (Seg(69)) {} return At(); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Where(Actor a) { return a ? String.Format("(%.1f,%.1f,%.1f)", a.pos.x, a.pos.y, a.pos.z) : "gone"; }
	static bool Near(double a, double b) { return abs(a - b) < 0.5; }

	// --- the player's controls (as map28hilltest.zs) ------------------------------------------------------------------
	int fwd;
	void Keys(int f = 0) { fwd = f; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !fwd) return;
		pp.player.cmd.forwardmove = fwd;
		pp.HandleMovement();
	}
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	void View(Actor mo, string what, Vector2 p, double ang, double pitch = 0)
	{
		Pose(mo, p.x, p.y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	// steer toward the first of `way` not yet reached (within 10), walking
	void Steer(Actor mo, Array<double> way)
	{
		while (way.Size() >= 2 && (mo.pos.xy - (way[0], way[1])).Length() < 10) way.Delete(0, 2);
		if (way.Size() < 2) { Keys(); return; }
		Vector2 d = (way[0], way[1]) - mo.pos.xy;
		mo.angle = VectorAngle(d.x, d.y);
		Keys(WALKKEY);
	}
	// the body: a step of at most 8 toward the first of `way` not yet reached, by TryMove (it climbs 24 at most, as a
	// monster does, and stops at what it cannot pass); then it falls to its floor
	int bodyStuck;
	void Nudge(Array<double> way)
	{
		if (!body) return;
		while (way.Size() >= 2 && (body.pos.xy - (way[0], way[1])).Length() < 1) way.Delete(0, 2);
		if (way.Size() < 2) return;
		Vector2 d = (way[0], way[1]) - body.pos.xy;
		double n = d.Length();
		Vector2 to = body.pos.xy + d * min(8, n) / n;
		if (!body.TryMove(to, true)) bodyStuck++;
		body.SetZ(body.floorz);
	}

	// up: from the ravine's floor west of the path, east up its steps along their middle, and south onto the hillside
	// (the player 16 short of the end wall at x 800, the body 30 short); down the same way back
	// (WAYS: the player up, down; the body up, down: five points each)
	enum EWay { W_UP, W_DOWN, W_BODY_UP, W_BODY_DOWN };
	static const double WAYS[] = { 528, 2500, 528, 2440, 780, 2440, 780, 2370, 700, 2300,
	                               780, 2370, 780, 2440, 528, 2440, 528, 2500, 480, 2530,
	                               528, 2500, 528, 2440, 766, 2440, 766, 2370, 700, 2300,
	                               766, 2370, 766, 2440, 528, 2440, 528, 2500, 480, 2530 };
	Array<double> way;
	void Load(int k) { way.Clear(); for (int i = 0; i < 10; i++) way.Push(WAYS[k * 10 + i]); }

	override void WorldTick()
	{
		// MODE 90: ajar.zs runs the level's walk at a mode it does not know, and nothing at 3
		if (level.mapname ~== "MAP07" && CVar.GetCVar("ajar_autotest").GetInt() == 90) { pairing = true; CVar.FindCVar("ajar_autotest").SetInt(3); }
		if (level.mapname ~== "MAP07" && CVar.GetCVar("ajar_autotest").GetInt() == 91) { walling = true; CVar.FindCVar("ajar_autotest").SetInt(3); }
		if (level.mapname ~== "MAP07" && CVar.GetCVar("ajar_autotest").GetInt() == 92) { rounding = true; CVar.FindCVar("ajar_autotest").SetInt(3); }
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			Array<Actor> gone;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
			Info(String.Format("path: %d monsters taken away", gone.Size()));
		}
		cur = 2;
		if (!finished) { if (pairing) Pairs07(mo); else if (walling) Wall07(mo); else if (rounding) Grounds07(mo); else Script(mo); }
		Drive(mo);
	}

	void Script(Actor mo)
	{
		if (Seg(15)) {}
		// --- the views -------------------------------------------------------------------------------------------------
		if (At()) { mo.bInvisible = true; View(mo, "his note's spot: the ravine's east end from the floor, east (image1)", (470, 2540), 0, 0); }
		if (Slot()) View(mo, "the east end from the ravine's floor, by the far bank (MAP28 MODE 17's view)", (470, 2585), 318, -6);
		if (Slot()) View(mo, "the path from the floor by the pool, east", (380, 2540), 340, 0);
		if (Slot()) View(mo, "the path from the hillside above, down it (MAP28 MODE 17's view)", (600, 2370), 45, 35);
		if (Slot()) View(mo, "from the hillside at the path's head, west down the steps", (790, 2380), 165, 25);
		if (Slot()) View(mo, "the boulders and the weeds close, from the path's middle", (640, 2450), 60, 20);
		if (Slot()) View(mo, "along the ravine from the west, the wreck and the path beyond", (-120, 2500), 2, 0);
		if (Slot()) View(mo, "the ravine's east end from the knoll's edge, across", (390, 2620), 330, 18);
		if (Slot()) View(mo, "the low road's mouth close: what shows of the portal, packed with the fall, the heap", (650, 2540), 5, -8);
		if (Slot()) { View(mo, "(the views done)", (470, 2540), 0, 0); mo.bInvisible = false; }
		if (Seg(69)) {}
		Cave(mo);
		mo.bInvisible = false;
		// --- the player up the path onto the hillside, and down it --------------------------------------------------
		if (At())
		{
			Pose(mo, 480, 2530, 0);
			Load(W_UP);
			Check("pathFootOnRavineFloor", Near(mo.pos.z, PIT), Where(mo));
		}
		if (Seg(400))
		{
			Steer(mo, way);
			if (tt == 399) { Keys(); Check("upEastPathOntoHillside", mo.pos.y < 2400 && Near(mo.pos.z, 0) && way.Size() == 0, Where(mo)); }
		}
		if (At()) { Pose(mo, 700, 2300, 90); Load(W_DOWN); }
		if (Seg(400))
		{
			Steer(mo, way);
			if (tt == 399) { Keys(); Check("downEastPathIntoRavine", mo.pos.y > 2500 && Near(mo.pos.z, PIT) && way.Size() == 0, Where(mo)); }
		}
		// --- a body 60 wide (a demon's) up and down it ----------------------------------------------------------------
		if (At())
		{
			Pose(mo, -300, 2200, 0);                    // (the player well out of its way)
			body = Actor.Spawn("Demon", (480, 2530, PIT));
			if (body)
			{
				body.bNoTarget = true;
				body.speed = 0;
				body.tics = -1;
				body.bFriendly = true;
			}
			Load(W_BODY_UP);
			bodyStuck = 0;
			Check("bodyFitsAtFoot", body && body.TestMobjLocation() && Near(body.pos.z, PIT), Where(body));
		}
		if (Seg(200))
		{
			Nudge(way);
			if (tt == 199) Check("demonUpEastPathOntoHillside", body && body.pos.y < 2400 && Near(body.pos.z, 0) && way.Size() == 0,
				String.Format("%s, refused %d steps", Where(body), bodyStuck));
		}
		if (At()) { Load(W_BODY_DOWN); bodyStuck = 0; }
		if (Seg(200))
		{
			Nudge(way);
			if (tt == 199) Check("demonDownEastPathIntoRavine", body && body.pos.y > 2500 && Near(body.pos.z, PIT) && way.Size() == 0,
				String.Format("%s, refused %d steps", Where(body), bodyStuck));
		}
		if (At())
		{
			if (body) body.Destroy();
			Console.Printf("AJARTEST smallHoursPathDone=1 views=%d checks=%d failed=%d", viewN, checks, fails);
			finished = true;
		}
	}

	// --- the cave under the far bank, and the front over it (2026-12-26, map_hinges7.cave()) --------------------------------
	// Slots of 70 tics, a picture each (the cfg shoots 54 tics into one). First by the Stray door, shut in: its place in the
	// cave's west wall is what it opens onto and is walked out of, and crossing the cave draws the bolt; then, the leaf
	// shut again by the test, from the house's lever.
	AjarHandler h;
	double Gap() { return h.LeafGap((-784, 2600)); }
	int secretsAt;
	void Cave(Actor mo)
	{
		if (!h) h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (At())
		{
			Check("caveShut", Gap() < 1, String.Format("open %.0f", Gap()));
			secretsAt = level.found_secrets;
			View(mo, "walking at the shut cave door", (-784, 2540), 90);
			Keys(WALKKEY);
		}
		if (Seg(69) && tt == 60) { Check("shutLeafHolds", mo.pos.y < 2592 && mo.pos.y > 2560, Where(mo)); Keys(); }
		if (At()) { mo.bInvisible = true; View(mo, "the cave's west wall, the Stray place shut", (-740, 2730), 180); mo.SetZ(PIT); }
		if (Seg(69)) {}
		if (At())
		{
			h.DrawStray();                                                   // (the boiler house's place: the pool goes in order)
			h.Take(mo, 7);
			let f = h.FindFrame(101);
			f.Activate(mo);
			if (f.door) f.door.strayTics = 600;
			View(mo, "the Stray place open: the road through it", (-740, 2730), 180);
			Check("strayOpensOnCave", h.FindLine(271).getPortalDestination() != null);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the same from the knoll, west over the bank: nothing of it above the ground", (-440, 2736), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the same from the roof's edge, down on the bank", (-740, 1670), 100, 6);
		if (Seg(69)) {}
		if (At()) { mo.bInvisible = false; View(mo, "through the Stray door into the cave", (192, -400), 90); Keys(WALKKEY); }
		if (Seg(69))
		{
			if (tt == 24) Keys();
			if (tt == 40) Check("throughStrayIntoCave", mo.pos.x > -912 && mo.pos.x < -672 && mo.pos.y > 2608 && mo.pos.y < 2800 && Near(mo.pos.z, PIT), Where(mo));
			if (tt == 41) Check("caveIsASecret", level.found_secrets == secretsAt + 1 && level.total_secrets == 4, String.Format("%d of %d", level.found_secrets, level.total_secrets));
			if (tt == 42) { Check("stillShut", Gap() < 1); Pose(mo, -784, 2720, 270); Keys(WALKKEY); }
			if (tt == 62) Keys();
		}
		if (At()) View(mo, "out of the open door, from inside", (-784, 2760), 270);
		if (Seg(69) && tt == 40) Check("crossingDrawsTheBolt", Gap() > 90, String.Format("open %.0f", Gap()));
		if (At())
		{
			let it = level.CreateSectorTagIterator(404);                      // the leaf down again: the other way in, afresh
			int i = it.Next();
			if (i >= 0) level.CreateFloor(level.Sectors[i], Floor.floorMoveToValue, null, 64, -128);
			View(mo, "the cave's roof and door from inside", (-700, 2780), 235, -14);
		}
		if (Seg(69)) {}
		if (At()) { Check("shutAgain", Gap() < 1, String.Format("open %.0f", Gap())); View(mo, "the cave's lever, on the house's west wall", (-340, 3120), 180); h.FindLine(308).Activate(mo, 0, SPAC_Use); }
		if (Seg(69) && tt == 40) Check("leverDrawsTheBolt", Gap() > 90 && h.said.IndexOf("a bolt is drawn") >= 0, String.Format("open %.0f; said: %s", Gap(), h.said));
		if (At()) { View(mo, "through the open door from the ravine", (-784, 2520), 90); Keys(WALKKEY); }
		if (Seg(69))
		{
			if (tt == 30) { Keys(); Check("walksIn", mo.pos.y > 2624 && Near(mo.pos.z, PIT), Where(mo)); View(mo, "the open door from the ravine", (-784, 2470), 90); }
		}
		if (At()) { mo.bInvisible = true; View(mo, "the house's windows, the blinds drawn", (-300, 2820), 122); }
		if (Seg(69)) {}
		if (At()) View(mo, "one of them close", (-384, 2890), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "the front east of the house's door", (0, 2640), 60, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "the far bank east of the knoll", (380, 2700), 20, -5);
		if (Seg(69)) {}
		if (At()) View(mo, "the far bank west of the knoll", (-450, 2700), 160, -5);
		if (Seg(69)) {}
		if (At()) View(mo, "the whole north edge from the roof's edge", (-640, 1680), 60, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the bank's west end and the horizon from the hillside", (-900, 2360), 110, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "the bank's east end and the horizon from the hillside", (640, 2200), 70, -8);
		if (Seg(69)) {}
	}

	// The hill's paired pictures (tools/board28_pairs.sh; MODE 90 here and on MAP28, map28hilltest.zs): the same ten spots, NOW's coordinates, in both maps: 0 to 4
	// the court's west wall, 5 to 9 the building behind the knoll. x, y, angle, pitch; keep it the same as map28hilltest.zs's
	static const double PAIRS[] = { -600, 2330, 231, 0,   -620, 1850, 180, 0,   -432, 2030, 205, 0,   -432, 1744, 180, 0,   -432, 1744, 225, 0,
	                                250, 2640, 150, 0,   -850, 2380, 62, 0,   -300, 2370, 90, 0,   160, 2330, 90, 0,   -800, 1900, 62, 0 };
	void Pair(Actor mo, int i, double dy, string what)
	{
		Vector2 p = (PAIRS[i * 4], PAIRS[i * 4 + 1] + dy);
		View(mo, String.Format("pair %s_%d %s", i < 5 ? "court" : "knoll", i % 5 + 1, what), p, PAIRS[i * 4 + 2], PAIRS[i * 4 + 3]);
		Info(String.Format("spot (%d,%d) floor %d light %d", p.x, p.y, FloorAt(p), level.PointInSector(p).lightlevel));
	}
	void Pairs07(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) mo.bInvisible = true;
		if (Seg(209)) {}
		for (int i = 0; i < 10; i++)
		{
			if (At()) Pair(mo, i, 0, "map07");
			if (Seg(69)) {}
		}
		if (At()) { Console.Printf("AJARTEST pairsDone=1 views=%d", viewN); finished = true; }
	}

	// The garden wall between the lane and the court, and the shed in the lane's (map_hinges7.garden_lane, garden_wall,
	// garden_north; MODE 91, tools/smoke_MAP07_91.cfg): first the shed's door, bell and room by shots and walks, then who
	// sees and hits whom over the wall, then the views (x, y, height over the floor, angle, pitch).
	double LeafAt()                    // how high the shed's door is open: its leaf's foot (a 3D floor), or its ceiling
	{
		let s = level.PointInSector((-1172, 1792));
		double z = s.ceilingplane.ZatPoint((-1172, 1792));
		for (int i = 0; i < s.Get3DFloorCount(); i++) z = min(z, s.Get3DFloor(i).bottom.ZatPoint((-1172, 1792)));
		return z;
	}
	int seen, hit, pairsTried;
	// how many of the lane's spots (beside the court) see, and hit by a level shot at the body's middle, a body at p, and it them
	void Across(Actor one, Actor two, Vector3 p)
	{
		two.SetOrigin(p, false);
		if (!two.TestMobjLocation()) return;
		for (int y = 1720; y <= 1980; y += 26) for (int x = -1146; x <= -1028; x += 59)
		{
			one.SetOrigin((x, y, 0), false);
			pairsTried++;
			if (one.CheckSight(two) || two.CheckSight(one)) seen++;
			for (int k = 0; k < 2; k++)
			{
				Actor a = k ? two : one, b = k ? one : two;
				FLineTraceData d;
				Vector3 v = b.pos + (0, 0, b.height / 2) - a.pos - (0, 0, 36);
				if (a.LineTrace(VectorAngle(v.x, v.y), 3000, -VectorAngle(v.xy.Length(), v.z), 0, 36, 0, 0, d) && d.HitActor == b) { hit++; break; }
			}
		}
	}
	// `most`: the pairs that see each other with the building's front in the wall's place (main, 2026-12-26), all through the hole
	void Tell(string where, int most) { Check("seenNoMoreOverTheWall", seen <= most, String.Format("%s: %d of %d", where, seen, most)); Console.Printf("AJARTEST info over the wall, %s: %d pairs, %d see, %d hit", where, pairsTried, seen, hit); seen = hit = pairsTried = 0; }
	static const double WALLVIEWS[] = {
		-1088, 1500, 0, 90, 0,   -1050, 1740, 0, 160, 0,   -1030, 1970, 0, 235, 0,   -1140, 1705, 0, 50, 0,   -1088, 1800, 0, 90, 0,
		-1088, 1985, 0, 270, 0,  -900, 1824, 0, 180, 0,    -1100, 1824, 0, 0, 0,     -1060, 1888, 0, 180, 0,  -1120, 1792, 0, 180, 0,
		-1140, 1840, 0, 90, -50, -1400, 1800, 0, 0, 0,     -1220, 1850, 0, 180, 0,   -1300, 1840, 0, 90, -60, -970, 1676, 0, 125, 15,
		-880, 1676, 0, 150, 10,  -1020, 1840, 330, 180, 50, -1300, 1740, 330, 45, 50, -700, 1850, 330, 180, 20, -900, 2150, 0, 235, 0,
		-970, 2300, 0, 262, 0,   -700, 2380, 0, 235, 0,    -640, 1990, 0, 212, 0,    -1010, 2100, 260, 225, 25, -200, 2380, 0, 218, 0,   -432, 1744, 0, 180, 0,
		-940, 1900, 0, 262, 20,  -1040, 1990, 0, 285, 0,   -1088, 1400, 0, 60, 0,    -1088, 1560, 0, 90, -30,  -860, 1790, 0, 215, 0,
		// where the hill's west horizon meets the wall's north end and the far bank: from the knoll, the hillside, the roof's edge
		-450, 2620, 0, 218, 0,   -480, 2030, 0, 135, 0,    -700, 1670, 0, 128, 0 };
	void Wall07(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			Check("shedShut", Near(LeafAt(), 0), String.Format("%.1f", LeafAt()));
			Pose(mo, -1110, 1792, 180);
			Keys(WALKKEY);
		}
		if (Seg(40)) {}
		if (At()) { Check("shutDoorStops", mo.pos.x > -1168 && Near(mo.pos.z, 0), Where(mo)); Pose(mo, -1080, 1888, 180); }
		if (Seg(5)) {}
		if (At()) mo.LineAttack(180, 2048, 0, 5, 'Hitscan', "BulletPuff");              // the bell, through the bars
		if (Seg(50)) {}
		if (At())
		{
			Check("bellOpensShed", Near(LeafAt(), 108), String.Format("%.1f", LeafAt()));
			let words = AjarHandler(EventHandler.Find("AjarHandler"));
			Check("bellSaysSo", words.said.IndexOf("The bell rings") >= 0, words.said);
			Pose(mo, -1110, 1792, 180);
			Keys(WALKKEY);
		}
		if (Seg(60)) {}
		if (At())
		{
			Check("intoTheShed", mo.pos.x < -1200 && Near(mo.pos.z, 0), Where(mo));
			Check("shedIsASecretFound", level.found_secrets == 1, String.Format("%d of %d", level.found_secrets, level.total_secrets));
			mo.LineAttack(180, 2048, 0, 5, 'Hitscan', "BulletPuff");
			Pose(mo, -1230, 1792, 0);
			Keys(WALKKEY);
		}
		if (Seg(50)) {}
		if (At()) { Check("outOfTheShed", mo.pos.x > -1160 && Near(mo.pos.z, 0), Where(mo)); Pose(mo, 700, 2300, 90); }
		if (At())
		{
			Actor one = Actor.Spawn("DoomImp", (-1088, 1720, 0)), two = Actor.Spawn("DoomImp", (-700, 1850, 0));
			one.tics = -1; two.tics = -1;
			for (int x = -960; x <= -490; x += 47) for (int y = 1720; y <= 1980; y += 52) Across(one, two, (x, y, 0));
			Tell("the court's floor", 404);
			for (int y = 1712; y <= 1968; y += 32) Across(one, two, (-432, y, FloorAt((-432, y))));
			Tell("the steps", 46);
			for (int x = -968; x <= -420; x += 32) for (int y = 1576; y <= 1672; y += 32) Across(one, two, (x, y, 160));
			Tell("the roof's north edge", 106);
			for (int x = -960; x <= -300; x += 60) for (int y = 2030; y <= 2380; y += 58) Across(one, two, (x, y, 0));
			Tell("the hillside", 217);
			for (int x = -950; x <= -490; x += 92) for (int y = 1730; y <= 2300; y += 95) for (int z = 120; z <= 420; z += 100) Across(one, two, (x, y, z));
			Tell("the air over the court and the hillside", 340);
			Check("glowEndsAtTheWall", SmallHoursGlow.Share((-980, 1824, 0)) == 0 && SmallHoursGlow.Share((-432, 1744, 160)) == 0
				&& SmallHoursGlow.Share((-1010, 1824, 0)) == 1 && SmallHoursGlow.Share((-600, 300, 0)) == 1);
			one.ClearCounters(); two.ClearCounters();
			one.Destroy(); two.Destroy();
			mo.bInvisible = true;
			mo.bNoGravity = true;
		}
		cur += (70 - cur % 70) % 70;
		for (int i = 0; i < WALLVIEWS.Size() / 5; i++)
		{
			if (At())
			{
				View(mo, String.Format("wall %d", i), (WALLVIEWS[i * 5], WALLVIEWS[i * 5 + 1]), WALLVIEWS[i * 5 + 3], WALLVIEWS[i * 5 + 4]);
			}
			if (Seg(69) && WALLVIEWS[i * 5 + 2]) { mo.SetZ(FloorAt(mo.pos.xy) + WALLVIEWS[i * 5 + 2]); mo.vel = (0, 0, 0); }
		}
		if (At()) { Console.Printf("AJARTEST wallDone=1 views=%d checks=%d failed=%d", viewN, checks, fails); finished = true; }
	}

	// The garden walls round the grounds (map_hinges7.grounds; MODE 92, tools/smoke_MAP07_92.cfg): who sees and hits whom
	// from place to place, on the ground and in the air (`most`: main's numbers of 2026-12-27, when the walls went up to the
	// sky); how near a flyer comes to each wall; then the views (x, y, height over the floor, angle, pitch).
	static const double PLACES[] = { -350, -800, 350, -350,   -96, -224, 96, -32,   -416, 32, 416, 416,   -1136, 96, -496, 416,
	                                 -56, -460, 248, -390,   -56, -180, 120, -60 };                              // before the gate, and behind it
	void Between(string what, int i, int j, int most)
	{
		Actor one = Actor.Spawn("DoomImp", (0, -700, 0)), two = Actor.Spawn("DoomImp", (0, -600, 0));
		one.tics = -1; two.tics = -1;
		static const double UP[] = { 0, 200, 400 };
		int n, saw, hits;
		for (int a = 0; a < 16; a++) for (int b = 0; b < 16; b++) for (int u = 0; u < 3; u++) for (int v = 0; v < 3; v++)
		{
			Vector3 p = (PLACES[i * 4] + (PLACES[i * 4 + 2] - PLACES[i * 4]) * (a % 4) / 3, PLACES[i * 4 + 1] + (PLACES[i * 4 + 3] - PLACES[i * 4 + 1]) * (a / 4) / 3, UP[u]);
			Vector3 q = (PLACES[j * 4] + (PLACES[j * 4 + 2] - PLACES[j * 4]) * (b % 4) / 3, PLACES[j * 4 + 1] + (PLACES[j * 4 + 3] - PLACES[j * 4 + 1]) * (b / 4) / 3, UP[v]);
			one.SetOrigin(p, false);
			two.SetOrigin(q, false);
			n++;
			if (one.CheckSight(two) || two.CheckSight(one)) saw++;
			FLineTraceData d;
			Vector3 w = q - p;
			if (one.LineTrace(VectorAngle(w.x, w.y), 4000, -VectorAngle(w.xy.Length(), w.z), 0, 28, 0, 0, d) && d.HitActor == two) hits++;
		}
		Check("seenNoMoreOverTheWalls", saw <= most, String.Format("%s: %d of %d", what, saw, most));
		Info(String.Format("grounds, %s: %d pairs, %d see, %d hit", what, n, saw, hits));
		one.ClearCounters(); two.ClearCounters();
		one.Destroy(); two.Destroy();
	}
	// from here, that way (dx, dy), to the wall there (its x or y)
	static const double FLIGHTS[] = { -200, -500, -1, 0, -384,   0, -700, 0, -1, -832,   200, -600, 1, 0, 384,   -200, -420, 0, 1, -320,   330, -440, 0, 1, -320,
	                                  90, -120, 1, 0, 128,   40, -120, 0, 1, 448,   -300, 60, 0, -1, 0,   300, 60, 0, -1, 0,   300, 250, 1, 0, 448,
	                                  -300, 150, -1, 0, -448,   -300, 420, -1, 0, -448,   -1000, 300, -1, 0, -1168,   -700, 200, 0, -1, 64,   -560, 150, 1, 0, -464,   -560, 400, 1, 0, -464,
	                                  96, -600, 0, 1, -320,   96, -120, 0, -1, -256 };                          // (and the gate's lintel)
	// over the piers' porches, whose air is open to 224 now: no farther than the wall they stand in
	static const double PIERS[] = { 0, -600, 0, 1, -320,   192, -600, 0, 1, -320,   0, -100, 0, -1, -256,   20, -128, -1, 0, -128,
	                                -200, 256, -1, 0, -448,   -700, 256, 1, 0, -464,   -1008, 300, 0, -1, 64 };
	void Fly()
	{
		string far;
		int wrong;
		for (int i = 0; i < FLIGHTS.Size() / 5; i++) for (int z = 160; z <= 440; z += 140)
		{
			Actor c = Actor.Spawn("Cacodemon", (FLIGHTS[i * 5], FLIGHTS[i * 5 + 1], z));
			c.tics = -1;
			for (int k = 0; k < 900 && c.TryMove(c.pos.xy + (FLIGHTS[i * 5 + 2], FLIGHTS[i * 5 + 3]), true); k++) {}
			double gap = abs((FLIGHTS[i * 5 + 2] ? c.pos.x : c.pos.y) - FLIGHTS[i * 5 + 4]);
			if (abs(gap - c.radius) > 1.01) { wrong++; far.AppendFormat(" %d at %d: %.0f", i, z, gap); }
			c.ClearCounters();
			c.Destroy();
		}
		string past;
		int over;
		for (int i = 0; i < PIERS.Size() / 5; i++) for (int z = 130; z <= 450; z += 32)
		{
			Actor c = Actor.Spawn("LostSoul", (PIERS[i * 5], PIERS[i * 5 + 1], z));
			c.tics = -1;
			for (int k = 0; k < 900 && c.TryMove(c.pos.xy + (PIERS[i * 5 + 2], PIERS[i * 5 + 3]), true); k++) {}
			double left = (PIERS[i * 5 + 4] - (PIERS[i * 5 + 2] ? c.pos.x : c.pos.y)) * (PIERS[i * 5 + 2] + PIERS[i * 5 + 3]);
			if (left < c.radius - 0.01) { over++; past.AppendFormat(" %d at %d: %.0f", i, z, left); }
			c.ClearCounters();
			c.Destroy();
		}
		Check("flyersStopAtThePiers", over <= 0, String.Format("%d flights, past their pier:%s", PIERS.Size() / 5 * 11, past));
		Check("flyersStopAtTheWalls", wrong <= 0, String.Format("%d flights, not at their wall:%s", FLIGHTS.Size() / 5 * 3, far));
	}
	static const double GROUNDVIEWS[] = {
		// the forecourt: Vadim's stand, and level along its walls
		-330, 180, 0, -8, -26,   -330, 180, 0, -8, 0,    400, 60, 0, 100, 0,     0, 420, 0, 270, -15,    -400, 60, 0, 60, -10,   300, 300, 0, 180, -20,
		// the passage, the road, the yard
		60, -40, 0, 250, -20,    100, -200, 0, 90, -5,   -60, -230, 0, 60, -30,  96, -150, 0, 225, -15,
		0, -780, 0, 90, -10,     -340, -400, 0, 270, -5, 0, -500, 0, 225, -25,   -100, -500, 0, 40, -15,  340, -780, 0, 110, -12,   260, -400, 0, 80, -5,
		-520, 160, 0, 160, -10,  -1130, 100, 0, 45, -5,  -800, 400, 0, 250, -25, -800, 200, 0, 0, -15,    -1100, 400, 0, 330, -10,  -700, 330, 0, 185, -20,
		-1090, 700, 0, 270, -10, -520, 90, 0, 100, -20,  0, -100, 0, 0, -30,      -250, 300, 0, 295, -25,
		250, 200, 0, 235, -25,   -60, -30, 0, 200, -30,  -230, 60, 0, 330, -30,
		// the piers and the gate's lintel: from the road, from the forecourt; along them, the arch's, the boiler house's, RED's
		60, -600, 0, 90, -18,    40, 20, 0, 268, -18,    -330, -520, 0, 28, -14,  60, -815, 0, 90, -12,    340, -480, 0, 150, -20,
		-120, 250, 0, 180, -14,  -720, 256, 0, 0, -14,   -1008, 330, 0, 270, -14, 80, -128, 0, 180, -25,    -400, 440, 0, 300, -10,
		-420, 40, 0, 325, -25,   400, 440, 0, 238, -10,  -200, -420, 0, 25, -25,  -980, 200, 0, 245, -30 };
	void Grounds07(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			mo.bNoGravity = true;
			mo.SetOrigin((700, 2300, 0), false);
			Between("road and passage", 0, 1, 41);
			Between("road and forecourt", 0, 2, 14);
			Between("road and yard", 0, 3, 0);
			Between("passage and forecourt", 1, 2, 1208);
			Between("passage and yard", 1, 3, 24);
			Between("forecourt and yard", 2, 3, 60);
			Between("before the gate and behind it", 4, 5, 40);
			Between("before the gate and the forecourt", 4, 2, 25);
			Fly();
		}
		cur = 210;
		for (int i = 0; i < GROUNDVIEWS.Size() / 5; i++)
		{
			if (At()) View(mo, String.Format("grounds %d", i), (GROUNDVIEWS[i * 5], GROUNDVIEWS[i * 5 + 1]), GROUNDVIEWS[i * 5 + 3], GROUNDVIEWS[i * 5 + 4]);
			if (Seg(69) && GROUNDVIEWS[i * 5 + 2]) { mo.SetZ(FloorAt(mo.pos.xy) + GROUNDVIEWS[i * 5 + 2]); mo.vel = (0, 0, 0); }
		}
		if (At()) { Console.Printf("AJARTEST groundsDone=1 views=%d checks=%d failed=%d", viewN, checks, fails); finished = true; }
	}
}
