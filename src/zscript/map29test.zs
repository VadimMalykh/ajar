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
//      before. Since 2026-12-11 (Vadim's fourth play) the three beats too: beat 1 (12) at the taking, beat 2 (14) by
//      its near once he is out of the vault, beat 3 (4) twelve seconds after it; each armed and each come, by tic
//      (WatchBeats), and all 48 seen to come. AJARTEST map29Company=1 checks=n failed=k.
//   15 the whole morning's run, by real movement and USE, the three lines hung by script at the start: from the start
//      to the bench, the wait, down the street to the safe deposit, the wicket, the hall's drop, the well's stair, the
//      lobby, the vault, VIOLET taken; back through the three lines (105, 102, 104) to the shop, the dock and the
//      street, up the street to the night room, VIOLET into the brass frame, through it: the level ends; on the way the
//      three beats of VIOLET's company (2026-12-11) as in 14. AJARTEST map29Run=1 checks=n failed=k (written as the
//      level ends).
//   16 pictures (tools/smoke_MAP29_16.cfg shoots at the tics in SHOTS): from the bench at night, five moments of the
//      wait, the turn at door 4, the gate down with the first wave, the street by day, the lobby at 11.45, the three
//      clocks close, the time lock's plate, the first-aid post, the dock's consignment.
// Stage 2 (the night's work: the door puzzle, fitter.zs's rules in this level's places):
//    1 the level played, by real movement and real USE: the works order read, the three blanks taken from the shop's
//      rack, cut at their patterns and hung in their bays (BLANK I by the roofs and the lantern into the gallery, the
//      others through the lines made), the bench and the wait, by the lines to the vault, VIOLET carried back through
//      the three lines and up the street into the brass frame, the level ends. The company is kept (keepAmbushers):
//      the player is god and no target, and each monster is killed by the test the moment it comes (Safe: counted).
//      AJARTEST map29Played=1 checks=n failed=k (written as the level ends).
//    2 a recovery: BLANK I carried uncut into the hall, the well and the lobby, left on stand 301; out with empty hands
//      by the service stair and the wicket; then the solver's way: BLANK II cut at 150 into 104, BLANK III at 152 into
//      102, the bench, VIOLET into 105, BLANK I off the stand through it to the night room, by the roofs again, cut at
//      151, swapped into 105 for VIOLET, VIOLET out by the lines. AJARTEST map29Recovery=1 checks=n failed=k.
//    3 the rules in this level's places (posed, real USE presses): each pattern's words, nothing hangs on it (VIOLET, a
//      cut blank); an uncut blank not cut in a bay; the stands take an uncut blank, a cut one and VIOLET; each bay takes
//      VIOLET and its own door and refuses the others with its words; the works order's words. AJARTEST map29Rules=1.
//    4 pictures of the night's work (tools/smoke_MAP29_4.cfg: one at 70 n): the shop's rack, sheet and pattern; the
//      gallery's pattern and bay; the hall's from the gallery's gap, and its pattern beside BLUE's bay; the lobby's bay
//      and rack; each line hung from both sides; the first-aid post; the piers; the stop's clock at night and after the
//      morning.
// After the first play (2026-12-10, his notes on the time lock, the store's windows, the exchange's, the yard's path,
// the hall's pattern out of sight and the drops that say nothing):
//    5 pictures at night (tools/smoke_MAP29_5.cfg: one at 70 n): the lobby as he stood in it (the plate, the strongroom
//      door, the clock); the plate close; the lobby again with the strongroom door's words on the screen (real USE,
//      checked); the store's front straight on (north run, south run) and at a slant of 40 degrees; the exchange's
//      front straight on and wider with the porch; the yard looking south, east and north; the hall as one lands from
//      the gallery's gap, before BLUE's bay, and looking west; the three drops' notices as one comes to each, and the
//      hall's gap from the lobby (the notice's back). AJARTEST map29Pictures5=1.
// After the second play (2026-12-10: the bench not found, the sky over the fronts, the painted night in door 4):
//   17 the seat: he begins on the gate's bench (on its seat, angle 90, eyes at SIT_VH over it); a save and a load at once
//      (the cfg); the forward key held three tics (the cfg) stands him up over STAND_TICS, before the bench; a real walk
//      away; back, the wait by real USE at its front: he sits on it turned to the gate; a save and a load in the wait;
//      the morning stands him up. AJARTEST map29Seat=1 checks=n failed=k.
//   18 the porch's bench: its wait by real USE (it asks, it seats him facing the street), a save and a load in it, the
//      morning (he stands on the porch); he stays there, a target (god): each wave of the turn's company tracked, when
//      all of it is THEN (through the doorway) and when each first has him in sight or within 512. Run on skill 2 and
//      3 (EXTRA="+skill 3"). AJARTEST map29Porch=1 checks=n failed=k.
//   19 the turn's doorway: shut at night (its shutter, a real walk against it), open in the turn's tic; through it to
//      NOW and back by real movement, empty-handed and with a door; NOW's square closed (runs to its edges in sixteen
//      directions from its middle, along the bus both ways and on past its ends, into the pockets past its ends, along
//      the strip behind it and round its ends); no pick-up, no frame but the doorway's. AJARTEST map29Doorway=1.
//   20, 21 pictures (tools/smoke_MAP29_20.cfg, _21.cfg; the shots' tics at Pictures20, Pictures21).
// The second version (2026-12-11: the building site and the call office, the light well, NOW's kiosk: three secrets):
//   23 the site and the call office by real movement and USE: the hoarding's squeeze (a door refused both ways, empty
//      hands in and out), BLANK IV taken, hung in the site frame (the words; a Stray door open onto the call office,
//      the pool it alone), through it (the secret, the prizes taken), the Stray door gone at 175 tics, the front door
//      by USE from inside, out on the porch, shut by itself, nothing from the street. AJARTEST map29Site=1.
//   24 the light well: the armour seen through the bars from the stair's foot, the gate refuses from there; over the
//      kerb from the roof, the drop unharmed (no god), the secret, the prizes; the gate from inside, open for good, out
//      to the stair's foot. AJARTEST map29Well=1.
//   25 NOW's kiosk after the turn (through door 4, in by the shutter's gap, the megasphere, the secret, back THEN by
//      door 4); then the well and the call office: three found of three; no monster of the company in the kiosk.
//      AJARTEST map29Kiosk=1.
//   26 pictures (tools/smoke_MAP29_26.cfg: one every 40 tics; the list at Pictures26).
// The way in told by things, the works order, small mends (2026-12-11):
//   27 pictures (tools/smoke_MAP29_27.cfg: one every 40 tics; the list at Pictures27): the three boards of the fitters'
//      trail, the plank walk both ways, the works order from 48 away, the hoarding's scaffold board at a slant, the
//      light well from its kerb; by day the square's lamps and a street lamp close. Mode 13 checks now that no lamp
//      THEN is lit after the morning (noLampLitByDay); modes 1 and 3 that the works order's words tell where each door
//      is cut and hung and the way in.
// After the third play (2026-12-11: shut in the call office; the old bus NOW a flat face closed by livery walls):
//   28 the call office's front door, his way, by real movement and USE: in by the Stray door, USE from inside opens it,
//      out to the porch, back in while it stands open, it shuts behind him, USE from inside opens it again (the line
//      is repeatable: it was spent after one use and shut him in), out, it shuts, from the street nothing.
//      AJARTEST map29CallDoor=1 checks=n failed=k.
//   29 pictures of NOW's free-standing bus (tools/smoke_MAP29_29.cfg: one every 40 tics; the list at Pictures29).
// After the fourth play (2026-12-11: NOW's fence close behind the bus; bus 10's doors by day; VIOLET's ambush too small):
//   19 walks into NOW's lane too (Lane: both ends, its north wall, back to door 4 and THEN), runs at its walls; 29 eight
//   pictures of the lane more (his spot first); 30 six by day more: doors 1 to 3 (his spot first), the plates beside the
//   doors, the shelter's sheet; 14 and 15 the three beats of VIOLET's company.
// The houses over the square (2026-12-11, his note "still not fixed - sky overlaps the buildings"):
//   30, 31 pictures from where he can stand in the square, the pockets, behind the bus, the forecourt and the street:
//      30 by day (34 views), 31 at night (4 of them) (tools/smoke_MAP29_30.cfg, _31.cfg; the list at HouseViews).
//      AJARTEST map29Pictures30=1, map29Pictures31=1.
// The safe deposit's points are MAP01's coordinates + SD (2496, -2880), as map_secondfix.SD.

