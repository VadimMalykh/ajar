// MAP29 "Second Fix" (tools/map_secondfix.py): the checks. MAP=MAP29 MODE=n.
// Stage 0 (the ground):
//   10 views: 24 places posed in turn, one each 70 tics (tools/smoke_MAP29_10.cfg shoots at 70 n)
//   12 more views, close ones (tools/smoke_MAP29_12.cfg): the stop's clock through the gate, the street's south end,
//      the clock over the strongroom door, the fitters' rack
//   11 walks: each walk poses the player (empty-handed or with a door in the hand, given by script), runs him through
//      its points and checks where he ends: every drop tried from below, every squeeze tried with a door in the hand
//      and without, the one-ground ways (street, dock, fitting shop, yard, roofs; the well and the lobby) walked both ways
//      with a door, the gate shut. Then AJARTEST map29Done=1 checks=n failed=k.
// Stage 1 (the morning: map29.zs):
//   13 the morning by itself: at night (no monster, the clocks at 23.50, the night's sky and light, the lamps lit, the
//      strongroom door shut and its words, the gate holding a real walk at it); the bench by real USE presses (it asks,
//      the second starts the wait); during the wait the player frozen (real key presses move him before it, not in it),
//      the light rising, the sky changing half way, the clocks going, no monster; at its end the clocks at 11.45, every
//      outdoor sector at the day's light, the lamps out, the blinds up, the words, the music; two seconds on the gate
//      down and walked through; the strongroom door open, walked through into the vault; the three waves each at its
//      time (the ambushers kept: AjarHandler.keepAmbushers). AJARTEST map29Morning=1 checks=n failed=k.
//   14 VIOLET's company: the morning at once (script), VIOLET taken in the vault by real USE; MAP01's five at MAP01's
//      places, each when the player comes in sight of it (posed: the vault (nobody), its door (the lobby's imp), the
//      landing (the hall's two zombies across the well), the lobby's edge over the well (the demon below), the gallery
//      (its imp)), then the way back's (fitting shop, dock and the street outside it, roofs, yard, street): none of them
//      before. AJARTEST map29Company=1 checks=n failed=k.
//   15 the whole morning's run as far as this stage goes, by real movement and USE: from the start to the bench, the
//      wait, down the street to the safe deposit, the wicket, the hall's drop, the well's stair, the lobby, the vault,
//      VIOLET taken; one jump from the lobby to the street (the lines are a later stage's); up the street to the night
//      room, VIOLET into the brass frame, through it: the level ends. AJARTEST map29Run=1 checks=n failed=k (written
//      as the level ends).
//   16 pictures (tools/smoke_MAP29_16.cfg shoots at the tics in SHOTS): from the bench at night, five moments of the
//      wait, the turn at door 4, the gate down with the first wave, the street by day, the lobby at 11.45, the three
//      clocks close, the time lock's plate, the first-aid post, the dock's consignment.
// The safe deposit's points are MAP01's coordinates + SD (2496, -2880), as map_secondfix.SD.

class Map29Test : EventHandler
{
	const SDX = 2496;
	const SDY = -2880;
	const RUNKEY = 0x3200;
	int tic, checks, fails;
	bool finished;
	AjarHandler h;
	AjarDoor door;

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (k >= 10 && k <= 16) && level.mapname ~== "MAP29"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	// --- views ---------------------------------------------------------------------------------------------------------
	Array<double> vx, vy, va, vp;
	void V(double x, double y, double a, double p = 0) { vx.Push(x); vy.Push(y); va.Push(a); vp.Push(p); }
	void VS(double x, double y, double a, double p = 0) { V(x + SDX, y + SDY, a, p); }
	void Views()
	{
		V(2360, -320, 270);                 // 1  the start, looking south down the High Street
		V(2288, -40, 90);                   // 2  the gate and the square beyond it: bus 10, door 4, the shelter's clock
		V(2288, -156, 90);                  // 3  from the bench, as one sits on it
		V(2410, -320, 0);                   // 4  the night room's hall from the street
		V(2370, -760, 165);                 // 5  the store's front, its trade entrance
		V(1960, -624, 180);                 // 6  the dock from its doorway
		V(990, -1150, 60);                  // 7  the fitting shop: the rack on its east wall, MAP08's bench beside
		V(2140, -848, 0);                   // 8  the exchange's shut front and its sign
		V(2330, -2048, 180);                // 9  the building site's hoarding
		V(2240, -1232, 0);                  // 10 the archway to the houses' yard
		V(2900, -1240, 35);                 // 11 the yard
		V(3470, -1410, 180);                // 12 the way up: the stair from its foot
		V(3064, -1640, 270);                // 13 the roof: the door down into the lantern
		VS(568, 990, 270, 10);              // 14 the lantern's drop into the gallery
		VS(24, 736, 0);                     // 15 the gallery looking east (its gap, PATTERN_GALLERY)
		VS(744, 736, 180);                  // 16 the gallery looking west (BAY_GALLERY, the narrow stair's squeeze)
		VS(384, 720, 270, 25);              // 17 the hall from the gallery's gap
		VS(420, 232, 180);                  // 18 the hall's west wall: the great doors, the wicket, PATTERN_HALL
		VS(720, 320, 0, 10);                // 19 the well from the hall's gap: the stair, the gangway, the lobby
		VS(1240, 320, 180, 10);             // 20 the well from the lobby: the gangway on end, the hall beyond
		VS(720, -64, 0, 10);                // 21 the service stair down to the well
		VS(1060, 200, 30);                  // 22 the lobby: the strongroom door, the clock, the rack
		VS(1330, 320, 0);                   // 23 the vault
		V(2224, -2920, 90);                 // 24 the street from its south end, looking north
	}

