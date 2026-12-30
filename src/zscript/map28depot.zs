// MAP28 "Return to Depot", stage 3: the depot (tools/map_return_depot.py; PLAN.md, "MAP28, stage 3: the depot, as
// built"). The tests are map28depottest.zs.
//
// The works halt is the night lab's (night.zs) as it is: its clock (NightClock), winder and stop switch (NightFixture)
// and the three lines by the clock (NightLine), with this level's hours among AjarNight.FACES (18.00 is stage 3's,
// tools/gfx_return_depot.py) and the FITTERS plate as PLATES[7]. Nothing of it is here.
// And the wicket (Map28Depot, the level's handler, and Map28DepotVoice 20403): while anything alive stands in the shop
// or the yard THEN (nothing lives at the depot at night: what does came from another time) the line across the wicket's
// passage (line id 2963) is shut to the player, and the wicket says so.
// The last part, "The last bus" by the clock (tools/map_return_square.py; second version, 2026-12-09): the lines of bus
// 10 on the stop's clock are night.zs's (NightLine, THEN alone); here are only what they show and say: lamps 4 and 5 of
// both route boards (line ids 2974, 2975: lit while the line runs, lamp 4 in the colour of the door in door 4, frame
// 127), the stop's post's clock at the stop's clock's hour (AJJS E..I), and at the far side of the door in door 4 while
// N4's blind is down, why the walk stops there.
// The third version (task map28-lines, 2026-12-10: line 2 to the theatre, tools/map_return_theatre.py): lamp 2 of both
// boards (2992) lit while LINE 2 runs, the post's faces J 6.00 and K 22.30, the words of door 2 (6) and of the property
// store's door from the foyer (7), and the station's fight: the long cause 2995 set the first time VIOLET is taken out of
// the station's frame (131), on which that fight comes (ajarmap.ambush cause 63).

// The night left with nobody alive (task map28-night-company, 2026-12-25; the end of this file): once the way out is
// built (VIOLET in the brass frame 128) the night room's mouths hold him, with the wicket's words, while anything of the
// night lives THEN or is still to come; what is out of his sight elsewhere is brought to the stair and the hall outside the night room, from where it walks to him.

// The wicket's words (USE at the line across its passage, Thing_Activate 2961): refused while it is held.
class Map28DepotVoice : Actor
{
	// args[0] 1 the wicket's guard (said while it holds); the last part (tools/map_return_square.py, 2026-12-09): 2 a door
	// of the bus with its blind down for good, 4 the stop's clock, 5 door 5, LINE 5, while its blind is down (args[1] the
	// blind's tag). (3, the first version's bolted brass door, is gone: the door is locked for the night, then.zs.)
	// The third version: 6 door 2, LINE 2, while its blind is down; 7 the property store's door from the foyer while it is
	// bolted (args[1] its leaf's tag).
	const NIGHT_LINE = "This line does not run at night.";
	const STOP_CLOCK = "The stop's clock is set from the line office,\nbehind the brass door.";
	const LINE5 = "Line 5. The first bus is at 4.00.";
	const LINE2 = "Line 2. The first bus is at 6.00.";
	const BOLTED = "Bolted on the other side.";
	int said;                  // (the tests)
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	bool Open()
	{
		let it = level.CreateSectorTagIterator(args[1]);
		int n = it.Next();
		if (n < 0) return false;
		Sector s = level.sectors[n];
		// a blind of the bus as a block (task square-28, 2026-12-13: tools/map_return_square.py blind()) is its floor, up
		// to the door's head when it is down (user_f0, then.zs): open while it stands lower than that
		if (s.GetUDMFInt('user_floors')) return s.floorplane.ZAtPoint(s.centerspot) < s.GetUDMFInt('user_f0') - 8;
		return s.ceilingplane.ZAtPoint(s.centerspot) > s.floorplane.ZAtPoint(s.centerspot) + 8;
	}

