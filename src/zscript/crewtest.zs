// The manned room lab's checks (map CREW, tools/map_crew.py; crew.zs; PLAN.md, "The manned room lab (built
// 2026-12-08)"). MAP=CREW MODE=n tools/smoke.sh, n:
//  1  views for screenshots (tools/smoke_CREW_1.cfg shoots at the level tics printed as "view n at t="): the room
//     from N with both figures at their posts (go 1); the box at the start of go 2; post 2's figure in the booth
//     from Fn (go 2); post 1's figure on the gallery beside go 1's earlier self, who stands there (go 2).
//  3  the walk-through: go 1 walks over on the figures' work (sees one; is refused at the way on, two posts) and
//     leaves by time door 2; go 2 mans post 1 and throws the lever at 0:05, holds to 0:12, is refused at the way
//     on (one post), leaves by time door 2; go 3 mans post 2 while go 2's self holds post 1 and throws again, and
//     leaves by the way on.
//  4  the limit: three goes into the box one after another; the third's is refused ("This minute holds no more of
//     you."), its door stays shut; the plate that forgets puts the player back where the room was first come into,
//     go 1, the door open; a go 2 again.
//  5  one self, two posts: the second setting (post 1 until 0:07, post 2 from 0:10; set here at the first tic);
//     go 1 walks over on the figures' work, go 2 mans both and leaves by the way on: two goes are enough.
//  6  a post left early: go 2 steps off post 1 at 0:09 (said once, not paid, no figure comes; back on it, nothing
//     more), the way on stays shut; in go 3 go 2's earlier self leaves it again, said so.
//  7  the lever thrown late: go 2 holds post 1 and does not throw at 0:05; go 1's self comes to B1 and it is
//     down: the universe ends (pdox.zs's watch).
//  8  a post come to late, and a figure touched: go 2 comes to post 1 after 0:03, the figure is there and throws
//     at 0:05, the post is not go 2's; then go 2 walks into the figure: the paradox.
// The map: N y 0..448, the trench y 448..768 with B1 x 192..320 (down -80, up 0; cause 31), M y 768..960, S2 x
// 224..288 at y 960..976 (tag 21), its plate P2 in the booth at (408, 1008), the gallery x 512..640 (floor 64) with
// post 1 at (604, 816) by the lever and time door 1 at (640, 880..944); Fw y 976..1056, the strip x 448..512, Fn y
// 1056..1280 with time door 2 at (0, 1120..1184) and the way on W at x 448..512, y 1280..1296 (tag 22); time door 4
// at (0, 192..256); the box x 784..976, y 816..1008 (its door at x 784, the plate that forgets at x 974).