class Map29Test : EventHandler
{
	const SDX = 2496;
	const SDY = -2880;
	const RUNKEY = 0x3200;
	// the strongroom door's words while the time lock holds it (map29.zs Map29.LOCK_WORDS), as the player reads them
	const LOCK_SAYS = "The time lock is set for a quarter to twelve in the morning.\nIt is ten to midnight. There is a bench on the porch.";
	const BENCH_ASKS = "Sit, and wait for the morning?\nUSE again to wait.";
	const SHEET_TIME = "The time lock opens at 11.45 in the morning.";
	// the works order's words (2026-12-11): each door where it is cut and where hung, as the PUZZLE has them (patterns
	// 150 the shop's, 152 the gallery's BLUE, 151 the hall's RED; bays 104 the gallery's, 102 the hall's, 105 the
	// lobby's), and the way in
	const SHEET_PLAIN = "Plain: cut in the shop, hung in the gallery.";
	const SHEET_BLUE = "Blue: cut in the gallery, hung in the hall.";
	const SHEET_RED = "Red: cut in the hall, hung in the lobby.";
	const SHEET_WAY_IN = "Doors go in by the roof lantern.";
	int tic, checks, fails;
	bool finished;
	AjarHandler h;
	AjarDoor door;

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return ((k >= 10 && k <= 31) || (k >= 1 && k <= 5)) && level.mapname ~== "MAP29"; }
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
		V(2288, -150, 90);                  // 1  the start: sitting on the gate's bench, facing the gate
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
		if (tic > 1 && !here) SaveLoaded();
		here = true;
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
		if (mode == 1) Play1(mo);
		else if (mode == 2) Recovery2(mo);
		else if (mode == 3) Rules3(mo);
		else if (mode == 4) Pictures4(mo);
		else if (mode == 5) Pictures5(mo);
		else if (mode == 13) Morning13(mo);
		else if (mode == 14) Company14(mo);
		else if (mode == 15) Run15(mo);
		else if (mode == 16) Pictures16(mo);
		else if (mode == 17 || mode == 22) Seat17(mo, mode == 22);
		else if (mode == 18) Porch18(mo);
		else if (mode == 19) Doorway19(mo);
		else if (mode == 20) Pictures20(mo);
		else if (mode == 21) Pictures21(mo);
		else if (mode == 23) Site23(mo);
		else if (mode == 24) Well24(mo);
		else if (mode == 25) Kiosk25(mo);
		else if (mode == 26) Pictures26(mo);
		else if (mode == 27) Pictures27(mo);
		else if (mode == 28) CallDoor28(mo);
		else if (mode == 29) Pictures29(mo);
		else if (mode == 30 || mode == 31) PicturesHouses(mo, mode == 30);
	}
	// a save loaded (modes 17, 18: the cfg saves and loads): what stood at the load. (A transient field is not in the
	// save: after a load it is false again. WorldLoaded is not seen with the save's handler.)
	int loaded;
	bool loadSeated, loadWaiting;
	double loadEye;
	transient bool here;
	void SaveLoaded()
	{
		loaded++;
		let m = M();
		let mo = players[consoleplayer].mo;
		loadSeated = m && m.seat && mo && (mo.pos.xy - m.seat.pos.xy).Length() < 1;
		loadWaiting = m && m.Waiting();
		loadEye = mo ? mo.player.viewheight : -1;
		Info(String.Format("a save loaded at t=%d (test tic %d): seated %d, waiting %d, eye %.1f", level.maptime, tic, loadSeated, loadWaiting, loadEye));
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
		while (a = AjarAmbush(it.Next())) if (a.args[0] == cause && (after < 0 || a.args[2] == after) && !TownCompany(a)) n++;
		return n;
	}
	// the day's companies of the third version's new places (the turn's cause, their place in args[4]: map29town.zs,
	// mode 48 of map29towntest.zs) are not door 4's company
	static bool TownCompany(AjarAmbush a) { return a.args[0] == 69 && a.args[4] != 0; }
	// the picture house's audience comes at the turn, unseen, into its seats (Map29Town.SEATED): not door 4's either
	static bool InThePictureHouse(Actor a) { return a.pos.x >= 1104 && a.pos.x <= 2048 && a.pos.y >= -3584 && a.pos.y <= -3104; }
	int WaitingIn(int cause, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
			if (a.args[0] == cause && !TownCompany(a) && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}
	int WaitingNear(int cause, Vector2 p) { return WaitingIn(cause, p.x - 2, p.y - 2, p.x + 2, p.y + 2); }
	// every monster in the level, alive or dead (none is placed: each came as an ambusher), but the picture house's audience
	int Monsters()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && !InThePictureHouse(a)) n++;
		return n;
	}
	// (THEN: NOW's square has its own lamps, lit for good)
	int Count(class<Actor> cls)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.y < Map29.NOW_Y) n++;
		return n;
	}
	// the lamps THEN still lit (2026-12-11, after the morning none): Doom's Column; a lamp put out that still shows
	// its lit glass (Map29LampOut without AjarLampUnlit, or bright); the light well's bulkhead lit, its pool shown
	int LitBulkheads()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Map29Bulkhead");
		Map29Bulkhead b;
		while (b = Map29Bulkhead(it.Next())) if (b.lit || b.InStateSequence(b.CurState, b.SpawnState)) n++;
		return n;
	}
	int LitLampsThen()
	{
		int n = Count("Column") + LitBulkheads();
		int unlit = Translation.GetID('AjarLampUnlit');
		let it = ThinkerIterator.Create("Map29LampOut");
		Actor a;
		while (a = Actor(it.Next())) if (a.pos.y < Map29.NOW_Y && (a.Translation != unlit || a.bBright)) n++;
		it = ThinkerIterator.Create("Map29Pool");
		while (a = Actor(it.Next())) if (!a.bInvisible) n++;
		return n;
	}
	string LitLampsInfo()
	{
		return String.Format("%d lit: %d columns, %d bulkheads; %d put out", LitLampsThen(), Count("Column"), LitBulkheads(), Count("Map29LampOut"));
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
		if (m && m.turnAt >= 0) Track(mo);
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
			// (the bulkheads: the light well's and, since the third version's stage 2, the back lane's on its bracket)
			Check("lampsLit", lampsAtNight > 0 && lampsAtNight + LitBulkheads() == m.lamps.Size() && LitBulkheads() == 2 && Count("Map29LampOut") == 0, String.Format("%d lamps and %d bulkheads of %d", lampsAtNight, LitBulkheads(), m.lamps.Size()));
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
		if (S()) { Check("timeLockSays", h.said == LOCK_SAYS, h.said); Next(); }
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
			if (t == 20) pushFrom = mo.pos.xy;
			if (t >= 20 && t < 60) Push(mo);
			if (t == 45) Check("seatedForTheWait", SeatedOn(mo, m.gateBench), Eye(mo));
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
				Check("lampsGoingOut", m.lampsOut > 0 && m.lampsOut < m.lamps.Size(), String.Format("%d of %d", m.lampsOut, m.lamps.Size()));
			}
			if (t == 349) Check("stillWaitingAt349", !m.morning && Monsters() == 0 && (mo.player.cheats & CF_TOTALLYFROZEN) && !m.DoorwayOpen());
			if (m.morning) Next();
		}
		if (S())
		{
			Check("theMorningHasCome", Map29.MorningHasCome() && level.maptime - waitAt == Map29.WAIT, String.Format("at %d", level.maptime - waitAt));
			Check("threeClocksAt1145", ClocksAt(11 * 60 + 45) == 3, ClockInfo());
			Check("dayLightOutdoors", OutdoorNotAt(Map29.DAY) == 0 && m.outdoor.Size() > 100, String.Format("%d of %d not at %d", OutdoorNotAt(Map29.DAY), m.outdoor.Size(), Map29.DAY));
			Check("daySky", SkyName() ~== "AJ22SKY", SkyName());
			Check("lampsOut", Count("Column") == 0 && Count("Map29LampOut") == lampsAtNight);
			Check("noLampLitByDay", LitLampsThen() == 0 && Count("Map29LampOut") > 0, LitLampsInfo());
			Check("blindsUp", m.blinds.Size() == 5 && m.blindsUp == 5, String.Format("%d of %d", m.blindsUp, m.blinds.Size()));
			Check("theTurnSaid", h.said == Map29.TURN_WORDS, h.said);
			Check("leafInDoor4", m.leaf && !m.leaf.bInvisible);
			Check("doorwayOpenAtTheTurn", m.DoorwayOpen());
			Check("freeAgain", !(mo.player.cheats & CF_TOTALLYFROZEN));
			Check("peaceMusic", m.piece == Map29.PEACE && (musplaying.name == "" || musplaying.name ~== Map29.PEACE), m.piece .. ", playing " .. musplaying.name);
			Check("gateStillShut", GateBlocks());
			Next();
		}
		if (S() && TurnAge() >= 20) { Check("standsAtTheMorning", OnHisFeetBy(mo, m.gateBench), Eye(mo)); Next(); }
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
			// (as the first wave: one whose spot NOW another stands on comes once it is clear; all of them: wave2ThroughTheDoorway)
			Check("wave2", Waiting(TURN, 0) + Waiting(TURN, 18) + Monsters() == expect[0] + expect[1] && Monsters() >= expect[0] + expect[1] - 2,
				String.Format("%d waiting, %d monsters", Waiting(TURN, 0) + Waiting(TURN, 18), Monsters()));
			Check("wave3NotYet", Waiting(TURN, 43) == expect[2]);
			Next();
		}
		if (S() && TurnAge() >= 1565) { Check("wave3Waits", Waiting(TURN, 43) == expect[2]); Next(); }
		if (S() && TurnAge() >= 1680)
		{
			// (as the first wave: one whose spot NOW another stands on comes once it is clear; all of them: wave3ThroughTheDoorway)
			int before = expect[0] + expect[1];
			Check("wave3", Waiting(TURN, 43) + Monsters() - before == expect[2] && Monsters() >= before + expect[2] - 2,
				String.Format("%d waiting, %d monsters", Waiting(TURN, 43), Monsters()));
			Next();
		}
		if (S() && ((AllThen() && LeftNow() == 0) || TurnAge() >= LAST_WAVE + 35 * 60)) { WavesThrough(false); Done("map29Morning"); }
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
	// The three beats added on Vadim's fourth play (2026-12-11: "Obviously ambush on take violet door should be much
	// bigger"): map_secondfix TAKEN (beat 1, at the taking), OUT (beat 2, near: as he comes out toward the hall), LATER
	// (beat 3, the same near and LATER_AFTER seconds more). Their spots, MAP01's coordinates + SD
	static const double B1X[] = { 1104, 1232, 1064, 1240, 1240, 1080, 816, 912, 816, 904, 816, 900 };
	static const double B1Y[] = { 536, 536, 120, 120, 470, 330, 64, 64, 560, 576, 470, 300 };
	static const double B2X[] = { 120, 230, 560, 680, 340, 140, 260, 440, 680, 380, 200, 470, 660, 300 };
	static const double B2Y[] = { 664, 664, 664, 664, 664, 460, 560, 520, 520, 400, 300, 190, 290, 160 };
	static const double B3X[] = { 520, 620, 720, 100 };
	static const double B3Y[] = { 596, 596, 590, 128 };
	const LATER_AFTER = 12;
	int BeatSize(int b) { return b == 1 ? 12 : b == 2 ? 14 : 4; }
	Vector2 Beat(int b, int k) { return b == 1 ? SP(B1X[k], B1Y[k]) : b == 2 ? SP(B2X[k], B2Y[k]) : SP(B3X[k], B3Y[k]); }
	int BeatLeft(int b) { int n = 0; for (int k = 0; k < BeatSize(b); k++) n += WaitingNear(VIOLET_CAUSE, Beat(b, k)); return n; }
	// when each of the beats' ambushers was armed (its cause and its near met) and when it came (its AjarAmbush gone: in
	// a test it comes and is taken away at once), by tic; -1 not yet. Watched every tic in modes 14 and 15
	int beatArmed[30], beatCame[30];
	int takenAt, outOfTheVaultAt;
	bool beatsWatched;
	int BI(int b, int k) { return b == 1 ? k : b == 2 ? 12 + k : 26 + k; }
	void WatchBeats(Actor mo)
	{
		if (!beatsWatched) { for (int i = 0; i < 30; i++) { beatArmed[i] = -1; beatCame[i] = -1; } takenAt = -1; outOfTheVaultAt = -1; beatsWatched = true; }
		if (takenAt >= 0 && outOfTheVaultAt < 0 && mo.pos.x < SDX + 1300) outOfTheVaultAt = level.maptime;
		for (int b = 1; b <= 3; b++)
			for (int k = 0; k < BeatSize(b); k++)
			{
				int i = BI(b, k);
				if (beatCame[i] >= 0) continue;
				AjarAmbush found = null;
				let it = ThinkerIterator.Create("AjarAmbush");
				AjarAmbush a;
				Vector2 p = Beat(b, k);
				while (a = AjarAmbush(it.Next()))
					if (a.args[0] == VIOLET_CAUSE && abs(a.pos.x - p.x) <= 2 && abs(a.pos.y - p.y) <= 2) { found = a; break; }
				if (!found) { beatCame[i] = level.maptime; continue; }
				if (found.armed && beatArmed[i] < 0) beatArmed[i] = level.maptime;
			}
	}
	string BeatInfo(int b)
	{
		string s = "";
		for (int k = 0; k < BeatSize(b); k++)
		{
			int i = BI(b, k);
			s = s .. String.Format("%s%d:%d/%d", s != "" ? " " : "", k, beatArmed[i] >= 0 && takenAt >= 0 ? beatArmed[i] - takenAt : -1,
				beatCame[i] >= 0 && takenAt >= 0 ? beatCame[i] - takenAt : -1);
		}
		return String.Format("beat %d (armed/came, tics after the taking): ", b) .. s;
	}
	// beat 1: all came within 60 tics of the taking (20..45: AjarHandler.AmbushTick), none armed before it
	bool Beat1Right()
	{
		for (int k = 0; k < 12; k++) { int i = BI(1, k); if (beatCame[i] < takenAt || beatCame[i] > takenAt + 60) return false; }
		return true;
	}
	// beat 2: each armed once he was out of the vault (never at VIOLET's place), each came
	bool Beat2Right()
	{
		for (int k = 0; k < 14; k++) { int i = BI(2, k); if (beatArmed[i] < 0 || outOfTheVaultAt < 0 || beatArmed[i] < outOfTheVaultAt - 35 || beatCame[i] < beatArmed[i]) return false; }
		return true;
	}
	// beat 3: each armed with beat 2 (by the same near), and came LATER_AFTER seconds after it was armed (and 20..45 tics)
	bool Beat3Right()
	{
		for (int k = 0; k < 4; k++)
		{
			int i = BI(3, k), d = beatCame[i] - beatArmed[i];
			if (beatArmed[i] < 0 || beatCame[i] < 0 || beatArmed[i] < outOfTheVaultAt - 35 || d < 35 * LATER_AFTER + 20 || d > 35 * LATER_AFTER + 50) return false;
		}
		return true;
	}
	int BeatsCame() { int n = 0; for (int i = 0; i < 30; i++) if (beatCame[i] >= 0) n++; return n; }
	int Seen(int cause) { return h.ambushShown[cause] + h.ambushHid[cause]; }

	AjarDoor violet;
	void Company14(Actor mo)
	{
		let m = M();
		WatchBeats(mo);
		if (S())
		{
			mo.bDontThrust = true;
			Check("violetCompanyPlaced", Waiting(VIOLET_CAUSE) == 48 && BeatLeft(1) == 12 && BeatLeft(2) == 14 && BeatLeft(3) == 4,
				String.Format("%d; the beats %d %d %d", Waiting(VIOLET_CAUSE), BeatLeft(1), BeatLeft(2), BeatLeft(3)));
			m.MorningNow(PlayerPawn(mo));
			PoseS(mo, 1560, 320, 0);
			Next();
		}
		if (S() && Waited(10)) { PressUse(mo, 0); Next(); }
		if (S() && Waited(3))
		{
			violet = h.carried;
			takenAt = level.maptime;
			Check("violetTaken", violet && violet.Colour() == 5, h.said);
			Next();
		}
		if (S() && Waited(60))
		{
			// beat 1 came at the taking; nobody else from VIOLET's place in the vault
			Check("beat1AtTheTaking", BeatLeft(1) == 0 && Beat1Right(), BeatInfo(1));
			Check("nobodyElseFromTheVault", Waiting(VIOLET_CAUSE) == 36 && BeatLeft(2) == 14 && BeatLeft(3) == 4, CastInfo() .. String.Format("; %d waiting", Waiting(VIOLET_CAUSE)));
			PoseS(mo, 1290, 320, 180);
			Next();
		}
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
			// beat 2 by near: from the vault's door and the landing (the lobby) the gallery and the hall's floor
			Check("beat2ByNearFromTheLobby", BeatLeft(2) == 0 && Beat2Right(), BeatInfo(2));
			Check("beat3NotYet", BeatLeft(3) == 4, BeatInfo(3));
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
			Check("theWayBackStillWaits", Waiting(VIOLET_CAUSE) - BeatLeft(3) == 13, String.Format("%d, %d of beat 3", Waiting(VIOLET_CAUSE), BeatLeft(3)));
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
			Next();
		}
		// beat 3: about twelve seconds after beat 2 (its near met with beat 2's, then LATER_AFTER)
		if (S() && (BeatLeft(3) == 0 || Waited(35 * 20)))
		{
			Check("beat3TwelveSecondsAfterBeat2", BeatLeft(3) == 0 && Beat3Right(), BeatInfo(3));
			Check("allOfVioletsCompanyCame", Waiting(VIOLET_CAUSE) == 0, String.Format("%d", Waiting(VIOLET_CAUSE)));
			Check("everyOneOfTheBeatsSeenToCome", BeatsCame() == 30 && Seen(VIOLET_CAUSE) == 48,
				String.Format("%d of the beats' 30; %d of VIOLET's 48 came (AjarHandler: %d seen, %d unseen)", BeatsCame(), Seen(VIOLET_CAUSE),
					h.ambushShown[VIOLET_CAUSE], h.ambushHid[VIOLET_CAUSE]));
			Done("map29Company");
		}
	}

	// --- 15: the whole morning's run ----------------------------------------------------------------------------------
	Vector2 homeAt, homeIn;
	bool exiting;
	void Run15(Actor mo)
	{
		let m = M();
		WatchBeats(mo);
		if (exiting) { Go(mo, homeIn, 100000); return; }
		if (S())
		{
			mo.bDontThrust = true;
			FindDoors();
			HangTheLines(mo);
			Check("runLinesHung", b1.frame == F(104) && b2.frame == F(102) && b3.frame == F(105) && LinkedTo(105, 151) && !h.carried,
				DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3));
			Next();
		}
		if (S() && Go(mo, (2288, -116))) Next();                         // up off the bench where he starts, round it
		if (S() && Go(mo, (2372, -116))) Next();
		if (S() && Go(mo, (2372, -200))) Next();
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
		if (S() && Waited(3)) { violet = h.carried; takenAt = level.maptime; Check("runTookViolet", violet && violet.Colour() == 5, h.said); Next(); }
		if (S() && Go(mo, SP(1140, 320))) Next();
		// back by the lines: RED in 105 to the hall, BLUE in 102 to the gallery, BLANK I in 104 to the shop
		Through(mo, "runThrough105", 105, "hall");
		Through(mo, "runThrough102", 102, "gallery");
		Through(mo, "runThrough104", 104, "shop");
		ShopToStreet(mo);
		if (S() && Go(mo, (2224, -330))) Next();
		if (S() && Go(mo, (2690, -320))) Next();
		// the run is out of the safe deposit in fewer than twelve seconds (no fight): it waits in the street for beat 3 to
		// come in the hall behind him (at most 16 s)
		if (S() && (BeatLeft(3) == 0 || Waited(35 * 16))) Next();
		if (S() && Go(mo, (2690, -128)))
		{
			// VIOLET's company's three beats (2026-12-11), on his real way: beat 1 at the taking, beat 2 by near once he was
			// out of the vault, beat 3 twelve seconds after it; every one of the three beats came (MAP01's five come each
			// when he is within its near and in its sight: on this way the well's demon may not, as before)
			Check("runBeat1AtTheTaking", BeatLeft(1) == 0 && Beat1Right(), BeatInfo(1));
			Check("runBeat2ByNear", BeatLeft(2) == 0 && Beat2Right(), BeatInfo(2));
			Check("runBeat3TwelveSecondsAfterBeat2", BeatLeft(3) == 0 && Beat3Right(), BeatInfo(3));
			Check("runEveryOneOfTheBeatsCame", BeatsCame() == 30, String.Format("%d of 30; MAP01's five: %s", BeatsCame(), CastInfo()));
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
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (!Testing() || (mode != 15 && mode != 1 && mode != 2) || finished) return;
		Check(mode == 15 ? "runLevelEnds" : "levelEnds", exiting && h.wayOutBuilt, String.Format("at tic %d", tic));
		Done(mode == 15 ? "map29Run" : mode == 1 ? "map29Played" : "map29Recovery");
		CVar.FindCVar("ajar_autotest").SetInt(0);       // MAP29's next is MAP29: no test runs there twice
	}

	// =================================================================================================================
	// After the second play (2026-12-10): the seat, the porch's bench, the turn's doorway and NOW's square
	// =================================================================================================================
	const STAND_VH = 41;       // (the player's own ViewHeight, DoomPlayer's)
	const LAST_WAVE = 1560;    // the third wave is due about this long after the turn (COMPANY + 43 seconds)
	const NOW_X1 = 1536;       // map_secondfix.NOW_BOX: NOW's square, MAP22 + (2176, 8896), the bus free in it, the
	const NOW_Y1 = 8248;       // pockets 240 wide and the lane behind it (Vadim's fourth play, 2026-12-11)
	const NOW_X2 = 2816;
	const NOW_Y2 = 9344;
	bool SeatedOn(Actor mo, Map29Bench b)
	{
		let m = M();
		return b && m.seat == b && m.moveAt < 0 && (mo.pos.xy - b.pos.xy).Length() < 1
			&& abs(mo.player.viewheight - Map29.SIT_VH) < 0.5 && abs(Actor.DeltaAngle(mo.angle, b.angle)) < 1;
	}
	Vector2 StandAt(Map29Bench b) { return b.pos.xy + Actor.AngleToVector(b.angle, Map29.STAND_OFF); }
	bool OnHisFeetBy(Actor mo, Map29Bench b)
	{
		let m = M();
		return b && !m.seat && (mo.pos.xy - StandAt(b)).Length() < 2 && abs(mo.player.viewheight - STAND_VH) < 0.5
			&& abs(PlayerPawn(mo).ViewHeight - STAND_VH) < 0.5 && !(mo.player.cheats & (CF_FROZEN | CF_TOTALLYFROZEN));
	}
	string Eye(Actor mo)
	{
		let m = M();
		return String.Format("eye %.1f over z %.0f (ViewHeight %.1f), angle %.0f, at (%.0f, %.0f); %s", mo.player.viewheight, mo.pos.z,
			PlayerPawn(mo).ViewHeight, mo.angle, mo.pos.x, mo.pos.y, !m.seat ? "on his feet" : m.seat == m.gateBench ? "on the gate's bench" : "on the porch's bench");
	}
	string Skill() { return String.Format("skill %d", CVar.GetCVar("skill").GetInt()); }

	// --- the turn's company tracked (modes 13, 18): when each came, when it was THEN, when it first had him ----------
	Array<Actor> tm;
	Array<int> tCame, tThen, tMet, tWave, tBack;     // (tBack: how many times it went back NOW by door 4, of itself)
	Array<bool> tNow;
	void Track(Actor mo)
	{
		let m = M();
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || InThePictureHouse(a)) continue;      // (the audience is not door 4's company)
			int k = tm.Find(a);
			if (k == tm.Size())
			{
				int t = level.maptime - m.turnAt - Map29.COMPANY;
				tm.Push(a); tCame.Push(level.maptime); tThen.Push(-1); tMet.Push(-1); tBack.Push(0); tNow.Push(true);
				tWave.Push(t < 35 * 9 ? 0 : t < 35 * 31 ? 1 : 2);
				Info(String.Format("the company: %s came at (%.0f, %.0f) at t=%d (%d after the turn), wave %d", a.GetClassName(), a.pos.x, a.pos.y,
					level.maptime, level.maptime - m.turnAt, tWave[k] + 1));
			}
			if (a.health <= 0) continue;
			// (who lingers NOW, and why: once a second for one there 12 s after it came, or back there)
			if (a.pos.y > Map29.NOW_Y && level.maptime % 35 == 0 && (tThen[k] >= 0 || level.maptime - tCame[k] > 12 * 35))
			{
				let s = AjarSense(a.FindInventory("AjarSense"));
				string tn = "none";
				if (a.target) tn = a.target.GetClassName();
				Info(String.Format("NOW still: %s #%d at (%.0f, %.0f) t=%d (%.0f s after it came), %s, target %s, via %d, held %d, out %d, noDoor %d, state %s",
					a.GetClassName(), k, a.pos.x, a.pos.y, level.maptime, (level.maptime - tCame[k]) / 35.0, tThen[k] >= 0 ? "came back" : "never left",
					tn, s && s.via != null, s && s.held, s && s.outOf != null, s ? max(0, s.noDoorUntil - level.time) : -1,
					a.InStateSequence(a.CurState, a.SeeState) ? "see" : a.InStateSequence(a.CurState, a.SpawnState) ? "spawn" : "other"));
			}
			if (tThen[k] < 0 && a.pos.y < Map29.NOW_Y) tThen[k] = level.maptime;
			bool now = a.pos.y > Map29.NOW_Y;
			if (now && !tNow[k]) tBack[k]++;
			tNow[k] = now;
			if (tMet[k] < 0 && a.pos.y < Map29.NOW_Y && (a.Distance3D(mo) < 512 || a.CheckSight(mo))) tMet[k] = level.maptime;
		}
	}
	bool AllThen() { for (int k = 0; k < tm.Size(); k++) if (tm[k] && tm[k].health > 0 && tThen[k] < 0) return false; return tm.Size() >= 19; }
	bool AllMet() { for (int k = 0; k < tm.Size(); k++) if (tm[k] && tm[k].health > 0 && tMet[k] < 0) return false; return tm.Size() >= 19; }
	int LeftNow() { int n = 0; for (int k = 0; k < tm.Size(); k++) if (tm[k] && tm[k].health > 0 && tm[k].pos.y > Map29.NOW_Y) n++; return n; }
	void WavesThrough(bool met)
	{
		let m = M();
		int worstMet = 0;
		for (int w = 0; w < 3; w++)
		{
			int n = 0, through = 0, dead = 0, metN = 0, worst = 0, worstM = 0;
			string each = "";
			for (int k = 0; k < tm.Size(); k++)
			{
				if (tWave[k] != w) continue;
				n++;
				if (!tm[k] || tm[k].health <= 0) dead++;
				if (tThen[k] >= 0) { through++; worst = max(worst, tThen[k] - tCame[k]); }
				if (tMet[k] >= 0) { metN++; worstM = max(worstM, tMet[k] - m.turnAt); }
				each = each .. String.Format("%s%.1f", each != "" ? " " : "", tThen[k] >= 0 ? (tThen[k] - tCame[k]) / 35.0 : -1.0);
			}
			Info(String.Format("%s, wave %d: %d came, %d through to THEN (the last %.1f s after it came; each: %s), %d dead, %d had him by %.1f s after the turn",
				Skill(), w + 1, n, through, worst / 35.0, each, dead, metN, worstM / 35.0));
			Check(String.Format("wave%dThroughTheDoorway", w + 1), n > 0 && through + dead >= n && through > 0, String.Format("%d of %d, the last %.1f s after it came", through, n, worst / 35.0));
			if (met)
			{
				int alive = 0;
				for (int k = 0; k < tm.Size(); k++) if (tWave[k] == w && tm[k] && tm[k].health > 0 && tMet[k] < 0) alive++;
				Check(String.Format("wave%dCameToHim", w + 1), alive == 0 && metN > 0, String.Format("%d of %d had him in sight or within 512, the last %.1f s after the turn; %d alive never did", metN, n, worstM / 35.0, alive));
				worstMet = max(worstMet, worstM);
			}
		}
		int back = 0;
		for (int k = 0; k < tm.Size(); k++) back += tBack[k];
		Check("noTurnMonsterLeftNow", LeftNow() == 0, String.Format("%d there; %d times one went back by door 4 of itself and was led out again", LeftNow(), back));
		// (about 90 seconds: 100 here. In twelve runs the last had him 55 to 80 s after the turn, once 93.8: a cacodemon held
		// 12 s NOW before the doorway while another of the company stood just beyond it THEN, enemies.zs RoomBeyond)
		if (met) Check("everyOneAfterHimByAbout90s", AllMet() && worstMet <= 35 * 100, String.Format("the last %.1f s after the turn", worstMet / 35.0));
	}

	// --- 17: the seat ------------------------------------------------------------------------------------------------
	// He begins on the gate's bench; the cfg saves and loads at once (25, 29); holds the forward key three tics at about
	// 90 (he stands up); a real walk away; back to the bench's front, its wait by real USE (he sits, turned to the gate);
	// the cfg saves and loads again in the wait (about 360); the morning stands him up.
	int riseAt;
	double eyeMid;
	void Seat17(Actor mo, bool key)
	{
		let m = M();
		if (S())
		{
			mo.player.cheats |= CF_NOTARGET;
			Check("startSeated", m && SeatedOn(mo, m.gateBench) && abs(mo.pos.z - 16) < 1 && abs(mo.angle - 90) < 0.5, Eye(mo));
			Check("startEyeSeated", abs(mo.player.viewheight - Map29.SIT_VH) < 0.5 && abs(PlayerPawn(mo).ViewHeight - Map29.SIT_VH) < 0.5
				&& mo.pos.z + mo.player.viewheight < 32, Eye(mo));
			Next();
		}
		if (S() && Waited(20)) { Check("stillSeatedUntouched", SeatedOn(mo, m.gateBench) && m.stands == 0, Eye(mo)); Next(); }
		if (!key)
		{
			if (S() && (loaded >= 1 || Waited(150)))
			{
				Check("startSaveLoaded", loaded == 1 && loadSeated && abs(loadEye - Map29.SIT_VH) < 0.5, String.Format("%d loads, seated %d, eye %.1f", loaded, loadSeated, loadEye));
				Next();
			}
			if (S() && Waited(10)) { Check("seatedAfterTheLoad", SeatedOn(mo, m.gateBench) && m.stands == 0, Eye(mo)); Next(); }
			// (mode 17: the test's own move, HandleMovement as in every walk here; mode 22: the cfg's forward key, a real key)
			if (S()) { let pp = PlayerPawn(mo); pp.player.cmd.forwardmove = RUNKEY; pp.HandleMovement(); pp.player.cmd.forwardmove = 0; Next(); }
		}
		if (S() && ((m.moveAt >= 0 && m.rising) || !m.seat || Waited(key ? 300 : 10)))
		{
			riseAt = level.maptime;
			Check(key ? "aKeyStandsHimUp" : "aMoveStandsHimUp", m.rising, Eye(mo));
			Next();
		}
		if (S())
		{
			if (Age() == Map29.STAND_TICS / 2) eyeMid = mo.pos.z + mo.player.viewheight;
			if (!m.seat || Waited(60))
			{
				int took = level.maptime - riseAt;
				Check("onHisFeet", !m.seat && m.stands == 1 && abs(mo.player.viewheight - STAND_VH) < 0.5 && !(mo.player.cheats & CF_FROZEN), Eye(mo));
				Check("risesOverHalfASecond", took >= Map29.STAND_TICS - 1 && took <= Map29.STAND_TICS + 2 && eyeMid > 32 && eyeMid < 40,
					String.Format("%d tics, the eye at %.1f half way (30 seated, 41 standing)", took, eyeMid));
				Check("standsBeforeTheBench", (mo.pos.xy - StandAt(m.gateBench)).Length() < 2, Eye(mo));
				Next();
			}
		}
		// a real walk away, round the bench's east end and down the street
		if (S() && Go(mo, (2372, -116))) Next();
		if (S() && Go(mo, (2372, -250))) { Check("walksAwayFromTheBench", mo.pos.y < -240 && Region(mo) == "street", RW(mo)); Next(); }
		// back to its front; its wait by real USE
		if (S() && Go(mo, (2372, -112))) Next();
		if (S() && Go(mo, (2288, -108))) Next();
		if (S() && Waited(3)) { h.said = ""; PressUse(mo, 270); Next(); }
		if (S()) { Check("gateBenchAsks", h.said == BENCH_ASKS && !m.Waiting(), SaidNow()); Next(); }
		if (S() && Waited(10)) { PressUse(mo, 270); Next(); }
		if (S()) { Check("gateWaitBegins", m.Waiting(), Eye(mo)); Info(String.Format("the wait from t=%d", m.waitFrom)); Next(); }
		if (S() && Waited(45)) { Check("seatedOnTheGateBenchForTheWait", SeatedOn(mo, m.gateBench) && abs(mo.pos.z - 16) < 1, Eye(mo)); Next(); }
		if (S() && (key || loaded >= 2 || m.morning))
		{
			if (!key) Check("waitSaveLoaded", loaded == 2 && loadSeated && loadWaiting && abs(loadEye - Map29.SIT_VH) < 0.5,
				String.Format("%d loads, seated %d, waiting %d, eye %.1f", loaded, loadSeated, loadWaiting, loadEye));
			Next();
		}
		if (S() && Waited(5)) { Check("stillWaitingSeatedAfterTheLoad", m.morning || (m.Waiting() && SeatedOn(mo, m.gateBench)), Eye(mo)); Next(); }
		if (S() && m.morning) { Check("theMorningAfterTheLoad", Map29.MorningHasCome() && h.said == Map29.TURN_WORDS, SaidNow()); Next(); }
		if (S() && Waited(20)) { Check("standsAtTheMorning", OnHisFeetBy(mo, m.gateBench), Eye(mo)); Done(key ? "map29SeatKey" : "map29Seat"); }
	}

	// --- 18: the porch's bench, and the company come to him there ----------------------------------------------------
	// The wait at the safe deposit's porch by real USE; the cfg saves and loads in the wait (about 200); at the morning
	// he stands, and stays on the porch (god, a target): each wave measured, through the doorway THEN, and when it first
	// has him in sight or within 512. Run it on skill 2 and 3 (EXTRA="+skill 3").
	void Porch18(Actor mo)
	{
		let m = M();
		if (m && m.turnAt >= 0) Track(mo);
		if (S()) { h.keepAmbushers = true; Info(Skill()); Pose(mo, 2400, -2544, 0); Next(); }
		if (S() && Waited(5)) { h.said = ""; PressUse(mo, 0); Next(); }
		if (S()) { Check("porchBenchAsks", h.said == BENCH_ASKS && !m.Waiting(), SaidNow()); Next(); }
		if (S() && Waited(10)) { PressUse(mo, 0); Next(); }
		if (S()) { Check("porchWaitBegins", m.Waiting(), Eye(mo)); Info(String.Format("the wait from t=%d", m.waitFrom)); Next(); }
		if (S() && Waited(45)) { Check("seatedOnThePorchBench", SeatedOn(mo, m.porchBench) && abs(mo.pos.z - 24) < 1, Eye(mo)); Next(); }
		if (S() && (loaded >= 1 || m.morning))
		{
			Check("porchWaitSaveLoaded", loaded == 1 && loadSeated && loadWaiting && abs(loadEye - Map29.SIT_VH) < 0.5,
				String.Format("%d loads, seated %d, waiting %d, eye %.1f", loaded, loadSeated, loadWaiting, loadEye));
			Next();
		}
		if (S() && m.morning) { Check("porchMorning", h.said == Map29.TURN_WORDS && m.DoorwayOpen(), SaidNow()); Next(); }
		if (S() && Waited(20)) { Check("standsOnThePorch", OnHisFeetBy(mo, m.porchBench), Eye(mo)); Next(); }
		if (S() && TurnAge() >= Map29.GATE_FALLS + 2) { Check("gateDownFarOff", m.gateDown && (mo.pos.xy - (2288, 64)).Length() > Map29.FAR_CRASH, Where(mo)); Next(); }
		if (S() && ((AllThen() && AllMet() && LeftNow() == 0 && TurnAge() > LAST_WAVE + 35) || TurnAge() >= 35 * 150))
		{
			Info(String.Format("all came: %d, the last had him %.1f s after the turn", tm.Size(), TurnAge() / 35.0));
			WavesThrough(true);
			Done("map29Porch");
		}
	}

	// --- 19: the turn's doorway, and NOW's square ---------------------------------------------------------------------
	bool InNow(Actor mo) { return (mo.pos.x >= NOW_X1 && mo.pos.x <= NOW_X2 && mo.pos.y >= NOW_Y1 && mo.pos.y <= NOW_Y2) || InKiosk(mo.pos.xy); }
	// NOW's kiosk, open since the second version (map_secondfix.KIOSK_IN and its doorway: MAP22 + (2176, 8896))
	bool InKiosk(Vector2 p) { return p.x >= 1712 && p.x <= 1936 && p.y >= 8048 && p.y <= 8256; }
	// run (real movement) at angle ang for n tics
	bool Run(Actor mo, double ang, int n)
	{
		if (Age() == 0) mo.angle = ang;
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = RUNKEY;
		pp.HandleMovement();
		if (Age() < n) return false;
		mo.vel.xy = (0, 0);
		return true;
	}
	void ThroughDoor4(Actor mo, string name, bool carry)
	{
		if (S()) { Hold(carry); Pose(mo, 2240, 600, 90); Next(); }
		if (S() && Ahead(mo, 90, 70))
		{
			Check("toNow" .. name, Region(mo) == "now" && mo.pos.y < 8880 && abs(Actor.DeltaAngle(mo.angle, 270)) < 1 && h.carried == (carry ? door : null), RW(mo));
			Next();
		}
		if (S() && Ahead(mo, 90, 90))
		{
			Check("backThen" .. name, Region(mo) == "square" && mo.pos.y < 700 && abs(mo.pos.x - 2240) < 24 && abs(Actor.DeltaAngle(mo.angle, 270)) < 1
				&& h.carried == (carry ? door : null), RW(mo));
			Next();
		}
	}
	void Edge(Actor mo, string name, double x, double y, double ang, int n, double ang2 = -1)
	{
		if (S()) { if (x > 0) Pose(mo, x, y, ang); Next(); }
		if (S() && Run(mo, ang, n)) Next();
		// (in NOW's square, or back THEN through door 4, its one way out: a run at it goes through)
		if (S() && (ang2 < 0 || Run(mo, ang2, 60)))
		{
			Check("nowClosed_" .. name, (InNow(mo) || (Region(mo) == "square" && mo.pos.y < 704)) && abs(mo.pos.z - FloorAt(mo.pos.xy)) < 1, RW(mo));
			Next();
		}
	}
	// the lane behind the old bus NOW (MAP22's coordinates + (2176, 8896): the lane x 1536..2816, y 9088..9344), by real
	// movement from the strip behind the bus; then out of it and back THEN by door 4 (its mouth x 2208..2272, y 8896)
	void Lane(Actor mo)
	{
		if (S()) { Hold(false); Pose(mo, 2176, 9064, 90); Next(); }
		if (S() && Go(mo, (2176, 9290))) { Check("laneEntered", InNow(mo) && mo.pos.y > 9100, RW(mo)); Next(); }
		// (its lamps stand in its far corners, (1560, 9320) and (2792, 9320): each end is run at south of the lamp, the
		// north wall beside it)
		if (S() && Go(mo, (1620, 9250))) Next();
		if (S() && Run(mo, 180, 30)) { Check("laneWestEnd", InNow(mo) && mo.pos.x > 1536 && mo.pos.x < 1580 && mo.pos.y > 9200, RW(mo)); Next(); }
		if (S() && Go(mo, (1620, 9250))) Next();
		if (S() && Run(mo, 90, 30)) { Check("laneWestEndAtItsNorthWall", InNow(mo) && mo.pos.x < 1640 && mo.pos.y > 9300, RW(mo)); Next(); }
		if (S() && Go(mo, (2176, 9250))) Next();
		if (S() && Go(mo, (2740, 9250))) Next();
		if (S() && Run(mo, 0, 30)) { Check("laneEastEnd", InNow(mo) && mo.pos.x > 2770 && mo.pos.x < 2816 && mo.pos.y > 9200, RW(mo)); Next(); }
		if (S() && Go(mo, (2740, 9250))) Next();
		if (S() && Run(mo, 90, 30)) { Check("laneEastEndAtItsNorthWall", InNow(mo) && mo.pos.x > 2720 && mo.pos.y > 9300, RW(mo)); Next(); }
		if (S() && Go(mo, (2700, 9200))) Next();
		if (S() && Go(mo, (2700, 8960))) Next();
		if (S() && Go(mo, (2640, 8872))) Next();
		if (S() && Go(mo, (2240, 8872))) { Check("laneBackToDoor4", InNow(mo) && abs(mo.pos.x - 2240) < 12 && mo.pos.y < 8896, RW(mo)); Next(); }
		if (S() && Ahead(mo, 90, 90)) { Check("laneBackThenByDoor4", Region(mo) == "square" && mo.pos.y < 704, RW(mo)); Next(); }
	}
	void Doorway19(Actor mo)
	{
		let m = M();
		if (S())
		{
			mo.player.cheats |= CF_NOTARGET;
			Check("doorwayShutAtNight", !m.DoorwayOpen() && m.ShutterGap() < 1 && LinkedTo(Map29.THEN_DOOR, Map29.NOW_DOOR) && LinkedTo(Map29.NOW_DOOR, Map29.THEN_DOOR),
				LineWords(Map29.THEN_DOOR) .. "; " .. LineWords(Map29.NOW_DOOR) .. String.Format("; the shutter %.0f", m.ShutterGap()));
			Pose(mo, 2240, 640, 90);
			Next();
		}
		if (S() && Ahead(mo, 90, 60)) { Check("doorwayHoldsAWalkAtNight", Region(mo) == "square" && mo.pos.y < 712, RW(mo)); Next(); }
		if (S())
		{
			m.MorningNow(PlayerPawn(mo));
			Check("doorwayOpensInTheTurnsTic", m.DoorwayOpen() && m.turnAt == level.maptime && m.ShutterGap() >= 96, String.Format("the shutter %.0f", m.ShutterGap()));
			Next();
		}
		ThroughDoor4(mo, "Empty", false);
		ThroughDoor4(mo, "WithADoor", true);
		if (S()) { Hold(false); Next(); }
		// NOW's square closed: from its middle in sixteen directions, along the bus's face both ways and on past its ends
		for (int k = 0; k < 16; k++) Edge(mo, String.Format("from the middle at %d", k * 45 / 2), 2040, 8560, k * 22.5, 140);
		Edge(mo, "along the bus east, then north", 2240, 8872, 0, 140, 90);
		Edge(mo, "along the bus west, then north", 2240, 8872, 180, 160, 90);
		Edge(mo, "the shelter's side, east", 2380, 8600, 0, 120);
		Edge(mo, "the fence, south", 2300, 8400, 270, 120);
		// ... and the bus free-standing (2026-12-11): into each pocket past its ends and at its corners, along the strip
		// behind it both ways and on round its ends, the fence north of it
		Edge(mo, "the west pocket, west", 1700, 8960, 180, 100);
		Edge(mo, "the west pocket, north-west", 1700, 8960, 135, 100);
		Edge(mo, "the west pocket, north", 1700, 8900, 90, 100);
		Edge(mo, "the east pocket, east", 2650, 8960, 0, 100);
		Edge(mo, "the east pocket, north-east", 2650, 8960, 45, 100);
		Edge(mo, "the east pocket, north", 2650, 8900, 90, 100);
		Edge(mo, "behind the bus west, then south", 2176, 9064, 180, 120, 270);
		Edge(mo, "behind the bus east, then south", 2176, 9064, 0, 120, 270);
		Edge(mo, "behind the bus, north", 2176, 9064, 90, 60);
		Edge(mo, "behind the bus, at the fence west", 2176, 9064, 150, 140);
		// ... and the lane behind it (Vadim's fourth play, 2026-12-11: MAP22's lane NOW, where a fence stood close behind
		// the bus): from the strip into the lane, to its west end and its north wall, to its east end under the porch and
		// its north wall, out past the bus's back into the east pocket, along the bus's south face to door 4 and through
		// it back THEN; and runs from the lane's middle in eight directions, at its shut bus gate and at its stone
		Lane(mo);
		for (int k = 0; k < 8; k++) Edge(mo, String.Format("the lane from its middle at %d", k * 45), 2176, 9280, k * 45, 120);
		Edge(mo, "the lane, at the bus gate north", 2368, 9300, 90, 60);
		Edge(mo, "the lane, at the stone under the porch north", 2656, 9300, 90, 60);
		if (S())
		{
			int pick = 0, frames = 0, fixed = 0;
			let it = ThinkerIterator.Create("Inventory");
			Inventory i;
			while (i = Inventory(it.Next())) if (!i.owner && i.pos.y > Map29.NOW_Y && !InKiosk(i.pos.xy)) pick++;     // (the kiosk's megasphere: mode 25)
			let fi = ThinkerIterator.Create("AjarFrame");
			AjarFrame f;
			while (f = AjarFrame(fi.Next())) if (f.pos.y > Map29.NOW_Y) { frames++; if (f.door && f.door.args[3] == 1) fixed++; }
			Check("noPickUpNow", pick == 0, String.Format("%d", pick));
			Check("noFrameNowButTheDoorway", frames == 1 && fixed == 1, String.Format("%d frames, %d fixed", frames, fixed));
			Done("map29Doorway");
		}
	}

	// --- 20, 21: pictures (tools/smoke_MAP29_20.cfg, _21.cfg: the shots' tics are in the comments) -------------------
	// 20, at night: 1 at 40 the start as he sees it (seated); 2 at 80 the bench close; 3 at 120 the works order close;
	// 4 at 160 the forecourt looking north; 5 at 200 the street looking north; 6 at 240 the porch from the street; 7 at
	// 280 the porch from the wicket's mouth; 8 at 320 the lobby; 9 at 360 the plates close; the porch's bench by real
	// USE at 370, 376: 10 at 420 seated on it, 11 at 560 in the wait, 12 at 730 at the turn, 13 at 770 on his feet.
	void Pictures20(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; }
		if (tic == 45) Pose(mo, 2288, -64, 270, 22);
		if (tic == 85) Pose(mo, 990, -696, 0, -10);
		if (tic == 125) Pose(mo, 2288, -230, 90, -4);
		if (tic == 165) Pose(mo, 2224, -900, 90, -4);
		if (tic == 205) Pose(mo, 2150, -2544, 0, -6);
		if (tic == 245) Pose(mo, 2440, -2664, 90, -4);
		if (tic == 285) PoseS(mo, 1060, 320, 0, -8);
		if (tic == 325) PoseS(mo, 1200, 400, 30, 4);
		if (tic == 365) Pose(mo, 2400, -2544, 0);
		if (tic == 370) PressUse(mo, 0);
		if (tic == 376) { PressUse(mo, 0); Info(String.Format("the wait from t=%d", m.waitFrom)); }
		if (m && (m.Waiting() || m.seat)) return;
		if (tic > 365 && tic < 780) return;
		mo.vel = (0, 0, 0);
		if (tic == 800) Done("map29Pictures20");
	}
	// 21, the turn at the gate and the day: the wait from the gate's bench (USE at 10, 16: the turn at 366); 1 at 369
	// from the forecourt through the gate at the turn; 2 at 438 two seconds on; 3 at 476 at the gate, the first wave
	// NOW through door 4; by day: 4..7 at 520, 560, 600, 640 the square looking south over the fence (4: north-west
	// of the kiosk, PRESS, looking south-east at the gate's gap; 7: by the shelter, looking south-west); 8 at 680 the
	// forecourt looking north, 9 at 720 the street; 10 at 760 the square 200 before door 4; 11..13 at 800, 840, 880 close
	// to it from the left, straight, from the right; 14 at 920 NOW, looking back through it; 15..18 at 960..1080 NOW's
	// square from its middle, north, east, south, west.
	void Pictures21(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; h.keepAmbushers = true; mo.player.cheats |= CF_NOTARGET; }
		if (tic == 10) PressUse(mo, 90);
		if (tic == 16) { PressUse(mo, 90); Info(String.Format("the wait from t=%d", m.waitFrom)); }
		if (tic == 330) Pose(mo, 2288, -40, 90, -4);
		if (tic == 441) Pose(mo, 2272, 40, 95, -2);
		if (tic == 478)
		{
			h.keepAmbushers = false;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		if (tic == 485) Pose(mo, 1760, 330, 300, -2);
		if (tic == 525) Pose(mo, 2000, 420, 270, -2);
		if (tic == 565) Pose(mo, 2288, 330, 270, -2);
		if (tic == 605) Pose(mo, 2380, 520, 235, -2);
		if (tic == 645) Pose(mo, 2370, -240, 100, -6);
		if (tic == 685) Pose(mo, 2224, -900, 90, -6);
		if (tic == 725) Pose(mo, 2200, 500, 80, -2);
		if (tic == 765) Pose(mo, 2150, 600, 45);
		if (tic == 805) Pose(mo, 2240, 630, 90);
		if (tic == 845) Pose(mo, 2300, 640, 130);
		if (tic == 885) Pose(mo, 2240, 8780, 90, -4);
		if (tic == 925) Pose(mo, 2040, 8560, 90);
		if (tic == 965) Pose(mo, 2040, 8560, 0);
		if (tic == 1005) Pose(mo, 2040, 8560, 270);
		if (tic == 1045) Pose(mo, 2040, 8560, 180);
		if (m && (m.Waiting() || m.seat)) return;
		mo.vel = (0, 0, 0);
		if (tic == 1100) Done("map29Pictures21");
	}

	// =================================================================================================================
	// The second version (2026-12-11): the building site and the call office, the light well, NOW's kiosk: the level's
	// three counted secrets (map_secondfix: site(), call_office(), light_well(), now_square())
	// =================================================================================================================
	const SITE_FRAME = 160;            // map_secondfix.SITE_FRAME
	const CALL = 270;                  // the call office's stray place (ajarmap.STRAY_ID)
	const CALL_DOOR = 2983;            // map_secondfix.CALL_DOOR_TAG: the call office's front door
	const WELL_GATE = 2984;            // map_secondfix.WELL_GATE_TAG
	const STRAY_WORDS = "The BLANK IV door is cut where no room was built.\nIt belongs nowhere: it is a STRAY door now.\nThe STRAY door opens onto somewhere. It will not stay.";
	AjarDoor madeDoor;
	int madeAt, goneAt, health0;
	void Watch()
	{
		if (madeDoor && madeDoor.IsStray() && !madeAt) madeAt = tic;
		if (madeAt && !goneAt && !madeDoor) goneAt = tic;
	}
	bool SiteOpen()
	{
		Line l = L(SITE_FRAME);
		return l && !(l.flags & (Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING)) && !l.getPortalDestination() && !l.sidedef[0].GetTexture(Side.mid).IsValid();
	}
	string PoolS()
	{
		Array<int> ids;
		h.StrayPool(ids);
		string s = "pool:";
		for (int i = 0; i < ids.Size(); i++) s.AppendFormat(" %d", ids[i]);
		return s;
	}
	string Secrets() { return String.Format("secrets %d of %d", level.found_secrets, level.total_secrets); }
	double CeilAt(Vector2 p) { return level.PointInSector(p).ceilingplane.ZAtPoint(p); }
	double CallDoor() { return CeilAt((2438, -848)) - 8; }        // the front door's gap (shut: 0)
	double WellGate() { return CeilAt((3472, -1464)); }           // the well's gate's gap (shut: 0)
	int Things(string cls, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next()))
			if (!(a is "Inventory" && Inventory(a).owner) && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}
	Actor First(string cls)
	{
		let it = ThinkerIterator.Create(cls);
		return Actor(it.Next());
	}
	int Ammo(Actor mo, string cls) { let i = mo.FindInventory(cls); return i ? i.amount : 0; }
	int ArmourOf(Actor mo) { let a = BasicArmor(mo.FindInventory("BasicArmor")); return a ? a.amount : 0; }
	int MonstersIn(double x1, double y1, double x2, double y2)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
		return n;
	}

	// --- 23: the building site and the call office, by real movement and real USE ----------------------------------
	// From the street through the hoarding's squeeze (empty hands; a door in the hand refused, both ways); BLANK IV taken
	// from the trestle; hung in the site frame: the words, a Stray door open onto the call office (the pool: it alone);
	// through it: the secret counted, the prizes there and taken; the Stray door gone at 175 tics, the frame open ground
	// again; the front door by USE from inside, out onto the porch, shut by itself; from the street USE and a walk at it
	// open nothing. AJARTEST map29Site=1 checks=n failed=k.
	void Site23(Actor mo)
	{
		Watch();
		if (S())
		{
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			Check("siteFourSecrets", level.total_secrets == 4 && level.found_secrets == 0, Secrets());
			Check("siteBlankIVOnTheTrestle", b4 && !b4.frame && !b4.carried && AjarBlank.Uncut(b4) && b4.args[1] == 19 && b4.Label() == "BLANK IV"
				&& (b4.pos.xy - (1984, -2144)).Length() < 1 && Region(b4) == "site", DoorS(b4));
			Check("siteFrame", F(SITE_FRAME) && AjarSite.IsSite(F(SITE_FRAME)) && F(SITE_FRAME).args[4] == 19 && !F(SITE_FRAME).door && SiteOpen(), LineWords(SITE_FRAME));
			Check("siteCallOfficeShut", Walled(CALL, "AJDR7"), LineWords(CALL));
			Check("sitePoolItsTwoPlaces", AjarSite.PlacesOnly() && PoolS() == "pool: 270 271", PoolS());     // (the third version: the call office, the cold store)
			Check("siteCallOfficePrizes", Things("RocketLauncher", 2444, -1088, 2588, -672) == 1 && Things("Soulsphere", 2444, -1088, 2588, -672) == 1
				&& Things("RocketBox", 2444, -1088, 2588, -672) == 2, "");
			Check("siteFrontDoorShut", CallDoor() < 1, String.Format("gap %.0f", CallDoor()));
			Pose(mo, 2120, -2216, 180);
			Next();
		}
		// the squeeze: a door in the hand refused from the street; in and out with empty hands
		if (S()) { Hold(true); Next(); }
		if (S() && Ahead(mo, 180, 50)) { Check("siteSqueezeRefusesADoor", Region(mo) == "street" && mo.pos.x > 2048, RW(mo)); Hold(false); Next(); }
		WM(mo, 2000, -2216);
		if (S() && Waited(10)) { Check("siteSqueezeInEmptyHands", Region(mo) == "site" && abs(mo.pos.z) < 1, RW(mo)); Next(); }
		WM(mo, 2110, -2216);
		if (S()) { Check("siteSqueezeOutEmptyHands", Region(mo) == "street", RW(mo)); Next(); }
		WM(mo, 2000, -2216); WM(mo, 2012, -2094);
		// BLANK IV, from the trestle (USE from north of it)
		TakeAt(mo, "siteTookBlankIV", b4, 1984, -2144, 270);
		if (S()) { Info("taking BLANK IV: " .. SaidNow()); Pose(mo, 2010, -2216, 0); Next(); }
		if (S() && Ahead(mo, 0, 50)) { Check("siteSqueezeRefusesBlankIV", Region(mo) == "site" && h.carried == b4, RW(mo)); Next(); }
		// hung in the site frame (a real USE): a Stray door, open onto the call office
		if (S()) { madeDoor = b4; Next(); }
		WM(mo, 2010, -2080);                                            // (round the trestle's north end)
		UseAt(mo, SITE_FRAME);
		if (S())
		{
			Check("siteStrayWords", h.said == STRAY_WORDS, SaidNow());
			Check("siteStrayDoorMade", b4 && b4.IsStray() && b4.Label() == "STRAY" && b4.frame == F(SITE_FRAME) && !h.carried, DoorS(b4));
			Check("siteStrayOpensOntoTheCallOffice", LinkedTo(SITE_FRAME, CALL) && LinkedTo(CALL, SITE_FRAME), LineWords(SITE_FRAME) .. "; " .. LineWords(CALL));
			Next();
		}
		// through it: the call office, the secret; on along the room past the prizes
		if (S() && Ahead(mo, 180, 24)) { Check("siteThroughIntoTheCallOffice", Region(mo) == "call office" && level.found_secrets == 1, RW(mo) .. "; " .. Secrets()); Next(); }
		WM(mo, 2540, -856); WM(mo, 2500, -856);
		if (S())
		{
			Check("siteCallOfficePrizesTaken", mo.FindInventory("RocketLauncher") && mo.health > 100, String.Format("health %d, rockets %d", mo.health, Ammo(mo, "RocketAmmo")));
			Next();
		}
		// the Stray door gone at 175 tics: the frame open ground, the call office's place shut
		if (S() && goneAt && Waited(5))
		{
			Check("siteStrayGoneAt175", goneAt - madeAt >= 174 && goneAt - madeAt <= 177, String.Format("made at %d, gone at %d", madeAt, goneAt));
			Check("siteFrameOpenAgain", !F(SITE_FRAME).door && SiteOpen() && Walled(CALL, "AJDR7"), LineWords(SITE_FRAME) .. "; " .. LineWords(CALL));
			Next();
		}
		// the front door: USE from inside opens it; out onto the porch; it shuts by itself
		WM(mo, 2470, -848);
		UseNow(mo, 180);
		if (S() && Waited(55)) { Check("siteFrontDoorOpensFromInside", CallDoor() >= 90, String.Format("gap %.0f", CallDoor())); Next(); }
		WM(mo, 2404, -848);                                             // (out of the doorway: the porch is 32 deep)
		if (S()) { Check("siteOutOnThePorch", Region(mo) == "street" && mo.pos.x < 2420, RW(mo)); Next(); }
		if (S() && (CallDoor() < 1 || Waited(400))) { Check("siteFrontDoorShutsByItself", CallDoor() < 1, String.Format("gap %.0f after %d tics", CallDoor(), Age())); Next(); }
		// from the street: USE does nothing, a walk at it goes nowhere
		if (S()) { Pose(mo, 2414, -848, 0); h.said = ""; PressUse(mo, 0); Next(); }
		if (S() && Waited(40)) { Check("siteFrontDoorNotFromTheStreet", CallDoor() < 1, String.Format("gap %.0f; %s", CallDoor(), SaidNow())); Next(); }
		if (S() && Ahead(mo, 0, 40)) { Check("siteFrontDoorNoWayIn", Region(mo) == "street" && level.found_secrets == 1, RW(mo)); Next(); }
		if (S()) Done("map29Site");
	}

	// --- 24: the light well -------------------------------------------------------------------------------------------
	// From the stair's foot: the blue armour seen through the bars; the gate refuses USE and a walk; from the roof over
	// the kerb, the drop (no god: no harm), the secret counted, the prizes taken; the gate by USE from inside opens
	// and stays open; out to the stair's foot. AJARTEST map29Well=1 checks=n failed=k.
	void Well24(Actor mo)
	{
		if (S())
		{
			mo.player.cheats |= CF_NOTARGET;
			Check("wellFourSecrets", level.total_secrets == 4 && level.found_secrets == 0, Secrets());
			Check("wellPrizes", Things("BlueArmor", 3408, -1616, 3568, -1472) == 1 && Things("ShellBox", 3408, -1616, 3568, -1472) == 2, "");
			Check("wellGateShut", WellGate() < 1, String.Format("gap %.0f", WellGate()));
			Pose(mo, 3424, -1400, 270);
			Next();
		}
		if (S() && Waited(2))
		{
			let ar = First("BlueArmor");
			Check("wellArmourSeenThroughTheBars", ar && mo.CheckSight(ar, SF_IGNOREVISIBILITY), ar ? String.Format("the armour at (%.0f, %.0f)", ar.pos.x, ar.pos.y) : "no armour");
			Pose(mo, 3472, -1410, 270);
			Next();
		}
		if (S() && Waited(3)) { h.said = ""; PressUse(mo, 270); Next(); }
		if (S() && Waited(40)) { Check("wellGateRefusesFromOutside", WellGate() < 1, String.Format("gap %.0f; %s", WellGate(), SaidNow())); Next(); }
		if (S() && Ahead(mo, 270, 40)) { Check("wellGateNoWayFromTheFoot", mo.pos.y > -1460 && abs(mo.pos.z) < 1, RW(mo)); Next(); }
		// the roof, over the kerb: the drop
		if (S()) { Pose(mo, 3488, -1680, 90); mo.player.cheats &= ~CF_GODMODE; health0 = mo.health; Next(); }
		if (S() && Ahead(mo, 90, 20)) Next();                          // (stopped over the well: he drops straight)
		if (S() && Waited(40))
		{
			Check("wellDropLandsAlive", Region(mo) == "well" && abs(mo.pos.z) < 1 && mo.health == health0, RW(mo) .. String.Format("; health %d (was %d)", mo.health, health0));
			Check("wellSecretCounted", level.found_secrets == 1, Secrets());
			mo.player.cheats |= CF_GODMODE;
			Next();
		}
		WM(mo, 3512, -1512); WM(mo, 3480, -1512); WM(mo, 3420, -1512);
		if (S()) { Check("wellPrizesTaken", ArmourOf(mo) >= 200 && Ammo(mo, "Shell") >= 40, String.Format("armour %d, shells %d", ArmourOf(mo), Ammo(mo, "Shell"))); Next(); }
		// the gate from inside
		WM(mo, 3472, -1500);
		UseNow(mo, 90);
		if (S() && Waited(40)) { Check("wellGateOpensFromInside", WellGate() >= 100, String.Format("gap %.0f", WellGate())); Next(); }
		WM(mo, 3472, -1400);
		if (S()) { Check("wellOutToTheStairsFoot", mo.pos.y > -1456 && abs(mo.pos.z) < 1, RW(mo)); Next(); }
		if (S() && Waited(200)) { Check("wellGateStaysOpen", WellGate() >= 100, String.Format("gap %.0f", WellGate())); Done("map29Well"); }
	}

	// --- 25: NOW's kiosk, and the three secrets in one run ------------------------------------------------------------
	// The turn by script; through door 4 to NOW; across the square into the kiosk by its shutter's gap: the secret,
	// the megasphere; back THEN by door 4. Then the light well (from the roof) and the call office (BLANK IV hung by
	// script, stepped through): three found of three; no monster of the turn's company in the kiosk at the end.
	// AJARTEST map29Kiosk=1 checks=n failed=k.
	void Kiosk25(Actor mo)
	{
		let m = M();
		Watch();
		if (S())
		{
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			Check("kioskFourSecrets", level.total_secrets == 4 && level.found_secrets == 0, Secrets());
			let mega = First("Megasphere");
			Check("kioskMegasphereInside", mega && InKiosk(mega.pos.xy) && Things("Megasphere", 1712, 8048, 1936, 8256) == 1, mega ? Where(mega) : "none");
			m.MorningNow(PlayerPawn(mo));
			Pose(mo, 2240, 600, 90);
			Next();
		}
		if (S() && Ahead(mo, 90, 70)) { Check("kioskToNow", Region(mo) == "now", RW(mo)); Next(); }
		WM(mo, 1900, 8420); WM(mo, 1760, 8300); WM(mo, 1760, 8200);
		if (S()) { Check("kioskInThroughTheShutter", InKiosk(mo.pos.xy) && level.found_secrets == 1, RW(mo) .. "; " .. Secrets()); Next(); }
		WM(mo, 1824, 8128);
		if (S()) { Check("kioskMegasphereTaken", Things("Megasphere", 1712, 8048, 1936, 8256) == 0 && mo.health >= 200 && ArmourOf(mo) >= 200, String.Format("health %d, armour %d", mo.health, ArmourOf(mo))); Next(); }
		WM(mo, 1760, 8300); WM(mo, 2240, 8780);
		if (S() && Ahead(mo, 90, 90)) { Check("kioskBackThen", Region(mo) == "square" && level.found_secrets == 1, RW(mo)); Next(); }
		// the light well, from the roof
		if (S()) { Pose(mo, 3488, -1680, 90); Next(); }
		if (S() && Ahead(mo, 90, 20)) Next();
		if (S() && Waited(40)) { Check("kioskRunWell", level.found_secrets == 2, Secrets()); Next(); }
		// the call office: BLANK IV into the site frame by script, stepped through
		if (S()) { Carry(b4); madeDoor = b4; Vector2 p = Off(SITE_FRAME, 40); Pose(mo, p.x, p.y, InAngle(SITE_FRAME) + 180); h.UseFrame(F(SITE_FRAME), mo); Next(); }
		if (S() && Ahead(mo, 180, 24)) { Check("kioskRunCallOffice", Region(mo) == "call office", RW(mo)); Next(); }
		if (S() && Waited(5)) { Check("threeOfFourSecretsFound", level.found_secrets == 3 && level.total_secrets == 4, Secrets()); Next(); }     // (the fourth, the cold store's: map29towntest.zs)
		// the turn's company: none in the kiosk
		if (S() && (m.turnAt >= 0 && level.maptime - m.turnAt > LAST_WAVE + 35 * 20))
		{
			Check("kioskNoMonsterInIt", MonstersIn(1712, 8048, 1936, 8256) == 0, String.Format("%d", MonstersIn(1712, 8048, 1936, 8256)));
			Done("map29Kiosk");
		}
	}

	// --- 26: pictures of the second version (tools/smoke_MAP29_26.cfg: one every 40 tics, each posed 35 before) ------
	// 1 the hoarding's gap from the street at night; 2 the same at a slant; 3 the site: the frame and its plate; 4 the
	// trestle with BLANK IV, the lamp; 5 the Stray door open onto the call office (BLANK IV hung by script at 162);
	// 6 the call office from the Stray door's side; 7 from the front door's side (the Stray door open: the site); 8 the
	// counter and the prizes; 9 the east wall, the Stray place shut again; 10 the bench under the clock; 11 the porch
	// from the street, the front door open (by script at 395, as USE from inside does); 12 the light well from the kerb,
	// looking down; 13 from the stair's foot through the bars; 14 inside it, looking north at the gate and the window;
	// 15 its south end (the downpipe, the drain, the dustbin); 16 NOW's kiosk from the square; 17 its shutter close;
	// 18 inside it; the morning by script at 722: 19 the gap by day; 20 the site by day.
	void Pictures26(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; FindDoors(); }
		if (tic == 5) Pose(mo, 2150, -2216, 180, -4);
		if (tic == 45) Pose(mo, 2110, -2120, 235, -4);
		if (tic == 85) Pose(mo, 2010, -2010, 195, -2);
		if (tic == 125) Pose(mo, 1940, -2280, 85, 2);
		if (tic == 162) { Carry(b4); Vector2 p = Off(SITE_FRAME, 40); Pose(mo, p.x, p.y, 180); h.UseFrame(F(SITE_FRAME), mo); }
		if (tic == 165) Pose(mo, 1990, -2048, 180, 2);
		if (tic == 205) Pose(mo, 2598, -848, 180, 2);
		if (tic == 245) Pose(mo, 2460, -848, 0, 2);
		if (tic == 285) Pose(mo, 2560, -812, 235, 12);
		if (tic == 325) Pose(mo, 2470, -848, 0, 2);
		if (tic == 365) Pose(mo, 2465, -860, 280, 2);
		if (tic == 395) level.ExecuteSpecial(12, mo, null, false, CALL_DOOR, 16, 105, 0, 0);
		if (tic == 405) Pose(mo, 2330, -848, 0, -2);
		if (tic == 445) Pose(mo, 3488, -1624, 90, 56);
		if (tic == 485) Pose(mo, 3424, -1380, 270, 6);
		if (tic == 525) Pose(mo, 3480, -1596, 90, -6);
		if (tic == 565) Pose(mo, 3488, -1480, 270, 14);
		if (tic == 605) Pose(mo, 1800, 8440, 265, -2);
		if (tic == 645) Pose(mo, 1760, 8296, 270, -14);
		if (tic == 685) Pose(mo, 1760, 8236, 300, 4);
		if (tic == 722) m.MorningNow(PlayerPawn(mo));
		if (tic == 725) Pose(mo, 2150, -2216, 180, -4);
		if (tic == 765) Pose(mo, 1940, -2280, 85, 2);
		mo.vel = (0, 0, 0);
		if (tic == 840) Done("map29Pictures26");
	}

	// --- 27: pictures of the way in told by things and the small mends (tools/smoke_MAP29_27.cfg: one every 40 tics,
	// each posed 35 before). At night: 1 the porch's board as he reads it, before the great doors; 2 the porch from up
	// the street (the board, the wicket, the bench and VAULT OPENS); 3 the archway's board from across the street; 4 the
	// same close; 5 the yard's board by the stair's door, from the yard; 6 the same from the way across the yard; 7 the
	// plank walk from the stair's top (the lamp at the lantern's end); 8 the walk from the lantern's end back to the stair;
	// 9 the works order from 48 away; 10 the hoarding's scaffold board from the street at a slant of 40 degrees; 11 the
	// light well from the kerb; 12 in the well, the bulkhead and the pool. The morning by script at 482; by day: 13 the
	// square from the gate; 14 the square from inside, looking west; 15 looking north-east; 16 a street lamp close;
	// then VIOLET taken and his company kept (2026-12-11; at TAKING27, below): 17..24.
	static const double X27[] = { 2410, 2330, 2180, 2330, 3352, 3150, 2848, 3040, 1023, 2167, 3488, 3448, 2288, 2240, 2000, 2134 };
	static const double Y27[] = { -2752, -2640, -1290, -1336, -1250, -1240, -1480, -1736, -696, -2083, -1624, -1590, -40, 120, 300, -848 };
	static const double A27[] = { 0, 322, 348, 0, 270, 334, 300, 127, 0, 220, 90, 80, 90, 160, 30, 207 };
	static const double P27[] = { -4, 0, -2, -6, 0, 0, 8, 4, -18, -6, 56, -24, -4, -4, -4, 8 };
	const SHOTS27 = 16;
	const MORNING27 = 482;
	void Pictures27(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; }
		int k = (tic - 5) / 40;
		if (tic >= 5 && (tic - 5) % 40 == 0 && k < SHOTS27)
		{
			Pose(mo, X27[k], Y27[k], A27[k], P27[k]);
			Info(String.Format("view %d at (%.0f, %.0f) facing %.0f", k + 1, X27[k], Y27[k], A27[k]));
		}
		if (tic == MORNING27) m.MorningNow(PlayerPawn(mo));
		if (tic > MORNING27 && tic < TAKING27)                            // nobody in the day's pictures
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		// VIOLET's company as it comes (2026-12-11), kept (he is no target: they fight each other): VIOLET taken at
		// TAKING27, then 17 the lobby from VIOLET's place (beat 1 coming); 18 from the vault; 19 from the vault's door; 20
		// the hall from the landing (beat 2); 21 the hall and the gallery from the lobby; 22 the well from the lobby's edge;
		// 23, 24 the hall from the landing some twelve seconds after beat 2 (beat 3: the cacodemons, the arch-vile)
		if (tic == TAKING27) { h.keepAmbushers = true; PoseS(mo, 1560, 320, 0); }
		if (tic == TAKING27 + 5) PressUse(mo, 0);
		if (tic == TAKING27 + 10) { Info(String.Format("VIOLET taken: %d", h.carried != null)); PoseS(mo, 1560, 320, 180); }
		for (int j = 0; j < AFTER27; j++)
			if (tic == 5 + 40 * K27[j]) { PoseS(mo, AX27[j], AY27[j], AA27[j], AP27[j]); Info(String.Format("view %d after the taking", 18 + j)); }
		for (int j = 0; j < AFTER27; j++)
			if (tic > 5 + 40 * K27[j] && tic < 45 + 40 * K27[j]) mo.pitch = AP27[j];
		mo.vel = (0, 0, 0);
		if (k >= 0 && k < SHOTS27) mo.pitch = P27[k];
		if (tic == 1285) Done("map29Pictures27");
	}
	const TAKING27 = 645;
	const AFTER27 = 7;
	static const int K27[] = { 17, 18, 19, 20, 21, 30, 31 };
	static const double AX27[] = { 1400, 1290, 1040, 1100, 1056, 1040, 1040 };
	static const double AY27[] = { 320, 320, 464, 440, 520, 464, 464 };
	static const double AA27[] = { 180, 200, 230, 170, 190, 165, 200 };
	static const double AP27[] = { 0, 0, 0, -6, 30, -10, 0 };

	// --- 28: the call office's front door, his way (Vadim's third play, 2026-12-11: "I got to Phone Exchange, go out
	// and go back, and now I cannot open this door anymore and looks like there's no way out"). BLANK IV hung in the site
	// frame by script, then real movement and real USE: in by the Stray door, which goes; USE from inside opens the front
	// door; out onto the porch; back in while it stands open; it shuts by itself with him inside; USE from inside opens
	// it again (until 2026-12-11 the line was spent after one use); out; it shuts; from the street USE and a walk open
	// nothing. AJARTEST map29CallDoor=1 checks=n failed=k.
	int openedAt;
	bool CallDoorRepeats()
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 12 && l.args[0] == CALL_DOOR) return (l.flags & Line.ML_REPEAT_SPECIAL) && (l.activation & SPAC_Use) && !(l.activation & SPAC_MUse);
		}
		return false;
	}
	void CallDoor28(Actor mo)
	{
		Watch();
		if (S())
		{
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			Check("callDoorShutAtTheStart", CallDoor() < 1, String.Format("gap %.0f", CallDoor()));
			Check("callDoorLineRepeatableByThePlayerOnly", CallDoorRepeats(), "");
			Carry(b4); madeDoor = b4;
			Vector2 p = Off(SITE_FRAME, 40);
			Pose(mo, p.x, p.y, InAngle(SITE_FRAME) + 180);
			h.UseFrame(F(SITE_FRAME), mo);
			Next();
		}
		if (S() && Ahead(mo, 180, 24)) { Check("callInByTheStrayDoor", Region(mo) == "call office", RW(mo)); Next(); }
		WM(mo, 2540, -848);
		if (S() && goneAt && Waited(5))
		{
			Check("callStrayDoorGoneTheFrontDoorTheOnlyWayOut", Walled(CALL, "AJDR7") && CallDoor() < 1 && Region(mo) == "call office",
				LineWords(CALL) .. String.Format("; gap %.0f; ", CallDoor()) .. RW(mo));
			Next();
		}
		// the first USE from inside: it opens
		WM(mo, 2470, -848);
		UseNow(mo, 180);
		if (S() && Waited(55)) { openedAt = level.maptime; Check("callFirstUseFromInsideOpens", CallDoor() >= 90, String.Format("gap %.0f", CallDoor())); Next(); }
		// out onto the porch, and back in while it stands open
		WM(mo, 2404, -848);
		if (S()) { Check("callOutOnThePorchWhileOpen", Region(mo) == "street" && mo.pos.x < 2420 && CallDoor() >= 90, RW(mo) .. String.Format("; gap %.0f", CallDoor())); Next(); }
		WM(mo, 2470, -848);
		if (S())
		{
			Check("callBackInWhileItStandsOpen", Region(mo) == "call office" && CallDoor() >= 90,
				RW(mo) .. String.Format("; gap %.0f, %d tics after it was found open", CallDoor(), level.maptime - openedAt));
			Next();
		}
		// it shuts by itself behind him: he is inside
		if (S() && (CallDoor() < 1 || Waited(400))) { Check("callShutsByItselfWithHimInside", CallDoor() < 1 && Region(mo) == "call office", RW(mo) .. String.Format("; gap %.0f", CallDoor())); Next(); }
		Pause(10);
		// the second USE from inside: it opens again (where he was shut in)
		UseNow(mo, 180);
		if (S() && Waited(55)) { Check("callSecondUseFromInsideOpensAgain", CallDoor() >= 90, String.Format("gap %.0f; %s", CallDoor(), SaidNow())); Next(); }
		WM(mo, 2404, -848);
		if (S()) { Check("callOutAgain", Region(mo) == "street" && mo.pos.x < 2420, RW(mo)); Next(); }
		if (S() && (CallDoor() < 1 || Waited(400))) { Check("callShutsByItselfAgain", CallDoor() < 1, String.Format("gap %.0f after %d tics", CallDoor(), Age())); Next(); }
		// from the street: USE does nothing, a walk at it goes nowhere
		if (S()) { Pose(mo, 2414, -848, 0); h.said = ""; PressUse(mo, 0); Next(); }
		if (S() && Waited(40)) { Check("callStreetUseOpensNothing", CallDoor() < 1, String.Format("gap %.0f; %s", CallDoor(), SaidNow())); Next(); }
		if (S() && Ahead(mo, 0, 40)) { Check("callNoWayInFromTheStreet", Region(mo) == "street", RW(mo)); Next(); }
		if (S()) Done("map29CallDoor");
	}

	// --- 29: NOW's old bus free-standing, and the lane behind it (tools/smoke_MAP29_29.cfg: one every 40 tics, each posed
	// 35 before) ---------------------------------------------------------------------------------------------------------
	// (NOW's points: MAP22's + (2176, 8896).) 1 his spot in bus.png, by door 1 looking north-west at the bus's front
	// end; 2 the bus from the square, 496 south of it; 3 its front (west end) from the west pocket; 4 its back (east end)
	// from the east pocket; 5 its south-west corner from 100 away at 45 degrees; 6 its south-east corner the same; 7 the
	// strip behind it from its west end; 8 from its east end; 9 door 7 from 140 along the strip; 10 door 8 at a slant;
	// 11 the west pocket's north end looking south-east over the square; 12 the east pocket from the shelter.
	void Pictures29(Actor mo)
	{
		if (tic == 1) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; }
		if (tic == 5) Pose(mo, 1876, 8786, 130);
		if (tic == 45) Pose(mo, 2176, 8400, 90, -4);
		if (tic == 85) Pose(mo, 1616, 8968, 0);
		if (tic == 125) Pose(mo, 2736, 8968, 180);
		if (tic == 165) Pose(mo, 1705, 8825, 45);
		if (tic == 205) Pose(mo, 2647, 8825, 135);
		if (tic == 245) Pose(mo, 1640, 9064, 0);
		if (tic == 285) Pose(mo, 2712, 9064, 180);
		if (tic == 325) Pose(mo, 2506, 9074, 190, -6);
		if (tic == 365) Pose(mo, 2090, 9076, 200);
		if (tic == 405) Pose(mo, 1630, 9070, 305, -4);
		if (tic == 445) Pose(mo, 2560, 8730, 70, -4);
		// the lane behind it (Vadim's fourth play, 2026-12-11: "why this side is different now?"): 13 his spot (bus2.png:
		// the west pocket by the bus's front, east along the strip); 14 the lane from its west end; 15 from its east end;
		// 16 from its north wall at the bus; 17 from the square over the bus; 18 the bus gate's leaf, down; 19 the porch
		// and the stone under it; 20 from the west pocket's corner, north-east into the lane
		if (tic == 485) Pose(mo, 1650, 9066, 5);
		if (tic == 525) Pose(mo, 1590, 9220, 0, -2);
		if (tic == 565) Pose(mo, 2770, 9220, 180, -2);
		if (tic == 605) Pose(mo, 2176, 9326, 270, -4);
		if (tic == 645) Pose(mo, 2176, 8560, 90, -8);
		if (tic == 685) Pose(mo, 2400, 9196, 90, -4);
		if (tic == 725) Pose(mo, 2600, 9180, 60, -6);
		if (tic == 765) Pose(mo, 1560, 8870, 60, -4);
		mo.vel = (0, 0, 0);
		if (tic == 840) Done("map29Pictures29");
	}

	// --- 30, 31: the houses over the square (map_secondfix THE SKY OVER THE SQUARE; Vadim's note of 2026-12-11, "still
	// not fixed - sky overlaps the buildings"): views from where he can stand, posed at 40 n + 5 and shot at 40 n + 40
	// (tools/smoke_MAP29_30.cfg, _31.cfg: the first shot at 80). 30 by day (the morning by script at tic 2, the company
	// gone at tic 3), all of them; 31 at night, those marked N (night: true).
	Array<double> hx, hy, ha, hp;
	Array<bool> hn;
	void HV(double x, double y, double a, double p, bool night = false) { hx.Push(x); hy.Push(y); ha.Push(a); hp.Push(p); hn.Push(night); }
	void HouseViews()
	{
		HV(1950, 330, 315, -8, true);       //  1 his view (sky.png): from the square south-east over the fence's window
		HV(2030, 360, 270, -8);             //  2 from the square's middle: south (the kiosk's storey, the window)
		HV(2030, 360, 315, -8, true);       //  3 south-east (the window, the east house's corner)
		HV(2030, 360, 0, -8);               //  4 east (the east house over the first-aid post, the shelter)
		HV(2030, 360, 180, -8);             //  5 west (the museum's storeys, its porch)
		HV(2030, 360, 225, -8);             //  6 south-west (the museum and the south houses' corner)
		HV(1700, 600, 270, -6);             //  7 from the north-west, south along the museum's wall over its porch
		HV(2300, 416, 180, -8);             //  8 before the first-aid post, west
		HV(2300, 416, 225, -8);             //  9 the same, south-west
		HV(2530, 640, 270, -30);            // 10 the shelter's open bay, south, looking up (the arcade)
		HV(2530, 640, 225, -20);            // 11 the same, south-west
		HV(2528, 700, 270, -14);            // 12 the shelter's fascia and the house over it, from 140
		HV(1824, 330, 270, -10, true);      // 13 the kiosk from 200 with the storey over it
		HV(1824, 150, 270, -35);            // 14 the kiosk close, looking up
		HV(1624, 780, 0, -6);               // 15 from the west pocket's outer wall, east across the bus's front end
		HV(1624, 780, 270, -28);            // 16 the same, south, looking up at the house over the pocket's wall
		HV(2728, 780, 180, -6);             // 17 from the east pocket's outer wall, west across the bus's back
		HV(2728, 780, 225, -16);            // 18 the same, south-west
		HV(2176, 880, 270, -45);            // 19 from the strip behind the bus, south over the bus
		HV(1800, 876, 20, -6);              // 20 the same, east-north-east along the lane's fence
		HV(2224, -100, 90, -6, true);       // 21 from the forecourt north through the fence and the gate
		HV(2224, -1000, 90, -4);            // 22 from the street north to the square
		HV(2123, 194, 240, -25);            // 23 the window's west corner (2048, 64) from 150 inside the square
		HV(2325, 194, 300, -25);            // 24 the window's east corner (2400, 64) from 150
		// the west pocket's outer part (x 1536..1600, y 656..752) and the museum's north end, 128 long over it
		HV(1552, 736, 0, -6);               // 25 from the outer part's far corner (as far as he stands), east over the bus's front end
		HV(1552, 736, 338, -6);             // 26 the same, east-south-east
		HV(1700, 800, 270, -24);            // 27 from the bus's front end, south at the museum's north end
		// bus 10's doors by day (Vadim's fourth play, 2026-12-11: "what are those pictures on the doors"): its shut
		// folding doors behind the rolled-up blinds (AJ29BO), and MAP28's plates beside the doors, MAP28's sheet
		HV(1800, 590, 50, -4);              // 28 his view (his note: doors 1 to 3 at a slant, the bus's front on the left)
		HV(1984, 504, 90, -2);              // 29 door 2 from 200 straight on, doors 1 and 3 beside it
		HV(1984, 644, 90, 0);               // 30 door 2 from 60
		HV(2176, 600, 90, 0);               // 31 door 3 and its plate beside it, door 4 beyond
		HV(2272, 600, 90, 0);               // 32 door 4 and its plate N4 beside it (no plate over the doors)
		HV(2656, 600, 270, 0);              // 33 the shelter's timetable (MAP28's sheet)
		// the square as MAP22's THEN (task square-29, 2026-12-13): his standpoint, behind the bus's east end, west along
		// its back (the lane walked, the depot's range on the right, the houses over the west end)
		HV(2640, 896, 180, -4);             // 34 his standpoint: behind the bus's east end, west along its back
	}
	Array<int> hk;
	void PicturesHouses(Actor mo, bool day)
	{
		if (tic == 1)
		{
			mo.bDontThrust = true;
			mo.player.cheats |= CF_NOTARGET;
			HouseViews();
			for (int i = 0; i < hx.Size(); i++) if (day || hn[i]) hk.Push(i);
		}
		if (day && tic == 2) M().MorningNow(PlayerPawn(mo));
		if (day && tic == 3)
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		int n = (tic - 45) / 40;
		if (tic >= 45 && (tic - 45) % 40 == 0 && n < hk.Size())
		{
			int k = hk[n];
			Pose(mo, hx[k], hy[k], ha[k], hp[k]);
			Info(String.Format("view %d at (%.0f, %.0f) angle %.0f, shot at tic %d", k + 1, hx[k], hy[k], ha[k], tic + 35));
		}
		mo.vel = (0, 0, 0);
		if (tic == 45 + 40 * hk.Size()) Done(day ? "map29Pictures30" : "map29Pictures31");
	}

	// --- 16: pictures --------------------------------------------------------------------------------------------------
	void Pictures16(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; h.keepAmbushers = true; mo.player.cheats |= CF_NOTARGET; Pose(mo, 2288, -150, 90); }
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
		if (tic == 645) Pose(mo, 2336, -40, 90, -24);                    // 11 at 680: the street clock (MAP22's place)
		if (tic == 685) PoseS(mo, 1100, 320, 0, -38);                    // 12 at 720: the lobby's clock
		if (tic == 725) Pose(mo, 2250, -2648, 0, -28);                   // 13 at 760: the safe deposit's clock
		if (tic == 765) PoseS(mo, 1200, 448, 0, 6);                      // 14 at 800: the time lock's plate
		if (tic == 805) Pose(mo, 2176, -112, 180, -6);                   // 15 at 840: the first-aid post
		if (tic == 845) Pose(mo, 1824, -560, 270, 24);                   // 16 at 880: the dock's consignment
		if (m && m.Waiting()) return;
		mo.vel = (0, 0, 0);
		if (tic == 900) Done("map29Pictures");
	}

	// =================================================================================================================
	// stage 2: the night's work (map_secondfix THE NIGHT'S WORK; the door rules are the fitter's lab's, fitter.zs)
	// =================================================================================================================
	const WALKKEY = 0x1900;
	const SHEET_TID = 2997;
	AjarDoor b1, b2, b3, b4;
	int kills, killsSquare;            // the company (modes 1, 2), killed by the test as it comes: see Safe
	Vector2 shopFront;

	void FindDoors()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (d.args[1] == AjarBlank.BLANK1) b1 = d;
			else if (d.args[1] == AjarBlank.BLANK2) b2 = d;
			else if (d.args[1] == AjarBlank.BLANK3) b3 = d;
			else if (d.args[1] == AjarBlank.BLANK4) b4 = d;
			else if (d.args[1] == 5) violet = d;
		}
	}
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	AjarPattern Pat(int id)
	{
		let it = ThinkerIterator.Create("AjarPattern");
		AjarPattern p;
		while (p = AjarPattern(it.Next())) if (p.args[0] == id) return p;
		return null;
	}
	AjarFitterStand Stand(int tid)
	{
		let it = ThinkerIterator.Create("AjarFitterStand");
		AjarFitterStand s;
		while (s = AjarFitterStand(it.Next())) if (s.tid == tid) return s;
		return null;
	}
	Vector2 Mouth(int id) { Line l = L(id); return l ? (l.v1.p + l.v2.p) / 2 : (0, 0); }
	Vector2 Inward(int id) { Line l = L(id); if (!l) return (1, 0); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id, string mid) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid; }
	string LineWords(int id)
	{
		Line l = L(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: portal to %d, %s, mid %s", id, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open",
			TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
	}
	bool SpentAt(int id, AjarDoor d) { let s = AjarBlank.Spent(id); return !Pat(id) && !F(id) && s && s.owner == d && s.tid == id && s.pattern; }
	string Hand() { return h.carried ? h.carried.Label() : "-"; }
	string SaidNow() { return "said: " .. h.said; }
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d, frame %d, carried %d (hand %d), %s", d.Label(), d.args[0], d.args[1],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.bInvisible ? "hidden" : "shown");
	}
	string Region(Actor a)
	{
		Vector2 p = a.pos.xy;
		double z = a.pos.z, x = p.x - SDX, y = p.y - SDY;
		if (p.x >= 560 && p.x <= 1072 && p.y >= -1168 && p.y <= -400) return "shop";
		if (p.x >= 1088 && p.x <= 1984 && p.y >= -784 && p.y <= -464) return "dock";
		if (p.x >= 2416 && p.x <= 2864 && p.y >= -256 && p.y <= 0) return "night";
		if (x >= 0 && x <= 768 && y >= 640 && y <= 832 && z > 150) return "gallery";
		if (x >= 0 && x <= 768 && y >= 0 && y <= 640 && z > -50 && z < 100) return "hall";
		if (x > 768 && x <= 1296 && y >= -112 && y <= 640) return "lobby";      // the well and its stairs, the lobby
		if (x > 1296 && x <= 1632 && y >= 160 && y <= 480) return "vault";
		if (p.x >= 1792 && p.x <= 2032 && p.y >= -2304 && p.y <= -1792) return "site";
		if (p.x >= 2436 && p.x <= 2604 && p.y >= -1088 && p.y <= -672) return "call office";
		if (p.x >= 3408 && p.x <= 3568 && p.y >= -1616 && p.y <= -1472) return "well";
		if (p.x >= 2048 && p.x <= 2480 && p.y >= -2944 && p.y <= 64) return "street";
		if (p.y > Map29.NOW_Y) return "now";
		if (p.x >= 1536 && p.x <= 2816 && p.y > 64 && p.y <= 1152) return "square";
		return "elsewhere";
	}
	string RW(Actor mo) { return Region(mo) .. " " .. Where(mo) .. "; hand " .. Hand(); }

	// a door in the hand by script (the rules' mode and the set-ups): taken from where it is
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		let s = AjarFitter.StandOf(d);
		if (s) s.door = null;
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void LeanAt(AjarDoor d, double x, double y, double ang)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
	}
	void CutBy(Actor mo, AjarDoor d, int id) { Carry(d); AjarFitter.UsePattern(h, Pat(id), mo); }
	void HangBy(Actor mo, AjarDoor d, int id) { Carry(d); h.UseFrame(F(id), mo); }
	// the three lines by script: BLANK I cut at 150 and hung in 104, BLANK II at 152 in 102, BLANK III at 151 in 105
	void HangTheLines(Actor mo)
	{
		CutBy(mo, b1, 150); HangBy(mo, b1, 104);
		CutBy(mo, b2, 152); HangBy(mo, b2, 102);
		CutBy(mo, b3, 151); HangBy(mo, b3, 105);
		h.carried = null;
	}

	// The company in modes 1 and 2: the ambushers are kept (AjarHandler.keepAmbushers), the player is god and not a
	// target, and each monster is killed by the test the moment it comes (counted: in the square, the turn's; elsewhere
	// VIOLET's), so that none stands in the walker's way.
	int residents;
	bool safeOnce;
	void Safe()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> now;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) now.Push(a);
		for (int i = 0; i < now.Size(); i++)
		{
			a = now[i];
			if (!safeOnce) residents++;                  // (placed in the map, not come: none expected)
			else if (a.pos.y > FENCE_Y) killsSquare++; else kills++;
			Info(String.Format("the company: %s at (%.0f, %.0f) at t=%d, killed by the test", a.GetClassName(), a.pos.x, a.pos.y, level.maptime));
			a.DamageMobj(null, null, a.health + 1000, 'None', DMG_FORCED | DMG_THRUSTLESS);
		}
		safeOnce = true;
	}

	// --- steps: each of these is one or more steps of S() ------------------------------------------------------------
	void W(Actor mo, Vector2 p, int limit = 400)
	{
		if (S() && Go(mo, p, limit))
		{
			if ((mo.pos.xy - p).Length() > 24) Check(String.Format("reached_%.0f_%.0f", p.x, p.y), false, RW(mo));
			Next();
		}
	}
	void WM(Actor mo, double x, double y, int limit = 400) { W(mo, (x, y), limit); }
	void WS(Actor mo, double x, double y, int limit = 400) { W(mo, SP(x, y), limit); }
	void Pause(int n) { if (S() && Waited(n)) Next(); }
	void UseNow(Actor mo, double ang) { if (S()) { mo.vel.xy = (0, 0); h.said = ""; PressUse(mo, ang); Next(); } }
	bool Ahead(Actor mo, double ang, int n)
	{
		if (Age() == 0) mo.angle = ang;
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = WALKKEY;
		pp.HandleMovement();
		if (Age() < n) return false;
		mo.vel.xy = (0, 0);
		return true;
	}
	// a real USE at frame or pattern id, from 40 in front of its line (walked to, or in mode 3 posed there)
	bool posing;
	void UseAt(Actor mo, int id)
	{
		if (posing) { if (S()) { Vector2 p = Off(id, 40); Pose(mo, p.x, p.y, InAngle(id) + 180); Next(); } }
		else W(mo, Off(id, 40), 500);
		UseNow(mo, InAngle(id) + 180);
		Pause(2);
	}
	// take the leaning door d (a real USE from 50 before it, facing it)
	void TakeAt(Actor mo, string name, AjarDoor d, double x, double y, double ang)
	{
		WM(mo, x - 50 * cos(ang), y - 50 * sin(ang));
		UseNow(mo, ang);
		Pause(2);
		if (S()) { Check(name, d && h.carried == d, SaidNow() .. "; " .. RW(mo)); Next(); }
	}
	void Cut(Actor mo, string name, int id, AjarDoor d, string label)
	{
		UseAt(mo, id);
		if (S())
		{
			Check(name, d && d.args[0] == id && SpentAt(id, d) && h.carried == d && d.Label() == label && d.bInvisible,
				SaidNow() .. "; " .. DoorS(d) .. "; " .. LineWords(id));
			Next();
		}
	}
	void Hang(Actor mo, string name, int id, AjarDoor d, int far, AjarDoor after = null)
	{
		UseAt(mo, id);
		if (S())
		{
			Check(name, d && d.frame == F(id) && LinkedTo(id, far) && LinkedTo(far, id) && h.carried == after,
				SaidNow() .. "; " .. DoorS(d) .. "; " .. LineWords(id) .. "; hand " .. Hand());
			Next();
		}
	}
	// walk into hung door id from 40 before it, and on: where it comes out
	void Through(Actor mo, string name, int id, string to)
	{
		W(mo, Off(id, 40), 500);
		if (S() && Ahead(mo, InAngle(id) + 180, 20)) Next();
		if (S()) { Check(name, Region(mo) == to, RW(mo)); Next(); }
	}
	// the stand tid: a real USE from 34 before it, facing it
	void UseStandAt(Actor mo, int tid)
	{
		let s = Stand(tid);
		Vector2 p = s ? s.pos.xy + Actor.AngleToVector(s.angle) * 34 : (0, 0);
		if (posing) { if (S()) { Pose(mo, p.x, p.y, s.angle + 180); Next(); } }
		else W(mo, p, 400);
		UseNow(mo, s ? s.angle + 180 : 0);
		Pause(2);
	}

	// --- routes (real movement) ----------------------------------------------------------------------------------------
	// (round MAP08's crate in the middle of the dock, x 1600..1728, y -688..-560, 48 high)
	void StreetToShop(Actor mo)
	{
		// (from the bench, where he starts or stood up after the wait: off its front, round its east end, south)
		if (S() && (mo.pos.y < -450 || Go(mo, (2288, -116)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2372, -116)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2372, -250)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2300, -400)))) Next();
		WM(mo, 2200, -600); WM(mo, 2040, -624); WM(mo, 1760, -544); WM(mo, 1580, -544); WM(mo, 1150, -576); WM(mo, 1000, -576);
		if (S()) { Check("inTheShop" .. ++legs, Region(mo) == "shop", RW(mo)); Next(); }
	}
	void ShopToStreet(Actor mo)
	{
		WM(mo, 1000, -576); WM(mo, 1150, -576); WM(mo, 1580, -544); WM(mo, 1760, -544); WM(mo, 2040, -624); WM(mo, 2200, -620);
		if (S()) { Check("onTheStreet" .. ++legs, Region(mo) == "street", RW(mo)); Next(); }
	}
	// the archway, the yard, the stair to the roofs, the lantern, its drop into the gallery
	void StreetToGallery(Actor mo, string name)
	{
		WM(mo, 2200, -1232); WM(mo, 2380, -1232); WM(mo, 2900, -1232); WM(mo, 3456, -1300); WM(mo, 3456, -1408);
		WM(mo, 2848, -1408); WM(mo, 2848, -1540);
		if (S()) { Check(name .. "OnTheRoofs", mo.pos.z > 319 && mo.pos.z < 323, RW(mo)); Next(); }   // (the roof, 320, or
		                                                                   // the fitters' plank walk on it, 2 up: map_secondfix.WALK)
		WM(mo, 3064, -1700); WM(mo, 3064, -1940); WM(mo, 3064, -2120);
		Pause(15);
		if (S()) { Check(name .. "DroppedIntoTheGallery", Region(mo) == "gallery" && abs(mo.pos.z - 160) < 1, RW(mo)); Next(); }
	}
	void GalleryToHall(Actor mo, string name)
	{
		WS(mo, 384, 720); WS(mo, 384, 560);
		Pause(15);
		if (S()) { Check(name .. "DroppedIntoTheHall", Region(mo) == "hall" && abs(mo.pos.z) < 1, RW(mo)); Next(); }
	}
	void HallToLobby(Actor mo, string name)
	{
		WS(mo, 700, 320); WS(mo, 860, 320);
		Pause(20);
		if (S()) { Check(name .. "DroppedIntoTheWell", abs(mo.pos.z + 192) < 1, RW(mo)); Next(); }
		WS(mo, 992, 100); WS(mo, 992, 464); WS(mo, 1140, 464);
		if (S()) { Check(name .. "UpInTheLobby", Region(mo) == "lobby" && abs(mo.pos.z) < 1, RW(mo)); Next(); }
	}
	void Bench(Actor mo, string name)
	{
		WM(mo, 2300, -200); WM(mo, 2288, -190);
		Pause(3); UseNow(mo, 90); Pause(10); UseNow(mo, 90);
		if (S()) { Check(name .. "WaitBegins", M().waitFrom >= 0, SaidNow()); Next(); }
		if (S() && M().morning) { Check(name .. "Morning", Map29.MorningHasCome(), SaidNow()); Next(); }
		Pause(80);                                                      // (the gate comes down)
	}
	void Vault(Actor mo, string name)
	{
		WS(mo, 1240, 320); WS(mo, 1560, 320, 300);
		if (S()) { Check(name .. "InTheVault", Region(mo) == "vault", RW(mo)); Next(); }
		UseNow(mo, 0); Pause(3);
		if (S()) { Check(name .. "TookViolet", violet && h.carried == violet, SaidNow() .. "; " .. RW(mo)); Next(); }
		WS(mo, 1140, 320);
	}
	void WayOut(Actor mo, string name)
	{
		WM(mo, 2224, -330); WM(mo, 2690, -320); WM(mo, 2690, -128);
		if (S())
		{
			Line l = L(190);
			Check(name .. "BrassFrameFound", l != null && Region(mo) == "night", RW(mo));
			homeAt = l ? (l.v1.p + l.v2.p) / 2 : mo.pos.xy;
			Next();
		}
		W(mo, homeAt - (40, 0));
		UseNow(mo, 0); Pause(5);
		if (S())
		{
			Check(name .. "VioletInTheBrassFrame", violet && violet.frame && violet.frame.args[0] == 190 && !h.carried && h.wayOutBuilt, SaidNow());
			homeIn = homeAt + (120, 0);
			exiting = true;
			Next();
		}
	}
	int legs, hang3At;

	// --- 1: the level played ---------------------------------------------------------------------------------------------
	void Play1(Actor mo)
	{
		if (exiting) { Go(mo, homeIn, 100000); return; }
		if (S())
		{
			mo.bDontThrust = true;
			h.keepAmbushers = true;
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			Check("start", (mo.pos.xy - (2288, -150)).Length() < 1 && !h.carried && M().seat == M().gateBench, RW(mo));
			Check("threeBlanksInTheRack", b1 && b2 && b3 && AjarBlank.Uncut(b1) && AjarBlank.Uncut(b2) && AjarBlank.Uncut(b3) && h.blanks == 5
				&& Region(b1) == "shop" && Region(b2) == "shop" && Region(b3) == "shop", DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3));
			Check("threePatternsThreeBays", Pat(150) && Pat(151) && Pat(152) && F(104) && F(102) && F(105) && Stand(301) && Stand(302) && Stand(303)
				&& Walled(150, "AJPN0") && Walled(151, "AJPN1") && Walled(152, "AJPN2"), LineWords(150) .. "; " .. LineWords(151) .. "; " .. LineWords(152));
			Next();
		}
		if (h.keepAmbushers) Safe();
		// the works order, on the way to the blanks
		StreetToShop(mo);
		WM(mo, 1010, -696); UseNow(mo, 0); Pause(2);
		if (S())
		{
			Check("theWorksOrderSays", h.said == Map29.SHEET_WORDS, SaidNow());
			Check("theWorksOrderTellsTheTime", h.said.IndexOf(SHEET_TIME) >= 0, SaidNow());
			Check("theWorksOrderTellsCutAndHung", h.said.IndexOf(SHEET_PLAIN) >= 0 && h.said.IndexOf(SHEET_BLUE) >= 0 && h.said.IndexOf(SHEET_RED) >= 0, SaidNow());
			Check("theWorksOrderTellsTheWayIn", h.said.IndexOf(SHEET_WAY_IN) >= 0, SaidNow());
			Next();
		}
		// BLANK I, cut at 150 (plain), by the roofs into the gallery, hung in 104: GALLERY TO SHOP
		TakeAt(mo, "tookBlankI", b1, 1040, -1024, 0);
		Cut(mo, "cutIAt150Plain", 150, b1, "BLANK I");
		ShopToStreet(mo);
		StreetToGallery(mo, "blankI");
		Hang(mo, "hungIIn104", 104, b1, 150);
		Through(mo, "through104ToTheShop", 104, "shop");
		// BLANK II through it, cut at 152 (BLUE), down the gallery's gap, hung in 102: HALL TO GALLERY
		TakeAt(mo, "tookBlankII", b2, 1040, -928, 0);
		Through(mo, "blankIIThrough150ToTheGallery", 150, "gallery");
		Cut(mo, "cutIIAt152Blue", 152, b2, "BLUE");
		GalleryToHall(mo, "blue");
		Hang(mo, "hungBlueIn102", 102, b2, 152);
		if (S()) { Check("workNotToldWithTwoLines", !M().workTold && M().workSays == 0); Next(); }
		Through(mo, "through102ToTheGallery", 102, "gallery");
		Through(mo, "through104ToTheShopAgain", 104, "shop");
		// BLANK III through both, cut at 151 (RED), down the hall's gap into the well, up to the lobby, hung in 105: LOBBY TO HALL
		TakeAt(mo, "tookBlankIII", b3, 1040, -832, 0);
		Through(mo, "blankIIIThrough150", 150, "gallery");
		Through(mo, "blankIIIThrough152", 152, "hall");
		Cut(mo, "cutIIIAt151Red", 151, b3, "RED");
		HallToLobby(mo, "red");
		Hang(mo, "hungRedIn105", 105, b3, 151);
		// the night's work told, once, WORK_DELAY after the third line is hung
		if (S()) { hang3At = level.maptime; Check("workNotToldAtTheHang", !M().workTold); Next(); }
		if (S() && (M().workTold || Waited(200)))
		{
			int d = M().workToldAt - hang3At;
			Check("theNightsWorkTold", M().workTold && h.said == Map29.WORK_WORDS && d >= Map29.WORK_DELAY - 8 && d <= Map29.WORK_DELAY + 8,
				String.Format("%d tics after the hang; %s", d, SaidNow()));
			Next();
		}
		// out by the lines to the bench; the wait
		Through(mo, "through105ToTheHall", 105, "hall");
		Through(mo, "through102ToTheGallery2", 102, "gallery");
		Through(mo, "through104ToTheShop3", 104, "shop");
		ShopToStreet(mo);
		Bench(mo, "play");
		// by the lines to the lobby, the vault, VIOLET
		StreetToShop(mo);
		Through(mo, "through150", 150, "gallery");
		Through(mo, "through152", 152, "hall");
		Through(mo, "through151ToTheLobby", 151, "lobby");
		Vault(mo, "play");
		// VIOLET back through the three lines, up the street, into the brass frame
		Through(mo, "violetThrough105", 105, "hall");
		Through(mo, "violetThrough102", 102, "gallery");
		Through(mo, "violetThrough104", 104, "shop");
		if (S()) { Check("violetInTheShop", h.carried == violet && Region(mo) == "shop", RW(mo)); Next(); }
		ShopToStreet(mo);
		if (S())
		{
			Check("theNightsWorkToldOnce", M().workSays == 1, String.Format("%d", M().workSays));
			Check("theTurnsCompanyCame", killsSquare >= 9, String.Format("%d of 19 so far (a wave at 2, 20 and 45 seconds), killed by the test", killsSquare));
			Info(String.Format("monsters placed in the map, killed at the start: %d", residents));
			Check("violetsCompanyCame", kills >= 1, String.Format("%d of VIOLET's 48 so far, killed by the test", kills));
			Next();
		}
		WayOut(mo, "play");
	}

	// --- 2: a recovery ------------------------------------------------------------------------------------------------
	// BLANK I carried uncut by the roofs into the gallery, down into the hall, the well and the lobby, left on stand 301;
	// out with empty hands by the service stair and the wicket; then the solver's way from there (the lab's mode 5)
	void Recovery2(Actor mo)
	{
		if (exiting) { Go(mo, homeIn, 100000); return; }
		if (S())
		{
			mo.bDontThrust = true;
			h.keepAmbushers = true;
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			Next();
		}
		if (h.keepAmbushers) Safe();
		StreetToShop(mo);
		TakeAt(mo, "tookBlankIUncut", b1, 1040, -1024, 0);
		ShopToStreet(mo);
		StreetToGallery(mo, "uncut");
		GalleryToHall(mo, "uncut");
		HallToLobby(mo, "uncut");
		UseStandAt(mo, 301);
		if (S()) { Check("uncutOnStand301", Stand(301).door == b1 && AjarBlank.Uncut(b1) && !h.carried, SaidNow()); Next(); }
		// out with empty hands: down the well's stair, up the service stair, its squeeze into the hall, the wicket
		WS(mo, 1060, 464); WS(mo, 992, 464); WS(mo, 992, 100); WS(mo, 990, 60); WS(mo, 990, -64); WS(mo, 720, -64); WS(mo, 728, 48);
		if (S()) { Check("outByTheServiceStair", Region(mo) == "hall" && !h.carried, RW(mo)); Next(); }
		WS(mo, 80, 232); WS(mo, -60, 232);
		if (S()) { Check("outByTheWicket", Region(mo) == "street", RW(mo)); Next(); }
		WM(mo, 2300, -2648); WM(mo, 2224, -2400); WM(mo, 2200, -700);
		// BLANK II cut at 150 (plain) and hung in 104
		StreetToShop(mo);
		TakeAt(mo, "tookBlankII", b2, 1040, -928, 0);
		Cut(mo, "cutIIAt150Plain", 150, b2, "BLANK II");
		ShopToStreet(mo);
		StreetToGallery(mo, "plainII");
		Hang(mo, "hungIIIn104", 104, b2, 150);
		Through(mo, "through104ToTheShop", 104, "shop");
		// BLANK III cut at 152 (BLUE) and hung in 102
		TakeAt(mo, "tookBlankIII", b3, 1040, -832, 0);
		Through(mo, "blankIIIThrough150", 150, "gallery");
		Cut(mo, "cutIIIAt152Blue", 152, b3, "BLUE");
		GalleryToHall(mo, "blueIII");
		Hang(mo, "hungBlueIn102", 102, b3, 152);
		// the bench
		Through(mo, "through102ToTheGallery", 102, "gallery");
		Through(mo, "through104ToTheShop2", 104, "shop");
		ShopToStreet(mo);
		Bench(mo, "recovery");
		// VIOLET out of the vault, hung in 105 (its far side the night room); BLANK I off the stand, through to the night room
		StreetToShop(mo);
		Through(mo, "through150", 150, "gallery");
		Through(mo, "through152", 152, "hall");
		HallToLobby(mo, "empty");
		Vault(mo, "recovery");
		Hang(mo, "violetIn105", 105, violet, 205);
		UseStandAt(mo, 301);
		if (S()) { Check("blankIOffTheStand", h.carried == b1 && !Stand(301).door && AjarBlank.Uncut(b1), SaidNow()); Next(); }
		Through(mo, "blankIThrough105ToTheNightRoom", 105, "night");
		WM(mo, 2690, -160); WM(mo, 2690, -320); WM(mo, 2380, -320); WM(mo, 2200, -620);
		// BLANK I by the roofs into the gallery again, down to the hall, cut at 151 (RED), down to the lobby, into 105
		StreetToGallery(mo, "uncutAgain");
		GalleryToHall(mo, "uncutAgain");
		Cut(mo, "cutIAt151Red", 151, b1, "RED");
		HallToLobby(mo, "redI");
		Hang(mo, "redSwappedInFor105", 105, b1, 151, violet);
		Through(mo, "violetThrough105", 105, "hall");
		Through(mo, "violetThrough102", 102, "gallery");
		Through(mo, "violetThrough104", 104, "shop");
		ShopToStreet(mo);
		if (S()) { Check("workNeverToldInTheRecovery", !M().workTold && M().workSays == 0, "two lines hung, VIOLET in 105, then the morning"); Next(); }
		WayOut(mo, "recovery");
	}

	// --- 3: the rules in this level's places (by script and real USE presses) ----------------------------------------
	void Rules3(Actor mo)
	{
		if (S()) { FindDoors(); posing = true; mo.player.cheats |= CF_NOTARGET; Next(); }
		// empty hands at each pattern: what it is
		UseAt(mo, 150);
		if (S()) { Check("pattern150EmptyHands", h.said == "A fitter's pattern.\nA blank is cut here.", SaidNow()); Next(); }
		UseAt(mo, 152);
		if (S()) { Check("pattern152EmptyHands", h.said == "A fitter's pattern, marked BLUE.\nA blank is cut here.", SaidNow()); Next(); }
		UseAt(mo, 151);
		if (S()) { Check("pattern151EmptyHands", h.said == "A fitter's pattern, marked RED.\nA blank is cut here.", SaidNow()); Next(); }
		// VIOLET at each pattern: nothing hangs
		if (S()) { Carry(violet); Next(); }
		UseAt(mo, 150);
		if (S()) { Check("nothingHangsOn150", h.said == AjarFitter.NO_HANG && h.carried == violet && !violet.frame && Pat(150) && Walled(150, "AJPN0"), SaidNow() .. "; " .. LineWords(150)); Next(); }
		UseAt(mo, 152);
		if (S()) { Check("nothingHangsOn152", h.said == AjarFitter.NO_HANG && h.carried == violet && Pat(152) && Walled(152, "AJPN2"), SaidNow()); Next(); }
		UseAt(mo, 151);
		if (S()) { Check("nothingHangsOn151", h.said == AjarFitter.NO_HANG && h.carried == violet && Pat(151) && Walled(151, "AJPN1"), SaidNow()); Next(); }
		// an uncut blank at each bay: not cut there
		if (S()) { Carry(b1); Next(); }
		UseAt(mo, 104);
		if (S()) { Check("uncutNotCutIn104", h.said == AjarFitter.NOT_IN_A_BAY && AjarBlank.Uncut(b1) && !F(104).door, SaidNow()); Next(); }
		UseAt(mo, 102);
		if (S()) { Check("uncutNotCutIn102", h.said == AjarFitter.NOT_IN_A_BAY && AjarBlank.Uncut(b1) && !F(102).door, SaidNow()); Next(); }
		UseAt(mo, 105);
		if (S()) { Check("uncutNotCutIn105", h.said == AjarFitter.NOT_IN_A_BAY && AjarBlank.Uncut(b1) && !F(105).door, SaidNow()); Next(); }
		// the stands: an uncut blank, VIOLET, then (below) a cut one
		UseStandAt(mo, 301);
		if (S()) { Check("standTakesAnUncutBlank", Stand(301).door == b1 && !h.carried && AjarBlank.Uncut(b1), SaidNow()); Next(); }
		if (S()) { Carry(violet); Next(); }
		UseStandAt(mo, 302);
		if (S()) { Check("standTakesViolet", Stand(302).door == violet && !h.carried && Walled(205, "AJDR5") && !h.wayOutBuilt, SaidNow() .. "; " .. LineWords(205)); Next(); }
		UseStandAt(mo, 301);
		if (S()) { Check("standGivesTheBlankBack", h.carried == b1 && !Stand(301).door, SaidNow()); Next(); }
		// two cut by script: BLANK I at 150 (plain), II at 152 (BLUE); a cut blank at the third pattern: nothing hangs, nothing
		// is cut; then BLANK III cut there (RED)
		if (S())
		{
			CutBy(mo, b1, 150); CutBy(mo, b2, 152);
			h.carried = null;
			Carry(b1);
			Next();
		}
		UseAt(mo, 151);
		if (S())
		{
			Check("cutBlankNothingHangsOn151", h.said == AjarFitter.NO_HANG && h.carried == b1 && b1.args[0] == 150 && Pat(151) && Walled(151, "AJPN1"),
				SaidNow() .. "; " .. LineWords(151));
			h.carried = null;
			CutBy(mo, b3, 151);
			h.carried = null;
			Check("setUpCut", b1.args[0] == 150 && b1.Label() == "BLANK I" && b2.Label() == "BLUE" && b3.Label() == "RED", DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3));
			Carry(b2);
			Next();
		}
		UseStandAt(mo, 303);
		if (S()) { Check("standTakesACutBlank", Stand(303).door == b2 && !h.carried, SaidNow()); Next(); }
		UseStandAt(mo, 302);
		if (S()) { Check("standGivesVioletBack", h.carried == violet && !Stand(302).door, SaidNow()); Next(); }
		// a pattern once cut is the far side of its door: what it says
		if (S()) { h.carried = null; Carry(b3); Next(); }
		UseAt(mo, 152);
		if (S()) { Check("spentPatternSays", h.said == "This frame is the BLUE door's far side now.\nA far side takes no door." && h.carried == b3, SaidNow() .. "; " .. LineWords(152)); Next(); }
		// bay 104 (plain): VIOLET taken; RED and BLUE refused, VIOLET stays; the plain blank swapped in
		if (S()) { h.carried = null; Carry(violet); Next(); }
		UseAt(mo, 104);
		if (S()) { Check("bay104TakesViolet", violet.frame == F(104) && LinkedTo(104, 205) && !h.wayOutBuilt && !h.carried, SaidNow()); Carry(b3); Next(); }
		UseAt(mo, 104);
		if (S()) { Check("bay104RefusesRed", h.said == "This bay is fitted for a plain door." && h.carried == b3 && violet.frame == F(104), SaidNow()); h.carried = null; b3.carried = false; Carry(b2); Next(); }
		UseAt(mo, 104);
		if (S()) { Check("bay104RefusesBlue", h.said == "This bay is fitted for a plain door." && h.carried == b2 && violet.frame == F(104), SaidNow()); h.carried = null; b2.carried = false; Carry(b1); Next(); }
		UseAt(mo, 104);
		if (S()) { Check("bay104TakesThePlainBlank", b1.frame == F(104) && h.carried == violet && LinkedTo(104, 150), SaidNow()); Next(); }
		// bay 102 (BLUE): VIOLET taken; RED and the plain blank refused; BLUE swapped in
		UseAt(mo, 102);
		if (S()) { Check("bay102TakesViolet", violet.frame == F(102) && LinkedTo(102, 205) && !h.carried, SaidNow()); Carry(b3); Next(); }
		UseAt(mo, 102);
		if (S()) { Check("bay102RefusesRed", h.said == "This bay is fitted for the BLUE door." && h.carried == b3 && violet.frame == F(102), SaidNow()); h.carried = null; b3.carried = false; Carry(b1); Next(); }
		UseAt(mo, 102);
		if (S()) { Check("bay102RefusesPlain", h.said == "This bay is fitted for the BLUE door." && h.carried == b1 && violet.frame == F(102), SaidNow()); h.carried = null; b1.carried = false; Carry(b2); Next(); }
		UseAt(mo, 102);
		if (S()) { Check("bay102TakesBlue", b2.frame == F(102) && h.carried == violet && LinkedTo(102, 152), SaidNow()); Next(); }
		// bay 105 (RED): VIOLET taken; BLUE and the plain blank refused; RED swapped in
		UseAt(mo, 105);
		if (S()) { Check("bay105TakesViolet", violet.frame == F(105) && LinkedTo(105, 205) && !h.carried, SaidNow()); Carry(b2); Next(); }
		UseAt(mo, 105);
		if (S()) { Check("bay105RefusesBlue", h.said == "This bay is fitted for the RED door." && h.carried == b2 && violet.frame == F(105), SaidNow()); h.carried = null; b2.carried = false; Carry(b1); Next(); }
		UseAt(mo, 105);
		if (S()) { Check("bay105RefusesPlain", h.said == "This bay is fitted for the RED door." && h.carried == b1 && violet.frame == F(105), SaidNow()); h.carried = null; b1.carried = false; Carry(b3); Next(); }
		UseAt(mo, 105);
		if (S()) { Check("bay105TakesRed", b3.frame == F(105) && h.carried == violet && LinkedTo(105, 151), SaidNow()); Next(); }
		// the works order's words, by a real USE at the bench's front
		if (S()) { h.carried = null; Pose(mo, 1010, -696, 0); Next(); }
		UseNow(mo, 0); Pause(2);
		if (S())
		{
			Check("theWorksOrderSays", h.said == Map29.SHEET_WORDS, SaidNow());
			Check("theWorksOrderTellsCutAndHung", h.said.IndexOf(SHEET_PLAIN) >= 0 && h.said.IndexOf(SHEET_BLUE) >= 0 && h.said.IndexOf(SHEET_RED) >= 0 && h.said.IndexOf(SHEET_WAY_IN) >= 0, SaidNow());
			Next();
		}
		if (S()) Done("map29Rules");
	}

	// --- 4: pictures of the night's work (tools/smoke_MAP29_4.cfg: a shot at 70 n) ------------------------------------
	void Pictures4(Actor mo)
	{
		int n = (tic - 1) / 70;
		bool at = (tic - 1) % 70 == 0;
		if (tic == 1) { FindDoors(); mo.player.cheats |= CF_NOTARGET; }
		if (at)
		{
			// the set-ups before a view
			if (n == 8) { Carry(b1); AjarFitter.UseStand(h, Stand(302), mo); h.carried = null; }
			if (n == 10) { if (AjarFitter.StandOf(b1)) { Carry(b1); h.carried = null; b1.carried = false; } HangTheLines(mo); }
			if (n == 19) M().MorningNow(PlayerPawn(mo));
		}
		static const double X[] = {
			930, 1010, 1000,                                    // 0..2 the shop: the rack, three blanks; the sheet close; the pattern
			568 + SDX, 384 + SDX, 250 + SDX,                    // 3..5 the gallery: from the lantern's lip; the pattern; the bay
			384 + SDX, 300 + SDX,                               // 6, 7 the hall: from the gallery's gap; its pattern beside BLUE's bay
			1152 + SDX, 1152 + SDX,                             // 8, 9 the lobby: its bay; the rack, a door on a stand
			200 + SDX, 1016,                                    // 10, 11 BLANK I in 104: from the gallery; its far side in the shop
			384 + SDX, 384 + SDX,                               // 12, 13 BLUE in 102: from the hall; its far side in the gallery
			1152 + SDX, 288 + SDX,                              // 14, 15 RED in 105: from the lobby; its far side in the hall (151)
			2176, 2330,                                         // 16, 17 the first-aid post; the safe deposit's north pier
			2316, 2316 };                                       // 18, 19 the stop's clock at night (posed in the square); after the wait
		static const double Y[] = {
			-930, -696, -520,
			840 + SDY, 690 + SDY, 736 + SDY,
			720 + SDY, 220 + SDY,
			90 + SDY, 470 + SDY,
			736 + SDY, -520,
			200 + SDY, 760 + SDY,
			150 + SDY, 130 + SDY,
			-112, -2330,
			418, 418 };
		static const double A[] = { 0, 0, 95, 200, 90, 180, 235, 270, 270, 90, 180, 90, 270, 90, 270, 270, 180, 50, 40, 40 };
		static const double P[] = { 4, -6, 4, 18, 0, 0, 24, 6, 0, 4, 0, 0, 0, 0, 0, 0, -6, -10, -10, -10 };
		if (at && n < 20) { Pose(mo, X[n], Y[n], A[n], P[n]); Info(String.Format("view %d at (%.0f, %.0f) facing %.0f; hand %s", n + 1, X[n], Y[n], A[n], Hand())); }
		if (n < 20) { mo.vel = (0, 0, 0); mo.pitch = P[n]; }
		if (tic == 70 * 20 + 2) Done("map29Pictures4");
	}

	// --- 5: pictures after the first play (tools/smoke_MAP29_5.cfg: a shot at 70 n), at night -------------------------
	const SHOTS5 = 18;
	void Pictures5(Actor mo)
	{
		int n = (tic - 1) / 70;
		int t = (tic - 1) % 70;
		if (tic == 1) mo.player.cheats |= CF_NOTARGET;
		static const double X[] = {
			1060 + SDX, 1226 + SDX, 1060 + SDX,                 // 0..2 the lobby as he stood; the plate close; the door's words
			2240, 2240, 2150,                                   // 3..5 the store: north run, south run straight on; at 40 degrees
			2190, 2110,                                         // 6, 7 the exchange: straight on; wider, both runs and the porch
			3700, 4200, 4352,                                   // 8..10 the yard: south (his picture), east, north
			384 + SDX, 384 + SDX, 700 + SDX,                    // 11..13 the hall: landed from the gallery's gap, looking south;
			                                                    //   before BLUE's bay; looking west along the cross
			568 + SDX, 568 + SDX, 600 + SDX,                    // 14..16 the notices: the lantern's lip from its stair; the
			                                                    //   gallery's gap from the lip's landing; the hall's gap
			1150 + SDX };                                       // 17 the hall's gap from the lobby across the well: the back
		static const double Y[] = {
			390 + SDY, 448 + SDY, 390 + SDY,
			-1120, -352, -930,
			-930, -840,
			-1050, -1104, -420,
			560 + SDY, 110 + SDY, 320 + SDY,
			1010 + SDY, 790 + SDY, 460 + SDY,
			440 + SDY };
		static const double A[] = { 0, 0, 0, 180, 180, 230, 0, 0, 270, 0, 90, 270, 255, 180, 270, 235, 345, 180 };
		static const double P[] = { -18, 6, -18, -6, -6, 0, 0, 0, 0, 0, 0, 4, 4, 0, 0, 6, 4, 0 };
		if (n >= SHOTS5) { if (tic == 70 * SHOTS5 + 2) Done("map29Pictures5"); return; }
		if (t == 0)
		{
			if (n == 2) PoseS(mo, 1262, 320, 0);                          // at the strongroom door first
			else Pose(mo, X[n], Y[n], A[n], P[n]);
			Info(String.Format("view %d at (%.0f, %.0f) facing %.0f", n + 1, X[n], Y[n], A[n]));
		}
		if (n == 2 && t == 4) { h.said = ""; PressUse(mo, 0); }
		if (n == 2 && t == 6)
		{
			Check("timeLockSays", h.said == LOCK_SAYS, h.said);
			Pose(mo, X[n], Y[n], A[n], P[n]);                            // then back, the words still on the screen
		}
		mo.vel = (0, 0, 0);
		if (n != 2 || t >= 6) mo.pitch = P[n];
	}
}
