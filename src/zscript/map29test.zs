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
//      strongroom door shut and its words, the gate holding a real walk at it); the wait begun by script (since the fourth
//      version: no bench; how it begins is stage 2's); during the wait the player frozen (real key presses move him before it, not in it),
//      the light rising, the sky changing half way, the clocks going, no monster; at its end the clocks at 11.45, every
//      outdoor sector at the day's light, the lamps out, the blinds up, the words, the music; two seconds on the gate
//      down and walked through; the strongroom door open, walked through into the vault; the three waves each at its
//      time (the ambushers kept: AjarHandler.keepAmbushers). AJARTEST map29Morning=1 checks=n failed=k.
//   14 VIOLET's company: the morning at once (script), VIOLET taken in the vault by real USE; MAP01's five at MAP01's
//      places, each when the player comes in sight of it (posed: the vault (nobody), its door (the lobby's imp), the
//      landing (the hall's two zombies across the well), the lobby's edge over the well (the demon below), the gallery
//      (its imp)), then the way back's (since stage 3: nobody in the fitting shop, the dock or the street outside it;
//      the roofs' two and the yard's three on the turn's cause, each when he comes in sight of it). Since 2026-12-11
//      (Vadim's fourth play) the three beats too: beat 1 (12) at the taking, beat 2 (14) by its near once he is out of
//      the vault, beat 3 (4) twelve seconds after it; each armed and each come, by tic (WatchBeats), and all 35 seen to
//      come. AJARTEST map29Company=1 checks=n failed=k.
//   15 (the whole morning's run through the third version's three lines: gone in the fourth version, stage 2's to make)
//   16 pictures (tools/smoke_MAP29_16.cfg shoots at the tics in SHOTS): from the forecourt at night, five moments of the
//      wait, the turn at door 4, the gate down with the first wave, the street by day, the lobby at 11.45, the three
//      clocks close, the time lock's plate, the first-aid post, the dock's consignment.
// The fourth version (2026-12-14, stage 1: the ground; tools/puzzle29v4.py, map_secondfix_v4.py), the night:
//    1 the night played by real movement and real USE, six door actions: he starts standing on the forecourt; the works
//      order read; BLANK I taken from the shop's rack, by the roofs and the lantern into the gallery, its gap into the
//      hall, cut RED at 201; the hall's gap, the well, the lobby, the staff passage and its door (a real USE) into the
//      market, through PINK's old door into X3, X3's way out onto the street, the Palace, its night room, RED hung in
//      the brass frame (190); BLANK II taken, the Palace, through RED into the hall, the lobby, the staff passage, the
//      market, PINK, X3, the chain down to X2, cut YELLOW at 204, X2's way out, the Palace, YELLOW hung in frame b
//      (106); the night's work told once. AJARTEST map29Played=1 checks=n failed=k.
//    2 the ways, walked (as mode 11; points as seen in the body): each joint's way out one way, with a door and without;
//      the chain X3 -> X2 -> X1 one way; X1 not from the street; PINK's old door between the market and X3 both ways,
//      with a door and without; the staff passage both ways before its door, the door not from the market; the service
//      stair's grille shut both ways. AJARTEST map29Ways=1.
//    3 the rules, posed, real USE presses: the works order; PINK ten years old, not taken down, not swapped; 201 cuts RED
//      once; frame b refuses a blank and RED; 108 and 109 refuse RED; the brass frame takes RED; 204 cuts YELLOW once;
//      108 refuses YELLOW, 109 takes it; frame b takes YELLOW, the night's work told; the staff door not from the
//      market, opened from the passage, shut again, a door carried through it from the lobby; the grille shut.
//      AJARTEST map29Rules=1.
//    4 pictures of the fourth version's ground (tools/smoke_MAP29_4.cfg: one at 70 n; the list at Pictures4).
// The fourth version, stage 2 (2026-12-14: the morning by itself, the ways by the hour):
//    6 the whole level played, the night and the day, by real movement and real USE: the night as mode 1, out by the
//      Palace's front onto the street, the wait begins by itself, the morning (since stage 3 the scene, then the turn),
//      the gate down; by day the market's gateway, PINK, X3, the chain to X2, through YELLOW into the Palace, through RED
//      into the hall, down the stair (its grille open), the vault, VIOLET taken, back up, through RED, VIOLET swapped
//      into the brass frame for RED: eight door actions, home through VIOLET with RED in the hand. AJARTEST
//      map29DayPlayed=1. Since stage 3 a second run (the user cvar m6part 2) plays it with the day's companies let come
//      from the morning on: those that come on the way are listed (each first, its cause and place, he where) and
//      checked (CompaniesOnTheDaysWay), each taken away the next tic. AJARTEST map29DayWithCompanies=1.
//    7 the ways by the hour (posed starts, real movement, real USE; Try7, Says7): each way shut or open at its hour and
//      its words; the morning's conditions one by one (Why7: not on the street, a door in the hand, near a way that
//      changes, a monster awake after him); the morning begun by each way out onto the street. AJARTEST map29Hours=1.
//    8 save and load during the wait and after the morning (tools/smoke_MAP29_8.cfg: save, wait, load): the wait goes
//      on from the load, the morning comes once, the ways as at their hours, the grille open after the load.
//      AJARTEST map29Saved=1.
//    (Until 2026-12-14 modes 1 to 4 were the third version's night's work: three blanks, patterns 150..152, bays 104,
//    102, 105, the lobby's stands; 2 was a recovery by stand 301.)
// After the first play (2026-12-10, his notes on the time lock, the store's windows, the exchange's, the yard's path,
// the hall's pattern out of sight and the drops that say nothing):
//    5 pictures at night (tools/smoke_MAP29_5.cfg: one at 70 n): the lobby as he stood in it (the plate, the strongroom
//      door, the clock); the plate close; the lobby again with the strongroom door's words on the screen (real USE,
//      checked); the store's front straight on (north run, south run) and at a slant of 40 degrees; the exchange's
//      front straight on and wider with the porch; the yard looking south, east and north; the hall as one lands from
//      the gallery's gap, before BLUE's bay, and looking west; the three drops' notices as one comes to each, and the
//      hall's gap from the lobby (the notice's back). AJARTEST map29Pictures5=1.
// After the second play (2026-12-10: the bench not found, the sky over the fronts, the painted night in door 4):
//   17, 18, 22 (the seat on the gate's bench, the porch's bench, the seat by keys: gone with the benches' waits in the
//      fourth version)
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
// Stage 3 (2026-12-16: the turn seen, map29.zs BeginScene, SceneTick, Turn):
//    9 the scene, four parts on MAP29 anew (tools/smoke_MAP29_9.cfg sets the user cvar m29part): 1 the wait begun by
//      script where he stands at the Palace (2224, -3000), no god: at its end the scene, its camera on the forecourt
//      (CAM_*, its view), he held and guarded, the day already, no leaf, the doorway shut, no words; the marine from out
//      of the camera's view; every tic of it the camera his, he unmoved by a key held, harm tried and none taken, the
//      marine's steps (never refused, never longer than a walk's, never on a solid thing, on the ground); the door set at
//      door 4 facing it, the leaf then, the doorway still shut; the marine gone only out of view, then the doorway open,
//      held; a save and a load in the middle (the cfg) and the same end; the turn 5 to 8 seconds on, the camera back,
//      control back (a key moves him), harm reaches him again, his guard as before, the words once; the gate and the
//      first wave at their times after the turn. 2 his death in the scene (telefrag damage) ends it: the camera back,
//      the marine gone, the leaf and the doorway as at the turn. 3 the level left in the scene (changemap), 4 the next
//      level: the camera his, free, unguarded. AJARTEST map29Turn=1, map29TurnDeath=1, map29TurnLeft=1.
//   32 pictures of the scene (tools/smoke_MAP29_32.cfg; the user cvars m29at "x,y,angle" where he waits, m29cam
//      "x,y,z,fov" the camera): he comes in, half way with the door, at door 4, the leaf set, walking off, the doorway
//      open, the view back with him. AJARTEST map29Pictures32=1.
//   (Modes 6, 7, 8, 13 and 16 wait for the turn after the scene since stage 3; 16's shots after the wait SHIFT16 later.)
//   33 the roof stair (part 3b; tools/smoke_MAP29_33.cfg, the user cvar m33part): 1 at night up and down empty-handed, a
//      door refused at its squeeze from both ends; by day up to the roof (BACK's two on the roofs armed only once he is
//      out of its head), over the kerb into the light well (the secret), out by its gate, the yard (its three), the
//      archway's gate and the parapet hold, up the yard's stair, down the roof stair into the lobby, a door refused both
//      ways. 2 the five kept: none leaves the roofs and the yard for the street in a minute. AJARTEST map29RoofStair=1,
//      map29Five=1.
//   34 pictures of the roof stair (tools/smoke_MAP29_34.cfg: one every 40 tics; the list at Pictures34).
//   35 the turn's company walks to him (part 2; tools/smoke_MAP29_35.cfg, the user cvar m35part): 1..3 he 300 inside
//      the market's north gateway, three runs: each wave's first at the Palace's line and in the market, nobody left
//      at the gate or still on the street 150 seconds after the turn; 4 he before the gate, 5 he in NOW's square: the first wave
//      fights him there. AJARTEST map29Walk=1, map29WalkGate=1, map29WalkNow=1.
//   36 pictures of the company on the High Street (tools/smoke_MAP29_36.cfg; the list at Pictures36).
//   37 the four secrets, each reached by script at each hour it can be had (part 4; tools/smoke_MAP29_37.cfg, the user
//      cvar m37part): 1 at night the call office and the cold store (BLANK IV and V through the site frame's Stray
//      doors), the light well (the roof stair), not NOW's kiosk (door 4 shut); 2 by day all four.
//      AJARTEST map29SecretsNight=1, map29SecretsDay=1.
// The end NOW (2026-12-23, the rough version; map_secondfix NOW_FRAME, map29.zs StartInTheVault):
//   38 the walk home with VIOLET by real movement and real USE, from Vadim's own start in the vault (StartInTheVault):
//      VIOLET taken, the stair, through RED into the Palace's back room (190 refuses VIOLET, the room's west wall bare,
//      no exit there), through YELLOW in b into X2, its way out, the street, the fallen gate, door 4, NOW's square (the
//      time label's words before and after), in at the shelter's open doorway (it takes no door), up the stair into the
//      night room, VIOLET hung in the brass frame there (128) from inside, out through it: the level ends.
//      AJARTEST map29HomeNow=1.
//   50 the same walk from the level's own start with everybody dead (the cvar ajar_m29start 2, set here), a monster left
//      in the level and the companies let stay (the other modes take both away): nobody alive, due or come shortly
//      after the start, with VIOLET taken, through door 4, in the night room and at the end. AJARTEST map29HomeAllDead=1.
//      Its counter-test, which must fail: EXTRA="+set ajar_m29start 1".
//   51 the walk home's fights (2026-12-24): the walk of 38 with the ambushers kept and he a target (god, and nobody's
//      body in his way): first, without VIOLET, the street and the square stood in: none comes; with it nobody before the
//      street; the street's company there, ahead and then behind; the guard on the square; NOW nobody, on the square, in
//      the shelter's doorway (with ten seconds for whoever follows), on the stair, in the night room. Run it on skills 1, 2
//      and 3 (EXTRA="+skill 0", "+skill 1", none). AJARTEST map29WalkHome=1.
//   39 pictures of it (tools/smoke_MAP29_39.cfg: one every 40 tics; the list at Pictures39).
//   52 the fought walk (2026-12-24, foughtwalk.zs): the walk of mode 6 with the companies left in, no god mode, the hand
//      fighting what it sees; the walk's own checks run with it (tools/fought.sh MAP29 52).
// The safe deposit's points are MAP01's coordinates + SD (2496, -2880), as map_secondfix.SD.

