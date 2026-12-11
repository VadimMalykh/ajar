// The parts lab's tests (map PARTS: tools/map_parts.py, built by tools/classic.py; PLAN.md, "MAP27's parts in the maps
// 11 to 20"). MAP=PARTS MODE=n TIMEOUT=900 tools/smoke.sh <dir>
//   1  on foot from the start into every part, by real movement (the player's own forward key, at a run), each walk
//      from the start: through the corridor, the doorway and its neck, the part's mouth, on to its find (picked up:
//      the item gone from its place, his health or shells up; his health is put to 20 first, so that a medikit is
//      taken), the store to a point deep in its north aisle (it has no find)
//   2  views (tools/smoke_PARTS_2.cfg takes the screenshots, one at 50 + 70 n): per part MAP27's MODE 9 eye points
//      (map27test.zs Views27: 78, 79 the canteen; 20 (and 21, the same eye AFTER) the gallery; 80, 81 the cistern; 99,
//      100 the waiting hall; 94 to 96 the museum's way; 104 to 110 the store; 90 to 93 the trials hall) moved to the
//      lab; each doorway's plate from the corridor; each part from its doorway looking in; each find's place; each
//      closed mouth; the trials hall's east wall (the gate's row and the burst wall, plain)
// The layout (tools/map_parts.py AT, CORRIDOR): a part is MAP10 + its offset; the corridor x -128..2992, y 32..160.

