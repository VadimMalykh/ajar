// MAP29 "Second Fix", stage 0 (the ground: tools/map_secondfix.py): the checks. MAP=MAP29 MODE=n, n 10 or 11.
//   10 views: 24 places posed in turn, one each 70 tics (tools/smoke_MAP29_10.cfg shoots at 70 n)
//   12 more views, close ones (tools/smoke_MAP29_12.cfg): the stop's clock through the gate, the street's south end,
//      the clock over the strongroom door, the fitters' rack
//   11 walks: each walk poses the player (empty-handed or with a door in the hand, given by script), runs him through
//      its points and checks where he ends: every drop tried from below, every squeeze tried with a door in the hand
//      and without, the one-ground ways (street, dock, fitting shop, yard, roofs; the well and the lobby) walked both ways
//      with a door, the gate shut. Then AJARTEST map29Done=1 checks=n failed=k.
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

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (k >= 10 && k <= 12) && level.mapname ~== "MAP29"; }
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
			if (mode == 10) Views(); else if (mode == 12) Close(); else Walks();
		}
		if (mode == 10 || mode == 12)
		{
			int n = (tic - 1) / 70;
			if (n < vx.Size() && (tic - 1) % 70 == 0) Pose(mo, vx[n], vy[n], va[n], vp[n]);
			if (n < vx.Size()) { mo.vel = (0, 0, 0); mo.pitch = vp[n]; }
			return;
		}
		Walk(mo);
	}
}
