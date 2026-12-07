// MAP08's fitting shop, its own test (tools/map_hinges8.py; map08.zs; PLAN.md, "MAP08: the blank door in the fitting
// shop"):  MAP=MAP08 MODE=3 tools/smoke.sh <dir>   (tools/smoke_MAP08_3.cfg; TIMEOUT 400 on a busy machine)
// By real USE presses and real walks unless said:
//   the label "BLANK"; the squeeze refuses the BLANK door both ways (and lets empty hands in); an uncut BLANK door is
//   hung by no frame (a frame holding a door, the brass frame); the other order: cut at 112 (a spent frame takes no
//   door: the BLANK door, empty hands, another door), hung in 111, the lever, through it and under the grille in time,
//   key 4; the grille down again, pushed up from inside and out; the office's lever leaves the grille shut and the
//   shop's the dock's shutter; the HUD's time follows the grille (3 s), the dock's (8 s), and both in turn; on foot
//   (no door hung) a scripted runner from the lever round the benches comes to the grille after it is down; the
//   showroom's lodger never at 111 or 112, and (the control) with its frames let loose it comes to 111 and never to
//   the spent 112.
// Scaffolding: god mode and no target; the monsters of the shop and of the showroom (but the lodger) are taken away at
// the start; doors are put into the hand, leant or hung by script where the taking is not what is tested; the player
// is posed (Pose) from one test to the next; the lodger is held inside until the player is in the shop.

class FittingShopTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const BLANK = 14;
	const SHUTTER = 600;
	const GRILLE = 603;
	int tic, cur, tt, checks, fails;
	AjarHandler h;
	AjarDoor b, violet;
	AjarLodger lodger;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 3 && level.mapname ~== "MAP08"; }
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
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails); summary = what; }

	// --- places -----------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	static bool InShop(Vector2 p) { return p.x > -1040 && p.x < -528 && p.y > 1136 && p.y < 1904; }
	static bool InCage(Vector2 p) { return p.x > -1152 && p.x < -1056 && p.y > 1760 && p.y < 1904; }
	string Where(Actor a) { return a ? String.Format("(%.1f,%.1f,%.1f) facing %.1f", a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	void Pose(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		route.Clear();
		straight = false;
		Keys();
	}
	void PoseAt(Actor mo, int id, double k) { Vector2 p = Off(id, k); Pose(mo, p.x, p.y, InAngle(id) + 180); }
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	bool SpentAt(int id, AjarDoor d) { let s = AjarBlank.Spent(id); return !F(id) && s && s.owner == d && s.tid == id; }
	Sector Tagged(int tag) { let it = level.CreateSectorTagIterator(tag); int i = it.Next(); if (i < 0) return null; return level.sectors[i]; }
	double Gap(int tag) { Sector s = Tagged(tag); return s ? s.CenterCeiling() - s.CenterFloor() : -1; }
	string Times() { return String.Format("HUD %d, dock %d (gap %.0f), grille %d (gap %.0f)", h.shutterLeft, h.ShutterTimeOf(SHUTTER), Gap(SHUTTER), h.ShutterTimeOf(GRILLE), Gap(GRILLE)); }
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d, frame %d, carried %d (hand %d)", d.Label(), d.args[0], d.args[1], d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d);
	}

	// --- the player's controls ----------------------------------------------------------------------------------------
	int fwd;
	Array<double> route;           // points to run to in turn (x, y, x, y ...)
	bool straight;                 // run on as faced, without steering
	double runLen;                 // how far the player has gone since the route was set
	Vector2 lastPos;
	void Keys(int f = 0) { fwd = f; }
	void RunTo(Array<double> pts) { route.Copy(pts); straight = false; runLen = 0; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (route.Size() >= 2)
		{
			Vector2 g = (route[0], route[1]);
			if ((g - mo.pos.xy).Length() < 12) { route.Delete(0, 2); if (route.Size() < 2) { Keys(); return; } g = (route[0], route[1]); }
			Vector2 d = g - mo.pos.xy;
			mo.angle = VectorAngle(d.x, d.y);
			fwd = RUNKEY;
		}
		if ((mo.pos.xy - lastPos).Length() < 64) runLen += (mo.pos.xy - lastPos).Length();     // (not across a portal)
		lastPos = mo.pos.xy;
		if (!fwd) return;
		pp.player.cmd.forwardmove = fwd;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void UseAt(Actor mo, int id, double k = 32) { PoseAt(mo, id, k); PressUse(mo); }
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void Lean(AjarDoor d, double x, double y, double ang)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
	}

	// --- the lodger, watched every tic --------------------------------------------------------------------------------
	int lodgerShop, lodgerKnocks, lodgerOut, lodgerAt111, lodgerAt112;
	bool control;
	string lodgerSeen;
	void WatchLodger()
	{
		if (!lodger || lodger.health <= 0) return;
		int id = lodger.hole ? lodger.hole.args[0] : 0;
		bool knocking = lodger.inside && lodger.hole && Actor.InStateSequence(lodger.CurState, lodger.FindState("Knock"));
		if (knocking && lodgerSeen.IndexOf(String.Format(" %d@", id)) < 0 && lodgerKnocks < 40) lodgerSeen = lodgerSeen .. String.Format(" %d@%d", id, tic);
		if (control) { if (id == 111) lodgerAt111++; if (id == 112) lodgerAt112++; return; }
		if (knocking) lodgerKnocks++;
		if (!lodger.inside) lodgerOut++;
		if (id == 111 || id == 112 || (!lodger.inside && InShop(lodger.pos.xy))) lodgerShop++;
	}

	// --- the tic ----------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.args[1] == BLANK) b = d;
				else if (d.args[1] == 5) violet = d;
			}
			int gone = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (a is "AjarLodger") { lodger = AjarLodger(a); continue; }
				if (!a.bIsMonster || a.pos.x > -300 || a.pos.y < 1056 || a.pos.y > 1910) continue;
				a.ClearCounters();
				a.Destroy();
				gone++;
			}
			if (lodger) lodger.wait = 100000;           // held inside while the player is in the showroom
			Info(String.Format("start %s; %s; %s; lodger %s args %d %d %d; %d monsters of the shop and the showroom taken away",
				Where(mo), DoorS(b), DoorS(violet), lodger ? Where(lodger) : "none", lodger ? lodger.args[0] : 0, lodger ? lodger.args[1] : 0, lodger ? lodger.args[2] : 0, gone));
		}
		WatchLodger();
		cur = 2;
		Script(mo);
		Drive(mo);
	}

	int pullAt, crossAt, shutAt, closedAt, arriveAt, throughAt, phase, dockAt;
	// the runner's way round the benches: each bench end passed 6 off the corner of the player's box
	static const double FOOT_WAY[] = { -610, 1194, -686, 1194, -746, 1846, -822, 1846, -882, 1194, -958, 1194, -1020, 1856, -1100, 1856 };
	bool keyBefore;
	string saidBefore;

	void Script(Actor mo)
	{
		// --- the door and the key as the level has them ---
		if (At())
		{
			Actor key;
			let it = ThinkerIterator.Create("AjarKey4");
			key = Actor(it.Next());
			Check("labelIsBlank", b && b.Label() == "BLANK" && AjarBlank.Uncut(b) && h.blanks == 1, DoorS(b));
			Check("key4InTheCage", key && InCage(key.pos.xy), key ? Where(key) : "no key 4");
			Check("shopFramesEmpty", F(111) && !F(111).door && F(112) && !F(112).door);
		}

		// --- the squeeze: the BLANK door refused from the showroom (after the level's first three seconds: until then
		//     the squeeze says nothing, AjarHandler.Squeeze) ---
		Seg(110);
		if (At()) { Carry(b); Pose(mo, -470, 1320, 180); Keys(WALKKEY); }
		if (Seg(40))
		{
			if (tt == 20) Info(String.Format("into the squeeze with the BLANK door: blocking line %d, %s", mo.BlockingLine ? mo.BlockingLine.GetID(0) : -1, Where(mo)));
			if (tt == 39)
			{
				Keys();
				Check("squeezeRefusesBlankIn", mo.pos.x >= -496.5 && h.carried == b, Where(mo) .. "; " .. SaidNow());
				Info("squeeze words " .. (Said("The BLANK door will not go through here.") ? "said" : "not said"));
			}
		}
		// with empty hands it lets the player in
		if (At()) { Lean(b, -612, 1320, 0); Pose(mo, -470, 1320, 180); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); mo.vel = (0, 0, 0); Check("squeezeLetsEmptyHandsIn", InShop(mo.pos.xy) && !h.carried, Where(mo)); }
		// the BLANK door picked up by USE, and refused on the way out
		if (At()) { if (lodger) lodger.wait = 0; Pose(mo, -560, 1320, 180); PressUse(mo); }
		if (Seg(5) && tt == 4) Check("blankTakenByUse", h.carried == b && AjarBlank.Uncut(b) && Said("A BLANK door: nobody has painted it yet."), SaidNow());
		Seg(70);                                       // (the squeeze says so once in three seconds)
		if (At()) { Pose(mo, -560, 1320, 0); Keys(WALKKEY); }
		if (Seg(40))
		{
			if (tt == 20) Info(String.Format("out of the squeeze with the BLANK door: blocking line %d, %s", mo.BlockingLine ? mo.BlockingLine.GetID(0) : -1, Where(mo)));
			if (tt == 39)
			{
				Keys();
				Check("squeezeRefusesBlankOut", mo.pos.x <= -527.5 && mo.pos.x > -560 && h.carried == b, Where(mo) .. "; " .. SaidNow());
				Info("squeeze words " .. (Said("The BLANK door will not go through here.") ? "said" : "not said"));
			}
		}

		// --- an uncut BLANK door is hung by no frame ---
		// a frame that holds a door: VIOLET hung in 112 by script
		if (At()) { h.Hang(violet, F(112)); UseAt(mo, 112); }
		if (Seg(3) && tt == 2)
		{
			Check("uncutRefusedAtAFullFrame", h.carried == b && AjarBlank.Uncut(b) && !b.frame && violet.frame == F(112) && Said(AjarBlank.TAKES_EMPTY), DoorS(b) .. "; " .. SaidNow());
			Lean(violet, 364, 1820, 180);
		}
		// the brass frame (only BLUE)
		if (At()) UseAt(mo, 190);
		if (Seg(3) && tt == 2) Check("uncutRefusedAtTheBrassFrame", h.carried == b && AjarBlank.Uncut(b) && !b.frame && !F(190).door && Said(AjarBlank.WILL_NOT), DoorS(b) .. "; " .. SaidNow());

		// --- the other order: cut at 112 ---
		if (At()) UseAt(mo, 112);
		if (Seg(3) && tt == 2)
		{
			Check("cutAt112", SpentAt(112, b) && b.args[0] == 112 && h.carried == b && !b.frame && b.Label() == "BLANK"
				&& Said("The BLANK door takes this frame for its far side, for good.") && !Said("BLANK I"), DoorS(b) .. "; " .. SaidNow());
			// the shop is sealed for luck too: cut and carried (hanging nowhere), its frame is no place a Stray door opens onto
			Array<int> pool;
			h.StrayPool(pool);
			string ps = "pool:";
			for (int i = 0; i < pool.Size(); i++) ps = ps .. " " .. pool[i];
			Check("shopNotInTheStrayPool", pool.Size() > 0 && pool.Find(111) == pool.Size() && pool.Find(112) == pool.Size() && !h.StrayUsed(112), ps);
		}
		// a spent frame takes no door: the BLANK door itself, empty hands, another door
		if (Seg(5) && tt == 0) UseAt(mo, 112);
		if (Seg(3) && tt == 2)
		{
			let s = AjarBlank.Spent(112);
			Check("spentRefusesTheBlank", h.carried == b && !b.frame && s && s.says == 1 && Said("This frame is the BLANK door's far side now."), SaidNow());
		}
		if (At()) { Lean(b, -1000, 1700, 90); UseAt(mo, 112); }
		if (Seg(3) && tt == 2) { let s = AjarBlank.Spent(112); Check("spentRefusesEmptyHands", !h.carried && s && s.says == 2, SaidNow()); }
		if (At()) { Carry(violet); UseAt(mo, 112); }
		if (Seg(3) && tt == 2)
		{
			let s = AjarBlank.Spent(112);
			Check("spentRefusesAnotherDoor", h.carried == violet && !violet.frame && s && s.says == 3 && !F(112), SaidNow());
			Lean(violet, 364, 1820, 180);
			Carry(b);
		}
		// hung in 111, by USE
		if (At()) UseAt(mo, 111);
		if (Seg(3) && tt == 2) Check("hungIn111", b.frame == F(111) && !h.carried && LinkedTo(111, 112) && LinkedTo(112, 111), DoorS(b));

		// --- the lever: the grille up for 3 seconds; through the BLANK door and under it ---
		if (At()) { Pose(mo, -552, 1856, 0); saidBefore = h.said; PressUse(mo); pullAt = tic; }
		if (Seg(3) && tt == 2)
		{
			Check("leverSendsGrilleUp", h.ShutterTimeOf(GRILLE) > 100 && h.ShutterTimeOf(GRILLE) <= 117
				&& Said("At the far end of the fitting shop a grille goes up.\nIt comes down again in 3 seconds."), Times() .. "; " .. SaidNow());
			Check("hudFollowsTheGrille", h.shutterLeft == h.ShutterTimeOf(GRILLE) && h.shutterLeft / 35 == 3, Times());
			Check("shopLeverLeavesTheDockShut", h.ShutterTimeOf(SHUTTER) < 0 && Gap(SHUTTER) <= 0, Times());
			RunTo2(-584, 1872);
			phase = 1;
		}
		if (Seg(150))
		{
			if (phase == 1 && route.Size() < 2) { mo.angle = 90; Keys(RUNKEY); phase = 2; }
			if (phase == 2 && mo.pos.x < -700) { Keys(); RunTo2(-1020, 1864, -1100, 1848); phase = 3; Info(String.Format("through the BLANK door at tic %d after the pull: %s", tic - pullAt, Where(mo))); }
			if (phase == 3 && !crossAt && mo.pos.x < -1056) { crossAt = tic; keyBefore = h.Has(mo, 4); Info(String.Format("under the grille at %d tics after the pull, its gap %.0f; %s", tic - pullAt, Gap(GRILLE), Times())); }
			if (!shutAt && tic > pullAt + 20 && Gap(GRILLE) <= 0) shutAt = tic;
			if (tt == 60)
			{
				Check("underTheGrilleInTime", crossAt > 0 && crossAt - pullAt < 117 && InCage(mo.pos.xy), String.Format("%d tics; %s", crossAt - pullAt, Where(mo)));
				Check("key4Taken", h.Has(mo, 4));
			}
			if (tt == 149)
			{
				Check("grilleDownAfterItsTime", shutAt > 0 && shutAt - pullAt >= 117 && shutAt - pullAt <= 140 && h.ShutterTimeOf(GRILLE) < 0 && h.shutterLeft < 0 && InCage(mo.pos.xy),
					String.Format("shut %d tics after the pull; %s; %s", shutAt - pullAt, Times(), Where(mo)));
				Keys();
				route.Clear();
			}
		}
		// --- pushed up from inside, and out ---
		if (At()) { Pose(mo, -1080, 1864, 0); saidBefore = h.said; PressUse(mo); pullAt = tic; }
		if (Seg(14) && tt == 13)
		{
			Check("pushSendsGrilleUpABit", h.ShutterTimeOf(GRILLE) > 20 && h.ShutterTimeOf(GRILLE) <= 47 && h.said == saidBefore, Times() .. "; " .. SaidNow());
			Keys(RUNKEY);
		}
		if (Seg(20) && tt == 19) { Keys(); Check("pushedOutOfTheCage", InShop(mo.pos.xy) && mo.pos.x > -1040, Where(mo)); }
		if (Seg(80) && tt == 79) Check("pushedGrilleDownAgain", Gap(GRILLE) <= 0 && h.ShutterTimeOf(GRILLE) < 0, Times());

		// --- the office's lever: the dock's shutter, not the grille; the HUD follows the dock's, then both in turn ---
		if (At()) { Pose(mo, 350, 1280, 0); PressUse(mo); dockAt = tic; }
		if (Seg(3) && tt == 2)
		{
			Check("officeLeverSendsDockUp", h.ShutterTimeOf(SHUTTER) > 270 && Said("Across the loading dock a shutter goes up.\nIt comes down again in 8 seconds."), Times() .. "; " .. SaidNow());
			Check("hudFollowsTheDock", h.shutterLeft == h.ShutterTimeOf(SHUTTER) && h.shutterLeft / 35 == 8, Times());
		}
		if (Seg(60) && tt == 59) Check("officeLeverLeavesTheGrilleShut", Gap(GRILLE) <= 0 && h.ShutterTimeOf(GRILLE) < 0 && Gap(SHUTTER) > 56, Times());
		if (At()) { Pose(mo, -552, 1856, 0); PressUse(mo); pullAt = tic; }
		if (Seg(20) && tt == 19)
			Check("hudShowsTheGrilleWhileBothUp", h.ShutterTimeOf(GRILLE) > 0 && h.ShutterTimeOf(SHUTTER) > h.ShutterTimeOf(GRILLE) && h.shutterLeft == h.ShutterTimeOf(GRILLE), Times());
		if (Seg(130) && tt == 129)
			Check("hudBackToTheDock", h.ShutterTimeOf(GRILLE) < 0 && h.ShutterTimeOf(SHUTTER) > 0 && h.shutterLeft == h.ShutterTimeOf(SHUTTER), Times());
		if (Seg(120) && tt == 119) Check("bothDownHudGone", h.ShutterTimeOf(GRILLE) < 0 && h.ShutterTimeOf(SHUTTER) < 0 && h.shutterLeft < 0 && Gap(SHUTTER) <= 0 && Gap(GRILLE) <= 0, Times());

		// --- on foot: no door hung, a runner from the lever round the benches ---
		if (At()) { Lean(b, -612, 1320, 0); Pose(mo, -552, 1856, 0); PressUse(mo); pullAt = tic; closedAt = arriveAt = throughAt = 0; }
		if (At())
		{
			Check("onFootNoDoorHung", !b.frame && !h.carried && h.ShutterTimeOf(GRILLE) > 0, DoorS(b) .. "; " .. Times());
			Array<double> pts;
			for (int i = 0; i < FOOT_WAY.Size(); i++) pts.Push(FOOT_WAY[i]);
			RunTo(pts);
		}
		if (Seg(320))
		{
			if (!closedAt && tic > pullAt + 20 && Gap(GRILLE) < 56) closedAt = tic;
			if (!arriveAt && mo.pos.x <= -1016 && mo.pos.y > 1840 && mo.pos.y < 1888) arriveAt = tic;
			if (!throughAt && mo.pos.x < -1056) throughAt = tic;
			if (tt == 319)
			{
				Info(String.Format("on foot: pulled at %d; the grille under 56 at +%d; the runner at the grille at +%d (%s), ran %.0f; through: %s",
					pullAt, closedAt - pullAt, arriveAt ? arriveAt - pullAt : -1, arriveAt ? String.Format("late by %d tics", arriveAt - closedAt) : "never", runLen,
					throughAt ? "yes" : "no"));
				Check("onFootTooLate", closedAt > 0 && arriveAt > closedAt && !throughAt && !InCage(mo.pos.xy),
					String.Format("closed +%d, at the grille +%d, late by %d; %s", closedAt - pullAt, arriveAt - pullAt, arriveAt - closedAt, Where(mo)));
				route.Clear();
				Keys();
			}
		}

		// --- the lodger: never at 111 or 112; the control, with its frames let loose ---
		if (At())
		{
			Check("lodgerNeverAtTheShopsFrames", lodger && lodgerShop == 0,
				String.Format("knocks elsewhere %d, tics out %d, frames:%s", lodgerKnocks, lodgerOut, lodgerSeen));
			if (lodger)
			{
				control = true;
				lodger.args[1] = lodger.args[2] = 0;
				lodger.awake = true;
				lodger.GoInside(10);
				lodger.SetStateLabel("Spawn");
			}
			Pose(mo, -580, 1500, 90);
		}
		if (Seg(200) && tt == 199)
		{
			Check("controlLodgerComesTo111", lodgerAt111 > 0, String.Format("at 111 %d tics, at 112 %d; frames:%s", lodgerAt111, lodgerAt112, lodgerSeen));
			Check("lodgerNeverAtSpent112", lodgerAt112 == 0 && !F(112) && AjarBlank.Spent(112));
			Done("fittingShop");
		}
	}

	void RunTo2(double x1, double y1, double x2 = 0, double y2 = 0)
	{
		Array<double> pts;
		pts.Push(x1);
		pts.Push(y1);
		if (x2 || y2) { pts.Push(x2); pts.Push(y2); }
		RunTo(pts);
	}
}
