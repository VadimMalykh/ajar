// MAP29, the third version, stage 1 (tools/map_secondfix_town.py, map29town.zs): the checks. MAP=MAP29 MODE=n.
//   40  a walk at night by real movement: from the bench down the street to the viaduct (its gates shut, USE or not),
//       into the picture house (the foyer, the auditorium, up the stair to the box, a look through a port, down, out by
//       the back exit, which opens from either side), up the back lane through the dock's gate and back to the
//       arcade, through it to the street, into the market by one gateway, round both aisles to the cold store's door
//       (shut, USE or not), out by the other: a check at each place
//   41  the same ways with a door carried: BLANK I taken from the shop's rack by a real USE, through the dock's gate,
//       down the lane, in by the back exit, up to the box and down, out by the front, into the market and out, through
//       the arcade, back to the shop; put back on the rack by script (the game has no way to put a door down)
//   42  pictures at night (cfg tools/smoke_MAP29_42.cfg), the lights' checks
//   43  the same by day (the morning by script, as mode 30), the lights' checks
// Stage 2:
//   44  BLANK V and the two stray places: BLANK IV hung in the site frame (by script) opens onto one place, BLANK V
//       after it onto the other; through into the cold store by real movement: the fourth secret, the soul sphere on
//       its block of ice; its steel door by a real USE from inside, open for good; out into the hall and back in
//   45  the draw the other way round (the pool's order forced): BLANK IV onto the cold store, BLANK V onto the call office
//   46  the ports one way: from the box a monster in the auditorium is seen (a trace from the eye reaches it) and hit
//       by a hitscan; from the auditorium neither the monster nor a look-out on the seats has him in sight; a port's
//       odd face shows the glare (its portal to the glare's chamber)
//   48  the day's companies and supplies: by night the town's ambushers wait (he stands in the hall, the lane's middle,
//       the street south of the canopy and nothing comes), the first-aid post shut with its two medikits, the fire
//       point's glass whole with its berserk pack; the turn: the audience in its seats at once (he is far off), not
//       woken (no target, facing the screen); the rest each when he is there: the mancubi and imps in the hall, the
//       knights only once he is 300 in, the lane's pinch in its middle, the cacodemons south of the canopy; by day the
//       shutter up and the glass broken
//   47  the screen: the camera on NOW's square, its texture on the screen's line, the projector's whirr; the first
//       wave's figures standing before door 4 in the camera's view before the turn; at the turn each figure gone as
//       its monster comes, the turn's count of monsters as before