	// --- the leaf store (2026-12-10, task map28-store; tools/map_return_depot.py STORE; PLAN.md, "MAP28: the leaf store,
	// as built (2026-12-10)") ---
	// The roller shutter in the shop's partition (sector tag 2980) and its chain on the store's side: args[0] 8 the
	// shutter from the shop (thing 2982), while it is down, says where its chain is; 9 the chain (thing 2981) rolls it up
	// for good (args[1] the shutter's tag). (6 and 7 are the third version's, task map28-lines.)
	const SHUTTER = 8;
	const CHAIN = 9;
	const CHAIN_ON_THE_OTHER_SIDE = "Its chain is on the other side.";
	const ROLLS_UP = "The shutter rolls up.";
	const SHUTTER_OPEN = 112;  // (tools/map_return_depot.py SHUTTER_OPEN: its head over the floor once up)
	int pulls;                 // (the tests) the chain's pulls that moved the shutter
	static Map28DepotVoice TheChain()
	{
		let it = ThinkerIterator.Create("Map28DepotVoice");
		Map28DepotVoice v;
		while (v = Map28DepotVoice(it.Next())) if (v.args[0] == CHAIN) return v;
		return null;
	}
	// --- (the leaf store's end) ---

	override void Activate(Actor activator)
	{
		if (args[0] == 2 || args[0] == 4 || args[0] == 5 || args[0] == 6 || args[0] == 7)
		{
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (!h || (args[0] >= 5 && Open())) return;
			said++;
			h.Say(args[0] == 2 ? NIGHT_LINE : args[0] == 4 ? STOP_CLOCK : args[0] == 5 ? LINE5 : args[0] == 6 ? LINE2 : BOLTED);
			if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
			return;
		}
		// --- the leaf store (2026-12-10): the chain, once, for good; the shutter from the shop, while it is down ---
		if (args[0] == CHAIN || args[0] == SHUTTER)
		{
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (!h) return;
			if (args[0] == CHAIN)
			{
				if (pulls || Open()) return;
				pulls++;
				said++;
				level.ExecuteSpecial(41 /* Ceiling_RaiseByValue */, activator, null, false, args[1], 16, SHUTTER_OPEN);
				h.Say(ROLLS_UP);
				return;
			}
			let ch = TheChain();
			if (Open() || (ch && ch.pulls)) return;
			said++;
			h.Say(CHAIN_ON_THE_OTHER_SIDE);
			if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
			return;
		}
		// --- (the leaf store's end) ---
		let md = Map28Depot.Get();
		if (!md || !md.held) return;
		said++;
		md.Refuse(activator);
	}
}

class Map28Depot : EventHandler
{
	const GUARD_ID = 2963;                   // the line across the wicket's passage (line id)
	const THEN_DY = 4096;
	const REFUSAL = "Something of another time is still alive here.\nThe night cannot be left like that.";
	// The door left for the morning (2026-12-20; PLAN.md, "The story's experiment: the run card at the machine and the
	// door left for the morning"): the clocked door left on the yard's stand stays there for good once he is through the
	// wicket into the lane (one way, empty hands). The first time he stands in the lane with it on the stand, said
	// once: it is found there on the 14th. By that evening it hangs in the clock department's test frame in the machine
	// hall (MAP21), and he hangs it in the machine himself, on the 15th (MAP25). The pair of MAP24's
	// "A door was found here.\nYou left it hanging." (map24.zs).
	const LEFT_FOR_MORNING = "In the morning a door is found here.\nYou left it. It all begins with that.";
	const YARD_STAND = 2959;                 // the yard's stand (NightStand's tid; tools/map_return_depot.py STAND_TID)
	static const double LANE[] = { 1536, 1920, 2816, 2176 };
	bool leftSaid;
	int leftSays, leftSaidAt;                // (the tests)
	NightStand yardStand;
	// NOW's coordinates (x1, y1, x2, y2; part 3 as moved 1024 north on 2026-12-09): where nothing may live THEN when he
	// leaves; the wicket's passage
	static const double SHOP[] = { 1600, 2880, 2176, 3216 };
	static const double YARD[] = { 1664, 2272, 2688, 2720 };
	static const double WICKET[] = { 2608, 2240, 2672, 2272 };
	// the squeezes of stage 3 (THEN): x1, y1, x2, y2 of each, the wicket's, the stair's bottom and top
	static const double SQUEEZES[] = { 2616, 2256, 2664, 2272,   1424, 3408, 1440, 3456,   1184, 3456, 1232, 3472 };

