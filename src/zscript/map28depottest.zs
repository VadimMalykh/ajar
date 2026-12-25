// MAP28's checks for stage 3, the depot (tools/map_return_depot.py; map28depot.zs; night.zs the clock, the lines and
// the stand; PLAN.md, "MAP28, stage 3: the depot, as built"). MAP=MAP28 MODE=n tools/smoke.sh, n 9..14 (map28test.zs
// has 3..6, stage 2's 7 and 8). 9 and 10 start with the clocked door taken from the machine (141, the 15th) by script
// and the player put on the low road THEN, as if he had come down it with the door.
//   9  part 3 walked with USE: off the drop with the door, the winder twice, the door into 125, through, down NOW, the
//      ruin, the lodger, into 106, through, down in 126; the leaf store (2026-12-10): PINK taken, swapped into 126 for
//      the clocked door, through PINK into the store, the chain, out under the shutter, the clocked door back into 126
//      for PINK, PINK into J, YELLOW taken (the second company comes NOW), swapped into 126, through YELLOW into the yard,
//      the door left on the stand, the wicket, the lane; then the last part, "The last bus" by the clock (third
//      version, 2026-12-10, line 2 to the theatre: tools/map_return_square.py, tools/map_return_theatre.py; the model
//      tools/puzzle28.py LastPart): the lane fenced at both ends, the bus across its south side, the five blinds that
//      never run refuse with their words, doors 5 (LINE 5) and 2 (LINE 2) shut at 23.45 and saying when they run, the
//      stop's clock says where it is set from, the brass door locked from the square; the way (L1, 18 moves): through
//      VIOLET into the night room, the brass door locked from the stair too, the winder once (4.00), out through
//      VIOLET's far side, VIOLET taken (fight 2, the square, counted), through line 5 to the station, VIOLET hung in
//      frame 131, through it into the night room, the winder twice (4.30, 6.00), out through GREEN's far side into the
//      property store, GREEN taken (fight 1, the theatre), the store's bolt drawn, through the foyer and LINE 2 back to
//      door 2, line 5 to the station, the swap at frame 131 (fight 3, the station), through GREEN into the line office
//      with VIOLET, VIOLET into the brass frame, out (levelExited). Under the autotest every ambusher is destroyed as it
//      comes (ajar.zs AmbushTick): the fights are counted, not fought.
//   13 the square as MAP22's THEN (task square-28): the sky at 512, the bus a block; a monster (TryMove) and a
//      fireball at each of the eight doors, through where the blind is up, held where it is down; a fireball over the
//      roof, one into the body's side; he walks through doors 4, 5 and 2 with their blinds up (Square13, at the end)
//   10 the edges: the drop, the squeezes, the halt's lines by the clock, the shelter a secret, the stop switch, the
//      shop's locked doors, nothing in the shop takes a door but F; the leaf store's (StoreEdges): the shutter refuses
//      from the shop with its words, PINK in 126 opens the store, YELLOW not taken with the clocked door in hand, J
//      refuses the clocked door and YELLOW, the chain once, the shutter stays up, PINK in J opens onto the store, the
//      second company once at YELLOW's first taking and through the leaf, the wicket held while it lives; the FITTERS
//      bay takes the clocked door and refuses YELLOW and PINK; YELLOW in 106 NOW, PINK in 106 NOW (the pocket); the gate's lever,
//      the stand, the yard shut but for the wicket, the wicket held while anything lives in the shop or the yard THEN;
//      then the last part's edges: lines 5 and 2 hold at 23.45, GREEN's far side at 23.45 into the store, GREEN taken
//      there (fight 1), the store's door bolted from the foyer (posed by script), opened from inside for good, LINE 2 from
//      the theatre a dead end behind door 2's shut blind, GREEN hung back gives the way back to the office, the winder
//      to 4.30, a monster kept by door 4's blind from both sides, VIOLET's far side refuses at 4.30 with the hour, door
//      4 neither passed nor taken from the bus at 4.30 (posed by script), round by 6.00, 22.30, 23.10, 23.30, the far
//      side lets him through at 23.30 and 4.00, VIOLET taken (fight 2), tried at every blind and door 2, nothing at the
//      station takes it but frame 131 in the half hour, taken out of it (fight 3), hung again, through it, 4.30, 6.00,
//      GREEN again, LINE 2 at 6.00, every blind and the station with GREEN, GREEN hung in the brass frame (it takes any
//      door since 2026-12-10) and no way out, taken down again, VIOLET's far side to the station, the swap at frame 131, each fight once, through GREEN, VIOLET into the brass frame, out
//   11 views (tools/smoke_MAP28_11.cfg shoots at 70 n)
//   12 the last part's views (tools/smoke_MAP28_12.cfg): the square, the shelter, the stair, the line office, the night
//      room, doors 2, 4 and 5 at every hour of the clock, the station and its frame 131, the theatre and the property
//      store, the three fights' companies stood up (dormant); MAP22 MODE 12 (map22.zs Views28) the same places in MAP22
//   14 the door left for the morning (2026-12-20, map28depot.zs LeftForMorning): the line once, the first time he is in
//      the lane with the clocked door on the yard's stand; not with the stand empty, nor when leaned or taken back
// MAP28 MODE 3 (map28test.zs, the whole level) hands its walk on to MODE 9's at the low road's lower stretch: `whole`
// (or MODE 54, the fought walk: whole.ft, map28test.zs Map28Fought) is then set, the door is the one he carried down the low road (nothing is given by script), the checks are counted in
// Map28Test, and at the lane three more: the clocked door on the stand, his hands empty, the bridge down at both times.
// NOW's coordinates; THEN y + 4096 (part 3 as moved 1024 north on 2026-12-09: tools/map_return_depot.py DY). The low
// road's upper stretch x 1152..1440, y 3472..3568 (floor -128; its north leg x 1056..1152 from y 2448); the back lane x
// 1440..2240, y 3232..3616 (floor -224); the halt's lines in its east wall: LINE 4 y 3248..3312, FITTERS (125 / 105) y
// 3344..3408, the winder y 3440..3472, the switch y 3472..3504, LINE N4 y 3536..3600; the shop x 1600..2176, y
// 2880..3216, F (126 / 106) in its south wall x 1856..1920, its door x 1856..1952 at y 3216..3232; the stop x 2560..2880,
// y 3264..3520; the shelter x 2560..2816, y 2912..3136; the yard x 1664..2688, y 2272..2720 (THEN), YELLOW's far side x
// 2144..2208 at y 2272, the stand's rail x 2376..2488 at y 2720, the gate x 2304..2432, its lever x 2432..2496, the
// wicket x 2608..2672, its guard at y 2240; the last part (MAP22's coordinates + (2176, 1728)): the lane x 1536..2816,
// y 1920..2176 (fenced at both ends); the bus x 1776..2576, y 1728..1872 (its south face y 1728, north face 1872; door
// n's middle x 1856 + 128 (n - 1) for n 1..6, door 7 x 2368 and 8 x 1984 on the north face; behind doors 4 and 5 a lip
// y 1728..1732, the blind 1732..1740, then frame 127 / doorway 49), its strips y 1680..1728 and 1872..1920, the pockets
// past its ends x 1536..1776 and 2576..2816 (y 1680..1920); the square x 1664..2400, y 1088..1680; the shelter x
// 2400..2688, y 1520..1680, the brass door x 2464..2528 at y 1512..1520, the stop's clock over x 2544..2608; the stair
// x 2464..2528, y 1488..1512 (a foot at 0, steps 21 and 42), the landing x 2464..2624, y 1424..1488, the hall to the
// office x 2528..2704, y 1440..1504 (floor 64); the line office x 2704..2992, y 1440..1600 (the winder x 2800..2832 at y
// 1600, the board x 2800..2928 at y 1436, GREEN's far side 223 at x 2992, y 1488..1552); the night room x 2480..2800, y
// 1168..1424 (floor 64), VIOLET's far side (225) in its west wall and the brass frame in its east wall (frame 128), both
// y 1264..1328; the station: MAP05's (x, y) at (5376 + x, 1728 + y), its mouth x 5728..5792 at y 1728, frame 131 x
// 5600..5664 at y 1728 (out south); the theatre: MAP03's (x, y) at (4224 + x, 832 + y), LINE 2's mouth x 3968..4032 at y
// 1856, the property store x 4128..4576, y 2528..2912, its door x 4304..4400 at y 2512..2528, frame 132 with GREEN x
// 4320..4384 at y 2912.