class CrewTest : EventHandler
{
	const FOOT = 8;             // on foot: a walk
	const S2TAG = 21;
	const WAYTAG = 22;
	int tic, checks, fails, step;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause cause;
	AjarShutter s2;
	AjarCrewWay way;
	AjarPost p1, p2;
	int legKey, legNow, legAt;
	int pdxSeen, pdxAt, fullAt, overAt, viewN;
	bool through, crossed, said1, said2;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Tally() { Info(String.Format("checks %d, failed %d", checks, fails)); }

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint(s.centerspot); }
	double B1() { return FZ(256, 600); }
	double S2Open() { return s2 ? s2.Opened() : -1; }

	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}
	void Walk(Actor mo, Vector2 v) { mo.vel.xy = v; }
	void Stand(Actor mo) { mo.vel.xy = (0, 0); }
	bool To(Actor mo, Vector2 p, double speed = FOOT)
	{
		Vector2 d = p - mo.pos.xy;
		double n = d.Length();
		if (n <= speed) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.vel.xy = d / n * speed;
		return false;
	}
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = th.ot; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = th.ot; }
	void Leg2(Actor mo, int n, int key, Vector2 p) { if (Leg(n, key) && To(mo, p)) Next(); }

	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }
	bool SaidHas(string s) { return h.said.IndexOf(s) >= 0; }
	bool InBox(Actor a) { int k, b; [k, b] = th.Where(a.pos.xy); return k == 1 && b > 0; }
	bool BoxShut() { Line l = h.FindLine(th.BoxLine(1, 1)); return l && (l.flags & Line.ML_BLOCKING); }
	bool Later(Actor a) { return a && a.Translation == Translation.GetID('AjarLater'); }
	bool AtSpot(Actor a, AjarPost p) { return a && p && (a.pos.xy - p.pos.xy).Length() < 1 && abs(a.angle - p.angle) < 1; }
	bool PlateDown() { let it = ThinkerIterator.Create("AjarPlate"); AjarPlate p; while (p = AjarPlate(it.Next())) if (p.args[1] == S2TAG) return p.pressed; return false; }
	string Posts() { return String.Format("posts %d/%d", p1 ? p1.state : -1, p2 ? p2.state : -1); }

	void Anew(Actor mo)
	{
		let w = AjarAnew(ThinkerIterator.Create("AjarAnew").Next());
		if (w) w.Used(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "CREW")) return;
		if (mode == 3 || mode == 5) Check("levelLeft", e.NextMap ~== "CREW" && th && th.won.Find(1) < th.won.Size());
		Info(String.Format("checks %d, failed %d", checks, fails));
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "CREW")) return;
		if (level.totaltime > level.maptime + 10) return;
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return;
		if (!cause) cause = tn.FindCause(31);
		if (!s2)
		{
			let it = ThinkerIterator.Create("AjarShutter");
			AjarShutter s;
			while (s = AjarShutter(it.Next())) if (s.args[0] == S2TAG) s2 = s;
		}
		if (!way) way = AjarCrewWay(ThinkerIterator.Create("AjarCrewWay").Next());
		if (!p1) { p1 = th.CrewPost(1); p2 = th.CrewPost(2); }
		int t = tic++;
		if (!th.paradox) mo.player.cheats |= CF_GODMODE;
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) go=%d ot=%d at=%d selves=%d cause=%d B1=%d S2=%.2f way=%.2f %s figs=%d acts=%d paradox=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, GoNum(), th.ot, th.at, th.GhostsHere(), cause ? cause.setting : -1, B1(), S2Open(),
				way ? way.Opened() : -1, Posts(), th.crewFigures, th.crewActs, th.paradoxes);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d", t, th.ot, th.takes.Size(), th.paradoxCopy)); }
		if (mode == 5 && t == 0)
		{
			// the second setting: post 1 until 0:07, post 2 from 0:10
			p1.args[2] = 7;
			p2.args[1] = 10;
			Info("the second setting: post 1 0:03..0:07, post 2 0:10..0:16");
		}
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Walkthrough(mo, t);
		else if (mode == 4) Limit(mo, t);
		else if (mode == 5) BothPosts(mo, t);
		else if (mode == 6) LeftEarly(mo, t);
		else if (mode == 7) LeverLate(mo, t);
		else if (mode == 8) LateAndTouch(mo, t);
	}

	// ======================================================================================
	// go 1 on the figures' work: N to B1's end, wait for B1; over it and M to S2, wait for S2; through; (`way`: up to
	// the way on and refused); out by time door 2. The checks of the figures in go 1 on the way (the first setting).
	void Go1(PlayerPawn mo, int key, bool wayToo, bool checks = true)
	{
		int o = th.ot;
		if (o == 5 && checks)
			Check("begun", th.goes && th.fight == 1 && GoNum() == 1 && cause && cause.setting == 0 && B1() == -80 && s2 && s2.IsShut()
				&& p1 && p2 && p1.state == 0 && p2.state == 0 && th.crewLimit == 3 && th.crewGo == 1 && way && way.IsShut()
				&& SaidHas("This minute holds three of you, no more. This is go 1 of 3."), Said());
		if (o == 60 && checks)
			Check("fistOnly", mo.FindInventory("Fist") && !mo.FindInventory("Pistol") && !mo.CountInv("Clip") && (mo.player.ReadyWeapon is "Fist" || mo.player.PendingWeapon is "Fist"),
				mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none');
		Leg2(mo, 0, key, (256, 420));
		if (Leg(1, key) && B1() > -0.5) Next();
		Leg2(mo, 2, key, (256, 940));
		if (Leg(3, key) && S2Open() > 0.99) Next();
		if (Leg(4, key) && To(mo, (256, 1100)))
		{
			through = true;
			if (checks) Check("go1ThroughOnTheFiguresWorkWithTimeToSpare", o < p2.Last() - 70 && !th.paradox && p1.state == 1 && p2.state == 1,
				String.Format("ot %d", o));
			Next();
		}
		if (wayToo)
		{
			Leg2(mo, 5, key, (480, 1240));
			if (Leg(6, key) && o == legAt + 5)
			{
				Check("go1RefusedAtTheWayOnTwoPosts", way.IsShut() && !th.CrewWayOpen(WAYTAG) && th.crewWayRefusals == 1
					&& Said() == "Not yet: two posts are still held by somebody you have still to be.", Said());
				Next();
			}
		}
		else if (Leg(5, key)) { Next(); Next(); }
		Leg2(mo, 7, key, (40, 1152));
		if (Leg(8, key)) To(mo, (-60, 1152));
	}

	// a go from the box: placed at (880, 912) at ot 1, out by its door at `from`, to the gallery
	bool FromBox(PlayerPawn mo, int key, int from = 3)
	{
		int o = th.ot;
		if (o == 1) Go(mo, 880, 912, 180);
		if (o < from) { Leg(0, key); return false; }
		Leg2(mo, 0, key, (600, 912));
		return legNow > 0;
	}

	// ======================================================================================
	// MODE 3: the walk-through
	void Walkthrough(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			Go1(mo, key, true);
			if (o == 106)
				Check("go1FigureAtPost1", p1.state == 1 && p1.fig && AtSpot(p1.fig, p1) && Later(p1.fig) && !p1.heldBy && th.crewFigures == 1
					&& p1.fig.sprite == Actor.GetSpriteIndex("PLAY"), Posts());
			if (o == 110) mo.angle = mo.AngleTo(p1.fig);
			if (o == 112) Check("theFigureSeenSaid", th.crewSeenSaid && th.crewSeenTic >= 105 && Said() == "That is you, later.\nYou have still to be there.", Said());
			if (o == 175) Check("asItWasBeforeTheAct", cause.setting == 0 && B1() == -80);
			if (o == 176) Check("go1FigureThrowsAtFive", cause.setting == 1 && th.crewActs == 1 && th.logs[0].cTic.Size() == 0 && p1.fig && p1.fig.frame == 4);
			if (o == 245) Check("b1UpOnTheFiguresWork", B1() == 0);
			if (o == 283)
				Check("go1FigureAtPost2PressesP2", p2.state == 1 && p2.fig && AtSpot(p2.fig, p2) && Later(p2.fig) && PlateDown() && th.crewFigures == 2, Posts());
			if (o == 300) Check("s2OpenForGo1", S2Open() > 0.99);
			if (o == 421) Check("go1Figure1GoneAtTwelve", p1.state == 5 && !p1.fig);
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
				Check("go2InTheBoxGo2Of3", th.at == 1 && InBox(mo) && th.crewGo == 2 && cause.setting == 0 && B1() == -80 && th.GhostsHere() == 1
					&& p1.state == 0 && p2.state == 0 && !p1.fig && !p2.fig && SaidStarts("Go 2 of 3. It is as when you first came in,"), Said());
			if (FromBox(mo, key) && Leg(1, key) && To(mo, p1.pos.xy))
			{
				mo.angle = 0;
				Check("go2OnPost1OnFootInTime", p1.On(mo) && o < p1.First(), String.Format("ot %d", o));
				Next();
			}
			if (o == 106) Check("go2HoldsPost1NoFigure", p1.state == 2 && p1.heldBy == 1 && !p1.fig && th.crewFigures == 2, Posts());
			if (o == 175) cause.Activate(mo);
			if (o == 176)
				Check("go2ThrowsItself", cause.setting == 1 && th.crewActs == 1 && th.logs[1].cTic.Size() == 1 && th.logs[1].cTic[0] == 175);
			if (e && e.pos.y > 1000) crossed = true;
			if (o == 283) Check("go2Post2HasItsFigure", p2.state == 1 && p2.fig && th.crewFigures == 3 && PlateDown(), Posts());
			if (o == 421) Check("go2PaysPost1", p1.state == 4 && !th.CrewWayOpen(WAYTAG) && !th.paradox && crossed, Posts());
			if (Leg(2, key) && o >= 425) Next();
			Leg2(mo, 3, key, (576, 1000));
			Leg2(mo, 4, key, (560, 1070));
			Leg2(mo, 5, key, (480, 1240));
			if (Leg(6, key) && o == legAt + 5)
			{
				Check("go2RefusedAtTheWayOnOnePost", way.IsShut() && p2.state == 1 && th.crewWayRefusals == 2
					&& Said() == "Not yet: one post is still held by somebody you have still to be.", Said());
				Next();
			}
			Leg2(mo, 7, key, (40, 1152));
			if (Leg(8, key)) To(mo, (-60, 1152));
		}
		if (g == 3)
		{
			if (o == 2)
				Check("go3TheLast", th.crewGo == 3 && th.GhostsHere() == 2 && SaidStarts("Go 3 of 3. It is as when you first came in,")
					&& SaidHas("\nIt is the last this minute holds."), Said());
			if (FromBox(mo, key, 30))
			{
				Leg2(mo, 1, key, (560, 1040));
				Leg2(mo, 2, key, (480, 1008));
				if (Leg(3, key) && To(mo, p2.pos.xy))
				{
					mo.angle = 270;
					Check("go3OnPost2InTime", p2.On(mo) && o < p2.First(), String.Format("ot %d", o));
					Next();
				}
			}
			if (o == 106) Check("go3Post1HeldByGo2sSelf", p1.state == 2 && p1.heldBy == 2 && !p1.fig && th.crewFigures == 3, Posts());
			if (o == 176) Check("go2sSelfThrowsAgain", cause.setting == 1 && th.pdxDone == 1 && !th.pdxMimes && th.crewActs == 1);
			if (o == 281) Check("go3HoldsPost2NoFigure", p2.state == 2 && p2.heldBy == 1 && !p2.fig && th.crewFigures == 3, Posts());
			if (o == 421) Check("go3Post1PaidByGo2sSelf", p1.state == 4 && !th.CrewWayOpen(WAYTAG), Posts());
			if (o == 560) Check("wayShutUntilTheLastTic", !th.CrewWayOpen(WAYTAG) && p2.state == 2);
			if (o == 561) Check("allPaidTheWayOpens", p2.state == 4 && th.CrewWayOpen(WAYTAG) && !th.paradox && th.crewWayRefusals == 2, Posts());
			if (Leg(4, key) && o >= 565) Next();
			Leg2(mo, 5, key, (480, 1008));
			Leg2(mo, 6, key, (480, 1240));
			if (Leg(7, key)) To(mo, (480, 1500));
		}
		if (g == 0 && GoNumWas() == 3 && !said1)
		{
			said1 = true;
			// (still open: he is in its mouth; it shuts behind him once he is clear of it, crew.zs)
			Check("roomOverByTheWayOn", th.won.Find(1) < th.won.Size() && !th.goes && !th.paradox && mo.pos.y > 1280 && th.CrewWayOpen(WAYTAG) && !p1.fig && !p2.fig);
		}
		if (said1) Walk(mo, (0, 8));
		lastGo = g ? g : lastGo;
	}
	int lastGo;
	int GoNumWas() { return lastGo; }

	// ======================================================================================
	// MODE 4: the limit, and the plate that forgets
	void Limit(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot;
		if (step == 0)
		{
			int leave = g == 1 ? 5 : g == 2 ? 40 : 80;      // each go into time door 4 well after the one before
			if (g >= 2 && o == 1) Go(mo, 880, 912, 180);
			if (g == 2 && o == 2) Check("go2Of3", th.crewGo == 2 && SaidStarts("Go 2 of 3."), Said());
			if (g == 3 && o == 2) Check("go3Of3TheLast", th.crewGo == 3 && SaidStarts("Go 3 of 3.") && SaidHas("It is the last this minute holds."), Said());
			if (!th.crewFull && o == leave) Go(mo, 40, 224, 180);
			if (!th.crewFull && o > leave && o < leave + 30) { if (InBox(mo)) Stand(mo); else Walk(mo, (-8, 0)); }
			if (th.crewFull && !fullAt) { fullAt = t; Info(String.Format("full at t=%d ot=%d", t, o)); }
			if (fullAt && t == fullAt + 5)
			{
				Check("theFourthIsRefused", th.crewRefusals == 1 && th.takes.Size() == 3 && InBox(mo) && th.at == 1 && BoxShut()
					&& Said() == "This minute holds no more of you." && !th.paradox, Said());
				Go(mo, 880, 912, 180);
			}
			if (fullAt && t > fullAt + 5 && t < fullAt + 45) Walk(mo, (-8, 0));
			if (fullAt && t == fullAt + 50)
			{
				Check("theBoxDoorStaysShut", InBox(mo) && mo.pos.x > 768 + 8 && th.takes.Size() == 3 && th.crewRefusals == 1 && BoxShut() && th.goes,
					String.Format("at (%d,%d)", mo.pos.x, mo.pos.y));
				Go(mo, 940, 912, 0);
				Anew(mo);
				step = 1;
				Info(String.Format("the plate that forgets at t=%d", t));
			}
			return;
		}
		if (step == 1)
		{
			if (t == fullAt + 52)
				Check("forgottenBackWhereFirstCameIn", th.takes.Size() == 1 && th.at == 0 && !InBox(mo) && (mo.pos.xy - (256, 64)).Length() < 1
					&& abs(mo.angle - 90) < 1 && th.crewGo == 1 && !th.crewFull && !BoxShut() && !th.GhostsHere() && p1.state == 0
					&& SaidHas("you are back where you first came in"), String.Format("(%d,%d) %s", mo.pos.x, mo.pos.y, Said()));
			if (t == fullAt + 55) Go(mo, 40, 224, 180);
			if (t > fullAt + 55 && t < fullAt + 85) { if (InBox(mo)) Stand(mo); else Walk(mo, (-8, 0)); }
			if (g == 2 && o == 3)
			{
				Check("againGo2Of3TheDoorOpen", th.crewGo == 2 && SaidStarts("Go 2 of 3.") && !BoxShut() && th.GhostsHere() == 1 && InBox(mo),
					String.Format("go %d shut %d selves %d box %d (%d,%d) %s", th.crewGo, BoxShut(), th.GhostsHere(), InBox(mo), mo.pos.x, mo.pos.y, Said()));
				step = 2;
				Tally();
			}
		}
	}

	// ======================================================================================
	// MODE 5: one self, two posts (the second setting): two goes
	void BothPosts(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1)
		{
			Go1(mo, key, false, false);
			if (o == 106) Check("set2Figure1", p1.state == 1 && p1.fig && p1.Last() == 245 && p2.First() == 350);
			if (o == 246) Check("set2Figure1GoneAtSeven", p1.state == 5 && !p1.fig && cause.setting == 1);
			if (o == 349) Check("set2NoFigure2Before10", p2.state == 0 && !p2.fig && S2Open() < 0.01);
			if (o == 353) Check("set2Figure2At10", p2.state == 1 && p2.fig && PlateDown());
			if (Leg(5, key) && through) Info(String.Format("go 1 through S2 by ot %d", o));
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			if (FromBox(mo, key) && Leg(1, key) && To(mo, p1.pos.xy)) { mo.angle = 0; Next(); }
			if (o == 106) Check("set2Go2HoldsPost1", p1.state == 2 && p1.heldBy == 1 && !p1.fig);
			if (o == 175) cause.Activate(mo);
			if (o == 246) Check("set2Go2PaysPost1", p1.state == 4 && !th.CrewWayOpen(WAYTAG), Posts());
			if (Leg(2, key) && o >= 247) Next();
			Leg2(mo, 3, key, (560, 1040));
			Leg2(mo, 4, key, (480, 1008));
			if (Leg(5, key) && To(mo, p2.pos.xy))
			{
				mo.angle = 270;
				Check("set2OneSelfFromPost1ToPost2InTime", p2.On(mo) && o < p2.First(), String.Format("ot %d", o));
				Next();
			}
			if (e && e.pos.y > 1000) crossed = true;
			if (o == 351) Check("set2Go2HoldsPost2", p2.state == 2 && p2.heldBy == 1 && !p2.fig && th.crewFigures == 2, Posts());
			if (o == 561) Check("set2BothPaidByOneSelf", p1.state == 4 && p2.state == 4 && th.CrewWayOpen(WAYTAG) && crossed && !th.paradox, Posts());
			if (Leg(6, key) && o >= 565) Next();
			Leg2(mo, 7, key, (480, 1008));
			Leg2(mo, 8, key, (480, 1240));
			if (Leg(9, key)) To(mo, (480, 1500));
		}
		if (g == 0 && lastGo == 2 && !said1)
		{
			said1 = true;
			Check("set2TwoGoesAreEnough", th.won.Find(1) < th.won.Size() && !th.goes && !th.paradox && mo.pos.y > 1280);
		}
		if (said1) Walk(mo, (0, 8));
		lastGo = g ? g : lastGo;
	}

	// ======================================================================================
	// MODE 6: a post left early
	void LeftEarly(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (g == 1) Go1(mo, key, false, false);
		if (g == 2)
		{
			if (FromBox(mo, key) && Leg(1, key) && To(mo, p1.pos.xy)) { mo.angle = 0; Next(); }
			if (o == 175) cause.Activate(mo);
			if (Leg(2, key) && o >= 315 && To(mo, (604, 760))) Next();
			if (o == 330)
				Check("leftEarlySaidNotPaid", p1.state == 3 && th.crewLeftSaid == 1 && !p1.fig && th.crewFigures == 3
					&& SaidStarts("You left the post at 0:09, and it is kept until 0:12.\nIn this go nobody holds it to the end."), Said());
			if (Leg(3, key) && o >= 340 && To(mo, p1.pos.xy)) Next();
			if (o == 380) Check("backOnItNothingMore", p1.state == 3 && p1.On(mo) && th.crewLeftSaid == 1 && !p1.fig && th.crewFigures == 3, Posts());
			if (o == 421) Check("leftNotPaidWayShut", p1.state == 3 && !th.CrewWayOpen(WAYTAG) && !th.paradox, Posts());
			if (Leg(4, key) && o >= 425) Next();
			Leg2(mo, 5, key, (640, 912));
			if (Leg(6, key)) To(mo, (720, 912));
		}
		if (g == 3)
		{
			if (o == 1) Go(mo, 900, 960, 180);
			if (o == 106) Check("go3Post1HeldByGo2sSelf", p1.state == 2 && p1.heldBy == 2);
			if (o == 320)
				Check("theEarlierSelfLeavesItToo", p1.state == 3 && th.crewLeftSaid == 2 && !p1.fig
					&& SaidStarts("Your earlier self left the post at 0:09, and it is kept until 0:12."), Said());
			if (o == 320) Tally();
		}
	}

	// ======================================================================================
	// MODE 7: the lever thrown late: go 1's self comes to B1 down
	void LeverLate(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("lateThrowNoBridgeTheUniverseEnds", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && pdxAt > 175 && pdxAt < 315
					&& cause.setting == 0 && B1() == -80 && p1.state == 2 && th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16
					&& th.paradoxAt.y > 448 - 24 && th.paradoxWhy.IndexOf("You changed the past") == 0 && mo.health <= 0,
					String.Format("ot %d at (%d,%d) why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, th.paradoxWhy));
			if (t == pdxSeen + 5) Tally();
			return;
		}
		if (g == 1) Go1(mo, key, false, false);
		if (g == 2)
		{
			if (FromBox(mo, key) && Leg(1, key) && To(mo, p1.pos.xy)) { mo.angle = 0; Next(); }
			if (o == 106) Check("lateHeldByMeNoFigureNoAct", p1.state == 2 && p1.heldBy == 1 && !p1.fig);
			if (o == 180) Check("notThrownAtFive", cause.setting == 0 && th.crewActs == 1 && !th.paradox);
			if (o == 315) cause.Activate(mo);
			if (o == 400) Check("lateThrowNoBridgeTheUniverseEnds", false, "no end");
		}
	}

	// ======================================================================================
	// MODE 8: a post come to late (its figure there), then the figure touched
	void LateAndTouch(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = g;
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("touchingTheFigureIsTheParadox", th.paradoxes == 1 && th.crewTouched == 1 && th.paradoxWhy == "You touched your later self." && mo.health <= 0
					&& !p1.fig && th.takes.Size() == 2 && pdxAt > 200, String.Format("ot %d why \"%s\"", pdxAt, th.paradoxWhy));
			if (t == pdxSeen + 5) Tally();
			return;
		}
		if (g == 1) Go1(mo, key, false, false);
		if (g == 2)
		{
			if (FromBox(mo, key, 95)) Leg2(mo, 1, key, (604, 868));
			if (o == 104) Check("notThereAtThree", !p1.On(mo) && p1.state == 0 && (mo.pos.xy - p1.pos.xy).Length() > 150, String.Format("(%d,%d)", mo.pos.x, mo.pos.y));
			if (o == 140)
				Check("comeLateTheFigureIsThere", p1.state == 1 && p1.fig && !p1.On(mo) && !th.Touching(mo, p1.fig) && mo.Distance2D(p1.fig) < 60
					&& !th.paradox && th.crewFigures == 3, String.Format("(%d,%d) %s", mo.pos.x, mo.pos.y, Posts()));
			if (o == 176) Check("theFigureThrowsInGo2", cause.setting == 1 && th.crewActs == 2 && th.logs[1].cTic.Size() == 0);
			if (o == 190) Check("notGo2sPost", p1.state == 1 && !th.paradox);
			if (o >= 200) To(mo, p1.pos.xy, 4);
			if (o == 260) Check("touchingTheFigureIsTheParadox", false, "no end");
		}
	}

	// ======================================================================================
	// MODE 1: views
	void View(Actor mo, string what, int t)
	{
		viewN++;
		Info(String.Format("view %d at t=%d: %s", viewN, t, what));
	}

	void Views(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot;
		Stand(mo);
		if (g == 1)
		{
			if (o == 1) Go(mo, 300, 150, 72);
			if (o == 300) View(mo, "the room from N, both figures at their posts", t);
			if (o == 340) Go(mo, 560, 840, 300);        // beside post 1's figure, as an earlier self in go 2
			if (o == 450) Go(mo, 40, 1152, 180);
			if (o > 450) Walk(mo, (-8, 0));
		}
		if (g == 2)
		{
			if (o == 1) Go(mo, 950, 960, 200);
			if (o == 20) View(mo, "the box at the start of go 2", t);
			if (o == 60) Go(mo, 590, 650, 90);
			if (o == 290) Go(mo, 408, 872, 90);         // in M, before the booth's window
			if (o == 310) View(mo, "post 2's figure in the booth, through its window from M", t);
			if (o == 335) Go(mo, 600, 690, 100);
			if (o == 380) View(mo, "post 1's figure on the gallery beside go 1's earlier self", t);
		}
	}
}