class PartsTest : EventHandler
{
	const RUNKEY = 0x3200;
	int tic, cur, tt, checks, fails, mode;
	bool finished;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "PARTS"; }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	// --- the layout (tools/map_parts.py) ------------------------------------------------------------------------------
	// the parts by piece number (ORDER): 1 the cistern, 2 the trials hall, 3 the gallery, 4 the store, 5 the waiting hall
	Vector2 Off(int n)
	{
		static const int ox[] = { 0, 1600, -384, 512, 1024, 4288 };
		static const int oy[] = { 0, -896, -768, 384, -704, 1216 };
		return (ox[n], oy[n]);
	}
	Vector2 W(int n, double x, double y) { return (x, y) + Off(n); }      // MAP10's (x, y) of part n, here
	string PartName(int n)
	{
		static const string s[] = { "the corridor", "the cistern", "the trials hall", "the gallery", "the store", "the waiting hall" };
		return s[n];
	}
	int PieceAt(Vector2 p) { return level.PointInSector(p).GetUDMFInt('user_piece'); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Where(Actor a)
	{
		if (!a) return "gone";
		int n = PieceAt(a.pos.xy);
		return String.Format("%s (%.0f,%.0f,%.0f) facing %.0f, sector %d", PartName(n), a.pos.x, a.pos.y, a.pos.z, a.angle, a.CurSector.Index());
	}
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		pathX.Clear(); pathY.Clear(); pathI = 0;
		Keys();
	}
	const SX = -64; const SY = 96;        // the start (map_parts.START), facing east
	string Near80(Actor mo)
	{
		string s = "";
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a != mo && (a.pos.xy - mo.pos.xy).Length() < 80) s = s .. String.Format("%s at (%.0f,%.0f,%.0f)%s; ", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.bSolid ? " solid" : "");
		return s;
	}

	// --- the player's controls: a path at a run ----------------------------------------------------------------------
	int fwd;
	Vector2 walkGoal;
	bool walking;
	Array<double> pathX, pathY;
	int pathI;
	void Keys(int f = 0) { fwd = f; }
	void Path(string pts)
	{
		pathX.Clear(); pathY.Clear(); pathI = 0;
		Array<string> p;
		pts.Split(p, ";");
		for (int i = 0; i < p.Size(); i++)
		{
			Array<string> xy;
			p[i].Split(xy, ",");
			if (xy.Size() < 2) continue;
			pathX.Push(xy[0].ToDouble()); pathY.Push(xy[1].ToDouble());
		}
		walking = false;
	}
	void PathTick()
	{
		if (walking || pathI >= pathX.Size()) return;
		walkGoal = (pathX[pathI], pathY[pathI]);
		walking = true;
		pathI++;
	}
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 12) { walking = false; Keys(); mo.vel.x = 0; mo.vel.y = 0; }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = RUNKEY; }
		}
		if (!fwd) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}

	// === MODE 1: the walks ============================================================================================
	// a walk from the start along pts (the lab's coordinates) into part n, to `to`, where he is to stand after t tics;
	// `find`: the item standing there, to be picked up on the way in
	Actor item;
	int healthWas, shellsWas;
	void Walk(Actor mo, int n, string name, string pts, int t, Vector2 to, class<Actor> find = null)
	{
		if (At())
		{
			Pose(mo, SX, SY, 0);
			mo.A_SetHealth(20);
			healthWas = mo.health;
			shellsWas = mo.CountInv("Shell");
			item = null;
			if (find)
			{
				let ti = ThinkerIterator.Create(find);
				Actor a;
				while (a = Actor(ti.Next())) if ((a.pos.xy - to).Length() < 1) item = a;
				Check(name .. "FindStands", item != null, String.Format("a %s at (%.0f,%.0f)", find.GetClassName(), to.x, to.y));
			}
			Path(pts .. String.Format(";%.0f,%.0f", to.x, to.y));
		}
		if (Seg(t) && tt == t - 1)
		{
			bool there = (mo.pos.xy - to).Length() < 24 && PieceAt(mo.pos.xy) == n;
			Check(name, there, Where(mo) .. String.Format("; wanted (%.0f,%.0f) in %s", to.x, to.y, PartName(n)) .. (there ? "" : "; near: " .. Near80(mo)));
			if (find)
			{
				bool gone = !item || item.bInvisible || item.bNoSector;     // (a taken pickup is destroyed: the pointer reads null)
				string got = String.Format("health %d (was %d), shells %d (was %d)", mo.health, healthWas, mo.CountInv("Shell"), shellsWas);
				Check(name .. "PickedUp", gone && (mo.health > healthWas || mo.CountInv("Shell") > shellsWas), got);
			}
			Keys(); walking = false; pathX.Clear(); pathY.Clear(); pathI = 0;
		}
	}
	void Walks(Actor mo)
	{
		// the cistern: up the neck's steps onto the walk, down into the pool, north through door 140 into 139, west
		// along its top and down its passage to the nook; up 121 and 122 to the find (id's megasphere's place)
		Walk(mo, 1, "walkIntoTheCisternToItsFind",
			"116,96;116,330;200,520;300,800;96,1060;96,1250;-158,1250;-158,990;-224,990;-224,470", 900,
			W(1, -1824, 1248), "Medikit");
		// the trials hall: down the long neck, the hall's north-west corridor, the hall; north round the booths' block
		// into 84, onto the steps 90, 91, 92, through door 94 into closet 93 (id's blue card's place)
		Walk(mo, 2, "walkIntoTheTrialsHallToItsFind",
			"160,96;160,-900;160,-1050;500,-1050;600,-600;600,-200;990,-200;990,-272;990,-304;990,-350;1056,-350;1056,-388", 800,
			W(2, 1440, 352), "ShellBox");
		// the gallery: up its length, west through mouth 46 into the canteen, round to the west of block 25 (id's
		// shells at its foot)
		Walk(mo, 3, "walkIntoTheGalleryToTheCanteensFind",
			"1056,96;1056,300;1056,1500;860,1500;700,1500;700,1900;380,2080", 800,
			W(3, -160, 1888), "ShellBox");
		// the store: up its neck, north along the west aisle, east along the north aisle (no find: the fitters' bays)
		Walk(mo, 4, "walkIntoTheStoreToItsNorthAisle",
			"1568,96;1568,800;1568,1300", 600,
			W(4, 1280, 1952));
		// the waiting hall: east along the corridor, through doorway 3, across the octagon, up the steps 164 to 166 into
		// the museum's hall 58, east to room 70, through door 72 into closet 71 (id's berserk's place)
		Walk(mo, 5, "walkIntoTheWaitingHallToTheMuseumsFind",
			"2900,96;3100,96;3600,96;4150,96;4250,96;4600,60;5000,60;5600,96;5760,192", 900,
			W(5, 1680, -1024), "Medikit");
		if (At()) { Console.Printf("AJARTEST partsWalkDone=1 checks=%d failed=%d", checks, fails); finished = true; }
	}

	// === MODE 2: views ================================================================================================
	void V(Actor mo, int n, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n - 1) Console.MidPrint(smallfont, "");
		if (tic == 20 + 70 * n) { Pose(mo, p.x, p.y, ang, pitch); Info(String.Format("view %d: %s; %s", n, what, Where(mo))); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - p).Length() < 1, Where(mo));
	}
	const NVIEWS = 47;
	void Views(Actor mo)
	{
		V(mo, 0, (SX, SY), 0, "the start: the corridor east");
		// MAP27's MODE 9 eye points, moved here
		V(mo, 1, W(3, 220, 1490), 128, "MAP27 78: the canteen from the mouth's leg");
		V(mo, 2, W(3, 0, 1560), 90, "MAP27 79: block 25, a plain pier");
		V(mo, 3, W(3, 544, 1000), 270, "MAP27 20 (21 the same eye AFTER): the gallery, south toward its mouth");
		V(mo, 4, W(1, -1320, 1520), 330, "MAP27 80: the cistern's walk, the pump set");
		V(mo, 5, W(1, -1240, 1590), 130, "MAP27 81: the pool's piers, their depth marks");
		V(mo, 6, W(5, -600, -560), 115, "MAP27 99: the waiting hall, its north wall");
		V(mo, 7, W(5, -560, -900), 143, "MAP27 100: a palm under a lit square", -10);
		V(mo, 8, W(5, 300, -1350), 235, "MAP27 94: the lobby (60), its display case");
		V(mo, 9, W(5, 800, -1600), 180, "MAP27 95: the cross hall's west arm, its benches");
		V(mo, 10, W(5, 1660, -1280), 0, "MAP27 96: room 70's columns and their plate");
		V(mo, 11, W(4, 1280, 1952), 90, "MAP27 104: straight into bay 5 from 160 away");
		V(mo, 12, W(4, 1800, 2040), 168, "MAP27 105: the north row of bays from its east end, at a slant");
		V(mo, 13, W(4, 1780, 1130), 140, "MAP27 106: a free-standing block's bays 31 and 32 from the south-east");
		V(mo, 14, W(4, 1210, 2050), 200, "MAP27 107: the hall's north aisle, its things");
		V(mo, 15, W(4, 1180, 2070), 40, "MAP27 108: bay 5's bench from the hall at a slant, close", 12);
		V(mo, 16, W(4, 1280, 2116), 90, "MAP27 109: inside bay 5's mouth before its bench", 30);
		V(mo, 17, W(4, 1572, 1523), 120, "MAP27 110: bay 25 from 30 degrees off its axis, 200 out", 8);
		V(mo, 18, W(2, 1400, -560), 270, "MAP27 90: the trials hall, its instruments along the south wall");
		V(mo, 19, W(2, 1408, -400), 90, "MAP27 91: booths A and B from the hall's south");
		V(mo, 20, W(2, 1216, 250), 90, "MAP27 92: booth A, close", -12);
		V(mo, 21, W(2, 1600, 250), 90, "MAP27 93: booth B, close", -12);
		// each part from its doorway, looking in
		V(mo, 22, (116, 200), 90, "the cistern from its neck's first step");
		V(mo, 23, (160, -880), 270, "the trials hall from its neck, at the mouth");
		V(mo, 24, (1056, 200), 90, "the gallery from its neck");
		V(mo, 25, (1568, 700), 90, "the store from its neck, at the mouth");
		V(mo, 26, (2960, 96), 0, "the waiting hall through doorway 3, from the corridor's end");
		// each doorway's plate, from the corridor
		V(mo, 27, (116, 48), 90, "the corridor: CISTERN over its doorway", -8);
		V(mo, 28, (160, 144), 270, "the corridor: TRIALS HALL over its doorway", -8);
		V(mo, 29, (1056, 48), 90, "the corridor: GALLERY over its doorway", -8);
		V(mo, 30, (1568, 48), 90, "the corridor: FITTERS over its doorway", -8);
		V(mo, 31, (2800, 96), 0, "the corridor's end: WAITING HALL over doorway 3", -8);
		// each find's place
		V(mo, 32, W(1, -1824, 1416), 270, "the cistern's nook: the find on 122 (id's megasphere's place)", 12);
		V(mo, 33, W(2, 1440, 434), 270, "closet 93 from the steps: the find (id's blue card's place)", 15);
		V(mo, 34, W(5, 1412, -1024), 0, "closet 71 through door 72: the find (id's berserk's place)", 5);
		V(mo, 35, W(3, -212, 1716), 60, "the canteen: the find at block 25's west foot (id's shells' place)", 10);
		// each closed mouth (MAP27's other ways out of the part: the room's own wall)
		V(mo, 36, W(5, -608, -456), 90, "the waiting hall's north mouth (id's line 60), closed");
		V(mo, 37, W(5, -1080, -608), 180, "the waiting hall's west mouth to the pump room (id's line 546), closed");
		V(mo, 38, W(5, -672, -1272), 270, "the waiting hall's south mouth (id's line 749), closed");
		V(mo, 39, W(5, 536, -872), 126.87, "the museum's hall's slanting mouth (id's line 521), closed");
		V(mo, 40, W(5, 136, -1504), 180, "the lobby's west mouth to the lift (id's line 594), closed");
		V(mo, 41, W(4, 1736, 1600), 0, "the store's alcove 31's east mouth (id's line 280), closed");
		V(mo, 42, W(4, 1736, 1344), 0, "the store's bay 33's east mouth (id's line 374), closed");
		V(mo, 43, W(3, 584, 704), 180, "the gallery's west mouth (id's line 187), closed");
		V(mo, 44, W(3, 544, 1208), 90, "the gallery's north mouth, doorway 1's yard side (id's line 213), closed");
		V(mo, 45, W(3, -122, 1888), 180, "the canteen's west mouth (id's line 818), closed");
		V(mo, 46, W(2, 1684, -132), 0, "the trials hall's east wall: the gate's row and the burst wall, plain");
		if (tic == 20 + 70 * NVIEWS) { Console.Printf("AJARTEST partsViewsDone=1 checks=%d failed=%d", checks, fails); finished = true; }
	}

	// --- the tic ------------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			Info("start " .. Where(mo));
			Check("startInTheCorridor", PieceAt(mo.pos.xy) == 0 && (mo.pos.xy - (SX, SY)).Length() < 1, Where(mo));
		}
		cur = 2;
		if (mode == 1) Walks(mo);
		else if (mode == 2) Views(mo);
		PathTick();
		Drive(mo);
	}
}