class Map28DepotTest : EventHandler
{
	const T = 4096;
	const BL = -224;
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const STEP_LIMIT = 800;            // (the yard's thirteen runs take 676)
	const LINE4 = 3248;
	const FITTERS = 3344;
	const LINEN4 = 3536;
	int tic, cur, tt;
	int checks, fails;
	bool finished, exiting;
	int heldAtTheEnd;                  // (MODE 54) tics at the brass frame's mouth with the way out still held
	AjarHandler h;
	AjarThenHandler th;
	AjarStillness still;
	AjarNight nh;
	Map28Depot md;
	AjarDoor clocked, shadow, yellow, violet;
	Vector2 exitTo;                    // where the walk goes once it is done (the way out: the brass frame's mouth)
	int blindsSaid, blindsTried;
	NightStand stand;
	NightClock clock;
	Actor lodger, imp;
	int viewN, secrets0, winds0;
	Map28Test whole;                   // MAP28 MODE 3: the whole level's walk, handed on to Walk at the low road (see above)

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (whole != null || k >= 9 && k <= 14) && level.mapname ~== "MAP28"; }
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
		if (whole) { whole.Check(what, ok, info); return; }
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done() { if (whole) whole.Done(); else if (!finished) Console.Printf("AJARTEST returnDone=1 checks=%d failed=%d", checks, fails); finished = true; }

	// --- the place ---------------------------------------------------------------------------------------------------
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return t == AjarThen.T_SIDE ? "SIDE" : AjarMapCount.Name(t); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	int Dest(int id) { Line l = L(id); return l && l.getPortalDestination() ? l.getPortalDestination().GetID(0) : 0; }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) angle %.0f %s", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.angle, TN(TimeOf(a))) : "gone"; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	double CeilAt(Vector2 p) { return level.PointInSector(p).ceilingplane.ZatPoint(p); }
	string Carried() { return h.carried ? h.carried.Label() : "nothing"; }
	bool Said(string s) { return h.said.IndexOf(s) >= 0; }
	bool InBox(Actor a, double x1, double y1, double x2, double y2) { return a && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2; }
	string Doors()
	{
		return String.Format("clocked in %d, yellow in %d, on the stand %s; 125->%d 105->%d 106->%d 126->%d; carried %s; said: %s",
			clocked.frame ? clocked.frame.args[0] : 0, yellow.frame ? yellow.frame.args[0] : 0, stand.door ? stand.door.Label() : "nothing",
			Dest(125), Dest(105), Dest(106), Dest(126), Carried(), h.said);
	}
	// a line's shutter (its sector 8 deep behind the mouth, x 2248..2256), at time dy: its head over the back lane's floor
	double Shutter(double y, double dy) { return CeilAt((2252, y + 32 + dy)) - BL; }
	bool Up(double y, double dy) { return Shutter(y, dy) >= 90; }
	bool Down(double y, double dy) { return Shutter(y, dy) <= 2; }
	string Lines()
	{
		return String.Format("the clock %s%s (NOW %s); THEN LINE 4 %.0f FITTERS %.0f LINE N4 %.0f; NOW LINE 4 %.0f FITTERS %.0f LINE N4 %.0f",
			AjarNight.HM(clock.minute), clock.going ? "" : " stopped", AjarNight.HM(nh.HourNow(clock)), Shutter(LINE4, T), Shutter(FITTERS, T), Shutter(LINEN4, T),
			Shutter(LINE4, 0), Shutter(FITTERS, 0), Shutter(LINEN4, 0));
	}
	// (the leaf store, 2026-12-10: its time `tm`, not `t`: ZScript's names have no case, and `t` hid the shift T, so
	// that THEN's box was NOW's shifted by 1 and nothing THEN was ever counted)
	int AliveIn(int tm, double x1, double y1, double x2, double y2)
	{
		int n = 0;
		double dy = tm == AjarThen.T_THEN ? T : 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == tm && InBox(a, x1, y1 + dy, x2, y2 + dy)) n++;
		return n;
	}

	// --- the player's controls (as map28test.zs) ------------------------------------------------------------------
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		if (whole && whole.ft) whole.ft.Posed(mo);
		Keys();
	}
	int fwd;
	void Keys(int f = 0) { fwd = f; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !fwd) return;
		pp.player.cmd.forwardmove = fwd;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void HangIn(Actor mo, AjarDoor d, int frame)
	{
		AjarDoor was = h.carried;
		if (was != d) { d.carried = true; d.Hide(); }
		h.carried = d;
		h.UseFrame(F(frame), mo);
		if (was != d && was && h.carried != was) h.carried = was;
	}
	AjarDoor TakeDown(Actor mo, int frame)
	{
		h.carried = null;
		h.UseFrame(F(frame), mo);
		return h.carried;
	}
	// the living monsters at a time killed (as by a shot), the lodger too if `all`; how many
	int Kill(int t, bool all = true)
	{
		Array<Actor> them;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == t && (all || !(a is "AjarLodger"))) them.Push(a);
		for (int i = 0; i < them.Size(); i++) them[i].DamageMobj(null, null, 100000, 'None', DMG_FORCED);
		return them.Size();
	}
	void ClearIn(int t, double x1, double y1, double x2, double y2)
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (!a.player && a.bIsMonster && TimeOf(a) == t && InBox(a, x1, y1, x2, y2)) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
	}
	void Clear(int t)
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile) && TimeOf(a) == t) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
	}

	// --- the walk: steps, each run every tic until it says it is done --------------------------------------------------
	int step, sn, stepAt;
	Vector2 lastP;
	int crossStep;
	bool St() { return sn++ == step; }
	void Next() { step++; stepAt = tic; Keys(); if (whole && whole.ft) whole.ft.Begins(); }
	Map28Fought Ft() { return whole ? whole.ft : null; }
	bool Waited(int n) { return tic - stepAt >= n; }
	void Aim(Actor mo, Vector2 p) { mo.angle = VectorAngle(p.x - mo.pos.x, p.y - mo.pos.y); mo.pitch = 0; }
	bool W(Actor mo, Vector2 p, double r = 12)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < r) { Keys(); return true; }
		if (Ft() && Ft().LedRound(mo, p)) { stepAt++; Keys(); return false; }
		Aim(mo, p);
		Keys(d.Length() < 40 ? 0x0a00 : WALKKEY);
		return false;
	}
	bool X(Actor mo, Vector2 p)
	{
		if (Ft() && crossStep != step + 1) Ft().CrossBegins(mo);
		bool jumped = crossStep == step + 1 && (Ft() ? Ft().hops % 2 == 1 : (mo.pos.xy - lastP).Length() > 40);
		crossStep = step + 1;
		lastP = mo.pos.xy;
		if (jumped) { Keys(); return true; }
		if (Ft() && Ft().CrossStuck(mo)) { if (W(mo, Ft().xFrom)) Ft().xBack = false; return false; }
		Aim(mo, p);
		Keys(WALKKEY);
		return false;
	}
	void UseAt(Actor mo, double ang)
	{
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		Keys();
		h.said = "";
		PressUse(mo);
		if (Ft()) Ft().quick = 6;
	}
	// keep going `ang` for n tics, from wherever he is; done after n
	bool Run(Actor mo, double ang, int n, int key = RUNKEY)
	{
		mo.angle = ang;
		mo.pitch = 0;
		if (Waited(n)) { Keys(); return true; }
		Keys(key);
		return false;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		// MAP28's next is MAP28 again: no test runs there twice
		if (Testing()) { Info("the level ends (the night room's brass frame)"); CVar.FindCVar("ajar_autotest").SetInt(0); }
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		still = AjarStillness.Get();
		nh = AjarNight.Get();
		md = Map28Depot.Get();
		if (!th || !th.ready || !still || !still.ready || !nh || !nh.ready || !md || !md.ready) return;
		if (Ft() && tic && (!finished || exiting) && Ft().Waits(PlayerPawn(mo), step, Map28Fought.Area(mo, th.when), exiting || crossStep == step + 1)) return;
		tic++;
		int mode = whole != null ? 9 : CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 4 && TimeOf(d) == AjarThen.T_THEN) yellow = d;
				else if (d.args[1] == 5 && TimeOf(d) == AjarThen.T_THEN) violet = d;
				else if (d.args[1] == 6 && TimeOf(d) == AjarThen.T_THEN) pink = d;     // (the leaf store)
			}
			for (int i = 0; i < nh.stands.Size(); i++) if (nh.stands[i].tid == 2959) stand = nh.stands[i];
			for (int i = 0; i < nh.clocks.Size(); i++) if (nh.clocks[i].tid == 2950) clock = nh.clocks[i];
			let li = ThinkerIterator.Create("AjarLodger");
			lodger = Actor(li.Next());
			if (!Ft())
			{
				mo.player.cheats |= CF_GODMODE;
				mo.player.health = mo.health = 1000;
			}
			secrets0 = level.found_secrets;
			StoreFind();
			stepAt = 1;
		}
		cur = 2;
		sn = 0;
		if (!finished && (mode < 11 || mode == 14) && tic - stepAt > STEP_LIMIT)
		{
			Check(String.Format("step%dInTime", step), false, "timed out: " .. Where(mo) .. "; " .. Doors());
			if (!Ft() || Ft().TooLate(PlayerPawn(mo))) Done(); else Next();
		}
		if (exiting && Ft() && md.mouthsHeld && ++heldAtTheEnd == 700) AjarFoughtWalk.Get().Finish(PlayerPawn(mo), "the way out held");
		if (exiting) { Aim(mo, exitTo); Keys(WALKKEY); Drive(mo); return; }  // (into the brass frame with VIOLET in it: the end)
		if (finished) { Keys(); return; }
		if (mode == 9) Walk(mo);
		else if (mode == 10) Edges(mo);
		else if (mode == 11) Views(mo);
		else if (mode == 12) Views12(mo);
		else if (mode == 13) Square13(mo);
		else if (mode == 14) Left14(mo);
		Drive(mo);
	}

	// the start of 9 and 10: the clocked door from the machine (the 15th, as MAP28 MODE 3 takes it), the 15th's cast
	// gone; he stands on the low road THEN with it, facing its lower end
	void Start(Actor mo)
	{
		Check("depotBuilt", clocked && shadow && yellow && stand && clock && F(105) && F(125) && F(106) && F(126) && L(204) && L(224)
			&& !F(145) && !F(165) && !F(146) && !F(166) && !L(244) && !L(264) && md.guard.Size() == 1,
			String.Format("clocked %d, yellow %d, stand %d, clock %d, frames 105 %d 125 %d 106 %d 126 %d, far sides 204 %d 224 %d, guard lines %d",
				clocked != null, yellow != null, stand != null, clock != null, F(105) != null, F(125) != null, F(106) != null, F(126) != null,
				L(204) != null, L(224) != null, md.guard.Size()));
		if (!whole)
		{
			TakeDown(mo, 141);
			still.Update();
			Clear(AjarThen.T_SIDE);
		}
		Check("clockedDoorInHand", h.carried == clocked && !clocked.frame, Doors());
		if (!whole) Pose(mo, 1300, 3520 + T, 0);
		Check("startsOnTheLowRoad", TimeOf(mo) == AjarThen.T_THEN && abs(mo.pos.z - (-128)) < 1 && InBox(mo, 1056, 3472 + T, 1440, 3568 + T), Where(mo));
		Check("theHaltAtAQuarterToMidnight", clock.minute == 1425 && clock.going && Down(FITTERS, T) && Down(LINE4, T) && Up(LINEN4, T)
			&& Up(FITTERS, 0) && Up(LINE4, 0) && Down(LINEN4, 0), Lines());
		Check("nothingLivesAtTheDepotThen", md.alive == 0 && !md.held && AliveIn(AjarThen.T_THEN, 1440, 1874, 3300, 3624) == 0,
			String.Format("alive in the shop and the yard %d, held %d, alive in the depot THEN %d", md.alive, md.held, AliveIn(AjarThen.T_THEN, 1440, 1874, 3300, 3624)));
		int now = AliveIn(AjarThen.T_NOW, 1440, 2874, 3000, 3624);
		Check("companyNow", now >= 10 && lodger && lodger.health > 0 && TimeOf(lodger) == AjarThen.T_NOW,
			String.Format("%d alive NOW at the depot (skill %d), lodger %s", now, G_SkillPropertyInt(SKILLP_ACSReturn), Where(lodger)));
	}

	// === MODE=9: part 3 walked ========================================================================================
	void Walk(Actor mo)
	{
		if (St() && Waited(2)) { Start(mo); Next(); }
		// --- off the drop with the door
		if (St() && W(mo, (1530, 3520 + T))) Next();
		if (St() && Waited(25))
		{
			Check("offTheDropWithTheDoor", TimeOf(mo) == AjarThen.T_THEN && abs(mo.pos.z - BL) < 1 && h.carried == clocked, Where(mo) .. "; " .. Doors());
			Next();
		}
		// --- the winder, twice: 4.30 (LINE N4 shuts), 5.00 (FITTERS opens)
		if (St() && W(mo, (2200, 3456 + T), 6)) Next();
		if (St()) { winds0 = nh.winds; UseAt(mo, 0); Next(); }
		if (St() && Waited(20))
		{
			Check("woundTo430", clock.minute == 270 && nh.winds == winds0 + 1 && Said("put on to 4.30") && Said("LINE N4 shuts"), Lines() .. "; said " .. h.said);
			UseAt(mo, 0);
			Next();
		}
		if (St() && Waited(105))
		{
			Check("woundTo500TheBayOpens", clock.minute == 300 && Said("FITTERS opens") && Up(FITTERS, T) && Down(LINEN4, T), Lines() .. "; said " .. h.said);
			Next();
		}
		// --- the clocked door into 125, through to NOW
		if (St() && W(mo, (2216, 3376 + T), 6)) Next();
		if (St() && W(mo, (2234, 3376 + T), 4)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(5))
		{
			Check("clockedDoorIn125", clocked.frame == F(125) && Dest(125) == 105 && Dest(105) == 125 && !h.carried, Doors());
			Next();
		}
		if (St() && X(mo, (2400, 3376 + T)))
		{
			Check("throughToNow", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 2160, 3324, 2330, 3424), Where(mo));
			if (!Ft()) Info(String.Format("script kill: the den's company and the ruin's, %d (the walk is the test, not the fight; the lodger is left)", Kill(AjarThen.T_NOW, false)));
			Next();
		}
		if (St() && W(mo, (2216, 3376), 6)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(5))
		{
			Check("downNow", h.carried == clocked && !clocked.frame && !Dest(125) && !Dest(105), Doors());
			Next();
		}
		// --- the ruin, the lodger in F
		if (St() && W(mo, (2000, 3324))) Next();
		if (St() && W(mo, (1900, 3264))) Next();
		if (St() && W(mo, (1900, 3174)))
		{
			Check("intoTheRuin", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 1600, 2880, 2176, 3216), Where(mo));
			Next();
		}
		if (St() && W(mo, (2000, 3124))) Next();
		if (St() && W(mo, (1990, 2984))) Next();
		// (MODE 54: until the hand has shot it, or it has not come out)
		if (St() && (Waited(420) || (Ft() ? !lodger || lodger.health <= 0 : lodger && lodger.health > 0 && !AjarLodger(lodger).inside && lodger.Distance2D(mo) < 400)))
		{
			bool isOut = lodger && lodger.health > 0 && !AjarLodger(lodger).inside;
			Info(String.Format("the lodger after %d tics: %s, %s", tic - stepAt, Where(lodger), isOut ? "out of F" : "not out"));
			if (isOut && !Ft()) { lodger.DamageMobj(null, null, 100000, 'None', DMG_FORCED); Info("script kill: the lodger, out of F"); }
			Next();
		}
		if (St() && W(mo, (1888, 2936), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(5))
		{
			Check("clockedDoorIn106", clocked.frame == F(106) && Dest(106) == 126 && Dest(126) == 106 && !h.carried, Doors());
			Check("theLodgerDealtWith", !lodger || lodger.health <= 0 || AjarLodger(lodger).inside, Where(lodger));
			Next();
		}
		// --- through to the shop THEN; (the leaf store, 2026-12-10) PINK, the store, the chain, J, YELLOW; the swap in 126
		if (St() && X(mo, (1888, 2724)))
		{
			Check("intoTheShopThen", TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 1600, 2814 + T, 2176, 3216 + T) && AliveIn(AjarThen.T_THEN, 1600, 2880, 2176, 3216) == 0, Where(mo));
			Next();
		}
		StoreWalk(mo);
		if (St() && W(mo, (1990, 3136 + T))) Next();
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1888, 2936 + T), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(5))
		{
			Check("yellowSwappedInto126", yellow.frame == F(126) && h.carried == clocked && Dest(126) == 224 && !Dest(106), Doors());
			Next();
		}
		// --- through YELLOW into the yard with the clocked door
		if (St() && X(mo, (1888, 2724 + T)))
		{
			Check("throughYellowIntoTheYard", TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 2120, 2204 + T, 2232, 2364 + T) && h.carried == clocked, Where(mo) .. "; " .. Doors());
			Next();
		}
		// --- the stand, behind bus B
		if (St() && W(mo, (2272, 2474 + T))) Next();
		if (St() && W(mo, (2272, 2688 + T))) Next();
		if (St() && W(mo, (2432, 2688 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(5))
		{
			Check("clockedDoorOnTheStand", stand.door == clocked && !h.carried && Said("There it opens nothing."), Doors());
			Check("clockedDoorOnTheStandNothingYetOfTheMorning", md.leftSays == 0, Left());
			Next();
		}
		// --- the wicket, the lane, out
		if (St() && W(mo, (2272, 2688 + T))) Next();
		if (St() && W(mo, (2272, 2474 + T))) Next();
		if (St() && W(mo, (2640, 2424 + T))) Next();
		if (St() && W(mo, (2640, 2296 + T), 6)) Next();
		if (St() && W(mo, (2640, 2124 + T), 8))
		{
			Check("throughTheWicket", TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 2560, 1920 + T, 2720, 2176 + T) && md.refusals == 0, Where(mo));
			Check("throughTheWicketTheDoorLeftForTheMorning", md.leftSays == 1 && md.leftSaidAt > 0, Left());     // (MODE 14)
			if (whole)
			{
				// the whole level's end: the door where the design leaves it, nothing in his hands, the bridge down at both times
				Vector2 deck = (160, 2496);
				Check("atTheLaneTheClockedDoorIsOnTheStand", stand.door == clocked && !clocked.frame && stand.tid == 2959, Doors());
				Check("atTheLaneHisHandsAreEmpty", !h.carried, Doors());
				Check("atTheLaneTheBridgeIsDownAtBothTimes", abs(FloorAt(deck + (0, T)) + 120) < 1 && abs(FloorAt(deck) + 120) < 1,
					String.Format("the deck THEN %.1f, NOW %.1f", FloorAt(deck + (0, T)), FloorAt(deck)));
			}
			Next();
		}
		LastWalk(mo);
	}

	// === the leaf store (2026-12-10, task map28-store; tools/map_return_depot.py STORE; the model's S1) ===============
	// NOW's coordinates (THEN y + 4096): the partition x 2032..2040, its window y 2896..3056, the shutter y 3088..3184
	// (sector tag 2980), the chain on the store's face y 3184..3216; the store x 2040..2176, y 2880..3216; J (130, THEN
	// alone, PINK's) in its east wall y 2912..2976; PINK's far side (226 THEN, 206 NOW) in its south wall x 2056..2120;
	// YELLOW at (2152, 3136); PINK leaning at (1760, 3192); NOW the pocket x 2048..2128, y 2880..2928.
	const SHUTTER_TAG = 2980;
	const PINK_J = 130;
	AjarDoor pink;
	Map28DepotVoice chainV, shutterV;
	bool InLeafStore(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 2040, 2880 + T, 2176, 3216 + T); }
	bool InShopW(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 1600, 2880 + T, 2032, 3216 + T); }
	double ShutterHead() { return CeilAt((2036, 3136 + T)) - BL; }
	bool ShutterUp() { return ShutterHead() >= 110; }
	bool ShutterDown() { return ShutterHead() <= 1; }
	string Store()
	{
		return String.Format("PINK %s, YELLOW %s, clocked %s; 126->%d 106->%d 130->%d; the shutter's head %.0f, chain pulls %d; carried %s; said: %s",
			pink ? (pink.carried ? "carried" : pink.frame ? String.Format("in %d", pink.frame.args[0]) : "leaning") : "none",
			yellow.carried ? "carried" : yellow.frame ? String.Format("in %d", yellow.frame.args[0]) : "leaning",
			clocked.frame ? String.Format("in %d", clocked.frame.args[0]) : h.carried == clocked ? "carried" : "elsewhere",
			Dest(126), Dest(106), Dest(PINK_J), ShutterHead(), chainV ? chainV.pulls : -1, Carried(), h.said);
	}
	void StoreFind()
	{
		let it = ThinkerIterator.Create("Map28DepotVoice");
		Map28DepotVoice v;
		while (v = Map28DepotVoice(it.Next()))
		{
			if (v.args[0] == Map28DepotVoice.CHAIN) chainV = v;
			if (v.args[0] == Map28DepotVoice.SHUTTER) shutterV = v;
		}
	}
	// MODE 9 and 3: the way through the store (the model's S1), from the step into the shop THEN to YELLOW in hand
	void StoreWalk(Actor mo)
	{
		if (St())
		{
			Check("theStoreShut", pink && !pink.frame && !pink.carried && ShutterDown() && chainV && shutterV && chainV.pulls == 0 && F(PINK_J) && L(206) && L(226)
				&& !yellow.carried && !yellow.frame, Store());
			Next();
		}
		if (St() && W(mo, (1740, 2960 + T))) Next();          // (west of the middle bench)
		if (St() && W(mo, (1740, 3100 + T))) Next();
		if (St() && W(mo, (1760, 3136 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(5))
		{
			Check("pinkTaken", h.carried == pink, Store());
			Next();
		}
		if (St() && W(mo, (1740, 3100 + T))) Next();
		if (St() && W(mo, (1740, 2960 + T))) Next();
		if (St() && W(mo, (1888, 2936 + T), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(5))
		{
			Check("pinkSwappedInto126", pink.frame == F(126) && h.carried == clocked && Dest(126) == 226, Store());
			Next();
		}
		if (St() && X(mo, (1888, 2724 + T))) Next();
		if (St() && W(mo, (2088, 2920 + T)))      // (out of the far side's mouth, into the store)
		{
			Check("throughPinkIntoTheStore", InLeafStore(mo) && h.carried == clocked, Where(mo) .. "; " .. Store());
			Next();
		}
		if (St() && W(mo, (2064, 3100 + T))) Next();
		if (St() && W(mo, (2064, 3192 + T), 4)) { UseAt(mo, 180); Next(); }
		if (St() && Waited(5))
		{
			Check("theChainPulled", chainV.pulls == 1 && Said(Map28DepotVoice.ROLLS_UP) && h.carried == clocked, Store());
			Next();
		}
		if (St() && Waited(75))
		{
			Check("theShutterUp", ShutterUp(), Store());
			Next();
		}
		if (St() && W(mo, (2064, 3136 + T))) Next();
		if (St() && W(mo, (1990, 3136 + T)))
		{
			Check("throughTheShutterWithTheClockedDoor", InShopW(mo) && h.carried == clocked, Where(mo) .. "; " .. Store());
			Next();
		}
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1888, 2936 + T), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(5))
		{
			Check("clockedDoorBackInto126ForPink", clocked.frame == F(126) && h.carried == pink && Dest(126) == 106, Store());
			Next();
		}
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1990, 3136 + T))) Next();
		if (St() && W(mo, (2088, 3136 + T))) Next();
		if (St() && W(mo, (2096, 2960 + T))) Next();
		if (St() && W(mo, (2128, 2944 + T), 4)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(5))
		{
			Check("pinkHungInJ", pink.frame == F(PINK_J) && !h.carried && Dest(PINK_J) == 226, Store());
			Next();
		}
		if (St() && W(mo, (2096, 3020 + T))) Next();
		if (St() && W(mo, (2096, 3136 + T), 6)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(5))
		{
			Check("yellowTaken", h.carried == yellow && clocked.frame == F(126), Store());
			Next();
		}
		if (St() && (Came(14) >= 1 || Waited(200)))
		{
			Check("theSecondCompanyComesNow", Came(14) >= 1, String.Format("%d came (cause 14), %d waiting", Came(14), Waiting(14)));
			Next();
		}
		if (St() && W(mo, (2064, 3136 + T))) Next();
	}

	// MODE 10: the store's edges, from C back in 126 with empty hands in the shop to YELLOW in hand (the ambush fought: its
	// company kept, h.keepAmbushers, and let come through the leaf, then killed by script)
	int amb14, aliveThen, said0, phase, phaseAt;
	// the living monsters at the depot (the box of nothingLivesAtTheDepotThen) at a time, killed as by a shot; how many
	int KillIn(int tm)
	{
		Array<Actor> them;
		double dy = tm == AjarThen.T_THEN ? T : 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == tm && InBox(a, 1440, 1874 + dy, 3300, 3624 + dy)) them.Push(a);
		for (int i = 0; i < them.Size(); i++) them[i].DamageMobj(null, null, 100000, 'None', DMG_FORCED);
		return them.Size();
	}
	void StoreEdges(Actor mo)
	{
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (2000, 3136 + T), 6)) { amb14 = Waiting(14); said0 = shutterV.said; UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			Check("theShutterRefusesFromTheShop", Said(Map28DepotVoice.CHAIN_ON_THE_OTHER_SIDE) && ShutterDown() && shutterV.said == said0 + 1 && chainV.pulls == 0, Store());
			Next();
		}
		if (St() && Run(mo, 0, 40, WALKKEY))
		{
			Check("theShutterHoldsFromTheShop", InShopW(mo) && ShutterDown(), Where(mo));
			Next();
		}
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1740, 2960 + T))) Next();
		if (St() && W(mo, (1740, 3100 + T))) Next();
		if (St() && W(mo, (1760, 3136 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(3))
		{
			Check("pinkTakenInTheShop", h.carried == pink && !pink.frame, Store());
			Next();
		}
		if (St() && W(mo, (1740, 3100 + T))) Next();
		if (St() && W(mo, (1740, 2960 + T))) Next();
		if (St() && W(mo, (1888, 2936 + T), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(3))
		{
			Check("pinkIn126OpensTheStore", pink.frame == F(126) && h.carried == clocked && Dest(126) == 226 && !Dest(106), Store());
			Next();
		}
		if (St() && X(mo, (1888, 2724 + T))) Next();
		if (St() && W(mo, (2088, 2920 + T)))
		{
			Check("throughPinkIntoTheStoreWithTheClockedDoor", InLeafStore(mo) && h.carried == clocked, Where(mo) .. "; " .. Store());
			Next();
		}
		if (St() && W(mo, (2096, 3020 + T))) Next();
		if (St() && W(mo, (2096, 3136 + T), 6)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			Check("yellowNotTakenWithTheClockedDoorInHand", h.carried == clocked && !yellow.carried && !yellow.frame && Said("You can only carry one door.") && Came(14) == 0, Store());
			Next();
		}
		if (St() && W(mo, (2096, 2960 + T))) Next();
		if (St() && W(mo, (2128, 2944 + T), 4)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			Check("jRefusesTheClockedDoor", h.carried == clocked && !F(PINK_J).door && Said("This frame has no other time."), Store());
			Next();
		}
		if (St()) { Pose(mo, 2064, 3136 + T, 180); Next(); }
		if (St() && Run(mo, 180, 40, WALKKEY))
		{
			Check("theShutterHoldsFromTheStore", InLeafStore(mo) && ShutterDown(), Where(mo));
			Next();
		}
		if (St() && W(mo, (2064, 3192 + T), 4)) { UseAt(mo, 180); Next(); }
		if (St() && Waited(3))
		{
			Check("theChainRollsItUp", chainV.pulls == 1 && Said(Map28DepotVoice.ROLLS_UP) && h.carried == clocked, Store());
			Next();
		}
		if (St() && Waited(10)) { UseAt(mo, 180); Next(); }
		if (St() && Waited(75))
		{
			Check("theChainOnce", chainV.pulls == 1 && chainV.said == 1 && ShutterUp(), Store());
			Next();
		}
		if (St() && Waited(140))
		{
			Check("theShutterStaysUp", ShutterUp(), Store());
			Next();
		}
		if (St() && W(mo, (2064, 3136 + T))) Next();
		if (St() && W(mo, (1990, 3136 + T)))
		{
			Check("throughTheShutterWithADoor", InShopW(mo) && h.carried == clocked, Where(mo));
			UseAt(mo, 0);                         // (the shutter from the shop, up: nothing said)
			Next();
		}
		if (St() && Waited(3))
		{
			Check("theShutterUpSaysNothing", shutterV.said == said0 + 1 && !Said(Map28DepotVoice.CHAIN_ON_THE_OTHER_SIDE), Store());
			Next();
		}
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1888, 2936 + T), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(3))
		{
			Check("clockedBackInto126ForPink", clocked.frame == F(126) && h.carried == pink && Dest(126) == 106, Store());
			Next();
		}
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1990, 3136 + T))) Next();
		if (St() && W(mo, (2088, 3136 + T))) Next();
		if (St() && W(mo, (2096, 2960 + T))) Next();
		if (St() && W(mo, (2128, 2944 + T), 4)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			Check("pinkInJOpensTheStore", pink.frame == F(PINK_J) && !h.carried && Dest(PINK_J) == 226, Store());
			Next();
		}
		if (St() && X(mo, (2260, 2944 + T))) Next();
		if (St() && W(mo, (2088, 2920 + T)))
		{
			Check("throughPinkInJIntoTheStoreItHangsIn", InLeafStore(mo), Where(mo));
			Next();
		}
		if (St()) { h.keepAmbushers = true; Next(); }
		if (St() && W(mo, (2096, 3020 + T))) Next();
		if (St() && W(mo, (2096, 3136 + T), 6)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			Check("yellowTakenFirst", h.carried == yellow && clocked.frame == F(126), Store());
			Next();
		}
		if (St() && W(mo, (2096, 2960 + T))) Next();
		if (St() && W(mo, (2128, 2944 + T), 4)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			Check("jRefusesYellow", h.carried == yellow && pink.frame == F(PINK_J) && Said("This frame takes"), Store());
			Next();
		}
		if (St() && (Came(14) >= amb14 || Waited(400)))
		{
			Check("theSecondCompanyComesAtYellowsFirstTaking", amb14 > 0 && Came(14) == amb14 && Waiting(14) == 0,
				String.Format("%d of %d came (cause 14, skill %d), %d waiting", Came(14), amb14, G_SkillPropertyInt(SKILLP_ACSReturn), Waiting(14)));
			Next();
		}
		if (St() && W(mo, (2064, 3136 + T))) Next();
		if (St() && W(mo, (1990, 3136 + T))) Next();
		if (St() && W(mo, (1990, 2984 + T))) Next();
		// back to F with YELLOW: in front of it, where they see him through the leaf from the ruin NOW; a while there, then
		// off the mouth's line and out of sight through it (as aftertest.zs's monsterFollowedNowToAfter: Doom's chase
		// never turns straight round); they come through after him (on the way, as often as not)
		if (St())
		{
			aliveThen = AliveIn(AjarThen.T_THEN, 1600, 2880, 2176, 3216);
			if (phase == 0 && W(mo, (1888, 2950 + T), 6)) { mo.angle = 270; phase = 1; phaseAt = tic; }
			if (phase == 1 && tic - phaseAt >= 70) phase = 2;
			if (phase == 2 && W(mo, (1740, 2960 + T), 6)) phase = 3;
			if (phase == 3) { Keys(); mo.angle = 0; }
			if ((tic - stepAt) % 140 == 1)
			{
				string at = "";
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == AjarThen.T_NOW && InBox(a, 1440, 1874, 3300, 3624))
				{
					let se = AjarSense(a.FindInventory("AjarSense"));
					at = at .. String.Format("%s (%.0f, %.0f)%s; ", a.GetClassName(), a.pos.x, a.pos.y, se && se.via ? " making for a door" : "");
				}
				Info(String.Format("waiting for the company (phase %d): THEN %d, NOW about F %d: %s", phase, aliveThen, AliveIn(AjarThen.T_NOW, 1600, 2880, 2176, 3216), at));
			}
			if (aliveThen >= 1 || Waited(780))
			{
				Keys();
				Check("theCompanyComesThroughTheLeaf", aliveThen >= 1, String.Format("%d alive in the shop THEN after %d tics; NOW about F %d", aliveThen, tic - stepAt,
					AliveIn(AjarThen.T_NOW, 1600, 2880, 2176, 3216)));
				Next();
			}
		}
		if (St() && Waited(10))
		{
			Check("theWicketHeldWhileTheyLive", md.held && md.alive >= 1, String.Format("held %d, alive %d", md.held, md.alive));
			Info(String.Format("script kill: the second company, %d NOW and %d THEN", KillIn(AjarThen.T_NOW), KillIn(AjarThen.T_THEN)));
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && (Map28Depot.InBox(a.pos.xy, 1600, 2880, 2176, 3216) || Map28Depot.InBox(a.pos.xy, 1664, 2272, 2688, 2720)))
				Info(String.Format("still alive: %s at (%.0f, %.0f, %.0f), time %d, health %d", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, TimeOf(a), a.health));
			h.keepAmbushers = false;
			Next();
		}
		if (St() && Waited(10))
		{
			int n = KillIn(AjarThen.T_NOW) + KillIn(AjarThen.T_THEN);       // (one caught in the leaf as they were killed)
			if (n) Info(String.Format("script kill: %d more", n));
			Next();
		}
		if (St() && Waited(10))
		{
			Check("theWicketLetGoOnceTheyAreDead", !md.held && md.alive == 0, String.Format("held %d, alive %d", md.held, md.alive));
			Pose(mo, 1990, 3040 + T, 270);
			Next();
		}
	}

	// === the last part, "The last bus" by the clock (MODE 9 and 3: the way; MODE 10: the edges) =========================
	// (tools/map_return_square.py, third version, 2026-12-10: line 2 to the theatre; the model tools/puzzle28.py LastPart)
	const NIGHT_LINE = "This line does not run at night.";
	const LOCKED = "Locked for the night.";
	const LINE5 = "Line 5. The first bus is at 4.00.";
	const LINE2 = "Line 2. The first bus is at 6.00.";
	const BOLTED = "Bolted on the other side.";
	const STOP_WORDS = "The stop's clock is set from the line office,";
	const HOME = 128;                  // the brass frame (map_return_square.BRASS_FRAME, THEN alone)
	const DOOR4 = 127;
	const F131 = 131;                  // the station's frame, the property store's (THEN alone)
	const F132 = 132;
	const D4X = 2240;                  // door 4's middle (LINE N4); door 5's (LINE 5); door 2's (LINE 2)
	const D5X = 2368;
	const D2X = 1984;
	const SX5 = 5376;                  // MAP05's station: its (0, 0) in NOW's coordinates (THEN y + T)
	const SY5 = 1728;
	const TX3 = 4224;                  // MAP03's theatre: its (0, 0) in NOW's coordinates (THEN y + T)
	const TY3 = 832;
	const LAMP4 = 2974;
	const LAMP5 = 2975;
	const LAMP2 = 2992;
	const FIGHT3_ARG = 2995 * 16 + 1;  // the station's fight: ambush cause 63 on the long cause 2995 set to 1
	AjarDoor green;
	NightClock master, stopClk;
	NightFixture winder;
	int amb13, amb15, amb3;            // ambushers at the start, by cause: 10 + GREEN (the theatre), 10 + VIOLET (the square),
	                                   // the station's (63)
	Vector2 S(double x, double y) { return (SX5 + x, SY5 + y + T); }
	Vector2 Thr(double x, double y) { return (TX3 + x, TY3 + y + T); }
	bool InLane(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 1536, 1920 + T, 2816, 2176 + T); }
	bool InNightRoom(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 2440, 1168 + T, 2800, 1424 + T); }     // (with the far side's recess)
	bool InOffice(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 2704, 1440 + T, 3060, 1600 + T); }
	bool InStation(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 5100, 1690 + T, 7700, 3950 + T); }
	bool InTheatre(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 3300, 1840 + T, 4600, 2930 + T); }
	bool InStore(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 4128, 2528 + T, 4576, 2930 + T); }     // (with frame 132's recess)
	bool InFoyer(Actor mo) { return InTheatre(mo) && mo.pos.y < 2512 + T; }
	bool OnStrip(Actor mo, double x) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, x - 64, 1660 + T, x + 64, 1760 + T); }     // (or still in the door's mouth)
	bool InDoor4() { return violet && violet.frame && violet.frame.args[0] == DOOR4; }
	bool BrassOpen() { return CeilAt((2496, 1516 + T)) - FloorAt((2496, 1516 + T)) > 8; }
	bool StoreOpen() { Vector2 p = Thr(128, 1688); return CeilAt(p) - FloorAt(p) > 56; }
	// the opening under the door's head (96): the bus a block since task square-28, its blinds their floors under the
	// sky over the roof (tools/map_return_square.py blind())
	double Blind(double x) { return min(CeilAt((x, 1736 + T)), 96) - FloorAt((x, 1736 + T)); }
	bool BlindUp(double x) { return Blind(x) >= 90; }
	bool BlindDown(double x) { return Blind(x) <= 2; }
	string Lamp(int id)
	{
		string res = "";
		let it = level.CreateLineIdIterator(id);
		int i;
		while ((i = it.Next()) >= 0) res = res .. (res != "" ? "/" : "") .. TexMan.GetName(level.lines[i].sidedef[0].GetTexture(Side.mid));
		return res;
	}
	// every piece of a lamp's lines on both boards (a lamp's pool may cut a line in two) shows `want`
	bool LampIs(int id, string want)
	{
		Array<string> parts;
		Lamp(id).Split(parts, "/");
		if (parts.Size() < 2) return false;
		for (int i = 0; i < parts.Size(); i++) if (!(parts[i] ~== want)) return false;
		return true;
	}
	bool Lamps(string four, string five) { return LampIs(LAMP4, four) && LampIs(LAMP5, five); }
	int Hour() { return master ? master.minute : -1; }
	int Came(int g) { return h.ambushShown[g] + h.ambushHid[g]; }
	int Waiting(int g)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) if (a.args[0] == g && (g != 63 || a.args[4] == FIGHT3_ARG)) n++;
		return n;
	}
	// the station's fight is on cause 63 (h.ambushShown has no place for it): what has come is what no longer waits
	int Came3() { return amb3 - Waiting(63); }
	string Where3(AjarDoor d)
	{
		if (!d) return "none";
		if (d.carried) return "carried";
		return d.frame ? String.Format("in %d", d.frame.args[0]) : "leaning";
	}
	string VState()
	{
		return String.Format("%s: N4 %.0f, LINE 5 %.0f, LINE 2 %.0f; door 4 holds %s, carried %s, VIOLET %s, GREEN %s; lamps %s %s %s; the brass door %s, the store's door %s; fights %d of %d, %d of %d, %d of %d (cause 2995 %d); said: %s",
			AjarNight.HM(Hour()), Blind(D4X), Blind(D5X), Blind(D2X), h.FindFrame(DOOR4) && h.FindFrame(DOOR4).door ? h.FindFrame(DOOR4).door.Label() : "nothing",
			Carried(), Where3(violet), Where3(green), Lamp(LAMP4), Lamp(LAMP5), Lamp(LAMP2), BrassOpen() ? "OPEN" : "shut", StoreOpen() ? "OPEN" : "shut",
			Came(13), amb13, Came(15), amb15, Came3(), amb3, md.fightThreeSet, h.said);
	}
	void LastFind()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 3 && TimeOf(d) == AjarThen.T_THEN) green = d;
		for (int i = 0; i < nh.clocks.Size(); i++)
		{
			if (nh.clocks[i].tid == 2969) master = nh.clocks[i];
			if (nh.clocks[i].tid == 2971) stopClk = nh.clocks[i];
		}
		for (int i = 0; i < nh.fixtures.Size(); i++) if (nh.fixtures[i].tid == 2970) winder = nh.fixtures[i];
		amb13 = Waiting(13);
		amb15 = Waiting(15);
		amb3 = Waiting(63);
	}
	// a blind of the bus that never runs at night: its USE from the lane (the north face) or the strip before the south face
	void BlindUse(Actor mo, double x, bool north) { Pose(mo, x, (north ? 1900 : 1700) + T, north ? 270 : 90); UseAt(mo, north ? 270 : 90); }
	double DoorX(int n) { return n <= 6 ? 1856 + 128 * (n - 1) : n == 7 ? 2368 : 1984; }
	int blindN;
	static const int BLIND_ORDER[] = { 8, 7, 6, 3, 1 };     // (door 2 runs since the third version: LINE 2)
	const BLIND_COUNT = 5;
	// the five blinds that never run, one every 6 tics (a pose apart): each must say NIGHT_LINE and leave the door d (none:
	// empty hands) in hand
	bool AllBlinds(Actor mo, AjarDoor d)
	{
		if (blindN >= BLIND_COUNT * 2) return true;
		int n = BLIND_ORDER[blindN / 2];
		if (blindN % 2 == 0) { if ((tic - stepAt) % 6 == 1) { BlindUse(mo, DoorX(n), n >= 7); blindN++; } }
		else if ((tic - stepAt) % 6 == 4)
		{
			blindsTried++;
			bool ok = Said(NIGHT_LINE) && (d ? h.carried == d && !d.frame : !h.carried);
			if (ok) blindsSaid++;
			else Info(String.Format("door %d's blind: %s", n, VState()));
			blindN++;
		}
		return false;
	}
	bool Blinds(Actor mo, AjarDoor d, string name)
	{
		if (!AllBlinds(mo, d)) return false;
		Check(name, blindsTried == BLIND_COUNT && blindsSaid == BLIND_COUNT, String.Format("%d of %d", blindsSaid, blindsTried));
		blindN = blindsSaid = blindsTried = 0;
		return true;
	}
	// the station's places where a door might go (MAP05's x, y, the way he faces): frame 102's and 104's places (plain
	// wall), the lost property office's and the lamp room's doors (their own shut faces), the waiting room's Doom door
	static const double STATION_USES[] = { 896, 290, 270,   1120, 1246, 90,   1088, 290, 270,   1808, 290, 270,   688, 290, 270 };
	int sui, suFails;
	string suSaid;
	bool StationUses(Actor mo, AjarDoor d, string name)
	{
		int k = sui * 3;
		if (k >= STATION_USES.Size())
		{
			Check(name, suFails == 0, String.Format("%d of %d took it: %s", suFails, STATION_USES.Size() / 3, suSaid));
			sui = suFails = 0;
			suSaid = "";
			return true;
		}
		int at = (tic - stepAt) - sui * 6;
		if (at == 1) { Vector2 p = S(STATION_USES[k], STATION_USES[k + 1]); Pose(mo, p.x, p.y, STATION_USES[k + 2]); UseAt(mo, STATION_USES[k + 2]); }
		else if (at == 5)
		{
			bool ok = h.carried == d && !d.frame;
			if (!ok) { suFails++; suSaid = suSaid .. String.Format("[%.0f,%.0f] ", STATION_USES[k], STATION_USES[k + 1]); }
			sui++;
		}
		return false;
	}
	// the winder in the line office, from the hall (or the office): he stands under the master clock and works it
	void ToWinder(Actor mo)
	{
		if (St() && W(mo, (2660, 1472 + T))) Next();
		if (St() && W(mo, (2760, 1500 + T))) Next();
		if (St() && W(mo, (2816, 1570 + T), 6)) Next();
	}
	bool Wind(Actor mo, int want, string words, string name)
	{
		if (Waited(1) && tic - stepAt == 1) UseAt(mo, 90);
		if (!Waited(MOVE_WAIT)) return false;
		Check(name, Hour() == want && Said(words), VState());
		return true;
	}
	const MOVE_WAIT = 80;              // a blind moves over 64 tics (then.zs MOVE_TICS)
	// from the office (or the hall) to the night room's west end
	void ToNightWest(Actor mo)
	{
		if (St() && W(mo, (2760, 1500 + T))) Next();
		if (St() && W(mo, (2660, 1472 + T))) Next();
		if (St() && W(mo, (2560, 1456 + T))) Next();
		if (St() && W(mo, (2560, 1380 + T))) Next();
		if (St() && W(mo, (2520, 1296 + T), 6)) Next();
	}
	// from the night room's west end to the hall
	void ToHall(Actor mo)
	{
		if (St() && W(mo, (2560, 1380 + T))) Next();
		if (St() && W(mo, (2560, 1456 + T))) Next();
	}
	// from the winder (or the office) out through GREEN's far side (223, the office's east wall): where GREEN hangs
	void ToGreensFarSide(Actor mo)
	{
		if (St() && W(mo, (2900, 1520 + T))) Next();
	}
	// at the station, from line 5's mouth (or the frame's) to the station's frame 131 (the vestibule's south wall, MAP05's
	// x 224..288), facing it; then `use`
	void To131(Actor mo)
	{
		if (St() && W(mo, S(384, 90))) Next();
		if (St() && W(mo, S(256, 90))) Next();
		if (St() && W(mo, S(256, 40), 6)) { UseAt(mo, 270); Next(); }
	}
	// in the theatre: from the store's door (the foyer's side) to LINE 2's mouth (the foyer's south wall, MAP03's x
	// -256..-192), round the playbill stands, and through it (onto door 2's strip, or behind its blind)
	void ToLineTwo(Actor mo)
	{
		if (St() && W(mo, Thr(128, 1640))) Next();
		if (St() && W(mo, Thr(128, 1350))) Next();
		if (St() && W(mo, Thr(-224, 1350))) Next();
		if (St() && W(mo, Thr(-224, 1100), 6)) Next();
	}
	// (MODE 54) those whose time has come and in whose place a living monster stands: they stay and try again (ajar.zs,
	// AmbushTick). In every other mode each is gone as it comes and no place is taken; here the company lives, and the
	// theatre's walks about in the foyer while he waits in the shut store
	int KeptOut(int g)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next()))
		{
			if (a.args[0] != g || (g == 63 && a.args[4] != FIGHT3_ARG) || !a.armed || a.wait > 0) continue;
			double r = GetDefaultByType(h.AmbushClass(a.args[1])).radius;
			let mi = ThinkerIterator.Create("Actor");
			Actor m;
			while (m = Actor(mi.Next()))
			{
				if (!m.bIsMonster || m.health <= 0 || !m.bSolid) continue;
				if (max(abs(m.pos.x - a.pos.x), abs(m.pos.y - a.pos.y)) >= m.radius + r) continue;
				n++;
				break;
			}
		}
		return n;
	}
	bool Fight(int g, int n, string name)
	{
		int came = g == 63 ? Came3() : Came(g);
		if (came < n && !Waited(420)) return false;
		int kept = Ft() ? KeptOut(g) : 0;
		if (kept) Info(String.Format("%s: %d of %d still wait, their places taken by their own company", name, kept, n));
		Check(name, came + kept == n && n > 0 && Waiting(g) == kept && (g != 63 || md.fightThreeSet), VState());
		return true;
	}

	void LastWalk(Actor mo)
	{
		if (St())
		{
			LastFind();
			Check("lastPartBuilt", InDoor4() && F(DOOR4) && L(225) && L(223) && F(HOME) && L(199) && L(299) && L(200) && L(300)
				&& F(F131) && !F(F131).door && F(F132) && green && green.frame == F(F132)
				&& master && stopClk && stopClk.driver == master && winder && amb13 > 0 && amb15 > 0 && amb3 > 0, VState());
			Check("theStopAtAQuarterToMidnight", Hour() == 1425 && BlindUp(D4X) && BlindDown(D5X) && BlindDown(D2X) && Lamps("AJR45", "AJR50")
				&& LampIs(LAMP2, "AJR20") && !StoreOpen(), VState());
			Next();
		}
		// the lane: fenced at both ends
		if (St() && W(mo, (2700, 2000 + T))) Next();
		if (St() && W(mo, (2780, 2000 + T))) Next();
		if (St() && Run(mo, 0, 35, WALKKEY))
		{
			Check("theLaneIsFencedInTheEast", InLane(mo) && mo.pos.x > 2760 && mo.pos.x < 2816, Where(mo));
			Next();
		}
		if (St() && W(mo, (2112, 2000 + T))) Next();
		if (St() && W(mo, (1580, 2000 + T))) Next();
		if (St() && Run(mo, 180, 35, WALKKEY))
		{
			Check("theLaneIsFencedInTheWest", InLane(mo) && mo.pos.x > 1536 && mo.pos.x < 1580, Where(mo));
			Next();
		}
		// the bus across the lane's south side: a trace south from the lane's middle meets its north face at y 1872
		if (St() && W(mo, (2176, 2000 + T), 6))
		{
			mo.angle = 270;
			mo.pitch = 0;
			FLineTraceData d;
			mo.LineTrace(270, 512, 0, TRF_THRUACTORS, 40, 0, 0, d);
			Check("theBusStandsAcrossTheLane", d.HitType == TRACE_HitWall && abs(d.HitLocation.y - (1872 + T)) < 1
				&& d.HitLocation.x > 1776 && d.HitLocation.x < 2576, String.Format("hit %d at (%.1f,%.1f)", d.HitType, d.HitLocation.x, d.HitLocation.y - T));
			blindN = blindsSaid = blindsTried = 0;
			Next();
		}
		// the five blinds that never run at night: their words (posed at each)
		if (St() && Blinds(mo, null, "everyNightBlindRefuses")) { Pose(mo, 2700, 2000 + T, 270); Next(); }
		// round the bus's east end; door 5 at a quarter to midnight: its blind holds and says when the line runs
		if (St() && W(mo, (2700, 1800 + T))) Next();
		if (St() && W(mo, (2700, 1700 + T))) Next();
		if (St() && W(mo, (D5X, 1700 + T), 6)) { Pose(mo, D5X, 1700 + T, 90); Next(); }     // (stopped dead: no slide past the door)
		if (St() && Run(mo, 90, 30, WALKKEY)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(4))
		{
			Check("lineFiveIsShutAtAQuarterToMidnight", OnStrip(mo, D5X) && BlindDown(D5X) && Said(LINE5), Where(mo) .. "; " .. VState());
			Next();
		}
		// door 2 (LINE 2) too: its blind holds and says when the line runs
		if (St() && W(mo, (D2X, 1700 + T), 6)) { Pose(mo, D2X, 1700 + T, 90); Next(); }
		if (St() && Run(mo, 90, 30, WALKKEY)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(4))
		{
			Check("lineTwoIsShutAtAQuarterToMidnight", OnStrip(mo, D2X) && BlindDown(D2X) && Said(LINE2), Where(mo) .. "; " .. VState());
			Next();
		}
		// the stop's clock: where it is set from; the brass door from the square: locked for the night
		if (St() && W(mo, (D5X, 1700 + T))) Next();     // (back along the strip: the shelter's west wall is at x 2400)
		if (St() && W(mo, (2500, 1640 + T))) Next();
		if (St() && W(mo, (2576, 1545 + T), 6)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(4))
		{
			Check("theStopsClockSaysWhereItIsSet", Said(STOP_WORDS) && Said("behind the brass door."), VState());
			Next();
		}
		if (St() && W(mo, (2496, 1545 + T), 6)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(4))
		{
			Check("theBrassDoorIsLockedFromTheSquare", Said(LOCKED) && !BrassOpen(), VState());
			Next();
		}
		// 1. through VIOLET on the bus into the night room, empty-handed
		if (St() && W(mo, (2496, 1700 + T))) Next();
		if (St() && W(mo, (D4X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D4X, 1800 + T)))
		{
			Check("throughVioletIntoTheNightRoom", InNightRoom(mo) && mo.pos.x < 2560 && !h.carried && InDoor4(), Where(mo) .. "; " .. VState());
			Next();
		}
		// the brass door from the stair: locked for the night too
		ToHall(mo);
		if (St() && W(mo, (2496, 1460 + T))) Next();
		if (St() && W(mo, (2496, 1494 + T), 6)) { UseAt(mo, 90); Next(); }     // (as far as he gets: the door's 8 off)
		if (St() && Waited(4))
		{
			Check("theBrassDoorIsLockedFromTheStair", Said(LOCKED) && !BrassOpen(), Where(mo) .. "; " .. VState());
			Next();
		}
		if (St() && W(mo, (2496, 1460 + T))) Next();
		// 2. the winder once: 4.00, LINE 5 opens, N4 still runs, LINE 2 not yet
		ToWinder(mo);
		if (St() && Wind(mo, 240, "LINE 5 opens", "woundTo400LineFiveOpens"))
		{
			Check("at400BothLinesRun", BlindUp(D4X) && BlindUp(D5X) && BlindDown(D2X) && Lamps("AJR45", "AJR57") && LampIs(LAMP2, "AJR20") && InOffice(mo), VState());
			Next();
		}
		// 3. out through VIOLET's far side onto the bus
		ToNightWest(mo);
		if (St() && X(mo, (2400, 1296 + T)))
		{
			Check("outThroughVioletsFarSide", OnStrip(mo, D4X) && !h.carried && InDoor4(), Where(mo) .. "; " .. VState());
			Next();
		}
		// 4. VIOLET taken down from door 4 (the square's fight comes)
		if (St() && W(mo, (D4X, 1700 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(12))
		{
			Check("violetTakenOffDoorFour", h.carried == violet && !violet.frame && Lamps("AJR47", "AJR57"), VState());
			Next();
		}
		if (St() && Fight(15, amb15, "fightTwoCameWithViolet")) Next();
		// 5. through door 5 to the station with VIOLET
		if (St() && W(mo, (D5X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D5X, 1800 + T)))
		{
			Check("violetToTheStationByLineFive", InStation(mo) && h.carried == violet, Where(mo) .. "; " .. VState());
			Next();
		}
		// 6. VIOLET hung in the station's frame 131 (no fight yet)
		To131(mo);
		if (St() && Waited(10))
		{
			Check("violetHungInTheStationsFrame", violet.frame == F(F131) && !h.carried && Came3() == 0 && !md.fightThreeSet, VState());
			Next();
		}
		// 7. through VIOLET in frame 131 into the night room
		if (St() && X(mo, S(256, -60)))
		{
			Check("throughVioletAtTheStationIntoTheNightRoom", InNightRoom(mo) && mo.pos.x < 2560 && !h.carried, Where(mo) .. "; " .. VState());
			Next();
		}
		// 8, 9. the winder twice: 4.30 (LINE N4 shuts), 6.00 (LINE 2 opens)
		ToHall(mo);
		ToWinder(mo);
		if (St() && Wind(mo, 270, "LINE N4 shuts", "woundTo430LineN4Shuts")) Next();
		if (St() && Wind(mo, 360, "LINE 2 opens", "woundTo600LineTwoOpens"))
		{
			Check("at600LineTwoRuns", BlindDown(D4X) && BlindUp(D5X) && BlindUp(D2X) && Lamps("AJR40", "AJR57") && LampIs(LAMP2, "AJR27"), VState());
			Next();
		}
		// 10. out through GREEN's far side: into the property store, where GREEN hangs
		ToGreensFarSide(mo);
		if (St() && X(mo, (3100, 1520 + T)))
		{
			Check("throughGreensFarSideIntoTheStore", InStore(mo) && !h.carried && green.frame == F(F132), Where(mo) .. "; " .. VState());
			Next();
		}
		// 11. GREEN taken down from frame 132: the theatre's fight
		// (MODE 54: 6 nearer. Back from a supply he comes to it from the south, and at 2014 the frame is out of USE's reach)
		if (St() && W(mo, Thr(128, Ft() ? 2026 : 2020), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(10))
		{
			Check("greenTakenDownInTheStore", h.carried == green && !green.frame, VState());
			Next();
		}
		if (St() && Fight(13, amb13, "fightOneCameInTheTheatre")) Next();
		// 12. the store's bolt drawn from inside: its door opens for good
		if (St() && W(mo, Thr(128, 1730), 6)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(50))
		{
			Check("theStoreDoorOpensFromInside", StoreOpen() && h.carried == green, VState());
			Next();
		}
		// 13, 14. into the foyer with GREEN, back through LINE 2 to door 2
		ToLineTwo(mo);
		if (St() && X(mo, Thr(-224, 960)))
		{
			Check("backThroughLineTwoWithGreen", OnStrip(mo, D2X) && h.carried == green, Where(mo) .. "; " .. VState());
			Next();
		}
		// 15. through door 5 to the station with GREEN
		if (St() && W(mo, (D5X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D5X, 1800 + T)))
		{
			Check("greenToTheStationByLineFive", InStation(mo) && h.carried == green, Where(mo) .. "; " .. VState());
			Next();
		}
		// 16. the swap at frame 131: GREEN hung, VIOLET in hand: the station's fight
		To131(mo);
		if (St() && Waited(10))
		{
			Check("greenSwappedIntoTheStationsFrame", green.frame == F(F131) && h.carried == violet && !violet.frame, VState());
			Next();
		}
		if (St() && Fight(63, amb3, "fightThreeCameAtTheSwap")) Next();
		// 17. through GREEN in frame 131 into the line office with VIOLET; up into the night room; VIOLET into the brass frame
		if (St() && W(mo, S(256, 40), 6)) Next();
		if (St() && X(mo, S(256, -60)))
		{
			Check("throughGreenIntoTheOffice", InOffice(mo) && h.carried == violet, Where(mo) .. "; " .. VState());
			Next();
		}
		LastUp(mo);
	}

	// with VIOLET in hand from the office (or the hall): into the night room, VIOLET into the brass frame, out
	void LastUp(Actor mo)
	{
		if (St() && W(mo, (2760, 1500 + T))) Next();
		if (St() && W(mo, (2660, 1472 + T))) Next();
		if (St() && W(mo, (2560, 1456 + T))) Next();
		if (St() && W(mo, (2560, 1380 + T))) Next();
		if (St() && W(mo, (2700, 1296 + T))) Next();
		if (St() && W(mo, (2770, 1296 + T), 6)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(5))
		{
			Check("violetHungInTheBrassFrame", violet.frame && violet.frame.args[0] == HOME && !h.carried
				&& Said("The VIOLET door opens onto the room it hangs in.") && Said("That is the way out."), VState());
			Next();
		}
		Sweep(mo);
		if (St())
		{
			if (Ft() && md.mouthsHeld) Survivors("the way out still held");
			Done();
			exitTo = (2900, 1296 + T);
			exiting = true;                       // into the frame's mouth (ajar.zs ComeHome: levelExited)
			Next();
		}
	}
	// (MODE 54, the company left in) the way out held for what still lives THEN (map28depot.zs NightTick): once round to the
	// square, where what was far off is brought, by the office, GREEN in frame 131 and line 5, and back. In every other
	// mode, and with nobody left alive, every step of it passes in the same tic.
	bool sweepOn;
	void Survivors(string what)
	{
		string s = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (Map28Depot.LivesThen(a, th.when)) s = s .. Where(a) .. "; ";
		Info(String.Format("%s: alive THEN %d, to come %d, brought %d: %s", what, md.nightAlive, md.nightToCome, md.brought, s));
	}
	void Sweep(Actor mo)
	{
		if (St()) { sweepOn = Ft() && md.mouthsHeld; if (sweepOn) Survivors("the way out held"); Next(); }
		if (St() && (!sweepOn || W(mo, (2560, 1380 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2560, 1456 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2660, 1472 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2760, 1500 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2900, 1520 + T)))) Next();
		if (St() && (!sweepOn || X(mo, (3100, 1520 + T)))) Next();
		if (St() && (!sweepOn || W(mo, S(256, 90)))) Next();
		if (St() && (!sweepOn || W(mo, S(384, 90), 6))) Next();
		if (St() && (!sweepOn || X(mo, S(384, -60)))) { if (sweepOn) Survivors("in the square"); Next(); }
		if (St() && (!sweepOn || W(mo, (2300, 1560 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2100, 1420 + T)))) Next();
		if (St() && (!sweepOn || !md.mouthsHeld || Waited(400))) { if (sweepOn) Survivors("the square swept"); Next(); }
		if (St() && (!sweepOn || W(mo, (2300, 1560 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (D5X, 1700 + T), 6))) Next();
		if (St() && (!sweepOn || X(mo, (D5X, 1800 + T)))) Next();
		if (St() && (!sweepOn || W(mo, S(384, 90)))) Next();
		if (St() && (!sweepOn || W(mo, S(256, 90)))) Next();
		if (St() && (!sweepOn || W(mo, S(256, 40), 6))) Next();
		if (St() && (!sweepOn || X(mo, S(256, -60)))) Next();
		if (St() && (!sweepOn || W(mo, (2760, 1500 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2660, 1472 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2560, 1456 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2560, 1380 + T)))) Next();
		if (St() && (!sweepOn || W(mo, (2700, 1296 + T)))) Next();
	}

	// MODE 10: the last part's edges, from the lane
	Actor probe;
	void LastEdges(Actor mo)
	{
		if (St()) { LastFind(); Next(); }
		if (St() && W(mo, (2700, 2000 + T))) Next();
		if (St() && W(mo, (2700, 1800 + T))) Next();
		if (St() && W(mo, (2700, 1700 + T))) Next();
		// at 23.45 line 5's blind holds and speaks; line 2's too
		if (St() && W(mo, (D5X, 1700 + T), 6)) { Pose(mo, D5X, 1700 + T, 90); Next(); }     // (stopped dead: no slide past the door)
		if (St() && Run(mo, 90, 30, WALKKEY)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(4))
		{
			Check("lineFiveHoldsAtAQuarterToMidnight", OnStrip(mo, D5X) && BlindDown(D5X) && Said(LINE5) && Hour() == 1425, Where(mo) .. "; " .. VState());
			Next();
		}
		if (St() && W(mo, (D2X, 1700 + T), 6)) { Pose(mo, D2X, 1700 + T, 90); Next(); }
		if (St() && Run(mo, 90, 30, WALKKEY)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(4))
		{
			Check("lineTwoHoldsAtAQuarterToMidnight", OnStrip(mo, D2X) && BlindDown(D2X) && Said(LINE2) && Hour() == 1425, Where(mo) .. "; " .. VState());
			Next();
		}
		// into the night room through VIOLET; to the office, out through GREEN's far side at 23.45: the property store
		if (St() && W(mo, (D4X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D4X, 1800 + T))) { Check("edgesThroughViolet", InNightRoom(mo), Where(mo)); Next(); }
		ToHall(mo);
		if (St() && W(mo, (2660, 1472 + T))) Next();
		if (St() && W(mo, (2760, 1500 + T))) Next();
		ToGreensFarSide(mo);
		if (St() && X(mo, (3100, 1520 + T)))
		{
			Check("greensFarSideLeadsIntoTheStoreAt2345", InStore(mo) && Hour() == 1425 && !h.carried && green.frame == F(F132), Where(mo) .. "; " .. VState());
			Next();
		}
		// GREEN taken down at 23.45: the theatre's fight comes
		if (St() && W(mo, Thr(128, 2020), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(10)) { Check("greenTakenInTheStoreAt2345", h.carried == green && !green.frame, VState()); Next(); }
		if (St() && Fight(13, amb13, "fightOneComesWhenGreenIsFirstTaken")) Next();
		// (by script) the store's door from the foyer: bolted, and it says so
		if (St()) { Vector2 p = Thr(128, 1640); Pose(mo, p.x, p.y, 90); UseAt(mo, 90); Next(); }
		if (St() && Waited(4)) { Check("theStoreDoorIsBoltedFromTheFoyer", Said(BOLTED) && !StoreOpen() && InFoyer(mo), Where(mo) .. "; " .. VState()); Next(); }
		if (St() && Run(mo, 90, 30, WALKKEY)) { Check("theStoreDoorHoldsFromTheFoyer", !StoreOpen() && InFoyer(mo), Where(mo) .. "; " .. VState()); Next(); }
		// (by script) back in the store: USE from inside draws the bolt, for good
		if (St()) { Vector2 p = Thr(128, 1730); Pose(mo, p.x, p.y, 270); UseAt(mo, 270); Next(); }
		if (St() && Waited(50)) { Check("theStoreDoorOpensFromInside", StoreOpen() && InStore(mo), VState()); Next(); }
		// the theatre a dead end while LINE 2 does not run: its mouth holds him, and says why
		ToLineTwo(mo);
		if (St() && Run(mo, 270, 60, WALKKEY))
		{
			Check("lineTwoIsShutFromTheTheatre", InTheatre(mo) && mo.pos.y > 1856 + T - 64 && BlindDown(D2X) && h.carried == green
				&& md.line2Says >= 1 && Said("Line 2 is shut.") && Said("The stop's clock stands at 23.45."), Where(mo) .. String.Format("; said %d", md.line2Says) .. "; " .. VState());
			Next();
		}
		if (St() && W(mo, Thr(-224, 1100), 6)) { Check("outOfLineTwosMouthAgain", InFoyer(mo), Where(mo)); Next(); }
		// GREEN hung back in frame 132: the way back, through GREEN into the office
		if (St() && W(mo, Thr(-224, 1350))) Next();
		if (St() && W(mo, Thr(128, 1350))) Next();
		if (St() && W(mo, Thr(128, 1640))) Next();
		if (St() && W(mo, Thr(128, 1760))) { Check("theStoreDoorStaysOpen", StoreOpen(), VState()); Next(); }
		if (St() && W(mo, Thr(128, 2020), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(10)) { Check("greenHungBackInTheStoresFrame", green.frame == F(F132) && !h.carried, VState()); Next(); }
		if (St() && X(mo, Thr(128, 2140))) { Check("throughGreenFromTheStoreIntoTheOffice", InOffice(mo) && !h.carried, Where(mo) .. "; " .. VState()); Next(); }
		// the winder twice: 4.00, 4.30 (N4 shuts)
		ToWinder(mo);
		if (St() && Wind(mo, 240, "LINE 5 opens", "edgesWoundTo400")) Next();
		if (St() && Wind(mo, 270, "LINE N4 shuts", "woundTo430LineN4Shuts"))
		{
			Check("at430DoorFourIsShut", BlindDown(D4X) && BlindUp(D5X) && BlindDown(D2X) && Lamps("AJR40", "AJR57") && LampIs(LAMP2, "AJR20"), VState());
			Next();
		}
		// a monster at door 4's blind while it is down: from the bus side, and from VIOLET's far side
		if (St())
		{
			probe = Actor.Spawn("DoomImp", (D4X, 1700 + T, 0));
			probe.SetOrigin((D4X, 1700 + T, FloorAt((D4X, 1700 + T))), false);
			for (int k = 0; k < 24; k++) probe.TryMove(probe.pos.xy + (0, 4), 0);
			Check("aMonsterCannotPassDoorFoursBlind", probe.pos.y < 1732 + T, Where(probe));
			probe.Destroy();
			probe = Actor.Spawn("DoomImp", (2500, 1296 + T, 64));
			probe.SetOrigin((2500, 1296 + T, 64), false);
			for (int k = 0; k < 12; k++) probe.TryMove(probe.pos.xy - (8, 0), 0);
			Check("aMonsterCannotPassVioletsFarSideWhileItIsShut", InNightRoom(probe), Where(probe));
			probe.Destroy();
			Next();
		}
		// VIOLET's far side refuses at 4.30, and says why
		ToNightWest(mo);
		if (St() && Run(mo, 180, 50, WALKKEY))
		{
			Check("violetsFarSideRefusesAt430", InNightRoom(mo) && md.farSays >= 1 && Said("Line N4 is shut.") && Said("The stop's clock stands at 4.30."),
				Where(mo) .. String.Format("; far side said %d", md.farSays) .. "; " .. VState());
			Next();
		}
		// (by script) door 4 from the bus side at 4.30: neither walked through nor taken
		if (St()) { Pose(mo, D4X, 1700 + T, 90); Next(); }
		if (St() && Run(mo, 90, 30, WALKKEY)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(4))
		{
			Check("doorFourAt430FromTheBus", OnStrip(mo, D4X) && InDoor4() && !h.carried, Where(mo) .. "; " .. VState());
			Pose(mo, 2520, 1296 + T, 90);
			Next();
		}
		// round the clock: 6.00 (LINE 2 opens), 22.30 (LINE 2 shuts), 23.10 (LINE 5 shuts), 23.30 (N4 opens); the far side
		// lets him through; back in
		ToHall(mo);
		ToWinder(mo);
		if (St() && Wind(mo, 360, "LINE 2 opens", "woundTo600"))
		{
			Check("at600LineTwoRuns", BlindDown(D4X) && BlindUp(D5X) && BlindUp(D2X) && Lamps("AJR40", "AJR57") && LampIs(LAMP2, "AJR27"), VState());
			Next();
		}
		if (St() && Wind(mo, 1350, "LINE 2 shuts", "woundTo2230"))
		{
			Check("at2230LineTwoShuts", BlindDown(D4X) && BlindUp(D5X) && BlindDown(D2X) && LampIs(LAMP2, "AJR20"), VState());
			Next();
		}
		if (St() && Wind(mo, 1390, "LINE 5 shuts", "woundTo2310")) Next();
		if (St() && Wind(mo, 1410, "LINE N4 opens", "woundTo2330"))
		{
			Check("at2330DoorFourRunsAlone", BlindUp(D4X) && BlindDown(D5X) && BlindDown(D2X) && Lamps("AJR45", "AJR50"), VState());
			Next();
		}
		ToNightWest(mo);
		if (St() && X(mo, (2400, 1296 + T))) { Check("violetsFarSideLetsHimThroughAt2330", OnStrip(mo, D4X), Where(mo)); Next(); }
		if (St() && W(mo, (D4X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D4X, 1800 + T))) { Check("backInThroughViolet", InNightRoom(mo), Where(mo)); Next(); }
		ToHall(mo);
		ToWinder(mo);
		if (St() && Wind(mo, 240, "LINE 5 opens", "woundRoundTo400")) Next();
		ToNightWest(mo);
		if (St() && X(mo, (2400, 1296 + T))) { Check("violetsFarSideLetsHimThroughAt400", OnStrip(mo, D4X), Where(mo)); Next(); }
		// VIOLET taken off door 4 (fight 2 comes now: VIOLET first taken), tried at every blind, door 2's included
		if (St() && W(mo, (D4X, 1700 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(12)) { Check("violetTakenOffTheBus", h.carried == violet && !violet.frame && Lamps("AJR47", "AJR57"), VState()); Next(); }
		if (St() && Blinds(mo, violet, "noBlindTakesViolet")) Next();
		if (St() && Fight(15, amb15, "fightTwoComesWhenVioletIsFirstTaken")) Next();
		if (St()) { Pose(mo, D2X, 1700 + T, 90); Next(); }
		if (St() && Run(mo, 90, 30, WALKKEY)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(4)) { Check("lineTwoHoldsVioletAt400", OnStrip(mo, D2X) && BlindDown(D2X) && Said(LINE2) && h.carried == violet, Where(mo) .. "; " .. VState()); Next(); }
		// to the station; nothing there takes VIOLET but frame 131, which takes it in the half hour (no fight yet)
		if (St() && W(mo, (D5X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D5X, 1800 + T))) { Check("violetToTheStation", InStation(mo) && h.carried == violet, Where(mo)); Next(); }
		if (St() && StationUses(mo, violet, "nothingAtTheStationTakesViolet")) Next();
		if (St()) { Vector2 p = S(256, 40); Pose(mo, p.x, p.y, 270); UseAt(mo, 270); Next(); }
		if (St() && Waited(10))
		{
			Check("theStationsFrameTakesVioletInTheHalfHour", violet.frame == F(F131) && !h.carried && Hour() == 240 && Came3() == 0 && !md.fightThreeSet, VState());
			Next();
		}
		// taken out of it again: the station's fight comes (VIOLET first taken out of frame 131); hung again
		if (St()) { UseAt(mo, 270); Next(); }
		if (St() && Waited(10)) { Check("violetTakenOutOfTheStationsFrame", h.carried == violet && !violet.frame, VState()); Next(); }
		if (St() && Fight(63, amb3, "fightThreeComesWhenVioletIsFirstTakenOutOfFrame131")) Next();
		if (St()) { UseAt(mo, 270); Next(); }
		if (St() && Waited(10)) { Check("violetHungAgainInTheStationsFrame", violet.frame == F(F131) && !h.carried, VState()); Next(); }
		// through VIOLET there into the night room; the winder: 4.30, 6.00
		if (St() && X(mo, S(256, -60))) { Check("edgesThroughVioletAtTheStation", InNightRoom(mo) && !h.carried, Where(mo)); Next(); }
		ToHall(mo);
		ToWinder(mo);
		if (St() && Wind(mo, 270, "LINE N4 shuts", "edgesWoundTo430")) Next();
		if (St() && Wind(mo, 360, "LINE 2 opens", "edgesWoundTo600")) Next();
		// GREEN again (the theatre's fight does not come again), out through the open store, LINE 2 to door 2 at 6.00
		ToGreensFarSide(mo);
		if (St() && X(mo, (3100, 1520 + T))) { Check("greensFarSideLeadsIntoTheStoreAt600", InStore(mo), Where(mo)); Next(); }
		if (St() && W(mo, Thr(128, 2020), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(10)) { Check("greenTakenAgain", h.carried == green && !green.frame, VState()); Next(); }
		ToLineTwo(mo);
		if (St() && X(mo, Thr(-224, 960))) { Check("lineTwoRunsAt600", OnStrip(mo, D2X) && h.carried == green, Where(mo) .. "; " .. VState()); Next(); }
		if (St() && Blinds(mo, green, "noBlindTakesGreen")) Next();
		if (St() && W(mo, (D5X, 1700 + T), 6)) Next();
		if (St() && X(mo, (D5X, 1800 + T))) { Check("greenToTheStation", InStation(mo) && h.carried == green, Where(mo)); Next(); }
		if (St() && StationUses(mo, green, "nothingAtTheStationTakesGreen")) Next();
		// with GREEN through VIOLET in frame 131 into the night room: the brass frame takes GREEN (any door, since
		// 2026-12-10) and no way out is made; GREEN taken down again. (VIOLET is never swapped in for it here: VIOLET comes
		// inside only through GREEN hung outside; tools/puzzle28.py LastPart, BRASS_ANY)
		if (St()) { Vector2 p = S(256, 60); Pose(mo, p.x, p.y, 270); Next(); }
		if (St() && X(mo, S(256, -60))) { Check("greenThroughVioletAtTheStation", InNightRoom(mo) && h.carried == green, Where(mo)); Next(); }
		if (St() && W(mo, (2700, 1296 + T))) Next();
		if (St() && W(mo, (2770, 1296 + T), 6)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(4))
		{
			Check("theBrassFrameTakesGreenNoWayOut", F(HOME).door == green && !h.carried && !h.wayOutBuilt, VState());
			Next();
		}
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(4))
		{
			Check("greenTakenDownFromTheBrassFrame", h.carried == green && !F(HOME).door && !h.wayOutBuilt, VState());
			Next();
		}
		// out through VIOLET's far side: to the station, where VIOLET hangs (the far side's guard is door 4's alone)
		if (St() && W(mo, (2520, 1296 + T), 6)) Next();
		if (St() && X(mo, (2400, 1296 + T))) { Check("violetsFarSideLeadsToTheStation", InStation(mo) && h.carried == green, Where(mo)); Next(); }
		// the swap at frame 131; no fight comes again; through GREEN with VIOLET, out
		if (St() && W(mo, S(256, 40), 6)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(200))
		{
			Check("theSwapAtTheStationsFrame", green.frame == F(F131) && h.carried == violet, VState());
			Check("eachFightComesOnce", Came(13) == amb13 && Came(15) == amb15 && Came3() == amb3 && Waiting(13) == 0 && Waiting(15) == 0 && Waiting(63) == 0, VState());
			Next();
		}
		if (St() && X(mo, S(256, -60))) { Check("edgesThroughGreenIntoTheOffice", InOffice(mo) && h.carried == violet, Where(mo)); Next(); }
		LastUp(mo);
	}

	// === MODE=14: the door left for the morning (2026-12-20; map28depot.zs LeftForMorning) ============================
	// The line "In the morning a door is found here.\nYou left it. It all begins with that." comes once, the first time he stands in the lane with
	// the clocked door on the yard's stand, and never else: not when he leans it there, nor when he takes it back, nor
	// in the lane with the door elsewhere. First the lane with the clocked door hung in 125 (by script) and the stand
	// empty: nothing said; then (posed back in the yard, as the wicket is one way) the door taken out of 125, leaned on
	// the stand, taken back, leaned again, walked to the wicket: nothing said on the way; through it into the lane: said,
	// once; a walk along the lane and back: still once.
	bool InLaneThen(Actor mo) { return TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 1536, 1920 + T, 2816, 2176 + T); }
	string Left() { return String.Format("said %d time(s) (at %d), stand holds %s, carried %s, last said: %s", md.leftSays, md.leftSaidAt,
		stand.door ? stand.door.Label() : "nothing", Carried(), h.said); }
	int laneAt;
	void Left14(Actor mo)
	{
		if (St() && Waited(2))
		{
			Start(mo);
			ClearIn(AjarThen.T_THEN, 1600, 2272 + T, 2688, 3216 + T);
			HangIn(mo, clocked, 125);                     // the door elsewhere: in the FITTERS bay THEN
			h.carried = null;
			Pose(mo, 2272, 2688 + T, 270);
			Check("leftNotAtTheStart", md.leftSays == 0 && !md.leftSaid && !stand.door && clocked.frame == F(125), Left());
			Next();
		}
		// the lane with the stand empty
		if (St() && W(mo, (2272, 2474 + T))) Next();
		if (St() && W(mo, (2640, 2424 + T))) Next();
		if (St() && W(mo, (2640, 2296 + T), 6)) Next();
		if (St() && W(mo, (2640, 2124 + T), 8)) { laneAt = tic; Next(); }
		if (St() && Waited(35))
		{
			Check("leftNotSaidWithTheStandEmpty", InLaneThen(mo) && md.leftSays == 0 && !Said("You left it."), Where(mo) .. "; " .. Left());
			// back in the yard (posed: the wicket is one way), the door out of 125 into his hands
			laneAt = 0;
			Pose(mo, 2432, 2688 + T, 90);
			TakeDown(mo, 125);
			Check("leftDoorBackInHand", h.carried == clocked && !clocked.frame, Doors());
			Next();
		}
		// leaned on the stand, taken back, leaned again: nothing said of the morning
		if (St() && Waited(5)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(5))
		{
			Check("leftNotSaidWhenLeaned", stand.door == clocked && !h.carried && Said("There it opens nothing.") && md.leftSays == 0, Left());
			UseAt(mo, 90);
			Next();
		}
		if (St() && Waited(5))
		{
			Check("leftNotSaidWhenTakenBack", !stand.door && h.carried == clocked && md.leftSays == 0, Left());
			UseAt(mo, 90);
			Next();
		}
		if (St() && Waited(5)) { Check("leftLeanedAgain", stand.door == clocked && !h.carried && md.leftSays == 0, Left()); Next(); }
		// to the wicket: nothing said on the way, nor at its guard line
		if (St() && W(mo, (2272, 2688 + T))) Next();
		if (St() && W(mo, (2272, 2474 + T))) Next();
		if (St() && W(mo, (2640, 2424 + T))) Next();
		if (St() && W(mo, (2640, 2296 + T), 6))
		{
			Check("leftNotSaidBeforeTheWicket", !InLaneThen(mo) && md.leftSays == 0 && !Said("You left it."), Where(mo) .. "; " .. Left());
			Next();
		}
		// through it: said at once, the first tic he stands in the lane
		if (St())
		{
			if (InLaneThen(mo) && !laneAt) laneAt = tic;
			if (!InLaneThen(mo)) laneAt = 0;
			if (W(mo, (2640, 2124 + T), 8)) Next();
		}
		if (St() && Waited(3))
		{
			Check("leftSaidInTheLane", InLaneThen(mo) && md.leftSays == 1 && Said("In the morning a door is found here.\nYou left it.")
				&& stand.door == clocked && !h.carried, Where(mo) .. "; " .. Left());
			Check("leftSaidAtTheFirstStepIntoTheLane", laneAt > 0 && md.leftSaidAt > 0 && abs((md.leftSaidAt - level.maptime) - (laneAt - tic)) <= 2,
				String.Format("in the lane from test tic %d, now %d; said at maptime %d, now %d", laneAt, tic, md.leftSaidAt, level.maptime));
			Next();
		}
		// along the lane and back: once
		if (St() && W(mo, (2112, 2000 + T))) Next();
		if (St() && W(mo, (2640, 2100 + T))) Next();
		if (St() && Waited(35))
		{
			Check("leftSaidOnce", md.leftSays == 1 && stand.door == clocked, Left());
			Done();
			Next();
		}
	}

	// === MODE=10: the edges =======================================================================================
	// the yard's runs: from (x, y) THEN, running `ang` (the gate, the walls, the buses)
	static const double RUNS[] = {
		2368, 2324, 270,      // the bus gate
		1712, 2364, 180,      // the west wall
		1720, 2674, 135,
		1800, 2684, 90,       // the north wall
		2440, 2688, 90,       // the stand's rail, the north wall
		2650, 2474, 0,        // the east wall
		1800, 2314, 270,      // the south wall, west of the far side
		2500, 2314, 270,      // the south wall by the gate's lever
		1880, 2424, 90,       // bus A from the south
		1880, 2634, 270,      // bus A from the north
		2460, 2484, 90,       // bus B from the south
		2160, 2584, 180,      // bus A from its east end
		2240, 2584, 0         // bus B from its west end
	};
	// the shop THEN: where every USE is tried (x, y, the way he faces), with a door in hand
	static const double SHOP_USES[] = {
		1640, 2914, 270,  1720, 2914, 270,  1800, 2914, 270,  1960, 2914, 270,  2050, 2964, 270,  2140, 2904, 270,
		1640, 3174, 90,   1720, 3174, 90,   1800, 3174, 90,   1904, 3184, 90,   2000, 3174, 90,   2090, 3174, 90,
		1700, 2924, 180,  1700, 3024, 180,  1700, 3164, 180,  2100, 2924, 0,    2100, 3024, 0,    2140, 3184, 0,
		1720, 3040, 0,    1990, 3040, 180,  1856, 3104, 270,  1856, 2984, 90,   2040, 2964, 270,  1950, 3154, 45,
		// (the leaf store, 2026-12-10) J, PINK's far side, YELLOW's place, the window (not the chain: StoreEdges pulls it)
		2128, 2944, 0,    2088, 2904, 270,  2096, 3136, 0,    2000, 2960, 0
	};
	int ri, usei, usesFailed, runFails;
	string usesSaid, runSaid;
	void Edges(Actor mo)
	{
		if (St() && Waited(2)) { Start(mo); Next(); }
		// --- the drop: off it with the door; it cannot be climbed
		if (St() && W(mo, (1530, 3520 + T))) Next();
		if (St()) { Pose(mo, 1470, 3520 + T, 180); Next(); }
		if (St() && Run(mo, 180, 60))
		{
			Check("theDropCannotBeClimbed", mo.pos.x >= 1440 + 15 && abs(mo.pos.z - BL) < 1, Where(mo));
			Next();
		}
		// --- the squeeze stair: the door refused at both ends
		if (St()) { Pose(mo, 1480, 3432 + T, 180); Next(); }
		if (St() && Run(mo, 180, 60, WALKKEY))
		{
			Check("squeezeRefusesTheDoorBelow", mo.pos.x >= 1440 + 15 && h.carried == clocked && md.squeezeSays >= 1, Where(mo) .. String.Format("; said %d", md.squeezeSays));
			Next();
		}
		if (St()) { Pose(mo, 1208, 3520 + T, 270); Next(); }
		if (St() && Run(mo, 270, 60, WALKKEY))
		{
			Check("squeezeRefusesTheDoorAbove", mo.pos.y >= 3472 + T + 15 && h.carried == clocked, Where(mo));
			Next();
		}
		// --- with empty hands (the door hung in 106 by script) up the stair, and down the drop again
		if (St()) { HangIn(mo, clocked, 106); h.carried = null; Pose(mo, 1480, 3432 + T, 180); Next(); }
		if (St() && W(mo, (1400, 3432 + T))) Next();
		if (St() && W(mo, (1208, 3432 + T))) Next();
		if (St() && W(mo, (1208, 3524 + T)))
		{
			Check("upTheSqueezeStairEmptyHanded", abs(mo.pos.z - (-128)) < 1 && mo.pos.y > 3472 + T, Where(mo));
			Next();
		}
		if (St() && W(mo, (1530, 3520 + T))) Next();
		if (St() && Waited(25))
		{
			TakeDown(mo, 106);
			Check("theDoorBackInHand", h.carried == clocked && abs(mo.pos.z - BL) < 1, Where(mo) .. "; " .. Doors());
			Next();
		}
		// --- the shelter by LINE N4, up on arrival: a secret
		if (St() && W(mo, (2200, 3568 + T), 6)) Next();
		if (St() && X(mo, (2400, 3568 + T))) Next();
		if (St() && W(mo, (2650, 3024 + T), 8))
		{
			Check("theShelterByLineN4", InBox(mo, 2560, 2912 + T, 2816, 3136 + T) && level.found_secrets == secrets0 + 1,
				Where(mo) .. String.Format("; secrets %d of %d (%d at the start)", level.found_secrets, level.total_secrets, secrets0));
			Next();
		}
		if (St() && X(mo, (2400, 3024 + T)))
		{
			Check("backFromTheShelter", InBox(mo, 2160, 3524 + T, 2330, 3616 + T), Where(mo));
			Next();
		}
		// --- the winder: 4.30 (LINE N4 down), 5.00 (FITTERS up); the switch at 5.00 (NOW LINE 4 shuts)
		if (St() && W(mo, (2200, 3456 + T), 6)) { winds0 = nh.winds; UseAt(mo, 0); Next(); }
		if (St() && Waited(105))
		{
			Check("lineN4DownAfter430", clock.minute == 270 && Down(LINEN4, T) && Down(FITTERS, T) && Down(LINE4, T), Lines());
			UseAt(mo, 0);
			Next();
		}
		if (St() && Waited(105))
		{
			Check("theBayUpAt500", clock.minute == 300 && Up(FITTERS, T) && Down(LINE4, T) && Down(LINEN4, T) && nh.winds == winds0 + 2, Lines());
			Next();
		}
		if (St() && W(mo, (2200, 3488 + T), 6)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(105))
		{
			Check("stoppedAt500Line4ShutsNow", !clock.going && nh.HourNow(clock) == 300 && Down(LINE4, 0) && Up(FITTERS, 0) && Down(LINEN4, 0) && Up(FITTERS, T), Lines());
			Next();
		}
		// --- the shop's door from the back lane
		if (St() && W(mo, (1904, 3264 + T), 6)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(3))
		{
			Check("shopDoorLockedFromTheLane", Said("Locked for the night.") && h.carried == clocked, "said " .. h.said);
			Next();
		}
		// --- through 125 to NOW, down, the ruin (NOW's company cleared by script), into 106, through to the shop
		if (St() && W(mo, (2216, 3376 + T), 6)) Next();
		if (St() && W(mo, (2234, 3376 + T), 4)) { UseAt(mo, 0); Next(); }
		if (St() && Waited(3))
		{
			// (the leaf store, 2026-12-10: the bay is the clocked door's alone since; YELLOW and PINK are refused there below)
			Check("theBayTakesTheClockedDoor", clocked.frame == F(125) && Dest(125) == 105 && !h.carried, Doors());
			Next();
		}
		if (St() && X(mo, (2400, 3376 + T)))
		{
			Clear(AjarThen.T_NOW);
			Info("script: NOW's company and the lodger cleared (the edges, not the fight)");
			Next();
		}
		if (St() && W(mo, (2216, 3376), 6)) { UseAt(mo, 0); Next(); }
		if (St() && W(mo, (2000, 3324))) Next();
		if (St() && W(mo, (1900, 3264))) Next();
		if (St() && W(mo, (2000, 3124))) Next();
		if (St() && W(mo, (1990, 2984))) Next();
		if (St() && W(mo, (1888, 2936), 4)) { UseAt(mo, 270); Next(); }
		if (St() && X(mo, (1888, 2724))) Next();
		// --- in the shop: its door from inside; the clocked door taken down; every USE with it in hand
		if (St() && W(mo, (2000, 2964 + T))) Next();
		if (St() && W(mo, (2000, 3124 + T))) Next();
		if (St() && W(mo, (1904, 3174 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(3))
		{
			Check("shopDoorLockedFromInside", Said("Locked for the night.") && !h.carried, "said " .. h.said);
			Next();
		}
		if (St() && W(mo, (2000, 3124 + T))) Next();
		if (St() && W(mo, (1990, 2984 + T))) Next();
		if (St() && W(mo, (1888, 2936 + T), 4)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(3))
		{
			Check("clockedDownIn126", h.carried == clocked && !Dest(126), Doors());
			usei = 0; usesFailed = 0; usesSaid = "";
			Next();
		}
		if (St() && ShopUses(mo, clocked)) Next();
		if (St())
		{
			Check("inTheShopNothingButFTakesTheClockedDoor", usesFailed == 0 && h.carried == clocked && !Dest(126) && !yellow.frame, String.Format("%d of %d USEs lost it; %s", usesFailed, SHOP_USES.Size() / 3, usesSaid));
			Pose(mo, 1888, 2936 + T, 270);
			UseAt(mo, 270);                       // the clocked door back into 126
			Next();
		}
		StoreEdges(mo);
		if (St())
		{
			Check("yellowTakenInTheStore", h.carried == yellow && clocked.frame == F(126), Doors());
			usei = 0; usesFailed = 0; usesSaid = "";
			Next();
		}
		if (St() && ShopUses(mo, yellow)) Next();
		if (St())
		{
			Check("inTheShopNothingButFTakesYellow", usesFailed == 0 && h.carried == yellow, String.Format("%d of %d USEs lost it; %s", usesFailed, SHOP_USES.Size() / 3, usesSaid));
			Pose(mo, 1888, 2936 + T, 270);
			UseAt(mo, 270);                       // swapped: YELLOW into 126, the clocked door to hand
			Next();
		}
		if (St() && Waited(3))
		{
			Check("yellowIn126OpensTheYard", yellow.frame == F(126) && h.carried == clocked && Dest(126) == 224, Doors());
			Next();
		}
		if (St() && X(mo, (1888, 2724 + T)))
		{
			Check("inTheYard", InBox(mo, 2120, 2204 + T, 2232, 2364 + T), Where(mo));
			Next();
		}
		// --- the bus gate's lever
		if (St() && W(mo, (2464, 2316 + T), 6)) { UseAt(mo, 270); Next(); }
		if (St() && Waited(3))
		{
			// (the leaf a floor since task depot-fence: shut, its top at the fence's 144)
			Check("theGateLeverRefuses", Said("Locked for the night.") && FloorAt((2368, 2184 + T)) >= 143, "said " .. h.said .. String.Format("; the leaf's top %.0f", FloorAt((2368, 2184 + T))));
			Next();
		}
		// --- the wicket with a door in hand
		if (St()) { Pose(mo, 2640, 2324 + T, 270); Next(); }
		if (St() && Run(mo, 270, 60, WALKKEY))
		{
			Check("theWicketRefusesADoor", mo.pos.y >= 2272 + T + 15 && h.carried == clocked, Where(mo) .. String.Format("; squeeze words %d", md.squeezeSays));
			Next();
		}
		// --- the stand: the clocked door on it, back, YELLOW too; it opens nothing
		if (St() && W(mo, (2272, 2474 + T))) Next();
		if (St() && W(mo, (2272, 2688 + T))) Next();
		if (St() && W(mo, (2432, 2688 + T), 6)) { UseAt(mo, 90); Next(); }
		if (St() && Waited(3))
		{
			Check("standTakesTheClockedDoor", stand.door == clocked && !h.carried && Said("There it opens nothing.") && !clocked.frame, Doors());
			UseAt(mo, 90);
			Next();
		}
		if (St() && Waited(3))
		{
			Check("standGivesItBack", !stand.door && h.carried == clocked, Doors());
			UseAt(mo, 90);                        // on the stand again
			Next();
		}
		if (St() && Waited(3))
		{
			TakeDown(mo, 126);                    // (script: YELLOW from 126, from the yard)
			Check("yellowInHand", h.carried == yellow && stand.door == clocked && !Dest(126), Doors());
			UseAt(mo, 90);
			Next();
		}
		if (St() && Waited(3))
		{
			Check("standTakesYellowToo", stand.door == yellow && h.carried == clocked && !Dest(105) && !Dest(125) && !Dest(106) && !Dest(126)
				&& !L(204).getPortalDestination() && !L(224).getPortalDestination(), Doors());
			UseAt(mo, 90);                        // the clocked door on it again, YELLOW in hand
			Next();
		}
		// --- (the leaf store, 2026-12-10) the FITTERS bay refuses YELLOW and PINK THEN (by script, from the yard): it is the
		// clocked door's alone since, as the porters' bay (the model, tools/puzzle28.py S7: with the store and a plain bay,
		// PINK through the bay into the store and YELLOW into the bay for PINK left the clocked door in F). Until then
		// here: yellowIn125OpensTheYard, outOf125IntoTheBackLane, backIntoTheYardNothingLost
		if (St() && Waited(3))
		{
			h.said = "";
			HangIn(mo, yellow, 125);
			bool y = h.carried == yellow && !yellow.frame && !F(125).door && Said("This frame takes only the clocked door.");
			string ys = h.said;
			h.said = "";
			AjarDoor p = TakeDown(mo, PINK_J);
			h.UseFrame(F(125), mo);
			bool pk = p == pink && h.carried == pink && !pink.frame && !F(125).door && Said("This frame takes only the clocked door.");
			h.UseFrame(F(PINK_J), mo);                 // PINK back into J
			h.carried = yellow;
			Check("theBayRefusesYellowAndPink", y && pk && pink.frame == F(PINK_J) && stand.door == clocked && !Dest(125),
				String.Format("YELLOW: %s; PINK: %s; %s", ys, h.said, Store()));
			Next();
		}
		// --- YELLOW in 106 NOW (by script): the choked recess only, and out of it again
		if (St())
		{
			HangIn(mo, yellow, 106);
			h.carried = null;
			Check("yellowIn106OpensTheChokedRecess", yellow.frame == F(106) && Dest(106) == 204 && !Dest(126), Doors());
			Pose(mo, 1888, 2954, 270);
			Next();
		}
		if (St() && X(mo, (1888, 2724)))
		{
			Check("inTheChokedRecess", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 2112, 2204, 2240, 2368), Where(mo));
			Next();
		}
		if (St() && Waited(20) && X(mo, (2176, 2124)))
		{
			Check("outOfTheChokedRecess", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 1800, 2814, 1980, 3024), Where(mo));
			TakeDown(mo, 106);
			h.carried = null;
			// (the leaf store, 2026-12-10) PINK in 106 NOW (by script, from J): its far side NOW, the choked pocket, only
			TakeDown(mo, PINK_J);
			h.UseFrame(F(106), mo);
			h.carried = null;
			Check("pinkIn106OpensThePocket", pink.frame == F(106) && Dest(106) == 206 && !Dest(126) && !Dest(PINK_J), Store());
			Pose(mo, 1888, 2954, 270);
			Next();
		}
		if (St() && X(mo, (1888, 2724))) Next();
		if (St() && W(mo, (2088, 2904)))
		{
			Check("inThePinkPocketNow", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 2048, 2880, 2128, 2928), Where(mo));
			Next();
		}
		if (St() && Run(mo, 90, 40, WALKKEY))
		{
			Check("thePocketIsShut", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 2048, 2880, 2128, 2928), Where(mo));
			Next();
		}
		if (St() && X(mo, (2088, 2700)))
		{
			Check("outOfThePocket", TimeOf(mo) == AjarThen.T_NOW && InBox(mo, 1800, 2814, 1980, 3024), Where(mo));
			TakeDown(mo, 106);
			h.UseFrame(F(PINK_J), mo);                 // PINK back into J (script)
			h.carried = null;
			Pose(mo, 2272, 2474 + T, 90);
			ri = 0; runFails = 0; runSaid = "";
			Next();
		}
		// --- the yard shut: runs at the gate, the walls, the buses (empty hands)
		if (St() && YardRuns(mo)) Next();
		// --- the wicket held while anything lives in the shop or the yard THEN
		if (St())
		{
			Check("theSecondCompanyOnce", Came(14) == amb14 && Waiting(14) == 0, String.Format("%d came of %d", Came(14), amb14));
			imp = Actor.Spawn("DoomImp", (1700, 3024 + T, FloorAt((1700, 3024 + T))));
			Next();
		}
		if (St() && Waited(10))
		{
			Check("heldWhileAMonsterLivesInTheShop", imp && md.held && md.alive == 1, String.Format("held %d, alive %d", md.held, md.alive));
			if (imp) imp.DamageMobj(null, null, 100000, 'None', DMG_FORCED);
			Next();
		}
		if (St() && Waited(10))
		{
			Check("letGoOnceItIsDead", !md.held && md.alive == 0, String.Format("held %d, alive %d", md.held, md.alive));
			imp = Actor.Spawn("DoomImp", (1720, 2344 + T, FloorAt((1720, 2344 + T))));
			Next();
		}
		if (St() && Waited(10)) { Pose(mo, 2640, 2324 + T, 270); h.said = ""; Next(); }
		if (St() && Run(mo, 270, 70, WALKKEY))
		{
			Check("theWicketRefusesWhileItLives", md.held && mo.pos.y >= 2240 + T + 15 && md.refusals >= 1 && Said("Something of another time is still alive here."),
				Where(mo) .. String.Format("; held %d, alive %d, refusals %d; said %s", md.held, md.alive, md.refusals, h.said));
			UseAt(mo, 270);
			Next();
		}
		if (St() && Waited(3))
		{
			Check("theWicketSaysSoOnUse", Said("Something of another time is still alive here.") && md.refusals >= 2, "said " .. h.said);
			if (imp) imp.DamageMobj(null, null, 100000, 'None', DMG_FORCED);
			Next();
		}
		if (St() && Waited(10) && W(mo, (2640, 2124 + T), 8))
		{
			Check("throughOnceItIsDead", !md.held && InBox(mo, 2560, 1920 + T, 2720, 2176 + T), Where(mo));
			Next();
		}
		LastEdges(mo);
	}
	bool Shut(double x, double y) { return CeilAt((x, y + T)) - FloorAt((x, y + T)) <= 1; }

	// every USE of SHOP_USES with the door d in hand: it stays in hand (one every 3 tics, a pose apart)
	bool ShopUses(Actor mo, AjarDoor d)
	{
		if (usei >= SHOP_USES.Size()) return true;
		if ((tic - stepAt) % 3 != 1) return false;
		Pose(mo, SHOP_USES[usei], SHOP_USES[usei + 1] + T, SHOP_USES[usei + 2]);
		UseAt(mo, SHOP_USES[usei + 2]);
		if (h.carried != d || d.frame || stand.door == d)
		{
			usesFailed++;
			usesSaid = usesSaid .. String.Format("[%.0f,%.0f,%.0f: %s] ", SHOP_USES[usei], SHOP_USES[usei + 1], SHOP_USES[usei + 2], Doors());
			if (d.frame) TakeDown(mo, d.frame.args[0]);
			if (h.carried != d) { d.carried = true; d.Hide(); h.carried = d; }
		}
		usei += 3;
		return false;
	}

	// RUNS, each 50 tics at a run: he stays in the yard (or the gate's passage, under its leaf)
	bool YardRuns(Actor mo)
	{
		int k = ri * 3;
		if (k >= RUNS.Size())
		{
			Check("theYardCannotBeLeftButByTheWicket", runFails == 0, String.Format("%d of %d runs got out: %s", runFails, RUNS.Size() / 3, runSaid));
			return true;
		}
		int at = (tic - stepAt) - ri * 52;
		if (at == 0) Pose(mo, RUNS[k], RUNS[k + 1] + T, RUNS[k + 2]);
		else if (at < 51) { mo.angle = RUNS[k + 2]; Keys(RUNKEY); }
		else
		{
			Keys();
			bool ok = TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 1664, 2192 + T, 2688, 2720 + T);
			if (!ok) runFails++;
			runSaid = runSaid .. String.Format("[run %d: %.0f,%.0f%s] ", ri, mo.pos.x, mo.pos.y - T, ok ? "" : " OUT");
			ri++;
		}
		return false;
	}

	// === MODE=11: views ==============================================================================================
	void View(Actor mo, string what, Vector2 p, double ang, double pitch = 0)
	{
		Pose(mo, p.x, p.y, ang, pitch);
		Info(String.Format("view %d: %s", viewN++, what));
	}
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			mo.player.cheats |= CF_NOTARGET;
			Clear(AjarThen.T_SIDE);
			ClearIn(AjarThen.T_NOW, 1440, 2874, 2250, 3624);     // NOW's back lane and ruin: the views are of the place
			TakeDown(mo, 141);
			still.Update();
			View(mo, "THEN, the low road's lower end: the drop into the back lane", (1250, 3520 + T), 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the back lane: the drop and the squeeze stair beside it", (1640, 3464 + T), 170);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the works halt at 23.45: LINE 4 down, FITTERS down, the clock, LINE N4 up", (1860, 3424 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the clock close: its winder and its stop switch, the plates", (2120, 3444 + T), 0, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the works halt at a quarter to noon: LINE 4 up, FITTERS up (105), LINE N4 down", (1860, 3424), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the back lane toward the ruin's breach", (2150, 3474), 215);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the shop locked for the night, from F: the benches, the partition's window, the store behind it", (1888, 2924 + T), 70);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the shop: F in its south wall", (1900, 3174 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the shop: the partition, the shutter down (LEAF STORE), the window", (1960, 3114 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the ruin from the breach: open to the sky, F", (1888, 3209), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, LINE 4's stop, shut for the night: its way on locked", (2600, 3392 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the den behind LINE 4", (2600, 3392), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the night shelter (a secret): shelves, the bench", (2600, 3024 + T), 10);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the shelter forty years on", (2600, 3024), 10);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the yard at night from YELLOW's far side", (2176, 2314 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the pocket behind bus B: the stand, empty", (2260, 2688 + T), 0);
		if (Seg(69)) {}
		if (At())
		{
			nh.UseStand(stand, mo);
			h.carried = null;
			View(mo, "THEN, the stand with the clocked door on it", (2290, 2688 + T), 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the yard's south wall: the bus gate down, its lever, the wicket", (2380, 2504 + T), 300);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the yard's west end: bus A, the lamps", (2250, 2424 + T), 160);
		if (Seg(69)) {}
		if (At()) { md.leftSaid = true; View(mo, "THEN, the lane: the step down under the DEPOT porch", (2560, 2024 + T), 45); }   // (the morning's line, 2026-12-20, not over the lane's pictures: MODE 14 is its test)
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the lane west: the square's lamps far off", (2560, 2048 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the choked recess behind YELLOW's far side", (2176, 2286), 90);
		if (Seg(69)) {}
		// (the second version: the places dressed, THEN and NOW from the same spots)
		if (At()) View(mo, "THEN, the back lane from the drop's landing, east: the bench, the barrow, the drums, the halt", (1470, 3520 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the back lane from the drop's landing, east", (1470, 3520), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the back lane from the bay's mouth, west: the barrow, the porters' stack", (2216, 3376 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the back lane from the bay's mouth, west: the cover", (2216, 3376), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the back lane from the shop's door, north: the bench under its lamp, the stack, the barrow", (1904, 3256 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the same from the breach: the bench broken, the stack rotted, the barrow's wreck", (1904, 3256), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the goods hoist under the low road's mouth and the stream's trough", (1640, 3464 + T), 163, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the hoist rusted, the trough dry", (1640, 3464), 163, 10);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the shop from F: the workbenches, the stove, the calendar, PINK", (1888, 2904 + T), 80);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the ruin from F's spot: the benches broken, the stove under a beam", (1888, 2904), 80);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the calendar by the shop's door: the 13th", (2080, 3064 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the shop's west wall: the tool board over the bench, the tyres", (1752, 3024 + T), 193);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the shelter: the hole in its roof", (2600, 3024), 10, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the yard from YELLOW's far side toward the stand's corner", (2176, 2314 + T), 57);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the lane from the DEPOT porch, west", (2640, 2124 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the lane from the DEPOT porch, east", (2640, 2124 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the lane toward its west fence", (1792, 2048 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the lane toward its east fence", (2560, 2048 + T), 0);
		if (Seg(69)) {}
		// (the leaf store, 2026-12-10)
		if (At()) View(mo, "THEN, the shop from F, west: PINK against the north wall under its light", (1888, 2904 + T), 125);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, through the window: J in the store's east wall, PINK's far side, the rack", (1960, 2976 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the partition from the shop: the window, the plate, the shutter down", (1880, 3110 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the store from PINK's far side: J, the racks of leaves, YELLOW", (2088, 2896 + T), 70);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the store: YELLOW under its light, the racks", (2056, 3060 + T), 25);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the store: J close, its brass inlaid PINK", (2096, 2944 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the store: the shutter's inside and its chain", (2120, 3150 + T), 175);
		if (Seg(69)) {}
		if (At())
		{
			level.ExecuteSpecial(41 /* Ceiling_RaiseByValue */, null, null, false, SHUTTER_TAG, 64, 112);
			HangIn(mo, pink, PINK_J);
			h.carried = null;
			View(mo, "THEN, the shutter up (script), from the shop: the plate stays, the store open", (1960, 3136 + T), 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, PINK hung in J (script), from the store", (2070, 2930 + T), 10);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the ruin's east end: the partition's rubble, the corner choked to the rafters", (1960, 3060), 320);
		if (Seg(69)) {}
		if (At()) View(mo, "NOW, the ruin's east end from the breach side", (2100, 3180), 270);
		if (Seg(69)) {}
		if (At())
		{
			mo.bNoClip = true;
			View(mo, "NOW, the pocket behind PINK's far side (206): rubble on three sides, PINK's leaf in the far side's mouth", (2088, 2916), 270);
		}
		if (Seg(69)) {}
		if (At()) { mo.bNoClip = false; Info("views done"); Done(); }
	}

	// === MODE=12: the last part's views (tools/smoke_MAP28_12.cfg shoots at 70 n). The hours by the winder (nh.Work), the
	// two fights' companies stood up at their spots, dormant
	void Wound(Actor mo) { if (winder) nh.Work(winder, mo); }
	void StandUp(int g)
	{
		Array<AjarAmbush> them;
		let it = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush a;
		while (a = AjarAmbush(it.Next())) if (a.args[0] == g && (g != 63 || a.args[4] == FIGHT3_ARG)) them.Push(a);
		for (int i = 0; i < them.Size(); i++)
		{
			class<Actor> cls = AjarHandler.AmbushClass(them[i].args[1]);
			Actor m = cls ? Actor.Spawn(cls, (them[i].pos.xy, FloorAt(them[i].pos.xy)), ALLOW_REPLACE) : null;
			if (m) { m.angle = them[i].angle; m.Deactivate(null); m.bDormant = true; m.tics = -1; }
			them[i].Destroy();
		}
		Info(String.Format("the company of cause %d stood up: %d", g, them.Size()));
	}
	void Views12(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			mo.player.cheats |= CF_NOTARGET;
			Clear(AjarThen.T_SIDE);
			LastFind();
			Info("the last part's views");
		}
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the wicket's foot under the DEPOT porch, toward the bus", (2640, 2124 + T), 225);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the lane west, from its east end", (2700, 2048 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, round the bus's east end, toward the square", (2700, 1960 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the square from the bus, toward the kiosk", (2290, 1660 + T), 235);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the square from the bus, toward the museum and the shelter", (2000, 1690 + T), 300);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 23.45, doors 4 and 5 from the square: N4 up with VIOLET, LINE 5 down", (2304, 1590 + T), 90, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, door 5 close: its plate and its blind", (2368, 1676 + T), 90, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 23.45, door 2 close: LINE 2's plate (ТЕАТР 6.00-22.30) and its blind", (D2X, 1676 + T), 90, -8);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 23.45, doors 2 to 5 from the square: LINE 2 down, N4 up with VIOLET, LINE 5 down", (2176, 1480 + T), 90, -3);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the shelter: the timetable, the stop's clock, the brass door", (2560, 1640 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the timetable close: all eight lines, readable", (2656, 1606 + T), 270, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the stop's post and its clock at 23.45", (2300, 1580 + T), 315, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 23.45, the shelter's route board", (2630, 1590 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the stair from its landing down to the brass door's back", (2496, 1440 + T), 90, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the landing: the night room's mouth, the hall east", (2490, 1470 + T), 330);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the hall to the line office", (2500, 1470 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the line office from its door", (2712, 1470 + T), 25);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 23.45, the master clock and its winder", (2816, 1500 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 23.45, the office's route board", (2864, 1540 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, GREEN's far side in the office", (2860, 1520 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the office from GREEN's far side", (2970, 1520 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the night room from its west end", (2506, 1296 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the night room from its east end", (2772, 1296 + T), 180);
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 4.00, the master clock and its winder", (2816, 1500 + T), 90); }
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 4.00, the office's route board", (2864, 1540 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 4.00, the shelter's route board", (2630, 1590 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 4.00, the stop's clock and the post", (2500, 1640 + T), 300, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 4.00, doors 4 and 5: both up", (2304, 1590 + T), 90, -4);
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 4.30, doors 4 and 5: N4 down, LINE 5 up", (2304, 1590 + T), 90, -4); }
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 4.30, VIOLET's far side from the night room", (2560, 1296 + T), 180);
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 6.00, doors 2 to 5 from the square: LINE 2 up, N4 down, LINE 5 up", (2176, 1480 + T), 90, -3); }
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 6.00, door 2 close: its blind up, LINE 2's doorway behind it", (D2X, 1676 + T), 90, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 6.00, the office's route board: lamps 2 and 5 lit", (2864, 1540 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 6.00, the stop's post", (2300, 1580 + T), 315, -6);
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 22.30, doors 2 to 5 from the square: LINE 2 down again, LINE 5 up", (2176, 1480 + T), 90, -3); }
		if (Seg(69)) {}
		if (At()) View(mo, "THEN 22.30, the stop's post", (2300, 1580 + T), 315, -6);
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 23.10, doors 4 and 5: both down", (2304, 1590 + T), 90, -4); }
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 23.30, doors 4 and 5: N4 up, LINE 5 down", (2304, 1590 + T), 90, -4); }
		if (Seg(69)) {}
		if (At()) { Wound(mo); View(mo, "THEN 4.00 again, the stop's post", (2300, 1580 + T), 315, -6); }
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the station: line 5's mouth from the concourse", S(384, 360), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the station: the concourse from line 5's mouth", S(384, 60), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the station: platform 1 and the tracks from the concourse", S(470, 700), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the station: frame 131 and line 5's mouth, as he turns from the mouth", S(420, 150), 240, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the station: frame 131 close, its lamp", S(256, 100), 270, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: the foyer from LINE 2's mouth", Thr(-224, 1060), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: LINE 2's mouth and the auditorium's doors from the foyer", Thr(-100, 1360), 280);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: the foyer west, the playbill stands, the cloakroom's door", Thr(0, 1350), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: a playbill stand close", Thr(-400, 1290), 270, 6);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: the auditorium's doors, locked for the night", Thr(128, 1150), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: the store's door from the foyer, bolted", Thr(128, 1450), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the theatre: the cloakroom", Thr(-860, 1228), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the property store from its door: GREEN in frame 132", Thr(128, 1730), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the property store: GREEN close", Thr(128, 1960), 90, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the property store: the prop shelves and the hampers", Thr(260, 1950), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the property store: the costume rails, a flat's face", Thr(110, 1830), 15);
		if (Seg(69)) {}
		if (At()) View(mo, "THEN, the property store as he comes out of frame 132: the door, the flats", Thr(128, 2060), 270);
		if (Seg(69)) {}
		if (At()) { StandUp(13); View(mo, "fight 1, the theatre: the foyer from the store's door", Thr(128, 1660), 250); }
		if (Seg(69)) {}
		if (At()) View(mo, "fight 1, the theatre: the foyer from LINE 2's mouth", Thr(-224, 1060), 70);
		if (Seg(69)) {}
		if (At()) { StandUp(63); View(mo, "fight 3, the station: the concourse from frame 131", S(256, 60), 80); }
		if (Seg(69)) {}
		if (At()) View(mo, "fight 3, the station: platform 1 and the tracks from the concourse", S(470, 700), 0);
		if (Seg(69)) {}
		if (At()) { StandUp(15); View(mo, "fight 2: the square's company, from door 4", (D4X + 50, 1660 + T), 245); }
		if (Seg(69)) {}
		if (At()) View(mo, "fight 2: the square from the museum's side", (1700, 1500 + T), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "fight 2: the lane's company, from its east end", (2700, 2048 + T), 180);
		if (Seg(69)) {}
		if (At()) { HangIn(mo, violet, F131); View(mo, "THEN, the station: VIOLET hung in frame 131 (by script)", S(330, 140), 240, 4); }
		if (Seg(69)) {}
		if (At()) { Info("views done"); Done(); }
	}

	// --- 13: the square as MAP22's THEN, the bus a block (task square-28, 2026-12-13; tools/map_return_houses.py,
	// tools/map_return_square.py): the square open to the sky at 512, the bus a body 144 high under it; at each door of
	// the bus a monster stepped in from the strip by TryMove (an imp, 4 at a time) and an imp's fireball shot in at 32 over
	// the ground: through the doorway where the blind is up (doors 4 at the start; 5 and 2 with their lines set running
	// by script), held at the blind where it is down (5 and 2 at the start, the five that never run); a fireball over the
	// roof from the lane to the square, one into the body's side stopped; then he walks (real movement) through door 4
	// (VIOLET's frame: the night room), door 5 (LINE 5: the station) and door 2 (LINE 2: the theatre) with their blinds up
	static const double SQ_DOOR_X[] = { 1856, 1984, 2112, 2240, 2368, 2496, 2368, 1984 };     // doors 1..8 (7, 8 the north face)
	const SQ_SOUTH = 1728 + T;
	const SQ_NORTH = 1872 + T;
	double sqShotDepth;
	bool sqShotThrough, sqShotStopped;
	Actor sqShot;
	double SqFace(int n) { return n <= 6 ? SQ_SOUTH : SQ_NORTH; }
	double SqDir(int n) { return n <= 6 ? 1 : -1; }
	// how far into the bus past its face a monster's centre gets from the strip before door n (999: through a portal)
	double SqProbe(int n)
	{
		double face = SqFace(n), dir = SqDir(n);
		Vector2 p0 = (SQ_DOOR_X[n - 1], face - dir * 32);
		let a = Actor.Spawn("DoomImp", (p0.x, p0.y, FloorAt(p0)));
		if (!a) return -999;
		a.bNoTarget = true;
		double best = (a.pos.y - face) * dir;
		for (int i = 0; i < 40; i++)
		{
			Vector2 q = a.pos.xy + (0, dir * 4);
			if (!a.TryMove(q, 1)) break;
			if ((a.pos.xy - q).Length() > 64) { best = 999; break; }
			best = max(best, (a.pos.y - face) * dir);
		}
		a.Destroy();
		return best;
	}
	void SqProbeCheck(int n, bool open)
	{
		double d = SqProbe(n);
		string what = String.Format("door %d: %s", n, d >= 999 ? "through its doorway's portal" : String.Format("the monster's centre %.0f past the face", d));
		if (open) Check(String.Format("aMonsterPassesDoor%d", n), d > 12, what);
		else Check(String.Format("aMonsterIsHeldAtDoor%d", n), d < 0, what);
	}
	// a fireball from the strip before door n (or from `from`, heading `dir` in y, at `z`), followed for 24 tics
	void SqFire(Vector2 from, double z, double dir)
	{
		sqShot = Actor.Spawn("DoomImpBall", (from.x, from.y, FloorAt(from) + z));
		if (sqShot) { sqShot.angle = dir > 0 ? 90 : 270; sqShot.vel = (0, dir * 10, 0); }
		sqShotDepth = -999;
		sqShotThrough = sqShotStopped = false;
	}
	void SqFollow(double face, double dir, Vector2 last)
	{
		if (!sqShot || sqShotThrough) return;
		if ((sqShot.pos.xy - last).Length() > 64) { sqShotThrough = true; return; }
		if (sqShot.vel.Length() < 1 || !sqShot.bMissile) sqShotStopped = true;
		else sqShotDepth = max(sqShotDepth, (sqShot.pos.y - face) * dir);
	}
	Vector2 sqLast;
	// the fireball at door n: fired, followed, checked; steps of the walk
	void SqShotAt(int n, bool open)
	{
		double face = SqFace(n), dir = SqDir(n);
		if (St()) { SqFire((SQ_DOOR_X[n - 1], face - dir * 40), 32, dir); sqLast = sqShot ? sqShot.pos.xy : (0, 0); Next(); }
		if (St())
		{
			SqFollow(face, dir, sqLast);
			if (sqShot) sqLast = sqShot.pos.xy;
			if (!Waited(24)) return;
			string what = String.Format("door %d: %s, at the most %.0f past the face%s", n, sqShotThrough ? "through its doorway's portal" : "not through",
				sqShotDepth, sqShotStopped ? ", exploded" : "");
			if (open) Check(String.Format("aShotPassesDoor%d", n), sqShotThrough || sqShotDepth > 16, what);
			else Check(String.Format("aShotIsHeldAtDoor%d", n), !sqShotThrough && sqShotStopped && sqShotDepth < 6, what);
			if (sqShot) sqShot.Destroy();
			Next();
		}
	}
	AjarThenCause SqCause(int tid) { return AjarThenCause(level.CreateActorIterator(tid, "AjarThenCause").Next()); }
	// he walks in from the strip before door n until the doorway's portal takes him (a jump), at most 105 tics
	void SqWalk(Actor mo, int n, string check, string where)
	{
		double face = SqFace(n), dir = SqDir(n), x = SQ_DOOR_X[n - 1];
		if (St()) { Pose(mo, x, face - dir * 48, dir > 0 ? 90 : 270); Next(); }
		if (St())
		{
			bool jumped = X(mo, (x, face + dir * 64));
			if (!jumped && !Waited(105)) return;
			Keys();
			Check(check, jumped && TimeOf(mo) != AjarThen.T_NOW, String.Format("%s: %s", where, Where(mo)));
			Next();
		}
	}
	void Square13(Actor mo)
	{
		sn = 0;
		if (St())
		{
			Clear(AjarThen.T_THEN);
			Clear(AjarThen.T_NOW);
			mo.bInvisible = true;
			Vector2 mid = (2176 - 144, 1728 + T - 330), bus = (2176, 1728 + T + 72), lane = (2176, 1728 + T + 400);
			Sector s = level.PointInSector(mid);
			Check("theSquareOpenToTheSkyAt512", CeilAt(mid) == 512 && s.GetTexture(Sector.ceiling) == skyflatnum,
				String.Format("the square's middle: ceiling %.0f", CeilAt(mid)));
			Check("theLaneOpenToTheSkyAt512", CeilAt(lane) == 512, String.Format("the lane: ceiling %.0f", CeilAt(lane)));
			Check("theBusIsABlock", FloorAt(bus) == 144 && CeilAt(bus) == 512, String.Format("the bus's middle: floor %.0f, ceiling %.0f", FloorAt(bus), CeilAt(bus)));
			let c5 = SqCause(Map28Depot.SHUT_L5), c2 = SqCause(Map28Depot.SHUT_L2), c4 = SqCause(Map28Depot.SHUT_N4);
			Check("theLinesAsTheClockSays", c4 && c5 && c2 && c4.setting == 1 && c5.setting == 0 && c2.setting == 0 && BlindUp(D4X) && BlindDown(D5X) && BlindDown(D2X),
				String.Format("N4 %d, 5 %d, 2 %d; blinds 4 %.0f, 5 %.0f, 2 %.0f", c4 ? c4.setting : -1, c5 ? c5.setting : -1, c2 ? c2.setting : -1, Blind(D4X), Blind(D5X), Blind(D2X)));
			for (int n = 1; n <= 8; n++) SqProbeCheck(n, n == 4);
			Next();
		}
		for (int n = 1; n <= 8; n++) SqShotAt(n, n == 4);
		// over the roof from the lane to the square; into the body's side from the lane (between doors 8 and 7)
		if (St()) { SqFire((2176, SQ_NORTH + 64), 170 - FloorAt((2176, SQ_NORTH + 64)), -1); sqLast = sqShot ? sqShot.pos.xy : (0, 0); Next(); }
		if (St())
		{
			SqFollow(SQ_NORTH, -1, sqLast);
			if (sqShot) sqLast = sqShot.pos.xy;
			if (!Waited(30)) return;
			double y = sqShot ? sqShot.pos.y : 0;
			Check("aShotFliesOverTheRoof", sqShot && !sqShotStopped && y < SQ_SOUTH - 16, String.Format("the fireball at y %.0f (the south face %d)%s", y, SQ_SOUTH, sqShotStopped ? ", exploded" : ""));
			if (sqShot) sqShot.Destroy();
			Next();
		}
		if (St()) { SqFire((2176, SQ_NORTH + 40), 32, -1); sqLast = sqShot ? sqShot.pos.xy : (0, 0); Next(); }
		if (St())
		{
			SqFollow(SQ_NORTH, -1, sqLast);
			if (sqShot) sqLast = sqShot.pos.xy;
			if (!Waited(24)) return;
			Check("aShotIntoTheBodyStops", sqShotStopped && sqShotDepth < 6, String.Format("at the most %.0f past the north face%s", sqShotDepth, sqShotStopped ? ", exploded" : ""));
			if (sqShot) sqShot.Destroy();
			Next();
		}
		// lines 5 and 2 set running by script: their blinds come down... up (their floors to the ground)
		if (St()) { let c5 = SqCause(Map28Depot.SHUT_L5), c2 = SqCause(Map28Depot.SHUT_L2); if (c5) th.SetCause(c5, 1, mo); if (c2) th.SetCause(c2, 1, mo); Next(); }
		if (St())
		{
			if (!Waited(100)) return;
			Check("bothBlindsUp", BlindUp(D5X) && BlindUp(D2X), String.Format("blinds 5 %.0f, 2 %.0f", Blind(D5X), Blind(D2X)));
			SqProbeCheck(5, true);
			SqProbeCheck(2, true);
			Next();
		}
		SqShotAt(5, true);
		SqShotAt(2, true);
		// he walks through each
		SqWalk(mo, 4, "heWalksThroughDoor4", "into VIOLET's frame (127)");
		SqWalk(mo, 5, "heWalksThroughDoor5", "LINE 5 to the station");
		SqWalk(mo, 2, "heWalksThroughDoor2", "LINE 2 to the theatre");
		if (St()) { mo.bInvisible = false; Done(); }
	}
}