class Map29Test : EventHandler
{
	const SDX = 2496;
	const SDY = -2880;
	const RUNKEY = 0x3200;
	// the strongroom door's words while the time lock holds it (map29.zs Map29.LOCK_WORDS), as the player reads them
	const LOCK_SAYS = "The time lock is set for a quarter to twelve in the morning.\nIt is ten to midnight.";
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

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (k == 50 || k == 51 || k == 52 || (k >= 10 && k <= 39 && k != 15 && k != 17 && k != 18 && k != 22) || (k >= 1 && k <= 9)) && level.mapname ~== "MAP29"; }
	bool Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
		return ok;
	}
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }

	// Looking by hand (ajar_autotest 99 on MAP29, a cfg of console lines): "netevent m29pose x y angle" stands him there
	// (m29body: a point of the body, as seen), "netevent m29pitch p", "netevent m29morning" the morning at once,
	// "netevent m29wait" the wait begun where he stands, "netevent m29lines" the two lines hung. Nothing else of the tests runs in mode 99.
	double lookPitch;
	override void NetworkProcess(ConsoleEvent e)
	{
		if (CVar.GetCVar("ajar_autotest").GetInt() != 99 || !(level.mapname ~== "MAP29")) return;
		let mo = PlayerPawn(players[e.Player].mo);
		if (!mo) return;
		mo.player.cheats |= CF_NOTARGET;
		if (e.Name ~== "m29pitch") { lookPitch = e.Args[0]; mo.pitch = lookPitch; }
		else if (e.Name ~== "m29pose") Pose(mo, e.Args[0], e.Args[1], e.Args[2], lookPitch);
		else if (e.Name ~== "m29body") { Vector2 q = B(e.Args[0], e.Args[1]); Pose(mo, q.x, q.y, e.Args[2], lookPitch); }
		else if (e.Name ~== "m29morning") { let m = Map29.Get(); if (m) m.MorningNow(mo); }
		else if (e.Name ~== "m29wait") { let m = Map29.Get(); if (m) m.StartWait(mo); }
		else if (e.Name ~== "m29lines")        // the night's two lines hung by script: RED in the brass frame, YELLOW in b
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			FindDoors();
			let m = Map29.Get();
			if (m) m.testHold = true;           // (the morning only by m29morning or m29wait)
			if (b1 && b2) { CutBy(mo, b1, PAT_RED); HangBy(mo, b1, BRASS); CutBy(mo, b2, PAT_YELLOW); HangBy(mo, b2, FRAME_B); }
		}
		else return;
		Console.Printf("AJARTEST look %s %d %d %d at (%.0f, %.0f, %.0f)", e.Name, e.Args[0], e.Args[1], e.Args[2], mo.pos.x, mo.pos.y, mo.pos.z);
	}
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
		VS(1152, 480, 90);                  // the fitters' rack: two bays (one shorter since stage 3), the roof stair's plate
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
		// (the service stair: its squeeze became an iron grille, shut, in the fourth version: mode 2 walks it)
		Wk("serviceShutToDoor", true, 728, 48, 1, 728, -64, 0, 0, 0, 0, 0, -16, 768, 640, 0, true);
		Wk("serviceShutEmpty", false, 728, 48, 1, 728, -64, 0, 0, 0, 0, 0, -16, 768, 640, 0, true);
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
		Wk("x1NotFromTheStreet", true, 2380, -320, 2, 2528, -320, 2528, -200, 0, 0, 2400, -368, 2560, -272, 0);     // (the night
		                                                                   // room's ground is X1's since the fourth version, 48 up)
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
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (AjarFoughtWalk.On())
		{
			mode = 6;
			if (tic && !finished && FoughtHolds(PlayerPawn(mo))) return;     // (the walk waits)
		}
		tic++;
		if (tic > 1 && !here) SaveLoaded();
		here = true;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			fought = AjarFoughtWalk.On();
			if (!fought) mo.player.cheats |= CF_GODMODE;
			if (mode == 10) Views(); else if (mode == 12) Close(); else if (mode == 11) Walks(); else if (mode == 2) Ways2();
		}
		if (mode == 10 || mode == 12)
		{
			int n = (tic - 1) / 70;
			if (n < vx.Size() && (tic - 1) % 70 == 0) Pose(mo, vx[n], vy[n], va[n], vp[n]);
			if (n < vx.Size()) { mo.vel = (0, 0, 0); mo.pitch = vp[n]; }
			return;
		}
		if (mode == 11) { Walk(mo); return; }
		if (mode == 2) { Walk2(mo); return; }
		if (finished) return;
		cur = 0;
		if (mode == 1) Play1(mo);
		else if (mode == 3) Rules3(mo);
		else if (mode == 4) Pictures4(mo);
		else if (mode == 5) Pictures5(mo);
		else if (mode == 6) { if (!ambListed) ListAmbushers(); Play6(mo); }
		else if (mode == 7) Hours7(mo);
		else if (mode == 8) Save8(mo);
		else if (mode == 9) Turn9(mo);
		else if (mode == 13) Morning13(mo);
		else if (mode == 14) Company14(mo);
		else if (mode == 16) Pictures16(mo);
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
		else if (mode == 32) Pictures32(mo);
		else if (mode == 33) Stair33(mo);
		else if (mode == 34) Pictures34(mo);
		else if (mode == 35) Walk35(mo);
		else if (mode == 36) Pictures36(mo);
		else if (mode == 37) Secrets37(mo);
		else if (mode == 38 || mode == 50 || mode == 51) Home38(mo);
		else if (mode == 39) Pictures39(mo);
	}
	// MODE=52, the fought walk (foughtwalk.zs): the walk of mode 6 with the companies in and no god mode; while the hand
	// holds the walk its clock stands. The morning (the wait and the scene) runs on its own time with him frozen: the
	// hand is not asked then.
	bool fought;
	int gateTic;               // level.maptime as the gate was first seen down (the hand may hold the walk then)
	bool FoughtHolds(PlayerPawn mo)
	{
		let m = M();
		let fw = AjarFoughtWalk.Get();
		if (m && m.gateDown && !gateTic) gateTic = level.maptime;
		if ((m && (m.Waiting() || m.InScene())) || (mo.player.cheats & CF_TOTALLYFROZEN)) return false;
		fw.area = FoughtArea(mo);
		return fw.Holds(mo, String.Format("step %d, %s", st, fw.area));
	}
	// the part of the map he is in, by its hour, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		string r = Region(mo);
		double y = mo.pos.y;
		if (r == "now") return "NOW, the square";
		if (r == "night room NOW") return "NOW, the night room over the shelter";
		string w = !(M() && M().morning) ? "night, " : "day, ";
		if (r == "street") return w .. (y > -640 ? "the street before the gate" : y > -2000 ? "the High Street's middle" : "the High Street's south");
		if (r == "elsewhere" && mo.pos.x > 2048 && mo.pos.x < 2416 && y <= -2944) return w .. "the High Street's south";
		if (r == "elsewhere" && mo.pos.x > 1800 && mo.pos.x <= 2048 && y < -3000) return w .. "the Palace";
		if (r == "nightroom") return w .. "the Palace's back room";
		if (r == "palace") return w .. "the Palace";
		if (r == "body") return w .. "the back rooms' ways";
		if (r == "lobby" && mo.pos.z < -20) return w .. "the bank's well and service stair";
		if (r == "lobby" || r == "hall" || r == "vault" || r == "gallery") return w .. "the bank's " .. r;
		if (r == "X1" || r == "X2" || r == "X3") return w .. r;
		return w .. (r == "elsewhere" ? "between places" : "the " .. r);
	}
	// a save loaded (modes 17, 18: the cfg saves and loads): what stood at the load. (A transient field is not in the
	// save: after a load it is false again. WorldLoaded is not seen with the save's handler.)
	int loaded;
	bool loadWaiting;
	double loadEye;
	transient bool here;
	void SaveLoaded()
	{
		loaded++;
		let m = M();
		let mo = players[consoleplayer].mo;
		loadWaiting = m && m.Waiting();
		loadEye = mo ? mo.player.viewheight : -1;
		Info(String.Format("a save loaded at t=%d (test tic %d): waiting %d, eye %.1f", level.maptime, tic, loadWaiting, loadEye));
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
	// MODE=52: a leg that gets nowhere is walked round on foot (foughtwalk.zs, Round), as in MAP30; the step's own limit
	// stands meanwhile, for so long at most
	int led;
	bool LedRound(Actor mo, Vector2 p)
	{
		if (!fought || led > 700 || !AjarFoughtWalk.Get().Round(PlayerPawn(mo), p)) return false;
		led++;
		since++;
		return true;
	}
	// real movement towards p: true once there (within 10), or after `limit` tics in the step
	bool Go(Actor mo, Vector2 p, int limit = 400)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < 10 || Age() > limit) { mo.vel.xy = (0, 0); led = 0; return true; }
		if (LedRound(mo, p)) return false;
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
	// the ambushers of `cause` (any: -1) waiting, of `after` (any: -1), in the box if one is given (x1 < x2)
	int Waiting(int cause, int after = -1, double x1 = 0, double y1 = 0, double x2 = 0, double y2 = 0)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
		{
			if (x1 < x2 && (a.pos.x < x1 || a.pos.x > x2 || a.pos.y < y1 || a.pos.y > y2)) continue;
			if (cause < 0 || (a.args[0] == cause && (after < 0 || a.args[2] == after) && !TownCompany(a))) n++;
		}
		return n;
	}
	// the day's companies of the third version's new places (the turn's cause, their place in args[4]: map29town.zs,
	// mode 48 of map29towntest.zs) are not door 4's company; nor are the roofs' two and the yard's three of BACK (on the
	// turn's cause since stage 3, near: args[3])
	static bool TownCompany(AjarAmbush a) { return a.args[0] == 69 && (a.args[4] != 0 || a.args[3] != 0); }
	// the picture house's audience comes at the turn, unseen, into its seats (Map29Town.SEATED): not door 4's either
	static bool InThePictureHouse(Actor a) { return a.pos.x >= 1104 && a.pos.x <= 2048 && a.pos.y >= -3584 && a.pos.y <= -3104; }
	int WaitingIn(int cause, double x1, double y1, double x2, double y2, bool any = false)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
			if (a.args[0] == cause && (any || !TownCompany(a)) && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) n++;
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
	// the shelter's brass door by day: MAP22's lock's words, said by the engine (they are in the log), by voice `tid`
	int BrassTried(int tid) { let v = AjarThenLocked(level.CreateActorIterator(tid, "AjarThenLocked").Next()); return v && v.args[0] == 47 ? v.tried : -1; }
	string SkyName() { return TexMan.GetName(level.skytexture1); }
	// the lines of bus 10 that still show a blind's slats: the blinds' faces, not the backs 8 behind them (door 4's shutter is no blind)
	int Slats()
	{
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.y < Map29.BUS_FACE_Y || l.v1.p.y > Map29.BUS_NORTH_Y || (l.v1.p.y > Map29.BUS_FACE_Y + 8 && l.v1.p.y < Map29.BUS_NORTH_Y - 6) || l.v1.p.y != l.v2.p.y || abs((l.v1.p.x + l.v2.p.x) / 2 - Map29.DOOR4_X) < 40) continue;
			for (int s = 0; s < 2; s++) if (l.sidedef[s] && TexMan.GetName(l.sidedef[s].GetTexture(Side.top)) ~== Map29.BLIND) { n++; break; }
		}
		return n;
	}
	int LightAt(Vector2 p) { return level.PointInSector(p).lightlevel; }
	int OutdoorNotAt(int v)
	{
		let m = M();
		int n = 0;
		for (int i = 0; i < m.outdoor.Size(); i++) if (level.sectors[m.outdoor[i]].lightlevel != v) n++;
		return n;
	}
	// the houses' fronts round the square have a light of their own (map29.zs, fronts): how many are not at `v`
	int FrontsNotAt(int v)
	{
		let m = M();
		int n = 0;
		for (int i = 0; i < m.fronts.Size(); i++) if (level.sides[m.fronts[i]].Light != v) n++;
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
			Check("frontsEvenAtNight", m.fronts.Size() > 20 && FrontsNotAt(nightLight) == 0, String.Format("%d of %d not at %d", FrontsNotAt(nightLight), m.fronts.Size(), nightLight));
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
		// the shelter's brass door answers as MAP28's (real USE), at night and, at the end, by day
		if (S()) { Pose(mo, 2496, 540, 270); Next(); }
		if (S() && Waited(3)) { h.said = ""; PressUse(mo, 270); Next(); }
		if (S()) { Check("brassDoorAnswersAtNight", h.said == "Locked for the night.", h.said); Next(); }
		// the control: a key held moves him before the wait
		if (S()) { Pose(mo, 2200, -60, 270); Next(); }
		if (S() && Waited(2)) { pushFrom = mo.pos.xy; Next(); }
		if (S()) { Push(mo); if (Waited(12)) { Check("keysMoveHimBeforeTheWait", (mo.pos.xy - pushFrom).Length() > 20, Where(mo)); Next(); } }
		// the wait, begun by script where he starts (the fourth version: no bench; how it begins is stage 2's)
		if (S()) { Pose(mo, 2288, -120, 270); Next(); }
		if (S() && Waited(5)) { m.StartWait(mo); Next(); }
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
			if (t == 60) Check("frozenDuringTheWait", (mo.pos.xy - pushFrom).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 90)) < 1, Where(mo));
			if (t == 100) l1 = LightAt((STREET_X, STREET_Y));
			if (t == 200) Check("blindsGoingUp", m.blindsUp == 3 && m.blinds.Size() == 5, String.Format("%d of %d", m.blindsUp, m.blinds.Size()));
			if (t == 170)
			{
				l2 = LightAt((STREET_X, STREET_Y));
				Check("skyStillTheNightsAt170", SkyName() ~== "AJ7SKY", SkyName());
				Check("clocksGoing", m.clocks[0] && m.clocks[0].step > 18 && m.clocks[0].step < 28, ClockInfo());
			}
			if (t == 180) Check("skyChangedHalfWay", SkyName() ~== Map29.DAY_SKY, SkyName());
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
			Check("dayLightFronts", FrontsNotAt(Map29.DAY) == 0, String.Format("%d of %d not at %d", FrontsNotAt(Map29.DAY), m.fronts.Size(), Map29.DAY));
			Check("daySky", SkyName() ~== Map29.DAY_SKY, SkyName());
			Check("lampsOut", Count("Column") == 0 && Count("Map29LampOut") == lampsAtNight);
			Check("noLampLitByDay", LitLampsThen() == 0 && Count("Map29LampOut") > 0, LitLampsInfo());
			Check("blindsUp", m.blinds.Size() == 5 && m.blindsUp == 5 && m.northBlinds.Size() == 2 && Slats() == 0, String.Format("%d of %d, %d north, %d lines still slats", m.blindsUp, m.blinds.Size(), m.northBlinds.Size(), Slats()));
			Check("peaceMusic", m.piece == Map29.PEACE && (musplaying.name == "" || musplaying.name ~== Map29.PEACE), m.piece .. ", playing " .. musplaying.name);
			Check("gateStillShut", GateBlocks());
			Check("theTurnShown", m.InScene() && (mo.player.cheats & CF_TOTALLYFROZEN) && m.leaf && m.leaf.bInvisible, String.Format("the scene from %d", m.sceneFrom));
			Next();
		}
		// the turn shown (stage 3: mode 9 checks the scene), then the turn itself
		if (S() && m.turnAt >= 0)
		{
			Check("theTurnSaid", h.said == Map29.TURN_WORDS, h.said);
			Check("leafInDoor4", m.leaf && !m.leaf.bInvisible);
			Check("doorwayOpenAtTheTurn", m.DoorwayOpen());
			Check("freeAgain", !(mo.player.cheats & CF_TOTALLYFROZEN) && mo.player.camera == mo);
			Check("gateStillShutAtTheTurn", GateBlocks());
			Next();
		}
		if (S() && TurnAge() >= 20) { Check("onHisFeetAtTheMorning", abs(mo.player.viewheight - STAND_VH) < 0.5 && !(mo.player.cheats & (CF_FROZEN | CF_TOTALLYFROZEN)), Eye(mo)); Next(); }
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
		if (S() && ((AllThen() && LeftNow() == 0) || TurnAge() >= LAST_WAVE + 35 * 60)) { WavesThrough(false); Pose(mo, 2496, 540, 270); Next(); }
		if (S() && Waited(3)) { h.said = ""; PressUse(mo, 270); Next(); }
		if (S()) { Check("brassDoorAnswersByDay", h.said == "" && BrassTried(Map29.BRASS_VOICE_TID) == 1, String.Format("said '%s'; the lock's words said %d times", h.said, BrassTried(Map29.BRASS_VOICE_TID))); Done("map29Morning"); }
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
	static const double B2Y[] = { 664, 664, 664, 664, 664, 460, 560, 520, 520, 400, 300, 190, 290, 144 };     // (the last at 160 until stage 3)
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
			Check("violetCompanyPlaced", Waiting(VIOLET_CAUSE) == 35 && BeatLeft(1) == 12 && BeatLeft(2) == 14 && BeatLeft(3) == 4,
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
			Check("nobodyElseFromTheVault", Waiting(VIOLET_CAUSE) == 23 && BeatLeft(2) == 14 && BeatLeft(3) == 4, CastInfo() .. String.Format("; %d waiting", Waiting(VIOLET_CAUSE)));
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
			// (stage 3: the way back's thirteen are not VIOLET's: eight gone, the roofs' two and the yard's three the turn's)
			Check("noWayBackOnViolet", Waiting(VIOLET_CAUSE) - BeatLeft(3) == 0, String.Format("%d, %d of beat 3", Waiting(VIOLET_CAUSE), BeatLeft(3)));
			Check("roofsAndYardWaitOnTheTurn", WaitingIn(TURN, 2400, -1744, 3584, -1472, true) == 2 && WaitingIn(TURN, 2880, -1344, 4416, -192, true) == 3,
				String.Format("roofs %d, yard %d", WaitingIn(TURN, 2400, -1744, 3584, -1472, true), WaitingIn(TURN, 2880, -1344, 4416, -192, true)));
			Pose(mo, 1060, -576, 250);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("fittingShopNobody", Waiting(-1, -1, 560, -1168, 1072, -400) == 0, String.Format("%d", Waiting(-1, -1, 560, -1168, 1072, -400)));
			Pose(mo, 1700, -600, 180);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("dockNobody", Waiting(-1, -1, 1088, -784, 1984, -464) == 0, String.Format("%d", Waiting(-1, -1, 1088, -784, 1984, -464)));
			Pose(mo, 3050, -1600, 90);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("roofsCame", WaitingIn(TURN, 2400, -1744, 3584, -1472, true) == 0, String.Format("%d", WaitingIn(TURN, 2400, -1744, 3584, -1472, true)));
			Pose(mo, 3500, -700, 90);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("yardCame", WaitingIn(TURN, 2880, -1344, 4416, -192, true) == 0, String.Format("%d", WaitingIn(TURN, 2880, -1344, 4416, -192, true)));
			Pose(mo, 2224, -1100, 90);
			Next();
		}
		if (S() && Waited(80))
		{
			Check("streetNobody", Waiting(-1, -1, 2048, -700, 2400, -256) == 0, String.Format("%d", Waiting(-1, -1, 2048, -700, 2400, -256)));
			Next();
		}
		// beat 3: about twelve seconds after beat 2 (its near met with beat 2's, then LATER_AFTER)
		if (S() && (BeatLeft(3) == 0 || Waited(35 * 20)))
		{
			Check("beat3TwelveSecondsAfterBeat2", BeatLeft(3) == 0 && Beat3Right(), BeatInfo(3));
			Check("allOfVioletsCompanyCame", Waiting(VIOLET_CAUSE) == 0, String.Format("%d", Waiting(VIOLET_CAUSE)));
			Check("everyOneOfTheBeatsSeenToCome", BeatsCame() == 30 && Seen(VIOLET_CAUSE) == 35,
				String.Format("%d of the beats' 30; %d of VIOLET's 35 came (AjarHandler: %d seen, %d unseen)", BeatsCame(), Seen(VIOLET_CAUSE),
					h.ambushShown[VIOLET_CAUSE], h.ambushHid[VIOLET_CAUSE]));
			Done("map29Company");
		}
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
	string Eye(Actor mo)
	{
		let m = M();
		return String.Format("eye %.1f over z %.0f (ViewHeight %.1f), angle %.0f, at (%.0f, %.0f)", mo.player.viewheight, mo.pos.z,
			PlayerPawn(mo).ViewHeight, mo.angle, mo.pos.x, mo.pos.y);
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
			int pick = 0, frames = 0, fixed = 0, square = 0;
			let it = ThinkerIterator.Create("Inventory");
			Inventory i;
			while (i = Inventory(it.Next())) if (!i.owner && i.pos.y > Map29.NOW_Y && !InKiosk(i.pos.xy)) pick++;     // (the kiosk's megasphere: mode 25)
			let fi = ThinkerIterator.Create("AjarFrame");
			AjarFrame f;
			while (f = AjarFrame(fi.Next())) if (f.pos.y > Map29.NOW_Y) { frames++; if (f.door && f.door.args[3] == 1) fixed++; else if (f != F(HOME_NOW)) square++; }
			Check("noPickUpNow", pick == 0, String.Format("%d", pick));
			// (on the square none but the doorway's; in the night room over the shelter the way out's, 128, empty)
			AjarFrame w = F(HOME_NOW);
			Check("noFrameNowButTheDoorway", frames == 2 && fixed == 1 && square == 0 && w && !w.door && (w.pos.xy - (2800, 8464)).Length() < 32,
				String.Format("%d frames, %d fixed, %d more on the square; 128 at (%.0f, %.0f)", frames, fixed, square, w ? w.pos.x : 0, w ? w.pos.y : 0));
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
		if (tic == 376) { m.StartWait(mo); Info(String.Format("the wait from t=%d", m.waitFrom)); }
		if (m && m.Waiting()) return;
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
		if (tic == 16) { m.StartWait(mo); Info(String.Format("the wait from t=%d", m.waitFrom)); }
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
		if (m && m.Waiting()) return;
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
	// --- 9: the turn seen (stage 3: map29.zs BeginScene, SceneTick, Turn) ---------------------------------------------
	// The cfg (tools/smoke_MAP29_9.cfg) plays four parts, each on MAP29 anew (the user cvar m29part): 1 the scene from
	// its first tic to the turn, saved and loaded in its middle (he walks in), and what follows the turn; 2 his death in
	// the scene; 3 the level left in the scene (changemap), 4 the next level's first tics.
	int Part9() { let cv = CVar.FindCVar("m29part"); int k = cv ? cv.GetString().ToInt() : 1; return k < 1 ? 1 : k; }
	Vector3 held9;
	Vector2 figWas9;
	int health9, harm9, camLost9, moved9, near9, jumps9, unfrozen9, unguarded9, seenAt9;
	bool invul9, sawLoad9, setSeen9, goneSeen9, openSeen9, harmTried9;
	double maxStep9;
	string nearWhat9;
	int CountOf(class<Actor> cls) { int n = 0; let it = ThinkerIterator.Create(cls); while (it.Next()) n++; return n; }
	void Begin9(Actor mo)
	{
		mo.bDontThrust = true;
		mo.player.cheats &= ~CF_GODMODE;          // (harm is to be tried: the scene's own guard alone)
		mo.player.cheats |= CF_NOTARGET;
		M().testHold = true;
		h.keepAmbushers = true;
		Pose(mo, 2224, -3000, 90);
	}
	void Turn9(Actor mo)
	{
		int part = Part9();
		if (part == 2) { Death9(mo); return; }
		if (part == 3) { Leave9(mo); return; }
		if (part == 4) { After9(mo); return; }
		let m = M();
		if (S()) { Begin9(mo); expect[0] = Waiting(TURN, 0); Next(); }
		if (S() && Waited(9)) { invul9 = mo.bInvulnerable; health9 = mo.health; m.StartWait(PlayerPawn(mo)); Next(); }
		// the scene's first tic: the end of the wait
		if (S() && m.morning)
		{
			let c = m.cam;
			Check("theSceneAtTheWaitsEnd", m.InScene() && m.sceneFrom == level.maptime && m.sceneFrom - m.waitFrom == Map29.WAIT, String.Format("from %d, the wait from %d", m.sceneFrom, m.waitFrom));
			Check("theCameraOnTheForecourt", c && mo.player.camera == c && c.CameraFOV == Map29.CAM_FOV && c.pos.y < FENCE_Y - 16 && c.pos.x > 2224 && c.pos.x < 2352
				&& abs(c.pos.z - FloorAt(c.pos.xy) - Map29.CAM_Z) < 0.5,
				c ? String.Format("at (%.0f, %.0f, %.0f) facing %.1f, pitch %.1f, fov %.0f", c.pos.x, c.pos.y, c.pos.z, c.angle, c.pitch, c.CameraFOV) : "none");
			Check("heldAndGuarded", (mo.player.cheats & CF_TOTALLYFROZEN) && mo.bInvulnerable && m.turnAt < 0, Where(mo));
			Check("theDayInTheScene", ClocksAt(11 * 60 + 45) == 3 && SkyName() ~== Map29.DAY_SKY && m.blindsUp == 5 && Count("Column") == 0 && OutdoorNotAt(Map29.DAY) == 0,
				ClockInfo() .. "; " .. SkyName());
			Check("noLeafNoDoorwayYet", m.leaf && m.leaf.bInvisible && !m.DoorwayOpen() && m.leafAt < 0, String.Format("gap %.0f", m.ShutterGap()));
			Check("noWordsYet", h.said != Map29.TURN_WORDS && m.turnSays == 0, SaidNow());
			let f = m.fig;
			Check("theMarineComesFromOutOfView", f && m.pack && m.packOn && !m.CamSees(m.figFrom, Map29.BODY) && f.translation == mo.translation && !f.bSolid && !f.bShootable
				&& abs(f.pos.y - Map29.ROUTE_Y) < 0.5 && f.pos.x < Map29.DOOR4_X, f ? String.Format("from (%.0f, %.0f)", f.pos.x, f.pos.y) : "none");
			held9 = mo.pos;
			if (f) figWas9 = f.pos.xy;
			Next();
		}
		// every tic of the scene
		if (S())
		{
			Watch9(mo);
			if (m.turnAt >= 0) Next();
		}
		if (S())
		{
			int len = m.turnAt - m.sceneFrom;
			Check("theTurnFiveToEightSecondsOn", len >= 175 && len <= 280, String.Format("%d tics (%.1f s)", len, len / 35.0));
			Check("theCameraBack", mo.player.camera == mo && CountOf("Map29Camera") == 0 && camLost9 == 0, String.Format("lost %d tics", camLost9));
			Check("controlBack", !(mo.player.cheats & CF_TOTALLYFROZEN) && mo.bInvulnerable == invul9 && unfrozen9 == 0 && unguarded9 == 0,
				String.Format("unfrozen %d tics, unguarded %d", unfrozen9, unguarded9));
			Check("heStoodStill", moved9 == 0, String.Format("%d tics moved", moved9));
			Check("noHarmInTheScene", harmTried9 && harm9 == 0 && mo.health == health9, String.Format("%d taken, health %d", harm9, mo.health));
			Check("theMarineNeverStuck", m.figBlocked == 0 && jumps9 == 0 && maxStep9 <= Map29.WALK_SPEED + 0.01 && near9 == 0,
				String.Format("blocked %d, jumps %d, longest step %.2f, near a solid thing %d tics %s", m.figBlocked, jumps9, maxStep9, near9, nearWhat9));
			Check("theMarineGone", CountOf("Map29Marine") == 0 && CountOf("Map29Pack") == 0 && !m.fig && goneSeen9);
			Check("leafThenGoneThenDoorway", setSeen9 && openSeen9 && m.leaf && !m.leaf.bInvisible && m.DoorwayOpen()
				&& m.leafAt < m.figGoneAt && m.figGoneAt < m.doorwayAt && m.turnAt - m.doorwayAt >= Map29.HOLD_OPEN,
				String.Format("leaf %d, gone %d, doorway %d, turn %d", m.leafAt - m.sceneFrom, m.figGoneAt - m.sceneFrom, m.doorwayAt - m.sceneFrom, m.turnAt - m.sceneFrom));
			Check("theTurnSaid", h.said == Map29.TURN_WORDS && m.turnSays == 1, SaidNow());
			Check("savedAndLoadedInTheScene", loaded == 1 && sawLoad9, String.Format("%d loads", loaded));
			Check("nobodyAtTheTurn", Monsters() == 0 && GateBlocks(), String.Format("%d", Monsters()));
			Info(String.Format("the scene: %d tics; he came from x %.0f, set the door at %d, was gone at %d (x %.0f), the doorway open at %d, the turn at %d",
				len, m.figFrom.x, m.leafAt - m.sceneFrom, m.figGoneAt - m.sceneFrom, m.figLast.x, m.doorwayAt - m.sceneFrom, len));
			pushFrom = mo.pos.xy;
			Next();
		}
		if (S()) { Push(mo); if (Waited(12)) { Check("keysMoveHimAfterTheTurn", (mo.pos.xy - pushFrom).Length() > 20, Where(mo)); Next(); } }
		if (S())
		{
			int before = mo.health;
			mo.DamageMobj(null, null, 10, 'None');
			Check("harmReachesHimAfterTheTurn", mo.health == before - 10, String.Format("%d to %d", before, mo.health));
			mo.health = mo.player.health = before;
			Next();
		}
		if (S() && TurnAge() >= Map29.COMPANY - 1) { Check("nobodyBeforeTheCompanyIsDue", Monsters() == 0 && !m.gateDown, String.Format("%d", Monsters())); Next(); }
		if (S() && m.gateDown) { Check("theGateFallsAfterTheTurn", TurnAge() >= Map29.GATE_FALLS && TurnAge() <= Map29.GATE_FALLS + 1, String.Format("%d tics after the turn", TurnAge())); Next(); }
		if (S() && (Monsters() > 0 || TurnAge() > Map29.COMPANY + 200))
		{
			Check("theFirstWaveAfterTheTurn", Monsters() > 0 && TurnAge() >= Map29.COMPANY + 15 && TurnAge() <= Map29.COMPANY + 65 && Waiting(TURN, 0) + Monsters() == expect[0],
				String.Format("%d after the turn, %d of %d", TurnAge(), Monsters(), expect[0]));
			Next();
		}
		if (S() && TurnAge() >= Map29.COMPANY + 150) { Check("theTurnSaidOnce", m.turnSays == 1); Done("map29Turn"); }
	}
	void Watch9(Actor mo)
	{
		let m = M();
		int t = level.maptime - m.sceneFrom;
		if (m.turnAt >= 0) return;
		if (mo.player.camera != m.cam) camLost9++;
		if ((mo.pos - held9).Length() > 0.5) moved9++;
		if (!(mo.player.cheats & CF_TOTALLYFROZEN)) unfrozen9++;
		if (!mo.bInvulnerable) unguarded9++;
		// a key held and harm tried in the middle of his walk
		if (t >= 40 && t < 52) Push(mo);
		if (t == 45)
		{
			int before = mo.health;
			mo.DamageMobj(null, null, 30, 'None');
			harm9 += before - mo.health;
			harmTried9 = true;
		}
		if (loaded >= 1 && !sawLoad9)
		{
			sawLoad9 = true;
			Check("loadedInTheScene", m.InScene() && m.cam && mo.player.camera == m.cam && (mo.player.cheats & CF_TOTALLYFROZEN) && mo.bInvulnerable && m.fig && m.pack
				&& CountOf("Map29Marine") == 1 && CountOf("Map29Camera") == 1, String.Format("scene at %d, step %d", t, m.sceneStep));
		}
		let f = m.fig;
		if (f)
		{
			double step = (f.pos.xy - figWas9).Length();
			if (step > Map29.WALK_SPEED + 0.01) jumps9++;
			maxStep9 = max(maxStep9, step);
			figWas9 = f.pos.xy;
			let it = BlockThingsIterator.Create(f, 64);
			while (it.Next())
			{
				Actor a = it.thing;
				if (a == f || a == mo || !a.bSolid || a.bNoBlockmap) continue;
				if (abs(a.pos.x - f.pos.x) < a.radius + f.radius && abs(a.pos.y - f.pos.y) < a.radius + f.radius) { near9++; nearWhat9 = a.GetClassName(); }
			}
			if (abs(f.pos.z - f.floorz) > 0.5) jumps9++;
		}
		if (!setSeen9 && m.leafAt >= 0)
		{
			setSeen9 = true;
			Check("setsTheDoorAtDoor4", f && (f.pos.xy - (Map29.DOOR4_X, Map29.ROUTE_Y)).Length() < 0.5 && abs(Actor.DeltaAngle(f.angle, 90)) < 0.5 && !m.packOn
				&& m.pack && m.pack.bInvisible && m.leaf && !m.leaf.bInvisible && !m.DoorwayOpen() && m.CamSees(f.pos.xy, 0),
				String.Format("at %d: %s", m.leafAt - m.sceneFrom, f ? String.Format("he at (%.1f, %.1f) facing %.1f", f.pos.x, f.pos.y, f.angle) : "no marine"));
		}
		if (!goneSeen9 && m.figGoneAt >= 0)
		{
			goneSeen9 = true;
			Check("goneOnlyOutOfView", !m.CamSees(m.figLast, Map29.BODY) && m.figLast.x > Map29.DOOR4_X && !m.DoorwayOpen() && CountOf("Map29Marine") == 0,
				String.Format("at %d, at (%.0f, %.0f)", m.figGoneAt - m.sceneFrom, m.figLast.x, m.figLast.y));
		}
		if (!openSeen9 && m.doorwayAt >= 0)
		{
			openSeen9 = true;
			Check("theDoorwayOpensInTheScene", m.DoorwayOpen() && m.InScene() && m.doorwayAt - m.figGoneAt >= Map29.OPEN_AFTER, String.Format("at %d", m.doorwayAt - m.sceneFrom));
		}
	}
	// 2: his death in the scene (an engine's kill: telefrag damage passes the guard) ends it at once
	void Death9(Actor mo)
	{
		let m = M();
		if (S()) { Begin9(mo); Next(); }
		if (S() && Waited(9)) { m.StartWait(PlayerPawn(mo)); Next(); }
		if (S() && m.InScene() && level.maptime - m.sceneFrom >= 60) { mo.DamageMobj(null, null, 1000000, 'Telefrag'); Next(); }
		if (S() && Waited(2))
		{
			Check("deathEndsTheScene", mo.health <= 0 && !m.InScene() && m.turnAt >= 0, String.Format("health %d", mo.health));
			Check("theCameraBackAtDeath", mo.player.camera == mo && CountOf("Map29Camera") == 0);
			Check("noMarineAfterDeath", CountOf("Map29Marine") == 0 && CountOf("Map29Pack") == 0);
			Check("leafAndDoorwayAtDeath", m.leaf && !m.leaf.bInvisible && m.DoorwayOpen());
			Done("map29TurnDeath");
		}
	}
	// 3: the level left in the scene (the cfg's changemap); 4: the next level
	void Leave9(Actor mo)
	{
		let m = M();
		if (S()) { Begin9(mo); Next(); }
		if (S() && Waited(9)) { m.StartWait(PlayerPawn(mo)); Next(); }
		if (S() && m.InScene()) { Info(String.Format("the scene from t=%d: the level is left in it", m.sceneFrom)); Next(); }
	}
	void After9(Actor mo)
	{
		if (S() && tic >= 3)
		{
			Check("leftInTheSceneTheCameraBack", mo.player.camera == mo && CountOf("Map29Camera") == 0);
			Check("leftInTheSceneFreeAndUnguarded", !(mo.player.cheats & CF_TOTALLYFROZEN) && !mo.bInvulnerable && mo.health > 0, Where(mo));
			Check("leftInTheSceneNoMarine", CountOf("Map29Marine") == 0 && !M().InScene());
			Done("map29TurnLeft");
		}
	}

	// --- 32: the turn seen, pictures (tools/smoke_MAP29_32.cfg: one every SHOT32 tics through the scene) --------------
	// He waits where m29at says ("x,y,angle"; else on the street by the Palace, (2224, -3000) facing north); the camera
	// where m29cam says ("x,y,z,fov"; else Map29's CAM_*): user cvars, "+set m29cam ..." on the command line.
	void Pictures32(Actor mo)
	{
		let m = M();
		if (tic == 1)
		{
			mo.bDontThrust = true;
			mo.player.cheats |= CF_NOTARGET;
			m.testHold = true;
			Array<String> v;
			let cv = CVar.FindCVar("m29at");
			string at = cv ? cv.GetString() : "";
			at.Split(v, ",");
			if (v.Size() >= 3) Pose(mo, v[0].ToDouble(), v[1].ToDouble(), v[2].ToDouble());
			else Pose(mo, 2224, -3000, 90);
			v.Clear();
			cv = CVar.FindCVar("m29cam");
			string c = cv ? cv.GetString() : "";
			c.Split(v, ",");
			if (v.Size() >= 4) { m.camX = v[0].ToDouble(); m.camY = v[1].ToDouble(); m.camZ = v[2].ToDouble(); m.camFov = v[3].ToDouble(); }
		}
		if (tic == 20) m.StartWait(PlayerPawn(mo));
		if (m.InScene() && (level.maptime - m.sceneFrom) % 10 == 0)
			Info(String.Format("the scene at %d: step %d, he at (%.0f, %.0f) angle %.0f%s, leaf %d, doorway %d", level.maptime - m.sceneFrom, m.sceneStep,
				m.fig ? m.fig.pos.x : 0, m.fig ? m.fig.pos.y : 0, m.fig ? m.fig.angle : 0, m.packOn ? " with the door" : "", m.leafAt, m.doorwayAt));
		if (m.turnAt >= 0 && level.maptime == m.turnAt) Info(String.Format("the turn at %d tics of the scene", m.turnAt - m.sceneFrom));
		if (m.turnAt >= 0 && level.maptime >= m.turnAt + 60) Done("map29Pictures32");
	}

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
	const SHIFT16 = 265;
	void Pictures16(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; h.keepAmbushers = true; mo.player.cheats |= CF_NOTARGET; Pose(mo, 2288, -120, 90); }
		if (tic == 78) { m.StartWait(mo); Info(String.Format("the wait from t=%d", m.waitFrom)); }     // (1 at 70: from the forecourt at night)
		// 2..6 at 120, 190, 265, 330, 400: the wait; the turn at 428. Each pose 35 tics or more before its shot: a frame
		// rendered between the two shows the way between them (the view's interpolation)
		// (stage 3: the turn shown from 428 to the turn at 670, SHIFT16 tics; the shots after it come that much later)
		if (m && m.turnAt >= 0 && level.maptime == m.turnAt + 1)
		{
			Pose(mo, 2240, 420, 90, -6);                                  // 7 at 445: door 4, the leaf, the night picture, the words
			Info(String.Format("the turn at tic %d (the cfg's shots after it: %d)", tic, 428 + SHIFT16 - 23));
		}
		if (tic == 520 + SHIFT16) Pose(mo, 2288, -60, 90);   // 8 at 560: the gate down, the first wave coming
		if (tic == 562 + SHIFT16)
		{
			h.keepAmbushers = false;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			Array<Actor> gone;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		if (tic == 565 + SHIFT16) Pose(mo, 2224, -300, 270);            // 9 at 600: the street by day
		if (tic == 605 + SHIFT16) PoseS(mo, 1060, 320, 0, -8);          // 10 at 640: the lobby, the door open, 11.45
		if (tic == 645 + SHIFT16) Pose(mo, 2336, -40, 90, -24);         // 11 at 680: the street clock (MAP22's place)
		if (tic == 685 + SHIFT16) PoseS(mo, 1100, 320, 0, -38);         // 12 at 720: the lobby's clock
		if (tic == 725 + SHIFT16) Pose(mo, 2250, -2648, 0, -28);        // 13 at 760: the safe deposit's clock
		if (tic == 765 + SHIFT16) PoseS(mo, 1200, 448, 0, 6);           // 14 at 800: the time lock's plate
		if (tic == 805 + SHIFT16) Pose(mo, 2176, -112, 180, -6);        // 15 at 840: the first-aid post
		if (tic == 845 + SHIFT16) Pose(mo, 1824, -560, 270, 24);        // 16 at 880: the dock's consignment
		if (m && m.Waiting()) return;
		mo.vel = (0, 0, 0);
		if (tic == 900 + SHIFT16) Done("map29Pictures");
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
		if (InBody(p))
		{
			Vector2 s = p - (BX, BY);
			if (s.x >= 2528 && s.x <= 2848 && s.y >= -1008 && s.y <= -752) return "X2";
			if (s.x >= 2592 && s.x <= 2848 && s.y >= -1776 && s.y <= -1456) return "X3";
			return "body";
		}
		if (p.x >= 2480 && p.x <= 2800 && p.y >= -256 && p.y <= 0) return "X1";
		if (p.x >= 1424 && p.x <= 1744 && p.y >= -3936 && p.y <= -3680) return "nightroom";
		if (p.x >= 1104 && p.x <= 2048 && p.y >= -3584 && p.y <= -3104) return "palace";
		if (p.x >= 2416 && p.x <= 3216 && p.y >= -3744 && p.y <= -3104) return "market";
		if (p.x >= 3220 && p.x <= 3696 && p.y >= -3232 && p.y <= -2884) return "staff";
		if (p.x >= 560 && p.x <= 1072 && p.y >= -1168 && p.y <= -400) return "shop";
		if (p.x >= 1088 && p.x <= 1984 && p.y >= -784 && p.y <= -464) return "dock";
		if (x >= 0 && x <= 768 && y >= 640 && y <= 832 && z > 150) return "gallery";
		if (x >= 0 && x <= 768 && y >= 0 && y <= 640 && z > -50 && z < 100) return "hall";
		if (x > 768 && x <= 1296 && y >= -112 && y <= 640) return "lobby";      // the well and its stairs, the lobby
		if (x > 1296 && x <= 1632 && y >= 160 && y <= 480) return "vault";
		if (p.x >= 1792 && p.x <= 2032 && p.y >= -2304 && p.y <= -1792) return "site";
		if (p.x >= 2436 && p.x <= 2604 && p.y >= -1088 && p.y <= -672) return "call office";
		if (p.x >= 3408 && p.x <= 3568 && p.y >= -1616 && p.y <= -1472) return "well";
		if (x >= 1024 && x <= 1088 && y >= 640 && y <= 1136) return "roof stair";          // (stage 3)
		if (p.x >= 2416 && p.x <= 3584 && p.y >= -1744 && p.y <= -1472 && z > 300) return "roofs";
		if (p.x >= 2800 && p.x <= 3504 && p.y >= -1472 && p.y <= -1344) return "yard stair";
		if (p.x >= 2880 && p.x <= 4416 && p.y >= -1344 && p.y <= -192) return "yard";
		if (p.x >= 2048 && p.x <= 2480 && p.y >= -2944 && p.y <= 64) return "street";
		if (p.x >= 2480 && p.x <= 2800 && p.y >= 8336 && p.y <= 8592) return "night room NOW";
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
		if (S()) { if (Check(name, d && h.carried == d, SaidNow() .. "; " .. RW(mo))) actions++; Next(); }
	}
	void Cut(Actor mo, string name, int id, AjarDoor d, string label)
	{
		UseAt(mo, id);
		if (S())
		{
			if (Check(name, d && d.args[0] == id && SpentAt(id, d) && h.carried == d && d.Label() == label && d.bInvisible,
				SaidNow() .. "; " .. DoorS(d) .. "; " .. LineWords(id))) actions++;
			Next();
		}
	}
	void Hang(Actor mo, string name, int id, AjarDoor d, int far, AjarDoor after = null)
	{
		UseAt(mo, id);
		if (S())
		{
			if (Check(name, d && d.frame == F(id) && LinkedTo(id, far) && LinkedTo(far, id) && h.carried == after,
				SaidNow() .. "; " .. DoorS(d) .. "; " .. LineWords(id) .. "; hand " .. Hand())) actions++;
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
	// =================================================================================================================
	// The fourth version (2026-12-14; tools/puzzle29v4.py, map_secondfix_v4): the night's way. Two blanks in the shop's
	// rack; RED cut at the hall's pattern 201 and hung in the night room's brass frame (190, south of the Palace);
	// YELLOW cut at X2's pattern 204 and hung in frame b (106, the Palace's auditorium). X1, X2, X3: MAP30's back rooms,
	// X1 on the old night room's ground, X2 and X3 with their chain a body out in the void at BODY_OFF, seen as MAP30's
	// (three fixed doorways join it to the street and to X1). PINK hangs in frame c (107, the market's east wall), an old
	// door of ten years from the start, onto X3. The staff passage from the lobby to the market, its door opened from
	// the passage only. The service stair's head shut by an iron grille.
	// =================================================================================================================
	const BX = 1536;            // map_secondfix_v4.BODY_OFF
	const BY = -2816;
	const PAT_RED = 201;
	const PAT_YELLOW = 204;
	const BRASS = 190;
	const FRAME_B = 106;
	const FRAME_C = 107;
	const PINK_FAR = 206;
	const X1_FRAME = 108;
	const X2_FRAME = 109;
	const X3_FRAME = 110;
	const GRILLE = 2977;
	const SHEET_RED4 = "Red: cut in the hall, hung in the night room.";
	const SHEET_YELLOW4 = "Yellow: cut in the back rooms, hung in the Palace.";
	AjarDoor pink, cutRed, cutYellow;
	static Vector2 B(double x, double y) { return (x + BX, y + BY); }        // a point of the body as seen (MAP30's)
	static bool InBody(Vector2 p) { return p.x >= 3800 && p.y <= -3100; }
	static Vector2 SeenAt(Vector2 p) { return InBody(p) ? p - (BX, BY) : p; }
	double NightDoorGap() { Vector2 p = (3218, -3184); return CeilAt(p) - FloorAt(p); }
	void FindPink()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld() && d.Colour() == 6) pink = d;
	}
	string PinkS()
	{
		if (!pink) return "no PINK";
		return String.Format("PINK: old %d, %d years, frame %d, stuck %d, shown %d, sprite %s; %s; %s", pink.IsOld(), pink.oldYears,
			pink.frame ? pink.frame.args[0] : 0, pink.Stuck(), !pink.bInvisible, pink.sprite == Actor.GetSpriteIndex('AJO6') ? "AJO6" : "other",
			LineWords(FRAME_C), LineWords(PINK_FAR));
	}
	// real movement towards p as seen (MAP30's points in the body): a doorway of the body crossed, he steers on
	bool GoSeen(Actor mo, Vector2 p, int limit = 400)
	{
		Vector2 d = p - SeenAt(mo.pos.xy);
		if (d.Length() < 10 || Age() > limit) { mo.vel.xy = (0, 0); led = 0; return true; }
		if (LedRound(mo, mo.pos.xy + d)) return false;
		mo.angle = VectorAngle(d.x, d.y);
		let pp = PlayerPawn(mo);
		pp.player.cmd.forwardmove = d.Length() < 48 ? RUNKEY / 4 : RUNKEY;
		pp.HandleMovement();
		return false;
	}
	void WV(Actor mo, double x, double y, int limit = 400)
	{
		if (S() && GoSeen(mo, (x, y), limit))
		{
			if ((SeenAt(mo.pos.xy) - (x, y)).Length() > 24) Check(String.Format("reachedSeen_%.0f_%.0f", x, y), false, RW(mo));
			Next();
		}
	}
	// the forward key held n tics at angle ang (once), however a doorway turns him
	void RunOn(Actor mo, double ang, int n)
	{
		if (S())
		{
			if (Age() == 0) mo.angle = ang;
			let pp = PlayerPawn(mo);
			pp.player.cmd.forwardmove = RUNKEY;
			pp.HandleMovement();
			if (Age() >= n) { mo.vel.xy = (0, 0); Next(); }
		}
	}
	void IsIn(Actor mo, string name, string region, double z = -10000)
	{
		if (S()) { Check(name, Region(mo) == region && (z < -9000 || abs(mo.pos.z - z) < 2), RW(mo)); Next(); }
	}

	// --- routes of the fourth version (real movement) ---------------------------------------------------------------
	// from the forecourt (the start) or the street's north end, down the dock to the shop
	void ToShop(Actor mo)
	{
		if (S() && (mo.pos.y < -450 || Go(mo, (2372, -120)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2372, -250)))) Next();
		if (S() && (mo.pos.y < -450 || Go(mo, (2300, -400)))) Next();
		WM(mo, 2200, -600); WM(mo, 2040, -624); WM(mo, 1760, -544); WM(mo, 1580, -544); WM(mo, 1150, -576); WM(mo, 1000, -576);
		if (S()) { Check("inTheShop" .. ++legs, Region(mo) == "shop", RW(mo)); Next(); }
	}
	// from the street (anywhere on it) to the Palace's foyer, the auditorium's back tier
	void StreetToPalace(Actor mo, string name)
	{
		WM(mo, 2224, -3300, 900); WM(mo, 2224, -3344); WM(mo, 2100, -3344); WM(mo, 1990, -3344); WM(mo, 1920, -3344);
		WM(mo, 1860, -3200); WM(mo, 1730, -3184); WM(mo, 1610, -3184); WM(mo, 1610, -3450);
		IsIn(mo, name .. "InThePalace", "palace", 48);
	}
	void PalaceToNightRoom(Actor mo, string name)
	{
		WM(mo, 1600, -3540); WM(mo, 1584, -3640); WM(mo, 1584, -3760);
		IsIn(mo, name .. "InTheNightRoom", "nightroom", 48);
	}
	void NightRoomToStreet(Actor mo)
	{
		WM(mo, 1584, -3640); WM(mo, 1600, -3540); WM(mo, 1610, -3184); WM(mo, 1730, -3184); WM(mo, 1860, -3200);
		WM(mo, 1920, -3344); WM(mo, 2100, -3344); WM(mo, 2224, -3344);
		if (S()) { Check("onTheStreet" .. ++legs, Region(mo) == "street" || (mo.pos.x > 2048 && mo.pos.x < 2400 && mo.pos.y < -2944), RW(mo)); Next(); }
	}
	// the lobby (as HallToLobby leaves him), down the staff passage, its door opened by a real USE, into the market
	void LobbyToMarket(Actor mo, string name)
	{
		WS(mo, 1148, 300); WS(mo, 1148, 40); WM(mo, 3648, -2930); WM(mo, 3648, -3184); WM(mo, 3300, -3184); WM(mo, 3262, -3184);
		IsIn(mo, name .. "InTheStaffPassage", "staff", 8);
		UseNow(mo, 180);
		Pause(64);
		if (S()) { Check(name .. "NightDoorOpens", NightDoorGap() > 90, String.Format("gap %.0f", NightDoorGap())); Next(); }
		WM(mo, 3100, -3184);
		IsIn(mo, name .. "InTheMarket", "market", 8);
	}
	// the market through PINK (frame c) into X3, up its length to the chain or its way out
	void MarketToX3(Actor mo, string name)
	{
		WM(mo, 3160, -3200); WM(mo, 3160, -3424);         // (down the market's east aisle, the stalls west of it)
		RunOn(mo, 0, 40);
		IsIn(mo, name .. "ThroughPinkIntoX3", "X3", 144);
	}
	void X3OutToStreet(Actor mo, string name)
	{
		WV(mo, 2700, -1616); WV(mo, 2560, -1616); RunOn(mo, 180, 30);
		if (S() && Waited(20)) { Check(name .. "OutOfX3OnTheStreet", Region(mo) == "street", RW(mo)); Next(); }
	}
	void X2OutToStreet(Actor mo, string name)
	{
		WV(mo, 2700, -976); WV(mo, 2460, -976); RunOn(mo, 180, 30);
		if (S() && Waited(20)) { Check(name .. "OutOfX2OnTheStreet", Region(mo) == "street", RW(mo)); Next(); }
	}

	// --- 1: the night played (the fourth version), by real movement and real USE: six door actions --------------------
	int legs, workAt, actions;
	void Play1(Actor mo)
	{
		Night(mo);
		if (S())
		{
			Check("stillNight", !M().morning && M().waitFrom < 0 && Monsters() == 0, String.Format("%d monsters", Monsters()));
			Check("sixDoorActions", actions == 6, String.Format("%d", actions));
			Done("map29Played");
		}
	}
	// the night's work, by real movement and real USE (modes 1 and 6): six door actions, the work told
	void Night(Actor mo)
	{
		if (S())
		{
			if (!fought) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; }
			FindDoors();
			FindPink();
			Check("startStandingOnTheForecourt", (mo.pos.xy - (2288, -120)).Length() < 1 && abs(Actor.DeltaAngle(mo.angle, 90)) < 1 && !h.carried
				&& abs(mo.player.viewheight - STAND_VH) < 0.5 && !(mo.player.cheats & (CF_FROZEN | CF_TOTALLYFROZEN)), RW(mo));
			Check("noBenchThing", Count("Map29Board") == 1 && !M().Waiting(), "");
			Check("twoBlanksInTheRack", b1 && b2 && !b3 && AjarBlank.Uncut(b1) && AjarBlank.Uncut(b2) && Region(b1) == "shop" && Region(b2) == "shop",
				DoorS(b1) .. "; " .. DoorS(b2) .. "; " .. DoorS(b3));
			Check("twoPatternsNoBaysNoStands", Pat(PAT_RED) && Pat(PAT_YELLOW) && !Pat(150) && !Pat(151) && !Pat(152) && !F(104) && !F(102) && !F(105)
				&& !Stand(301) && !Stand(302) && !Stand(303) && Walled(PAT_RED, "AJPN1") && Walled(PAT_YELLOW, "AJPN4"),
				LineWords(PAT_RED) .. "; " .. LineWords(PAT_YELLOW));
			Check("pinkOldInFrameC", pink && pink.frame == F(FRAME_C) && pink.IsOld() && pink.oldYears == 10 && LinkedTo(FRAME_C, PINK_FAR) && LinkedTo(PINK_FAR, FRAME_C), PinkS());
			Check("framesEmpty", F(BRASS) && !F(BRASS).door && F(FRAME_B) && !F(FRAME_B).door && F(X1_FRAME) && F(X2_FRAME) && F(X3_FRAME), "");
			Next();
		}
		// the works order, on the way to the blanks
		ToShop(mo);
		WM(mo, 1010, -696); UseNow(mo, 0); Pause(2);
		if (S())
		{
			Check("theWorksOrderSays", h.said == Map29.SHEET_WORDS, SaidNow());
			Check("theWorksOrderTellsCutAndHung", h.said.IndexOf(SHEET_RED4) >= 0 && h.said.IndexOf(SHEET_YELLOW4) >= 0 && h.said.IndexOf(SHEET_TIME) >= 0
				&& h.said.IndexOf(SHEET_WAY_IN) >= 0, SaidNow());
			Next();
		}
		// 1. BLANK I taken
		TakeAt(mo, "tookBlankI", b1, 1040, -1024, 0);
		// by the dock, the street, the archway, the yard, the stair, the roofs, the lantern into the gallery, its gap into the hall
		ShopToStreet(mo);
		StreetToGallery(mo, "blankI");
		GalleryToHall(mo, "blankI");
		// 2. cut RED at the hall's pattern 201
		Cut(mo, "cutRedAt201", PAT_RED, b1, "RED");
		// the hall's gap into the well, up to the lobby, the staff passage and its door, the market, PINK, X3, its way out
		HallToLobby(mo, "red");
		LobbyToMarket(mo, "red");
		if (S() && Waited(150)) { Check("nightDoorShutAgain", NightDoorGap() < 1, String.Format("gap %.0f", NightDoorGap())); Next(); }
		MarketToX3(mo, "red");
		X3OutToStreet(mo, "red");
		if (S()) { Check("redStillInHand", h.carried == b1 && b1.Label() == "RED", RW(mo)); Next(); }
		// the Palace, its night room: 3. RED hung in the brass frame
		StreetToPalace(mo, "red");
		PalaceToNightRoom(mo, "red");
		Hang(mo, "hungRedInTheBrassFrame", BRASS, b1, PAT_RED);
		// back to the shop: 4. BLANK II taken
		NightRoomToStreet(mo);
		WM(mo, 2224, -700, 900);
		ToShop(mo);
		TakeAt(mo, "tookBlankII", b2, 1040, -928, 0);
		ShopToStreet(mo);
		// the Palace, through RED into the hall
		StreetToPalace(mo, "blankII");
		PalaceToNightRoom(mo, "blankII");
		Through(mo, "throughRedIntoTheHall", BRASS, "hall");
		HallToLobby(mo, "blankII");
		LobbyToMarket(mo, "blankII");
		MarketToX3(mo, "blankII");
		// the chain down to X2: 5. YELLOW cut at 204
		WV(mo, 2816, -1500); WV(mo, 2816, -1100); WV(mo, 2816, -960); Pause(15);
		IsIn(mo, "blankIIDownTheChainIntoX2", "X2", 96);
		Cut(mo, "cutYellowAt204", PAT_YELLOW, b2, "YELLOW");
		X2OutToStreet(mo, "yellow");
		// the Palace: 6. YELLOW hung in frame b
		StreetToPalace(mo, "yellow");
		WM(mo, 1610, -3344); WM(mo, 1216, -3344);
		Hang(mo, "hungYellowInFrameB", FRAME_B, b2, PAT_YELLOW);
		// the night's work told, once, WORK_DELAY after the last line is hung
		if (S()) { workAt = level.maptime; Check("bothLinesHung", M().LinesHung(), DoorS(b1) .. "; " .. DoorS(b2)); Next(); }
		if (S() && (M().workTold || Waited(200)))
		{
			int d = M().workToldAt - workAt;
			Check("theNightsWorkTold", M().workTold && M().workSays == 1 && h.said == Map29.WORK_WORDS && d >= Map29.WORK_DELAY - 8 && d <= Map29.WORK_DELAY + 8,
				String.Format("%d tics after the hang; %s", d, SaidNow()));
			Next();
		}
	}

	// =================================================================================================================
	// Stage 2 (2026-12-14): the morning by itself and the ways by the hour (map29.zs Map29.AutoWait, Hours)
	// =================================================================================================================
	// the service stair: from the hall (out of 201's stub or anywhere in its south half) down to the well, up into the
	// lobby; and back up (open by day: the grille)
	void HallDownTheStair(Actor mo, string name)
	{
		WS(mo, 720, 60); WS(mo, 720, -64); WS(mo, 940, -64); WS(mo, 992, -64);
		if (S()) { Check(name .. "DownTheServiceStair", abs(mo.pos.z + 192) < 1, RW(mo)); Next(); }
		WS(mo, 992, 100); WS(mo, 992, 464); WS(mo, 1140, 464);
		IsIn(mo, name .. "UpInTheLobby", "lobby", 0);
	}
	void LobbyUpTheStair(Actor mo, string name)
	{
		WS(mo, 1140, 464); WS(mo, 992, 464); WS(mo, 992, 100); WS(mo, 992, -64); WS(mo, 940, -64); WS(mo, 720, -64); WS(mo, 720, 60);
		IsIn(mo, name .. "UpTheServiceStairInTheHall", "hall", 0);
	}
	// the Palace (anywhere in its auditorium's back half) to the night room, and back
	void PalaceBackToNightRoom(Actor mo, string name)
	{
		WM(mo, 1610, -3344); WM(mo, 1610, -3450);
		PalaceToNightRoom(mo, name);
	}
	void NightRoomToFrameB(Actor mo)
	{
		WM(mo, 1584, -3640); WM(mo, 1600, -3540); WM(mo, 1610, -3344); WM(mo, 1300, -3344);
	}

	// --- 6: the whole level played, the night and the day, by real movement and real USE: eight door actions ---------
	bool home6;
	// m6part 2 (since stage 3): the same play with the day's companies in from the morning on: each that comes on the
	// day's way is listed with where it and he are, and taken away the next tic (CompaniesOnTheDaysWay; a scripted walk
	// cannot pass a fight). AJARTEST map29DayWithCompanies=1.
	bool Companies6() { return UserPart("m6part") == 2; }
	string Done6() { return Companies6() ? "map29DayWithCompanies" : "map29DayPlayed"; }
	void Play6(Actor mo)
	{
		if (Companies6() && M().morning && !h.keepAmbushers) { h.keepAmbushers = true; mo.bDontThrust = true; Info(String.Format("the companies kept from t=%d", level.maptime)); }
		for (int i = 0; i < cameGone.Size(); i++) if (cameGone[i]) cameGone[i].Destroy();
		cameGone.Clear();
		Night(mo);
		// out by the Palace's front onto the street: the morning comes by itself
		WM(mo, 1610, -3344); WM(mo, 1610, -3184); WM(mo, 1730, -3184); WM(mo, 1860, -3200); WM(mo, 1920, -3344); WM(mo, 2100, -3344);
		if (S()) { Check("noWaitInThePalacesDoorway", M().waitFrom < 0, RW(mo) .. "; " .. M().whyNot); Next(); }
		if (S() && (M().waitFrom >= 0 || Go(mo, (2300, -3344), 200))) Next();
		if (S() && Waited(10))
		{
			Check("theWaitBeginsByItselfAtThePalacesFront", M().Waiting() && (mo.player.cheats & CF_TOTALLYFROZEN) && Map29.OnTheStreet(mo.pos.xy), RW(mo) .. "; " .. M().whyNot);
			Next();
		}
		if (S() && M().morning)
		{
			let m = M();
			Check("theMorningAtThePalacesFront", m.hoursDone == 15 && m.InScene() && h.said != Map29.TURN_WORDS, String.Format("hours %d, scene from %d; %s", m.hoursDone, m.sceneFrom, SaidNow()));
			Next();
		}
		// the turn shown (stage 3): then the view back to him, his control, the turn's words
		if (S() && M().turnAt >= 0)
		{
			let m = M();
			Check("theTurnAfterTheScene", !(mo.player.cheats & CF_TOTALLYFROZEN) && mo.player.camera == mo && h.said == Map29.TURN_WORDS && m.turnSays == 1
				&& m.turnAt - m.sceneFrom >= 175 && m.turnAt - m.sceneFrom <= 280, String.Format("the scene %d tics; %s", m.turnAt - m.sceneFrom, SaidNow()));
			Next();
		}
		if (S() && M().gateDown) { Check("gateDownAfterTheTurn", (fought ? gateTic : level.maptime) - M().turnAt == Map29.GATE_FALLS, String.Format("%d tics after the turn", (fought ? gateTic : level.maptime) - M().turnAt)); Next(); }
		// the market's west gateway (open since 8.00), PINK into X3, the chain down to X2
		WM(mo, 2300, -3296); WM(mo, 2500, -3296);
		IsIn(mo, "dayInTheMarketByItsGateway", "market", 8);
		WM(mo, 3100, -3296);
		MarketToX3(mo, "day");
		WV(mo, 2816, -1500); WV(mo, 2816, -1100); WV(mo, 2816, -960); Pause(15);
		IsIn(mo, "dayDownTheChainIntoX2", "X2", 96);
		// through YELLOW from its far side (204) into the shut Palace, at frame b; the night room; through RED into the
		// shut bank's hall, out of 201's stub
		Through(mo, "dayThroughYellowIntoThePalace", PAT_YELLOW, "palace");
		PalaceBackToNightRoom(mo, "day");
		Through(mo, "dayThroughRedIntoTheHall", BRASS, "hall");
		// down the stair (its grille open), the lobby, the strongroom open: 7. VIOLET taken
		HallDownTheStair(mo, "day");
		WS(mo, 1200, 320); WS(mo, 1480, 320);
		IsIn(mo, "dayInTheVault", "vault", 0);
		TakeAt(mo, "tookViolet", violet, 1618 + SDX, 320 + SDY, 0);
		// back up the stair with VIOLET, through RED from the hall into the night room
		WS(mo, 1200, 320);
		LobbyUpTheStair(mo, "violet");
		Through(mo, "violetThroughRedIntoTheNightRoom", PAT_RED, "nightroom");
		// the walk home (since 2026-12-23 the level ends NOW): RED's frame and b refuse VIOLET, through YELLOW into X2, the
		// street, the fallen gate, door 4, NOW's square, the shelter's stair; 8. VIOLET hung in the night room; out through it
		HomeFromTheBackRoom(mo);
	}
	bool Mode6() { return fought || CVar.GetCVar("ajar_autotest").GetInt() == 6; }
	string DoneHome() { return Mode6() ? Done6() : Done38(); }
	override void WorldUnloaded(WorldEvent e)
	{
		if (AllDead50()) CVar.FindCVar("ajar_m29start").SetInt(0);
		if (!Testing() || finished || !(AllDead50() || Mode6() || Mode51() || CVar.GetCVar("ajar_autotest").GetInt() == 38)) return;
		Nobody50("AtTheEnd");
		if (Mode6()) CompaniesOnTheDaysWay();
		// RED and YELLOW stay hung THEN: he goes home with empty hands, through VIOLET
		Check("wentHomeNowThroughViolet", home6 && h && !h.carried && violet && violet.frame == F(HOME_NOW) && h.wayOutBuilt && lastIn == "night room NOW"
			&& b1 && b1.frame == F(BRASS) && b2 && b2.frame == F(FRAME_B), "last in " .. lastIn .. ", hand " .. (h ? Hand() : "?") .. "; " .. DoorS(b1) .. "; " .. DoorS(b2));
		Done(DoneHome());
		CVar.FindCVar("ajar_autotest").SetInt(0);       // (the next map's tests stay out)
	}

	// --- 38, 39: the end NOW (2026-12-23, the rough version) -----------------------------------------------------------
	const HOME_NOW = 128;                  // map_secondfix NOW_FRAME: the brass frame in the night room over NOW's shelter
	const VIOLET_FAR = 205;
	const HOME_MOUTH = 590;
	// the exits by crossing among the way out's mouths: how many are south of NOW_Y (none, ever), how many north
	string Mouths(out int then, out int now)
	{
		then = now = 0;
		int all = 0;
		let it = level.CreateLineIdIterator(HOME_MOUTH);
		int i;
		while ((i = it.Next()) >= 0)
		{
			Line l = level.lines[i];
			all++;
			if (l.special == 243 && (l.activation & SPAC_Cross)) { if (l.v1.p.y > Map29.NOW_Y) now++; else then++; }
		}
		return String.Format("%d mouth lines, exits %d THEN, %d NOW", all, then, now);
	}
	string lastIn;                 // the last step's place: where he was as the level ended
	void Home38(Actor mo)
	{
		int a, b;
		string s;
		if (Mode51()) Watch51(mo);
		if (S())
		{
			mo.bDontThrust = true;
			mo.player.cheats |= CF_NOTARGET;
			if (Mode51()) { h.keepAmbushers = true; mo.player.cheats |= CF_GODMODE; mo.bThruActors = true; }
			FindDoors();
			M().StartInTheVault(PlayerPawn(mo));
			Next();
		}
		if (S() && Waited(5))
		{
			Check("startsByDayInTheVault", M().morning && M().turnAt >= 0 && Region(mo) == "vault" && !h.carried && violet && !violet.frame, RW(mo) .. "; " .. DoorS(violet));
			Check("theNightsLinesHang", M().LinesHung() && LinkedTo(BRASS, PAT_RED) && LinkedTo(PAT_RED, BRASS) && LinkedTo(FRAME_B, PAT_YELLOW), DoorS(b1) .. "; " .. DoorS(b2));
			Check("theWayOutsFrameEmpty", F(HOME_NOW) && !F(HOME_NOW).door && F(HOME_NOW).pos.y > Map29.NOW_Y && !h.wayOutBuilt, LineWords(HOME_NOW));
			Nobody50("AtTheStart");
			s = Mouths(a, b);
			Check("noExitYet", a == 0 && b == 0, s);
			Check("labelThen", AjarTimeLabel.Text(mo) == "40 YEARS BACK", AjarTimeLabel.Text(mo));
			Next();
		}
		if (Mode51()) WithoutViolet51(mo);
		TakeAt(mo, "tookViolet", violet, 1618 + SDX, 320 + SDY, 0);
		if (S() && (!AllDead50() || Waited(70))) { Nobody50("WithVioletTaken"); Next(); }      // (her company would have come by now)
		WS(mo, 1200, 320);
		LobbyUpTheStair(mo, "violet");
		Through(mo, "violetThroughRedIntoTheBackRoom", PAT_RED, "nightroom");
		HomeFromTheBackRoom(mo);
	}
	// the way home from the back room with VIOLET in hand, to the level's end (modes 6, 38 and 50)
	void HomeFromTheBackRoom(Actor mo)
	{
		int a, b;
		string s;
		// 190 is RED's alone
		UseAt(mo, BRASS);
		if (S()) { Check("redsFrameRefusesViolet", h.carried == violet && b1.frame == F(BRASS) && !h.wayOutBuilt, SaidNow()); Next(); }
		WM(mo, 1480, -3808); RunOn(mo, 180, 20);
		if (S()) { Check("theBackRoomsWestEndIsAWall", Region(mo) == "nightroom" && mo.pos.x > 1424, RW(mo)); Next(); }
		WM(mo, 1584, -3760);
		NightRoomToFrameB(mo);
		UseAt(mo, FRAME_B);
		if (S()) { Check("frameBRefusesViolet", h.carried == violet && b2.frame == F(FRAME_B), SaidNow()); Next(); }
		Through(mo, "violetThroughYellowIntoX2", FRAME_B, "X2");
		X2OutToStreet(mo, "violet");
		if (S()) { Check("violetStillInHand", h.carried == violet, RW(mo)); Next(); }
		WM(mo, 2224, -850);
		if (Mode51()) Street51(mo);
		WM(mo, 2224, -300); WM(mo, 2288, -60);
		if (S() && (M().gateDown || Waited(200))) { Check("theGateIsDown", M().gateDown, ""); Next(); }
		WM(mo, 2288, 110);
		IsIn(mo, "violetThroughTheGate", "square", 0);
		if (Mode51()) Guard51(mo);
		WM(mo, 2218, 200); WM(mo, 2218, 480); WM(mo, 2240, 600);
		if (S() && Ahead(mo, 90, 70))
		{
			Check("violetThroughDoor4", Region(mo) == "now" && h.carried == violet, RW(mo));
			Check("labelNow", AjarTimeLabel.Text(mo) == "YOUR OWN TIME", AjarTimeLabel.Text(mo));
			Nobody50("ThroughDoor4");
			Nobody51("OnTheSquareNow");
			Next();
		}
		// in at the shelter's open doorway: no frame there, a USE with VIOLET in hand does nothing
		WM(mo, 2496, 8716);
		UseNow(mo, 270);
		Pause(2);
		if (S())
		{
			int near = 0;
			let fi = ThinkerIterator.Create("AjarFrame");
			AjarFrame f;
			while (f = AjarFrame(fi.Next())) if ((f.pos.xy - (2496, 8680)).Length() < 100) near++;
			Check("theShelterDoorwayTakesNoDoor", !near && h.carried == violet && !violet.frame && !h.wayOutBuilt && h.said == "", String.Format("%d frames near; ", near) .. SaidNow());
			Next();
		}
		if (Mode51() && S() && Waited(350)) { Nobody51("AtTheSheltersDoorwayTenSecondsOn"); Next(); }
		WM(mo, 2496, 8650); WM(mo, 2550, 8560);
		IsIn(mo, "upTheStairIntoTheNightRoom", "night room NOW", 64);
		if (S()) { Check("violetCarriedIn", h.carried == violet, RW(mo)); Next(); }
		WM(mo, 2640, 8464);
		UseAt(mo, HOME_NOW);
		if (S())
		{
			s = Mouths(a, b);
			Check("heStandsInTheNightRoom", Region(mo) == "night room NOW" && abs(mo.pos.z - 64) < 2, RW(mo));
			if (Check("violetHungInTheNightRoom", violet.frame == F(HOME_NOW) && !h.carried && h.wayOutBuilt && LinkedTo(HOME_NOW, VIOLET_FAR) && LinkedTo(VIOLET_FAR, HOME_NOW),
				SaidNow() .. "; " .. DoorS(violet))) actions++;
			Check("theWayOutSaid", h.said.IndexOf("That is the way out.") >= 0, SaidNow());
			Check("theExitsNowOnly", a == 0 && b > 0, s);
			if (Mode6()) Check("eightDoorActions", actions == 8, String.Format("%d", actions));
			else Check("twoDoorActionsByDay", actions == 2, String.Format("%d", actions));
			Nobody50("InTheNightRoom");
			Nobody51("InTheNightRoom");
			home6 = true;
			Next();
		}
		W(mo, Off(HOME_NOW, 40), 500);
		if (S()) { lastIn = Region(mo); if (Ahead(mo, InAngle(HOME_NOW) + 180, 40)) Next(); }
		if (S() && Waited(70)) { Check("wentHomeNow", false, "still in the level: " .. RW(mo)); if (Mode6()) CompaniesOnTheDaysWay(); Done(DoneHome()); }
	}
	// 50: the start with everybody dead. The cvar is set before the level's first tic, so that the level's own start
	// runs (one given on the command line is left: the counter-test).
	bool AllDead50() { return Testing() && CVar.GetCVar("ajar_autotest").GetInt() == 50; }
	string Done38() { return Mode51() ? "map29WalkHome" : AllDead50() ? "map29HomeAllDead" : "map29HomeNow"; }
	// 51: the walk home's companies, each ambusher of theirs (map29town.zs AHEAD, BEHIND, GUARD) followed: when it went
	// off, where he stood then, and the monster that stood up there
	bool Mode51() { return CVar.GetCVar("ajar_autotest").GetInt() == 51; }
	Array<AjarAmbush> w51;
	Array<int> w51place, w51tic, w51kind;
	Array<double> w51x, w51y, w51hx, w51hy;
	Array<Actor> w51mo;
	void Watch51(Actor mo)
	{
		if (tic == 1 || !w51.Size())
		{
			let it = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush a;
			while (a = AjarAmbush(it.Next()))
				if (a.args[0] == 69 && Map29Town.WalkHome(a))
				{
					w51.Push(a); w51place.Push(a.args[4]); w51tic.Push(-1); w51kind.Push(a.args[1]); w51mo.Push(null);
					w51x.Push(a.pos.x); w51y.Push(a.pos.y); w51hx.Push(0); w51hy.Push(0);
				}
			return;
		}
		for (int i = 0; i < w51.Size(); i++)
		{
			if (w51tic[i] >= 0 || w51[i]) continue;
			w51tic[i] = tic; w51hx[i] = mo.pos.x; w51hy[i] = mo.pos.y;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			class<Actor> c = AjarHandler.AmbushClass(w51kind[i]);
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.GetClass() == c && (a.pos.xy - (w51x[i], w51y[i])).Length() < 48) w51mo[i] = a;
		}
	}
	int Placed51(int place) { int n = 0; for (int i = 0; i < w51.Size(); i++) if (w51place[i] == place) n++; return n; }
	int Came51(int place) { int n = 0; for (int i = 0; i < w51.Size(); i++) if (w51place[i] == place && w51tic[i] >= 0) n++; return n; }
	int Seen51(int place) { int n = 0; for (int i = 0; i < w51.Size(); i++) if (w51place[i] == place && w51tic[i] >= 0 && w51mo[i]) n++; return n; }
	int First51(int place) { int t = 0x7fffffff; for (int i = 0; i < w51.Size(); i++) if (w51place[i] == place && w51tic[i] >= 0) t = min(t, w51tic[i]); return t; }
	double Nearest51(int place)
	{
		double d = 99999;
		for (int i = 0; i < w51.Size(); i++) if (w51place[i] == place && w51tic[i] >= 0) d = min(d, ((w51x[i], w51y[i]) - (w51hx[i], w51hy[i])).Length());
		return d;
	}
	string Kinds51(int place)
	{
		string s;
		for (int i = 0; i < w51.Size(); i++) if (w51place[i] == place && w51tic[i] >= 0) s = s .. (w51mo[i] ? " " .. w51mo[i].GetClassName() : " (none)");
		return s;
	}
	int Should51(int place)
	{
		static const int N[] = { 4, 1, 1, 5, 3, 2, 6, 4, 3 };   // skills 1, 2, 3 and up: ahead, behind, the guard
		return N[clamp(G_SkillPropertyInt(SKILLP_ACSReturn), 0, 2) * 3 + place - Map29Town.AHEAD];
	}
	bool NoneYet51() { return !Came51(Map29Town.AHEAD) && !Came51(Map29Town.BEHIND) && !Came51(Map29Town.GUARD); }
	string All51() { return String.Format("came: ahead %d, behind %d, the guard %d", Came51(Map29Town.AHEAD), Came51(Map29Town.BEHIND), Came51(Map29Town.GUARD)); }
	void WithoutViolet51(Actor mo)
	{
		if (S())
		{
			int a = Placed51(Map29Town.AHEAD), b = Placed51(Map29Town.BEHIND), g = Placed51(Map29Town.GUARD);
			Check("theWalkHomesCompaniesWait", a == Should51(Map29Town.AHEAD) && b == Should51(Map29Town.BEHIND) && g == Should51(Map29Town.GUARD) && NoneYet51(),
				String.Format("skill %d: ahead %d, behind %d, the guard %d", G_SkillPropertyInt(SKILLP_ACSReturn) + 1, a, b, g));
			Pose(mo, 2224, -400, 90);
			Next();
		}
		if (S() && Waited(175)) { Check("noneInTheStreetWithoutViolet", NoneYet51() && Map29.OnTheStreet(mo.pos.xy), All51() .. "; " .. RW(mo)); Pose(mo, 2200, 300, 90); Next(); }
		if (S() && Waited(105)) { Check("noneOnTheSquareWithoutViolet", NoneYet51() && Region(mo) == "square", All51() .. "; " .. RW(mo)); PoseS(mo, 1480, 320, 0); Next(); }
		if (S() && Waited(10)) Next();
		// (in play the day's way to the vault takes minutes: the turn's three waves are out of NOW long before VIOLET)
		if (S() && ((!Waiting(TURN, 0) && !Waiting(TURN, 18) && !Waiting(TURN, 43) && !AliveNow51()) || Waited(35 * 150)))
		{
			Check("theTurnsCompanyOutOfNow", !AliveNow51(), String.Format("%d alive NOW, %d tics after the turn", AliveNow51(), level.maptime - M().turnAt));
			Next();
		}
	}
	int AliveNow51()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.pos.y > Map29.NOW_Y) n++;
		return n;
	}
	void Street51(Actor mo)
	{
		if (S()) { Check("noneBeforeTheStreet", NoneYet51(), All51() .. "; " .. RW(mo)); mo.player.cheats &= ~CF_NOTARGET; Next(); }
		WM(mo, 2224, -600);
		if (S() && (Came51(Map29Town.BEHIND) == Should51(Map29Town.BEHIND) || Waited(35 * 12)))
		{
			int a = Map29Town.AHEAD, b = Map29Town.BEHIND;
			Check("theStreetsCompanyAhead", Seen51(a) == Should51(a) && Nearest51(a) >= Map29Town.NOT_NEARER, String.Format("%d of %d:%s; the nearest %.0f from him", Seen51(a), Should51(a), Kinds51(a), Nearest51(a)));
			Check("thenBehindHim", Seen51(b) == Should51(b) && Nearest51(b) >= Map29Town.NOT_NEARER && First51(b) - First51(a) >= 70, String.Format("%d of %d:%s; the nearest %.0f from him; %d tics after", Seen51(b), Should51(b), Kinds51(b), Nearest51(b), First51(b) - First51(a)));
			Check("theGuardNotYet", !Came51(Map29Town.GUARD), All51());
			Next();
		}
	}
	void Guard51(Actor mo)
	{
		int g = Map29Town.GUARD;
		if (S() && (Came51(g) == Should51(g) || Waited(35 * 10)))
		{
			double d = 99999;
			for (int i = 0; i < w51.Size(); i++) if (w51place[i] == g) d = min(d, ((w51x[i], w51y[i]) - (2240, 704)).Length());
			Check("theGuardAtTheGate", Seen51(g) == Should51(g) && Nearest51(g) >= Map29Town.NOT_NEARER && d >= 160, String.Format("%d of %d:%s; the nearest %.0f from him, %.0f from door 4", Seen51(g), Should51(g), Kinds51(g), Nearest51(g), d));
			Next();
		}
	}
	void Nobody51(string when)
	{
		if (!Mode51()) return;
		int n = 0, then = 0;
		string who;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			if (a.pos.y <= Map29.NOW_Y) { then++; continue; }
			if (n++ < 4) who = who .. String.Format("; %s at (%.0f, %.0f)", a.GetClassName(), a.pos.x, a.pos.y);
		}
		Check("nobody" .. when, !n && then > 0 && M().doorBarred, String.Format("%d alive NOW, %d THEN, door 4 barred %d%s", n, then, M().doorBarred, who));
	}
	int came50;                    // monsters that came after the level's start
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || !AllDead50()) return;
		if (!CVar.GetCVar("ajar_m29start").GetInt()) CVar.FindCVar("ajar_m29start").SetInt(2);
		AjarHandler(EventHandler.Find("AjarHandler")).keepAmbushers = true;
		FindDoors();               // (the blanks, before the start cuts them)
		came50 = 0;
	}
	void Nobody50(string when)
	{
		if (!AllDead50()) return;
		int alive = 0, due = 0;
		string who;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a is "AjarAmbush") due++;
			if (a.bIsMonster && a.health > 0 && alive++ < 4) who = who .. String.Format("; %s at (%.0f, %.0f)", a.GetClassName(), a.pos.x, a.pos.y);
		}
		Check("nobodyAlive" .. when, !alive && !due && !came50 && M().startKept,
			String.Format("%d alive, %d due, %d came; %d kept from coming at the start%s", alive, due, came50, M().startKept, who));
	}

	// 39 (day, the night's work done by script at tic 2; one picture every 40 tics):
	//   1 NOW, straight ahead as he comes out of door 4; 2 from door 4, turned to the shelter; 3 the shelter's open doorway, 110 before it
	//   4 at a slant from the east; 5 at the doorway, inward; 6 the landing, into the night room
	//   7 in the night room: the empty brass frame; 8 VIOLET's far side; 9 from the landing back out onto the square
	//   10 THEN, 60 before door 4 from the east; 11 100 before it; 12 THEN, from the gateway
	//   13 VIOLET hung (at 485): the brass frame from the west; 14 close; 15 the far side, open
	//   16 the frame at a slant; 17 the far side at a slant; 18 the doorway again
	//   19 THEN: 190 with RED
	void Pictures39(Actor mo)
	{
		if (tic == 1) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; FindDoors(); }
		if (tic == 2) M().StartInTheVault(PlayerPawn(mo));
		if (tic == 483) { Carry(violet); HangBy(mo, violet, HOME_NOW); }
		if (tic == 5) Pose(mo, 2240, 8860, 270);
		if (tic == 45) Pose(mo, 2240, 8850, 326);
		if (tic == 85) Pose(mo, 2496, 8800, 270);
		if (tic == 125) Pose(mo, 2560, 8820, 235);
		if (tic == 165) Pose(mo, 2496, 8715, 270);
		if (tic == 205) Pose(mo, 2540, 8606, 285);
		if (tic == 245) Pose(mo, 2520, 8464, 0);
		if (tic == 285) Pose(mo, 2760, 8464, 180);
		if (tic == 325) Pose(mo, 2496, 8606, 90);
		if (tic == 365) Pose(mo, 2330, 644, 139);
		if (tic == 405) Pose(mo, 2376, 604, 139);
		if (tic == 445) Pose(mo, 2288, 60, 96);
		if (tic == 485) Pose(mo, 2520, 8464, 0);
		if (tic == 525) Pose(mo, 2740, 8464, 0);
		if (tic == 565) Pose(mo, 2760, 8464, 180);
		if (tic == 605) Pose(mo, 2700, 8400, 32);
		if (tic == 645) Pose(mo, 2600, 8540, 200);
		if (tic == 685) Pose(mo, 2496, 8800, 270);
		if (tic == 725) Pose(mo, 1500, -3808, 0);
		mo.vel = (0, 0, 0);
		if (tic == 800) Done("map29Pictures39");
	}

	// --- 7: the ways by the hour and the morning's conditions (posed starts; real movement and real USE) --------------
	// posed at (x, y) facing ang, a door in the hand or not, the forward key held n tics: where he ends
	void Try7(Actor mo, string name, bool carry, double x, double y, double ang, int n, double x1, double y1, double x2, double y2)
	{
		if (S()) { Hold(carry); Pose(mo, x, y, ang); Next(); }
		RunOn(mo, ang, n);
		Pause(12);
		if (S())
		{
			Check(name, mo.pos.x >= x1 && mo.pos.x <= x2 && mo.pos.y >= y1 && mo.pos.y <= y2,
				String.Format("%s; to end in (%.0f, %.0f)-(%.0f, %.0f)", RW(mo), x1, y1, x2, y2));
			Next();
		}
	}
	// posed facing ang, a real USE: what is said (and nothing else changes: the check's own)
	void Says7(Actor mo, string name, double x, double y, double ang, string words)
	{
		if (S()) { Hold(false); Pose(mo, x, y, ang); Next(); }
		UseNow(mo, ang);
		Pause(3);
		if (S()) { Check(name, h.said == words, SaidNow()); Next(); }
	}
	// the morning's look where he is: why not (or "" if it would begin now)
	void Why7(Actor mo, string name, string why, int n = 12)
	{
		Pause(n);
		if (S()) { Check(name, M().waitFrom < 0 && M().whyNot == why, String.Format("'%s'; %s", M().whyNot, RW(mo))); Next(); }
	}
	// posed somewhere inside, the hold off: no wait
	void Inside7(Actor mo, string name, Vector2 p, string region)
	{
		if (S()) { M().testHold = false; Pose(mo, p.x, p.y, 0); Next(); }
		Pause(12);
		if (S()) { Check(name, M().waitFrom < 0 && Region(mo) == region && M().whyNot == "not on the street", String.Format("'%s'; %s", M().whyNot, RW(mo))); M().testHold = true; Next(); }
	}
	Actor demon7;
	double lastX;
	void Hours7(Actor mo)
	{
		if (S()) { FindDoors(); FindPink(); mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; M().testHold = true; Next(); }
		// --- the night: the night's ways open, the day's shut
		Try7(mo, "palaceFrontOpenAtNight", false, 2150, -3344, 180, 30, 1104, -3584, 2030, -3104);
		Try7(mo, "archwayOpenAtNight", false, 2300, -1232, 0, 20, 2460, -1300, 3100, -1150);
		Try7(mo, "wicketOpenAtNight", false, 2380, -2648, 0, 24, 2496, -2700, 2800, -2600);
		Try7(mo, "gatewayNorthShutAtNight", false, 2300, -3296, 0, 30, 2048, -3400, 2400, -3200);
		Try7(mo, "gatewaySouthShutAtNight", false, 2300, -3552, 0, 30, 2048, -3650, 2400, -3450);
		Try7(mo, "gatewayShutToADoorAtNight", true, 2300, -3296, 0, 30, 2048, -3400, 2400, -3200);
		Try7(mo, "gatewayShutFromTheMarketAtNight", false, 2560, -3296, 180, 30, 2416, -3400, 2700, -3200);
		Says7(mo, "marketSaysAtNight", 2380, -3296, 0, Map29.MARKET_WORDS);
		Says7(mo, "grilleSaysAtNight", 720 + SDX, 40 + SDY, 270, Map29.GRILLE_WORDS);
		// a demon after him, he in the market: it does not come through
		if (S())
		{
			Hold(false);
			Pose(mo, 2700, -3296, 180);
			mo.player.cheats &= ~CF_NOTARGET;
			demon7 = Actor.Spawn("Demon", (2250, -3296, FloorAt((2250, -3296))));
			demon7.target = mo;
			demon7.SetState(demon7.SeeState);
			Next();
		}
		if (S())
		{
			mo.vel = (0, 0, 0);
			if (demon7) demon7.target = mo;
			if (Waited(175))
			{
				Check("gatewaysShutToADemonAtNight", demon7 && demon7.health > 0 && demon7.pos.x < 2408 - 20 && Region(mo) == "market",
					demon7 ? String.Format("demon at (%.0f, %.0f)", demon7.pos.x, demon7.pos.y) : "no demon");
				if (demon7) demon7.Destroy();
				mo.player.cheats |= CF_NOTARGET;
				Next();
			}
		}
		// --- the morning's conditions: one line hung
		if (S()) { CutBy(mo, b1, PAT_RED); HangBy(mo, b1, BRASS); Pose(mo, 2224, -1500, 90); M().testHold = false; Next(); }
		Why7(mo, "noMorningWithRedOnly", "the lines not hung");
		if (S()) { M().testHold = true; CutBy(mo, b2, PAT_YELLOW); HangBy(mo, b2, FRAME_B); Next(); }
		if (S()) { Check("bothLinesHungByScript", M().LinesHung(), DoorS(b1) .. "; " .. DoorS(b2)); M().testHold = true; Next(); }
		// (YELLOW alone)
		if (S()) { h.Unhang(F(BRASS)); b1.carried = false; b1.Hide(); M().testHold = false; Next(); }
		Why7(mo, "noMorningWithYellowOnly", "the lines not hung");
		if (S()) { M().testHold = true; Carry(b1); HangBy(mo, b1, BRASS); Next(); }
		// both hung, he inside: no morning (the hold off at each place)
		Pause(Map29.WORK_DELAY + 10);
		if (S()) { Check("workTold", M().workTold && M().waitFrom < 0, SaidNow()); Next(); }
		Inside7(mo, "noMorningInThePalace", (1610, -3344), "palace");
		Inside7(mo, "noMorningInTheNightRoom", (1584, -3760), "nightroom");
		Inside7(mo, "noMorningInTheHall", SP(400, 320), "hall");
		Inside7(mo, "noMorningInTheLobby", SP(1140, 464), "lobby");
		Inside7(mo, "noMorningInX1", (2640, -128), "X1");
		Inside7(mo, "noMorningInX2", B(2700, -880), "X2");
		Inside7(mo, "noMorningInX3", B(2700, -1616), "X3");
		Inside7(mo, "noMorningInTheMarket", (2700, -3296), "market");
		Inside7(mo, "noMorningInTheStaffPassage", (3500, -3184), "staff");
		// on the street by the ways that change with the hour: not yet
		if (S()) { M().testHold = false; Pose(mo, 2380, -1232, 0); Next(); }
		Why7(mo, "noMorningInTheArchwaysMouth", "not on the street");
		if (S()) { Pose(mo, 2330, -3424, 0); Next(); }
		Why7(mo, "noMorningByTheMarketsGateways", "not on the street");
		// a monster after him: not yet; dead, the morning would come
		if (S())
		{
			M().testHold = true;
			Pose(mo, 2224, -1500, 270);
			mo.player.cheats &= ~CF_NOTARGET;
			demon7 = Actor.Spawn("DoomImp", (2224, -2300, FloorAt((2224, -2300))));
			demon7.target = mo;
			demon7.SetState(demon7.SeeState);
			Next();
		}
		if (S() && Waited(5)) { M().testHold = false; Next(); }
		if (S()) { mo.vel = (0, 0, 0); if (Waited(30)) { Check("noMorningWithAMonsterAfterHim", M().waitFrom < 0 && M().whyNot == "a monster after him", String.Format("'%s'", M().whyNot)); Next(); } }
		if (S()) { M().testHold = true; if (demon7) demon7.DamageMobj(null, null, 1000, 'None', DMG_FORCED); mo.player.cheats |= CF_NOTARGET; Next(); }
		Why7(mo, "theMorningWouldComeWithTheMonsterDead", "");
		// the five ways out of where the lines are hung: each lands him on the morning's ground or one step from it
		// the Palace's front
		if (S()) { Hold(false); Pose(mo, 1990, -3344, 0); Next(); }
		WM(mo, 2100, -3344);
		Out7(mo, "palaceFront", 2200, -3344);
		// the wicket, out of the hall (empty hands)
		if (S()) { Pose(mo, 60 + SDX, 232 + SDY, 180); Next(); }
		RunOn(mo, 180, 12);
		Out7(mo, "wicket", 2300, -2648);
		// X1's way out (dropped into from X2), into its hall, out to the street
		if (S()) { Pose(mo, 2528, -150, 270); Next(); }
		WM(mo, 2528, -330); WM(mo, 2440, -330); WM(mo, 2380, -330);
		Out7(mo, "x1", 2280, -330);
		// X2's and X3's ways out
		if (S()) { Pose(mo, 2700 + BX, -976 + BY, 180); Next(); }
		X2OutToStreet(mo, "x2Out");
		Out7(mo, "x2", 2250, -976);
		if (S()) { Pose(mo, 2700 + BX, -1616 + BY, 180); Next(); }
		X3OutToStreet(mo, "x3Out");
		Out7(mo, "x3", 2250, -1616, true);
		// the wait, there (X3's way out): frozen, the turn shown (stage 3), the turn's words; the ways at their day
		if (S() && M().morning)
		{
			let m = M();
			Check("theMorningAfterX3sWayOut", m.hoursDone == 15 && m.InScene() && (mo.player.cheats & CF_TOTALLYFROZEN), String.Format("hours %d, scene from %d", m.hoursDone, m.sceneFrom));
			Next();
		}
		if (S() && M().turnAt >= 0)
		{
			Check("theTurnAfterX3sWayOut", !(mo.player.cheats & CF_TOTALLYFROZEN) && h.said == Map29.TURN_WORDS && M().turnSays == 1, SaidNow());
			Next();
		}
		// --- the day: the night's ways shut, the day's open
		Try7(mo, "palaceFrontShutByDayFromTheStreet", false, 2150, -3344, 180, 30, 2048, -3420, 2400, -3260);
		Try7(mo, "palaceFrontShutByDayFromInside", false, 1990, -3344, 0, 30, 1104, -3420, 2032, -3260);
		Says7(mo, "palaceSaysByDay", 2090, -3344, 180, Map29.PALACE_WORDS);
		Says7(mo, "palaceBackExitSaysByDay", 1180, -3520, 180, Map29.PALACE_WORDS);
		Try7(mo, "palaceBackExitShutByDay", false, 1180, -3520, 180, 30, 1136, -3600, 1400, -3440);
		Try7(mo, "palaceBackExitShutByDayFromTheLane", false, 1060, -3520, 0, 30, 900, -3600, 1120, -3440);
		Try7(mo, "archwayShutByDay", false, 2300, -1232, 0, 30, 2048, -1300, 2448, -1150);
		Try7(mo, "archwayShutByDayFromTheYard", false, 2560, -1232, 180, 30, 2448, -1300, 2800, -1150);
		Says7(mo, "archwaySaysByDay", 2420, -1232, 0, Map29.YARD_WORDS);
		Try7(mo, "wicketShutByDay", false, 2380, -2648, 0, 20, 2048, -2700, 2480, -2600);
		Try7(mo, "wicketShutByDayFromTheHall", false, 60 + SDX, 232 + SDY, 180, 20, 2496, -2700, 2800, -2600);
		Says7(mo, "wicketSaysByDay", 2450, -2648, 0, Map29.WICKET_WORDS);
		Says7(mo, "staffDoorSaysByDay", 3262, -3184, 180, Map29.STAFF_WORDS);
		Pause(60);
		if (S()) { Check("staffDoorShutByDay", NightDoorGap() < 1, String.Format("gap %.0f", NightDoorGap())); Next(); }
		Try7(mo, "staffDoorShutByDayWalked", false, 3300, -3184, 180, 20, 3220, -3232, 3696, -3136);
		Try7(mo, "gatewayNorthOpenByDay", false, 2300, -3296, 0, 30, 2416, -3400, 3216, -3200);
		Try7(mo, "gatewaySouthOpenByDay", true, 2300, -3552, 0, 30, 2416, -3650, 3216, -3450);
		Try7(mo, "gatewayOpenByDayFromTheMarket", true, 2560, -3552, 180, 30, 2048, -3650, 2400, -3450);
		// by day YELLOW taken down from b and carried on: through RED to the hall, down the stair, and back; hung again
		if (S()) { Hold(false); Pose(mo, 1300, -3344, 180); Next(); }
		UseAt(mo, FRAME_B);
		if (S()) { Check("yellowTakenDownByDay", h.carried == b2 && b2.Label() == "YELLOW" && !F(FRAME_B).door, SaidNow() .. "; " .. DoorS(b2)); Next(); }
		PalaceBackToNightRoom(mo, "yellowByDay");
		Through(mo, "yellowByDayThroughRedIntoTheHall", BRASS, "hall");
		HallDownTheStair(mo, "yellowByDay");
		if (S()) { Check("yellowByDayInTheLobby", h.carried == b2, RW(mo)); Next(); }
		LobbyUpTheStair(mo, "yellowByDay");
		Through(mo, "yellowByDayThroughRedIntoTheNightRoom", PAT_RED, "nightroom");
		NightRoomToFrameB(mo);
		Hang(mo, "yellowHungInBAgainByDay", FRAME_B, b2, PAT_YELLOW);
		// RED taken down by day, and hung again
		PalaceBackToNightRoom(mo, "redByDay");
		UseAt(mo, BRASS);
		if (S()) { Check("redTakenDownByDay", h.carried == b1 && !F(BRASS).door, SaidNow() .. "; " .. DoorS(b1)); Next(); }
		Hang(mo, "redHungAgainByDay", BRASS, b1, PAT_RED);
		if (S()) { Check("theWayStillOpen", LinkedTo(BRASS, PAT_RED) && LinkedTo(FRAME_B, PAT_YELLOW) && M().GrilleOpen(), ""); Done("map29Hours"); }
	}
	// after a way out: where it lands him (the morning's look), then one step on towards (x, y): it would begin. The last
	// (real): the hold off, the wait begins there
	void Out7(Actor mo, string name, double x, double y, bool real = false)
	{
		Pause(6);
		if (S()) { Info(String.Format("%s's way out lands him %s: '%s'", name, RW(mo), M().whyNot)); lastX = mo.pos.x; Next(); }
		if (S() && (M().NotYet(PlayerPawn(mo)) == "" || Go(mo, (x, y), 200))) { mo.vel.xy = (0, 0); Next(); }
		Pause(6);
		if (S())
		{
			Check(name .. "WayOutLandsOnTheMorningsGround", M().whyNot == "" && Map29.OnTheStreet(mo.pos.xy) && abs(mo.pos.x - lastX) <= 112,
				String.Format("'%s'; %s", M().whyNot, RW(mo)));
			if (real) M().testHold = false;
			Next();
		}
		if (real)
		{
			Pause(10);
			if (S()) { Check(name .. "TheWaitBegins", M().Waiting() && (mo.player.cheats & CF_TOTALLYFROZEN), RW(mo)); Next(); }
		}
	}

	// --- 8: save and load during the wait and after the morning (the cfg: save, wait, load) -------------------------
	void Save8(Actor mo)
	{
		let m = M();
		if (S()) { FindDoors(); mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; CutBy(mo, b1, PAT_RED); HangBy(mo, b1, BRASS); CutBy(mo, b2, PAT_YELLOW); HangBy(mo, b2, FRAME_B); Pose(mo, 2224, -1500, 270); Next(); }
		if (S() && m.waitFrom >= 0) { Info(String.Format("the wait begins at t=%d", level.maptime)); Next(); }
		if (S() && loaded >= 1)
		{
			Check("loadedDuringTheWait", loadWaiting && m.Waiting() && (mo.player.cheats & CF_TOTALLYFROZEN) && !m.morning, String.Format("t=%d; from %d; hours %d", level.maptime, m.waitFrom, m.hoursDone));
			Next();
		}
		if (S() && m.turnAt >= 0)
		{
			Check("theMorningAfterTheLoad", m.hoursDone == 15 && !(mo.player.cheats & CF_TOTALLYFROZEN) && SkyName() ~== Map29.DAY_SKY && m.turnSays == 1, String.Format("hours %d; sky %s", m.hoursDone, SkyName()));
			Next();
		}
		if (S() && loaded >= 2)
		{
			Check("loadedAfterTheMorning", m.morning && m.hoursDone == 15 && !m.Waiting() && !(mo.player.cheats & CF_TOTALLYFROZEN) && SkyName() ~== Map29.DAY_SKY,
				String.Format("t=%d; hours %d; sky %s", level.maptime, m.hoursDone, SkyName()));
			Next();
		}
		Try7(mo, "gatewayOpenAfterTheLoad", false, 2300, -3296, 0, 30, 2416, -3400, 3216, -3200);
		Try7(mo, "archwayShutAfterTheLoad", false, 2300, -1232, 0, 30, 2048, -1300, 2448, -1150);
		Try7(mo, "palaceShutAfterTheLoad", false, 2150, -3344, 180, 30, 2048, -3420, 2400, -3260);
		if (S()) { Check("grilleOpenAfterTheLoad", m.GrilleOpen() && !(L(GRILLE).flags & Line.ML_BLOCKING), ""); Done("map29Saved"); }
	}

	// --- 2: the fourth version's ways, by real movement (walks as mode 11's; points as seen in the body) ----------
	void Ways2()
	{
		// X2's way out (joint 4): onto the street, one way
		Wk2("x2OutEmpty", false, true, 2700, -976, 180, 2300, -976, 0, 0, false, 2048, -1100, 2400, -880, 8);
		Wk2("x2OutWithDoor", true, true, 2700, -976, 180, 2300, -976, 0, 0, false, 2048, -1100, 2400, -880, 8);
		Wk2("x2OutNotFromTheStreet", false, false, 2250, -976, 0, 2600, -976, 0, 0, false, 2048, -1100, 2400, -880, 8);
		// X3's way out (joint 5): under the roof's coping, onto the street, one way
		Wk2("x3OutEmpty", false, true, 2700, -1616, 180, 2580, -1616, 2360, -1616, false, 2048, -1760, 2400, -1500, 8);
		Wk2("x3OutWithDoor", true, true, 2700, -1616, 180, 2580, -1616, 2360, -1616, false, 2048, -1760, 2400, -1500, 8);
		Wk2("x3OutNotFromTheStreet", true, false, 2250, -1616, 0, 2600, -1616, 0, 0, false, 2048, -1760, 2400, -1500, 8);
		// the chain X3 -> X2, one way
		Wk2("chainX3ToX2WithDoor", true, true, 2816, -1500, 90, 2816, -960, 0, 0, true, 2528, -1008, 2848, -752, 96);
		Wk2("chainX3ToX2Empty", false, true, 2816, -1500, 90, 2816, -960, 0, 0, true, 2528, -1008, 2848, -752, 96);
		Wk2("chainNotBackUpToX3", false, true, 2816, -900, 270, 2816, -1300, 0, 0, true, 2528, -1008, 2848, -752, 96);
		// the chain X2 -> X1 (joint 6), one way; X1's way out to its hall, one way
		Wk2("chainX2ToX1WithDoor", true, true, 2688, -800, 90, 2688, -100, 0, 0, false, 2480, -256, 2800, 0, 48);
		Wk2("chainX2ToX1Empty", false, true, 2688, -800, 90, 2688, -100, 0, 0, false, 2480, -256, 2800, 0, 48);
		Wk2("chainNotBackFromX1", false, false, 2688, -100, 270, 2688, -600, 0, 0, false, 2480, -256, 2800, 0, 48);
		Wk2("x1OutToItsHallWithDoor", true, false, 2528, -150, 270, 2528, -330, 2440, -330, false, 2400, -368, 2560, -272, 0);
		Wk2("x1NotFromTheStreet", false, false, 2380, -320, 0, 2528, -320, 2528, -200, false, 2400, -368, 2560, -272, 0);
		// PINK's old door (frame c) between the market and X3, both ways, with a door and without
		Wk2("marketToX3Empty", false, false, 3100, -3424, 0, 0, 0, 0, 0, true, 2592, -1776, 2848, -1456, 144);
		Wk2("marketToX3WithDoor", true, false, 3100, -3424, 0, 0, 0, 0, 0, true, 2592, -1776, 2848, -1456, 144);
		Wk2("x3ToMarketEmpty", false, true, 2720, -1600, 270, 0, 0, 0, 0, false, 2960, -3520, 3216, -3296, 8);
		Wk2("x3ToMarketWithDoor", true, true, 2720, -1600, 270, 0, 0, 0, 0, false, 2960, -3520, 3216, -3296, 8);
		// the staff passage, both ways before its door; the door not from the market (a jib door: the wall)
		Wk2("staffPassageUpToTheLobby", true, false, 3300, -3184, 0, 3648, -3184, 3648, -2840, false, 3264, -2880, 3792, -2240, 0);
		Wk2("staffPassageDownFromTheLobby", true, false, 3648, -2840, 270, 3648, -3184, 3300, -3184, false, 3236, -3232, 3400, -3136, 8);
		Wk2("nightDoorNotFromTheMarket", true, false, 3150, -3184, 0, 3300, -3184, 0, 0, false, 2960, -3232, 3216, -3136, 8);
		// the service stair's grille: shut both ways, empty hands and with a door
		Wk2("grilleShutEmpty", false, false, 728 + SDX, 48 + SDY, 270, 728 + SDX, -64 + SDY, 0, 0, false, SDX, -16 + SDY, 768 + SDX, 640 + SDY, 0);
		Wk2("grilleShutWithDoor", true, false, 728 + SDX, 48 + SDY, 270, 728 + SDX, -64 + SDY, 0, 0, false, SDX, -16 + SDY, 768 + SDX, 640 + SDY, 0);
		Wk2("grilleShutFromBelow", false, false, 850 + SDX, -64 + SDY, 180, 720 + SDX, -64 + SDY, 728 + SDX, 48 + SDY, false, 680 + SDX, -160 + SDY, 1040 + SDX, -16 + SDY, -10000);
	}
	// a walk of mode 2: its start as seen (in the body or not), the angle, two points as seen ((0, 0): the forward key
	// held at the start's angle, however a doorway turns him), the box (as seen) and floor it ends in (-10000: any)
	const WALKTICS2 = 180;    // (a drop of 136 at the end of a walk takes its time)
	Array<bool> wsb, web;
	Array<double> wsa;
	void Wk2(string name, bool carry, bool startBody, double x, double y, double ang, double ax, double ay, double bx_, double by_,
	         bool endBody, double x1, double y1, double x2, double y2, double z)
	{
		Wk(name, carry, x, y, ax == 0 && ay == 0 ? 1 : bx_ == 0 && by_ == 0 ? 1 : 2, ax, ay, bx_, by_, 0, 0, x1, y1, x2, y2, z);
		wsb.Push(startBody); web.Push(endBody); wsa.Push(ang);
	}
	void Walk2(Actor mo)
	{
		if (wi >= wn.Size())
		{
			if (!finished) Console.Printf("AJARTEST map29Ways=1 checks=%d failed=%d", checks, fails);
			finished = true;
			return;
		}
		if (wt == 0)
		{
			Hold(wc[wi]);
			Vector2 s = wsb[wi] ? B(sx[wi], sy[wi]) : (sx[wi], sy[wi]);
			Pose(mo, s.x, s.y, wsa[wi]);
			wp = 0;
		}
		wt++;
		if (wt < WALKTICS2 - 20 && wp < np[wi])
		{
			Vector2 p = Pt(wi, wp);
			let pp = PlayerPawn(mo);
			if (p.x == 0 && p.y == 0) { if (wt < 70) { pp.player.cmd.forwardmove = RUNKEY; pp.HandleMovement(); } else mo.vel.xy = (0, 0); }
			else
			{
				Vector2 d = p - SeenAt(mo.pos.xy);
				if (d.Length() < 10) { wp++; if (wp == np[wi]) mo.vel = (0, 0, 0); }
				else
				{
					mo.angle = VectorAngle(d.x, d.y);
					pp.player.cmd.forwardmove = d.Length() < 48 ? RUNKEY / 4 : RUNKEY;
					pp.HandleMovement();
				}
			}
		}
		if (wt == WALKTICS2)
		{
			Vector2 s = SeenAt(mo.pos.xy);
			bool inBox = InBody(mo.pos.xy) == web[wi] && s.x >= bx1[wi] && s.x <= bx2[wi] && s.y >= by1[wi] && s.y <= by2[wi];
			bool onZ = bz[wi] < -9000 || abs(mo.pos.z - bz[wi]) < 4;
			Check(wn[wi], inBox && onZ, String.Format("at (%.0f, %.0f, %.0f) seen (%.0f, %.0f) %s, %s; to end in (%.0f, %.0f)-(%.0f, %.0f) at %.0f %s",
				mo.pos.x, mo.pos.y, mo.pos.z, s.x, s.y, InBody(mo.pos.xy) ? "in the body" : "on the ground", wc[wi] ? "a door in the hand" : "empty hands",
				bx1[wi], by1[wi], bx2[wi], by2[wi], bz[wi], web[wi] ? "in the body" : "on the ground"));
			wi++;
			wt = 0;
		}
	}

	// --- 3: the rules of the fourth version in this level's places (posed, real USE presses) -------------------------
	void Rules3(Actor mo)
	{
		if (S()) { FindDoors(); FindPink(); posing = true; mo.player.cheats |= CF_NOTARGET; Next(); }
		// the works order
		if (S()) { Pose(mo, 1010, -696, 0); Next(); }
		UseNow(mo, 0); Pause(2);
		if (S()) { Check("theWorksOrderSays", h.said == Map29.SHEET_WORDS && h.said.IndexOf(SHEET_RED4) >= 0 && h.said.IndexOf(SHEET_YELLOW4) >= 0, SaidNow()); Next(); }
		// PINK in frame c: an old door of ten years, not taken down, not swapped
		if (S())
		{
			Check("pinkTenYearsOld", pink && pink.IsOld() && pink.oldYears == 10 && pink.Colour() == 6 && pink.Stuck() && pink.frame == F(FRAME_C)
				&& !pink.bInvisible && pink.sprite == Actor.GetSpriteIndex('AJO6'), PinkS());
			h.carried = null;
			Next();
		}
		UseAt(mo, FRAME_C);
		if (S()) { Check("pinkNotTakenDown", pink.frame == F(FRAME_C) && !h.carried && LinkedTo(FRAME_C, PINK_FAR), SaidNow() .. "; " .. PinkS()); Next(); }
		if (S()) { Carry(b1); Next(); }
		UseAt(mo, FRAME_C);
		if (S()) { Check("pinkNotSwapped", pink.frame == F(FRAME_C) && h.carried == b1 && !b1.frame && LinkedTo(FRAME_C, PINK_FAR), SaidNow() .. "; " .. PinkS()); Next(); }
		// 201 cuts RED, once
		UseAt(mo, PAT_RED);
		if (S()) { Check("201CutsRed", b1.Label() == "RED" && SpentAt(PAT_RED, b1) && h.carried == b1, SaidNow() .. "; " .. DoorS(b1)); Next(); }
		if (S()) { Carry(b2); Next(); }
		UseAt(mo, PAT_RED);
		if (S()) { Check("201CutsOnce", b2.Label() == "BLANK II" && AjarBlank.Uncut(b2) && h.carried == b2, SaidNow() .. "; " .. DoorS(b2)); Next(); }
		// frame b refuses an uncut blank and RED
		UseAt(mo, FRAME_B);
		if (S()) { Check("frameBRefusesABlank", !F(FRAME_B).door && h.carried == b2, SaidNow() .. "; " .. DoorS(b2)); Next(); }
		if (S()) { Carry(b1); Next(); }
		UseAt(mo, FRAME_B);
		if (S()) { Check("frameBRefusesRed", !F(FRAME_B).door && h.carried == b1, SaidNow() .. "; " .. DoorS(b1)); Next(); }
		// X1's 108 and X2's 109 refuse RED
		UseAt(mo, X1_FRAME);
		if (S()) { Check("108RefusesRed", !F(X1_FRAME).door && h.carried == b1, SaidNow()); Next(); }
		UseAt(mo, X2_FRAME);
		if (S()) { Check("109RefusesRed", !F(X2_FRAME).door && h.carried == b1, SaidNow()); Next(); }
		// the brass frame takes RED
		UseAt(mo, BRASS);
		if (S()) { Check("brassFrameTakesRed", b1.frame == F(BRASS) && LinkedTo(BRASS, PAT_RED) && LinkedTo(PAT_RED, BRASS) && !h.carried, SaidNow() .. "; " .. DoorS(b1)); Next(); }
		// 204 cuts YELLOW, once
		if (S()) { Carry(b2); Next(); }
		UseAt(mo, PAT_YELLOW);
		if (S()) { Check("204CutsYellow", b2.Label() == "YELLOW" && SpentAt(PAT_YELLOW, b2) && h.carried == b2, SaidNow() .. "; " .. DoorS(b2)); Next(); }
		if (S()) { Check("blankIVAtTheSite", b4 != null, DoorS(b4)); if (b4) Carry(b4); Next(); }
		UseAt(mo, PAT_YELLOW);
		if (S()) { Check("204CutsOnce", b4 && AjarBlank.Uncut(b4) && h.carried == b4, SaidNow() .. "; " .. DoorS(b4)); Next(); }
		// 108 refuses YELLOW; 109 takes it (YELLOW only), and gives it back
		if (S()) { Carry(b2); Next(); }
		UseAt(mo, X1_FRAME);
		if (S()) { Check("108RefusesYellow", !F(X1_FRAME).door && h.carried == b2, SaidNow()); Next(); }
		UseAt(mo, X2_FRAME);
		if (S()) { Check("109TakesYellow", b2.frame == F(X2_FRAME) && !h.carried, SaidNow() .. "; " .. DoorS(b2) .. "; " .. LineWords(X2_FRAME)); Next(); }
		if (S()) { Carry(b2); Next(); }
		// frame b takes YELLOW: the two lines hung, the night's work told
		UseAt(mo, FRAME_B);
		if (S()) { workAt = level.maptime; Check("frameBTakesYellow", b2.frame == F(FRAME_B) && LinkedTo(FRAME_B, PAT_YELLOW) && LinkedTo(PAT_YELLOW, FRAME_B) && !h.carried, SaidNow() .. "; " .. DoorS(b2)); Next(); }
		if (S() && (M().workTold || Waited(200))) { Check("theNightsWorkTold", M().workTold && M().LinesHung(), SaidNow()); Next(); }
		// the staff passage's door: from the market a jib door, nothing to USE; from the passage it opens, and shuts
		if (S()) { posing = false; Pose(mo, 3180, -3184, 0); Next(); }
		UseNow(mo, 0); Pause(40);
		if (S()) { Check("nightDoorNotFromTheMarket", NightDoorGap() < 1, String.Format("gap %.0f; %s", NightDoorGap(), SaidNow())); Next(); }
		if (S()) { Pose(mo, 3262, -3184, 180); Next(); }
		UseNow(mo, 180); Pause(64);
		if (S()) { Check("nightDoorOpensFromThePassage", NightDoorGap() > 90, String.Format("gap %.0f", NightDoorGap())); Next(); }
		if (S() && Waited(160)) { Check("nightDoorShutsAgain", NightDoorGap() < 1, String.Format("gap %.0f", NightDoorGap())); Next(); }
		// ... and a door carried from the lobby through it
		if (S()) { Carry(b4); PoseS(mo, 1148, 200, 270); Next(); }
		WS(mo, 1148, 40); WM(mo, 3648, -2930); WM(mo, 3648, -3184); WM(mo, 3300, -3184); WM(mo, 3262, -3184);
		UseNow(mo, 180); Pause(64);
		WM(mo, 3100, -3184);
		if (S()) { Check("doorCarriedFromTheLobbyIntoTheMarket", Region(mo) == "market" && h.carried == b4, RW(mo)); Next(); }
		// the grille: a line that blocks, seen through
		if (S())
		{
			Line g = L(GRILLE);
			Check("grilleShut", g && (g.flags & Line.ML_BLOCKING) && !(TexMan.GetName(g.sidedef[0].GetTexture(Side.mid)) ~== "-"),
				g ? TexMan.GetName(g.sidedef[0].GetTexture(Side.mid)) : "no line");
			Done("map29Rules");
		}
	}

	// --- 4: pictures of the fourth version's ground (tools/smoke_MAP29_4.cfg: a shot at 70 n) -------------------------
	const SHOTS4 = 40;
	void Pictures4(Actor mo)
	{
		int n = (tic - 1) / 70;
		bool at = (tic - 1) % 70 == 0;
		if (tic == 1) { FindDoors(); mo.player.cheats |= CF_NOTARGET; }
		// (b: a point of the body, as seen)
		static const double X[] = {
			2288, 2288, 2300,                       // 0..2 the forecourt: the start, facing south; north; the porch's pier and board
			2560, 3216, 3346, 3648, 3340, 3180,     // 3..8 RED's pattern 201 in the hall; the grille from the hall; from below;
			                                        //   the staff passage from the lobby (its sign); its door from the passage; from the market
			3080, 2720, 2720, 2816, 2780, 2600,     // 9..14 PINK in the market; PINK's far side in X3 (b); X3 north to 110 (b); the chain
			                                        //   from X3 (b); X2 west to 204 (b); X2 east to 109 (b)
			2760, 2520, 2688, 2688,                 // 15..18 X1 west to its far side; X1 east to 108; the chain from X1 looking back;
			                                        //   the chain from X2 looking north (b)
			2250, 2250, 2250, 2380, 2380,           // 19..23 from the street: X2's way out; X3's way out; X1's hall; X2's close; X3's close
			2480, 2480, 2620,                       // 24..26 X2's way looking back to the street (b); X3's (b); the roof over X3's way
			1600, 1600, 1712, 1460, 1216, 1200,     // 27..32 the auditorium's back tier to the night room's passage; the passage;
			                                        //   the night room west (VIOLET's far side), east (the brass frame); frame b; close
			2200, 1100, 2900, 2300, 2300, 3648,     // 33..38 the street at X3's way, wide; the dock at night; the market from its west
			                                        //   gateway to frame c; the exchange's porch; the night room's old ground from the
			                                        //   street; the lobby to the staff passage
			2200 };                                 // 39 the street looking south past X2's and X3's ways
		static const double Y[] = {
			-120, -120, -2560,
			-2560, -2800, -2944, -2800, -3184, -3184,
			-3424, -1720, -1700, -1440, -880, -880,
			-128, -128, -200, -780,
			-976, -1616, -320, -976, -1616,
			-976, -1616, -1616,
			-3400, -3600, -3808, -3808, -3450, -3480,
			-1700, -576, -3300, -900, -200, -2700,
			-700 };
		static const double A[] = { 270, 90, 0, 180, 270, 180, 270, 180, 0, 0, 270, 90, 90, 180, 0, 180, 0, 270, 90, 0, 0, 0, 0, 0,
			180, 180, 180, 270, 270, 180, 0, 270, 235, 60, 0, 330, 300, 0, 270, 270 };
		static const double P[] = { 0, -4, -4, 0, 8, 0, 4, 0, 0, 0, 0, 0, 10, 0, 0, 0, 0, 0, -10, 0, -6, 0, 0, -30, 0, 0, 20, 0,
			0, 0, 0, 0, 6, 0, 0, 0, 0, 0, 6, 0 };
		static const int INB[] = { 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1,
			0, 0, 0, 1, 0, 0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0,
			0, 0, 0, 0, 0, 0, 0 };
		if (at && n < SHOTS4)
		{
			Vector2 q = INB[n] != 0 ? B(X[n], Y[n]) : (X[n], Y[n]);
			Pose(mo, q.x, q.y, A[n], P[n]);
			Info(String.Format("view %d at (%.0f, %.0f)%s facing %.0f", n + 1, X[n], Y[n], INB[n] != 0 ? " in the body" : "", A[n]));
		}
		if (n < SHOTS4) { mo.vel = (0, 0, 0); mo.pitch = P[n]; }
		if (tic == 70 * SHOTS4 + 2) Done("map29Pictures4");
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

	// =================================================================================================================
	// Stage 3 (2026-12-16): the roof stair, the turn's company's walk, the companies on the day's way
	// =================================================================================================================
	// real movement toward (x, y) for at most `limit` tics, where he ends not checked (a way that is meant to stop him)
	void TryTo(Actor mo, double x, double y, int limit) { if (S() && Go(mo, (x, y), limit)) Next(); }
	// a user cvar set by the cfg ("set m33part 2"), 1 when not set
	int UserPart(string name) { let cv = CVar.FindCVar(name); int k = cv ? cv.GetString().ToInt() : 1; return k < 1 ? 1 : k; }
	// the roof stair's foot and head (MAP01's x 1056 its middle; the squeeze at y 640..656, the head at 1120..1136)
	const STAIR_X = 1056;
	const ARCH_GATE_X = 2448;      // map_secondfix_v4.ARCH_GATE_X: the archway's gate, shut by day
	// the roofs' two and the yard's three of BACK (the turn's cause, near): when each was armed, and where he stood then
	Array<AjarAmbush> five;
	Array<int> fiveArmedAt;
	Array<double> fiveArmedY;
	Array<string> fiveArmedWhere;
	int outOnTheRoofAt;
	bool InRoofs(Vector2 p) { return p.x >= 2400 && p.x <= 3584 && p.y >= -1744 && p.y <= -1472; }
	bool InYard(Vector2 p) { return (p.x >= 2880 && p.x <= 4416 && p.y >= -1344 && p.y <= -192) || InArchway(p); }
	// the archway's alley behind its gate (map_secondfix.ARCH: x 2400..2848, y -1280..-1184; the gate at ARCH_GATE_X)
	bool InArchway(Vector2 p) { return p.x > ARCH_GATE_X && p.x <= 2880 && p.y >= -1280 && p.y <= -1184; }
	void KillIn(double x1, double y1, double x2, double y2)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2) a.DamageMobj(null, null, a.health + 1000, 'None', DMG_FORCED);
	}
	void FindFive()
	{
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
			if (a.args[0] == TURN && a.args[3] != 0 && (InRoofs(a.pos.xy) || InYard(a.pos.xy))) { five.Push(a); fiveArmedAt.Push(-1); fiveArmedY.Push(0); fiveArmedWhere.Push(""); }
	}
	void WatchFive(Actor mo)
	{
		if (!outOnTheRoofAt && Region(mo) == "roofs" && M().turnAt >= 0) outOnTheRoofAt = tic;
		for (int i = 0; i < five.Size(); i++)
			if (fiveArmedAt[i] < 0 && (!five[i] || five[i].armed))
			{
				fiveArmedAt[i] = tic;
				fiveArmedY[i] = mo.pos.y;
				fiveArmedWhere[i] = RW(mo);
				Info(String.Format("BACK's %s at (%.0f, %.0f) armed at test tic %d, he %s", five[i] ? five[i].args[1] .. "" : "?",
					five[i] ? five[i].pos.x : 0, five[i] ? five[i].pos.y : 0, tic, RW(mo)));
			}
	}
	// every roof ambusher armed only once he was out of the stair's head onto the roof (none saw him in the stair)
	bool RoofsArmedOnlyOnTheRoof()
	{
		int n = 0;
		for (int i = 0; i < five.Size(); i++)
		{
			if (!five[i] && fiveArmedAt[i] < 0) continue;
			if (five[i] && !InRoofs(five[i].pos.xy)) continue;
			if (fiveArmedAt[i] < 0 || !outOnTheRoofAt || fiveArmedAt[i] < outOnTheRoofAt) return false;
			n++;
		}
		return n == 2;
	}
	// the five, kept (m33part 2): none ever off the roofs and the yard
	Array<Actor> fiveCame;
	int fiveOut;
	string fiveOutWhere;

	// --- 33: the roof stair (stage 3, part 3b) by real movement and real USE --------------------------------------------
	// m33part 1: at night empty-handed up from the lobby to the roof and down again; a door in the hand refused at the
	// squeeze from the lobby and from the stair. Then the morning (script): the roofs' two and the yard's three wait on
	// the turn; up the stair to the roof (no roof ambusher armed before he is out of its head), over the kerb into the
	// light well (the secret), out by its gate (real USE) to the stair's foot, the yard (its three armed), the archway's
	// gate holds (no way onto the street), up the yard's stair to the roofs, the parapet holds, back down by the roof stair
	// into the lobby; a door refused at the squeeze both ways by day. AJARTEST map29RoofStair=1.
	// m33part 2: the five kept (AjarHandler.keepAmbushers): the morning, he on the roof and in the yard so that they come,
	// then on the street below the roof for 60 seconds: none of them leaves the roofs and the yard. AJARTEST map29Five=1.
	void Stair33(Actor mo)
	{
		let m = M();
		int part = UserPart("m33part");
		if (part == 2) { Five33(mo); return; }
		WatchFive(mo);
		if (S())
		{
			mo.bDontThrust = true;
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			FindFive();
			Check("fiveWaitOnTheTurn", five.Size() == 5, String.Format("%d", five.Size()));
			PoseS(mo, STAIR_X, 400, 90);
			Next();
		}
		// at night, empty hands: up and down
		WS(mo, STAIR_X, 620); WS(mo, STAIR_X, 700);
		if (S()) { Check("nightInTheRoofStair", Region(mo) == "roof stair" && mo.pos.z < 17, RW(mo)); Next(); }      // (on the landing or the first step)
		WS(mo, STAIR_X, 1100); WS(mo, STAIR_X, 1180);
		if (S()) { Check("nightUpOnTheRoof", Region(mo) == "roofs" && abs(mo.pos.z - 320) < 4, RW(mo)); Next(); }
		WS(mo, STAIR_X, 1100); WS(mo, STAIR_X, 700); WS(mo, STAIR_X, 560);
		if (S()) { Check("nightDownIntoTheLobby", Region(mo) == "lobby" && abs(mo.pos.z) < 1, RW(mo)); Next(); }
		RefusedBothWays(mo, "night");
		// the morning
		if (S()) { m.MorningNow(PlayerPawn(mo)); Next(); }
		if (S() && TurnAge() >= Map29.COMPANY + 10)
		{
			Check("dayFiveStillWait", WaitingIn(TURN, 2400, -1744, 3584, -1472, true) == 2 && WaitingIn(TURN, 2880, -1344, 4416, -192, true) == 3,
				String.Format("roofs %d, yard %d", WaitingIn(TURN, 2400, -1744, 3584, -1472, true), WaitingIn(TURN, 2880, -1344, 4416, -192, true)));
			PoseS(mo, STAIR_X, 400, 90);
			Next();
		}
		WS(mo, STAIR_X, 620); WS(mo, STAIR_X, 700); WS(mo, STAIR_X, 1100); WS(mo, STAIR_X, 1180);
		if (S()) { Check("dayUpOnTheRoof", Region(mo) == "roofs" && abs(mo.pos.z - 320) < 4, RW(mo)); Next(); }
		// over the kerb into the light well
		WM(mo, 3488, -1690);
		if (S() && Ahead(mo, 90, 24)) Next();
		if (S() && Waited(40))
		{
			Check("dayInTheLightWell", Region(mo) == "well" && abs(mo.pos.z) < 1, RW(mo));
			Check("dayLightWellSecretCounted", level.found_secrets == 1, Secrets());
			Check("roofAmbushersOnlyOnceOutOnTheRoof", RoofsArmedOnlyOnTheRoof(), String.Format("out at test tic %d", outOnTheRoofAt));
			Next();
		}
		WM(mo, 3472, -1500);
		UseNow(mo, 90);
		if (S() && Waited(40)) { Check("dayWellGateOpensFromInside", WellGate() >= 100, String.Format("gap %.0f", WellGate())); Next(); }
		WM(mo, 3472, -1400);
		if (S()) { Check("dayOutToTheStairsFoot", Region(mo) == "yard stair" && abs(mo.pos.z) < 1, RW(mo)); Next(); }
		WM(mo, 3456, -1380); WM(mo, 3456, -1290);
		if (S()) { Check("dayOutInTheYard", Region(mo) == "yard", RW(mo)); Next(); }
		WM(mo, 3200, -1232); WM(mo, 2900, -1232);
		TryTo(mo, 2380, -1232, 200);
		if (S()) { Check("dayArchwayHolds", mo.pos.x > ARCH_GATE_X + 8, RW(mo)); Next(); }
		// the yard's two within 640 of his way came; the third, (3900, -600), is 826 from it and still waits
		if (S()) { Check("dayYardsTwoByHisWayCame", WaitingIn(TURN, 2880, -1344, 4416, -192, true) == 1, String.Format("%d", WaitingIn(TURN, 2880, -1344, 4416, -192, true))); Next(); }
		WM(mo, 3000, -1290); WM(mo, 3456, -1290); WM(mo, 3456, -1408); WM(mo, 2848, -1408); WM(mo, 2848, -1540);
		if (S()) { Check("dayUpTheYardsStair", Region(mo) == "roofs" && abs(mo.pos.z - 320) < 4, RW(mo)); Next(); }
		WM(mo, 2600, -1560);
		TryTo(mo, 2360, -1560, 150);
		if (S()) { Check("dayParapetHolds", Region(mo) == "roofs" && mo.pos.x >= 2416, RW(mo)); Next(); }
		// the two cacodemons shot (by script): they float on the roofs in his way back; north of the lantern's lamp
		if (S()) { KillIn(2400, -1744, 3584, -1472); Next(); }
		WM(mo, 2950, -1660); WM(mo, 3240, -1660); WM(mo, 3552, -1710); WM(mo, 3552, -1770);
		WS(mo, STAIR_X, 700); WS(mo, STAIR_X, 560);
		if (S()) { Check("dayDownTheRoofStairIntoTheLobby", Region(mo) == "lobby" && abs(mo.pos.z) < 1, RW(mo)); Next(); }
		RefusedBothWays(mo, "day");
		if (S()) { Check("roofsTwoCame", WaitingIn(TURN, 2400, -1744, 3584, -1472, true) == 0, String.Format("%d", WaitingIn(TURN, 2400, -1744, 3584, -1472, true))); Done("map29RoofStair"); }
	}
	// a door in the hand (given by script) refused at the squeeze: from the lobby, and from the stair's landing
	void RefusedBothWays(Actor mo, string when)
	{
		if (S()) { Hold(true); PoseS(mo, STAIR_X, 560, 90); Next(); }
		if (S() && Ahead(mo, 90, 50)) { Check(when .. "SqueezeRefusesADoorFromTheLobby", Region(mo) == "lobby" && mo.pos.y < 640 + SDY, RW(mo)); Next(); }
		if (S()) { Hold(false); PoseS(mo, STAIR_X, 1180, 270); Next(); }
		WS(mo, STAIR_X, 1100);
		if (S()) { Hold(true); Next(); }
		WS(mo, STAIR_X, 720);
		if (S() && Ahead(mo, 270, 50)) { Check(when .. "SqueezeRefusesADoorFromTheStair", Region(mo) == "roof stair" && mo.pos.y > 656 + SDY, RW(mo)); Hold(false); Next(); }
	}
	void Five33(Actor mo)
	{
		let m = M();
		for (int i = 0; i < fiveCame.Size(); i++)
		{
			let a = fiveCame[i];
			if (a && a.health > 0 && !InRoofs(a.pos.xy) && !InYard(a.pos.xy) && !(a.pos.x > 2400 && a.pos.y > -1744 && a.pos.y < -1344))
			{
				if (!fiveOut) fiveOutWhere = String.Format("%s at (%.0f, %.0f, %.0f) at test tic %d", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, tic);
				fiveOut++;
			}
		}
		if (S()) { mo.bDontThrust = true; h.keepAmbushers = true; m.MorningNow(PlayerPawn(mo)); Next(); }
		if (S() && TurnAge() >= Map29.COMPANY + 10) { Pose(mo, 3100, -1600, 180); Next(); }
		if (S() && Waited(70)) { Pose(mo, 3456, -800, 90); Next(); }
		if (S() && Waited(70))
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.pos.y < Map29.NOW_Y && (InRoofs(a.pos.xy) || InYard(a.pos.xy))) fiveCame.Push(a);
			Check("theFiveCame", fiveCame.Size() == 5, String.Format("%d", fiveCame.Size()));
			Pose(mo, 2300, -1500, 0);
			Next();
		}
		if (S() && Waited(35 * 60))
		{
			int alive = 0;
			for (int i = 0; i < fiveCame.Size(); i++) if (fiveCame[i] && fiveCame[i].health > 0) alive++;
			Check("theFiveStayOffTheStreet", fiveOut == 0, fiveOut ? fiveOutWhere : String.Format("%d alive", alive));
			Done("map29Five");
		}
	}

	// --- 34: pictures of the roof stair (tools/smoke_MAP29_34.cfg: one every 40 tics, each posed 35 before) ------------
	// 1 the lobby's north wall from its middle (the plate, the squeeze, the shortened rack); 2 the same from the vault's
	// door; 3 the plate close; 4 the stair from its foot; 5 half way up; 6 its head from the roof; 7 the light well as
	// one comes out of the head; 8 the rack close; the morning by script at 322: 9 the head from the roof by day; 10 the
	// light well on coming out by day; 11 the lobby by day.
	void Pictures34(Actor mo)
	{
		let m = M();
		int t = tic - 80;            // (80 tics later: the hints of the level's start are gone)
		if (t == 1) { mo.bDontThrust = true; mo.player.cheats |= CF_NOTARGET; }
		if (t == 5) PoseS(mo, 1152, 320, 90, 0);
		if (t == 45) PoseS(mo, 1270, 330, 128, 0);
		if (t == 85) PoseS(mo, 1150, 500, 90, -6);
		if (t == 125) PoseS(mo, STAIR_X, 600, 90, -12);
		if (t == 165) PoseS(mo, STAIR_X, 820, 90, -10);
		if (t == 205) Pose(mo, 3440, -1650, 320, 4);
		if (t == 245) Pose(mo, 3552, -1752, 90, 4);
		if (t == 285) PoseS(mo, 1100, 520, 60, 4);
		if (t == 322) m.MorningNow(PlayerPawn(mo));
		if (t == 325) Pose(mo, 3440, -1650, 320, 4);
		if (t == 365) Pose(mo, 3552, -1752, 90, 4);
		if (t == 405) PoseS(mo, 1152, 320, 90, 0);
		if (t == 450) Done("map29Pictures34");
		mo.vel = (0, 0, 0);
	}

	// --- 35: the turn's company walks to him (stage 3, part 2) --------------------------------------------------------
	// m35part 1..3: he stands 300 inside the market's north gateway (god, a target), the morning by script after 10 ×
	// (part - 1) tics more of the night (so that Doom's random numbers fall otherwise each run). For each wave (by the
	// tic its monster came NOW: the first, the second from 18 seconds on, the third from 43) the tic its first reaches
	// the Palace's line (y -3200) and the market; WALK_SECONDS after the turn nobody of the company left at the gate (north
	// of the forecourt's south edge, THEN) nor standing still on the street (moved less than 16 in the last 5 seconds
	// and not in sight of him). AJARTEST map29Walk=1. m35part 4: he on the forecourt before the gate: the first wave
	// fights him there (none given a walk while he is in sight; every one out THEN within 800 of him at 25 seconds). m35part 5: he in
	// NOW's square: the first wave fights him there (none THEN at 25 seconds). AJARTEST map29WalkGate=1, map29WalkNow=1.
	const WALK_SECONDS = 150;              // (the third wave comes 43 s after the turn: about 100 s for its walk)
	const MARKET_SPOT_X = 2708;
	const MARKET_SPOT_Y = -3296;
	int wavePalace[3], waveMarket[3];
	Array<double> walkX, walkY;
	Array<int> lastMoved;
	int WaveOf(int i) { int t = M().doorCompanyAt[i] - M().turnAt; return t < Map29.COMPANY + 35 * 15 ? 0 : t < Map29.COMPANY + 35 * 40 ? 1 : 2; }
	void WatchWalk()
	{
		let m = M();
		for (int i = 0; i < m.doorCompany.Size(); i++)
		{
			let a = m.doorCompany[i];
			if (walkX.Size() <= i) { walkX.Push(0); walkY.Push(0); lastMoved.Push(tic); }
			if (!a || a.health <= 0) continue;
			if ((a.pos.xy - (walkX[i], walkY[i])).Length() >= 16) { walkX[i] = a.pos.x; walkY[i] = a.pos.y; lastMoved[i] = tic; }
			int w = WaveOf(i);
			if (a.pos.y > Map29.NOW_Y) continue;
			if (wavePalace[w] < 0 && a.pos.y <= -3200) wavePalace[w] = TurnAge();
			if (waveMarket[w] < 0 && Region(a) == "market") waveMarket[w] = TurnAge();
		}
	}
	void Walk35(Actor mo)
	{
		let m = M();
		int part = UserPart("m35part");
		if (part >= 4) { Meet35(mo, part); return; }
		if (S())
		{
			mo.bDontThrust = true;
			h.keepAmbushers = true;
			for (int w = 0; w < 3; w++) { wavePalace[w] = -1; waveMarket[w] = -1; }
			Pose(mo, MARKET_SPOT_X, MARKET_SPOT_Y, 180);
			Next();
		}
		if (S() && Waited(10 * (part - 1) + 1)) { m.MorningNow(PlayerPawn(mo)); Pose(mo, MARKET_SPOT_X, MARKET_SPOT_Y, 180); Next(); }
		if (m.turnAt >= 0) { mo.vel.xy = (0, 0); WatchWalk(); }
		if (S() && TurnAge() >= 35 * WALK_SECONDS)
		{
			int gate = 0, still = 0, walked = 0, fought = 0, alive = 0;
			string stuck = "";
			for (int i = 0; i < m.doorCompany.Size(); i++)
			{
				let a = m.doorCompany[i];
				if (!a || a.health <= 0) continue;
				alive++;
				if (a.pos.y > Map29.NOW_Y) continue;
				if (a.pos.y > -256) gate++;
				if (tic - lastMoved[i] > 35 * 5 && !a.CheckSight(mo) && Region(a) != "market")
				{
					still++;
					stuck.AppendFormat(" %s at (%.0f, %.0f)", a.GetClassName(), a.pos.x, a.pos.y);
				}
			}
			for (int i = 0; i < m.walkOf.Size(); i++) if (m.walkOf[i] != 0) walked++;
			Info(String.Format("run %d: %d came, %d alive at the end; waves (seconds after the turn) at the Palace %.1f %.1f %.1f, in the market %.1f %.1f %.1f",
				part, m.doorCompany.Size(), alive, wavePalace[0] / 35.0, wavePalace[1] / 35.0, wavePalace[2] / 35.0, waveMarket[0] / 35.0, waveMarket[1] / 35.0, waveMarket[2] / 35.0));
			Check("theCompanyCame", m.doorCompany.Size() == (G_SkillPropertyInt(SKILLP_ACSReturn) == 2 ? 19 : m.doorCompany.Size()), String.Format("%d", m.doorCompany.Size()));     // (19 on Resident, skill3)
			Check("eachWaveAtThePalace", wavePalace[0] >= 0 && wavePalace[1] >= 0 && wavePalace[2] >= 0, String.Format("%d %d %d", wavePalace[0], wavePalace[1], wavePalace[2]));
			Check("eachWaveInTheMarket", waveMarket[0] >= 0 && waveMarket[1] >= 0 && waveMarket[2] >= 0, String.Format("%d %d %d", waveMarket[0], waveMarket[1], waveMarket[2]));
			Check("nobodyLeftAtTheGate", gate == 0, String.Format("%d", gate));
			Check("nobodyStuckOnTheStreet", still == 0, String.Format("%d:%s", still, stuck));
			Done("map29Walk");
		}
	}
	void Meet35(Actor mo, int part)
	{
		let m = M();
		if (S())
		{
			mo.bDontThrust = true;
			h.keepAmbushers = true;
			m.MorningNow(PlayerPawn(mo));
			if (part == 4) Pose(mo, 2288, -40, 90); else Pose(mo, 2240, 8600, 270);
			Next();
		}
		mo.vel.xy = (0, 0);
		if (S() && TurnAge() >= 35 * 25)
		{
			int n = 0, near = 0, then = 0, walks = 0;
			for (int i = 0; i < m.doorCompany.Size(); i++)
			{
				let a = m.doorCompany[i];
				if (m.walkOf[i] > 0) walks++;
				if (!a || a.health <= 0 || WaveOf(i) != 0) continue;
				n++;
				if (a.Distance2D(mo) < 800) near++;
				if (a.pos.y < Map29.NOW_Y) then++;
			}
			Info(String.Format("part %d: the first wave %d alive, %d within 800 of him, %d THEN; walks given %d", part, n, near, then, walks));
			if (part == 4) { Check("gateFirstWaveFightsHimThere", then > 0 && near == then && walks == 0, String.Format("%d of %d THEN near (%d alive), %d walks", near, then, n, walks)); Done("map29WalkGate"); }      // (one still NOW is on its way out)
			else { Check("nowFirstWaveFightsHimThere", n > 0 && then == 0 && walks == 0, String.Format("%d of %d THEN, %d walks", then, n, walks)); Done("map29WalkNow"); }
		}
	}

	// --- 36: pictures of the company on the High Street (tools/smoke_MAP29_36.cfg; the morning by script at once). He
	// stands where mode 35 has him, 300 inside the market's north gateway, unseen, and the pictures are taken from a
	// camera (Map29Camera, his view moved to it) at a man's eye on the street: 1 the forecourt's east end looking north
	// through the fallen gate (the first wave out of the square, 15 s after the turn); 2 the east pavement at y -900
	// looking north (it coming down, 30 s); 3 the same at -1700 (40 s); 4 the west pavement at -2600 looking north (the
	// first at the Palace's line, the second wave behind, 56 s); 5 the market's north gateway looking west at the
	// street from inside it (the first coming in, 62 s); 6 the east pavement at -900 looking north (the second wave, 66 s); 7 the
	// forecourt looking north (the third wave out of the square, 70 s). AJARTEST map29Pictures36=1.
	Map29Camera view36;
	void Cam36(double x, double y, double ang, double pitch = 0)
	{
		if (!view36) view36 = Map29Camera(Actor.Spawn("Map29Camera", (x, y, 0)));
		view36.SetOrigin((x, y, view36.GetZAt(x, y, flags: GZF_ABSOLUTEPOS) + 41), false);
		view36.angle = ang;
		view36.pitch = pitch;
		players[consoleplayer].camera = view36;
	}
	void Pictures36(Actor mo)
	{
		let m = M();
		if (tic == 1) { mo.bDontThrust = true; h.keepAmbushers = true; m.MorningNow(PlayerPawn(mo)); Pose(mo, MARKET_SPOT_X, MARKET_SPOT_Y, 180); }
		int t = TurnAge();
		if (t == 35 * 15 - 20) Cam36(2380, -150, 100, -4);
		if (t == 35 * 30 - 20) Cam36(2380, -900, 95, 0);
		if (t == 35 * 40 - 20) Cam36(2380, -1700, 93, 0);
		if (t == 35 * 56 - 20) Cam36(2070, -2600, 80, 0);
		if (t == 35 * 62 - 20) Cam36(2480, -3296, 175, 0);
		if (t == 35 * 66 - 20) Cam36(2380, -900, 95, 0);
		if (t == 35 * 70 - 20) Cam36(2380, -150, 100, -4);
		if (t == 35 * 72) { players[consoleplayer].camera = mo; Done("map29Pictures36"); }
		mo.vel = (0, 0, 0);
		if (t > 0 && t % 70 == 0) Info(String.Format("at %d s: %s", t / 35, CompanyWhere()));
	}
	string CompanyWhere()
	{
		let m = M();
		string s = "";
		for (int i = 0; i < m.doorCompany.Size(); i++)
		{
			let a = m.doorCompany[i];
			if (a && a.health > 0 && a.pos.y < Map29.NOW_Y) s.AppendFormat(" %s(%.0f,%.0f)", a.GetClassName(), a.pos.x, a.pos.y);
		}
		return s;
	}

	// --- the companies on the day's way (stage 3, part 3; mode 6): each monster as it comes, its ambusher's cause and
	// place, where it and he are; VIOLET's clear of RED's stub (96) and of the way to it from the service stair's head (its
	// width and his); nobody of any company in the staff passage, the night room, its passage or the back rooms
	const STUB_X = 0;              // RED's pattern 201's mouth in the hall's west wall (MAP01's x 0, y 288..352)
	const HEAD_X = 720;            // the service stair's head in the hall's south wall (MAP01's (720, -8))
	int cameN, cameBad, cameBack;
	string cameBadWhat, cameBackWhat;
	Array<int> cameKey, cameCount, cameFirst;      // cause * 100 + place: how many came, the first's tic
	// mode 35: who of the company dies on its way, and by whom
	override void WorldThingDied(WorldEvent e)
	{
		if (CVar.GetCVar("ajar_autotest").GetInt() != 35 || !e.Thing || !M() || M().turnAt < 0) return;
		let a = e.Thing;
		if (M().doorCompany.Find(a) == M().doorCompany.Size()) return;
		Info(String.Format("died %.1f s after the turn: %s at (%.0f, %.0f), by %s", (level.maptime - M().turnAt) / 35.0, a.GetClassName(), a.pos.x, a.pos.y,
			e.Inflictor ? String.Format("%s", e.Inflictor.GetClassName()) : "nothing"));
	}
	Array<Actor> cameGone;          // (each taken away the next tic, once listed: a scripted walk cannot pass a fight)
	bool ambListed;
	Array<double> ambX, ambY;
	Array<int> ambCause, ambPlace;
	void ListAmbushers()
	{
		let ai = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush b;
		while (b = AjarAmbush(ai.Next())) { ambX.Push(b.pos.x); ambY.Push(b.pos.y); ambCause.Push(b.args[0]); ambPlace.Push(b.args[4]); }
		ambListed = true;
	}
	override void WorldThingSpawned(WorldEvent e)
	{
		if (AllDead50() && tic > 0 && e.Thing && e.Thing.bIsMonster) came50++;
		if (!Testing() || CVar.GetCVar("ajar_autotest").GetInt() != 6) return;
		let a = e.Thing;
		if (!a || !a.bIsMonster) return;
		// its ambusher (gone by now: it spawns its monster on its spot and goes) by the spot, from the list taken at the start
		if (!ambListed) return;
		int cause = 0, place = 0;
		for (int i = 0; i < ambX.Size(); i++) if ((a.pos.xy - (ambX[i], ambY[i])).Length() < 2) { cause = ambCause[i]; place = ambPlace[i]; }
		if (!cause)                         // (one moved since the start: the ambusher still stands while its monster spawns)
		{
			let ai = ThinkerIterator.Create("AjarAmbush");
			AjarAmbush b;
			while (b = AjarAmbush(ai.Next())) if ((a.pos.xy - b.pos.xy).Length() < 2) { cause = b.args[0]; place = b.args[4]; }
		}
		let mo = players[consoleplayer].mo;
		cameN++;
		cameGone.Push(a);
		int key = cause * 100 + place;
		int k = cameKey.Find(key);
		if (k < cameKey.Size()) cameCount[k]++;
		else
		{
			cameKey.Push(key);
			cameCount.Push(1);
			cameFirst.Push(level.maptime);
			Info(String.Format("company cause %d place %d: the first, %s, came at (%.0f, %.0f) at t=%d, he %s", cause, place, a.GetClassName(), a.pos.x, a.pos.y, level.maptime, mo ? RW(mo) : "?"));
		}
		Vector2 p = a.pos.xy - (SDX, SDY);
		if (cause == VIOLET_CAUSE)
		{
			double ds = SegDist(p, (STUB_X, 288), (STUB_X, 352)), dl = SegDist(p, (HEAD_X, -8), (STUB_X + 8, 320));
			if (ds < 96 || dl < a.radius + 16)
			{
				cameBad++;
				cameBadWhat.AppendFormat(" %s at (%.0f, %.0f) MAP01's: %.0f from the stub, %.0f from the way", a.GetClassName(), p.x, p.y, ds, dl);
			}
		}
		Vector2 q = a.pos.xy;
		bool back = (q.x >= 3220 && q.x <= 3696 && q.y >= -3232 && q.y <= -2880)        // the staff passage
			|| (q.x >= 1424 && q.x <= 1744 && q.y >= -3936 && q.y <= -3680)            // the night room
			|| (q.x >= 1536 && q.x <= 1632 && q.y >= -3680 && q.y <= -3568)            // its passage
			|| (q.x >= 2480 && q.x <= 2800 && q.y >= -368 && q.y <= 0)                 // X1 and the chain's last piece
			|| InBody(q);                                                              // X2, X3 and their ways
		if (back) { cameBack++; cameBackWhat.AppendFormat(" %s at (%.0f, %.0f)", a.GetClassName(), q.x, q.y); }
	}
	static double SegDist(Vector2 p, Vector2 a, Vector2 b)
	{
		Vector2 d = b - a;
		double t = clamp(((p - a) dot d) / (d dot d), 0, 1);
		return (p - a - d * t).Length();
	}
	void CompaniesOnTheDaysWay()
	{
		if (!Companies6()) return;
		string s = "";
		for (int k = 0; k < cameKey.Size(); k++) s.AppendFormat(" cause %d place %d: %d (first at t=%d);", cameKey[k] / 100, cameKey[k] % 100, cameCount[k], cameFirst[k]);
		Info("the companies that came on the day's way:" .. s);
		Check("violetsCompanyClearOfRedsWay", cameBad == 0, String.Format("%d:%s", cameBad, cameBadWhat));
		Check("noCompanyInThePassagesNightRoomOrBackRooms", cameBack == 0, String.Format("%d:%s", cameBack, cameBackWhat));
		Check("theCompaniesCame", cameN > 0, String.Format("%d monsters", cameN));
	}

	// --- 37: the four secrets, each reached by script at each hour it can be had (stage 3, part 4) --------------------
	// m37part 1, at night: BLANK IV hung in the site frame (by script, as mode 25), through its Stray door (real
	// movement) to the place drawn, its secret; BLANK V after it, through to the other place, its secret (the call office
	// and the cold store, in either order); the light well by the roof stair (real movement over the kerb); NOW's kiosk
	// not at night (door 4's doorway shut: a walk at it stays THEN). Three of four. m37part 2, by day (the morning by
	// script): the same, and NOW's kiosk through door 4 after the turn: four of four. AJARTEST map29SecretsNight=1,
	// map29SecretsDay=1.
	AjarDoor b5;
	void Secrets37(Actor mo)
	{
		let m = M();
		bool day = UserPart("m37part") == 2;
		if (S())
		{
			mo.bDontThrust = true;
			mo.player.cheats |= CF_NOTARGET;
			FindDoors();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == AjarBlank.BLANK5) b5 = d;
			Check(day ? "dayNoneFoundYet" : "nightNoneFoundYet", level.total_secrets == 4 && level.found_secrets == 0 && b4 && b5, Secrets());
			if (day) m.MorningNow(PlayerPawn(mo));
			Next();
		}
		string when = day ? "day" : "night";
		// the site: BLANK IV, then BLANK V, each through its Stray door at once
		StrayThrough(mo, when, b4, 1);
		Pause(200);                         // (BLANK IV's Stray door open 175 tics: the frame free again after it)
		StrayThrough(mo, when, b5, 2);
		// the light well, by the roof stair from the lobby
		if (S()) { PoseS(mo, STAIR_X, 560, 90); Next(); }
		WS(mo, STAIR_X, 700); WS(mo, STAIR_X, 1100); WS(mo, STAIR_X, 1180); WM(mo, 3488, -1690);
		if (S() && Ahead(mo, 90, 24)) Next();
		if (S() && Waited(40)) { Check(when .. "LightWellSecret", Region(mo) == "well" && level.found_secrets == 3, RW(mo) .. "; " .. Secrets()); Next(); }
		// NOW's kiosk: through door 4 by day; at night the doorway is shut
		if (S()) { Pose(mo, 2240, 600, 90); Next(); }
		if (S() && Ahead(mo, 90, 70))
		{
			if (!day) { Check("nightNoKioskDoor4Shut", Region(mo) == "square" && level.found_secrets == 3, RW(mo) .. "; " .. Secrets()); Done("map29SecretsNight"); }
			else { Check("dayThroughDoor4", Region(mo) == "now", RW(mo)); Next(); }
		}
		WM(mo, 1900, 8420); WM(mo, 1760, 8300); WM(mo, 1760, 8200);
		if (S()) { Check("dayKioskSecret", InKiosk(mo.pos.xy) && level.found_secrets == 4, RW(mo) .. "; " .. Secrets()); Done("map29SecretsDay"); }
	}
	// a blank hung in the site frame by script, he 40 before it, and through its Stray door at once: a secret more
	void StrayThrough(Actor mo, string when, AjarDoor d, int found)
	{
		if (S()) { Carry(d); Pose(mo, 1936, -2048, 180); h.UseFrame(F(SITE_FRAME), mo); Next(); }      // (as map29towntest's HangAtSite)
		if (S() && Ahead(mo, 180, 30))
		{
			string where = Region(mo) == "call office" ? "CallOffice" : (mo.pos.x >= 2976 && mo.pos.x <= 3200 && mo.pos.y >= -3728 && mo.pos.y <= -3600) ? "ColdStore" : "Nowhere";
			Check(String.Format("%sBlank%dThroughTo%s", when, found == 1 ? 4 : 5, where), where != "Nowhere" && level.found_secrets == found, RW(mo) .. "; " .. Secrets());
			Next();
		}
	}
}