	// the last part
	const SHUT_N4 = 2967;
	const SHUT_L5 = 2968;
	const STOP_CLOCK_TID = 2971;
	const LAMP4 = 2974;
	const LAMP5 = 2975;
	const STAND_TID = 2977;
	const DOOR4 = 127;
	const SHUT_L2 = 2990;                    // (the third version)
	const LAMP2 = 2992;
	const FIGHT3 = 2995;
	const STATION_FRAME = 131;
	const VIOLET = 5;
	const FAR_NEAR = 40;                     // he stands at a far side's leaf: this near its portal line's middle
	const FAR_SAY = 140;
	static const int POST_HOURS[] = { 1425, 240, 270, 1390, 1410, 360, 1350 };     // the post's faces E, F, G, H, I, J, K (AJJS)
	NightLine n4, l5, l2;
	AjarFrame frame131;
	AjarDoor in131;                          // the door that hung in frame 131 last tic
	bool fightThreeSet;                             // (the tests) the station's fight's cause set
	int line2SaidAt, line2Says;              // (line2Says: the tests) the words at LINE 2's far end in the theatre
	const LINE2_FAR = 300;                   // LINE 2's doorway (50): its far end's line in the theatre's foyer
	NightClock stopClock;
	AjarFrame frame4;
	AjarDoor hidLeaf;                        // the door in door 4 while its leaf is hidden behind N4's blind
	Actor post;
	bool lastReady;
	int farSaidAt, farSays;               // (farSays: the tests)
	string farSaid;

	AjarHandler h;
	bool ready, held;
	int alive;                            // (the tests) what lives in the shop and the yard THEN, as last counted
	int refusals, holds, releases;        // (the tests)
	int saidAt, squeezeSaidAt, squeezeSays;

	// the night left with nobody alive (NightTick, below)
	const HOME_MOUTH = 590;                  // both mouths of the night room (AjarHandler.HOME_MOUTH; THEN alone here)
	const EXIT_NORMAL = 243;
	const BRING_CLEAR = 128;                 // brought to a spot no nearer to him than this
	// The night room's own ground (NOW's coordinates, x1, y1, x2, y2, with the recesses of its doors): the room, the stair
	// with its landing and the hall, the line office. No door stands between them.
	static const double NIGHT_AREA[] = { 2440, 1168, 2840, 1424,   2464, 1424, 2704, 1512,   2704, 1440, 3036, 1600 };
	// Where what is brought comes (x, y, the largest radius that fits; floor LINE, 64), none in the night room: the landing
	// under its opening and the landing's end over the stair, which see into the room; and only when he stands too near those,
	// or it is too large for them, the hall and the line office before the desk (an arachnotron's one place: no hall 64 wide
	// lets it through, it stays there, and he sees it from the hall).
	static const double BRING_SPOTS[] = { 2576, 1456, 48,   2496, 1456, 31,   2664, 1472, 31,   2816, 1504, 64 };
	const BRING_LANDING = 2;                 // the first so many are the landing's
	Array<int> mouths;                       // the mouths' lines (indices into level.lines)
	bool wasBuilt, mouthsHeld;
	int nightAlive, nightToCome;             // what lives THEN, and what is sprung and still to come, as last counted
	int brought, mouthHolds, mouthReleases, mouthSays;    // (the tests)
	Array<int> guard;             // the guard's lines (indices into level.lines)

	static Map28Depot Get() { return Map28Depot(EventHandler.Find("Map28Depot")); }