	void Close()
	{
		V(2330, 40, 75);                    // the stop's post and its clock, through the gate's east end
		V(2224, -2700, 270);                // the building across the street's south end
		VS(1060, 320, 0, -18);              // the clock over the strongroom door, from across the lobby
		VS(1152, 480, 90);                  // the fitters' rack: three bays
	}

	// --- walks ---------------------------------------------------------------------------------------------------------
	// a walk: its name, the start, a door in the hand or not, its points (up to three), the box it must end in, the
	// floor it must end on
	Array<string> wn;
	Array<double> sx, sy, p1x, p1y, p2x, p2y, p3x, p3y, bx1, by1, bx2, by2, bz;
	Array<int> wc, np;
	void Wk(string name, bool carry, double x, double y, int n, double ax, double ay, double bx_, double by_, double cx, double cy,
	        double x1, double y1, double x2, double y2, double z, bool sd = false)
	{
		double ox = sd ? SDX : 0, oy = sd ? SDY : 0;
		wn.Push(name); wc.Push(carry); np.Push(n);
		sx.Push(x + ox); sy.Push(y + oy);
		p1x.Push(ax + ox); p1y.Push(ay + oy); p2x.Push(bx_ + ox); p2y.Push(by_ + oy); p3x.Push(cx + ox); p3y.Push(cy + oy);
		bx1.Push(x1 + ox); by1.Push(y1 + oy); bx2.Push(x2 + ox); by2.Push(y2 + oy); bz.Push(z);
	}
	void Walks()
	{
		// the drops, tried from below: nobody climbs them
		Wk("hallGapNotFromWell", false, 800, 320, 1, 680, 320, 0, 0, 0, 0, 768, 0, 960, 640, -192, true);
		Wk("galleryGapNotFromHall", false, 384, 560, 1, 384, 740, 0, 0, 0, 0, 0, 0, 768, 640, 0, true);
		Wk("lanternNotFromGallery", false, 568, 780, 1, 568, 940, 0, 0, 0, 0, 0, 640, 768, 832, 160, true);
		// ... and taken with a door
		Wk("hallGapDownWithDoor", true, 700, 320, 1, 860, 320, 0, 0, 0, 0, 768, 0, 960, 640, -192, true);
		Wk("galleryGapDownWithDoor", true, 384, 720, 1, 384, 560, 0, 0, 0, 0, 0, 0, 768, 640, 0, true);
		Wk("lanternDownWithDoor", true, 568, 940, 1, 568, 760, 0, 0, 0, 0, 0, 640, 768, 832, 160, true);
		// the squeezes: shut to a door in the hand, open to empty hands
		Wk("wicketShutToDoor", true, -48, 232, 1, 80, 232, 0, 0, 0, 0, -96, 48, -16, 272, 8, true);
		Wk("wicketInEmpty", false, -48, 232, 1, 80, 232, 0, 0, 0, 0, 0, 0, 768, 640, 0, true);
		Wk("wicketOutEmpty", false, 80, 232, 1, -60, 232, 0, 0, 0, 0, -448, 48, -16, 272, 8, true);
		Wk("serviceShutToDoor", true, 728, 48, 1, 728, -64, 0, 0, 0, 0, 0, 0, 768, 640, 0, true);
		Wk("serviceDownEmpty", false, 728, 48, 3, 720, -64, 990, -64, 990, 60, 768, 0, 1024, 640, -192, true);
		Wk("serviceUpEmpty", false, 990, 60, 3, 990, -64, 720, -64, 728, 48, 0, 0, 768, 640, 0, true);
		Wk("lanternSqueezeShutToDoor", true, 736, 800, 1, 736, 900, 0, 0, 0, 0, 0, 640, 768, 832, 160, true);
		Wk("lanternStairUpEmpty", false, 736, 800, 2, 736, 1000, 600, 1000, 0, 0, 448, 848, 688, 1024, 256, true);
		// the well and the lobby: one ground, walked both ways with a door
		Wk("wellToLobbyWithDoor", true, 992, 100, 2, 992, 464, 1140, 464, 0, 0, 1040, 0, 1280, 640, 0, true);
		Wk("lobbyToWellWithDoor", true, 1140, 464, 2, 992, 464, 992, 100, 0, 0, 768, 0, 1024, 160, -192, true);
		// street, dock, fitting shop, yard, roofs: one ground, walked both ways with a door
		Wk("streetToDock", true, 2100, -624, 1, 1700, -624, 0, 0, 0, 0, 1088, -784, 1984, -464, 0);
		Wk("dockToShop", true, 1150, -576, 1, 900, -576, 0, 0, 0, 0, 560, -1168, 1072, -400, 0);
		Wk("shopToDock", true, 1000, -576, 1, 1300, -560, 0, 0, 0, 0, 1088, -784, 1984, -464, 0);
		Wk("dockToStreet", true, 1300, -500, 2, 1850, -540, 2200, -620, 0, 0, 2048, -784, 2400, -464, 0);
		Wk("streetToYard", true, 2380, -1232, 2, 2900, -1232, 3100, -1150, 0, 0, 2880, -1344, 4416, -192, 0);
		Wk("yardToRoof", true, 3456, -1300, 3, 3456, -1408, 2848, -1408, 2848, -1540, 2400, -1744, 3584, -1472, 320);
		Wk("roofToLantern", true, 3064, -1700, 1, 3064, -1960, 0, 0, 0, 0, 2944, -2032, 3184, -1856, 256);
		Wk("lanternToRoof", true, 3064, -1960, 1, 3064, -1660, 0, 0, 0, 0, 2400, -1744, 3584, -1472, 320);
		Wk("roofToYard", true, 2848, -1540, 3, 2848, -1408, 3456, -1408, 3456, -1290, 2880, -1344, 4416, -192, 0);
		Wk("yardToStreet", true, 3000, -1232, 1, 2360, -1232, 0, 0, 0, 0, 2048, -1344, 2400, -1104, 8);
		Wk("streetToNightRoom", true, 2380, -320, 2, 2690, -320, 2690, -160, 0, 0, 2480, -256, 2800, 0, 0);
		Wk("gateShut", false, 2288, -20, 1, 2288, 200, 0, 0, 0, 0, 2048, -256, 2400, 64, 0);
	}
	const WALKTICS = 140;
	int wi, wt, wp;
	Vector2 Pt(int i, int k) { return k == 0 ? (p1x[i], p1y[i]) : k == 1 ? (p2x[i], p2y[i]) : (p3x[i], p3y[i]); }
	void Hold(bool carry)
	{
		if (!carry) { h.carried = null; if (door) door.carried = false; return; }
		if (!door)
		{
			door = AjarDoor(Actor.Spawn("AjarDoor", (0, 0, 0)));
			door.args[1] = 5;
		}
		h.carried = door;
		door.carried = true;
		door.Hide();
	}
	void Walk(Actor mo)
	{
		if (wi >= wn.Size())
		{
			if (!finished) Console.Printf("AJARTEST map29Done=1 checks=%d failed=%d", checks, fails);
			finished = true;
			return;
		}
		if (wt == 0)
		{
			Hold(wc[wi]);
			Pose(mo, sx[wi], sy[wi], VectorAngle(p1x[wi] - sx[wi], p1y[wi] - sy[wi]));
			wp = 0;
		}
		wt++;
		if (wt < WALKTICS - 20 && wp < np[wi])
		{
			Vector2 p = Pt(wi, wp);
			Vector2 d = p - mo.pos.xy;
			if (d.Length() < 10) { wp++; if (wp == np[wi]) mo.vel = (0, 0, 0); }
			else
			{
				mo.angle = VectorAngle(d.x, d.y);
				let pp = PlayerPawn(mo);
				pp.player.cmd.forwardmove = d.Length() < 48 ? RUNKEY / 4 : RUNKEY;
				pp.HandleMovement();
			}
		}
		if (wt == WALKTICS)
		{
			double x1 = bx1[wi], y1 = by1[wi], x2 = bx2[wi], y2 = by2[wi];
			bool inBox = mo.pos.x >= x1 && mo.pos.x <= x2 && mo.pos.y >= y1 && mo.pos.y <= y2;
			bool onZ = abs(mo.pos.z - bz[wi]) < 4;
			Check(wn[wi], inBox && onZ, String.Format("at (%.0f, %.0f, %.0f), %s; to end in (%.0f, %.0f)-(%.0f, %.0f) at %.0f",
				mo.pos.x, mo.pos.y, mo.pos.z, wc[wi] ? "a door in the hand" : "empty hands", x1, y1, x2, y2, bz[wi]));
			wi++;
			wt = 0;
		}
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
			mo.player.cheats |= CF_GODMODE;
			if (mode == 10) Views(); else if (mode == 12) Close(); else if (mode == 11) Walks();
		}
		if (mode == 10 || mode == 12)
		{
			int n = (tic - 1) / 70;
			if (n < vx.Size() && (tic - 1) % 70 == 0) Pose(mo, vx[n], vy[n], va[n], vp[n]);
			if (n < vx.Size()) { mo.vel = (0, 0, 0); mo.pitch = vp[n]; }
			return;
		}
		if (mode == 11) { Walk(mo); return; }
		if (finished) return;
		cur = 0;
		if (mode == 13) Morning13(mo);
		else if (mode == 14) Company14(mo);
		else if (mode == 15) Run15(mo);
		else if (mode == 16) Pictures16(mo);
	}

	// =================================================================================================================
	// stage 1: the morning (map29.zs)
	// =================================================================================================================
	const TURN = 69;           // map_secondfix.TURN: the turn's company
	const VIOLET_CAUSE = 15;   // 10 + VIOLET
	const FENCE_Y = 64;
	int st, cur, since;
	bool S() { return cur++ == st; }
	void Next() { st++; since = tic; }
	int Age() { return tic - since; }
	bool Waited(int n) { return Age() >= n; }
	void Done(string name)
	{
		if (!finished) Console.Printf("AJARTEST %s=1 checks=%d failed=%d", name, checks, fails);
		finished = true;
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	Map29 M() { return Map29.Get(); }
	string Where(Actor mo) { return String.Format("at (%.0f, %.0f, %.0f) angle %.0f", mo.pos.x, mo.pos.y, mo.pos.z, mo.angle); }
	Vector2 SP(double x, double y) { return (x + SDX, y + SDY); }
	void PoseS(Actor mo, double x, double y, double ang, double pitch = 0) { Pose(mo, x + SDX, y + SDY, ang, pitch); }
	// real movement towards p: true once there (within 10), or after `limit` tics in the step
	bool Go(Actor mo, Vector2 p, int limit = 400)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < 10 || Age() > limit) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = d.Length() < 48 ? RUNKEY / 4 : RUNKEY;
		pp.HandleMovement();
		return false;
	}
	// a key held as the engine takes it (PlayerPawn.PlayerThink: CheckFrozen, then the move): frozen, it moves nothing
	void Push(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = RUNKEY;
		pp.CheckFrozen();
		pp.HandleMovement();
		pp.player.cmd.forwardmove = 0;
	}
	void PressUse(Actor mo, double ang)
	{
		mo.angle = ang;
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	int Waiting(int cause, int after = -1)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) if (a.args[0] == cause && (after < 0 || a.args[2] == after)) n++;
		return n;
	}
	int WaitingIn(int cause, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
			if (a.args[0] == cause && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}
	int WaitingNear(int cause, Vector2 p) { return WaitingIn(cause, p.x - 2, p.y - 2, p.x + 2, p.y + 2); }
	// every monster in the level, alive or dead (none is placed: each came as an ambusher)
	int Monsters()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) n++;
		return n;
	}
	int Count(class<Actor> cls)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		while (it.Next()) n++;
		return n;
	}
	int ClocksAt(int minute)
	{
		let m = M();
		int n = 0;
		for (int i = 0; i < m.clocks.Size(); i++) if (m.clocks[i] && m.clocks[i].Minute() == minute) n++;
		return n;
	}
	string ClockInfo()
	{
		let m = M();
		string s = "";
		for (int i = 0; i < m.clocks.Size(); i++) if (m.clocks[i]) s = s .. (s != "" ? ", " : "") .. Map29.HM(m.clocks[i].Minute());
		return s;
	}
	string SkyName() { return TexMan.GetName(level.skytexture1); }
	int LightAt(Vector2 p) { return level.PointInSector(p).lightlevel; }
	int OutdoorNotAt(int v)
	{
		let m = M();
		int n = 0;
		for (int i = 0; i < m.outdoor.Size(); i++) if (level.sectors[m.outdoor[i]].lightlevel != v) n++;
		return n;
	}
	Line GateLine() { return h.FindLine(Map29.GATE_LINE); }
	bool GateBlocks() { let l = GateLine(); return l && (l.flags & Line.ML_BLOCKING); }
	bool GateBare()
	{
		let l = GateLine();
		if (!l) return false;
		for (int s = 0; s < 2; s++) if (l.sidedef[s] && l.sidedef[s].GetTexture(Side.mid).IsValid() && !l.sidedef[s].GetTexture(Side.mid).IsNull()) return false;
		return true;
	}
	double Gap(Vector2 p) { let s = level.PointInSector(p); return s.ceilingplane.ZatPoint(p) - s.floorplane.ZatPoint(p); }
	int TurnAge() { return M().turnAt >= 0 ? level.maptime - M().turnAt : -1; }

	static const int AFTER[] = { 0, 18, 43 };      // map_secondfix.WAVES
	int expect[3];
	int nightLight, l1, l2, l3, lampsAtNight, waitAt;
	Vector2 pushFrom;
	const STREET_X = 2224;
	const STREET_Y = -1000;

	// --- 13: the morning by itself -----------------------------------------------------------------------------------
	void Morning13(Actor mo)
	{
		let m = M();
		if (S())
		{
			mo.bDontThrust = true;
			h.keepAmbushers = true;
			Check("morningHandler", m != null);
			if (!m) { Done("map29Morning"); return; }
			for (int w = 0; w < 3; w++) expect[w] = Waiting(TURN, AFTER[w]);
			Check("noMonsterAtNight", Monsters() == 0, String.Format("%d", Monsters()));
			Check("turnCompanyPlaced", expect[0] == 9 && expect[1] == 6 && expect[2] == 4, String.Format("%d, %d, %d", expect[0], expect[1], expect[2]));
			Check("threeClocksAt2350", m.clocks.Size() == 3 && ClocksAt(23 * 60 + 50) == 3, ClockInfo());
			Check("nightSky", SkyName() ~== "AJ7SKY", SkyName());
			nightLight = LightAt((STREET_X, STREET_Y));
			Check("nightLight", nightLight < Map29.DAY, String.Format("%d", nightLight));
			lampsAtNight = Count("Column");
			Check("lampsLit", lampsAtNight > 0 && lampsAtNight == m.lamps.Size() && Count("Map29LampOut") == 0, String.Format("%d lamps", lampsAtNight));
			Check("strongroomShut", Gap(SP(1304, 320)) < 1, String.Format("%.0f", Gap(SP(1304, 320))));
			Check("gateBlocksAtNight", GateBlocks() && !GateBare());
			Check("noMorningYet", !Map29.MorningHasCome());
			Pose(mo, 2288, -20, 90);
			Next();
		}
		if (S() && Go(mo, (2288, 200), 60)) { Check("gateHoldsAtNight", mo.pos.y < FENCE_Y - 15, Where(mo)); Next(); }
		// the strongroom door's words while the time lock holds it (real USE)
		if (S()) { PoseS(mo, 1262, 320, 0); Next(); }
		if (S() && Waited(3)) { h.said = ""; PressUse(mo, 0); Next(); }
		if (S()) { Check("timeLockSays", h.said == "The time lock is set for a quarter to twelve.", h.said); Next(); }
		// the control: a key held moves him before the wait
		if (S()) { Pose(mo, 2200, -60, 270); Next(); }
		if (S() && Waited(2)) { pushFrom = mo.pos.xy; Next(); }
		if (S()) { Push(mo); if (Waited(12)) { Check("keysMoveHimBeforeTheWait", (mo.pos.xy - pushFrom).Length() > 20, Where(mo)); Next(); } }
		// the bench: real USE at its front, twice
		if (S()) { Pose(mo, 2288, -108, 270); Next(); }
		if (S() && Waited(5)) { h.said = ""; PressUse(mo, 270); Next(); }
		if (S()) { Check("benchAsks", h.said == "Sit, and wait for the morning?\nUSE again to wait." && m.waitFrom < 0, h.said); Next(); }
		if (S() && Waited(20)) { PressUse(mo, 270); Next(); }
		if (S())
		{
			Check("theWaitBegins", m.waitFrom >= 0 && (mo.player.cheats & CF_TOTALLYFROZEN) && m.piece == "", String.Format("from %d, music '%s'", m.waitFrom, m.piece));
			waitAt = m.waitFrom;
			pushFrom = mo.pos.xy;
			Next();
		}
		if (S())
		{
			int t = level.maptime - waitAt;
			if (t >= 20 && t < 60) Push(mo);
			if (t == 60) Check("frozenDuringTheWait", (mo.pos.xy - pushFrom).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 90)) < 1, Where(mo));
			if (t == 100) l1 = LightAt((STREET_X, STREET_Y));
			if (t == 200) Check("blindsGoingUp", m.blindsUp == 3 && m.blinds.Size() == 5, String.Format("%d of %d", m.blindsUp, m.blinds.Size()));
			if (t == 170)
			{
				l2 = LightAt((STREET_X, STREET_Y));
				Check("skyStillTheNightsAt170", SkyName() ~== "AJ7SKY", SkyName());
				Check("clocksGoing", m.clocks[0] && m.clocks[0].step > 18 && m.clocks[0].step < 28, ClockInfo());
			}
			if (t == 180) Check("skyChangedHalfWay", SkyName() ~== "AJ22SKY", SkyName());
			if (t == 300)
			{
				l3 = LightAt((STREET_X, STREET_Y));
				Check("lightRises", nightLight < l1 && l1 < l2 && l2 < l3 && l3 < Map29.DAY, String.Format("%d %d %d %d", nightLight, l1, l2, l3));
				Check("lampsGoingOut", m.lampsOut > 0 && m.lampsOut < lampsAtNight, String.Format("%d of %d", m.lampsOut, lampsAtNight));
			}
			if (t == 349) Check("stillWaitingAt349", !m.morning && Monsters() == 0 && (mo.player.cheats & CF_TOTALLYFROZEN));
			if (m.morning) Next();
		}
		if (S())
		{
			Check("theMorningHasCome", Map29.MorningHasCome() && level.maptime - waitAt == Map29.WAIT, String.Format("at %d", level.maptime - waitAt));
			Check("threeClocksAt1145", ClocksAt(11 * 60 + 45) == 3, ClockInfo());
			Check("dayLightOutdoors", OutdoorNotAt(Map29.DAY) == 0 && m.outdoor.Size() > 100, String.Format("%d of %d not at %d", OutdoorNotAt(Map29.DAY), m.outdoor.Size(), Map29.DAY));
			Check("daySky", SkyName() ~== "AJ22SKY", SkyName());
			Check("lampsOut", Count("Column") == 0 && Count("Map29LampOut") == lampsAtNight);
			Check("blindsUp", m.blinds.Size() == 5 && m.blindsUp == 5, String.Format("%d of %d", m.blindsUp, m.blinds.Size()));
			Check("theTurnSaid", h.said == Map29.TURN_WORDS, h.said);
			Check("leafInDoor4", m.leaf && !m.leaf.bInvisible);
			Check("freeAgain", !(mo.player.cheats & CF_TOTALLYFROZEN));
			Check("peaceMusic", m.piece == Map29.PEACE && (musplaying.name == "" || musplaying.name ~== Map29.PEACE), m.piece .. ", playing " .. musplaying.name);
			Check("gateStillShut", GateBlocks());
			Next();
		}
		if (S() && TurnAge() >= 60) { Check("nobodyBeforeTwoSeconds", Monsters() == 0 && GateBlocks(), String.Format("%d", Monsters())); Next(); }
		if (S() && TurnAge() >= 72)
		{
			Check("gateDown", m.gateDown && !GateBlocks() && GateBare());
			Check("fightMusic", m.piece == Map29.FIGHT && (musplaying.name == "" || musplaying.name ~== Map29.FIGHT), m.piece .. ", playing " .. musplaying.name);
			Pose(mo, 2288, -20, 90);
			Next();
		}
		if (S() && Go(mo, (2288, 200), 40)) { Check("throughTheGate", mo.pos.y > 150, Where(mo)); Next(); }
		if (S() && TurnAge() >= 150)
		{
			// (one whose spot a monster of the wave stands on comes once it is clear: all of them by wave2Waits)
			Check("wave1", Waiting(TURN, 0) + Monsters() == expect[0] && Monsters() >= expect[0] - 2,
				String.Format("%d waiting, %d monsters", Waiting(TURN, 0), Monsters()));
			Check("wave2NotYet", Waiting(TURN, 18) == expect[1]);
			PoseS(mo, 1200, 320, 0);
			Next();
		}
		// the strongroom door open: from the lobby into the vault by real movement
		if (S() && Go(mo, SP(1480, 320), 150)) { Check("intoTheVault", mo.pos.x > SDX + 1330, Where(mo)); Next(); }
		if (S() && TurnAge() >= 690) { Check("wave2Waits", Waiting(TURN, 18) == expect[1] && Monsters() == expect[0], String.Format("%d monsters", Monsters())); Next(); }
		if (S() && TurnAge() >= 800)
		{
			Check("wave2", Waiting(TURN, 18) == 0 && Monsters() == expect[0] + expect[1], String.Format("%d monsters", Monsters()));
			Check("wave3NotYet", Waiting(TURN, 43) == expect[2]);
			Next();
		}
		if (S() && TurnAge() >= 1565) { Check("wave3Waits", Waiting(TURN, 43) == expect[2]); Next(); }
		if (S() && TurnAge() >= 1680)
		{
			Check("wave3", Waiting(TURN, 43) == 0 && Monsters() == expect[0] + expect[1] + expect[2], String.Format("%d monsters", Monsters()));
			Done("map29Morning");
		}
	}

	// --- 14: VIOLET's company -----------------------------------------------------------------------------------------
	// MAP01's five (map_secondfix.CAST) at MAP01's places + SD
	Vector2 Cast(int k)
	{
		static const double CX[] = { 540, 600, 896, 1160, 610 };
		static const double CY[] = { 470, 170, 180, 150, 740 };
		return SP(CX[k], CY[k]);
	}
	int CastLeft() { int n = 0; for (int k = 0; k < 5; k++) n += WaitingNear(VIOLET_CAUSE, Cast(k)); return n; }
	string CastInfo()
	{
		static const string WHO[] = { "hall zombie", "hall zombie", "well demon", "lobby imp", "gallery imp" };
		string s = "";
		for (int k = 0; k < 5; k++) if (WaitingNear(VIOLET_CAUSE, Cast(k))) s = s .. (s != "" ? ", " : "") .. WHO[k];
		return "still waiting: " .. (s != "" ? s : "none");
	}
	AjarDoor violet;
	void Company14(Actor mo)
	{
		let m = M();
		if (S())
		{
			mo.bDontThrust = true;
			Check("violetCompanyPlaced", Waiting(VIOLET_CAUSE) == 18, String.Format("%d", Waiting(VIOLET_CAUSE)));
			m.MorningNow(PlayerPawn(mo));
			PoseS(mo, 1560, 320, 0);
			Next();
		}
		if (S() && Waited(10)) { PressUse(mo, 0); Next(); }
		if (S() && Waited(3))
		{
			violet = h.carried;
			Check("violetTaken", violet && violet.Colour() == 5, h.said);
			Next();
		}
		if (S() && Waited(60)) { Check("nobodyFromTheVault", Waiting(VIOLET_CAUSE) == 18, CastInfo()); PoseS(mo, 1290, 320, 180); Next(); }
		if (S() && Waited(80))
		{
			Check("lobbyImpAtTheVaultDoor", WaitingNear(VIOLET_CAUSE, Cast(3)) == 0 && CastLeft() == 4, CastInfo());
			PoseS(mo, 1040, 464, 230);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("hallZombiesFromTheLanding", WaitingNear(VIOLET_CAUSE, Cast(0)) + WaitingNear(VIOLET_CAUSE, Cast(1)) == 0
				&& WaitingNear(VIOLET_CAUSE, Cast(2)) == 1 && WaitingNear(VIOLET_CAUSE, Cast(4)) == 1, CastInfo());
			PoseS(mo, 1040, 170, 180, 20);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("wellDemonFromTheLobbysEdge", WaitingNear(VIOLET_CAUSE, Cast(2)) == 0 && WaitingNear(VIOLET_CAUSE, Cast(4)) == 1, CastInfo());
			PoseS(mo, 120, 736, 0);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("galleryImpOnTheGallery", CastLeft() == 0, CastInfo());
			Check("theWayBackStillWaits", Waiting(VIOLET_CAUSE) == 13, String.Format("%d", Waiting(VIOLET_CAUSE)));
			Pose(mo, 1060, -576, 250);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("fittingShop", WaitingIn(VIOLET_CAUSE, 560, -1168, 1072, -400) == 0, String.Format("%d", WaitingIn(VIOLET_CAUSE, 560, -1168, 1072, -400)));
			Pose(mo, 1700, -600, 180);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("dock", WaitingIn(VIOLET_CAUSE, 1088, -784, 1984, -464) == 0, String.Format("%d", WaitingIn(VIOLET_CAUSE, 1088, -784, 1984, -464)));
			Pose(mo, 3050, -1600, 90);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("roofs", WaitingIn(VIOLET_CAUSE, 2400, -1744, 3584, -1472) == 0, String.Format("%d", WaitingIn(VIOLET_CAUSE, 2400, -1744, 3584, -1472)));
			Pose(mo, 3500, -700, 90);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("yard", WaitingIn(VIOLET_CAUSE, 2880, -1344, 4416, -192) == 0, String.Format("%d", WaitingIn(VIOLET_CAUSE, 2880, -1344, 4416, -192)));
			Pose(mo, 2224, -1100, 90);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("street", WaitingIn(VIOLET_CAUSE, 2048, -700, 2400, -256) == 0, String.Format("%d", WaitingIn(VIOLET_CAUSE, 2048, -700, 2400, -256)));
			Check("allOfVioletsCompanyCame", Waiting(VIOLET_CAUSE) == 0, String.Format("%d", Waiting(VIOLET_CAUSE)));
			Done("map29Company");
		}
	}

	// --- 15: the whole morning's run ----------------------------------------------------------------------------------
	Vector2 homeAt, homeIn;
	bool exiting;
	void Run15(Actor mo)
	{
		let m = M();
		if (exiting) { Go(mo, homeIn, 100000); return; }
		if (S()) { mo.bDontThrust = true; Next(); }
		if (S() && Go(mo, (2300, -200))) Next();
		if (S() && Go(mo, (2288, -190))) Next();                         // up to the bench's back, from the street
		if (S() && Waited(3)) { PressUse(mo, 90); Next(); }
		if (S() && Waited(10)) { PressUse(mo, 90); Next(); }
		if (S()) { Check("runWaitBegins", m.waitFrom >= 0); Next(); }
		if (S() && m.morning) { Check("runMorning", Map29.MorningHasCome() && h.said == Map29.TURN_WORDS, h.said); Next(); }
		// down the street to the safe deposit, in by the wicket
		if (S() && Go(mo, (2200, -300))) Next();
		if (S() && Go(mo, (2200, -2560))) Next();
		if (S() && Go(mo, (2440, -2648))) Next();
		if (S() && Go(mo, SP(80, 232))) { Check("runInByTheWicket", mo.pos.x > SDX + 16 && abs(mo.pos.z) < 1, Where(mo)); Next(); }
		// the hall's gap, down into the well; its stair up to the lobby; the vault
		if (S() && Go(mo, SP(700, 320))) Next();
		if (S() && Go(mo, SP(860, 320))) Next();
		if (S() && Waited(35)) { Check("runDownIntoTheWell", abs(mo.pos.z + 192) < 1, Where(mo)); Next(); }
		if (S() && Go(mo, SP(992, 100))) Next();
		if (S() && Go(mo, SP(992, 464))) Next();
		if (S() && Go(mo, SP(1140, 464))) { Check("runUpToTheLobby", abs(mo.pos.z) < 1, Where(mo)); Next(); }
		if (S() && Go(mo, SP(1240, 320))) Next();
		if (S() && Go(mo, SP(1560, 320), 300)) { Check("runIntoTheVault", mo.pos.x > SDX + 1500, Where(mo)); Next(); }
		if (S() && Waited(3)) { PressUse(mo, 0); Next(); }
		if (S() && Waited(3)) { violet = h.carried; Check("runTookViolet", violet && violet.Colour() == 5, h.said); Next(); }
		if (S() && Go(mo, SP(1140, 320))) Next();
		// the one jump: from the lobby to the street (the lines are a later stage's)
		if (S()) { Info("the jump from the lobby to the street (the lines are not in yet)"); Pose(mo, 2224, -2400, 90); Next(); }
		if (S() && Go(mo, (2224, -330))) Next();
		if (S() && Go(mo, (2690, -320))) Next();
		if (S() && Go(mo, (2690, -128)))
		{
			Line l = h.FindLine(190);
			Check("brassFrameFound", l != null);
			if (!l) { Done("map29Run"); return; }
			homeAt = (l.v1.p + l.v2.p) / 2;
			Next();
		}
		if (S() && Go(mo, homeAt - (40, 0))) Next();
		if (S() && Waited(3)) { PressUse(mo, 0); Next(); }
		if (S() && Waited(5))
		{
			Check("runVioletInTheBrassFrame", violet && violet.frame && violet.frame.args[0] == 190 && !h.carried && h.wayOutBuilt, h.said);
			homeIn = homeAt + (120, 0);
			exiting = true;
			Next();
		}
	}
	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing() || CVar.GetCVar("ajar_autotest").GetInt() != 15 || finished) return;
		Check("runLevelEnds", exiting);
		Done("map29Run");
		CVar.FindCVar("ajar_autotest").SetInt(0);       // MAP29's next is MAP29: no test runs there twice
	}

	// --- 16: pictures --------------------------------------------------------------------------------------------------
	void Pictures16(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; h.keepAmbushers = true; mo.player.cheats |= CF_NOTARGET; Pose(mo, 2288, -156, 90); }
		if (tic == 72) PressUse(mo, 90);                                  // (1 at 70: from the bench at night)
		if (tic == 78) { PressUse(mo, 90); Info(String.Format("the wait from t=%d", m.waitFrom)); }
		// 2..6 at 120, 190, 265, 330, 400: the wait; the turn at 428. Each pose 35 tics or more before its shot: a frame
		// rendered between the two shows the way between them (the view's interpolation)
		if (tic == 405) Pose(mo, 2240, 420, 90, -6);                     // 7 at 445: door 4, the leaf, the night picture, the words
		if (tic == 520) Pose(mo, 2288, -60, 90);                         // 8 at 560: the gate down, the first wave coming
		if (tic == 562)
		{
			h.keepAmbushers = false;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		if (tic == 565) Pose(mo, 2224, -300, 270);                       // 9 at 600: the street by day
		if (tic == 605) PoseS(mo, 1060, 320, 0, -8);                     // 10 at 640: the lobby, the door open, 11.45
		if (tic == 645) Pose(mo, 2368, -40, 90, -24);                    // 11 at 680: the street clock
		if (tic == 685) PoseS(mo, 1100, 320, 0, -38);                    // 12 at 720: the lobby's clock
		if (tic == 725) Pose(mo, 2250, -2648, 0, -28);                   // 13 at 760: the safe deposit's clock
		if (tic == 765) PoseS(mo, 1200, 448, 0, 6);                      // 14 at 800: the time lock's plate
		if (tic == 805) Pose(mo, 2176, -112, 180, -6);                   // 15 at 840: the first-aid post
		if (tic == 845) Pose(mo, 1824, -560, 270, 24);                   // 16 at 880: the dock's consignment
		if (m && m.Waiting()) return;
		mo.vel = (0, 0, 0);
		if (tic == 900) Done("map29Pictures");
	}
}