class Map29TownTest : EventHandler
{
	const RUNKEY = 0x3200;
	int tic, checks, fails, st, cur, since;
	bool finished;
	AjarHandler h;
	AjarDoor b1;
	Vector3 b1At;
	double b1Angle;

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return k >= 40 && k <= 49 && level.mapname ~== "MAP29"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string name)
	{
		if (!finished) Console.Printf("AJARTEST %s=1 checks=%d failed=%d", name, checks, fails);
		finished = true;
	}
	Map29 M() { return Map29.Get(); }
	bool S() { return cur++ == st; }
	void Next() { st++; since = tic; }
	int Age() { return tic - since; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	double CeilAt(Vector2 p) { return level.PointInSector(p).ceilingplane.ZatPoint(p); }
	int LightAt(Vector2 p) { return level.PointInSector(p).lightlevel; }
	string Where(Actor mo) { return String.Format("at (%.0f, %.0f, %.0f) angle %.0f; hand %s", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle, h.carried ? h.carried.Label() : "empty"); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	bool Go(Actor mo, Vector2 p, int limit = 500)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < 10 || Age() > limit) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = d.Length() < 48 ? RUNKEY / 4 : RUNKEY;
		pp.HandleMovement();
		return false;
	}
	void WM(Actor mo, double x, double y, int limit = 500)
	{
		if (S() && Go(mo, (x, y), limit))
		{
			if ((mo.pos.xy - (x, y)).Length() > 24) Check(String.Format("reached_%.0f_%.0f", x, y), false, Where(mo));
			Next();
		}
	}
	void Pause(int n) { if (S() && Age() >= n) Next(); }
	void PressUse(Actor mo, double ang)
	{
		mo.angle = ang;
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void UseNow(Actor mo, double ang) { if (S()) { mo.vel.xy = (0, 0); PressUse(mo, ang); Next(); } }
	// pushes on along `ang` for n tics (a wall, a gate, a port: it should hold him)
	void Push(Actor mo, double ang, int n)
	{
		if (!S()) return;
		mo.angle = ang;
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = RUNKEY;
		pp.HandleMovement();
		if (Age() >= n) { mo.vel.xy = (0, 0); Next(); }
	}
	bool Inside(Actor mo, double x1, double y1, double x2, double y2) { return mo.pos.x >= x1 && mo.pos.x <= x2 && mo.pos.y >= y1 && mo.pos.y <= y2; }
	// a check that he stands in the box, on a floor at z
	void At(Actor mo, string name, double x1, double y1, double x2, double y2, double z, bool carrying = false)
	{
		if (!S()) return;
		if (mo.pos.z > mo.floorz + 0.5 && Age() < 20) return;            // (down a step: on the floor first)
		Check(name, Inside(mo, x1, y1, x2, y2) && abs(mo.pos.z - z) < 2 && (!carrying || (b1 && h.carried == b1)), Where(mo));
		Next();
	}
	bool Gap(Vector2 p, double want) { return abs(CeilAt(p) - FloorAt(p) - want) < 1; }
	void Stand(Actor mo)
	{
		// (from the forecourt before the bench, where he starts: round its east end, south: map29test.zs ToShop)
		if (S() && (mo.pos.y < -450 || Go(mo, (2288, -116)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2372, -116)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2372, -250)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2300, -400)))) Next();
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.bDontThrust = true;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == AjarBlank.BLANK1) b1 = d;
			if (b1) { b1At = b1.pos; b1Angle = b1.angle; }
		}
		if (mode == 42 || mode == 43) { Pictures(mo, mode == 43); return; }
		if (finished) return;
		cur = 0;
		if (mode == 40) Walk40(mo);
		else if (mode == 41) Carry41(mo);
		else if (mode == 44 || mode == 45) Places44(mo, mode == 45);
		else if (mode == 46) Ports46(mo);
		else if (mode == 47) Screen47(mo);
		else if (mode == 48) Day48(mo);
	}

	// =================================================================================================================
	// 40: the walk at night
	// =================================================================================================================
	void Walk40(Actor mo)
	{
		if (S())
		{
			Check("townAtNight", M() && !M().morning && M().waitFrom < 0, "");
			int n = Monsters(2048, -4096, 2400, -2944) + Monsters(1104, -3584, 2048, -3104) + Monsters(2400, -3760, 3232, -3088)
				+ Monsters(1560, -1600, 2048, -1472) + Monsters(1432, -2976, 1560, -800) + Monsters(976, -3104, 1560, -2976)
				+ Monsters(976, -3600, 1104, -3104);
			Check("townAtPeace", n == 0, String.Format("%d monsters (or ambushers but the turn's) in the new places", n));     // (the day's companies wait there since stage 2: mode 48)
			Next();
		}
		Stand(mo);
		// the street's south half, to the viaduct; its gates hold, with USE or without
		WM(mo, 2224, -700); WM(mo, 2224, -2900, 700);
		At(mo, "streetNorthHalf", 2128, -2944, 2320, -2850, 0);
		WM(mo, 2224, -3300);
		At(mo, "streetSouthHalf", 2128, -3840, 2320, -2944, 0);
		WM(mo, 2224, -3780);
		At(mo, "atTheViaduct", 2128, -3840, 2320, -3740, 0);
		Push(mo, 270, 35);
		if (S()) { Check("viaductGatesHold", mo.pos.y > -3840 + 15, Where(mo)); Next(); }
		UseNow(mo, 270);
		Pause(20);
		Push(mo, 270, 35);
		if (S()) { Check("viaductGatesShutOnUse", mo.pos.y > -3840 + 15 && Gap((2224, -3900), 512), Where(mo)); Next(); }
		// the picture house: in under the canopy to the foyer
		WM(mo, 2224, -3344); WM(mo, 2100, -3344);
		At(mo, "underTheCanopy", 2048, -3472, 2128, -3216, 8);
		WM(mo, 1990, -3344); WM(mo, 1920, -3344);
		At(mo, "foyer", 1808, -3568, 2032, -3120, 48);
		// by the north passage into the auditorium, down its middle aisle to the screen
		WM(mo, 1860, -3200); WM(mo, 1730, -3184); WM(mo, 1610, -3184);
		At(mo, "auditoriumBack", 1584, -3568, 1648, -3120, 48);
		WM(mo, 1610, -3344); WM(mo, 1180, -3344);
		At(mo, "auditoriumFront", 1136, -3568, 1280, -3120, 0);
		// back, up the stair to the box
		WM(mo, 1610, -3344); WM(mo, 1610, -3184); WM(mo, 1730, -3184); WM(mo, 1848, -3200);
		WM(mo, 1848, -3260); WM(mo, 1848, -3330); WM(mo, 1848, -3408);
		At(mo, "stairLanding", 1808, -3440, 1888, -3376, 144);
		WM(mo, 1780, -3408); WM(mo, 1740, -3290);
		At(mo, "projectionBox", 1664, -3440, 1792, -3248, 144);
		// a port: seen and shot through, not walked
		WM(mo, 1684, -3280);
		if (S())
		{
			FLineTraceData d;
			mo.LineTrace(180, 2048, 0, TRF_THRUACTORS, mo.player.viewheight, data: d);
			Check("seenThroughAPort", d.HitLocation.x < 1400, String.Format("the eye's line ends at (%.0f, %.0f, %.0f); %s", d.HitLocation.x, d.HitLocation.y, d.HitLocation.z, Where(mo)));
			Next();
		}
		Push(mo, 180, 35);
		if (S()) { Check("portNotWalked", mo.pos.x > 1664 + 15, Where(mo)); Next(); }
		// down again, by the south passage to the auditorium's south aisle, out by the back exit
		WM(mo, 1740, -3290); WM(mo, 1780, -3408); WM(mo, 1848, -3408); WM(mo, 1848, -3300); WM(mo, 1848, -3250);
		WM(mo, 1940, -3250); WM(mo, 1940, -3504); WM(mo, 1730, -3504); WM(mo, 1610, -3504); WM(mo, 1610, -3536);
		WM(mo, 1170, -3536); WM(mo, 1160, -3520);
		At(mo, "auditoriumSouthAisle", 1136, -3568, 1280, -3488, 0);
		Push(mo, 180, 20);
		if (S()) { Check("backExitShut", mo.pos.x > 1136 && Gap((1118, -3520), 0), Where(mo)); Next(); }
		UseNow(mo, 180);
		Pause(70);
		if (S()) { Check("backExitOpensByUse", Gap((1118, -3520), 108), String.Format("its gap %.0f", CeilAt((1118, -3520)) - FloorAt((1118, -3520)))); Next(); }
		WM(mo, 1040, -3520);
		At(mo, "backLaneByTheExit", 976, -3600, 1104, -3104, 0);
		Pause(200);
		if (S()) { Check("backExitShutsAgain", Gap((1118, -3520), 0), ""); Next(); }
		WM(mo, 1070, -3520);
		UseNow(mo, 0);
		Pause(70);
		if (S()) { Check("backExitOpensFromTheLane", Gap((1118, -3520), 108), ""); Next(); }
		// up the back lane to the dock's gate and through it, back to the arcade
		WM(mo, 1040, -3040); WM(mo, 1496, -3040);
		At(mo, "backLaneBehindThePictureHouse", 976, -3104, 1560, -2976, 0);
		WM(mo, 1496, -2000, 700);
		At(mo, "backLaneBehindTheSite", 1432, -2304, 1560, -1792, 0);
		WM(mo, 1496, -1000); WM(mo, 1496, -830); WM(mo, 1496, -700);
		At(mo, "dockByTheGate", 1088, -784, 1984, -464, 0);
		WM(mo, 1496, -830); WM(mo, 1496, -1536);
		At(mo, "laneAtTheArcade", 1432, -1600, 1560, -1472, 0);
		// through the arcade to the street
		WM(mo, 1600, -1536);
		At(mo, "arcadeWestEnd", 1560, -1600, 1700, -1472, 8);
		WM(mo, 2000, -1536); WM(mo, 2100, -1536);
		At(mo, "arcadeToTheStreet", 2048, -1600, 2128, -1472, 8);
		// the market: in by the north gateway, round both aisles, to the cold store's door, out by the south gateway
		// (the fourth version, stage 2: its gates shut at night; opened here by the hours to 8.00, Map29.Hours)
		if (S()) { Map29.Get().Hours(Map29.AT_EIGHT); Next(); }
		WM(mo, 2224, -1536); WM(mo, 2224, -3296, 700); WM(mo, 2380, -3296); WM(mo, 2450, -3296);
		At(mo, "marketByTheNorthGateway", 2416, -3360, 2520, -3232, 8);
		WM(mo, 2560, -3312); WM(mo, 3168, -3312);
		At(mo, "marketNorthAisle", 3120, -3360, 3216, -3264, 8);
		WM(mo, 3168, -3536); WM(mo, 3120, -3536);
		At(mo, "atTheColdStore", 3088, -3584, 3152, -3488, 8);
		Push(mo, 270, 20);
		UseNow(mo, 270);
		Pause(30);
		Push(mo, 270, 20);
		if (S()) { Check("coldStoreShutOnUse", mo.pos.y > -3584 + 15 && Gap((3120, -3592), 0), Where(mo)); Next(); }
		WM(mo, 3120, -3536); WM(mo, 2560, -3536);
		At(mo, "marketSouthAisle", 2416, -3584, 2624, -3488, 8);
		WM(mo, 2450, -3552); WM(mo, 2370, -3552); WM(mo, 2224, -3552);
		At(mo, "outByTheSouthGateway", 2128, -3616, 2400, -3488, 0);
		if (S()) { Done("map29Town40"); Next(); }
	}

	int Monsters(double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if ((a.bIsMonster || (a is "AjarAmbush" && a.args[0] != 69)) && a.health > 0 && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}

	// =================================================================================================================
	// 41: a door carried
	// =================================================================================================================
	void Carry41(Actor mo)
	{
		if (S()) { Check("blankIInTheRack", b1 && !h.carried, b1 ? String.Format("BLANK I at (%.0f, %.0f)", b1.pos.x, b1.pos.y) : "none"); Next(); }
		Stand(mo);
		WM(mo, 2200, -600); WM(mo, 2040, -624); WM(mo, 1760, -544); WM(mo, 1580, -544); WM(mo, 1150, -576); WM(mo, 1000, -576);
		// taken by a real USE from 50 before it, facing it (map29test.zs TakeAt)
		WM(mo, 1040 - 50, -1024);
		UseNow(mo, 0);
		Pause(2);
		if (S()) { Check("tookBlankI", b1 && h.carried == b1, Where(mo)); Next(); }
		// out to the dock, through its gate, down the lane, in by the back exit
		WM(mo, 1000, -576); WM(mo, 1150, -576); WM(mo, 1496, -600); WM(mo, 1496, -830);
		At(mo, "carriedThroughTheDockGate", 1432, -900, 1560, -800, 0, true);
		WM(mo, 1496, -3040, 700); WM(mo, 1040, -3040); WM(mo, 1070, -3520);
		UseNow(mo, 0);
		Pause(60);
		WM(mo, 1170, -3520);
		At(mo, "carriedInByTheBackExit", 1136, -3568, 1280, -3488, 0, true);
		// up to the box and down
		WM(mo, 1170, -3536); WM(mo, 1610, -3536); WM(mo, 1610, -3504); WM(mo, 1730, -3504); WM(mo, 1940, -3504);
		WM(mo, 1940, -3250); WM(mo, 1848, -3250); WM(mo, 1848, -3330); WM(mo, 1848, -3408); WM(mo, 1780, -3408);
		WM(mo, 1740, -3290);
		At(mo, "carriedUpToTheBox", 1664, -3440, 1792, -3248, 144, true);
		WM(mo, 1780, -3408); WM(mo, 1848, -3408); WM(mo, 1848, -3250); WM(mo, 1940, -3250); WM(mo, 1990, -3344); WM(mo, 2100, -3344);
		At(mo, "carriedOutByTheFront", 2048, -3472, 2128, -3216, 8, true);
		// into the market and out (stage 2: its gates opened by the hours to 8.00, Map29.Hours)
		if (S()) { Map29.Get().Hours(Map29.AT_EIGHT); Next(); }
		WM(mo, 2224, -3296); WM(mo, 2380, -3296); WM(mo, 2560, -3312);
		At(mo, "carriedIntoTheMarket", 2416, -3744, 3216, -3104, 8, true);
		WM(mo, 2560, -3536); WM(mo, 2450, -3552); WM(mo, 2224, -3552);
		At(mo, "carriedOutOfTheMarket", 2128, -3616, 2400, -3488, 0, true);
		// through the arcade to the lane, the dock, the shop
		WM(mo, 2224, -1536, 700); WM(mo, 2100, -1536); WM(mo, 1600, -1536); WM(mo, 1496, -1536);
		At(mo, "carriedThroughTheArcade", 1432, -1600, 1560, -1472, 0, true);
		WM(mo, 1496, -830); WM(mo, 1496, -600); WM(mo, 1150, -576); WM(mo, 1000, -576);
		At(mo, "carriedBackToTheShop", 560, -1168, 1072, -400, 0, true);
		if (S())
		{
			LeanAt(b1, b1At.x, b1At.y, b1Angle);
			Check("putBackOnTheRack", b1 && !h.carried && !b1.bInvisible && (b1.pos.xy - b1At.xy).Length() < 1, b1 ? String.Format("BLANK I at (%.0f, %.0f)", b1.pos.x, b1.pos.y) : "none");
			Next();
		}
		if (S()) { Done("map29Town41"); Next(); }
	}
	void LeanAt(AjarDoor d, double x, double y, double ang)
	{
		if (!d) return;
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
	}

	// =================================================================================================================
	// 44, 45: BLANK V and the two stray places (stage 2)
	// =================================================================================================================
	const SITE_FRAME = 160;                // map_secondfix.SITE_FRAME
	const CALL = 270;                      // the call office's stray place
	const COLD = 271;                      // the cold store's (map_secondfix_town.cold_store)
	AjarDoor b4, b5;
	int first, goneAt;
	Line L(int id) { return h.FindLine(id); }
	bool Linked(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== "AJDR7"; }
	string LineS(int id) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return String.Format("%d: portal to %d, mid %s", id, d ? d.GetID(0) : 0, l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "none"); }
	string PoolS() { Array<int> ids; h.StrayPool(ids); string s = "pool:"; for (int i = 0; i < ids.Size(); i++) s.AppendFormat(" %d", ids[i]); return s; }
	string Secrets() { return String.Format("secrets %d of %d", level.found_secrets, level.total_secrets); }
	int Count(string cls, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if (!(a is "Inventory" && Inventory(a).owner) && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}
	double ColdDoor() { return CeilAt((3120, -3592)) - FloorAt((3120, -3592)); }
	void HangAtSite(Actor mo, AjarDoor d)
	{
		h.carried = d;
		d.carried = true;
		d.Hide();
		Pose(mo, 1936, -2048, 180);
		h.UseFrame(h.FindFrame(SITE_FRAME), mo);
	}
	bool Ahead(Actor mo, double ang, int n)
	{
		if (Age() == 0) mo.angle = ang;
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = RUNKEY / 4;
		pp.HandleMovement();
		if (Age() < n) return false;
		mo.vel.xy = (0, 0);
		return true;
	}
	void Places44(Actor mo, bool forced)
	{
		if (S())
		{
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) { if (d.args[1] == AjarBlank.BLANK4) b4 = d; if (d.args[1] == AjarBlank.BLANK5) b5 = d; }
			Check("blankVOnTheTrestle", b5 && AjarBlank.Uncut(b5) && b5.Label() == "BLANK V" && AjarBlank.Num(b5) == 5 && b5.BackTex() == "AJBLK5"
				&& TexMan.CheckForTexture("AJBLK5", TexMan.Type_Any).IsValid() && b5.sprite == Actor.GetSpriteIndex('AJBS') && h.blanks == 4     // (I, II, IV, V: III went in the fourth version)
				&& (b5.pos.xy - (1964, -2086)).Length() < 1 && b4 && (b4.pos.xy - (1984, -2144)).Length() < 1,
				b5 ? String.Format("%s at (%.0f, %.0f), %d blanks", b5.Label(), b5.pos.x, b5.pos.y, h.blanks) : "none");
			Check("fourSecrets", level.total_secrets == 4 && level.found_secrets == 0, Secrets());
			Check("poolTwoPlaces", AjarSite.PlacesOnly() && PoolS() == "pool: 270 271", PoolS());
			Check("coldStoreShut", Walled(COLD) && ColdDoor() < 1, LineS(COLD) .. String.Format("; door %.0f", ColdDoor()));
			Check("coldStorePrize", Count("Soulsphere", 2976, -3728, 3200, -3600) == 1, "");
			if (forced) { h.strayLeft.Clear(); h.strayLeft.Push(COLD); h.strayLeft.Push(CALL); Info("the pool's order forced: 271, 270"); }
			Next();
		}
		// BLANK IV hung in the site frame: a Stray door onto one place
		if (S())
		{
			HangAtSite(mo, b4);
			first = b4 ? b4.args[0] : 0;
			int want = forced ? COLD : CALL;
			Check(forced ? "blankIVOntoTheColdStore" : "blankIVOntoTheCallOffice", b4 && b4.IsStray() && first == want && Linked(SITE_FRAME, want) && Linked(want, SITE_FRAME),
				LineS(SITE_FRAME) .. "; " .. LineS(want));
			Next();
		}
		// let it go: gone at 175 tics, the frame open ground again
		if (S() && (!b4 || Age() > 300))
		{
			Check("blankIVGone", !b4 && Age() >= 170, String.Format("after %d tics", Age()));
			Next();
		}
		// BLANK V after it: the other place
		if (S())
		{
			HangAtSite(mo, b5);
			int want = forced ? CALL : COLD;
			Check(forced ? "blankVOntoTheCallOfficeTheOther" : "blankVOntoTheColdStoreTheOther", b5 && b5.IsStray() && b5.args[0] == want && want != first && Linked(SITE_FRAME, want),
				LineS(SITE_FRAME) .. "; " .. LineS(want));
			if (forced) { Done("map29Town45"); return; }
			Next();
		}
		// through it into the cold store: the secret
		if (S() && Ahead(mo, 180, 30))
		{
			Check("throughIntoTheColdStore", Inside(mo, 2976, -3728, 3200, -3600) && level.found_secrets == 1, Where(mo) .. "; " .. Secrets());
			Next();
		}
		WM(mo, 3100, -3664); WM(mo, 3058, -3664);
		if (S()) { Check("soulSphereTaken", mo.health > 100 && Count("Soulsphere", 2976, -3728, 3200, -3600) == 0, String.Format("health %d; %s", mo.health, Where(mo))); Next(); }
		// its door by a real USE from inside: open, and it stays open
		WM(mo, 3110, -3664); WM(mo, 3120, -3628);
		if (S()) { Check("coldDoorShutBeforeUse", ColdDoor() < 1, String.Format("gap %.0f", ColdDoor())); Next(); }
		UseNow(mo, 90);
		Pause(60);
		if (S()) { Check("coldDoorOpensFromInside", ColdDoor() >= 100, String.Format("gap %.0f", ColdDoor())); Next(); }
		WM(mo, 3120, -3540);
		if (S()) { Check("outIntoTheHall", Inside(mo, 2416, -3584, 3216, -3104) && abs(mo.pos.z - 8) < 2, Where(mo)); Next(); }
		Pause(250);
		if (S()) { Check("coldDoorStaysOpen", ColdDoor() >= 100 && !b5 && Walled(COLD), String.Format("gap %.0f; ", ColdDoor()) .. LineS(COLD)); Next(); }
		WM(mo, 3120, -3640);
		if (S()) { Check("backInFromTheHall", Inside(mo, 2976, -3728, 3200, -3600), Where(mo)); Next(); }
		if (S()) { Done("map29Town44"); Next(); }
	}

	// =================================================================================================================
	// 46: the ports one way (stage 2)
	// =================================================================================================================
	const PORT = 2972;                     // map_secondfix_town.PORT_IDS[0], the south port; GLARE_ID 2975
	Actor target, seat;
	void Ports46(Actor mo)
	{
		if (S())
		{
			target = Actor.Spawn("ZombieMan", (1180, -3280, 0));
			seat = Actor.Spawn("ZombieMan", (1456, -3250, 32));
			if (target) target.angle = 0;               // (not dormant: a dormant thing takes no harm; he is no target)
			if (seat) seat.angle = 0;
			Pose(mo, 1682, -3280, 180);
			Next();
		}
		if (S() && Age() >= 5)
		{
			Vector3 eye = mo.pos + (0, 0, mo.player.viewheight);
			Vector3 d = target.pos + (0, 0, target.height / 2) - eye;
			double ang = VectorAngle(d.x, d.y), pit = -atan2(d.z, d.xy.Length());
			FLineTraceData t;
			mo.angle = ang; mo.pitch = pit;
			mo.LineTrace(ang, 2048, pit, 0, mo.player.viewheight, data: t);
			Check("portSeenFromTheBox", t.HitType == TRACE_HitActor && t.HitActor == target, String.Format("the trace hit %d at (%.0f, %.0f, %.0f)", t.HitType, t.HitLocation.x, t.HitLocation.y, t.HitLocation.z));
			int was = target.health;
			double off = mo.player.viewheight - (mo.height / 2 + PlayerPawn(mo).AttackZOffset);    // (the shot from the eye, as the trace)
			mo.LineAttack(ang, 2048, pit, 5, 'Hitscan', "BulletPuff", offsetz: off);
			Check("portShotThroughFromTheBox", target.health < was, String.Format("health %d, was %d", target.health, was));
			Check("monsterDoesNotSeeTheBox", !target.CheckSight(mo), "");
			Check("seatsDoNotSeeTheBox", seat && !seat.CheckSight(mo), "");
			Line l = L(PORT);
			Line g = l ? l.getPortalDestination() : null;
			Check("portShowsTheGlare", g && g.GetID(0) == 2975 && (l.flags & Line.ML_BLOCKSIGHT), l ? String.Format("portal to %d, flags %x", g ? g.GetID(0) : 0, l.flags) : "no port");
			// (with no port between, sight is as ever: the two in the auditorium see each other)
			Check("auditoriumSeesItself", target.CheckSight(seat) && seat.CheckSight(target), "");
			Next();
		}
		if (S()) { Done("map29Town46"); Pose(mo, 1420, -3344, 0); mo.A_SetPitch(-12); Next(); }     // (the cfg's picture: the ports from the seats)
	}

	// =================================================================================================================
	// 47: the screen (stage 2)
	// =================================================================================================================
	int waveN, monstersBefore;
	int Alive()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) n++;
		return n;
	}
	// door 4's first wave: the turn's, at once, of no place of its own, standing NOW (the roofs' and the yard's five, on
	// the same cause since stage 3, stand THEN and wait for him to come near)
	bool FirstWave47(AjarAmbush a) { return a.args[0] == 69 && a.args[2] == 0 && a.args[4] == 0 && a.pos.y > Map29.NOW_Y; }
	void Screen47(Actor mo)
	{
		let t = Map29Town.Get();
		let m = M();
		if (S())
		{
			Check("cameraOnNowsSquare", t && t.cam && (t.cam.pos.xy - (2240, 8296)).Length() < 1 && t.cam.angle == 90, t && t.cam ? String.Format("at (%.0f, %.0f, %.0f)", t.cam.pos.x, t.cam.pos.y, t.cam.pos.z) : "none");
			Line scr = null;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if (l.v1.p.x == 1136 && l.v2.p.x == 1136 && min(l.v1.p.y, l.v2.p.y) == -3472 && max(l.v1.p.y, l.v2.p.y) == -3216) scr = l;
			}
			string tex = scr ? TexMan.GetName(scr.sidedef[0].GetTexture(Side.top)) : "none";
			Check("filmOnTheScreen", tex ~== "AJ29FM", tex);
			Check("projectorWhirrs", t && t.whirr && (t.whirr.pos.xy - (1700, -3344)).Length() < 1 && t.whirring, "");     // (the tests run without sound)
			int n = 0;
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next())) if (FirstWave47(a)) n++;
			waveN = n;
			int seen = 0, then = 0;
			for (int i = 0; i < t.figures.Size(); i++)
			{
				let f = t.figures[i];
				if (!f) continue;
				if (f.pos.y < Map29.NOW_Y) then++;
				Vector2 d = f.pos.xy - t.cam.pos.xy;
				if (abs(Actor.DeltaAngle(VectorAngle(d.x, d.y), 90)) < 22 && d.Length() < 640 && t.cam.CheckSight(f, SF_IGNOREVISIBILITY)) seen++;
			}
			Check("firstWaveStandsInView", n > 0 && t.figures.Size() == n && seen == n && m.turnAt < 0, String.Format("%d ambushers of the first wave, %d figures, %d in the camera's view", n, t.figures.Size(), seen));
			Check("noFigureStandsThen", then == 0, String.Format("%d figures THEN", then));
			monstersBefore = level.total_monsters;
			bool inert = t.figures.Size() > 0;
			for (int i = 0; i < t.figures.Size(); i++)
			{
				let f = t.figures[i];
				if (f && (f.bIsMonster || f.bCountKill || f.bSolid || f.bShootable)) inert = false;
			}
			Check("figuresAreNotMonsters", inert, "");
			m.MorningNow(PlayerPawn(mo));
			Next();
		}
		if (S() && m.turnAt >= 0 && level.maptime > m.turnAt + Map29.COMPANY + 70)
		{
			int left = 0;
			for (int i = 0; i < t.figures.Size(); i++) if (t.figures[i]) left++;
			int waiting = 0;
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next())) if (FirstWave47(a)) waiting++;
			// (under the tests each monster an ambusher makes is logged and taken away: ajar.zs AmbushTick)
			Check("figuresGoneAtTheTurn", left == 0 && waiting == 0 && level.total_monsters == monstersBefore, String.Format("%d figures left, %d of the first wave's ambushers waiting; monsters counted %d, were %d", left, waiting, level.total_monsters, monstersBefore));
			Next();
		}
		if (S()) { Done("map29Town47"); Next(); }
	}

	// =================================================================================================================
	// 48: the day's companies and supplies (stage 2)
	// =================================================================================================================
	int held[6];
	void CountHeld()
	{
		for (int k = 0; k < 6; k++) held[k] = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) if (a.args[0] == 69 && a.args[4] >= 1 && a.args[4] <= 5) held[a.args[4]]++;
	}
	string WaitingS() { return String.Format("waiting: seated %d, knights %d, lane %d, viaduct %d, market %d", held[1], held[2], held[3], held[4], held[5]); }
	int Living(double x1, double y1, double x2, double y2, bool idle = false)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2
				&& (!idle || (!a.target && abs(Actor.DeltaAngle(a.angle, 180)) < 1 && a.InStateSequence(a.CurState, a.SpawnState))))
				n++;
		return n;
	}
	double Shutter() { return CeilAt((2560, -3096)) - FloorAt((2560, -3096)); }
	Line Glass() { let it = level.CreateLineIdIterator(2976); int i = it.Next(); if (i < 0) return null; return level.lines[i]; }
	int night[6];
	void Day48(Actor mo)
	{
		let m = M();
		if (S())
		{
			h.keepAmbushers = true;
			mo.player.cheats |= CF_GODMODE;
			CountHeld();
			for (int k = 0; k < 6; k++) night[k] = held[k];
			Check("companiesWaitAtNight", held[1] == 11 && held[2] == 2 && held[3] == 4 && held[4] == 2 && held[5] == 8, WaitingS());
			Check("nobodyInTheNewPlacesAtNight", Living(976, -4096, 3232, -800) == 0, String.Format("%d", Living(976, -4096, 3232, -800)));
			let t = Map29Town.Get();
			Check("canopyLitAtNight", t && t.canopy >= 0 && !t.canopyOut && level.sectors[t.canopy].lightlevel == Map29Town.CANOPY_NIGHT, t ? String.Format("canopy %d, light %d", t.canopy, t.canopy >= 0 ? level.sectors[t.canopy].lightlevel : -1) : "");
			Check("firstAidShutAtNight", Shutter() < 1 && Count("Medikit", 2528, -3104, 2592, -3072) == 2, String.Format("shutter %.0f, %d medikits", Shutter(), Count("Medikit", 2528, -3104, 2592, -3072)));
			Line g = Glass();
			Check("firePointGlassWholeAtNight", g && (g.flags & Line.ML_BLOCKING) && TexMan.GetName(g.sidedef[0].GetTexture(Side.mid)) ~== "AJ29FG" && Count("Berserk", 1976, -3568, 2024, -3520) == 1,
				g ? TexMan.GetName(g.sidedef[0].GetTexture(Side.mid)) : "no glass");
			Pose(mo, 2900, -3400, 0);
			Next();
		}
		if (S() && Age() >= 35) { Pose(mo, 1496, -1900, 90); Next(); }
		if (S() && Age() >= 35) { Pose(mo, 2224, -3600, 270); Next(); }
		if (S() && Age() >= 35)
		{
			CountHeld();
			bool same = true;
			for (int k = 1; k < 6; k++) if (held[k] != night[k]) same = false;
			Check("notBeforeTheTurn", same && Living(976, -4096, 3232, -800) == 0, WaitingS());
			Pose(mo, 2288, -120, 90);
			m.MorningNow(PlayerPawn(mo));
			Next();
		}
		// the turn: the audience in its seats at once, nothing else of the town's
		if (S() && m.turnAt >= 0 && level.maptime > m.turnAt + Map29.COMPANY + 70)
		{
			CountHeld();
			int seated = Living(1136, -3568, 1648, -3120, true);
			Check("audienceSeatedAtTheTurn", held[1] == 0 && seated == 11 && held[2] == 2 && held[3] == 4 && held[4] == 2 && held[5] == 8,
				WaitingS() .. String.Format("; %d in the seats, idle, facing the screen", seated));
			Line g = Glass();
			let t = Map29Town.Get();
			Check("canopyOutByDay", t && t.canopy >= 0 && t.canopyOut && level.sectors[t.canopy].lightlevel == Map29Town.CANOPY_DAY, t ? String.Format("canopy %d", t.canopy) : "");
			Check("suppliesByDay", Shutter() > 60 && g && !(g.flags & Line.ML_BLOCKING) && TexMan.GetName(g.sidedef[0].GetTexture(Side.mid)) ~== "AJ29FH" && Count("Medikit", 2528, -3104, 2592, -3072) == 2,
				String.Format("shutter %.0f", Shutter()) .. (g ? "; glass " .. TexMan.GetName(g.sidedef[0].GetTexture(Side.mid)) : ""));
			Pose(mo, 1600, -3344, 180, 4);           // (the cfg's first picture: the audience from behind the back row)
			Next();
		}
		if (S() && Age() >= 100) { Pose(mo, 2600, -3420, 0); Next(); }
		if (S() && Age() >= 60)
		{
			CountHeld();
			Check("marketComesInTheHall", held[5] == 0 && held[2] == 2 && Living(2416, -3744, 3216, -3104) >= 8, WaitingS() .. String.Format("; %d in the hall", Living(2416, -3744, 3216, -3104)));
			Pose(mo, 2900, -3420, 0);
			Next();
		}
		if (S() && Age() >= 60)
		{
			CountHeld();
			Check("knightsBehindHim300In", held[2] == 0 && Count("HellKnight", 2416, -3744, 2800, -3104) >= 1, WaitingS());
			Pose(mo, 1496, -1900, 90);
			Next();
		}
		if (S() && Age() >= 120)      // (the second of a pair waits while the first walks out of its place)
		{
			CountHeld();
			string left = "";
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next())) if (a.args[0] == 69 && a.args[4] == 3) left = left .. String.Format(" (%.0f, %.0f)", a.pos.x, a.pos.y);
			Check("lanePinchInItsMiddle", held[3] == 0 && Count("Spectre", 1432, -2976, 1560, -800) + Count("Demon", 1432, -2976, 1560, -800) >= 3, WaitingS() .. left);
			Pose(mo, 2224, -3600, 270);
			Next();
		}
		if (S() && Age() >= 90)
		{
			CountHeld();
			Check("cacodemonsOverTheParapet", held[4] == 0 && Count("Cacodemon", 2048, -4096, 2400, -3472) == 2, WaitingS());
			// the supplies taken from the foyer and the hall, walking up to them (hurt, so that a medikit is taken)
			mo.A_SetHealth(40);
			Pose(mo, 2000, -3460, 270);
			Next();
		}
		if (S() && Go(mo, (2000, -3550), 60))
		{
			Check("firePointsBerserkTaken", Count("Berserk", 1976, -3568, 2024, -3520) == 0 && mo.FindInventory("PowerStrength"), String.Format("%d left; at %.0f", Count("Berserk", 1976, -3568, 2024, -3520), mo.pos.y));
			mo.A_SetHealth(40);
			Pose(mo, 2560, -3170, 90);
			Next();
		}
		if (S() && Go(mo, (2560, -3080), 60))
		{
			Check("firstAidKitsTaken", Count("Medikit", 2528, -3104, 2592, -3072) == 0 && mo.health > 40, String.Format("%d left, health %d; at %.0f", Count("Medikit", 2528, -3104, 2592, -3072), mo.health, mo.pos.y));
			Done("map29Town48");
			Next();
		}
	}

	// =================================================================================================================
	// 42, 43: pictures, at night and by day
	// =================================================================================================================
	Array<double> vx, vy, va, vp;
	void V(double x, double y, double a, double p = 0) { vx.Push(x); vy.Push(y); va.Push(a); vp.Push(p); }
	void Views()
	{
		V(2420, -2780, 262, -4);           //  1 the street's south half from the safe deposit's porch
		V(2224, -3440, 270, -4);       //  2 the viaduct from 400
		V(2224, -3740, 270, -14);      //  3 ... from 100
		V(2380, -3344, 180, -8);       //  4 the picture house's front
		V(2010, -3540, 120);           //  5 the foyer: the stair, the pay box
		V(1950, -3220, 225);           //  6 the foyer: the stair and its rails, the box's door
		V(1620, -3344, 180, 4);        //  7 the auditorium from the back row
		V(1160, -3344, 0, -6);         //  8 ... from the screen: the back wall and its ports
		V(1780, -3270, 200, 6);        //  9 the box: the projector, the ports
		V(1676, -3280, 180, 2);        // 10 through a port
		V(2140, -3424, 0, -6);         // 11 the market's front
		V(2420, -3296, 0);             // 12 the hall from the north gateway
		V(2420, -3552, 0);             // 13 ... from the south gateway
		V(3000, -3560, 135);           // 14 ... from the cold store's corner
		V(3176, -3470, 262, 4);        // 15 the cold store's door
		V(2880, -3424, 0, -10);         // 16 the clock on the east wall
		V(2100, -1536, 180);           // 17 the arcade from its mouth
		V(2250, -1536, 180, -12);       // 18 its mouth from the street
		V(1580, -1536, 0);             // 19 the arcade from its west end
		V(1496, -1520, 90);            // 20 the lane north from the arcade's end
		V(1496, -1552, 270);           // 21 ... south
		V(1496, -640, 270);            // 22 the dock's gate from the dock
		V(1496, -1000, 90);            // 23 ... from the lane
		V(1000, -3380, 330);           // 24 the back exit from the lane
		V(1000, -3040, 0);             // 25 the lane behind the picture house
		V(2200, -3160, 225, -10);      // 26 the canopy
		// stage 2
		V(3184, -3664, 180, 4);        // 27 the cold store from its stray place: the ground, the soul sphere on its ice
		V(3120, -3620, 235, 6);        // 28 ... from its door: the ice, the crates, the rail and its hooks, the lamp
		V(3010, -3700, 45, -4);        // 29 ... its door from inside, the frost, the drain
		V(1560, -3344, 180, -9);       // 30 the screen from the back row (the film: NOW's square)
		V(1360, -3344, 180, -18);      // 31 ... from the front row
		V(2240, 8296, 90, 5);          // 32 what the camera sees: NOW's square, door 4, the first wave
		V(1420, -3280, 0, -12);        // 33 a port from the auditorium (the glare)
		V(2010, -3350, 205);           // 34 the bill of TOMORROW on the stair, from the street door
		V(1850, -3240, 90, -4);        // 35 the notice board
		V(1952, -3300, 90, -14);       // 36 the pay box's sign
		V(1770, -3262, 228, 10);       // 37 the projector from the box's north side: the spool cases
		V(1770, -3430, 131, 8);        // 38 ... from the south: its far side, the lamp house, the lens to the port
		V(2090, -3300, 200, -40);      // 39 under the canopy, looking up: its lamps
		V(2224, -3640, 270, -22);      // 40 the viaduct's face: the piers, the plate over the arch
		V(1496, -2620, 270);           // 41 the lane: bins by a back door, crates, a yard gate
		V(1496, -2050, 270);           // 42 ... the whitewashed yard walls
		V(1496, -1620, 270);           // 43 ... the handcart, the bracket lamp far off
		V(3072, -3296, 270, 12);       // 44 the market: the scales stall, a bare stall
		V(2780, -3290, 270, 16);       // 45 ... bare stalls, the empty crates under them
		V(2000, -3420, 270, 2);        // 46 the fire point in the foyer (by day its glass broken)
		V(2560, -3170, 90, 4);         // 47 the market's first-aid post (by day its shutter up, the medikits)
	}
	void Pictures(Actor mo, bool day)
	{
		if (tic == 1) Views();
		if (day && tic == 2) M().MorningNow(PlayerPawn(mo));
		if (day && tic == 3)
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		if (tic == 30) Lights(day);
		int n = (tic - 45) / 40;
		if (tic >= 45 && (tic - 45) % 40 == 0 && n < vx.Size())
		{
			Pose(mo, vx[n], vy[n], va[n], vp[n]);
			Info(String.Format("view %d at (%.0f, %.0f) angle %.0f, shot at tic %d", n + 1, vx[n], vy[n], va[n], tic + 35));
		}
		mo.vel = (0, 0, 0);
		if (n >= 0 && n < vx.Size()) mo.pitch = vp[n];
		if (tic == 45 + 40 * vx.Size()) Done(day ? "map29Town43" : "map29Town42");
	}
	void Lights(bool day)
	{
		let t = Map29Town.Get();
		let m = M();
		Check(day ? "marketLitByDay" : "marketDarkAtNight", LightAt((2560, -3312)) == (day ? Map29Town.MARKET_DAY : 120), String.Format("light %d", LightAt((2560, -3312))));
		Check(day ? "arcadeLitByDay" : "arcadeDarkAtNight", LightAt((1800, -1536)) == (day ? Map29Town.ARCADE_DAY : 120), String.Format("light %d", LightAt((1800, -1536))));
		Check(day ? "laneLitByDay" : "laneAtNight", day ? LightAt((1496, -2000)) == Map29.DAY : LightAt((1496, -2000)) < Map29.DAY, String.Format("light %d", LightAt((1496, -2000))));
		Check(day ? "signalOutByDay" : "signalLitAtNight", t && t.signal && t.signal.unlit == day, t && t.signal ? String.Format("unlit %d", t.signal.unlit) : "no signal");
		int step = t && t.clocks.Size() && t.clocks[0] ? t.clocks[0].step : -1;
		Check(day ? "marketClockAtTheMorning" : "marketClockAtTheNight", step == (day ? Map29.STEPS - 1 : 0) && m.clocks.Size() == 3, String.Format("step %d; %d street clocks", step, m.clocks.Size()));
		Check(day ? "pictureHouseKeepsItsLight" : "pictureHouseLit", LightAt((1920, -3344)) >= 160 && LightAt((1400, -3344)) <= 150, String.Format("foyer %d, auditorium %d", LightAt((1920, -3344)), LightAt((1400, -3344))));
	}
}
