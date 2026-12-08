// MAP34 "Borrowed Time", the fourth secret level (tools/map_borrowed.py; PLAN.md,
// "MAP34 "Borrowed Time", the fourth secret level: the first version, as
// decided (2026-12-01)", "... the first playable version" and "... the second
// version"). Its rules are the paradox lab's (pdox.zs, with two credit gates in one
// room) and then.zs's (a cause whose NOW is at once in a new setting, its lever NOW
// seized with rust); here only the tests. No room 1 any more (the second version
// cut it): the level starts in room 2.
//
// MAP=MAP34 MODE=n tools/smoke.sh, n:
//  1  views (tools/smoke_MAP34_1.cfg shoots in the middle of each, about 55 + 80 n;
//     view 13, the go bar with its marks in room 5's go 2, at about 1340; then the
//     fight's, 17 to 24: A's window as found (the horde), H THEN, fd4's cables THEN, E
//     taken, N's exit door shut, A's window after the preparation (fd1, fd3, fd5 set
//     shut THEN by the script), the fire plan THEN and NOW).
//  3  the walk-through, on foot: room 2 in two goes (the lab's room 1 at two ages:
//     THEN's bridge and gate move over 64 tics with the lever, NOW's are so at the
//     same tic, the seized lever NOW follows), room 3 in two goes (go 1 tries the
//     seized lever NOW, throws the lever twice THEN; go 2 crosses bridge 1 before the
//     first throw, bridge 2 between them, bridge 3 after; NOW at once with a shimmer,
//     THEN over 64 tics), room 4 in two goes (the lab's room 2; nothing passes its
//     window; the gate's line names its moment; the bar's mark), room 5 in two goes
//     (go 1 tries C1's window, through C1 after 0:05, tries C2's window while it waits
//     in the middle room, through C2, out by the time door; go 2 holds C1's plate,
//     runs to C2's and holds it, the marks go out as each is paid, and it leaves by
//     the way on), the passage round to room 6, room 6 in two goes by the found door
//     lab's order one (go 1 through D into X, tries the seized lever, on P; W stays
//     shut while S is held and the lever not thrown; go 2 waits until its earlier self
//     has gone through, takes D, carries it THEN through the clocked doorway, hangs it
//     in F THEN, goes through it into X THEN, throws the gate's lever (THEN's gate
//     moves, NOW's is open at once), throws it again (W shut again) and a third time,
//     comes back, USE at D THEN (it stays), finds the old door rusted NOW, goes
//     through S while the earlier self holds it, through W; the found door's look
//     (2026-12-04, a plain door): plain at every tic as found in go 1 and at go 2's
//     start, plain while carried, steady once hung THEN), the passage to the fight;
//     the fight: as found all four
//     regions taken and the horde in H; A's door opened, the player backs off to the
//     doorway's line and fires once (a noise), then runs to the clocked doorway's
//     pocket: monsters come into A; THEN through the doorway, 350
//     tics in A THEN without god mode: no monster THEN, nothing hurts the player, no
//     monster senses them through the doorway, a shot of the player's at it stops in
//     the pocket NOW; fd4 says the cables hold it, fd5, fd1, fd3 shut by USE; NOW at
//     once H untaken and no live monster in A or H (the leak sent them home); NOW
//     through H into E (its tenants killed by the script, the shotgun and the chaingun
//     picked up), back, into W and N (killed by the script but one of N's, and any
//     monster in the way): the exit door shut, its line on USE; the last one killed:
//     it opens, its line said; out by the exit: the level left (the second version,
//     2026-12-02: PLAN.md "MAP34: the fight, the second version: a horde in the hub").
//  4  room 3: go 1 crosses bridge 1 late; go 2 throws the lever before it has: the
//     universe ends when go 1's self reaches bridge 1.
//  5  room 3: one body alone: over bridge 1, the lever, back over bridge 2 to
//     island 2, and no further (bridge 3 is down; north of island 2 is trench 3).
//  6  room 5 rushed: go 1 straight through both gates; go 2 holds C1's plate and
//     runs for C2's: it is not there in time, and go 1's passage of C2 stays owed
//     (2026-12-02, "a moment nobody held stays owed": no end; the line names the
//     moment, C2's mark stays lit and unheld while C1's is dimmed, the way on stays
//     shut); go 2 goes back by the time door; in go 3 go 2's self holds C1's plate,
//     the player is on C2's in time, and leaves by the way on.
//  7  room 3 THEN: go 1 waits on bridge 1 THEN; go 2 throws the lever while it is
//     there: the bridge THEN goes down under the earlier self, and the universe
//     ends where that self is, THEN.
//  8  room 6, the wall (the found door lab's MODE 5): go 1 waits, then goes through D
//     into X; go 2 takes D before that and carries it off: the universe ends at the
//     tic go 1's self passes the empty frame.
//  9  the fight sealed: straight to H THEN; fd2 shut from E THEN by its release
//     button, then fd3, fd1, fd5 by USE at their faces:
//     E untaken (its tenants away, no shotgun or chaingun lying), H untaken, W taken;
//     a tenant of N put in H before fd5 shuts is sent home and still counts for the
//     exit, which stays shut.
// 10  the fight as found: straight to A; USE opens its door, nothing changed THEN, and
//     the player steps back (no shot): H's tenants are there and wake (when each does
//     is said), and they come into A.
// 11  the fight alone: MODE 3's fight from the passage behind room 6, to the exit.
// THEN is NOW + (0, 8192). Room 2 (floor 0): the lab's room 1 at (0, 0): N y 0..512,
// P x 192..320 over the trench y 512..832, F to 1152, G x 224..288 at y 1152..1168,
// the passage to 1296 (THEN to 1280); the doorway 102 (122 THEN) in N's east wall at
// y 192..256, the lever on that wall at y 264..328 (live THEN, seized NOW: thing
// 6031); cause 31; the player starts at (256, 64). Room 3 (floor -64): the near side
// y 1296..1616, trench 1 to 1936 (bridge 1 x 192..320), island 1 to 2256, trench 2
// to 2576, island 2 to 2896, trench 3 to 3216, the far side to 3536, the passage to
// 3664; all of it THEN too; the doorway 103 in island 1's east wall at y 2064..2128,
// the lever on that wall at y 2136..2200 (seized NOW: thing 6032); cause 32; the box
// west (x -400..-208, y 1360..1552); THEN's island 1 time door at (0, 8192 + 2096),
// its near side's at (0, 8192 + 1456). Room 4 (floor -128): the lab's room 2 moved
// 2368 north (the gate 601 at x 704, its window at x 704..720, y 3800..3848, its plate
// (1136, 3664), the way on 602 at x 1360..1376, the box y 3248..3440). Room 5 (floor
// -192): the near side x 1600..1920, C1 (611) at x 1920..1936, the middle to 2448,
// C2 (612) to 2464, the windows beside them at y 3800..3880, the far side x
// 2464..2784, y 2544..4976, the time door at (2784, 3760), C1's plate (2744, 2640),
// C2's (2744, 4880), the way on (613) at y 4976..4992, x 2592..2656; behind it the
// passage (x 2560..2688 north to 5120, east to 2992, south to 4672, east to 3840,
// north to the drop at y 4928). Room 6 (floor -256): the found door lab's room at
// (3520, 4928): A y 4928..5440, B to 5968, W in B's west wall at x 3504..3520, y
// 5696..5824 (a gate of cause 33, tag 632), straight across from the window; behind
// it the passage west, north and east (PASS7) to the fight; X x 4048..4304, y
// 5456..5968 east of B (its mouth in its south wall at x 4144..4208, P at (4120, 5828),
// the window x 4032..4048, y 5696..5824, the lever right beside it on X's face, y
// 5632..5696: stand at (4088, 5712) facing 211; NOW the seized lever, thing 6033; its
// time door at the north end of its east wall, y 5888..5952), time door 3 in B's west
// wall at y 5520..5584, F (105) in
// A's west wall at y 5312..5376, the clocked doorway (104) in A's east wall at y
// 5120..5184, S (631).
// Behind W the passage west, north to 6112 and east to the fight (floor -320; Fight()'s
// header has its plan).

class Map34Test : EventHandler
{
	const OFF = 8192;
	const FOOT = 8;             // on foot: a walk
	const RUN = 16;             // running
	const NOT_BEFORE = 175;     // the credit gates' 0:05 (room 4's, room 5's C1; the lab's own room: 0:10)
	const LEVER2 = 240;         // room 2: go 1's throw
	const T1 = 280;             // room 3: go 1's two throws (NOW is so at once: a walk over bridge 2 apart is enough)
	const T2 = 385;
	const WAIT5 = 640;          // room 5: go 1 sets out from the middle room for C2
	const RUN_PLATES = 140;     // room 5: from one plate to the other, running (2240 at 16 a tic)
	const SEIZED2 = 6031;       // the seized levers' things
	const SEIZED3 = 6032;
	const COL1 = 0x90B0FF;      // C1's colour (room 4's gate too), C2's
	const COL2 = 0xFFB070;
	// room 6, the found door (the found door lab's room, map_found.found_room, at (X6, Y6), floor -256; fight 6)
	const X6 = 3520;
	const Y6 = 4928;
	const CLOCK6 = 104;         // the fixed clocked doorway (124 THEN)
	const F6 = 105;             // F, the frame the found door hangs in (125 THEN)
	const S6TAG = 631;             // the shutter S's tag, the way on W's (the gate of cause CAUSE6)
	const W6TAG = 632;
	const CAUSE6 = 33;          // the gate's cause (its lever in X THEN), its seized lever's thing NOW
	const SEIZED6 = 6033;
	int tic, checks, fails, step, stage;
	AjarTimeHandler th;
	AjarThenHandler tn;
	AjarHandler h;
	AjarThenCause c2, c3;
	AjarCreditGate g4, g51, g52;
	AjarCreditWay w4, w5;
	int hold;
	double holdA;
	Vector2 startAt;
	int legKey, legNow, legAt;
	bool seen, paid1, paid2, selfThrough, mark1Lit, mark2Lit;
	int pdxSeen, pdxAt, doneAt, refusalsAt, owedAt, shimmersAt;
	// room 6
	AjarFoundDoor fd;
	AjarShutter shut6;
	AjarThenCause cz6;
	AjarPlate plate6;
	int inX1, onP1;
	bool shut6Before, carried6Then, left6;
	// the look (found.zs, R1): per go, the tics D hangs as found and looks plain, forty years old or neither; while
	// carried, the tics and those not plain; while it hangs THEN with its old door NOW, the tics and those not steady
	int lkGo, lkOld, lkPlain, lkBad, carriedTics, carriedBad, steadyTics, steadyBad;
	const STEADY = 128;         // hung THEN with its old door NOW, at least this many tics watched
	// the fight (tools/map_borrowed.py "the fight at the end"; leak.zs): A, H 1, E 2, W 3, N 4 (the source)
	const ZF = -320;
	const FD1 = 41;             // the fire doors' causes: fd1 41 .. fd5 45; fd4 held open THEN by the cables (46)
	AjarLeakHandler lk;
	bool aBreached, doorSeenOpen;
	int fightAt, hIn, heardAt, awakeAt;
	// the second version (2026-12-02): monsters come into A; the stand THEN by the clocked doorway without god mode
	bool mortal;
	int useAt, inAAt, standHealth, standThen, standMissiles, standSensed, standSeen;
	int fdUse[6], fdDown[6];         // the fight: tics of USE THEN on fd n, and of its leaf NOW down
	bool leavesChecked;
	int fd3UseAt, fd3OpenedAt, fd3ShutAgainAt, clearedAH, clearedElse;
	string clearedWhere;
	Actor survivor;             // N's last tenant (kept still while the rest are killed)

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	// the last line of a mode that does not leave the level (it ends in the paradox, or stands still)
	bool summed;
	void Sum() { if (summed) return; summed = true; Info(String.Format("checks %d, failed %d", checks, fails)); }