	static bool InBox(Vector2 p, double x1, double y1, double x2, double y2, double pad = 0)
	{
		return p.x >= x1 - pad && p.x <= x2 + pad && p.y >= y1 + THEN_DY - pad && p.y <= y2 + THEN_DY + pad;
	}

	int CountAlive()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || a.bFriendly || a.player) continue;
			Vector2 p = a.pos.xy;
			if (InBox(p, SHOP[0], SHOP[1], SHOP[2], SHOP[3]) || InBox(p, YARD[0], YARD[1], YARD[2], YARD[3])) n++;
		}
		return n;
	}

	void Hold(bool on)
	{
		for (int i = 0; i < guard.Size(); i++)
		{
			if (on) level.lines[guard[i]].flags |= Line.ML_BLOCK_PLAYERS;
			else level.lines[guard[i]].flags &= ~Line.ML_BLOCK_PLAYERS;
		}
		if (on != held) { if (on) holds++; else releases++; }
		held = on;
	}

	void Refuse(Actor who)
	{
		refusals++;
		saidAt = level.maptime ? level.maptime : 1;
		if (h) h.Say(REFUSAL);
		if (who) who.A_StartSound("*usefail", CHAN_AUTO);
	}

	// said by position, as Map28Rig's checkpoint: a player walking straight at a line is not always left with it as
	// his BlockingLine
	void Words()
	{
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		if (held && InBox(mo.pos.xy, WICKET[0], WICKET[1], WICKET[2], WICKET[3], mo.radius + 4)
			&& (!saidAt || level.maptime - saidAt >= 105))
			Refuse(null);
		if (!h.carried || (squeezeSaidAt && level.maptime - squeezeSaidAt < 105)) return;
		for (int k = 0; k < SQUEEZES.Size(); k += 4)
		{
			if (!InBox(mo.pos.xy, SQUEEZES[k], SQUEEZES[k + 1], SQUEEZES[k + 2], SQUEEZES[k + 3], mo.radius + 8)) continue;
			squeezeSaidAt = level.maptime ? level.maptime : 1;
			squeezeSays++;
			h.Say("The " .. h.carried.Label() .. " door will not go through here.\nYou would have to leave it behind.");
			return;
		}
	}

	void LastSetup(AjarNight nh)
	{
		lastReady = true;
		for (int i = 0; i < nh.lines.Size(); i++)
		{
			if (nh.lines[i].args[1] == SHUT_N4) n4 = nh.lines[i];
			if (nh.lines[i].args[1] == SHUT_L5) l5 = nh.lines[i];
			if (nh.lines[i].args[1] == SHUT_L2) l2 = nh.lines[i];
		}
		for (int i = 0; i < nh.clocks.Size(); i++) if (nh.clocks[i].tid == STOP_CLOCK_TID) stopClock = nh.clocks[i];
		let fi = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(fi.Next())) { if (f.args[0] == DOOR4) frame4 = f; if (f.args[0] == STATION_FRAME) frame131 = f; }
		post = level.CreateActorIterator(STAND_TID).Next();
	}

	int StopHour(AjarNight nh) { return stopClock ? nh.HourThen(stopClock) : 1425; }

	// A line's blind that is not right down blocks USE at its face (2026-12-13, the squares' join). The blind is its
	// floor under the sky over the bus's roof (tools/map_return_square.py blind(): a closed sector there was drawn as a
	// column of sky through the depot's range), so a USE trace would pass over it to the frame behind: VIOLET taken from
	// frame 127 at 4.30. The lines of the blind's sector without a special carry the flag while its floor stands over
	// its place when up (user_f1); the engine's USE and the game's own trace (leaf.zs) both stop at it.
	void BlindsBlockUse()
	{
		for (int t = 0; t < 3; t++)
		{
			let it = level.CreateSectorTagIterator(t == 0 ? SHUT_N4 : t == 1 ? SHUT_L5 : SHUT_L2);
			int n;
			while ((n = it.Next()) >= 0)
			{
				Sector s = level.sectors[n];
				if (!s.GetUDMFInt('user_floors')) continue;
				bool down = s.floorplane.ZAtPoint(s.centerspot) > s.GetUDMFInt('user_f1') + 0.5;
				for (int i = 0; i < s.lines.Size(); i++)
				{
					Line ln = s.lines[i];
					if (ln.special) continue;
					if (down) ln.flags |= Line.ML_BLOCKUSE; else ln.flags &= ~Line.ML_BLOCKUSE;
				}
			}
		}
	}

	void LastTick()
	{
		BlindsBlockUse();
		let nh = AjarNight.Get();
		if (!nh || !nh.ready || !h) return;
		if (!lastReady) LastSetup(nh);
		bool n4up = n4 && n4.openThen == 1, l5up = l5 && l5.openThen == 1, l2up = l2 && l2.openThen == 1;
		// the station's fight: VIOLET first taken out of frame 131 (taken down, or swapped out for another door)
		AjarDoor now131 = frame131 ? frame131.door : null;
		if (!fightThreeSet && in131 && in131 != now131 && in131.args[1] == VIOLET && in131.carried)
		{
			let c = AjarThenHandler.Get() ? AjarThenHandler.Get().FindCause(FIGHT3) : null;
			if (c) { AjarThenHandler.Get().SetCause(c, 1, null); fightThreeSet = true; }
		}
		in131 = now131;
		// at LINE 2's far end in the theatre while its blind is down: the walk stops at the mouth (the doorway's fixed door
		// is held, as a far side's leaf), and he is told why, as at VIOLET's far side
		if (l2 && !l2up && (!line2SaidAt || level.maptime - line2SaidAt >= FAR_SAY))
		{
			let pm = players[consoleplayer].mo;
			let it2 = level.CreateLineIdIterator(LINE2_FAR);
			int k;
			while (pm && pm.health > 0 && (k = it2.Next()) >= 0)
			{
				Line ln = level.lines[k];
				if ((pm.pos.xy - (ln.v1.p + ln.v2.p) / 2).Length() > FAR_NEAR) continue;
				h.Say(String.Format("Line 2 is shut.\nThe stop's clock stands at %s.", AjarNight.HM(StopHour(nh))));
				line2SaidAt = level.maptime ? level.maptime : 1;
				line2Says++;
				break;
			}
		}
		// the leaf of the door in door 4 swings out onto the square: while N4's blind is down it is not drawn (it would
		// stand open in front of the shut blind), and it comes back when the blind goes up
		AjarDoor hung = frame4 ? frame4.door : null;
		if (hung && !n4up && !hung.bInvisible) { hung.Hide(); hidLeaf = hung; }
		else if (hidLeaf && (n4up || hidLeaf != hung))
		{
			if (hidLeaf == hung && hidLeaf.frame == frame4) hidLeaf.Show();
			hidLeaf = null;
		}
		if (level.maptime % 8 == 4)
		{
			int hung4 = AjarHandler.FrameLamp(frame4);
			h.Lamp(LAMP4, n4up ? (hung4 ? hung4 : 7) : 0);       // (7, as the empty frame's, for a door of no colour too)
			h.Lamp(LAMP5, l5up ? 7 : 0);
			h.Lamp(LAMP2, l2up ? 7 : 0);
			if (post)
			{
				int v = StopHour(nh), fr = 4;
				for (int i = 0; i < POST_HOURS.Size(); i++) if (POST_HOURS[i] == v) fr = 4 + i;
				post.frame = fr;
			}
		}
		// at the far side of the door in door 4 while N4's blind is down: the walk stops at the leaf (the blind fills
		// the frame's mouth on the bus), and he is told why, not more than once in FAR_SAY tics
		if (n4up || !n4 || !frame4 || !frame4.door || (farSaidAt && level.maptime - farSaidAt < FAR_SAY)) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0) return;
		let it = level.CreateLineIdIterator(frame4.door.args[0]);
		int n;
		while ((n = it.Next()) >= 0)
		{
			Line ln = level.lines[n];         // (the far side's portal line: its id is on it alone, ajarthen.check_ids)
			Vector2 mid = (ln.v1.p + ln.v2.p) / 2;
			if ((mo.pos.xy - mid).Length() > FAR_NEAR) continue;
			farSaid = String.Format("Line N4 is shut.\nThe stop's clock stands at %s.", AjarNight.HM(StopHour(nh)));
			h.Say(farSaid);
			farSaidAt = level.maptime ? level.maptime : 1;
			farSays++;
			return;
		}
	}

	override void WorldTick()
	{
		if (!ready)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			if (!h) return;
			let it = level.CreateLineIdIterator(GUARD_ID);
			int n;
			while ((n = it.Next()) >= 0) guard.Push(n);
			ready = true;
			alive = CountAlive();
			Hold(alive > 0);
		}
		if (level.maptime % 7 == 0)
		{
			alive = CountAlive();
			Hold(alive > 0);
		}
		Words();
		LeftForMorning();
		LastTick();
		NightTick();
	}

	// --- the night left with nobody alive (task map28-night-company, 2026-12-25) ---------------------------------------
	// THEN's peace on the 14th (MAP22, MAP24, MAP29) needs all of this night's company dead (STORY.md, "Monsters THEN, the
	// rule"). While the way out is built and something of the night lives THEN, or is sprung and still to come (a fight
	// never sprung is not counted), the mouths end nothing (their special 0) and stop him, as the wicket's line does. Set
	// every tic from what is so then: a door taken down and hung again (ComeHome, LeaveHome) and a load change nothing.
	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		let li = level.CreateLineIdIterator(HOME_MOUTH);
		int n;
		while ((n = li.Next()) >= 0) mouths.Push(n);
	}

	static bool LivesThen(Actor a, AjarThen when)
	{
		return a.bIsMonster && a.health > 0 && !a.bFriendly && !a.player && when.TimeOf(a.pos.xy) == AjarThen.T_THEN;
	}

	void CountNight(AjarThen when)
	{
		nightAlive = nightToCome = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (LivesThen(a, when)) nightAlive++;
		let ai = ThinkerIterator.Create("AjarAmbush");
		AjarAmbush b;
		while (b = AjarAmbush(ai.Next()))
		{
			if (when.TimeOf(b.pos.xy) != AjarThen.T_THEN) continue;
			int g = b.args[0];
			// (AmbushTick arms them every fifth tic: due and not yet armed is sprung too)
			if (b.armed || (g == 63 && AjarThenHandler.CauseDue(b.args[4]))
				|| (g < 20 && h.ColourTaken(g))) nightToCome++;
		}
	}

	void HoldMouths(bool on, Actor mo)
	{
		if (!on && !mouthsHeld) return;
		for (int i = 0; i < mouths.Size(); i++)
		{
			Line l = level.lines[mouths[i]];
			if (on)
			{
				l.special = 0;
				// (not shut on him while he stands across it: he could not move)
				if (mo && AcrossMouth(l, mo.pos.xy, mo.radius)) l.flags &= ~Line.ML_BLOCK_PLAYERS;
				else l.flags |= Line.ML_BLOCK_PLAYERS;
			}
			else
			{
				l.flags &= ~Line.ML_BLOCK_PLAYERS;
				if (h.wayOutBuilt) l.special = EXIT_NORMAL;      // (else LeaveHome has put it back)
			}
		}
		if (on != mouthsHeld) { if (on) mouthHolds++; else mouthReleases++; }
		mouthsHeld = on;
	}

	// p nearer than r to the mouth's line, between its ends
	static bool AcrossMouth(Line l, Vector2 p, double r)
	{
		Vector2 w = p - l.v1.p;
		double len = l.delta.Length();
		double u = (w dot l.delta) / len;
		if (u < -r || u > len + r) return false;
		return abs(w.x * l.delta.y - w.y * l.delta.x) / len < r;
	}

	void NightTick()
	{
		if (!h) return;
		bool built = h.wayOutBuilt;
		let th = AjarThenHandler.Get();
		let mo = players[consoleplayer].mo;
		if (built && th && th.when && (!wasBuilt || level.maptime % 7 == 0)) CountNight(th.when);
		wasBuilt = built;
		HoldMouths(built && nightAlive + nightToCome > 0, mo);
		if (!mouthsHeld || !mo || mo.health <= 0) return;
		if (!saidAt || level.maptime - saidAt >= 105)
		{
			for (int i = 0; i < mouths.Size(); i++)
			{
				if (!AcrossMouth(level.lines[mouths[i]], mo.pos.xy, mo.radius + 4)) continue;
				mouthSays++;
				Refuse(null);
				break;
			}
		}
		if (level.maptime % 7 == 3 && th && th.when && th.when.TimeOf(mo.pos.xy) == AjarThen.T_THEN) BringOne(mo, th.when);
	}

	bool InNightArea(Vector2 p)
	{
		for (int k = 0; k < NIGHT_AREA.Size(); k += 4)
			if (InBox(p, NIGHT_AREA[k], NIGHT_AREA[k + 1], NIGHT_AREA[k + 2], NIGHT_AREA[k + 3])) return true;
		return false;
	}

	// While he is on the night room's ground: one of those that are not, and have no line of sight to him, in a flash to a
	// free one of BRING_SPOTS. (Gone out through GREEN after them, he meets them where they are: what he left behind here and
	// what follows him out would only be thrown back.)
	void BringOne(Actor mo, AjarThen when)
	{
		if (!InNightArea(mo.pos.xy)) return;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!LivesThen(a, when) || InNightArea(a.pos.xy) || a.CheckSight(mo)) continue;
			if (Bring(a, mo)) return;
		}
	}

	bool Bring(Actor a, Actor mo)
	{
		Vector3 was = a.pos;
		bool waits = false;                  // a place on the landing is right for it, and taken: it comes when that is free
		for (int i = 0; i < BRING_SPOTS.Size(); i += 3)
		{
			if (i >= BRING_LANDING * 3 && waits) break;
			Vector2 p = (BRING_SPOTS[i], BRING_SPOTS[i + 1] + THEN_DY);
			if (a.radius > BRING_SPOTS[i + 2] || (p - mo.pos.xy).Length() < BRING_CLEAR) continue;
			waits = true;
			a.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
			if (!a.TestMobjLocation()) continue;
			a.vel = (0, 0, 0);
			a.bSkullFly = false;
			a.ClearInterpolation();
			a.angle = a.AngleTo(mo);
			let s = AjarSense(a.FindInventory("AjarSense"));
			if (s) { s.via = null; s.outOf = null; s.Unmute(); }      // (whatever door it was making for)
			Actor.Spawn("TeleportFog", was, ALLOW_REPLACE);
			Actor.Spawn("TeleportFog", a.pos, ALLOW_REPLACE);
			a.target = mo;
			if (a.SeeState) a.SetState(a.SeeState);
			brought++;
			return true;
		}
		a.SetOrigin(was, false);
		a.ClearInterpolation();
		return false;
	}
	// --- (the night's end) ---

	void LeftForMorning()
	{
		if (leftSaid || !h) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.health <= 0 || !InBox(mo.pos.xy, LANE[0], LANE[1], LANE[2], LANE[3])) return;
		let nh = AjarNight.Get();
		if (!nh || !nh.ready) return;
		if (!yardStand) for (int i = 0; i < nh.stands.Size(); i++) if (nh.stands[i].tid == YARD_STAND) yardStand = nh.stands[i];
		if (!yardStand || !yardStand.door || !yardStand.door.IsClocked() || yardStand.door.IsShadow()) return;
		leftSaid = true;
		leftSays++;
		leftSaidAt = level.maptime ? level.maptime : 1;
		h.Say(LEFT_FOR_MORNING);
	}
}