	double FZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.floorplane.ZAtPoint(s.centerspot); }
	double CZ(double x, double y) { Sector s = level.PointInSector((x, y)); return s.ceilingplane.ZAtPoint(s.centerspot); }
	double Bridge(int n) { return FZ(256, 1776 + (n - 1) * 640); }
	double BridgeT(int n) { return FZ(256, OFF + 1776 + (n - 1) * 640); }
	bool InThen(Actor a) { return a && tn && tn.when && tn.when.InThen(a.pos.xy); }
	bool Near(double a, double b) { return abs(a - b) < 0.5; }

	void Go(Actor mo, double x, double y, double ang)
	{
		mo.SetOrigin((x, y, FZ(x, y)), false);
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	// On foot towards p: true (and standing) once there. Through a portal: a p beyond it.
	bool To(Actor mo, Vector2 p, double speed = FOOT)
	{
		Vector2 d = p - mo.pos.xy;
		double n = d.Length();
		if (n <= speed) { mo.vel.xy = (0, 0); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		mo.vel.xy = d / n * speed;
		return false;
	}
	// the legs of this go's walk (by the test's own tic): Leg(n) while leg n is the one; Next() on to the next
	bool Leg(int n, int key)
	{
		if (key != legKey) { legKey = key; legNow = 0; legAt = tic; }
		return legNow == n;
	}
	void Next() { legNow++; legAt = tic; }
	void Leg2(Actor mo, int n, int key, Vector2 p, double speed = FOOT) { if (Leg(n, key) && To(mo, p, speed)) Next(); }
	int Since() { return tic - legAt; }

	// a real USE: the engine's own, looking where the player looks
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}

	int Room() { return th.goes ? th.fight : 0; }
	int GoNum() { return th.goes ? th.takes.Size() : 0; }
	AjarGhost Self(int i) { return i < th.ghosts.Size() ? th.ghosts[i] : null; }
	string Said() { return h.said; }
	bool SaidStarts(string s) { return h.said.IndexOf(s) == 0; }
	bool Plate(int tag, Actor mo) { return th.PdoxPlateNow(tag, mo); }
	string Moment(int ot) { return String.Format("%d:%02d", ot / 35 / 60, ot / 35 % 60); }
	string PassLine(int ot)
	{
		return String.Format("The gate let you through at %s of this go, and nobody held it open.\nSomebody must: in a later go, at that moment, stand on its plate.", Moment(ot));
	}
	string UnheldLine(int ot)
	{
		return String.Format("At %s the gate let your earlier self through, and again nobody held it open.\nSomebody still must: in a later go, at that moment, stand on its plate.", Moment(ot));
	}

	bool Nailed(int a, int b)
	{
		AjarFrame f = h.FindFrame(a), g = h.FindFrame(b);
		return f && g && f.door && g.door && f.door.nailer && g.door.nailer && f.door.IsClocked() && g.door.IsClocked();
	}

	AjarCreditGate Gate(int tag) { return th.PdoxGate(tag); }
	AjarCreditWay Way(int tag)
	{
		let it = ThinkerIterator.Create("AjarCreditWay");
		AjarCreditWay w;
		while (w = AjarCreditWay(it.Next())) if (w.args[0] == tag) return w;
		return null;
	}

	// the seized lever NOW (its thing's tid): the picture its line shows, and how often it was tried
	string SeizedTex(int tid)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 130 && l.args[0] == tid && l.sidedef[0]) return TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
		}
		return "none";
	}
	int SeizedUses(int tid)
	{
		let it = level.CreateActorIterator(tid, "AjarThenSeized");
		let s = AjarThenSeized(it.Next());
		return s ? s.uses : -1;
	}

	// a pickup of the class lying in the level (not in anybody's hands)
	bool Lying(class<Inventory> c)
	{
		let it = ThinkerIterator.Create(c);
		Inventory i;
		while (i = Inventory(it.Next())) if (!i.owner && i.pos.x < 4700) return true;      // rooms 2 to 6 (the fight's are its own)
		return false;
	}

	// the go bar's owed marks (table.zs): how many, and the e-th's first tic, end, colour
	AjarTable Bar() { return th.Table(); }
	// ... the mark of gate `tag` (the first; -1: none), and whether this go left it unheld (it stays lit), or it is dimmed
	int MarkOf(int tag) { let b = Bar(); for (int e = 0; b && e < b.oTag.Size(); e++) if (b.oTag[e] == tag) return e; return -1; }
	bool MarkUnheld(int e) { Bar(); return th.OwedUnheld(e); }
	bool MarkDim(int e) { Bar(); return th.OwedDim(e); }

	override void WorldUnloaded(WorldEvent e)
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "MAP34")) return;
		if (mode == 3) Check("levelLeft", e.NextMap ~== "MAP28" && th && th.won.Find(5) < th.won.Size() && th.won.Find(6) < th.won.Size() && stage == 6,
			String.Format("stage %d", stage));
		if (mode == 11) Check("fightLeftByTheExit", e.NextMap ~== "MAP28" && stage == 6);
		Sum();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // the next level is not to take the test up
	}

	override void WorldTick()
	{
		int mode = Mode();
		if (!mode || !(level.mapname ~== "MAP34")) return;
		if (level.totaltime > level.maptime + 10) return;
		th = AjarTimeHandler(EventHandler.Find("AjarTimeHandler"));
		tn = AjarThenHandler.Get();
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || !th || !tn || !h) return;
		if (!lk) lk = AjarLeakHandler(EventHandler.Find("AjarLeakHandler"));
		if (!c2) c2 = tn.FindCause(31);
		if (!c3) c3 = tn.FindCause(32);
		if (!g4) { g4 = Gate(601); g51 = Gate(611); g52 = Gate(612); w4 = Way(602); w5 = Way(613); }
		if (!fd)
		{
			fd = AjarFoundDoor.Of(F6);
			if (fd) fd.Know();
			let it = ThinkerIterator.Create("AjarShutter");
			AjarShutter a;
			while (a = AjarShutter(it.Next())) if (a.args[0] == S6TAG) shut6 = a;
			let pi = ThinkerIterator.Create("AjarPlate");
			AjarPlate pl;
			while (pl = AjarPlate(pi.Next())) if (pl.args[1] == S6TAG) plate6 = pl;
		}
		if (!cz6) cz6 = tn.FindCause(CAUSE6);
		int t = tic++;
		if (!th.paradox) { if (mortal) mo.player.cheats &= ~CF_GODMODE; else mo.player.cheats |= CF_GODMODE; }
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) %s room=%d go=%d ot=%d at=%d selves=%d causes=%d,%d bridges=%d,%d,%d THEN %d,%d,%d owed=%d..%d paradox=%d health=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, InThen(mo) ? "THEN" : "NOW", Room(), GoNum(), th.ot, th.at, th.GhostsHere(),
				c2 ? c2.setting : -1, c3 ? c3.setting : -1, Bridge(1), Bridge(2), Bridge(3), BridgeT(1), BridgeT(2), BridgeT(3),
				th.PdoxOwedFirst(0), th.PdoxOwedLast(0), th.paradoxes, mo.health);
		if (th.paradox && !pdxSeen) { pdxSeen = t; pdxAt = th.ot; Info(String.Format("the universe ended at t=%d ot=%d go=%d copy=%d", t, th.ot, th.takes.Size(), th.paradoxCopy)); }
		if (mode == 1) Views(mo, t);
		else if (mode == 3) Walkthrough(mo, t);
		else if (mode == 4) EarlyThrow(mo, t);
		else if (mode == 5) Alone(mo, t);
		else if (mode == 6) Rushed(mo, t);
		else if (mode == 7) ThenUnder(mo, t);
		else if (mode == 8) Wall6(mo, t);
		else if (mode == 9) Sealed(mo, t);
		else if (mode == 10) AsFoundFight(mo, t);
		else if (mode == 11) FightAlone(mo, t);
	}
	// MODE 11: the fight alone, as MODE 3 plays it from the passage behind room 6 (for tuning: a minute, not eight)
	void FightAlone(PlayerPawn mo, int t)
	{
		if (t == 3) { Go(mo, 3776, 6000, 90); stage = 3; }
		if (t < 4) return;
		if (stage == 3)
		{
			Leg2(mo, 0, 110, (3776, 6048));
			if (Leg(1, 110) && To(mo, (5400, 6048))) { stage = 5; fightAt = t; }
		}
		if (stage >= 5) Fight(mo, t);
		if (t % 35 == 0) Info(String.Format("t=%d leg %d at (%d,%d) %s", t, legNow, mo.pos.x, mo.pos.y, InThen(mo) ? "THEN" : "NOW"));
	}

	// ======================================================================================
	// MODE 3: the walk-through
	void Walkthrough(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (th.paradox)
		{
			if (t == pdxSeen) Check("noParadoxOnTheWay", false, String.Format("room %d go %d ot %d why \"%s\"", r, g, o, th.paradoxWhy));
			return;
		}
		if (t == 0) startAt = mo.pos.xy;
		if (t == 3)
			Check("startsInRoom2NoWeaponsAbout", r == 2 && g == 1 && abs(startAt.x - 256) < 1 && abs(startAt.y - 64) < 1 && !mo.FindInventory("Shotgun")
				&& !Lying("Weapon") && !Lying("Ammo")
				&& g4.user_colour == COL1 && g51.user_colour == COL1 && g52.user_colour == COL2,
				String.Format("room %d go %d started at (%d,%d), colours %x %x %x", r, g, startAt.x, startAt.y, g4.user_colour, g51.user_colour, g52.user_colour));
		// --- room 2, go 1: THEN through the doorway to the lever, thrown by USE at LEVER2; out by N THEN's time door
		if (r == 2 && g == 1)
		{
			if (o == 5) Check("room2Begun", c2.setting == 0 && FZ(256, 672) == 0 && FZ(256, OFF + 672) == 0 && CZ(256, 1160) == 0 && CZ(256, OFF + 1160) == 0
				&& Nailed(102, 122) && SeizedTex(SEIZED2) == "AJ34RU" && c2.user_snapnow == 1,
				String.Format("bridge %d THEN %d, gate %d THEN %d, lever NOW %s", FZ(256, 672), FZ(256, OFF + 672), CZ(256, 1160), CZ(256, OFF + 1160), SeizedTex(SEIZED2)));
			Leg2(mo, 0, key, (440, 224));
			if (Leg(1, key) && (!InThen(mo) ? To(mo, (600, 224)) : true)) Next();
			Leg2(mo, 2, key, (440, OFF + 224));
			if (Leg(3, key) && To(mo, (480, OFF + 296)))
			{
				Check("r2go1AtTheLeverOnFoot", o < LEVER2 - 60, String.Format("ot %d", o));
				mo.angle = 0;
				Next();
			}
			if (o == LEVER2) { mo.angle = 0; shimmersAt = tn.shimmers; PressUse(mo); }
			if (o == LEVER2 + 1)
			{
				Check("r2go1ThrewByUse", c2.setting == 1 && th.logs[0].cTic.Size() == 1 && th.logs[0].cTic[0] == LEVER2
					&& SaidStarts("The lever is thrown at 0:06 of this go."), Said());
				Check("r2nowAtOnceThenMoving", Near(FZ(256, 672), -96) && Near(CZ(256, 1160), 128) && FZ(256, OFF + 672) > -6 && CZ(256, OFF + 1160) < 6
					&& tn.shimmers == shimmersAt,
					String.Format("NOW bridge %d gate %d, THEN bridge %d gate %d, shimmers %d (none: the player is THEN)", FZ(256, 672), CZ(256, 1160), FZ(256, OFF + 672), CZ(256, OFF + 1160), tn.shimmers - shimmersAt));
			}
			if (o == LEVER2 + 2) Check("r2seizedLeverFollows", SeizedTex(SEIZED2) == "AJ34RUN", SeizedTex(SEIZED2));
			if (o == LEVER2 + 33) Check("r2thenBridgeMovingInFront", FZ(256, OFF + 672) < -30 && FZ(256, OFF + 672) > -66, String.Format("THEN bridge %d", FZ(256, OFF + 672)));
			if (o == LEVER2 + 66) Check("r2thenArrivedIn64", Near(FZ(256, OFF + 672), -96) && CZ(256, OFF + 1160) >= 127.5,
				String.Format("THEN bridge %d gate %d", FZ(256, OFF + 672), CZ(256, OFF + 1160)));
			if (o > LEVER2 + 66 && Leg(4, key) && To(mo, (-40, OFF + 256))) Next();
		}
		// --- room 2, go 2: out of the box; the earlier self seen through the doorway; across P before the throw
		if (r == 2 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				doneAt = th.pdxDone;
				Check("r2backAtGo2", th.at == 1 && c2.setting == 0 && FZ(256, 672) == 0 && FZ(256, OFF + 672) == 0 && CZ(256, 1160) == 0 && CZ(256, OFF + 1160) == 0
					&& th.GhostsHere() == 1 && SeizedTex(SEIZED2) == "AJ34RU", SeizedTex(SEIZED2));
			}
			if (o >= 3) Leg2(mo, 0, key, (100, 224));
			if (Leg(1, key))
			{
				mo.angle = 0;
				FLineTraceData ld;
				mo.LineTrace(0, 1200, 0, 0, 32, data: ld);
				if (e && ld.HitType == TRACE_HitActor && ld.HitActor == e && InThen(e)) seen = true;
				if (o == 70) { Check("r2earlierSelfSeenThroughTheDoorway", seen); Next(); }
			}
			Leg2(mo, 2, key, (256, 470));
			if (Leg(3, key) && To(mo, (256, 1100)))
			{
				Check("r2go2CrossedBeforeTheThrow", o < LEVER2 && abs(mo.pos.z) < 1 && c2.setting == 0, String.Format("ot %d", o));
				Next();
			}
			if (o == LEVER2) shimmersAt = tn.shimmers;
			if (o == LEVER2 + 1)
				Check("r2earlierSelfThrowsNowAtOnceWithAShimmer", c2.setting == 1 && th.pdxDone == doneAt + 1 && Near(FZ(256, 672), -96) && Near(CZ(256, 1160), 128)
					&& FZ(256, OFF + 672) > -6 && tn.shimmers == shimmersAt + 1 && level.maptime - tn.shimmerAt <= 2 && !InThen(mo),
					String.Format("NOW bridge %d gate %d, THEN bridge %d, shimmers +%d", FZ(256, 672), CZ(256, 1160), FZ(256, OFF + 672), tn.shimmers - shimmersAt));
			if (o == LEVER2 + 70) Check("r2gateOpenBridgeGone", CZ(256, 1160) >= 127 && FZ(256, 672) <= -95 && mo.pos.y > 1000);
			if (o > LEVER2 + 71 && Leg(4, key)) To(mo, (256, 1420));
		}
		// --- room 3, go 1: over bridge 1, the seized lever NOW tried, THEN through the doorway, the lever by USE at T1 and T2, out THEN
		if (r == 3 && g == 1)
		{
			if (o == 5) Check("room3Begun", th.won.Find(2) < th.won.Size() && c3.setting == 0 && Bridge(1) == -64 && Bridge(2) == -160 && Bridge(3) == -64
				&& BridgeT(1) == -64 && BridgeT(2) == -160 && BridgeT(3) == -64 && Nailed(103, 123) && SeizedTex(SEIZED3) == "AJ34RU",
				String.Format("bridges %d %d %d THEN %d %d %d", Bridge(1), Bridge(2), Bridge(3), BridgeT(1), BridgeT(2), BridgeT(3)));
			Leg2(mo, 0, key, (256, 1580));
			Leg2(mo, 1, key, (256, 2000));
			if (Leg(2, key) && To(mo, (470, 2168))) { mo.angle = 0; PressUse(mo); Next(); }
			if (Leg(3, key) && Since() == 2)
			{
				Check("r3seizedLeverNowSaysItsLine", c3.setting == 0 && Said() == "Seized with rust. It has not moved in years." && SeizedUses(SEIZED3) == 1
					&& Bridge(1) == -64 && !InThen(mo), Said());
				Next();
			}
			Leg2(mo, 4, key, (440, 2096));
			if (Leg(5, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 6, key, (440, OFF + 2096));
			if (Leg(7, key) && To(mo, (480, OFF + 2168)))
			{
				Check("r3go1AtTheLeverOnFoot", o < T1 - 40 && InThen(mo), String.Format("ot %d", o));
				mo.angle = 0;
				Next();
			}
			if (o == T1 || o == T2) { mo.angle = 0; PressUse(mo); }
			if (o == T1 + 1)
			{
				Check("r3firstThrowByUse", c3.setting == 1 && SaidStarts("The lever is thrown at 0:08 of this go."), Said());
				Check("r3nowAtOnceThenNotYet", Near(Bridge(1), -160) && Near(Bridge(2), -64) && Near(Bridge(3), -160) && BridgeT(1) > -70 && BridgeT(2) < -154 && BridgeT(3) > -70,
					String.Format("bridges %d %d %d THEN %d %d %d", Bridge(1), Bridge(2), Bridge(3), BridgeT(1), BridgeT(2), BridgeT(3)));
			}
			if (o == T1 + 2) Check("r3seizedLeverFollows", SeizedTex(SEIZED3) == "AJ34RUN", SeizedTex(SEIZED3));
			if (o == T1 + 33) Check("r3thenBridgesMovingInFront", BridgeT(1) < -100 && BridgeT(1) > -125 && BridgeT(2) > -125 && BridgeT(2) < -100,
				String.Format("THEN %d %d %d", BridgeT(1), BridgeT(2), BridgeT(3)));
			if (o == T1 + 66) Check("r3thenArrivedIn64", Near(BridgeT(1), -160) && Near(BridgeT(2), -64) && Near(BridgeT(3), -160),
				String.Format("THEN %d %d %d", BridgeT(1), BridgeT(2), BridgeT(3)));
			if (o == T2 + 1) Check("r3secondThrowPutsItBack", c3.setting == 0 && th.logs[0].cTic.Size() == 2 && SaidStarts("The lever is thrown at 0:11 of this go.")
				&& Near(Bridge(1), -64) && Near(Bridge(2), -160) && Near(Bridge(3), -64), Said());
			if (o == T2 + 2) Check("r3seizedLeverBack", SeizedTex(SEIZED3) == "AJ34RU", SeizedTex(SEIZED3));
			if (o > T2 + 2 && Leg(8, key) && To(mo, (-40, OFF + 2096))) Next();
		}
		// --- room 3, go 2: bridge 1 before T1, bridge 2 between the throws, bridge 3 after
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				doneAt = th.pdxDone;
				Check("r3backAtGo2", th.at == 1 && c3.setting == 0 && Bridge(1) == -64 && Bridge(2) == -160 && Bridge(3) == -64 && BridgeT(1) == -64 && th.GhostsHere() == 1
					&& th.logs[0].cTic.Size() == 2);
			}
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1560));
			if (Leg(2, key) && o >= 170) Next();                // behind its earlier self, which is THEN by now
			if (Leg(3, key) && To(mo, (256, 2200)))
			{
				Check("r3go2OnIsland1BeforeT1", o < T1 && c3.setting == 0 && abs(mo.pos.z + 64) < 1 && e && InThen(e), String.Format("ot %d", o));
				Next();
			}
			if (o == T1) shimmersAt = tn.shimmers;
			if (o == T1 + 1) Check("r3selfThrowsAtT1NowAtOnceShimmer", c3.setting == 1 && th.pdxDone == doneAt + 1 && Near(Bridge(2), -64) && tn.shimmers == shimmersAt + 1,
				String.Format("bridge 2 %d shimmers +%d", Bridge(2), tn.shimmers - shimmersAt));
			if (Leg(4, key) && o > T1 && Bridge(2) >= -64.5) Next();
			if (Leg(5, key) && To(mo, (256, 2650)))
			{
				Check("r3go2OnIsland2BeforeT2", o > T1 && o < T2 && c3.setting == 1 && abs(mo.pos.z + 64) < 1, String.Format("ot %d", o));
				Next();
			}
			if (o == T2 + 1) Check("r3selfThrowsAtT2", c3.setting == 0 && th.pdxDone == doneAt + 2 && !th.pdxMimes && Near(Bridge(3), -64));
			if (Leg(6, key) && o > T2 && Bridge(3) >= -64.5) Next();
			if (Leg(7, key) && To(mo, (256, 3300)))
			{
				Check("r3go2OnTheFarSide", o > T2 && abs(mo.pos.z + 64) < 1 && !th.paradox, String.Format("ot %d z %d", o, mo.pos.z));
				Next();
			}
			if (Leg(8, key)) To(mo, (256, 3760));
		}
		// --- room 4 (the lab's room 2): go 1 tries the window, refused, through on credit (its moment said), refused at the way on, out
		if (r == 4 && g == 1)
		{
			if (o == 3) Check("room4Begun", th.won.Find(3) < th.won.Size() && g4 && w4 && g4.IsShut() && th.PdoxWayOpen(602) && th.PdoxOwedFirst(0) < 0);
			if (Leg(0, key) && To(mo, (620, 3760))) Next();
			if (Leg(1, key) && Since() == 10)
			{
				Check("r4gateRefusesBeforeFive", g4.IsShut() && Said() == "This gate opens no sooner than 0:05." && th.PdoxOwedFirst(0) < 0, Said());
				Next();
			}
			Leg2(mo, 2, key, (660, 3824));
			if (Leg(3, key))
			{
				mo.angle = 0; mo.vel.xy = (FOOT, 0);
				if (Since() == 25)
				{
					Check("r4nothingPassesTheWindow", mo.pos.x <= 704 - 16 + 0.5 && mo.pos.x > 680 && abs(mo.pos.z + 128) < 1, String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
					Next();
				}
			}
			Leg2(mo, 4, key, (620, 3760));
			if (Leg(5, key) && o >= NOT_BEFORE + 5) Next();
			if (Leg(6, key) && To(mo, (790, 3760)))
			{
				int n = th.logs[0].owed.Size();
				Check("r4throughOnCreditItsMomentSaid", n >= 4 && n <= 9 && th.PdoxOwedFirst(0) >= NOT_BEFORE && Said() == PassLine(th.PdoxOwedFirst(0)),
					String.Format("owed %d..%d (%d) said \"%s\"", th.PdoxOwedFirst(0), th.PdoxOwedLast(0), n, Said()));
				Next();
			}
			if (Leg(7, key) && To(mo, (1330, 3760))) Next();
			if (Leg(8, key) && Since() == 5)
			{
				Check("r4wayOnShutToTheGoInDebt", w4.IsShut() && !th.PdoxWayOpen(602) && Said() == "Not yet: the gate has still to be held open for the self who came through it.", Said());
				Next();
			}
			Leg2(mo, 9, key, (1040, 3760));
			Leg2(mo, 10, key, (1040, 3668));
			if (Leg(11, key)) To(mo, (1040, 3518));
		}
		// --- room 4, go 2: from the box to the plate, held for the earlier self, out by the way on to room 5
		if (r == 4 && g == 2)
		{
			int first = th.PdoxOwedFirst(0), last = th.PdoxOwedLast(0);
			AjarGhost e = Self(0);
			if (o == 2)
			{
				Check("r4debtKeptAtGo2", th.at == 1 && th.GhostsHere() == 1 && first > 0 && g4.IsShut() && w4.IsShut());
				let b = Bar();
				Check("r4barMarkInItsColour", b && b.on && b.oFrom.Size() == 1 && b.oFrom[0] == first && b.oTo[0] == last + 1 && b.oCol[0] == COL1 && b.oRows == 1,
					b ? String.Format("marks %d, %d..%d colour %x", b.oFrom.Size(), b.oFrom.Size() ? b.oFrom[0] : -1, b.oFrom.Size() ? b.oTo[0] : -1, b.oFrom.Size() ? b.oCol[0] : 0) : "no table");
			}
			if (o >= 3) Leg2(mo, 0, key, (1040, 3618));
			Leg2(mo, 1, key, (1136, 3664));
			if (Leg(2, key)) { Check("r4go2OnThePlateInTime", Plate(601, mo) && o < first, String.Format("ot %d, owed from %d", o, first)); paid1 = true; Next(); }
			if (o >= first && o <= last && !Plate(601, mo)) paid1 = false;
			if (o == last) mark1Lit = Bar().oFrom.Size() == 1 && o < Bar().oTo[0];
			if (o == last + 1) Check("r4barMarkOutWhenPaid", mark1Lit && o >= Bar().oTo[0] && paid1 && !th.paradox);
			if (Leg(3, key) && o > last && e && !g4.Holds(e)) Next();
			Leg2(mo, 4, key, (1136, 3728));
			if (Leg(5, key) && To(mo, (1300, 3760)))
			{
				Check("r4paidTheWayOnOpens", paid1 && th.PdoxWayOpen(602) && !th.paradox);
				Next();
			}
			if (Leg(6, key)) To(mo, (1700, 3760));
		}
		// --- room 5, go 1: C1's window tried, C1 after 0:05, a wait in the middle room (C2's window tried), C2, out by the time door
		if (r == 5 && g == 1)
		{
			if (o == 3) refusalsAt = th.pdxRefusals;
			if (o == 3) Check("room5Begun", th.won.Find(4) < th.won.Size() && g51 && g52 && w5 && g51.IsShut() && g52.IsShut() && th.PdoxWayOpen(613)
				&& th.PdoxOwedFirst(0) < 0);
			Leg2(mo, 0, key, (1880, 3840));
			if (Leg(1, key))
			{
				mo.angle = 0; mo.vel.xy = (FOOT, 0);
				if (Since() == 20)
				{
					Check("r5nothingPassesC1sWindow", mo.pos.x <= 1920 - 16 + 0.5 && mo.pos.x > 1890 && th.pdxRefusals == refusalsAt && g51.IsShut(),
						String.Format("at (%d,%d)", mo.pos.x, mo.pos.y));
					Next();
				}
			}
			if (Leg(2, key) && To(mo, (1840, 3760))) Next();
			if (Leg(3, key) && Since() == 10)
			{
				Check("r5c1RefusesBeforeFive", g51.IsShut() && Said() == "This gate opens no sooner than 0:05." && th.pdxRefusals == refusalsAt + 1, Said());
				Next();
			}
			if (Leg(4, key) && o >= NOT_BEFORE + 5) Next();
			if (Leg(5, key) && To(mo, (2100, 3760)))
			{
				int n = th.PdoxOwedCount(0, 611);
				Check("r5throughC1OnCreditItsMomentSaid", n >= 4 && n <= 9 && th.PdoxOwedFirstOf(0, 611) >= NOT_BEFORE && !th.PdoxOwedCount(0, 612)
					&& Said() == PassLine(th.PdoxOwedFirstOf(0, 611)), String.Format("owed %d..%d (%d) said \"%s\"", th.PdoxOwedFirstOf(0, 611), th.PdoxOwedLastOf(0, 611), n, Said()));
				owedAt = th.pdxPassSaid;
				Next();
			}
			if (Leg(6, key) && To(mo, (2400, 3840))) Next();
			if (Leg(7, key))
			{
				mo.angle = 0; mo.vel.xy = (FOOT, 0);
				if (Since() == 20)
				{
					Check("r5nothingPassesC2sWindow", mo.pos.x <= 2448 - 16 + 0.5 && mo.pos.x > 2410 && g52.IsShut() && !th.PdoxOwedCount(0, 612),
						String.Format("at (%d,%d)", mo.pos.x, mo.pos.y));
					Next();
				}
			}
			if (Leg(8, key) && To(mo, (2300, 3760))) Next();
			if (Leg(9, key) && o >= WAIT5)
			{
				Check("r5waitedInTheMiddleC2Shut", g52.IsShut() && g51.IsShut() && !th.PdoxOwedCount(0, 612));
				Next();
			}
			if (Leg(10, key) && To(mo, (2560, 3760)))
			{
				int n = th.PdoxOwedCount(0, 612);
				Check("r5throughC2OnCreditNoWait", n >= 4 && n <= 9 && th.PdoxOwedFirstOf(0, 612) >= WAIT5 && th.pdxRefusals == refusalsAt + 1 && th.pdxPassSaid == owedAt + 1
					&& th.PdoxOwedFirstOf(0, 612) - th.PdoxOwedLastOf(0, 611) > RUN_PLATES + 12 && Said() == PassLine(th.PdoxOwedFirstOf(0, 612)),
					String.Format("C2 owed %d..%d (%d), C1's last %d, said \"%s\"", th.PdoxOwedFirstOf(0, 612), th.PdoxOwedLastOf(0, 612), n, th.PdoxOwedLastOf(0, 611), Said()));
				Next();
			}
			if (Leg(11, key) && To(mo, (2740, 3760)))
			{
				Check("r5wayOnShutToGo1", w5.IsShut() && !th.PdoxWayOpen(613));
				Next();
			}
			if (Leg(12, key)) To(mo, (2860, 3760));
		}
		// --- room 5, go 2: C1's plate, then running to C2's, both held; the marks go out as paid; out by the way on
		if (r == 5 && g == 2)
		{
			int f1 = th.PdoxOwedFirstOf(0, 611), l1 = th.PdoxOwedLastOf(0, 611), f2 = th.PdoxOwedFirstOf(0, 612), l2 = th.PdoxOwedLastOf(0, 612);
			AjarGhost e = Self(0);
			if (o == 2)
			{
				Check("r5bothDebtsKeptAtGo2", th.at == 1 && th.GhostsHere() == 1 && f1 > 0 && f2 > l1 && g51.IsShut() && g52.IsShut() && w5.IsShut());
				let b = Bar();
				bool ok = b && b.on && b.oFrom.Size() == 2 && b.oRows == 2;
				for (int i = 0; ok && i < 2; i++)
				{
					bool c1 = b.oTag[i] == 611;
					ok = (c1 ? b.oFrom[i] == f1 && b.oTo[i] == l1 + 1 && b.oCol[i] == COL1 && b.oRow[i] == 0
						: b.oTag[i] == 612 && b.oFrom[i] == f2 && b.oTo[i] == l2 + 1 && b.oCol[i] == COL2 && b.oRow[i] == 1);
				}
				Check("r5barMarksEachGateInItsColour", ok, b ? String.Format("marks %d rows %d", b.oFrom.Size(), b.oRows) : "no table");
			}
			if (o >= 3) Leg2(mo, 0, key, (2700, 3760));
			Leg2(mo, 1, key, (2744, 2640));
			if (Leg(2, key)) { Check("r5onC1sPlateInTime", Plate(611, mo) && o < f1, String.Format("ot %d, owed from %d", o, f1)); paid1 = true; Next(); }
			if (o >= f1 && o <= l1 && !Plate(611, mo)) paid1 = false;
			if (o == l1) { let b = Bar(); mark1Lit = o < b.oTo[0] && o < b.oTo[1]; }
			if (o == l1 + 1) { let b = Bar(); int i = b.oTag[0] == 611 ? 0 : 1; Check("r5c1MarkOutWhenPaidC2sLit", mark1Lit && o >= b.oTo[i] && o < b.oTo[1 - i] && paid1); }
			if (Leg(3, key) && o > l1 && e && !g51.Holds(e)) Next();
			if (Leg(4, key) && To(mo, (2744, 4880), RUN))
			{
				Check("r5onC2sPlateInTimeRunning", Plate(612, mo) && o < f2 - 12, String.Format("ot %d, owed from %d", o, f2));
				paid2 = true;
				Next();
			}
			if (o >= f2 && o <= l2 && !Plate(612, mo)) paid2 = false;
			if (e && e.pos.x - e.radius > 2464 && o <= l2 + 4) selfThrough = true;
			if (o == l2) Check("r5wayShutWhileOwed", !th.PdoxWayOpen(613));
			if (o == l2 + 1) { let b = Bar(); Check("r5bothMarksOutWhenPaid", o >= b.oTo[0] && o >= b.oTo[1] && paid2); }
			if (Leg(5, key) && o > l2 && e && !g52.Holds(e)) Next();
			if (Leg(6, key) && Since() == 4)
			{
				Check("r5oneLaterSelfPaysBoth", paid1 && paid2 && selfThrough && th.PdoxWayOpen(613) && !th.paradox && !th.logs[1].owed.Size(),
					String.Format("paid %d %d through %d", paid1, paid2, selfThrough));
				Next();
			}
			Leg2(mo, 7, key, (2624, 4930));
			if (Leg(8, key)) To(mo, (2624, 5160));
		}
		if (r == 0 && stage == 0 && th.won.Find(4) < th.won.Size() && mo.pos.x > 1300 && mo.pos.x < 1700 && mo.pos.y < 4000) To(mo, (1700, 3760));     // room 4 to room 5: out of every room
		if (r == 0 && stage == 0 && mo.pos.y > 4992)
		{
			stage = 2;
			Check("room5OverByTheWayOn", th.won.Find(5) < th.won.Size() && !th.goes && !th.paradox);
		}
		// the passage round to room 6, and the drop into its near side
		if (r == 0 && stage == 2)
		{
			Leg2(mo, 0, 100, (2624, 5056));
			Leg2(mo, 1, 100, (2928, 5056));
			Leg2(mo, 2, 100, (2928, 4736));
			Leg2(mo, 3, 100, (3776, 4736));
			if (Leg(4, 100)) To(mo, (3776, 5000));
		}
		if (r == 6 && stage == 2) stage = 4;
		if (r == 6) Walk6(mo, t);
		if (!th.goes && stage == 4 && !left6 && mo.pos.x < X6 && mo.pos.y > Y6 + 700 && mo.pos.y < Y6 + 1000)
		{
			left6 = true;
			stage = 3;
			Check("room6LeftByW", th.won.Find(6) < th.won.Size() && cz6.setting == 1 && Gate6Open(false) && !th.paradox && !fd.walls);
		}
		// behind room 6's way on: west, north and east to the drop into the fight's approach A
		if (stage == 3)
		{
			Leg2(mo, 0, 111, P6(-80, 832));
			Leg2(mo, 1, 111, (X6 - 80, 6048));
			Leg2(mo, 2, 111, (3776, 6048));
			if (Leg(3, 111) && To(mo, (5400, 6048))) { stage = 5; fightAt = t; }
		}
		if (stage >= 5) Fight(mo, t);
	}

	// ======================================================================================
	// The fight at the end (leak.zs's rules): A the approach (5280..5792, 5728..6128; the hub's, region 1), H 1
	// (5280..6304, 4752..5712), E 2 (6320..6704, 4752..5136), W 3 (4752..5264, 4752..5712), N 4 the source
	// (4752..6704, 4224..4736), floor -320. A's door into H at x 5312..5440 (y 5712..5728), the window x 5504..5760;
	// the clocked doorway (106, 126 THEN) in A's east wall at y 5888..5952, NOW the pocket x 5744..5792 before it (its
	// lines block monsters, shots and sight); the fire plan on that wall at y 5976..6104. fd1 H|N x 5760..5888 y 4752;
	// fd2 E|N x 6464..6592 y 4752; fd3 H|E x 6304 y 4864..4992; fd4 W|N x 4928..5056 y 4752 (held); fd5 H|W x 5280 y
	// 5184..5312. The exit door (Map34Exit) x 5696..5824, y 4200..4216, the exit line at y 4112.
	AjarThenCause FireCause(int n) { return tn.FindCause(FD1 + n - 1); }
	bool InBox(Actor a, double x1, double y1, double x2, double y2) { return a.pos.x > x1 && a.pos.x < x2 && a.pos.y > y1 && a.pos.y < y2; }
	bool InA(Actor a) { return InBox(a, 5280, 5728, 5792, 6128); }
	bool InH(Actor a) { return InBox(a, 5280, 4752, 6304, 5712); }
	// a region's tenants: alive and there (not in limbo), alive and away, all
	int Tenants(int n, int how)
	{
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if (lk.tenantRegion[i] != n || !a || a.health <= 0) continue;
			if (how == 2 || (how == 0) == !lk.isAway[i]) k++;
		}
		return k;
	}
	// tenants of other regions alive in H (roamed in while its doors stood open)
	int Strays()
	{
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if (lk.tenantRegion[i] != 1 && a && a.health > 0 && !lk.isAway[i] && InH(a)) k++;
		}
		return k;
	}
	// live monsters NOW in A, in H (any monster, tenant or not); those in A
	int LiveIn(bool a, bool hub, out string where)
	{
		int k = 0;
		where = "";
		let it = ThinkerIterator.Create("Actor");
		Actor m;
		while (m = Actor(it.Next()))
		{
			if (!m.bIsMonster || m.health <= 0 || !((a && InA(m)) || (hub && InH(m)))) continue;
			k++;
			if (k <= 4) where.AppendFormat(" %s (%d,%d)", m.GetClassName(), m.pos.x, m.pos.y);
		}
		return k;
	}
	int InACount() { string w; return LiveIn(true, false, w); }
	int Placed(int n) { int k = 0; for (int i = 0; i < lk.tenants.Size(); i++) if (lk.tenantRegion[i] == n) k++; return k; }
	int Awake(int n)
	{
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if (lk.tenantRegion[i] == n && a && a.health > 0 && !lk.isAway[i] && a.target) k++;
		}
		return k;
	}
	// an item of a kind lying (shown, to be picked up) in a box
	bool ItemThere(class<Inventory> c, double x1, double y1, double x2, double y2)
	{
		let it = ThinkerIterator.Create(c);
		Inventory i;
		while (i = Inventory(it.Next())) if (!i.owner && !i.bInvisible && i.bSpecial && InBox(i, x1, y1, x2, y2)) return true;
		return false;
	}
	// a region's tenants killed, those there (not `all`: those in limbo too); not `spare`
	void Kill(PlayerPawn mo, int n, bool all = false, Actor spare = null)
	{
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if ((n == 0 || lk.tenantRegion[i] == n) && a && a != spare && a.health > 0 && (all || !lk.isAway[i])) a.DamageMobj(mo, mo, a.health + 1000, 'None', DMG_FORCED);
		}
	}
	// any monster in the player's way (within 72) is killed: the walk is the doors' test, not a fight (not N's last);
	// counted, and where (none may be in A or H: once H is untaken nothing is there to kill)
	void Clear(PlayerPawn mo)
	{
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if (!a || a == survivor || a.health <= 0 || lk.isAway[i] || mo.Distance2D(a) >= 72 + a.radius) continue;
			if (InA(a) || InH(a)) { clearedAH++; clearedWhere = clearedWhere .. String.Format(" %s (%d,%d) of %d", a.GetClassName(), a.pos.x, a.pos.y, lk.tenantRegion[i]); }
			else clearedElse++;
			a.DamageMobj(mo, mo, a.health + 1000, 'None', DMG_FORCED);
		}
	}
	// the leaves NOW of the fire doors shut THEN by USE (fd5, fd1, fd3): each down (its ceiling at its floor) within the
	// leak's move time (leak.zs MOVE_TICS 64) and a margin of 36 of its USE; fd2's and fd4's still stand open
	const LEAF_TICS = 100;
	void LeavesTick()
	{
		static const int LX[] = { 0, 5824, 0, 6312, 0, 5272 };
		static const int LY[] = { 0, 4744, 0, 4928, 0, 5248 };
		for (int n = 1; n <= 5; n += 2)
			if (fdUse[n] && !fdDown[n] && CZ(LX[n], LY[n]) <= ZF + 0.5) { fdDown[n] = tic; Info(String.Format("fd%d's leaf NOW down %d tics after USE THEN", n, tic - fdUse[n])); }
		if (leavesChecked || !fdUse[3] || ((!fdDown[1] || !fdDown[3] || !fdDown[5]) && tic - fdUse[3] < LEAF_TICS + 1)) return;
		leavesChecked = true;
		bool ok = true;
		for (int n = 1; n <= 5; n += 2) ok = ok && fdDown[n] && fdDown[n] - fdUse[n] <= LEAF_TICS;
		Check("nowLeavesOfFd1Fd3Fd5DownFd2Fd4Open", ok && CZ(6528, 4744) >= ZF + 127.5 && CZ(4992, 4744) >= ZF + 127.5,
			String.Format("down after USE: fd1 %d, fd3 %d, fd5 %d tics (at most %d); open over the floor: fd2 %d, fd4 %d", fdDown[1] ? fdDown[1] - fdUse[1] : -1,
				fdDown[3] ? fdDown[3] - fdUse[3] : -1, fdDown[5] ? fdDown[5] - fdUse[5] : -1, LEAF_TICS, CZ(6528, 4744) - ZF, CZ(4992, 4744) - ZF));
	}
	// fd3's leaf NOW, opened by the player's USE: when it is seen open, when down again
	void Fd3Tick()
	{
		if (fd3UseAt && !fd3OpenedAt && IsOpen(6312, 4928)) fd3OpenedAt = tic;
		if (fd3OpenedAt && !fd3ShutAgainAt && CZ(6312, 4928) <= ZF + 0.5) fd3ShutAgainAt = tic;
	}
	// a Doom door (a fire door shut THEN, or A's door): USE at it only while it is shut and still (USE at one open or
	// opening shuts it again)
	void OpenIfShut(PlayerPawn mo, double x, double y, double ang)
	{
		mo.angle = ang;
		Sector s = level.PointInSector((x, y));
		if (CZ(x, y) < ZF + 8 && !s.ceilingdata) PressUse(mo);
	}
	bool IsOpen(double x, double y) { return CZ(x, y) > ZF + 72; }
	bool ExitOpen() { return CZ(5760, 4208) > ZF + 56; }
	bool ExitShut() { return CZ(5760, 4208) < ZF + 1; }
	bool HeldSaid()
	{
		let it = level.CreateActorIterator(46, "AjarLeakHeld");
		let a = AjarLeakHeld(it.Next());
		return a && a.said > 0;
	}
	string Regions() { return String.Format("taken H %d E %d W %d N %d; H's tenants %d there %d away (%d placed); fd %d %d %d %d %d", lk.IsTaken(1), lk.IsTaken(2), lk.IsTaken(3), lk.IsTaken(4), Tenants(1, 0), Tenants(1, 1), Placed(1), FireCause(1).setting, FireCause(2).setting, FireCause(3).setting, FireCause(4).setting, FireCause(5).setting); }
	string ExitState()
	{
		let ex = Map34Exit.Get();
		return ex ? String.Format("exit %s (handler: open %d, N's alive %d, refusals %d), N's tenants %d alive (%d away)", ExitOpen() ? "open" : ExitShut() ? "shut" : "moving", ex.open, ex.Alive(), ex.refusals, Tenants(4, 2), Tenants(4, 1)) : "no Map34Exit";
	}
	// THEN: through the clocked doorway from A NOW (`back` false) or back from A THEN; true once over
	bool Through(PlayerPawn mo, bool back)
	{
		if (InThen(mo) != back) return true;
		To(mo, (5850, 5920 + (back ? OFF : 0)));
		return false;
	}

	// The stand in A THEN by the clocked doorway (MODE 3's fight): what of the fight NOW reaches the player there.
	// Each tic: monsters THEN, monsters' missiles THEN, monsters whose AjarSense makes for the doorway (106 NOW, 126
	// THEN), monsters that see the player.
	void StandTick(PlayerPawn mo)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (a.bMissile && InThen(a) && a.target && a.target.bIsMonster) standMissiles++;
			if (!a.bIsMonster || a.health <= 0) continue;
			if (InThen(a)) standThen++;
			if (a.target == mo && a.CheckSight(mo)) standSeen++;
			let s = AjarSense(a.FindInventory("AjarSense"));
			if (s && s.via && (s.via.GetID(0) == 106 || s.via.GetID(0) == 126)) standSensed++;
		}
	}
	// from A THEN, a hitscan shot of the player's straight at the doorway: what it hits NOW
	void ShotAtTheDoorway(PlayerPawn mo)
	{
		mo.angle = 0;
		mo.pitch = 0;
		int hp0 = 0, inLine = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || InThen(a)) continue;
			hp0 += a.health;
			if (InA(a) && abs(a.pos.y - 5920) < a.radius + 8) inLine++;
		}
		FLineTraceData d;
		mo.LineTrace(0, 4096, 0, 0, mo.height / 2, data: d);
		Actor puff;
		int dmg;
		[puff, dmg] = mo.LineAttack(0, 4096, 0, 20, 'Hitscan', "BulletPuff");
		int hp1 = 0;
		it = ThinkerIterator.Create("Actor");
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && !InThen(a)) hp1 += a.health;
		bool stopped = puff && !InThen(puff) && puff.pos.x > 5736 && puff.pos.x < 5792 && puff.pos.y > 5880 && puff.pos.y < 5960;
		Check("thenShotAtTheDoorwayHurtsNoneNow", hp1 == hp0 && !dmg && stopped,
			String.Format("monsters' hp NOW %d before, %d after; damage %d; the puff at %s; the trace: hit type %d at (%d,%d), %d portals; monsters NOW in its line in A %d",
				hp0, hp1, dmg, puff ? String.Format("(%d,%d) %s", puff.pos.x, puff.pos.y, InThen(puff) ? "THEN" : "NOW") : "none", d.HitType, d.HitLocation.x, d.HitLocation.y, d.NumPortals, inLine));
	}

	// MODE 3's fight (the second version): as found all four regions taken, the horde in H, the exit shut; A's door
	// opened, the player runs to the doorway's pocket and monsters come into A; THEN through the doorway, a stand of 350
	// tics without god mode (nothing of the fight reaches the player), a shot at the doorway; fd4 says why it stays open,
	// fd5, fd1, fd3 shut by USE; NOW at once H untaken and nobody alive in A or H; through H into E (the shotgun and the
	// chaingun), back, into W, N: all but one of N's killed, the exit shut and its line; the last: the exit opens; out
	void Fight(PlayerPawn mo, int t)
	{
		int K = 700;
		if (Leg(0, K))
		{
			string w;
			Check("fightAsFound", lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && lk.IsTaken(4) && Tenants(1, 0) == Placed(1) && Placed(1) >= 32
				&& !Tenants(1, 1) && Tenants(2, 0) >= 4 && ItemThere("Shotgun", 6320, 4752, 6704, 5136) && !th.goes && InA(mo) && abs(mo.pos.z - ZF) < 1
				&& !LiveIn(true, false, w) && ExitShut(), Regions() .. "; " .. ExitState());
			Next();
		}
		Leg2(mo, 1, K, (5376, 5776));
		if (Leg(2, K)) { OpenIfShut(mo, 5376, 5720, 270); useAt = tic; inAAt = 0; Next(); }
		if (legKey == K && legNow >= 3 && legNow <= 6 && !inAAt && InACount()) { inAAt = tic; Info(String.Format("the first monster in A %d tics after USE", tic - useAt)); }
		if (legKey == K && legNow >= 3 && legNow <= 6 && IsOpen(5376, 5720)) doorSeenOpen = true;
		// back from the door to the doorway's line, in view of the door; once it is open, a shot's noise (as the player
		// would fire into the hub); held until a monster is in A; then a run for the doorway's pocket
		Leg2(mo, 3, K, (5376, 5920));
		if (Leg(4, K))
		{
			mo.angle = 270;
			if (IsOpen(5376, 5720) && !heardAt) { heardAt = tic; mo.A_AlertMonsters(); Info(String.Format("A's door open %d tics after USE: a shot's noise; H awake %d of %d", tic - useAt, Awake(1), Tenants(1, 0))); }
			if (inAAt || tic - useAt >= 140)
			{
				Check("monstersIntoA", inAAt && inAAt - useAt <= 140 && doorSeenOpen && Awake(1) > 0,
					String.Format("the first in A %d tics after USE; in A now %d; H awake %d of %d; door seen open %d", inAAt ? inAAt - useAt : -1, InACount(), Awake(1), Tenants(1, 0), doorSeenOpen));
				Next();
			}
		}
		Leg2(mo, 5, K, (5768, 5920), RUN);                       // to the pocket before the clocked doorway
		if (Leg(6, K) && Through(mo, false)) Next();
		if (Leg(7, K) && To(mo, (5700, OFF + 5920))) { mortal = true; standHealth = mo.health; Next(); }
		if (Leg(8, K))
		{
			mo.vel.xy = (0, 0);
			mo.angle = 0;
			StandTick(mo);
			if (Since() == 300) ShotAtTheDoorway(mo);
			if (Since() == 350)
			{
				mortal = false;
				Check("thenStandUntouched", InThen(mo) && mo.health == standHealth && mo.health > 0 && !standThen && !standMissiles && !standSensed && !standSeen,
					String.Format("health %d (was %d); monster-tics THEN %d, their missiles THEN %d, sensing through the doorway %d, seeing the player %d; in A NOW %d",
						mo.health, standHealth, standThen, standMissiles, standSensed, standSeen, InACount()));
				Next();
			}
		}
		Leg2(mo, 9, K, (5376, OFF + 5780));
		Leg2(mo, 10, K, (5376, OFF + 5640));
		Leg2(mo, 11, K, (5330, OFF + 5248));
		Leg2(mo, 12, K, (5180, OFF + 5248));
		Leg2(mo, 13, K, (4992, OFF + 4796));
		if (Leg(14, K)) { mo.angle = 270; PressUse(mo); Next(); }
		if (Leg(15, K) && Since() == 2)
		{
			Check("thenFd4HeldByTheCables", Said() == "The cables hold it open." && HeldSaid() && FireCause(4).setting == 1, String.Format("said \"%s\"", Said()));
			Next();
		}
		Leg2(mo, 16, K, (5180, OFF + 5248));
		Leg2(mo, 17, K, (5322, OFF + 5248));
		if (Leg(18, K)) { mo.angle = 180; PressUse(mo); fdUse[5] = tic; Next(); }
		Leg2(mo, 19, K, (5824, OFF + 4796));
		if (Leg(20, K)) { mo.angle = 270; PressUse(mo); fdUse[1] = tic; Next(); }
		Leg2(mo, 21, K, (6262, OFF + 4928));
		if (Leg(22, K)) { mo.angle = 0; PressUse(mo); fdUse[3] = tic; Next(); }
		if (legKey == K && legNow >= 19 && legNow <= 33) LeavesTick();
		if (Leg(23, K) && Since() == 1)
		{
			string w;
			int live = LiveIn(true, true, w);
			Check("thenUseShutsFd1Fd3Fd5", FireCause(1).setting == 0 && FireCause(3).setting == 0 && FireCause(5).setting == 0 && FireCause(2).setting == 1 && FireCause(4).setting == 1, Regions());
			Check("nowAtOnceHUntakenNobodyInAOrH", !lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && lk.IsTaken(4) && !Tenants(1, 0) && Tenants(1, 1) > 0 && !live,
				String.Format("%s; live monsters in A or H %d:%s; kept out so far %d", Regions(), live, w, lk.keptOut));
			Next();
		}
		Leg2(mo, 24, K, (5376, OFF + 5640));
		Leg2(mo, 25, K, (5376, OFF + 5800));
		Leg2(mo, 26, K, (5730, OFF + 5920));
		if (Leg(27, K) && Through(mo, true)) Next();
		Leg2(mo, 28, K, (5376, 5776));
		if (Leg(29, K)) { OpenIfShut(mo, 5376, 5720, 270); if (IsOpen(5376, 5720)) Next(); }
		Leg2(mo, 30, K, (5376, 5600));
		if (Leg(31, K))
		{
			string w;
			Check("hNowUntakenNobodyThere", !lk.IsTaken(1) && !Tenants(1, 0) && !LiveIn(true, true, w),
				String.Format("%s; other tenants in H %d;%s", Regions(), Strays(), w));
			Next();
		}
		Leg2(mo, 32, K, (6262, 4928));
		if (Leg(33, K)) { if (!fd3UseAt && CZ(6312, 4928) < ZF + 8) fd3UseAt = tic; OpenIfShut(mo, 6312, 4928, 0); if (IsOpen(6312, 4928)) Next(); }
		if (Leg(34, K) && To(mo, (6400, 4928)))
		{
			Check("eTakenItsTenantsAndGuns", lk.IsTaken(2) && Tenants(2, 0) > 0 && ItemThere("Shotgun", 6320, 4752, 6704, 5136) && ItemThere("Chaingun", 6320, 4752, 6704, 5136),
				String.Format("E's tenants %d of %d alive (the rest dead before the player came)", Tenants(2, 0), Placed(2)));
			Kill(mo, 2);
			Next();
		}
		if (legNow >= 28 && legKey == K) Clear(mo);     // (a tenant of W or N that walked in by a door opened NOW)
		Leg2(mo, 35, K, (6400, 5072));
		Leg2(mo, 36, K, (6464, 4880));
		if (Leg(37, K))
		{
			Check("eShotgunAndChaingunTaken", mo.FindInventory("Shotgun") && mo.FindInventory("Chaingun"));
			Next();
		}
		if (legKey == K && legNow >= 33 && legNow <= 39) Fd3Tick();
		Leg2(mo, 38, K, (6364, 4928));
		// in E by fd3, out of its leaf's way: the leaf opened NOW by USE (leg 33) shuts again by itself, a Doom door's
		if (Leg(39, K) && (fd3ShutAgainAt || Since() >= 400))
		{
			Check("nowFd3OpensByUseAndShutsItself", fd3UseAt && fd3OpenedAt && fd3ShutAgainAt && FireCause(3).setting == 0,
				String.Format("USE at t=%d, open at %d, shut again at %d (%d tics after USE); THEN fd3's setting %d", fd3UseAt, fd3OpenedAt, fd3ShutAgainAt,
					fd3ShutAgainAt ? fd3ShutAgainAt - fd3UseAt : -1, FireCause(3).setting));
			Next();
		}
		if (Leg(40, K)) { OpenIfShut(mo, 6312, 4928, 180); if (IsOpen(6312, 4928)) Next(); }
		Leg2(mo, 41, K, (6200, 4928));
		Leg2(mo, 42, K, (5322, 5248));
		if (Leg(43, K)) { OpenIfShut(mo, 5272, 5248, 180); if (IsOpen(5272, 5248)) Next(); }
		if (Leg(44, K) && To(mo, (5180, 5248)))
		{
			Check("wTaken", lk.IsTaken(3) && Tenants(3, 0) > 0, String.Format("W's tenants %d of %d alive", Tenants(3, 0), Placed(3)));
			Kill(mo, 3);
			Next();
		}
		Leg2(mo, 45, K, (4992, 4900));
		if (Leg(46, K) && To(mo, (4992, 4680)))
		{
			// all of N's but its tenant furthest east (kept still: it is the test's, not the fight's)
			for (int i = 0; i < lk.tenants.Size(); i++)
			{
				Actor a = lk.tenants[i];
				if (lk.tenantRegion[i] == 4 && a && a.health > 0 && (!survivor || a.pos.x > survivor.pos.x)) survivor = a;
			}
			Check("nTaken", lk.IsTaken(4) && Tenants(4, 0) > 0 && survivor && ExitShut(), String.Format("N's tenants %d of %d alive; %s", Tenants(4, 0), Placed(4), ExitState()));
			if (survivor) { survivor.Deactivate(null); survivor.target = null; }
			Kill(mo, 4, true, survivor);
			Next();
		}
		if (Leg(47, K) && Since() == 35)
		{
			Check("exitShutWhileOneOfNLives", ExitShut() && survivor && survivor.health > 0 && Tenants(4, 2) == 1, ExitState());
			Next();
		}
		Leg2(mo, 48, K, (5760, 4256));
		if (Leg(49, K)) { mo.angle = 270; PressUse(mo); Next(); }
		if (Leg(50, K) && Since() == 2)
		{
			let ex = Map34Exit.Get();
			Check("exitDoorSaysWhyShut", Said() == "The way out stays shut while this hall's tenants live." && ExitShut() && ex && ex.refusals > 0,
				String.Format("said \"%s\"; %s", Said(), ExitState()));
			if (survivor) survivor.DamageMobj(mo, mo, survivor.health + 1000, 'None', DMG_FORCED);
			Next();
		}
		if (Leg(51, K) && (ExitOpen() || Since() >= 70))
		{
			Check("noScriptKillInAOrHAfterTheFlip", !clearedAH, String.Format("killed by the script in A or H after the flip: %d%s; elsewhere in the player's way: %d", clearedAH, clearedWhere, clearedElse));
			let ex = Map34Exit.Get();
			Check("exitOpensWhenNIsDead", ExitOpen() && ex && ex.open && ex.openedAt > 0 && Said() == "The way out is open." && !Tenants(4, 2),
				String.Format("%d tics after the last; said \"%s\"; %s", Since(), Said(), ExitState()));
			Next();
		}
		if (Leg(52, K)) { stage = 6; To(mo, (5760, 4000)); }
	}

	// MODE 9: sealed. Straight to H THEN: into E THEN by fd3, fd2 shut there; back, fd3, fd1, fd5 shut: E untaken
	// (nothing of it there NOW, no shotgun lying), H untaken, W taken (fd4). Before fd5 shuts, a tenant of N is put in H
	// NOW: when H goes untaken it is sent home, and it still counts for the exit
	Actor stray;
	void Sealed(PlayerPawn mo, int t)
	{
		int K = 900;
		if (t == 3) { Go(mo, 5376, OFF + 5600, 270); Leg(0, K); Next(); }
		if (t < 4) return;
		Leg2(mo, 1, K, (6200, OFF + 4928));
		Leg2(mo, 2, K, (6420, OFF + 4928));
		Leg2(mo, 3, K, (6624, OFF + 4796));        // fd2 by its release button on E's face (x 6592..6656), not its leaf
		if (Leg(4, K)) { mo.angle = 270; PressUse(mo); Next(); }
		Leg2(mo, 5, K, (6420, OFF + 4928));
		Leg2(mo, 6, K, (6262, OFF + 4928));
		if (Leg(7, K)) { mo.angle = 0; PressUse(mo); Next(); }
		Leg2(mo, 8, K, (5824, OFF + 4796));
		if (Leg(9, K)) { mo.angle = 270; PressUse(mo); Next(); }
		Leg2(mo, 10, K, (5322, OFF + 5248));
		if (Leg(11, K))
		{
			// one of N's tenants, at home, put in H NOW (where it could have walked by fd1 while that stood open)
			for (int i = 0; !stray && i < lk.tenants.Size(); i++)
			{
				Actor a = lk.tenants[i];
				if (lk.tenantRegion[i] == 4 && a && a.health > 0 && !lk.isAway[i] && a is "DoomImp") stray = a;
			}
			if (stray) { stray.SetOrigin((5800, 5200, ZF), false); stray.ClearInterpolation(); }
			Info(String.Format("an imp of N's put in H at (5800,5200): %s; %s", stray ? "yes" : "none found", ExitState()));
			mo.angle = 180;
			PressUse(mo);
			Next();
		}
		if (Leg(12, K) && Since() == 2)
		{
			Check("sealedAllButFd4Shut", FireCause(1).setting == 0 && FireCause(2).setting == 0 && FireCause(3).setting == 0 && FireCause(5).setting == 0 && FireCause(4).setting == 1, Regions());
			Check("sealedEUntakenNoShotgun", !lk.IsTaken(2) && !Tenants(2, 0) && Tenants(2, 1) > 0 && !ItemThere("Shotgun", 6320, 4752, 6704, 5136)
				&& !ItemThere("Chaingun", 6320, 4752, 6704, 5136), String.Format("E's tenants %d there, %d away", Tenants(2, 0), Tenants(2, 1)));
			Check("sealedHUntakenWTaken", !lk.IsTaken(1) && lk.IsTaken(3) && lk.IsTaken(4) && Tenants(3, 0) > 0, Regions());
			let ex = Map34Exit.Get();
			Check("nTenantInHSentHomeStillCounts", stray && stray.health > 0 && !InH(stray) && ex && !ex.open && ExitShut() && ex.Alive() == Tenants(4, 2) && ex.Alive() == Placed(4)
				&& lk.keptOut > 0, String.Format("the imp %s at (%d,%d); kept out %d; %s", stray ? "alive" : "none", stray ? stray.pos.x : 0, stray ? stray.pos.y : 0, lk.keptOut, ExitState()));
			Next();
		}
		if (Leg(13, K) && Since() == 70)
		{
			Check("sealedStill", !lk.IsTaken(2) && !Tenants(2, 0) && !ItemThere("Shotgun", 6320, 4752, 6704, 5136) && stray && !InH(stray) && ExitShut());
			Sum();
			Next();
		}
	}

	// MODE 10: as found. Straight to A by its door, nothing changed THEN: USE opens it, the player steps back (no
	// shot fired); H's tenants are there, they wake (which and when: how soon they see the player), and come into A
	void AsFoundFight(PlayerPawn mo, int t)
	{
		if (t == 3) Go(mo, 5376, 5776, 270);
		if (t < 4) return;
		// after USE the player steps back to the doorway's line (as MODE 3), facing the door: standing at the door,
		// the hub's demons bite from the doorway and nobody comes in
		if (t <= 10 || To(mo, (5376, 5920))) mo.vel.xy = (0, 0);
		mo.angle = 270;
		if (t == 10)
		{
			Check("asFoundAllTaken", lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && lk.IsTaken(4) && Tenants(1, 0) == Placed(1) && Placed(1) >= 32 && !Awake(1) && ExitShut(),
				Regions() .. "; " .. ExitState());
			PressUse(mo);
		}
		if (t > 10 && !doorSeenOpen && IsOpen(5376, 5720)) { doorSeenOpen = true; heardAt = t; Info(String.Format("A's door open at t=%d", t)); }
		if (t > 10 && Awake(1) > hIn)
		{
			hIn = Awake(1);
			if (!awakeAt) awakeAt = t;
			Info(String.Format("H awake %d of %d at t=%d", hIn, Tenants(1, 0), t));
		}
		if (t > 10 && !inAAt && InACount()) { inAAt = t; Info(String.Format("the first monster in A at t=%d, %d tics after USE", t, t - 10)); }
		if (t == 10 + 140)
		{
			Check("asFoundHordeAwakeAndInA", Tenants(1, 0) + InACount() >= 1 && Awake(1) > 0 && lk.IsTaken(1) && inAAt > 0,
				String.Format("%d there, %d awake (the first %d tics after USE), the first in A %d tics after USE, in A now %d", Tenants(1, 0), Awake(1), awakeAt ? awakeAt - 10 : -1, inAAt ? inAAt - 10 : -1, InACount()));
			Sum();
		}
	}

	// ======================================================================================
	// Room 6, the found door (the found door lab's room: foundtest.zs, its order one), at (X6, Y6). Since 2026-12-02
	// the way on W is a gate of cause CAUSE6 whose lever is in the booth X THEN (seized NOW); X is east of B with a
	// barred window between them.
	Vector2 P6(double x, double y) { return (X6 + x, Y6 + y); }
	Vector2 T6(double x, double y) { return (X6 + x, Y6 + OFF + y); }
	AjarDoor D6() { return fd.door; }
	AjarFrame FNow() { return fd.fNow; }
	AjarFrame FThen() { return fd.fThen; }
	// in X (or its mouth's recess, or its time door's), at either time
	bool InX(Actor a) { return a && a.pos.x > X6 + 520 && a.pos.y - (InThen(a) ? OFF : 0) > Y6 + 456; }
	// the gate W: how open (its ceiling over its floor), NOW or THEN
	const USEANG6 = 211;        // the way one faces to use the lever from its stand P6(568, 784): the gate in the same look
	double Gate6H(bool atThen) { Vector2 g = atThen ? T6(-8, 832) : P6(-8, 832); return CZ(g.x, g.y) - FZ(g.x, g.y); }
	bool Gate6Open(bool atThen) { return Gate6H(atThen) >= 127; }
	bool Gate6Shut(bool atThen) { return Gate6H(atThen) <= 1; }
	string Gate6() { return String.Format("cause %d, W NOW %d THEN %d", cz6 ? cz6.setting : -1, Gate6H(false), Gate6H(true)); }
	int OldCount()
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (d.IsOld()) n++;
		return n;
	}
	// D hangs in F NOW as found, a plain door as any hung one (AJD3, glow 80, the surround of X's mouth young)
	bool AsFound() { return fd.asFound && D6().frame == FNow() && LookOf(D6(), true) == 0 && !D6().IsOld() && !D6().bInvisible; }
	// the surround of X's mouth NOW: "Q" (forty years), "" (young), or what else its colour's wall is
	string SurroundAge()
	{
		Line l = h.FindLine(fd.farNow);
		string base = String.Format("AJTR%d", D6().Colour());
		for (int k = 0; l && k < 2; k++)
		{
			Sector sc = k ? l.backsector : l.frontsector;
			for (int i = 0; sc && i < sc.lines.Size(); i++)
				for (int sd = 0; sd < 2; sd++)
				{
					Side side = sc.lines[i].sidedef[sd];
					for (int part = Side.top; side && part <= Side.bottom; part++)
					{
						string n = TexMan.GetName(side.GetTexture(part));
						if (n.Left(base.Length()) ~== base) return n.Mid(base.Length());
					}
				}
		}
		return "?";
	}
	// a shown door's look: 1 forty years old (AJQ3, glow 40), 0 plain (AJD3, glow 80), -1 neither; `around`: the
	// surround of X's mouth NOW goes with it
	int LookOf(AjarDoor d, bool around)
	{
		if (!d || d.bInvisible) return -1;
		string a = around ? SurroundAge() : "";
		if (d.sprite == Actor.GetSpriteIndex('AJQ3') && d.glowR == 40 && (!around || a ~== "Q")) return 1;
		if (d.sprite == Actor.GetSpriteIndex('AJD3') && d.glowR == 80 && (!around || a == "")) return 0;
		return -1;
	}
	string LookState()
	{
		return String.Format("plain %d old %d neither %d; now %d (sprite %s glow %d surround '%s')", lkPlain, lkOld, lkBad,
			LookOf(D6(), true), D6().sprite == Actor.GetSpriteIndex('AJQ3') ? "AJQ3" : D6().sprite == Actor.GetSpriteIndex('AJD3') ? "AJD3" : "other",
			D6().glowR, SurroundAge());
	}
	// each tic of room 6, before the walk
	void LookWatch()
	{
		int g = GoNum();
		if (g != lkGo) { lkGo = g; lkOld = lkPlain = lkBad = 0; }
		if (th.ot >= 1 && fd.asFound && D6().frame == FNow())
		{
			int l = LookOf(D6(), true);
			if (l == 1) lkOld++;
			else if (l == 0) lkPlain++;
			else lkBad++;
		}
		if (h.carried == D6())
		{
			carriedTics++;
			if (D6().sprite != Actor.GetSpriteIndex('AJD3') || !D6().bInvisible || D6().glowR) carriedBad++;
		}
		if (D6().frame == FThen() && fd.OldNow())
		{
			steadyTics++;
			AjarDoor o = FNow().door;
			if (D6().sprite != Actor.GetSpriteIndex('AJD3') || D6().glowR != 80 || D6().bInvisible || LookOf(o, true) != 1) steadyBad++;
		}
	}
	// as found, plain at every tic watched in this go (at least n of them), never anything else
	bool PlainSteady(int n) { return lkPlain >= n && !lkOld && !lkBad; }
	bool HungThen()
	{
		AjarDoor o = FNow().door;
		return D6().frame == FThen() && fd.Kept() && fd.OldNow() && o.args[0] == fd.farNow && D6().args[0] == fd.farThen && o.oldYears == 40
			&& h.FindLine(fd.farNow) && !(h.FindLine(fd.farNow).flags & Line.ML_BLOCKING);
	}
	void Stand(Actor mo) { mo.vel.xy = (0, 0); }
	// through F (D or its old door) into X, at the player's time; out of X by D's mouth into A (by F)
	bool IntoX(Actor mo) { if (InX(mo)) { Stand(mo); return true; } To(mo, InThen(mo) ? T6(-60, 416) : P6(-60, 416)); return false; }
	bool OutOfX(Actor mo) { if (!InX(mo)) { Stand(mo); return true; } To(mo, InThen(mo) ? T6(656, 500) : P6(656, 500)); return false; }
	bool ToThen6(Actor mo) { if (InThen(mo)) { Stand(mo); return true; } To(mo, P6(600, 224)); return false; }
	bool ToNow6(Actor mo) { if (!InThen(mo)) { Stand(mo); return true; } To(mo, T6(600, 224)); return false; }

	// go 1 of order one: through D into X (`seized`: tries the seized lever NOW), on P until `till`, out by X's time
	// door (`wait`: stands until then)
	void Go1Of6(PlayerPawn mo, int key, int wait, int till, bool seized = false)
	{
		int o = th.ot;
		if (Leg(0, key) && o >= wait && To(mo, P6(40, 416))) Next();
		if (Leg(1, key) && IntoX(mo)) { inX1 = o; Info(String.Format("room 6 go 1 into X at ot %d", o)); Next(); }
		if (Leg(2, key) && (!seized || To(mo, P6(568, 784))))
		{
			if (seized) { mo.angle = USEANG6; PressUse(mo); }
			Next();
		}
		if (Leg(3, key) && (!seized || Since() == 2))
		{
			if (seized)
				Check("r6seizedLeverNow", Said() == "Seized with rust. It has not moved in years." && SeizedUses(SEIZED6) == 1 && SeizedTex(SEIZED6) == "AJ34RU"
					&& !cz6.setting && Gate6Shut(false), String.Format("said \"%s\", %s, the lever %s", Said(), Gate6(), SeizedTex(SEIZED6)));
			Next();
		}
		if (Leg(4, key) && To(mo, P6(600, 900))) { onP1 = o; Next(); }
		if (Leg(5, key) && Since() == 15)
		{
			Check("r6go1OnPHoldsS", plate6.pressed && shut6.IsOpen() && !th.paradox, String.Format("ot %d S %.2f", o, shut6.Opened()));
			Next();
		}
		if (Leg(6, key) && o >= till) Next();
		Leg2(mo, 7, key, P6(740, 992));
		if (Leg(8, key)) To(mo, P6(840, 992));       // into X's time door: the box, a new go
	}

	// a later go out of the box into A (by time door 1), when `ready`
	void OutOfBox6(PlayerPawn mo, int key, int n, bool ready)
	{
		if (th.ot == 3) Go(mo, X6 - 240, Y6 + 256, 0);
		if (Leg(n, key) && ready && th.ot > 3 && To(mo, P6(60, 256))) Next();
	}

	// MODE 3's room 6: the lab's order one. Go 1 through D into X, tries the seized lever, on P a long while, out by
	// X's time door. Go 2 waits until the earlier self has gone through D; takes D (its line), carries it THEN
	// through the clocked doorway, hangs it in F THEN (its line; the old door in F NOW), through it into X THEN,
	// throws the lever (and twice more: W shut again, open again), back out, USE at D THEN (it stays), back NOW (the
	// old door rusted); through S while the earlier self stands on P; through W; out.
	void Walk6(PlayerPawn mo, int t)
	{
		int g = GoNum(), o = th.ot, key = 60 + g;
		LookWatch();
		if (g == 1)
		{
			if (o == 140) Check("r6foundPlainSteady", AsFound() && PlainSteady(130), LookState());
			if (o == 3)
				Check("room6Begun", th.goes && th.fight == 6 && Nailed(CLOCK6, CLOCK6 + 20) && AsFound() && !FThen().door && !OldCount() && shut6.IsShut()
					&& Gate6Shut(false) && Gate6Shut(true) && !cz6.setting && SeizedTex(SEIZED6) == "AJ34RU" && !fd.Kept() && th.pdxClock && mo.pos.z < -192,
					String.Format("D %d asFound %d at (%d,%d,%d); %s", D6().frame ? D6().frame.args[0] : 0, fd.asFound, mo.pos.x, mo.pos.y, mo.pos.z, Gate6()));
			Go1Of6(mo, key, 0, 1000, true);
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			if (o == 2)
			{
				Check("r6doorsAsFoundAtGo2", D6().frame == FNow() && !FThen().door && !OldCount() && fd.asFound && th.at == 1 && th.GhostsHere() == 1
					&& shut6.IsShut() && Gate6Shut(false) && !cz6.setting && !h.carried);
				shut6Before = true;
			}
			if (o == 4) Check("r6foundLookAgain", AsFound());
			if (o == 50) Check("r6foundPlainAgainAtGo2", AsFound() && PlainSteady(45), LookState());
			if (o == inX1 + 2) Check("r6selfThroughDNoWall", e && InX(e) && !th.paradox && !fd.walls, e ? String.Format("self at (%d,%d)", e.pos.x, e.pos.y) : "no self");
			if (o == onP1 + 20)
				Check("r6wShutWhileSHeldLeverNot", shut6.IsOpen() && plate6.pressed && e && InX(e) && !cz6.setting && Gate6Shut(false) && Gate6Shut(true), Gate6());
			if (shut6Before && !cz6.setting && !Gate6Shut(false)) shut6Before = false;
			OutOfBox6(mo, key, 0, e && InX(e));
			Leg2(mo, 1, key, P6(40, 416));
			if (Leg(2, key))
			{
				mo.angle = 180;
				PressUse(mo);
				Next();
			}
			if (Leg(3, key) && Since() == 2)
			{
				Check("r6takenAsAnyDoor", h.carried == D6() && !D6().frame && !FNow().door && fd.takenSays == 1
					&& Said() == "This door was found hanging.\nNobody has hung it yet.", String.Format("said \"%s\"", Said()));
				Next();
			}
			Leg2(mo, 4, key, P6(440, 224));
			if (Leg(5, key) && ToThen6(mo)) { carried6Then = h.carried == D6(); Next(); }
			Leg2(mo, 6, key, T6(40, 416));
			if (Leg(7, key))
			{
				Check("r6carriedPlain",carriedTics > 30 && !carriedBad && h.carried == D6(), String.Format("carried %d tics, %d not plain", carriedTics, carriedBad));
				mo.angle = 180;
				PressUse(mo);
				Next();
			}
			if (Leg(8, key) && Since() == 2)
			{
				Check("r6carriedThroughTheDoorway", carried6Then && InThen(mo));
				Check("r6hungThenOldDoorNow", HungThen() && !h.carried && fd.hungSays == 1
					&& Said() == "Forty years on it still hangs there: the door you found.", String.Format("said \"%s\"", Said()));
				Next();
			}
			// through D THEN into X THEN, to the lever: thrown, again (W shut again), and a third time
			if (Leg(9, key) && IntoX(mo)) { Check("r6intoXThenByD", InThen(mo) && InX(mo) && D6().frame == FThen() && !th.paradox); Next(); }
			Leg2(mo, 10, key, T6(568, 784));
			if (Leg(11, key))
			{
				Check("r6wShutUntilTheThrow", shut6Before && Gate6Shut(false) && Gate6Shut(true) && !cz6.setting, Gate6());
				mo.angle = USEANG6;
				PressUse(mo);
				Next();
			}
			if (Leg(12, key) && Since() == 2)
			{
				double hT = Gate6H(true);
				Check("r6leverThrownNowOpenAtOnceThenMoving", cz6.setting == 1 && Gate6Open(false) && hT > 0 && hT < 64 && SeizedTex(SEIZED6) == "AJ34RUN"
					&& SaidStarts("The lever is thrown at "), String.Format("%s; said \"%s\"; the seized lever %s", Gate6(), Said(), SeizedTex(SEIZED6)));
				Next();
			}
			if (Leg(13, key) && Since() == 70) { Check("r6gateThenOpenAfterItsTravel", Gate6Open(true) && Gate6Open(false), Gate6()); mo.angle = USEANG6; PressUse(mo); Next(); }
			if (Leg(14, key) && Since() == 2)
			{
				Check("r6leverThrownTwiceWShutAgain", !cz6.setting && Gate6Shut(false) && Gate6H(true) > 64 && SeizedTex(SEIZED6) == "AJ34RU", Gate6());
				Next();
			}
			if (Leg(15, key) && Since() == 70) { mo.angle = USEANG6; PressUse(mo); Next(); }
			if (Leg(16, key) && Since() == 70) { Check("r6thrownAThirdTimeOpen", cz6.setting == 1 && Gate6Open(false) && Gate6Open(true), Gate6()); Next(); }
			if (Leg(17, key) && OutOfX(mo)) Next();
			Leg2(mo, 18, key, T6(40, 416));
			if (Leg(19, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(20, key) && Since() == 2)
			{
				Check("r6foundDoorStaysThen", HungThen() && !h.carried && fd.staysSays == 1 && Said() == "It will hang here for forty years.\nYou have already found it.",
					String.Format("said \"%s\"", Said()));
				Next();
			}
			Leg2(mo, 21, key, T6(440, 224));
			if (Leg(22, key) && ToNow6(mo)) Next();
			Leg2(mo, 23, key, P6(40, 416));
			if (Leg(24, key))
			{
				mo.angle = 180;
				PressUse(mo);
				Next();
			}
			if (Leg(25, key) && Since() == 2)
			{
				Check("r6oldDoorRusted", Said() == "Rusted to its frame." && !h.carried && fd.OldNow() && D6().frame == FThen() && LookOf(FNow().door, true) == 1,
					String.Format("said \"%s\"", Said()));
				Next();
			}
			Leg2(mo, 26, key, P6(256, 470));
			if (Leg(27, key))
			{
				Check("r6sHeldByTheEarlierSelf", shut6.IsOpen() && plate6.pressed && e && InX(e) && !plate6.On(mo), String.Format("ot %d", o));
				Info(String.Format("room 6 go 2 at S at ot %d (the self on P from ot %d to 1000)", o, onP1));
				Next();
			}
			Leg2(mo, 28, key, P6(256, 700));
			Leg2(mo, 29, key, P6(40, 832));
			if (Leg(30, key) && Since() == 5)
			{
				Check("r6wayOpenByTheLever", Gate6Open(false) && cz6.setting == 1 && fd.Kept() && !th.paradox && !fd.walls, Gate6());
				Check("r6hungThenSteady", steadyTics >= STEADY && !steadyBad, String.Format("%d tics hung THEN, %d not steady", steadyTics, steadyBad));
				Next();
			}
			if (Leg(31, key)) To(mo, P6(-80, 832));      // through W: out of the room (Walkthrough goes on)
		}
	}

	// ======================================================================================
	// MODE 8: room 6, the wall (the lab's MODE 5). Go 1 waits, then walks through D into X. Go 2 takes D first and
	// carries it off: the universe ends at the tic the self passes F, as in the lab.
	void Wall6(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, X6 + 256, Y6 + 64, 90);
		if (th.paradox)
		{
			Stand(mo);
			if (t == pdxSeen + 5)
			{
				Check("r6selfThroughAnEmptyFrameEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && fd.walls == 1 && fd.wallGo == 1
					&& abs(fd.wallAt - inX1) <= 1 && pdxAt == fd.wallAt + 1 && mo.health <= 0 && h.carried == D6() && !FNow().door
					&& th.paradoxWhy == "You changed the past, and your earlier self walked through a door\nthat was not there. This timeline cannot be."
					&& th.paradoxAt.x > X6 + 520 && th.fight == 6,
					String.Format("wall at ot %d (go 1 into X at %d), ended at %d, at (%d,%d)", fd.wallAt, inX1, pdxAt, th.paradoxAt.x, th.paradoxAt.y));
				Sum();
			}
			return;
		}
		if (r != 6) return;
		if (g == 1)
		{
			if (o == 3) Check("room6BegunForTheWall", th.fight == 6 && AsFound() && shut6.IsShut() && Gate6Shut(false) && !cz6.setting);
			Go1Of6(mo, key, 100, 400);
		}
		if (g == 2)
		{
			AjarGhost e = Self(0);
			OutOfBox6(mo, key, 0, true);
			Leg2(mo, 1, key, P6(40, 416));
			if (Leg(2, key)) { mo.angle = 180; PressUse(mo); Next(); }
			if (Leg(3, key) && Since() == 2)
			{
				Check("r6takenBeforeTheSelfCame", h.carried == D6() && !FNow().door && e && !InX(e) && o < inX1 - 30, String.Format("ot %d, the self into X at %d", o, inX1));
				Next();
			}
			Leg2(mo, 4, key, P6(440, 470));
			if (o == inX1 + 20) { Check("r6selfThroughAnEmptyFrameEndsIt", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 4: room 3: go 1 crosses bridge 1 late; go 2 throws the lever before it has
	void EarlyThrow(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 400, 1400, 90);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("throwBeforeTheSelfCrossedEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16 && th.paradoxAt.y > 1616 - 24 && th.paradoxAt.y < 1700
					&& pdxAt > 300 && Bridge(1) < -150 && mo.health <= 0
					&& th.paradoxWhy.IndexOf("You changed the past") == 0 && th.paradoxWhy.IndexOf("This timeline cannot be.") > 0,
					String.Format("ot %d at (%d,%d) bridge 1 %d why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, Bridge(1), th.paradoxWhy));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 3 && g == 1)
		{
			if (o >= 300 && Leg(0, key) && To(mo, (256, 1580))) Next();
			Leg2(mo, 1, key, (256, 2000));
			Leg2(mo, 2, key, (100, 2096));
			if (Leg(3, key)) To(mo, (-40, 2096));                  // out by island 1's time door
		}
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1580));
			Leg2(mo, 2, key, (256, 2000));
			Leg2(mo, 3, key, (440, 2096));
			if (Leg(4, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 5, key, (440, OFF + 2096));
			if (Leg(6, key) && To(mo, (480, OFF + 2168)))
			{
				mo.angle = 0;
				Check("go2AtTheLeverBeforeTheSelfCrossed", e && e.pos.y < 1600 && o < 250, e ? String.Format("ot %d, go 1's self at (%d,%d)", o, e.pos.x, e.pos.y) : "no self");
				PressUse(mo);
				Next();
			}
			if (Leg(7, key) && Since() == 1) { Check("thrownEarlyNowAtOnce", c3.setting == 1 && Near(Bridge(1), -160)); Next(); }
			if (o == 600) { Check("throwBeforeTheSelfCrossedEndsIt", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 5: room 3 in one body: no further than island 2
	void Alone(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 256, 1400, 90);
		if (r != 3 || g != 1) return;
		Leg2(mo, 0, key, (256, 2000));
		Leg2(mo, 1, key, (440, 2096));
		if (Leg(2, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
		Leg2(mo, 3, key, (440, OFF + 2096));
		if (Leg(4, key) && To(mo, (480, OFF + 2168))) { mo.angle = 0; PressUse(mo); Next(); }
		if (Leg(5, key) && Since() == 1)
		{
			Check("aloneThrownNowAtOnce", c3.setting == 1 && Near(Bridge(1), -160) && Near(Bridge(2), -64) && Near(Bridge(3), -160),
				String.Format("bridges %d %d %d", Bridge(1), Bridge(2), Bridge(3)));
			Next();
		}
		Leg2(mo, 6, key, (440, OFF + 2096));
		if (Leg(7, key) && (InThen(mo) ? To(mo, (600, OFF + 2096)) : true)) Next();     // back through the doorway
		Leg2(mo, 8, key, (256, 2200));
		Leg2(mo, 9, key, (256, 2850));
		if (Leg(10, key))
		{
			Check("aloneOnIsland2", abs(mo.pos.z + 64) < 1 && mo.pos.y > 2576 && Bridge(3) < -150 && !InThen(mo), String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			Next();
		}
		if (Leg(11, key) && (To(mo, (256, 3300)) || Since() >= 150))
		{
			Check("aloneNoFurtherThanIsland2", mo.pos.y < 3216 && mo.pos.z < -150 && c3.setting == 1 && !th.paradox,
				String.Format("at (%d,%d,%d)", mo.pos.x, mo.pos.y, mo.pos.z));
			Next();
			Sum();
		}
	}

	// ======================================================================================
	// MODE 6: room 5 rushed: one later self cannot hold both; C2's moment stays owed, and two more goes pay it
	int heldSeen;
	double openLeast;
	bool held1;
	void Rushed(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 1700, 3760, 0);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("rushedNoParadox", false, String.Format("ot %d go %d why \"%s\"", pdxAt, th.takes.Size(), th.paradoxWhy));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 5 && g == 1)
		{
			if (Leg(0, key) && To(mo, (1840, 3760))) Next();
			if (Leg(1, key) && o >= NOT_BEFORE + 5) Next();
			Leg2(mo, 2, key, (2740, 3760));                      // straight through C1, the middle room and C2
			if (Leg(3, key)) To(mo, (2860, 3760));
		}
		if (r == 5 && g == 2)
		{
			int f1 = th.PdoxOwedFirstOf(0, 611), l1 = th.PdoxOwedLastOf(0, 611), f2 = th.PdoxOwedFirstOf(0, 612), l2 = th.PdoxOwedLastOf(0, 612);
			AjarGhost e = Self(0);
			if (o == 2) Check("rushedTooLittleTimeBetween", f1 > 0 && f2 > l1 && f2 - l1 < RUN_PLATES, String.Format("C1 owed to %d, C2 from %d", l1, f2));
			if (o >= 3) Leg2(mo, 0, key, (2700, 3760));
			Leg2(mo, 1, key, (2744, 2640));
			if (Leg(2, key)) { Check("rushedOnC1sPlateInTime", Plate(611, mo) && o < f1); paid1 = true; Next(); }
			if (o >= f1 && o <= l1 && !Plate(611, mo)) paid1 = false;
			if (Leg(3, key) && o > l1 && e && !g51.Holds(e)) Next();
			Leg2(mo, 4, key, (2744, 4880), RUN);
			// C2's moment: nobody on its plate, the gate open for go 1's self all the same
			if (o >= f2 && o <= l2 + 3 && e && g52.Holds(e))
			{
				if (!heldSeen || g52.Opened() < openLeast) openLeast = g52.Opened();
				heldSeen++;
			}
			if (o >= f2 && o <= l2 && Plate(612, mo)) paid2 = true;
			if (o == f2 + 1) Check("rushedC2sMomentSaid", Said() == UnheldLine(f2) && th.pdxUnheldSaid == 1 && !Plate(612, mo),
				String.Format("said \"%s\"", Said()));
			if (o == l2 + 3)
			{
				int i1 = MarkOf(611), i2 = MarkOf(612);
				Check("rushedC2StaysOwed", !th.paradox && paid1 && !paid2 && heldSeen > 0 && openLeast > 0.5 && th.pdxUnTic.Size() == th.PdoxOwedCount(0, 612)
					&& th.pdxUnheldSaid == 1, String.Format("C1 held %d, C2 held %d, self in C2 %d tics, C2 at least %.2f open, unheld %d of %d",
					paid1, paid2, heldSeen, openLeast, th.pdxUnTic.Size(), th.PdoxOwedCount(0, 612)));
				Check("rushedC2MarkLitUnheldC1sDimmed", i1 >= 0 && i2 >= 0 && MarkDim(i1) && !MarkUnheld(i1) && !MarkDim(i2) && MarkUnheld(i2),
					String.Format("C1 mark %d dim %d unheld %d, C2 mark %d dim %d unheld %d", i1, MarkDim(i1), MarkUnheld(i1), i2, MarkDim(i2), MarkUnheld(i2)));
				Check("rushedWayOnShutToGo2", !th.PdoxWayOpen(613) && w5.IsShut());
			}
			// back by the time door once C2's moment is past
			if (Leg(5, key) && o > l2 + 5) Next();
			Leg2(mo, 6, key, (2700, 3760));
			if (Leg(7, key)) To(mo, (2860, 3760));
		}
		// --- go 3: go 2's self holds C1's plate, the player is on C2's in time; out by the way on
		if (r == 5 && g == 3)
		{
			int f1 = th.PdoxOwedFirstOf(0, 611), l1 = th.PdoxOwedLastOf(0, 611), f2 = th.PdoxOwedFirstOf(0, 612), l2 = th.PdoxOwedLastOf(0, 612);
			AjarGhost e1 = Self(0), e2 = Self(1);
			if (o == 2)
			{
				Check("rushedAllKeptAtGo3", th.GhostsHere() == 2 && f1 > 0 && f2 > l1 && !th.logs[1].owed.Size() && !th.pdxUnTic.Size() && w5.IsShut());
				held1 = true;
				paid2 = false;
			}
			if (o >= 20) Leg2(mo, 0, key, (2700, 3760));
			if (Leg(1, key) && To(mo, (2744, 4880)))
			{
				Check("go3OnC2sPlateInTime", Plate(612, mo) && o < f2, String.Format("ot %d, C2 owed from %d", o, f2));
				paid2 = true;
				Next();
			}
			if (o >= f1 && o <= l1 && !Plate(611, mo)) held1 = false;
			if (o >= f1 && o <= l1 && e2 && (e2.pos.xy - (2744, 2640)).Length() > 40) held1 = false;      // (go 2's self on C1's plate, not the player)
			if (o >= f2 && o <= l2 && !Plate(612, mo)) paid2 = false;
			if (o == l2) Check("go3WayShutWhileOwed", !th.PdoxWayOpen(613));
			if (Leg(2, key) && o > l2 && e1 && !g52.Holds(e1)) Next();
			if (Leg(3, key) && Since() == 4)
			{
				Check("rushedTakesTwoMoreGoes", held1 && paid2 && th.PdoxWayOpen(613) && !th.paradox && !th.pdxUnTic.Size() && !th.logs[2].owed.Size()
					&& th.pdxUnheldSaid == 1, String.Format("C1 held by go 2's self %d, C2 by me %d, unheld %d", held1, paid2, th.pdxUnTic.Size()));
				Next();
			}
			Leg2(mo, 4, key, (2624, 4930));
			if (Leg(5, key)) To(mo, (2624, 5160));
		}
		if (r == 0 && stage == 0 && mo.pos.y > 4992)
		{
			stage = 2;
			Check("rushedRoom5LeftByTheWayOn", th.won.Find(5) < th.won.Size() && !th.goes && !th.paradox);
			Sum();
		}
		if (stage == 2) mo.vel.xy = (0, 0);
	}

	// ======================================================================================
	// MODE 7: room 3 THEN: an earlier self on bridge 1 THEN when a later go throws the lever
	void ThenUnder(PlayerPawn mo, int t)
	{
		int r = Room(), g = GoNum(), o = th.ot, key = r * 10 + g;
		if (t == 3) Go(mo, 256, 1400, 90);
		if (th.paradox)
		{
			if (t == pdxSeen + 5)
				Check("thenBridgeGoneUnderTheSelfEndsIt", th.paradoxes == 1 && th.paradoxCopy == 1 && th.takes.Size() == 2 && InThen(mo)
					&& tn.when.InThen(th.paradoxAt.xy) && th.paradoxAt.x > 192 - 16 && th.paradoxAt.x < 320 + 16
					&& th.paradoxAt.y > OFF + 1616 && th.paradoxAt.y < OFF + 1936 && pdxAt > 300 && pdxAt < 340 && BridgeT(1) < -64 - 24
					&& th.paradoxWhy.IndexOf("You changed the past") == 0 && mo.health <= 0,
					String.Format("ot %d at (%d,%d) THEN bridge 1 %d why \"%s\"", pdxAt, th.paradoxAt.x, th.paradoxAt.y, BridgeT(1), th.paradoxWhy));
			if (t == pdxSeen + 6) Sum();
			return;
		}
		if (r == 3 && g == 1)
		{
			Leg2(mo, 0, key, (256, 1580));
			Leg2(mo, 1, key, (256, 2000));
			Leg2(mo, 2, key, (440, 2096));
			if (Leg(3, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 4, key, (440, OFF + 2096));
			if (Leg(5, key) && To(mo, (256, OFF + 1776)))
			{
				Check("go1OnBridge1Then", InThen(mo) && abs(mo.pos.z + 64) < 1 && o < 250, String.Format("ot %d z %d", o, mo.pos.z));
				Next();
			}
			if (Leg(6, key) && o >= 420) Next();
			Leg2(mo, 7, key, (256, OFF + 1456));
			if (Leg(8, key) && To(mo, (-40, OFF + 1456))) Next();       // out by the near side's time door THEN
		}
		if (r == 3 && g == 2)
		{
			AjarGhost e = Self(0);
			if (o >= 3) Leg2(mo, 0, key, (100, 1456));
			Leg2(mo, 1, key, (256, 1560));
			if (Leg(2, key) && o >= 170) Next();
			Leg2(mo, 3, key, (256, 2000));
			Leg2(mo, 4, key, (440, 2096));
			if (Leg(5, key) && (!InThen(mo) ? To(mo, (600, 2096)) : true)) Next();
			Leg2(mo, 6, key, (440, OFF + 2096));
			Leg2(mo, 7, key, (480, OFF + 2168));
			if (Leg(8, key) && o >= 300)
			{
				mo.angle = 0;
				Check("go2AtTheLeverWhileTheSelfIsOnBridge1Then", e && InThen(e) && e.pos.y > OFF + 1616 && e.pos.y < OFF + 1936 && e.pos.x > 192 && e.pos.x < 320,
					e ? String.Format("ot %d, go 1's self at (%d,%d)", o, e.pos.x, e.pos.y) : "no self");
				PressUse(mo);
				Next();
			}
			if (Leg(9, key) && Since() == 1) { Check("thrownThenBridgeStillUp", c3.setting == 1 && BridgeT(1) > -70 && Near(Bridge(1), -160)); Next(); }
			if (o == 500) { Check("thenBridgeGoneUnderTheSelfEndsIt", false, "no end"); Sum(); }
		}
	}

	// ======================================================================================
	// MODE 1: views. A view every 80 tics from t = 20, held 70; the shot is about 35 into it. The last (13) is
	// played: room 5's go 1 through both gates and out, then go 2 at the time door, the bar with its marks.
	void View(PlayerPawn mo, int t, int n, double x, double y, double ang, string what)
	{
		if (t == 20 + 80 * n)
		{
			Go(mo, x, y, ang);
			holdA = ang;
			Info(String.Format("view %d: %s t=%d", n, what, t));
		}
		if (t > 20 + 80 * n && t < 90 + 80 * n) { mo.vel = (0, 0, 0); mo.angle = holdA; mo.pitch = 0; }
	}

	void Views(PlayerPawn mo, int t)
	{
		View(mo, t, 0, 256, 64, 90, "room 2 NOW from the start: the bridge, the far side, the gate");
		View(mo, t, 1, 256, OFF + 64, 90, "room 2 THEN from the same spot");
		View(mo, t, 2, 430, 296, 0, "room 2's lever NOW, seized with rust");
		View(mo, t, 3, 256, 1340, 90, "room 3 NOW from the near side: the three trenches and bridges");
		View(mo, t, 4, 256, OFF + 1340, 90, "room 3 THEN from the same spot");
		View(mo, t, 5, 300, OFF + 1980, 40, "room 3 THEN: the lever by the doorway");
		View(mo, t, 6, 430, 2168, 0, "room 3's lever NOW, seized with rust");
		View(mo, t, 7, 800, 3888, 219, "room 4 from the far side through the window beside the gate");
		View(mo, t, 8, 1700, 3760, 0, "room 5's near side: C1 and its window");
		View(mo, t, 9, 2100, 3760, 0, "room 5's middle room: C2 and its window");
		View(mo, t, 10, 2740, 3800, 180, "room 5's far hall from by the time door towards C2's window");
		View(mo, t, 11, 2600, 3700, 270, "room 5's far side to the south: C1's plate on its band");
		View(mo, t, 12, 2600, 3820, 90, "room 5's far side to the north: C2's plate, the way on");
		if (t == 20 + 80 * 13) { Go(mo, 1840, 3760, 0); Info(String.Format("view 13 begins: room 5 go %d ot %d", GoNum(), th.ot)); }
		if (t > 20 + 80 * 13 && !th.paradox)
		{
			int g = GoNum();
			if (g == 1) To(mo, (2860, 3760), RUN);
			if (g == 2 && th.ot == 3) Go(mo, 2700, 3830, 180);
			if (g == 2 && th.ot > 3) { mo.vel = (0, 0, 0); mo.angle = 180; mo.pitch = 0; }
			if (t == 1340)
			{
				let b = Bar();
				string m = "";
				for (int i = 0; b && i < b.oFrom.Size(); i++) m.AppendFormat(" %d..%d row %d colour %x", b.oFrom[i], b.oTo[i], b.oRow[i], b.oCol[i]);
				Info(String.Format("view 13: the go bar in go %d at ot %d, marks%s, at (%d,%d)", g, th.ot, m, mo.pos.x, mo.pos.y));
			}
		}
		// the fight (views 17 on: after view 13's go bar, 1340)
		View(mo, t, 17, 5632, 5940, 270, "the fight: A's barred window onto H, as found (H Doom's, the horde)");
		View(mo, t, 18, 5330, OFF + 5680, 300, "the fight: H THEN, new and empty, its fire doors open, their release buttons");
		View(mo, t, 19, 4992, OFF + 4960, 270, "the fight: fd4 THEN, held open by the cables beside it");
		View(mo, t, 20, 6680, 5112, 215, "the fight: E taken, its guns");
		View(mo, t, 21, 5760, 4360, 270, "the fight: N, the source: Doom's exit door in its south wall, shut");
		if (t == 20 + 80 * 21 + 40)
		{
			for (int n = 1; n <= 5; n++) if (n != 2 && n != 4) tn.SetCause(FireCause(n), 0, null);      // the preparation: fd1, fd3, fd5 shut THEN
			Info(String.Format("prepared: %s", Regions()));
		}
		View(mo, t, 22, 5632, 5940, 270, "the fight: A's window after the preparation (H Post Box, empty)");
		View(mo, t, 23, 5632, OFF + 6040, 0, "the fight: the fire plan THEN, beside the clocked doorway, from 160");
		View(mo, t, 24, 5632, 6040, 0, "the fight: the fire plan NOW (A the lab's: prepared), from 160");
	}
}

// MAP34's exit door (tools/map_borrowed.py, "the exit"; PLAN.md "MAP34: the fight, the second version: a horde in the
// hub"): Doom II's exit door across the mouth of the exit passage in N's south wall, NOW only, shut from the start. It
// opens (Door_Open: Doom's door sound) and says "The way out is open." once no tenant of N (the source, region 4) is
// alive, wherever it stands: the tenants and their regions are the leak's (leak.zs, AjarLeakHandler), so one in limbo
// or sent home is alive. Once open it stays open. While it is shut, USE at it says why (its faces' special is stopped
// here and never carried out).
class Map34Exit : EventHandler
{
	const REGION = 4;           // N
	const TAG = 341;            // the leaf's sector tag (map_borrowed.EXIT_TAG7)
	const FACE = 5341;          // its faces' line id (map_borrowed.EXIT_ID7; not 3000..3999, which time.zs takes)
	bool open;
	int openedAt, refusals;     // (the tests)
	AjarLeakHandler lk;

	static Map34Exit Get() { return Map34Exit(EventHandler.Find("Map34Exit")); }

	// N's tenants alive, wherever they are; -1 while the leak is not ready
	int Alive()
	{
		if (!lk) lk = AjarLeakHandler.Get();
		if (!lk || !lk.ready) return -1;
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++)
		{
			Actor a = lk.tenants[i];
			if (lk.tenantRegion[i] == REGION && a && !a.bDestroyed && a.health > 0) k++;
		}
		return k;
	}

	void Say(string s)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(s);
	}

	override void WorldTick()
	{
		if (open || !(level.mapname ~== "MAP34") || Alive() != 0) return;
		open = true;
		openedAt = level.maptime;
		level.ExecuteSpecial(Door_Open, null, null, false, TAG, 16);
		let it = level.CreateLineIdIterator(FACE);
		int i;
		while ((i = it.Next()) >= 0) level.lines[i].special = 0;
		Say("The way out is open.");
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the exit opens at t=%d", level.maptime);
	}

	override void WorldLinePreActivated(WorldEvent e)
	{
		if (!e.ActivatedLine || e.ActivatedLine.GetID(0) != FACE || !(level.mapname ~== "MAP34")) return;
		e.ShouldActivate = false;
		if (open) return;
		refusals++;
		Say("The way out stays shut while this hall's tenants live.");
		if (e.Thing) e.Thing.A_StartSound("*usefail", CHAN_VOICE);
	}
}
