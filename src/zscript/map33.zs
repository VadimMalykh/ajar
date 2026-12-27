// The tests of MAP33 "Third Person" (tools/map_station.py; the engine third.zs
// and last.zs; PLAN.md, "MAP33 "Third Person": the first playable version" and
// "MAP33: the last fight in the level, and doors at the fight halls").
// MAP=MAP33 MODE=n tools/smoke.sh, n:
//  1  the whole level, scripted: three goes, out by the exit door, up to the
//     control room and its master switch (PLAN.md, "MAP33: the control room,
//     the level's end": its panes, the selves seen through them, the switch
//     the one end, worked with USE: Control33). God mode,
//     and the script kills: in a window hall one monster at a time, the
//     nearest, shot at for six tics and then killed; elsewhere whatever of the
//     go's part comes in sight (or within 320) on the way, one each 4 tics.
//     Checks the lobbies (the coal yard's, the boiler house's, the workshop's:
//     shut behind the player, open into the hall, both open at the win, the
//     ways on shut until it; no monster of the hall out of it; in later goes
//     the same at the same tics), the gate, the doors, the future seen, the
//     halls played in step, the cooling tower; the last hall as lasttest.zs
//     checks LAST: the alarm at plate 1, the guards there and awake, the sums
//     (30 and 15 seconds), the time doors, the earlier selves firing again
//     really, the hall empty at each go's start, stand 3's gate, the exit
//     door's spans, the crossing, the level's end. In the last hall the
//     player's shots are the script's (lasttest.zs's FireL: bullets and
//     rockets with the ammunition they spend taken, so that the record sees
//     them); in go 3 the player does not fire. The wind plate told of once in
//     go 2 and not in go 1; measures the halls' cost and the records' sizes.
//     Part 2's fallen things (AjarThirdFallen; every ordinary monster of part
//     2): for the gallery (seen from the coal yard and the boiler house), the
//     workshop (window hall 2, seen through PUMPSHUT from the yard's terrace)
//     and the mezzanine (seen from the gantry): in go 1 a body at each fallen
//     thing and nothing living there (at the start, and again from the coal
//     yard, the terrace, the gantry); at go 2's start each one's monster alive
//     in its place and no body (the workshop not won then, its way on shut); at
//     go 3's start nothing spawned again.
//  2  go 2 too slow (it stays in box 2): the first self comes onto the gantry
//     over R not won, which is no paradox any more (gantry.zs: the second wave
//     comes); the end when it has left its plate for the last time; then USE
//     (smoke_MAP33_2.cfg): go 2's start loaded.
//  3  as 1, with views: places where a player would stand, each held 70 tics
//     and named in the log; smoke_MAP33_3.cfg shoots in the middle of each
//     (its waits are the views' tics t + 35, from a run's log: a change to the
//     script before a view moves them, and runs differ by some tics).
//  4  the stand's save: killed on stand 2 after the alarm in go 2, USE
//     (smoke_MAP33_4.cfg), the save made at the stand is loaded (before the
//     alarm), the go plays on to its time door and go 3 begins.
//  5  the tour (the look board, tools/power33.py; with EXTRA=-nomonsters): a
//     camera of its own is put at fixed views (the player stays at the start,
//     not drawn, and nothing of the goes is set off), one each 80 tics from
//     t 163, each named in the log; smoke_MAP33_5.cfg shoots each at 238 + 80 n.
//  6  the gantry's time lock as the map has it (PLAN.md, "MAP33: the gantry's
//     time lock"): go 1 as in mode 1 to the yard's fight; way 1 shut after it
//     with the line said once and the timetable's line; the wind plate
//     refusing while group 1 lives (by script); then before the plate, where
//     smoke_MAP33_6.cfg presses USE at t M33_USE_T: the clock at 6:58, the
//     record pale over the stretch, halls 1 and 4 with their empty tics; way 1
//     open at 7:00, the gantry, plate 1 (as mode 2: the door + 50). Go 2 in
//     box 2: R won by script (its second wave is to come, and holds nothing), the clock wound on in steps (ThirdWindTo, as
//     THIRD MODE=8): way 1 shut before 7:00 and open from it, the first self
//     pale and not in the yard's fight over its stretch, there after it, onto
//     the gantry at or after 7:00, no paradox.
//  7  as 1, with the views of the wrecks and the scorched walls only (PLAN.md, "MAP33: the wrecks and the
//     scorched walls (built 2026-12-10)"; ViewW33, held as mode 3's): R from the gantry in go 1 (two), R's
//     floor at go 2's start, an arachnotron dead (close, from the floor) and the hall from across it, R won
//     (the floor, the gantry, the mastermind's pit), the duct in go 3 before and after; and two of the second wave
//     (gantry.zs): the wave come, from the gantry in go 1; the east wall's row of shut bays with the stores open, in
//     go 2 (which waits there for the first self, and its wave is killed by script);
//     go 2's views come when the fight lets them, so their tics move between runs by up to about 60:
//     smoke_MAP33_7.cfg shoots every 60 tics over go 2's and go 3's views (a view is held 70), at t + 35 for the
//     gantry's in go 1; the shot inside a view's hold is the view's (the log's "view N ... t T": shot T + 3 to T + 67).
//  8  the second wave of R (gantry.zs) and part 3 seen ahead, by teleports: go 1 from the terrace onto the gantry, run
//     over it once and then fought from it (no god mode there: the health lost is measured); go 2: R's posts killed by
//     script, STEEL open on that alone, the plate on the casing, the wave with the first self and what it fires again, a
//     monster driven at the open STEEL, the wave dead: the stores' shutter; go 3: the record, the shutter at its tic.
//  9  as 8, but go 2 is late: the first self steps onto the gantry while R's first fight lives. The wave at its places
//     all the same, the shots fired again at what lives of both; then the first fight killed by script: STEEL open on
//     that, the wave alive; the player behind it as bait, and what lives of the wave driven at it; the wave dead: the
//     stores; go 3: the record, both shutters at their tics.
//     Modes 8 and 9 hold on every skill (the counts are the map's things'), the others on skill 3.
// 10  the Pair behind bars at the start (bars.zs), by teleports but with the player's own pistol (the cfg holds
//     ATTACK from t 160): go 1 takes the leaf, does not get it out of S, hangs it, stands at the bars, shoots the cage
//     dead, takes the leaf down and hangs it again with USE; go 2 stands where it comes out: the leaf hung again at its
//     tic, the first self's shots fired again, the cage dead, the locker, what is in it, then the way out while he goes
//     on firing (no harm to the second; every line from S swept as well); go 3 the same once more. smoke_MAP33_10.cfg shoots its views.
// 11  as 10, but go 1 does nothing: go 2's frame stays shut, the cage lives, sees the second self at the way out and
//     shoots; killed with the player's pistol it opens the locker.
// 12  no test, to be played by hand: MAP=MAP33 ./run.sh +set ajar_autotest 12. Go 1 as it is; 5 seconds after the cage
//     is dead, or at 0:40 when it is not, the player is put into box 2 and go 2 begins (the plate he never held in
//     go 1 is not asked for). For the start of go 2 only: part 2's end needs a real go 1.
// In every mode but 5 the marks of R's bursting posts are checked every tic against the bodies (MarkTick33).
// Modes 1 to 5 and 7 give way 1 M33_TEST_GATE seconds by script at the start (the
// map's 420 would hold go 1 seven minutes): go 1 waits for M33_GANTRY anyway.
// The parts are told apart by the sectors' user_part (map_station.py).
// The yard in the middle (common.zs; PLAN.md, "MAP33: the yard in the middle, built"), in modes 1, 3 and 4
// (until its load), with yardtest.zs's checks: go 1 comes from the stack court onto the terrace (group 1),
// fights it, waits by the gantry's west mouth (way 1) until M33_GANTRY; go 2 comes down the west stairs onto
// the floor (group 2), fights it and goes out by the east stairs (way 2); go 3 comes onto the corner piece and
// the south ledge (group 3), fights it and goes back to the duct stairs (way 3). The script's fight there:
// the nearest of its group faced, a bullet each 3 tics and a rocket (at what is 192 or more off), spending the
// ammunition (so that the record sees them), killed after six tics. Checked: the bodies in go 1, nothing of a
// group before its step, each group at its step awake, each way shut until its group is dead and open after,
// the earlier groups again at their tics with their selves firing and over at their ends, the place empty and
// the kill counters right at each go's start, the timetable's yard lines, and that no self fires its yard
// shots at the alarm or its hall shots in the yard.
// The last hall's rules (PLAN.md, "MAP33: the last hall with the four rules"; the levers, the steam and
// the breaker, and the stagger taken out again: "MAP33: the steam, the breaker, the stagger and the
// floor squares removed"), in modes 1, 3 and 4, with lasttest.zs's checks: the waves (wave 1 alone at the alarm, wave 2 at the player's
// first step on plate 2 in go 2 and at the second self's in go 3, wave 3 when the third self first
// stands on the hall's floor); the share (pale copies, real at the alarm in go 1, taken by go 1's script
// at the alarm + M33_SHARE, the first self's in go 2 and 3: walked onto, nothing, gone at its tic); the
// no lever, no vent and no stagger in the map (a self is never staggered: counted, none).

extend class AjarTimeHandler
{
	// the map's numbers (map_station.py)
	const M33_GATE = 3351;
	const M33_GSHUT = 3352;
	const M33_STEEL = 3353;
	const M33_GANTRY_TAG = 3346;
	const M33_SOOTS = 1;
	const M33_STORE = 3386;     // the stores beside the steel door (the second wave's death opens them)
	const M33_BURST = 3;        // R's bursting posts (two arachnotrons, the mastermind) and their soots (skill 3)
	const M33_TSHUT = 3357;     // the cooling tower's exit (window hall 5's win opens it)
	const M33_TF = -64;         // the tower's floor
	const M33_RF = -128;        // the turbine hall's floor, the yard's
	// the script's clock: go 1 waits at the foot of the gantry until M33_GANTRY
	// (go 2 has won R by then); in the last hall go 1 holds plate 1 until the
	// alarm + M33_HOLD1, go 2 plate 2 until the alarm + M33_HOLD2 (go 3 is
	// through the exit door by then); go 2 does not fire until the alarm +
	// M33_QUIET; go 3 crosses from the alarm + M33_CROSS
	const M33_GANTRY = 2100;
	const M33_TEST_GATE = 60;   // modes 1 to 5: way 1's time, seconds (by script; M33_GANTRY's)
	const M33_GATE_T = 14700;   // mode 6: the map's own (420 seconds, map_station.py's GANTRY_NOT_BEFORE)
	const M33_USE_T = 1700;     // mode 6: the cfg presses USE at this t (go 1 is before the plate from about 1330)
	const M33_WAY1 = 3383;
	const M33_GANTRY3 = 400;    // ... and so much more in mode 3
	const M33_GANTRY7 = 600;    // ... and in mode 7 (six views of 70 tics in go 2 before R is won)
	const M33_RSOUTH = 2048;    // R's south wall (map_station.py's R_BOX): the soot of a bursting post's death climbs it
	const FAN_SHIFT = 96;       // ... within so far of straight behind its post (map_station.py's FAN_SHIFT_MAX)
	const M33_HOLD1 = 1800;
	const M33_HOLD2 = 1700;
	const M33_QUIET = 300;
	const M33_CROSS = 600;
	const M33_DIE = 100;        // mode 4: killed on stand 2 at the alarm + this
	// the rules: go 1 takes the share at the alarm + M33_SHARE (after go 3's crossing: its plate is left
	// meanwhile); go 2 waits on the first self's copy of it until + M33_STEP2, then steps onto plate 2
	// (wave 2); go 3 walks onto its copy at + M33_NOTMINE3
	const M33_SHARE = 900;
	const M33_STEP2 = 10;
	const M33_NOTMINE3 = 470;

	int m3T, m3Step, m3Go, m3Mark, m3From, m3AimAt, m3Killed;
	int m3Route, m3Ix, m3Prog;
	double m3BestD;
	Actor m3Aim;
	bool m3Done, m3Shots, m3GateBad, m3GateSeen, m3Through, m3ExitSeen, m3DoorSeen;
	bool m3TowerBad, m3TowerSeen, m3WindBad, m3WindLogged;
	int m3Pdx, m3RFrom, m3RTo, m3PlateAt;
	Array<bool> m3PostSeen;
	// a view: held m3Hold tics, then back to where the script was
	int m3Hold, m3Views, m3Once;
	double m3BackX, m3BackY, m3BackZ, m3BackA, m3VX, m3VY, m3VZ, m3VA, m3VP;
	// measures: by group, the halls' ms a tic and the whole tic's (wall clock between tics)
	Array<double> m3HSum, m3HWorst, m3FSum, m3FWorst;
	Array<int> m3N;
	double m3Last;
	// the lobbies: the script's step in one, and what was seen in the hall's go (by lock index)
	int m3LStep, m3LMark;
	Array<bool> m3LockBad, m3LockSeen, m3WaysBad, m3OutBad, m3LockDone;
	Array<Actor> m3Mon;
	Array<int> m3MonLock;
	// the last hall
	bool m3Gave, m3Quick, m3Crossed;
	int m3Alarm, m3Died, m3NoMove, m3ExitBad, m3ExitSeen2;
	Vector2 m3Was;
	int m3KillBy[36];           // [12 * (go - 1) + 4 * (wave - 1) + killer]: 0 the player, 1 self 1, 2 self 2, 3 other
	int m3Mode, m3Phase, m3Leg; // the mode; the script's phase and leg on a stand (go 2 and 3)
	int m3TurnAt;               // the tic a guard first turned on an earlier self that shot it, in this go (0: not yet)
	Array<int> m3Counted;
	// part 2's fallen things (AjarThirdFallen): the gallery checked from the coal yard, the workshop from the terrace,
	// the mezzanine from the gantry; the monsters at go 2's start, and the areas each was in (a bit each: InArea33)
	bool m3GalYard, m3WorkTerrace, m3MezzGantry;
	Array<Actor> m3GoTwoMon;
	Array<int> m3GoTwoIn;

	// --- the route ------------------------------------------------------------------
	// Routes as pairs of x, y; each ends at the first -1, -1 (routes are numbered in order).
	static const double M33R[] = {
		/* 0 S to before the coal yard's lobby */  384, 2660,  600, 2900,  640, 3040,  512, 3150,  512, 3480,  -1, -1,
		/* 1 across the yard, to the gate */       900, 3790,  1860, 3790,  1860, 4416,  1890, 4416,  -1, -1,
		/* 2 to BLUE */                            2110, 4000,  3000, 3900,  3330, 3880,  -1, -1,
		/* 3 to frame 101 */                       3000, 4100,  2288, 4120,  2288, 4170,  -1, -1,
		/* 4 the catwalk, the pump room, the stack court, the foot of the gantry */
		                                          2272, 4930,  3560, 4900,  3650, 4896,  3650, 4672,  4600, 4672,  4880, 4672,  5000, 4600,  5230, 4450,  5240, 4000,  5200, 3800,  4976, 3680,  4976, 3500,  -1, -1,
		/* 5 onto the gantry */                    4992, 3330,  5100, 3330,  6000, 3330,  -1, -1,
		/* 6 along it, north and east to stand 1, plate 1 */
		                                          7000, 3330,  7240, 3330,  7360, 3330,  7360, 3520,  8150, 3520,  8240, 3552,  8448, 3552,  8448, 3456,  -1, -1,
		/* 7 through time door 1 */                8480, 3520,  8480, 3660,  -1, -1,
		/* 8 box 2, the gallery, before the workshop's lobby */
		                                          656, 2320,  690, 2368,  960, 2368,  960, 3600,  3776, 3600,  3776, 3160,  3000, 3160,  -1, -1,
		/* 9 to VIOLET */                          3700, 3000,  3700, 2280,  -1, -1,
		/* 10 to frame 102 */                      3700, 2920,  2750, 2920,  2750, 2784,  -1, -1,
		/* 11 the armoury: the plasma rifle */     2560, 2368,  2420, 2368,  -1, -1,
		/* 12 the corridor, down the yard's west stairs onto its floor */
		                                          2760, 2880,  3800, 2880,  3870, 2880,  3990, 2880,  4260, 2880,  -1, -1,
		/* 13 the steel door, the passage, stand 2 beside plate 2 (stepped on after the alarm: wave 2) */
		                                          5150, 2848,  6900, 2848,  7000, 2880,  7100, 2880,  7350, 2880,  7600, 2880,  7660, 2870,  -1, -1,
		/* 14 through time door 2 */               7700, 3008,  7560, 3008,  -1, -1,
		/* 15 box 3, the cable tunnel, PINK */     192, 2400,  192, 2280,  192, 2050,  1270, 2050,  1350, 2040,  1400, 1880,  -1, -1,
		/* 16 to frame 103 */                      1450, 1720,  2560, 1720,  2600, 1560,  2760, 1440,  -1, -1,
		/* 17 the relay room's south door, the steps, the pond */
		                                          3100, 1920,  3488, 1920,  3488, 1810,  3488, 1740,  3488, 1680,  -1, -1,
		/* 18 through the water to the outfall */  3700, 1520,  4000, 1400,  4300, 1040,  4400, 1024,  4470, 1024,  -1, -1,
		/* 19 the drop into the tower */           4560, 1024,  4640, 1024,  -1, -1,
		/* 20 the tower's exit, the passage, on to the yard's corner piece, west onto the south ledge's east end */
		                                          4700, 1150,  4850, 1300,  4830, 1480,  4800, 1580,  4800, 1700,  4800, 2080,  4760, 2176,  4680, 2176,  -1, -1,
		/* 21 along the duct, up, the corridor to stand 3 */
		                                          7000, 1950,  7550, 1920,  7550, 2288,  8150, 2288,  8384, 2300,  -1, -1,
		/* 22 the crossing (map_station.py's CROSSING): the gate, the steps, the floor, the exit door; the lobby, the
		      stair up, the landing, into the control room */
		                                          8384, 2330,  8384, 2500,  8400, 2560,  8400, 2688,  8600, 2688,  8640, 2730,  8640, 2916,  8930, 2916,  8990, 2880,  9140, 2880,  9330, 2880,  9344, 3000,  -1, -1,
		/* 23 into the boiler house, to its fight */  2110, 4416,  2110, 4100,  -1, -1,
		/* 24 from the terrace's entry onto its level (group 1 comes) */  4930, 3420,  4880, 3330,  -1, -1,
		/* 25 the yard's floor round the pumps, up the east stairs, way 2, the mezzanine, down into R */
		                                          4320, 2640,  4420, 2580,  4420, 2368,  4500, 2368,  4720, 2368,  4800, 2368,  4960, 2368,  5150, 2400,  -1, -1,
		/* 26 back from the south ledge, way 3, the steps down, the duct */
		                                          4800, 2100,  4800, 1920,  4950, 1920,  5070, 1920,  5700, 1950,  -1, -1,
		/* 27 the control room: to 32 east of the south pane's middle (map_station.py's PANE_EYES) */  9056, 3072,  -1, -1,
		/* 28 ... of the north pane's */           9120, 3184,  9056, 3296,  -1, -1,
		/* 29 to the console (CONSOLE_AT), round the desk's corner */  9110, 3260,  9080, 3184,  -1, -1
	};

	int RouteBase(int n)
	{
		int i = 0;
		for (int k = 0; k < n; k++)
		{
			while (M33R[i] >= 0 || M33R[i + 1] >= 0) i += 2;
			i += 2;
		}
		return i;
	}

	// Walks route n; true once at its end. A walk that gets no nearer for three seconds is said in the log.
	bool Walk33(PlayerPawn mo, int n, double speed = 16)
	{
		if (m3Route != n) { m3Route = n; m3Ix = 0; m3Prog = ot; m3BestD = 1e9; }
		int i = RouteBase(n) + 2 * m3Ix;
		if (M33R[i] < 0 && M33R[i + 1] < 0) { mo.vel.xy = (0, 0); return true; }
		Vector2 p = (M33R[i], M33R[i + 1]);
		double d = (p - mo.pos.xy).Length();
		if (d < m3BestD - 1) { m3BestD = d; m3Prog = ot; }
		else if (ot - m3Prog == 105)
			Console.Printf("AJARTEST info stuck: route %d point %d at (%d,%d,%d), to (%d,%d); go %d ot %d",
				n, m3Ix, mo.pos.x, mo.pos.y, mo.pos.z, p.x, p.y, tgo, ot);
		if (Toward(mo, p, speed)) { m3Ix++; m3BestD = 1e9; m3Prog = ot; }
		return false;
	}

	int PartAt(Vector2 p)
	{
		return level.GetUDMFInt(LevelLocals.UDMF_Sector, level.PointInSector(p).Index(), "user_part");
	}

	// Whatever of this go's part, not in a window hall nor the last hall, comes in sight or within 320: one killed each 4 tics.
	void Clear33(PlayerPawn mo)
	{
		if (ot % 4) return;
		let it = ThinkerIterator.Create("Actor");
		Actor a, best;
		double bd = 1400;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || a.bInvisible || HallAt(a.pos.xy) >= 0 || PartAt(a.pos.xy) != tgo) continue;
			if (guardIs.Find(a) < guardIs.Size() || (lastMark && InLast(a.pos.xy))) continue;
			if (cmMon.Find(a) < cmMon.Size()) continue;          // (the yard's groups: YardFight33)
			double d = a.Distance2D(mo);
			if (d < bd && (d < 320 || mo.CheckSight(a))) { bd = d; best = a; }
		}
		if (!best) return;
		mo.A_StartSound("weapons/sshotf", CHAN_WEAPON);
		best.DamageMobj(mo, mo, 10000, 'None');
		m3Killed++;
	}

	// A window hall's fight: the nearest monster in it faced, shot at for six tics, then killed; what
	// it holds noted every 60 tics (`snap`: the later goes check it is played so). True once none lives.
	bool Fight33(PlayerPawn mo, int h, bool snap)
	{
		int o = ot;
		if (snap && (o - m3From) % 60 == 30) Snap3(h);
		if (!m3Aim || m3Aim.health <= 0 || m3Aim.bInvisible)
		{
			m3Aim = LiveIn(mo, h);
			m3AimAt = o;
			if (!m3Aim) { mo.pitch = 0; return !HallLives(h); }     // (not while a pain elemental is dying: its lost souls are to come)
		}
		Face(mo, m3Aim);
		mo.vel.xy = (0, 0);
		if ((o - m3AimAt) % 3 == 0) { mo.LineAttack(mo.angle, 4096, mo.pitch, 10, 'Hitscan', "BulletPuff"); mo.A_StartSound("weapons/chngun", CHAN_WEAPON); }
		if (o - m3AimAt >= 6) { m3Aim.DamageMobj(mo, mo, 10000, 'None'); m3Killed++; }
		return false;
	}

	// A view for a screenshot (mode 3): the player put at (x, y), turned, held 70 tics (the world goes
	// on; the cfg shoots at the 35th); then back where the script had it.
	void View33(PlayerPawn mo, string what, double x, double y, double ang, double pitch = 0)
	{
		if (!m3Shots) return;
		ViewAt33(mo, what, x, y, ang, pitch);
	}

	void ViewAt33(PlayerPawn mo, string what, double x, double y, double ang, double pitch)
	{
		m3Views++;
		Console.Printf("AJARTEST info view %d: %s (go %d, ot %d, t %d)", m3Views, what, tgo, ot, m3T);
		m3BackX = mo.pos.x; m3BackY = mo.pos.y; m3BackZ = mo.pos.z; m3BackA = mo.angle;
		m3VX = x; m3VY = y; m3VZ = level.PointInSector((x, y)).floorplane.ZAtPoint((x, y)); m3VA = ang; m3VP = pitch;
		m3Hold = 70;
		HoldView33(mo);
	}

	// Kept at the view, whatever pushed or turned it (a shot's thrust, the rest of the script's tic)
	void HoldView33(PlayerPawn mo)
	{
		if (mo.pos != (m3VX, m3VY, m3VZ)) mo.SetOrigin((m3VX, m3VY, m3VZ), false);
		mo.vel = (0, 0, 0);
		mo.angle = m3VA;
		mo.pitch = m3VP;
	}

	// true the first time it is asked for view k (k < 31)
	bool Once33(int k)
	{
		if (m3Once & (1 << k)) return false;
		m3Once |= 1 << k;
		return true;
	}

	bool Hold33(PlayerPawn mo)
	{
		if (m3Hold <= 0) return false;
		m3Hold--;
		HoldView33(mo);
		if (!m3Hold)
		{
			mo.SetOrigin((m3BackX, m3BackY, m3BackZ), false);
			mo.angle = m3BackA;
			mo.pitch = 0;
		}
		return true;
	}

	// --- measures ---------------------------------------------------------------------
	// groups: 0..2 go 1..3 whole; 3 the yard's fight (go 1, recording); 4 R's fight (go 2: R and the
	// workshop recorded, the yard and the boiler house played); 5 go 3 while R is played
	void Measure33(int g, double hall, double frame)
	{
		while (m3N.Size() <= g) { m3N.Push(0); m3HSum.Push(0); m3HWorst.Push(0); m3FSum.Push(0); m3FWorst.Push(0); }
		m3N[g]++;
		m3HSum[g] += hall; m3HWorst[g] = max(m3HWorst[g], hall);
		m3FSum[g] += frame; m3FWorst[g] = max(m3FWorst[g], frame);
	}

	void Report33(int g, string what)
	{
		if (g >= m3N.Size() || !m3N[g]) return;
		Console.Printf("AJARTEST info measure %s: halls %.3f ms a tic (worst %.3f); the whole tic %.2f ms (worst %.2f); over %d tics",
			what, m3HSum[g] / m3N[g], m3HWorst[g], m3FSum[g] / m3N[g], m3FWorst[g], m3N[g]);
	}

	static int TakeBytes(AjarTake t) { return t.x.Size() * (5 * 8 + 4) + t.evTic.Size() * 32; }
	static int TrackBytes(AjarTrack t) { return t ? t.first.Size() * 4 + t.slot.Size() * (2 * 4 + 4 * 8) : 0; }

	void Sizes33(string when)
	{
		for (int i = 0; i < takes.Size(); i++)
			Console.Printf("AJARTEST info size %s: go %d's record %d tics, %d bytes", when, i + 1, takes[i].x.Size(), TakeBytes(takes[i]));
		for (int h = 0; h < halls.Size(); h++)
			if (hTrack[h])
				Console.Printf("AJARTEST info size %s: hall %d's track %d tics, %d records, %d bytes", when, halls[h].args[0],
					hTrack[h].first.Size(), hTrack[h].slot.Size(), TrackBytes(hTrack[h]));
		Console.Printf("AJARTEST info size %s: %d classes in the slots", when, slotCls.Size());
	}

	// --- the checks every tic -----------------------------------------------------------
	static const string HALL33[] = { "", "yard", "workshop", "r", "boiler", "tower" };

	// A window hall of an earlier part, at a tic its own go noted it: the same, as puppets; its real things unseen.
	void SnapChecks33()
	{
		if (paradox || !tgo) return;
		for (int h = 0; h < halls.Size(); h++)
		{
			if (halls[h].args[1] >= tgo) continue;
			for (int s = 0; s < snT.Size(); s++)
				if (snH[s] == h && snT[s] == ot)
				{
					string n = HALL33[clamp(halls[h].args[0], 0, 5)];
					Check(n .. "AsItWas", SameAsSnap(h));
					Check(n .. "RealUnseen", HallThings(h, true) == 0);
					break;
				}
		}
	}

	// A door an earlier self hung: hung again at the tic it did.
	void HungAgain33()
	{
		for (int i = 0; i + 1 < tgo && i < logs.Size(); i++)
		{
			AjarGoLog lg = logs[i];
			for (int e = 0; e < lg.tic.Size(); e++)
			{
				if (!lg.frm[e] || lg.tic[e] != ot) continue;
				AjarDoor d = null;
				let it = ThinkerIterator.Create("AjarDoor");
				AjarDoor q;
				while (q = AjarDoor(it.Next())) if (q.frame == lg.frm[e]) d = q;
				Check(String.Format("hungAgain%d", lg.frm[e].args[0]), d && !d.carried && SelfAsRecord(i));
				Console.Printf("AJARTEST info %s hung again in frame %d at %d of go %d", d ? d.Label() : "nothing", lg.frm[e].args[0], ot, tgo);
			}
		}
	}

	int Bodies33()
	{
		int n = 0;
		for (int i = 0; i < postIs.Size(); i++) if (postIs[i] is "AjarFigure") n++;
		return n;
	}

	int GantryLiving33()
	{
		int n = 0;
		for (int i = 0; i < gwMon.Size(); i++) if (gwMon[i] && gwMon[i].health > 0) n++;
		return n;
	}

	int WantBodies33()
	{
		int n = 0;
		for (int i = 0; i < posts.Size(); i++) if (LeavesBody(AjarHandler.AmbushClass(posts[i].args[1]))) n++;
		return n;
	}

	bool PostsIdle33()
	{
		for (int i = 0; i < postIs.Size(); i++)
		{
			Actor m = postIs[i];
			if (!m || !m.bIsMonster || m.health <= 0 || m.target || !m.bAmbush) return false;
		}
		return postIs.Size() > 0;
	}

	// --- part 2 seen from part 1 as go 2 leaves it (third.zs, AjarThirdFallen): the gallery (part 2's
	// corridor, through its windows), the workshop (window hall 2, through PUMPSHUT from the yard's terrace) and
	// the mezzanine (R's west side, from the gantry). Every ordinary monster of part 2 is a fallen thing; each
	// area's checks look at the fallen things in it (map_station.py's boxes).
	static const string AREA33[] = { "gallery", "workshop", "mezzanine" };
	static const int AREA33_WANT[] = { 13, 33, 5 };       // fallen things on skill 3 (a sergeant and a revenant skill 4)

	// Is p in area k: 0 the gallery's box, 1 the workshop (window hall 2: its sectors, the lobby, the armoury), 2 the mezzanine
	bool InArea33(int k, Vector2 p)
	{
		if (k == 0) return p.x >= 896 && p.x <= 3840 && p.y >= 3520 && p.y <= 3696;
		if (k == 1) return HallAt(p) == HallIx(2) && HallIx(2) >= 0;
		return p.x >= 4864 && p.x <= 5056 && p.y >= 2304 && p.y <= 3136;
	}

	// The monsters in area k (`living`: only those alive).
	int AreaMonsters33(int k, bool living)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && (!living || a.health > 0) && InArea33(k, a.pos.xy)) n++;
		return n;
	}

	// The fallen things in area k.
	int FallenIn33(int k)
	{
		int n = 0;
		for (int i = 0; i < fallenAt.Size(); i++) if (InArea33(k, fallenAt[i].pos.xy)) n++;
		return n;
	}

	// The fallen things of area k with a body (an AjarFigure) lying within 8 of them.
	int FallenFigures33(int k)
	{
		int n = 0;
		for (int i = 0; i < fallenAt.Size(); i++)
		{
			if (!InArea33(k, fallenAt[i].pos.xy)) continue;
			let it = ThinkerIterator.Create("AjarFigure");
			Actor f;
			bool got = false;
			while (!got && (f = Actor(it.Next()))) got = (f.pos.xy - fallenAt[i].pos.xy).Length() < 8;
			if (got) n++;
		}
		return n;
	}

	int FallenWant33(int k)
	{
		int n = 0;
		for (int i = 0; i < fallenAt.Size(); i++)
			if (InArea33(k, fallenAt[i].pos.xy) && LeavesBody(AjarHandler.AmbushClass(fallenAt[i].args[1]))) n++;
		return n;
	}

	// The fallen things of area k whose monster stands at them alive, of the right class, with no target.
	int FallenAlive33(int k)
	{
		int n = 0;
		for (int i = 0; i < fallenAt.Size(); i++)
		{
			if (!InArea33(k, fallenAt[i].pos.xy)) continue;
			Actor a = fallenIs[i];
			class<Actor> c = Actor.GetReplacement(AjarHandler.AmbushClass(fallenAt[i].args[1]));
			if (a && a.bIsMonster && a.health > 0 && a.GetClass() == c && (a.pos.xy - fallenAt[i].pos.xy).Length() < 1 && !a.target) n++;
		}
		return n;
	}

	// go 1: a body at each fallen thing of area k (every one of them leaves one), nothing living in the area
	void FallenGoOne33(int k, string when)
	{
		int all = FallenIn33(k), figs = FallenFigures33(k), want = FallenWant33(k), living = AreaMonsters33(k, true);
		Console.Printf("AJARTEST info the %s %s (go 1): %d fallen things, %d leave a body, %d bodies there; %d monsters living in it",
			AREA33[k], when, all, want, figs, living);
		Check(AREA33[k] .. "Dead" .. when, all >= AREA33_WANT[k] && want == all && figs == want && !living);
	}

	void GalleryGoOne33(string when) { FallenGoOne33(0, when); }

	// go 2's start: each fallen thing's monster of area k alive at it, no body left, as many living there as fallen things
	void FallenGoTwo33(int k)
	{
		int all = FallenIn33(k), alive = FallenAlive33(k), figs = FallenFigures33(k), living = AreaMonsters33(k, true);
		Console.Printf("AJARTEST info the %s at go 2's start: %d fallen things, %d monsters alive at them, %d bodies there; %d monsters living in it",
			AREA33[k], all, alive, figs, living);
		Check(AREA33[k] .. "AliveGoTwo", all >= AREA33_WANT[k] && alive == all && !figs && living == all);
	}

	// go 3's start: nothing of area k spawned again: every monster in it, living or dead, existed at go 2's start
	// (m3GoTwoMon; m3GoTwoIn has a bit for each area it was then in), and less those that came into it from
	// elsewhere in go 2 they are no more than its fallen things; no body at them
	void FallenGoThree33(int k)
	{
		int n = 0, living = 0, came = 0, fresh = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || !InArea33(k, a.pos.xy)) continue;
			n++;
			if (a.health > 0) living++;
			int j = m3GoTwoMon.Find(a);
			if (j == m3GoTwoMon.Size()) fresh++;
			else if (!(m3GoTwoIn[j] & (1 << k))) came++;
		}
		int all = FallenIn33(k), figs = FallenFigures33(k);
		Console.Printf("AJARTEST info the %s at go 3's start: %d monsters in it (%d living), %d came in from elsewhere in go 2, %d new since go 2's start; %d fallen things, %d bodies there",
			AREA33[k], n, living, came, fresh, all, figs);
		Check(AREA33[k] .. "NotSpawnedAgain", m3GoTwoMon.Size() > 0 && all >= AREA33_WANT[k] && !fresh && n - came <= all && !figs);
	}

	// --- the lobbies (third.zs, AjarThirdLock) -----------------------------------------------
	int LockIx(int hallNumber)
	{
		for (int i = 0; i < locks.Size(); i++) if (locks[i].args[0] == hallNumber) return i;
		return -1;
	}

	string LockName(int k) { return HALL33[clamp(locks[k].args[0], 0, 5)]; }

	// Every tic: in a lobby's hall's go, its shutters as at the start until it locks, the ways on shut
	// until the win, no monster of the hall out of it; checked 40 tics after the win. In a later go, the
	// shutters at the tics its go had them.
	void LockChecks33()
	{
		if (paradox || !tgo) return;
		while (m3LockBad.Size() < locks.Size()) { m3LockBad.Push(false); m3LockSeen.Push(false); m3WaysBad.Push(false); m3OutBad.Push(false); m3LockDone.Push(false); }
		int o = ot;
		for (int k = 0; k < locks.Size(); k++)
		{
			AjarThirdLock lk = locks[k];
			int h = HallIx(lk.args[0]);
			if (h < 0) continue;
			int part = halls[h].args[1];
			string n = LockName(k);
			if (part == tgo)
			{
				if (o == 1)
				{
					let it = ThinkerIterator.Create("Actor");
					Actor a;
					while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && HallAt(a.pos.xy) == h) { m3Mon.Push(a); m3MonLock.Push(k); }
				}
				if (o > 1 && lockTic[k] < 0) { m3LockSeen[k] = true; if (!Open3(lk.args[1]) || !Shut3(lk.args[2])) m3LockBad[k] = true; }
				if (o > 1 && wonTic[h] < 0)
					for (int w = 0; w < winners.Size(); w++) if (HallIx(winners[w].args[0]) == h && !Shut3(winners[w].args[1])) m3WaysBad[k] = true;
				for (int i = 0; i < m3Mon.Size(); i++)
				{
					Actor a = m3Mon[i];
					if (m3MonLock[i] != k || !a || a.health <= 0 || HallAt(a.pos.xy) == h) continue;
					if (!m3OutBad[k]) Console.Printf("AJARTEST info a %s of the %s out of it at (%d,%d), tic %d", a.GetClassName(), n, a.pos.x, a.pos.y, o);
					m3OutBad[k] = true;
				}
				if (wonTic[h] >= 0 && o == wonTic[h] + 40 && !m3LockDone[k])
				{
					m3LockDone[k] = true;
					int many = 0;
					for (int i = 0; i < m3Mon.Size(); i++) if (m3MonLock[i] == k) many++;
					bool ways = true;
					for (int w = 0; w < winners.Size(); w++) if (HallIx(winners[w].args[0]) == h && !Open3(winners[w].args[1])) ways = false;
					Console.Printf("AJARTEST info the %s: locked at %d, its inner shutter open at %d, won at %d; %d monsters of it followed", n, lockTic[k], lockOpen[k], wonTic[h], many);
					Check(n .. "LobbyAsAtStartUntilLocked", m3LockSeen[k] && !m3LockBad[k]);
					Check(n .. "WaysOnShutUntilWon", !m3WaysBad[k]);
					Check(n .. "NoMonsterOutOfIt", many > 0 && !m3OutBad[k]);
					Check(n .. "LobbyOpenAtTheWin", Open3(lk.args[1]) && Open3(lk.args[2]) && ways && lockTic[k] >= 0 && lockOpen[k] > lockTic[k]);
				}
			}
			else if (part < tgo)
			{
				int lt = lockTic[k], lo = lockOpen[k], w = wonTic[h];
				if (lt > 0 && o == lt - 1) Check(String.Format("%sOuterOpenUntilItsTic%d", n, tgo), Open3(lk.args[1]) && Shut3(lk.args[2]));
				if (lt >= 0 && o == lt + 20 && (w < 0 || o < w)) Check(String.Format("%sOuterShutAtItsTic%d", n, tgo), Shut3(lk.args[1]));
				if (lo > 0 && o == lo - 1) Check(String.Format("%sInnerShutUntilItsTic%d", n, tgo), Shut3(lk.args[2]));
				if (lo >= 0 && o == lo + 20) Check(String.Format("%sInnerOpenAtItsTic%d", n, tgo), Open3(lk.args[2]));
				if (w >= 0 && o == w + 20)
				{
					bool ways = true;
					for (int x = 0; x < winners.Size(); x++) if (HallIx(winners[x].args[0]) == h && !Open3(winners[x].args[1])) ways = false;
					Check(String.Format("%sOpenAsWon%d", n, tgo), Open3(lk.args[1]) && Open3(lk.args[2]) && ways);
				}
				if (w > 0 && o == w - 1)
				{
					bool shut = true;
					for (int x = 0; x < winners.Size(); x++) if (HallIx(winners[x].args[0]) == h && !Shut3(winners[x].args[1])) shut = false;
					Check(String.Format("%sWaysShutUntilWon%d", n, tgo), shut);
				}
			}
		}
	}

	// The script through a lobby: to `before` (outside it; the shutters as at the start), into it at
	// `inside` (the outer shuts behind, the inner opens), then to `into` in the hall. True once there.
	bool Lobby33(PlayerPawn mo, int hallNumber, Vector2 before, Vector2 inside, double ang, Vector2 into, string what)
	{
		int k = LockIx(hallNumber);
		if (k < 0) { Check("lobbyFound", false); return true; }
		AjarThirdLock lk = locks[k];
		string n = LockName(k);
		if (m3LStep == 0)
		{
			if (!Toward(mo, before, 16)) return false;
			Check(n .. "LobbyBefore", Open3(lk.args[1]) && Shut3(lk.args[2]) && lockTic[k] < 0);
			m3LStep = 1; m3LMark = ot;
			View33(mo, what .. "'s lobby from outside: the outer shutter open, the inner one shut", before.x, before.y, ang, 0);
			return false;
		}
		if (m3LStep == 1)
		{
			if (!Toward(mo, inside, 8)) return false;
			m3LStep = 2;
		}
		if (m3LStep == 2)
		{
			mo.vel.xy = (0, 0);
			if (!Open3(lk.args[2]) && ot - m3LMark < 300) return false;
			Console.Printf("AJARTEST info the %s's lobby: set off into it at %d, locked at %d, the inner shutter open at %d (fully at %d)", n, m3LMark, lockTic[k], lockOpen[k], ot);
			Check(n .. "LobbyLocked", Shut3(lk.args[1]) && Open3(lk.args[2]) && lockTic[k] > m3LMark && lockOpen[k] > lockTic[k] && SecTagged(mo.pos.xy, lk.args[3]));
			m3LStep = 3;
			View33(mo, what .. "'s lobby from inside: the outer shutter shut behind, the hall through the inner one", inside.x, inside.y, ang, 0);
			return false;
		}
		if (!Toward(mo, into, 16))
		{
			// a monster of the hall come to the doorway stands in the way: killed by script (said; seen in a MODE=3 run)
			if ((mo.pos.xy - m3Was).Length() < 1) m3NoMove++; else m3NoMove = 0;
			m3Was = mo.pos.xy;
			if (m3NoMove > 15)
			{
				KillNear33(mo);
				m3NoMove = 0;
			}
			return false;
		}
		m3LStep = 0;
		return true;
	}

	void KillNear33(PlayerPawn mo)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && a.Distance2D(mo) < 96)
			{
				Console.Printf("AJARTEST info a %s stood in the way at (%d,%d): killed by script", a.GetClassName(), a.pos.x, a.pos.y);
				a.DamageMobj(null, null, 10000, 'None');
				m3Killed++;
			}
	}

	// --- the last hall ---------------------------------------------------------------------
	// Every guard dead since the last look: counted by its killer, and its wave (wave 1 is every guard that stands).
	void Kills33(PlayerPawn mo)
	{
		while (m3Counted.Size() < guardIs.Size()) m3Counted.Push(0);
		for (int i = 0; i < guardIs.Size(); i++)
		{
			Actor a = guardIs[i];
			if (!a || a.health > 0 || m3Counted[i]) continue;
			m3Counted[i] = 1;
			Actor by = guardHitBy[i];
			int k = 3;
			if (by == mo) k = 0;
			else for (int s = 0; s < ghosts.Size() && s < 2; s++) if (ghosts[s] && by == ghosts[s]) k = s + 1;
			m3KillBy[12 * (clamp(tgo, 1, 3) - 1) + 4 * (clamp(GuardWave(i), 1, 3) - 1) + k]++;
		}
	}

	void PrintKills33(int go)
	{
		static const string what[] = { "", "standing", "plate 2's", "the floor's" };
		for (int w = 1; w <= 3; w++)
		{
			int b = 12 * (go - 1) + 4 * (w - 1);
			Console.Printf("AJARTEST info kills go=%d wave %d, %s (of %d): the player %d, self 1 %d, self 2 %d, other %d",
				go, w, what[w], WaveOf(w), m3KillBy[b], m3KillBy[b + 1], m3KillBy[b + 2], m3KillBy[b + 3]);
		}
	}

	// --- the rules (last.zs; the lab's checks, lasttest.zs) -------------------------------------------
	// Every tic of modes 1, 3 and 4, before a view's hold (so that nothing checked at a tic is skipped by
	// one): the waves, the share's copies, the staggers counted (none: MAP33 has no stagger). (No levers:
	// lasttest.zs's LeverChecks, SteamTest and BreakerTest are LAST's only.)
	void Extras33(PlayerPawn mo)
	{
		WaveChecks(mo);
		ShareChecks(mo);
		StaggerCount();
		if (ltTurned && !m3TurnAt) m3TurnAt = ot;
	}

	// The staggers of a go: MAP33 has none (args[4] 0), so no earlier self staggered and the rule's line never said.
	void StaggerReport33(int go)
	{
		if (go < 2 || go > 3) return;
		Console.Printf("AJARTEST info go %d: staggered (no stagger: args[4] %d), self 1 %d times, self 2 %d; the line said %d times",
			go, lastMark.args[4], ltStagNat[2 * (go - 1)], ltStagNat[2 * (go - 1) + 1], ltStagLines);
		Check(String.Format("noStagger%d", go), !ltStagLines && !ltStagNat[2 * (go - 1)] && !ltStagNat[2 * (go - 1) + 1] && !lastMark.args[4]);
	}

	// The script's ammunition for the last fight, once a go (said): what the stand's supplies would give and more.
	void Arm33(PlayerPawn mo)
	{
		if (m3Gave) return;
		m3Gave = true;
		Console.Printf("AJARTEST info go %d on its stand with %d bullets, %d rockets; the script gives 200 bullets and 50 rockets more (FireL's)", tgo, mo.CountInv("Clip"), mo.CountInv("RocketAmmo"));
		mo.GiveInventory("Backpack", 1);
		mo.GiveInventory("Clip", 200);
		mo.GiveInventory("RocketAmmo", 50);
	}

	// --- the yard (common.zs; yardtest.zs's checks) ------------------------------------------------
	int m3YGo;                  // the go the yard's checks are in
	int m3YFired[2], m3YIn[2], m3YHall[2], m3YOut[2];   // by self: its fired count last tic; fired in the yard, from the alarm, neither
	int m3YMet[3];              // tics this go's player is on its level with self 1 / self 2 in the yard (go 3: the shared fight)
	int m3YTgt[2];              // ... monster-tics of group 1 then on the player, on the first self
	bool m3YOverlap;            // a self in the yard while the alarm is on
	int m3YFightFrom;

	// The script's fight in the yard: the nearest living monster of group k faced, a bullet each 3 tics and a
	// rocket at what is 192 or more off (the ammunition spent, so that the record sees them; topped up between
	// shots), killed six tics after it was taken. True once the group is all dead (its way opens).
	bool YardFight33(PlayerPawn mo, int k)
	{
		if (cmDone[k] >= 0) { mo.pitch = 0; return true; }
		int o = ot;
		mo.vel.xy = (0, 0);
		if (!m3Aim || m3Aim.health <= 0 || cmMon.Find(m3Aim) == cmMon.Size())
		{
			m3Aim = null;
			double bd = 1e12;
			for (int i = 0; i < cmMon.Size(); i++)
			{
				Actor a = cmMon[i];
				if (!a || cmPart[i] != k || a.health <= 0) continue;
				double d = a.Distance3D(mo);
				if (d < bd) { bd = d; m3Aim = a; }
			}
			m3AimAt = o;
			if (!m3Aim) return false;               // (a pain elemental dying: its lost souls are to come)
		}
		Face(mo, m3Aim);
		int dt = o - m3AimAt;
		if (dt % 3 == 0 && mo.CountInv("Clip") > 0)
		{
			mo.TakeInventory("Clip", 1);
			mo.LineAttack(mo.angle, 4096, mo.pitch, 10, 'Hitscan', "BulletPuff");
			mo.A_StartSound("weapons/chngun", CHAN_WEAPON);
		}
		if (dt == 1 && mo.CountInv("RocketAmmo") > 0 && m3Aim.Distance3D(mo) > 192 && !(m3Aim is "LostSoul"))
		{
			mo.TakeInventory("RocketAmmo", 1);
			mo.SpawnPlayerMissile("Rocket");
		}
		if (dt == 2 && (mo.CountInv("Clip") < 40 || mo.CountInv("RocketAmmo") < 5))
		{
			mo.GiveInventory("Clip", 100);
			mo.GiveInventory("RocketAmmo", 10);
		}
		if (dt >= 6) { m3Aim.DamageMobj(mo, mo, 10000, 'None'); m3Killed++; m3Aim = null; }
		return false;
	}

	// Of self i's record, the shots of the fight in the last hall (from the alarm) gone by: fired or dropped
	// (its yard's shots before are not counted).
	int HallShotsGone(int i)
	{
		AjarTake t = takes[i];
		int n = 0;
		for (int e = 0; e < t.next; e++) if (alarmAt >= 0 && t.evTic[e] >= alarmAt) n++;
		return n;
	}
	int HallShots(int i)
	{
		AjarTake t = takes[i];
		int n = 0;
		for (int e = 0; e < t.evTic.Size(); e++) if (alarmAt >= 0 && t.evTic[e] >= alarmAt) n++;
		return n;
	}

	// How many monsters live that count as kills (the counters: total less killed is these).
	int LivingCounted33()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bCountKill && a.health > 0) n++;
		return n;
	}

	// The seen fallen comers that leave a body, before go k (those of the parts after it); and the bodies lying.
	int YardBodiesWant(int k)
	{
		int n = 0;
		for (int i = 0; i < comers.Size(); i++)
			if (comers[i].args[2] && comers[i].args[1] > k && LeavesBody(AjarHandler.AmbushClass(comers[i].args[0]))) n++;
		return n;
	}
	int YardBodiesThere()
	{
		int n = 0;
		for (int i = 0; i < comerBody.Size(); i++)
			if (comerBody[i] && (comerBody[i].pos.xy - comers[i].pos.xy).Length() < 1 && comerBody[i].args[1] == comers[i].args[0]) n++;
		return n;
	}

	// A go's end (or the level's): what each earlier self fired where, its yard window against the record.
	void YardFireReport33(int go)
	{
		for (int i = 0; i < go - 1 && i < 2 && i < takes.Size() - 1; i++)
		{
			int k = i + 1;
			AjarTake t = takes[i];
			int want = cmCome[k] >= 0 ? EventsIn(t, cmCome[k], cmLeave[k]) : 0;
			int hall = alarmAt >= 0 ? EventsIn(t, alarmAt, 0x7FFFFFFF) : 0;
			Console.Printf("AJARTEST info go %d: self %d fired %d in the yard (%d to %d: its record has %d there), %d from the alarm (%d; its record %d from the alarm), %d elsewhere",
				go, k, m3YIn[i], cmCome[k], cmLeave[k], want, m3YHall[i], alarmAt, hall, m3YOut[i]);
			Check(String.Format("selfFiresApart%d_%d", go, k), !m3YOut[i] && !m3YOverlap && m3YIn[i] == want && want > 0
				&& (alarmAt < 0 || cmLeave[k] <= alarmAt));
			if (go == 2 && m3GTo) Check("gantryShotsFiredAgain", m3GFired == GantryShots33() && m3GFired > 20);     // (what they hit: mode 8; here go 2's script has the wave dead before they come)
			if (go == 2) Console.Printf("AJARTEST info go 2: the first self fired %d of its %d gantry shots again, %d hit, %d damage", m3GFired, GantryShots33(), m3GHits, m3GDealt);
		}
	}

	// Every tic of modes 1, 3 and 4: the yard's rules (yardtest.zs's GoChecks, as MAP33 has them; AgainChecks shared).
	void Yard33Checks(PlayerPawn mo)
	{
		if (!commonMark || paradox || !tgo || m3YGo > 3) return;          // (m3YGo 4: the level's end, reported)
		int o = ot, k = tgo;
		if (m3YGo != k)
		{
			if (m3YGo) { PrintKillsY(m3YGo); YardFireReport33(m3YGo); }
			if (m3YGo == 2)
				Console.Printf("AJARTEST info the yard in go 2: the player on its level while self 1 is in the yard %d tics; group 1 then on the player %d monster-tics, on the first self %d (the floor's fight %d to %d)",
					m3YMet[0], m3YTgt[0], m3YTgt[1], cmCome[2], cmDone[2]);
			m3YGo = k;
			ytCame = ytDoneSeen = false;
			ytNoGroupBad = ytNoGroupSeen = ytWayBad = ytWaySeen = ytWayBad2 = 0;
			ytCounted.Clear();
			m3YOverlap = false;
			for (int i = 0; i < 2; i++) { m3YFired[i] = m3YIn[i] = m3YHall[i] = m3YOut[i] = m3YTgt[i] = 0; }
			for (int i = 0; i < 3; i++) m3YMet[i] = 0;
		}
		CountKillsY(mo);
		if (o == 2)
		{
			int bodies = YardBodiesThere(), want = YardBodiesWant(k), loose = YardLoose(), living = LivingCounted33();
			Console.Printf("AJARTEST info go %d begins (the yard): loose %d, groups' monsters %d, bodies %d of %d; monsters %d killed %d (living and counted %d), the player's kills %d",
				k, loose, cmMon.Size(), bodies, want, level.total_monsters, level.killed_monsters, living, mo.player.killcount);
			Check(String.Format("yardAsAtStart%d", k), loose == 0 && !cmMon.Size() && cmCome[k] < 0 && cmDone[k] < 0);
			Check(String.Format("countersRight%d", k), level.total_monsters - level.killed_monsters == living && mo.player.killcount == level.killed_monsters);
			// the seen fallen: part 2's walkers lie on the floor in go 1 (each at its place), nothing from go 2 on
			Check(String.Format("yardBodies%d", k), bodies == want && (k < 2 ? want >= 30 : want == 0));
			// the ways: open before their go, shut in it, in a later go shut until its group's end then
			bool ways = true;
			for (int w = 1; w <= 3; w++)
			{
				AjarShutter s = WayOf(w);
				if (!s || (w > k ? !s.IsOpen() : !s.IsShut())) ways = false;
			}
			Check(String.Format("yardWaysAtStart%d", k), ways);
			bool tt = true;
			for (int j = 1; j < k; j++) tt = tt && cmLeave[j] > cmCome[j] && HasLine(YardLine(j));
			int has = 0;
			for (int i = 0; i < tLine.Size(); i++) if (tLine[i].IndexOf(" is in the yard ") >= 0) has++;
			for (int j = 1; j < k; j++) Console.Printf("AJARTEST info go %d: self %d is in the yard %d to %d (\"%s\")", k, j, cmCome[j], cmLeave[j], YardLine(j));
			Check(String.Format("yardTimetable%d", k), tt && has == k - 1);
		}
		if (o < 2) return;
		// before the player's step: nothing of this go's group (nor of the earlier ones before their tics)
		if (cmCome[k] < 0) { ytNoGroupSeen++; if (GroupIn(k)) ytNoGroupBad++; }
		for (int j = 1; j < k; j++) if (o < cmCome[j] && GroupIn(j)) ytNoGroupBad++;
		for (int j = k + 1; j <= 3; j++) if (GroupIn(j)) ytNoGroupBad++;
		// the player's step: the group comes, awake, each with a target
		if (!ytCame && cmCome[k] >= 0)
		{
			ytCame = true;
			m3YFightFrom = o;
			int awake = 0, aimed = 0, onP = 0, onS = 0;
			for (int i = 0; i < cmMon.Size(); i++)
			{
				Actor a = cmMon[i];
				if (!a || cmPart[i] != k || a.health <= 0) continue;
				if (!a.bAmbush && (a.target || a.InStateSequence(a.CurState, a.SeeState))) awake++;
				if (a.target) aimed++;
				if (a.target == mo) onP++;
				else if (a.target is "AjarGhost") onS++;
			}
			bool selfThere = false;
			for (int i = 0; i < k - 1; i++) selfThere = selfThere || CommonThere(i);
			Console.Printf("AJARTEST info go %d: on level %d first at %d (at %d,%d): group %d came, %d of %d, awake %d, with a target %d (the player %d, a self %d); before it %d tics looked at, %d bad; a self in the yard %d",
				k, k, o, mo.pos.x, mo.pos.y, k, GroupLiving(k), ComersOf(k), awake, aimed, onP, onS, ytNoGroupSeen, ytNoGroupBad, selfThere);
			Check(String.Format("yardComesAtStep%d", k), cmCome[k] == o && CmAt(mo.pos.xy) == k && GroupLiving(k) == ComersOf(k) && ComersOf(k) > 0
				&& awake == ComersOf(k) && aimed == ComersOf(k) && (selfThere || onP == ComersOf(k)) && ytNoGroupSeen > 100 && !ytNoGroupBad
				&& SaidY().IndexOf("They come for you") >= 0);
		}
		// this go's way: shut until its group is dead, then open for good
		AjarShutter way = WayOf(k);
		if (way && o > 2)
		{
			ytWaySeen++;
			if (cmOpen[k] < 0 && (way.keyed || !way.IsShut())) ytWayBad++;
			if (cmOpen[k] >= 0 && o >= cmOpen[k] + 70 && !way.IsOpen()) ytWayBad++;
		}
		if (!ytDoneSeen && cmDone[k] >= 0)
		{
			ytDoneSeen = true;
			int all = 0, died = 0;
			for (int i = 0; i < cmMon.Size(); i++) if (cmPart[i] == k) { all++; if (cmDied[i]) died++; }
			Console.Printf("AJARTEST info go %d: group %d all dead at %d (came at %d: %d tics); members followed %d (lost souls %d), died %d; way %d shut until then: %d tics looked at, %d bad",
				k, k, o, cmCome[k], o - cmCome[k], all, all - ComersOf(k), died, k, ytWaySeen, ytWayBad);
			// (way 1 with its time not reached yet stays shut, and that is said)
			bool opened = cmOpen[k] == o ? way && way.keyed == HELD_OPEN && SaidY().IndexOf("your way on from the yard is open") >= 0
				: cmOpen[k] < 0 && way && !way.keyed && SaidY().IndexOf("Your way on from the yard opens at") >= 0;
			Check(String.Format("yardDoneTic%d", k), cmDone[k] == o && !GroupLiving(k) && !CommonLives(k) && !ytWayBad && opened);
			AjarTake tk = takes[takes.Size() - 1];
			int bullets = 0, missiles = 0, early = 0, outside = 0;
			for (int e = 0; e < tk.evTic.Size(); e++)
			{
				if (tk.evKind[e] == 1) bullets++;
				if (tk.evKind[e] == 0) missiles++;
				if (tk.evTic[e] < cmCome[k]) early++;
				int j = tk.evTic[e];
				if (j < tk.x.Size() && CmAt((tk.x[j], tk.y[j])) < 0) outside++;
			}
			Console.Printf("AJARTEST info go %d fired in the yard: %d bullets, %d missiles; %d before the coming, %d out of the yard", k, bullets, missiles, early, outside);
			Check(String.Format("yardShotsInTake%d", k), bullets >= ComersOf(k) && missiles > 0 && !early && !outside);
		}
		if (way && cmOpen[k] >= 0 && o == cmOpen[k] + 70) Check(String.Format("yardWayOpen%d", k), way.IsOpen() && ytWayBad == 0);
		// the earlier groups, again (yardtest.zs)
		for (int j = 1; j < k; j++) AgainChecks(mo, j, false);
		// what each earlier self fires, and where it is then: in the yard (its fight there, from its group's tic to
		// its leaving) or from the alarm (the last hall), never else; never both at once
		bool alarm = AlarmOn();
		if (k == 2) { m3GHits = gwHits; m3GDealt = gwDealt; }       // (gone at go 3's start)
		for (int i = 0; i < k - 1 && i < 2 && i < ghosts.Size(); i++)
		{
			let ls = AjarLastSelf(ghosts[i]);
			if (!ls) continue;
			int d = ls.fired - m3YFired[i];
			m3YFired[i] = ls.fired;
			bool yard = CommonThere(i);
			if (yard && alarm) m3YOverlap = true;
			if (d <= 0) continue;
			if (yard) m3YIn[i] += d;
			else if (GantryThere(i)) m3GFired += d;
			else if (alarm) m3YHall[i] += d;
			else m3YOut[i] += d;
		}
		// go 3 (and 2): this go's player on its level while an earlier self is in the yard: the fight shared
		if (CmAt(mo.pos.xy) == k && cmCome[k] >= 0)
			for (int i = 0; i < k - 1 && i < 2; i++)
				if (CommonThere(i))
				{
					m3YMet[i]++;
					if (i == 0)
						for (int m = 0; m < cmMon.Size(); m++)
						{
							Actor a = cmMon[m];
							if (!a || cmPart[m] != 1 || a.health <= 0) continue;
							if (a.target == mo) m3YTgt[0]++;
							else if (a.target == ghosts[0]) m3YTgt[1]++;
						}
				}
	}

	// The yard at the level's end (go 3 through the exit door): the shared fights, the selves' fire.
	void YardEnd33()
	{
		if (!commonMark) return;
		Console.Printf("AJARTEST info the yard in go 3: the player on its level while self 1 is in the yard %d tics, while self 2 is %d; group 1 then on the player %d monster-tics, on the first self %d",
			m3YMet[0], m3YMet[1], m3YTgt[0], m3YTgt[1]);
		Console.Printf("AJARTEST info the yard in go 3: the selves' shots aimed again, self 1 %d of %d hit, self 2 %d of %d", cmShotsHit[0], cmShots[0], cmShotsHit[1], cmShots[1]);
		PrintKillsY(3);
		YardFireReport33(3);
		m3YGo = 4;          // (reported)
	}

	// --- the tic ---------------------------------------------------------------------------
	void Map33Tests(PlayerPawn mo, int mode)
	{
		if (level.totaltime > level.maptime + 10)
		{
			// the exit ends the level and it begins again (next = MAP33): the test is over
			if (!m3Done) { m3Done = true; Check("levelEnded", true); Console.Printf("AJARTEST info the level began again (out by the exit)"); }
			return;
		}
		if (mode == 12) { Look12(mo); return; }
		int t = m3T++;
		double now = MSTimeF();
		double frame = m3Last > 0 ? now - m3Last : 0;
		m3Last = now;
		mo.player.cheats |= CF_GODMODE;
		if (!m3GateSet)
		{
			// modes 1 to 5: way 1's time by script (mode 6: the map's own)
			m3GateSet = true;
			if (mode != 6) for (int i = 0; i < cmWays.Size(); i++) if (cmWays[i].args[0] == 1) cmWays[i].args[2] = M33_TEST_GATE;
			Console.Printf("AJARTEST info way 1 (the gantry's mouth) opens no sooner than %d seconds into go 1%s", WayTime(1) / 35, mode != 6 ? " (by script)" : "");
		}
		if (mode == 5) { Tour33(mo, t); return; }
		if (paradox) mo.player.cheats &= ~CF_GODMODE;
		if (mode == 4 && m3Died > 0 && !thirdLoads) mo.player.cheats &= ~CF_GODMODE;
		if (t % 35 == 0)
			Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) go=%d ot=%d step=%d selves=%d puppets=%d frozen=%d won=%d,%d,%d,%d td=%d exit=%d p1=%d p2=%d killed=%d health=%d loads=%d alarm=%d living=%d sum=%d",
				t, mo.pos.x, mo.pos.y, mo.pos.z, tgo, ot, m3Step, Selves3(), puppets.Size(), tfz.Size(),
				wonTic.Size() > 0 ? wonTic[0] : -9, wonTic.Size() > 1 ? wonTic[1] : -9, wonTic.Size() > 2 ? wonTic[2] : -9, wonTic.Size() > 3 ? wonTic[3] : -9,
				tdOpen, exitDoor && exitDoor.IsOpen(), plates.Size() > 0 && plates[0].pressed, plates.Size() > 1 && plates[1].pressed, m3Killed, mo.health, thirdLoads,
				alarmTic, LastLiving(), plateSum);
		m3Mode = mode;
		m3Wrecks = mode == 7;
		if (!paradox) MarkTick33();
		if (mode == 2) { Map33Paradox(mo, t); return; }
		if (mode == 4) { Map33StandSave(mo, t); return; }
		if (mode == 6) { Map33Gate(mo, t); return; }
		if (mode == 8 || mode == 9) { Map33Second(mo, t); return; }
		if (mode == 10 || mode == 11) { Map33Pair(mo, t); return; }
		m3Shots = mode == 3;
		if (paradox) { if (!m3Pdx) { m3Pdx = t; Check("noParadox", false); Console.Printf("AJARTEST info paradox: %s", paradoxWhy); } return; }
		// measures (not while a view is held)
		if (m3Hold <= 0 && t > 0 && tgo >= 1)
		{
			Measure33(tgo - 1, hallMs, frame);
			if (tgo == 1 && m3Step == 1) Measure33(3, hallMs, frame);
			if (tgo == 2 && m3Step == 7) Measure33(4, hallMs, frame);
			int r = HallIx(3);
			if (tgo == 3 && r >= 0 && hTrack[r] && ot < hTrack[r].first.Size()) Measure33(5, hallMs, frame);
		}
		NewGo33(mo);
		SnapChecks33();
		HungAgain33();
		LockChecks33();
		AlarmChecks(mo);            // lasttest.zs: the last hall at each go's start and at the alarm
		Extras33(mo);
		Yard33Checks(mo);
		Kills33(mo);
		if (tgo == 1) Checks33One(mo);
		else if (tgo == 2) Checks33Two(mo);
		else if (tgo == 3) Checks33Three(mo);
		if (Hold33(mo)) return;
		if (tgo == 1) Go33One(mo);
		else if (tgo == 2) Go33Two(mo, false);
		else if (tgo == 3) Go33Three(mo);
	}

	void NewGo33(PlayerPawn mo)
	{
		if (m3Go == tgo) return;
		if (m3Go == 1) { Report33(0, "go 1"); Report33(3, "the coal yard's fight (go 1: the yard and the boiler house recorded)"); }
		if (m3Go == 2) { Report33(1, "go 2"); Report33(4, "R's fight (go 2: R and the workshop recorded, the yard and the boiler house played)"); }
		if (m3Go >= 1) PrintKills33(m3Go);
		if (m3Go == 2 && m3Mode != 2) StaggerReport33(2);
		if (m3Go && m3Go < 3 && ltWaveSeen)
		{
			Console.Printf("AJARTEST info go %d: %d tics looked at for the waves, %d with a wave that should not be there", m3Go, ltWaveSeen, ltWaveBad);
			Check(String.Format("noLaterWave%d", m3Go), ltWaveSeen > 1000 && !ltWaveBad);
		}
		ltWaveSeen = ltWaveBad = 0;
		ltOn2 = ltInHall = -1;
		m3Phase = m3Leg = m3TurnAt = 0;
		if (tgo >= 2) Sizes33(String.Format("at go %d's start", tgo));
		m3Go = tgo;
		m3Step = 0;
		m3LStep = 0;
		m3Route = -1;
		m3Aim = null;
		m3Gave = false;
		m3Counted.Clear();
		ltTurned = ltAlarmChecked = ltDoorChecked = false;
		ltFirst.Clear();
		Console.Printf("AJARTEST info go %d: god mode; the script kills (hall fights: shot at six tics, then killed; elsewhere what comes in sight)", tgo);
	}

	// --- go 1 ------------------------------------------------------------------------------
	void Checks33One(PlayerPawn mo)
	{
		int o = ot;
		int yard = HallIx(1), r = HallIx(3);
		if (o == 2)
		{
			Check("goOneBegun", tgo == 1 && parts == 3 && plates.Size() == 2 && halls.Size() == 5 && exitDoor && !Selves3() && locks.Size() == 3 && lastMark);
			Console.Printf("AJARTEST info posts %d, bodies %d (of %d that leave one), monsters in the level %d, guards %d", posts.Size(), Bodies33(), WantBodies33(), level.total_monsters, guards.Size());
			// the future seen: a body at each post that leaves one, nothing alive in R, its shutters open
			Check("bodiesInR", posts.Size() >= 9 && GantryOn() && seconds.Size() == 10 && gwCame < 0 && !gwMon.Size() && Bodies33() == WantBodies33() && !HallLives(r) && Open3(M33_GSHUT) && Open3(M33_STEEL));
			MarksGoOne33();             // (and with each body of a post that bursts, its marks)
			Check("gateShutAtTheStart", Shut3(M33_GATE) && HallLives(yard));
			Check("towerOpenBeforeItsGo", Open3(M33_TSHUT) && halls.Size() == 5);
			// the lobbies at the start: the outer shutters open, the inner shut; the workshop's (go 2) and its way on as before its go
			bool lobbies = true;
			for (int k = 0; k < locks.Size(); k++) if (!Open3(locks[k].args[1]) || !Shut3(locks[k].args[2])) lobbies = false;
			Check("lobbiesAtTheStart", lobbies && locks.Size() == 3);
			Check("workshopWayOnOpenBeforeItsGo", Open3(3382) && Shut3(3380) && Shut3(3381));
			GalleryGoOne33("AtTheStart");
			FallenGoOne33(1, "AtTheStart");
			FallenGoOne33(2, "AtTheStart");
			Console.Printf("AJARTEST info part 2's fallen things: %d in all (%d in the gallery, %d in the workshop, %d on the mezzanine)",
				fallenAt.Size(), FallenIn33(0), FallenIn33(1), FallenIn33(2));
			// the last hall's rules: the cast by waves (skill 3), the share; no levers, no vents, no stagger
			Console.Printf("AJARTEST info the last hall: %d guards, by wave %d, %d, %d; share copies %d; levers %d, vents %d; stagger %d",
				guards.Size(), WaveOf(1), WaveOf(2), WaveOf(3), ShareCopiesAll(), levers.Size(), vents.Size(), lastMark.args[4]);
			Check("lastHallRules", guards.Size() == 25 && waves == 3 && WaveOf(1) == WaveWant(1) && WaveOf(2) == WaveWant(2) && WaveOf(3) == WaveWant(3)
				&& ShareCopiesAll() == 3 && levers.Size() == 0 && vents.Size() == 0 && lastMark.args[4] == 0);
		}
		// the gallery again, from the coal yard (the script in it: its fight begins)
		if (!m3GalYard && m3Step >= 1 && HallAt(mo.pos.xy) == yard) { m3GalYard = true; GalleryGoOne33("FromTheYard"); }
		// the workshop again, from the yard's terrace once its fight is over (through PUMPSHUT, open before the hall's go),
		// and the mezzanine from the gantry
		if (!m3WorkTerrace && m3Step == 9)
		{
			m3WorkTerrace = true;
			FallenGoOne33(1, "FromTheTerrace");
			Check("pumpShutOpenFromTheTerrace", Open3(3382) && wonTic[HallIx(2)] < 0);
		}
		if (!m3MezzGantry && SecTagged(mo.pos.xy, M33_GANTRY_TAG)) { m3MezzGantry = true; FallenGoOne33(2, "FromTheGantry"); }
		if (windSays) m3WindBad = true;         // (the wind plate is not told of in go 1)
		// the gate: shut while anything lives in the yard
		if (o > 2 && wonTic[yard] < 0)
		{
			m3GateSeen = true;
			if (!Shut3(M33_GATE) || !HallLives(yard)) m3GateBad = true;
		}
		// the bodies, from the gantry: each in sight from some place on it
		if (SecTagged(mo.pos.xy, M33_GANTRY_TAG))
		{
			while (m3PostSeen.Size() < postIs.Size()) m3PostSeen.Push(false);
			for (int i = 0; i < postIs.Size(); i++) if (postIs[i] is "AjarFigure" && mo.CheckSight(postIs[i], SF_IGNOREVISIBILITY)) m3PostSeen[i] = true;
			MarksSeen33(mo);
		}
	}

	void Go33One(PlayerPawn mo)
	{
		int o = ot;
		int yard = HallIx(1), boil = HallIx(4), r = HallIx(3);
		let h = Doors();
		AjarDoor blue = Door32(2);
		if (m3Step == 0)
		{
			if (Once33(1)) View33(mo, "S, the gatehouse: the start", 384, 2600, 90, 4);
			else if (Once33(2)) View33(mo, "S: the case of three on its west wall", 260, 2912, 180, 4);
			else if (Walk33(mo, 0)) m3Step = 20;
			if (m3Step == 0) Clear33(mo);
		}
		if (m3Step == 20)
		{
			Clear33(mo);
			if (Lobby33(mo, 1, (512, 3480), (512, 3640), 90, (512, 3790), "the coal yard"))
			{
				m3Step = 1; m3From = o;
				View33(mo, "the coal yard from its mouth: the fight to come", 512, 3780, 50, 2);
			}
		}
		if (m3Step == 1 && Fight33(mo, yard, true)) { m3Step = 2; m3Mark = o; Console.Printf("AJARTEST info the yard's fight: %d to %d", m3From, o); }
		if (m3Step == 2)
		{
			if (wonTic[yard] < 0 || o < wonTic[yard] + 40) return;
			Check("gateShutUntilTheYardIsClear", m3GateSeen && !m3GateBad);
			Check("gateOpensWhenClear", Open3(M33_GATE) && !HallLives(yard));
			m3Step = 3;
			View33(mo, "the coal yard after its fight: the heaps, the bowed bunker wall, the west bank", 1800, 3800, 160, 2);
		}
		if (m3Step == 3 && m3Shots && m3Hold <= 0 && Once33(14))
			View33(mo, "the gallery through the coal yard's east window (go 1): its monsters dead, as go 2 leaves them", 1500, 3740, 345, 4);
		else if (m3Step == 3 && Walk33(mo, 1)) m3Step = 21;
		if (m3Step == 21 && Lobby33(mo, 4, (1890, 4416), (2008, 4416), 0, (2110, 4416), "the boiler house")) m3Step = 22;
		if (m3Step == 22 && Walk33(mo, 23))
		{
			m3Step = 4; m3From = o;
			View33(mo, "the boiler house: the boilers, the catwalk", 2120, 3760, 45, -4);
		}
		if (m3Step == 4 && Fight33(mo, boil, true))
		{
			m3Step = 5;
			Console.Printf("AJARTEST info the boiler house's fight: %d to %d", m3From, o);
			View33(mo, "the gallery through the boiler house's window (go 1): its monsters dead, as go 2 leaves them", 2150, 3740, 345, 4);
		}
		if (m3Step == 5)
		{
			if (wonTic[boil] < 0) return;
			if (Walk33(mo, 2)) { blue.Used(mo); Check("blueTaken", h.carried == blue); m3Step = 6; }
		}
		if (m3Step == 6 && Walk33(mo, 3))
		{
			h.FindFrame(101).Activate(mo);
			Check("blueHung", blue.frame == h.FindFrame(101) && !h.carried);
			m3Step = 7; m3Mark = o;
		}
		if (m3Step == 7)
		{
			if (o == m3Mark + 1) View33(mo, "BLUE hung in the first boiler's face", 2288, 3950, 90, 6);
			Toward(mo, (2288, 4320), 8);
			if (mo.pos.y > 4800)
			{
				Console.Printf("AJARTEST info through BLUE: at (%d,%d,%d), floor %d, part %d, boiler house tag %d", mo.pos.x, mo.pos.y, mo.pos.z,
					mo.floorz, PartAt(mo.pos.xy), SecTagged(mo.pos.xy, 3344));
				Check("catwalkReached", mo.floorz == 128 && PartAt(mo.pos.xy) == 1);
				m3Step = 8;
				View33(mo, "the catwalk, back west to BLUE's far side", 3400, 4900, 180, 2);
			}
		}
		if (m3Step == 8)
		{
			Clear33(mo);
			if (Walk33(mo, 4)) { m3Step = 30; m3Mark = o; }
			if (m3Route == 4 && m3Ix == 3 && Once33(3)) View33(mo, "the pump room", 3660, 4920, 315, 2);
			if (m3Route == 4 && m3Ix == 7 && Once33(4)) View33(mo, "the stack court: the chimney's foot", 4950, 4650, 315, -6);
			if (m3Route == 4 && m3Ix == 10 && Once33(11)) View33(mo, "the stack court from the south: the imps' ledge round the north-east", 5300, 3800, 45, -4);
		}
		// the yard: from the terrace's entry onto its level (group 1 comes), its fight, then by the gantry's west mouth
		if (m3Step == 30)
		{
			Clear33(mo);
			if (Walk33(mo, 24)) { m3Step = 31; Console.Printf("AJARTEST info go 1 on the terrace from %d (group 1 came at %d)", m3Mark, cmCome[1]); }
		}
		if (m3Step == 31)
		{
			if (cmCome[1] >= 0 && o >= cmCome[1] + 30 && m3Shots && Once33(16))
				View33(mo, "the yard from the terrace (go 1): the bodies on the floor, group 1 over it", 4800, 3290, 222, 12);
			else if (YardFight33(mo, 1))
			{
				m3Step = 9; m3Mark = o;
				Console.Printf("AJARTEST info go 1: the terrace's fight from %d to %d", cmCome[1], o);
			}
		}
		if (m3Step == 9 && m3Mode == 6)
		{
			// mode 6: before the wind plate until way 1 opens (Gate33Wait)
			Clear33(mo);
			if (Gate33Wait(mo)) m3Step = 10;
		}
		else if (m3Step == 9)
		{
			// (mode 3: where Vadim stood, the terrace's west edge, looking west through PUMPSHUT into the workshop)
			if (m3Shots && m3Hold <= 0 && Once33(20))
			{
				View33(mo, "the workshop through PUMPSHUT from the yard's terrace (go 1): its fight dead, as go 2 leaves it", 4760, 3200, 199, 0);
				return;
			}
			Clear33(mo);
			StayAt(mo, (4960, 3330));
			int waitTo = M33_GANTRY + (m3Shots ? M33_GANTRY3 : m3Wrecks ? M33_GANTRY7 : 0);     // (modes 3 and 7: go 2 is held up by its views)
			if (o == waitTo - 1) Console.Printf("AJARTEST info go 1 at the foot of the gantry from %d, waiting until %d", m3Mark, waitTo);
			if (o >= waitTo) m3Step = 10;
		}
		if (m3Step == 10 && Walk33(mo, 5)) { m3Step = 11; m3Mark = o; }
		if (m3Step == 11)
		{
			if (o == m3Mark + 1) Look(mo, mo.pos.xy, 270, 24);
			if (o == m3Mark + 6)
			{
				Check("gantryOverBodies", SecTagged(mo.pos.xy, M33_GANTRY_TAG) && mo.pos.z == 0 && Bodies33() == WantBodies33()
					&& Open3(M33_GSHUT) && gwCame >= 0 && gwMon.Size() == seconds.Size() && GantryLives() && !HallLives(r) && Shut3(M33_STORE));      // (over the first fight's bodies, the second wave alive)
				View33(mo, "R from the gantry (go 1): the bodies at the posts, the second wave come over them", 5600, 3330, 300, 22);
				int bad = 0, s, t, e, w, l;
				for (int i = 0; i < posts.Size(); i++) if (postBursts[i] && MarksAt33(i) != 1) bad++;
				[s, t, e, w, l] = MarkCounts33();
				Check("marksFromTheGantry", !bad && Burst33() == M33_BURST && s == M33_BURST && t == M33_SOOTS && e == 0 && w == M33_BURST && !l);
				ViewW33(mo, "R from the gantry over casing 1 and condenser 1 (go 1): the body in the condenser, its floodlight fallen, the soot up the wall; the wave just come", 5560, 3330, 270, 6);
			}
			if (o >= m3Mark + 8 && m3Wrecks && m3Hold <= 0 && Once33(23))
			{
				ViewW33(mo, "R from the gantry's middle (go 1): the second wave come", 6048, 3330, 270, 12);
				return;
			}
			if (o >= m3Mark + 8 && GantryFight33(mo)) return;
			if (o >= m3Mark + 8)
			{
				if (m3Wrecks && m3Hold <= 0 && Once33(22))
				{
					ViewW33(mo, "R from the gantry over the pit, casing 2 and condenser 2 (go 1): the bodies, the floodlights fallen, the soot up the wall", 6350, 3330, 270, 6);
					return;
				}
				if (m3Shots && m3Hold <= 0 && Once33(21))
				{
					View33(mo, "the mezzanine from the gantry (go 1): its five imps dead, as go 2 leaves them", 5300, 3300, 240, 4);
					return;
				}
				if (m3Route == 6 && m3Ix == 5 && Once33(12)) View33(mo, "the corridor to stand 1: its supplies", 7400, 3520, 0, 0);
				if (Walk33(mo, 6))
				{
					int seen = 0, want = 0;
					for (int i = 0; i < postIs.Size(); i++)
						if (postIs[i] is "AjarFigure") { want++; if (i < m3PostSeen.Size() && m3PostSeen[i]) seen++; }
					Console.Printf("AJARTEST info bodies seen from the gantry: %d of %d", seen, want);
					Check("everyBodySeenFromTheGantry", want > 0 && seen == want);
					int ss = 0, ts = 0, es = 0, ls = 0, us = 0;
					for (int i = 0; i < m3MkSeenS.Size(); i++) { if (m3MkSeenS[i]) ss++; if (m3MkSeenU[i]) us++; }
					for (int k = 0; k < m3MkSeenT.Size(); k++) if (m3MkSeenT[k]) ts++;
					for (int k = 0; k < m3MkSeenE.Size(); k++) if (m3MkSeenE[k]) es++;
					for (int k = 0; k < m3MkSeenL.Size(); k++) if (m3MkSeenL[k]) ls++;
					Console.Printf("AJARTEST info marks seen from the gantry: %d scorches of %d, %d soots of %d, %d burns down an edge of %d, %d fallen floodlights of %d; %d posts of %d with an upright mark in sight",
						ss, Burst33(), ts, soots.Size(), es, drips.Size(), ls, lamps.Size(), us, Burst33());
					Check("everyMarkSeenFromTheGantry", ss == Burst33() && ts == soots.Size() && es == drips.Size() && ls == lamps.Size() && us == Burst33() && ss > 0);
					m3Step = 12; m3Mark = o;
				}
			}
		}
		if (m3Step == 12) Last33One(mo);
		if (m3Step == 13) Walk33(mo, 7);
	}

	// go 1 on stand 1: the alarm at plate 1, held under fire until the alarm + M33_HOLD1 (m3Quick: the door + 50)
	void Last33One(PlayerPawn mo)
	{
		int o = ot;
		if (o == m3Mark + 2) Check("standSaveOne", standSaved && SecTagged(mo.pos.xy, StandTag(1)));       // (the alarm rings as the plate is come to)
		Arm33(mo);
		bool extras = m3Mode != 2;
		// (modes 1, 3, 4: the share taken at the alarm + M33_SHARE, then back onto the plate)
		if (extras && alarmTic >= 0 && o - alarmTic >= M33_SHARE && shareGone < 0) ShareWalk(mo, (8544, 3544));
		else StayAt(mo, (8448, 3456));
		if (alarmTic < 0)
		{
			if (o == m3Mark + 30) Check("alarmAtPlateOne", false);
			return;
		}
		int a = o - alarmTic;
		if (a == 1) Check("alarmAtPlateOne", alarmTic <= m3Mark + 3 && plates[0].mine && lastGate && LastLiving() == WaveOf(1) && WaveIn(1) == WaveOf(1));
		if (extras) ShareTakenCheck(mo);
		FireL(mo, o);
		if (!ltDoorChecked && tdOpen)
		{
			ltDoorChecked = true;
			m3PlateAt = o;
			Console.Printf("AJARTEST info time door 1 open at %d (the alarm + %d): sum %d of %d", o, a, plateSum, LastNeed());
			Check("doorOneAtSum", plateSum == LastNeed() && LastNeed() == 35 * 30 && a >= LastNeed() - 1);
		}
		if (!tdOpen && plateSum == LastNeed() - 1) Check("doorOneShutBefore", !tdOpen);
		if (a == 100) View33(mo, "stand 1 (go 1): the share's sphere, real since the alarm, in the corner by the east wall", 8448, 3456, 18, 8);
		if (a == 600) View33(mo, "stand 1 in the fight (go 1): plate 1 held, the hall below", 8448, 3456, 250, 16);
		if (a == 685) View33(mo, "the hall from stand 1 (go 1): its east half, toward the exit door", 8448, 3456, 290, 22);
		if (a == M33_HOLD1 || (m3Quick && tdOpen && o == m3PlateAt + 50))
		{
			AjarTake t = takes[0];
			int bullets = 0, missiles = 0, early = 0, yard = 0;
			for (int e = 0; e < t.evTic.Size(); e++)
			{
				int j = t.evTic[e];
				// (what it fired in the yard's fight before is the yard's: Yard33Checks)
				if (j <= alarmTic && cmCome[1] >= 0 && j >= cmCome[1] && j < t.x.Size() && CmAt((t.x[j], t.y[j])) >= 0) { yard++; continue; }
				if (j <= alarmTic && j < t.x.Size() && SecTagged((t.x[j], t.y[j]), M33_GANTRY_TAG)) continue;       // (and from the gantry: gantry.zs)
				if (t.evKind[e] == 1) bullets++;
				if (t.evKind[e] == 0) missiles++;
				if (j <= alarmTic) early++;
			}
			Console.Printf("AJARTEST info go 1 fired: %d bullets, %d missiles, %d before the alarm (and %d in the yard before); leaves plate 1 at %d", bullets, missiles, early, yard, o);
			Check("shotsInTake", bullets > 50 && !early && tdOpen);      // (rockets: only at what is not a demon, 256 or more off: few)
			m3Step = 13;
			mo.pitch = 0;
		}
	}

	// --- go 2 ------------------------------------------------------------------------------
	void Checks33Two(PlayerPawn mo)
	{
		int o = ot;
		int yard = HallIx(1), boil = HallIx(4), r = HallIx(3);
		if (o == 0) Check("boxTwo", tgo == 2 && BoxOf(mo) == 2 && takes.Size() == 2);
		if (o == 0) Check("noWindLineInGoOne", !m3WindBad);
		if (windSays && !m3WindLogged)
		{
			m3WindLogged = true;
			int who;
			int next = ThirdWindNext(who);
			Console.Printf("AJARTEST info the wind plate told of at %d of go 2 (the player at (%d,%d)); the next step onto a plate at %d: \"%s\"",
				windSaid, mo.pos.x, mo.pos.y, next, Doors().said);
			Check("windLineSaidInGoTwo", windSays == 1 && windSaid == o && next - o > 350 && Doors().said.IndexOf("winds the clock on") >= 0);
		}
		if (o == 1)
		{
			Check("rAliveAndIdle", PostsLiving() == posts.Size() && PostsIdle33() && !Bodies33() && Open3(M33_GSHUT) && Shut3(M33_STEEL) && !tdOpen && gwCame < 0 && !gwMon.Size());
			Check("noMarksAtGoTwosStart", MarksNone33());
			Check("firstSelf", Selves3() == 1 && SelfAsRecord(0));
			Check("yardHidden", HallThings(yard, true) == 0 && HallThings(yard, false) > 0 && HallPuppets(yard) > 0);
			Check("blueAsAtTheStart", !Door32(2).frame && !Door32(2).carried);
			Check("hallEmptyAgain", LastLoose() == 0 && LastLiving() == 0 && lastGate && lastGate.IsShut() && takes.Size() == 2);
			// part 2's fallen things (the gallery, the workshop, the mezzanine): each one's monster alive at it, no
			// body left; noted for go 3. The workshop (a window hall with a lobby, won when nothing of it lives) not
			// won before they stand there, its way on shut
			for (int k = 0; k < 3; k++) FallenGoTwo33(k);
			int work = HallIx(2);
			Check("workshopNotWonAtGoTwosStart", work >= 0 && wonTic[work] < 0 && HallLives(work) && Shut3(3382) && hTrack[work]);
			m3GoTwoMon.Clear(); m3GoTwoIn.Clear();
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
				if (a.bIsMonster)
				{
					int bits = 0;
					for (int k = 0; k < 3; k++) if (InArea33(k, a.pos.xy)) bits |= 1 << k;
					m3GoTwoMon.Push(a); m3GoTwoIn.Push(bits);
				}
		}
		// the gate as the yard was won in go 1
		if (wonTic[yard] > 0 && o == wonTic[yard] - 1) Check("gateShutBeforeTheYardWasWon", Shut3(M33_GATE));
		if (wonTic[yard] >= 0 && o == wonTic[yard] + 40) Check("gateOpenAsTheYardWasWon", Open3(M33_GATE));
		if (r >= 0 && wonTic[r] >= 0 && o == wonTic[r] + 20)
		{
			Check("rWonOpensTheSteelDoorAndTheGantry", Open3(M33_STEEL) && Open3(M33_GSHUT) && !HallLives(r));
			Console.Printf("AJARTEST info R won at %d of go 2; the first self comes onto the gantry at %d", wonTic[r], watchTic.Size() ? watchTic[0] : -1);
			Check("rWonBeforeTheFirstSelfComes", watchTic.Size() == 1 && watchTic[0] > wonTic[r] && gwCame < 0 && Shut3(M33_STORE));
			// every bursting post's marks came with its monster's death, and all are there now
			MarkReport33("R won");
			Console.Printf("AJARTEST info marks: %d deaths of bursting posts in go 2, %d with all their marks the tic after", m3MkDeaths, m3MkAtDeath);
			Check("marksWithEachDeath", m3MkDeaths == Burst33() && m3MkAtDeath == m3MkDeaths);
			Check("allMarksWhenRWon", MarksAll33());
			Check("marksAsTheBodiesInGoTwo", !m3MkBad[0] && !m3MkBad[1] && m3MkLook[0] > 0 && m3MkLook[1] > 0);
		}
	}

	void Go33Two(PlayerPawn mo, bool slow)
	{
		int o = ot;
		int work = HallIx(2), r = HallIx(3);
		let h = Doors();
		AjarDoor violet = Door32(5);
		if (slow) { mo.vel.xy = (0, 0); return; }
		if (m3Step == 0)
		{
			if (o >= 20 && Once33(5)) View33(mo, "box 2: S through the glass, the first self setting off", 640, 2360, 90, 0);
			if (o > 26)
			{
				Clear33(mo);
				if (Walk33(mo, 8)) { m3Step = 20; m3NoMove = 0; }
				if (m3Route == 8 && m3Ix == 4 && Once33(6)) View33(mo, "the gallery: the coal yard's fight through the glass (played)", 1150, 3560, 60, 0);
				else if (m3Step == 0 && m3Route == 8)
				{
					// a monster of the gallery (alive from this go's start: AjarThirdFallen) in the way: killed by script (said)
					if ((mo.pos.xy - m3Was).Length() < 1) m3NoMove++; else m3NoMove = 0;
					m3Was = mo.pos.xy;
					if (m3NoMove > 15) { KillNear33(mo); m3NoMove = 0; }
				}
			}
		}
		if (m3Step == 20)
		{
			Clear33(mo);
			if (Lobby33(mo, 2, (3000, 3160), (2848, 3160), 180, (2816, 3000), "the workshop"))
			{
				m3Step = 1; m3From = o;
				View33(mo, "the workshop from its door: the fight to come", 2816, 3040, 300, 0);
			}
		}
		if (m3Step == 1 && Fight33(mo, work, true)) { m3Step = 2; Console.Printf("AJARTEST info the workshop's fight: %d to %d", m3From, o); }
		if (m3Step == 2 && Walk33(mo, 9)) { violet.Used(mo); Check("violetTaken", h.carried == violet); m3Step = 3; }
		if (m3Step == 3 && Walk33(mo, 10))
		{
			h.FindFrame(102).Activate(mo);
			Check("violetHung", violet.frame == h.FindFrame(102) && !h.carried);
			m3Step = 4;
		}
		if (m3Step == 4)
		{
			Toward(mo, (2560, 2784), 8);
			if (mo.pos.x < 2500) { Check("armouryReached", mo.pos.y > 2240 && mo.pos.y < 2496 && PartAt(mo.pos.xy) == 2); m3Step = 5; View33(mo, "the armoury, through VIOLET", 2400, 2300, 20, 0); }
		}
		if (m3Step == 5 && Walk33(mo, 11)) { m3Step = 6; Check("plasmaRifle", mo.CountInv("PlasmaRifle") > 0); }
		if (m3Step == 6)
		{
			Toward(mo, (2300, 2368), 8);
			if (mo.pos.x > 2600) { m3Step = 7; m3Route = -1; }
		}
		if (m3Step == 7)
		{
			if (wonTic[work] < 0) return;
			Clear33(mo);
			if (m3Route == 12 && m3Ix == 3 && Once33(7)) View33(mo, "the yard from the head of its west stairs (go 2): the floor, the terrace, the ledges", 3990, 2880, 0, 6);
			if (Walk33(mo, 12)) { m3Step = 32; Console.Printf("AJARTEST info go 2 on the yard's floor (group 2 came at %d)", cmCome[2]); }
		}
		// the yard: down onto the floor (group 2 comes), its fight, out by the east stairs
		if (m3Step == 32)
		{
			if (cmCome[2] >= 0 && o >= cmCome[2] + 25 && m3Shots && Once33(17))
				View33(mo, "the yard from its floor (go 2): group 2 coming, the north ledge and the terrace above", 4260, 2880, 20, -8);
			else if (YardFight33(mo, 2))
			{
				m3Step = 33;
				Console.Printf("AJARTEST info go 2: the floor's fight from %d to %d", cmCome[2], o);
				if (m3Shots) View33(mo, "the pump shed in the yard's west wall (go 2): the secret, its doorway", 4210, 2512, 180, 2);
			}
		}
		if (m3Step == 33)
		{
			Clear33(mo);
			if (Walk33(mo, 25))
			{
				m3Step = 8; m3RFrom = o; m3From = o;
				View33(mo, "R from its floor (go 2): every post's monster, idle", 5120, 2380, 40, 6);
				ViewW33(mo, "R from its floor at the start (go 2): every floodlight standing, lit; no mark", 5150, 2820, 0, -2);
			}
		}
		if (m3Step == 8)
		{
			if (mo.pos.z > -124) return;
			if (WreckViews33(mo)) return;
			if (Fight33(mo, r, true)) { m3Step = 9; m3RTo = o; Console.Printf("AJARTEST info R's fight: %d to %d", m3RFrom, o); }
		}
		if (m3Step == 9)
		{
			// (on to stand 2: the second wave, which comes later, is left alone, and its stores)
			if (wonTic[r] < 0 || o < wonTic[r] + 20) return;
			if (m3Wrecks && Once33(26)) { ViewW33(mo, "R won (go 2), from the floor at its west end: no floodlight standing", 5150, 2820, 0, -2); return; }
			if (m3Wrecks && Once33(27)) { ViewW33(mo, "R won (go 2), seen from the gantry (a camera): every post's marks", 6048, 3330, 270, 6); return; }
			if (m3Wrecks && Once33(15)) { ViewW33(mo, "R won (go 2), the mastermind's pit from its north rail (a camera 64 over the floor): the scorch, the wreck, the soot up the wall behind", 6048, 2900, 270, 4, 64); return; }
			if (m3Wrecks && !(m3Once & (1 << 24)))
			{
				// (the first self comes, and its wave with it: killed by script, for the stores)
				if (gwCame < 0) return;
				if (gwDone < 0) { if (o == gwCame + 10) KillR8(mo); return; }
				if (o < gwDone + 40) return;
				Once33(24);
				Check("storesOpenInTheView", Open3(M33_STORE) && Open3(M33_STEEL));
				ViewW33(mo, "R's east wall from the second casing's top (go 2): the row of shut bays, the steel door and the stores open", 6420, 2656, 0, 4);
				return;
			}
			if (Walk33(mo, 13)) { m3Step = 10; m3Mark = o; }
		}
		if (m3Step == 10) Last33Two(mo);
		if (m3Step == 11) Walk33(mo, 14);
	}

	// go 2 on stand 2: until the alarm + M33_STEP2 on the pale copy of the share (the first self's: nothing
	// happens), then onto plate 2 (wave 2 comes) by the stand's west side, held from then; not firing until the
	// alarm + M33_QUIET (what the first self does), then firing; leaves at the alarm + M33_HOLD2 (m3Quick: the
	// door + 50). `die`: killed at the alarm + M33_DIE.
	void Last33Two(PlayerPawn mo, bool die = false)
	{
		int o = ot;
		if (o == m3Mark + 2) Check("standSaveTwo", standSaved && SecTagged(mo.pos.xy, StandTag(2)) && alarmTic < 0);
		if (o == m3Mark + 4) View33(mo, "stand 2 before the alarm (go 2): plate 2, stand 1 across the hall", 7744, 2880, 20, 8);
		if (o == m3Mark + 80) View33(mo, "stand 2 (go 2): the share's pale copy (the first self's) by the pillar, the wind plate beyond it", 7780, 2716, 128, 4);
		Arm33(mo);
		if (die && m3Died) return;
		Vector2 copy = (7648, 2752);
		Vector2 plate = (7744, 2880);
		Vector2 side = (7660, 2870);
		if (m3Phase == 0)
		{
			if (alarmTic >= 0 && o >= alarmTic + M33_STEP2 && (mo.pos.xy - copy).Length() < 8) { NotMineCheck(mo); m3Phase = 1; m3Leg = 0; }
			else if (m3Leg == 0) { if (Toward(mo, side)) m3Leg = 1; }
			else StayAt(mo, copy);
		}
		if (m3Phase == 1)
		{
			if (m3Leg == 0) { if (Toward(mo, side)) m3Leg = 1; }
			else if (Toward(mo, plate)) m3Phase = 2;
		}
		if (m3Phase == 2) StayAt(mo, plate);
		if (alarmTic < 0) return;
		int a = o - alarmTic;
		if (ltOn2 > alarmTic && o == ltOn2 + 30) Check("sumWhilePlateOneOn", plateSum >= 27 && plates[1].mine && plates[0].pressed);
		if (ltOn2 > alarmTic && o == ltOn2 + 40) View33(mo, "wave 2 from plate 2 (go 2): the knights on the floor, the cacodemons over it", 7744, 2880, 5, 14);
		if (a == M33_QUIET)
		{
			int dmg = 0;
			for (int i = 0; i < guardSelfDmg.Size(); i++) dmg += guardSelfDmg[i];
			let g = AjarLastSelf(ghosts[0]);
			Console.Printf("AJARTEST info go 2, %d tics after the alarm: the first self did %d damage, was hit %d times, its health %d; it fired %d of %d",
				a, dmg, g ? g.hits : -1, g ? g.health : -1, HallShotsGone(0), HallShots(0));
			Check("selfFiresAgain", dmg > 0 && HallShotsGone(0) > 0);
			// (wave 1 alone at the alarm: fewer guards, most aimed at the first self from the start, and those it
			// shoots first die first; if none has turned yet, looked at until go 2 leaves its plate)
			if (ltTurned) Check("turnsOnSelf", true);
			else Console.Printf("AJARTEST info go 2: no guard turned on the first self yet at the alarm + %d: looked at until the plate is left", a);
			Check("selfHitUnharmed", g && g.hits > 0 && g.health == g.SpawnHealth() && g.bShootable);
		}
		if (die && a == M33_DIE)
		{
			m3Died = m3T;
			mo.player.cheats &= ~CF_GODMODE;
			mo.DamageMobj(null, null, 10000, 'None', DMG_FORCED);
			Check("killedOnStandTwo", mo.health <= 0 && SecTagged(mo.pos.xy, StandTag(2)));
			return;
		}
		if (a >= M33_QUIET) FireL(mo, o);
		if (!ltDoorChecked && tdOpen)
		{
			ltDoorChecked = true;
			m3PlateAt = o;
			Console.Printf("AJARTEST info time door 2 open at %d (the alarm + %d): sum %d of %d", o, a, plateSum, LastNeed());
			Check("doorTwoAtSum", plateSum == LastNeed() && LastNeed() == 35 * 15 && a >= LastNeed() - 1);
			Check("doorTwoWithBothPlates", exitOpened && plates[0].pressed && !plates[0].mine && plates[1].mine);
		}
		if (!tdOpen && plateSum == LastNeed() - 1) Check("doorTwoShutBefore", !tdOpen);
		if (a == 700) View33(mo, "stand 2 in the fight (go 2): the first self on stand 1 firing again", 7744, 2880, 25, 10);
		if (tdOpen && (a == M33_HOLD2 || (m3Quick && o == m3PlateAt + 50)))
		{
			Console.Printf("AJARTEST info go 2 on plate 2 from %d to %d", m3Mark, o);
			Check("windLineSaidOnceInGoTwo", windSays == 1);
			Console.Printf("AJARTEST info go 2: a guard first turned on the first self at %d (the alarm + %d)", m3TurnAt, m3TurnAt - alarmTic);
			if (!ltTurned || m3TurnAt - alarmTic > M33_QUIET) Check("turnsOnSelf", ltTurned);       // (not checked at + M33_QUIET)
			m3Step = 11;
			mo.pitch = 0;
		}
	}

	// --- go 3 ------------------------------------------------------------------------------
	void Checks33Three(PlayerPawn mo)
	{
		int o = ot;
		int work = HallIx(2), r = HallIx(3), yard = HallIx(1);
		if (o == 0) Check("boxThree", tgo == 3 && BoxOf(mo) == 3 && takes.Size() == 3);
		if (o == 1) Check("hallEmptyThree", LastLoose() == 0 && LastLiving() == 0 && takes.Size() == 3 && lastGate && lastGate.IsShut());
		if (o == 2)
		{
			Check("twoSelves", Selves3() == 2 && SelfAsRecord(0) && SelfAsRecord(1));
			Check("rPlayedFromItsStart", HallPuppets(r) >= posts.Size() && HallThings(r, true) == 0 && Shut3(M33_STEEL) && Open3(M33_GSHUT));
			Check("workshopPlayed", HallPuppets(work) > 0 && HallThings(work, true) == 0);
			Check("pinkAsAtTheStart", !Door32(6).frame);
			for (int i = 0; i < tLine.Size(); i++) Console.Printf("AJARTEST info timetable: %s", tLine[i]);
			// (the plates and the exit door; with waves a fire line each earlier self; the share's line; no lever's)
			// (and the yard: a line each earlier self, when it is there)
			int yardLines = 0;
			for (int l = 0; l < tLine.Size(); l++) if (tLine[l].IndexOf(" is in the yard ") >= 0) yardLines++;
			Check("timetableLines", tLine.Size() == 3 + 2 + (shareSelf >= 0) + yardLines && FireLinesRight() && shareSelf == 0 && !levers.Size()
				&& yardLines == 2);
			// part 2's fallen things: nothing spawned again (a monster that came into an area from elsewhere in go 2 is
			// told apart); the workshop's real things are held unseen while its record plays (workshopPlayed)
			for (int k = 0; k < 3; k++) FallenGoThree33(k);
			// no mark before the record's first death of a bursting post
			bool none = true;
			for (int i = 0; i < posts.Size(); i++) if (postBursts[i] && (i >= m3MkDied.Size() || m3MkDied[i] < 0 || o < m3MkDied[i]) && MarksAt33(i) != 0) none = false;
			Check("noMarksAtGoThreesStart", none && Burst33() == M33_BURST);
		}
		if (wonTic[r] > 0 && o == wonTic[r] - 1) Check("steelShutBeforeRWasWon", Shut3(M33_STEEL) && Open3(M33_GSHUT));
		if (wonTic[r] >= 0 && o == wonTic[r] + 13) Check("shuttersOpenAsRWasWon", Open3(M33_STEEL) && Open3(M33_GSHUT));
		if (wonTic[yard] >= 0 && o == wonTic[yard] + 40) Check("gateOpenAsTheYardWasWon3", Open3(M33_GATE));
		// the tower's exit: shut while anything lives in the tower
		int tower = HallIx(5);
		if (o == 2) Check("towerShutAtGoThree", tower >= 0 && Shut3(M33_TSHUT) && HallLives(tower) && hTrack[tower]);
		if (o > 2 && tower >= 0 && wonTic[tower] < 0)
		{
			m3TowerSeen = true;
			if (!Shut3(M33_TSHUT) || !HallLives(tower)) m3TowerBad = true;
		}
		// the exit door as the timetable has it (sampled; not within 15 tics of a change)
		if (o % 35 == 3 && exitDoor && !m3Through)
		{
			bool want = false, near = false;
			for (int s = 0; s < heldFrom.Size(); s++)
			{
				int a = heldFrom[s] + 1, b = heldTo[s] + openTics;
				if (o >= a && o < b) want = true;
				if (abs(o - a) < 15 || abs(o - b) < 15) near = true;
			}
			if (!near)
			{
				m3ExitSeen2++;
				if (want != exitDoor.IsOpen() || !want != exitDoor.IsShut()) { m3ExitBad++; Console.Printf("AJARTEST info exit door at %d: wanted %d, open %d", o, want, exitDoor.IsOpen()); }
			}
		}
		if (alarmTic >= 0 && o == alarmTic + M33_QUIET + 100)
		{
			Console.Printf("AJARTEST info go 3 at the alarm + 400 (self 2 fires from + 300): self 1 fired %d of %d, self 2 %d of %d", HallShotsGone(0), HallShots(0), HallShotsGone(1), HallShots(1));
			Check("twoSelvesFiring", HallShotsGone(0) > 0 && HallShotsGone(1) > 0 && Selves3() == 2);
		}
		if (alarmTic < 0 && alarmAt > 0 && o == alarmAt - 1) Check("gateShutBeforeAlarm", lastGate && lastGate.IsShut());
		if (exitOpened && !m3ExitSeen)
		{
			m3ExitSeen = true;
			Check("exitOpenedByTheTwoEarlierSelves", plates[0].pressed && plates[1].pressed && !plates[0].mine && !plates[1].mine);
			Console.Printf("AJARTEST info the exit door opens at %d of go 3; the player at (%d,%d)", o, mo.pos.x, mo.pos.y);
		}
		if (Through(mo) && !m3Through)
		{
			m3Through = true;
			m3ThroughAt = o;
			Console.Printf("AJARTEST info through the exit door at %d (the exit door open until %d)", o, exitUntil);
			Check("throughTheExitDoor", tgo == 3 && !paradox && m3Crossed);
			if (m3Mode != 2) YardEnd33();
			Console.Printf("AJARTEST info the exit door: %d samples, %d not as the timetable", m3ExitSeen2, m3ExitBad);
			Check("exitAsTimetable", m3ExitSeen2 > 20 && !m3ExitBad);
			if (m3Mode != 2) StaggerReport33(3);
			PrintKills33(3);
			Sizes33("at the exit");
			MarkReport33("at the exit");
			Console.Printf("AJARTEST info marks: the record's puppets at the posts, 2 tics before and after each death: %d of %d as the marks", m3MkRecOk, m3MkRec);
			Check("marksByTheRecord", !m3MkBad[2] && m3MkLook[2] > 0 && m3MkRec == 2 * Burst33() && m3MkRecOk == m3MkRec);
			Check("marksAsTheBodies", !m3MkBad[0] && !m3MkBad[1] && !m3MkBad[2] && MarksAll33());
			Check("marksAtTheEnginesTics", MarkTicsAsEngine33());
			Report33(2, "go 3");
			Report33(5, "go 3 while R is played (every hall played: the yard, the boiler house, the workshop, R; none recorded)");
		}
	}

	void Go33Three(PlayerPawn mo)
	{
		int o = ot;
		let h = Doors();
		AjarDoor pink = Door32(6);
		if (m3Step == 0)
		{
			if (o >= 6 && Once33(9)) View33(mo, "box 3: S through the glass, two selves", 192, 2510, 90, 0);
			Clear33(mo);
			if (m3Route == 15 && m3Ix == 3 && Once33(10)) View33(mo, "the cable tunnel", 300, 2048, 0, 0);
			if (Walk33(mo, 15)) { pink.Used(mo); Check("pinkTaken", h.carried == pink); m3Step = 1; View33(mo, "the switchyard", 1330, 2060, 330, -4); }
		}
		if (m3Step == 1)
		{
			Clear33(mo);
			if (Walk33(mo, 16))
			{
				h.FindFrame(103).Activate(mo);
				Check("pinkHung", pink.frame == h.FindFrame(103) && !h.carried);
				m3Step = 2;
				View33(mo, "the switchyard from PINK's frame: the gravel banks along the north", 2700, 1440, 150, 2);
			}
		}
		if (m3Step == 2)
		{
			Toward(mo, (2900, 1440), 8);
			if (mo.pos.x > 2930 && mo.pos.y > 1792)
			{
				Check("relayRoomReached", PartAt(mo.pos.xy) == 3);
				m3Step = 3;
				View33(mo, "the relay room: the workshop through its window (played)", 3260, 1980, 90, 0);
			}
		}
		if (m3Step == 3)
		{
			Clear33(mo);
			if (Walk33(mo, 17)) { m3Step = 4; View33(mo, "the cooling pond from the foot of the steps", 3488, 1690, 290, -2); }
		}
		if (m3Step == 4)
		{
			// through the water: the pond's fight, killed as it comes in sight
			Clear33(mo);
			if (Walk33(mo, 18))
			{
				m3Step = 5;
				Check("outfallReached", PartAt(mo.pos.xy) == 3 && mo.floorz == -8);
				View33(mo, "the outfall: the cooling tower from the channel, before the drop", 4500, 1024, 0, -8);
			}
		}
		if (m3Step == 5)
		{
			Clear33(mo);
			Walk33(mo, 19);
			if (mo.pos.x > 4560 && mo.pos.z <= M33_TF + 1)
			{
				int tower = HallIx(5);
				Check("droppedIntoTheTower", mo.floorz == M33_TF && HallAt(mo.pos.xy) == tower && Shut3(M33_TSHUT) && HallLives(tower));
				m3Step = 6; m3From = o; m3Route = -1;
				View33(mo, "the cooling tower from its floor: the cyberdemon on the basin, the ring ledge", 4620, 1024, 0, 6);
			}
		}
		if (m3Step == 6 && Fight33(mo, HallIx(5), false)) { m3Step = 7; Console.Printf("AJARTEST info the tower's fight: %d to %d", m3From, o); }
		if (m3Step == 7)
		{
			int tower = HallIx(5);
			if (wonTic[tower] < 0 || o < wonTic[tower] + 40) return;
			Check("towerShutUntilItIsClear", m3TowerSeen && !m3TowerBad);
			Check("towerOpensWhenClear", Open3(M33_TSHUT) && !HallLives(tower));
			Console.Printf("AJARTEST info the tower won at %d of go 3", wonTic[tower]);
			m3Step = 8;
		}
		if (m3Step == 8)
		{
			Clear33(mo);
			if (Walk33(mo, 20)) { m3Step = 34; Console.Printf("AJARTEST info go 3 on the south ledge (group 3 came at %d)", cmCome[3]); }
		}
		// the yard: onto the corner piece and the south ledge (group 3 comes), its fight, back to the duct stairs
		if (m3Step == 34)
		{
			if (cmCome[3] >= 0 && o >= cmCome[3] + 30 && m3Shots && Once33(18))
				View33(mo, "the yard from the south ledge (go 3): group 3 over the floor, the terrace and the north ledge across it", 4600, 2180, 105, -2);
			else if (YardFight33(mo, 3)) { m3Step = 35; Console.Printf("AJARTEST info go 3: the south ledge's fight from %d to %d", cmCome[3], o); }
		}
		if (m3Step == 35)
		{
			Clear33(mo);
			if (Walk33(mo, 26))
			{
				Check("throughTheTowerIntoTheDuct", PartAt(mo.pos.xy) == 3 && mo.floorz == -128);
				m3Step = 9;
			}
		}
		if (m3Step == 9)
		{
			// in the duct, at go 2's fight in R (or after it)
			Clear33(mo);
			if (m3Wrecks)
			{
				// (mode 7: once on coming, before R's first burst if it is not yet, once after the last)
				if (Once33(30))
				{
					MarkSpan33();
					ViewW33(mo, String.Format("the duct (go 3) at %d, %s R's first burst (%d): the floodlights by the posts", o, o < m3MkFirst ? "before" : "after", m3MkFirst), 5700, 1950, 80, -4);
					return;
				}
				if (o >= m3MkLast + 40)
				{
					ViewW33(mo, String.Format("the duct (go 3) at %d, after R's last burst (%d): no floodlight standing", o, m3MkLast), 5700, 1950, 80, -4);
					m3Step = 10;
				}
				return;
			}
			if (o >= (m3RFrom + m3RTo) / 2)
			{
				View33(mo, "the duct: go 2's fight in R through the glass (go 3)", 5700, 1950, 90, 0);
				m3Step = 10;
			}
		}
		if (m3Step == 10)
		{
			Clear33(mo);
			if (Walk33(mo, 21)) { m3Step = 11; m3Mark = o; }
		}
		if (m3Step == 11)
		{
			// on stand 3, not firing, until the alarm + M33_CROSS with the exit door open
			if (o == m3Mark + 2) Check("standSaveThree", standSaved && SecTagged(mo.pos.xy, StandTag(3)) && alarmTic < 0);
			if (o == m3Mark + 4) View33(mo, "stand 3 before the alarm (go 3): the gate shut, the hall empty", 8384, 2300, 60, 10);
			if (o == m3Mark + 80) View33(mo, "stand 3 (go 3): the share's pale copy in the corner behind the pillar", 8544, 2348, 268, 12);
			if (o == m3Mark + 156) View33(mo, "the hall from stand 3's east end (go 3): the floor where wave 3 will come, the exit door behind the cabinets", 8544, 2348, 50, 14);
			// onto stand 3's copy of the share (the first self's: nothing) round the pillar's west and south, and back
			int a = alarmTic >= 0 ? o - alarmTic : -1;
			if (a == M33_NOTMINE3 || a == M33_NOTMINE3 + 51) m3Leg = 0;
			if (a >= M33_NOTMINE3 && a <= M33_NOTMINE3 + 50)
			{
				if (m3Leg == 0) { if (Toward(mo, (8420, 2212))) m3Leg = 1; }
				else StayAt(mo, (8544, 2208));
				if (a == M33_NOTMINE3 + 50) NotMineCheck(mo);
			}
			else if (a > M33_NOTMINE3 + 50 && m3Leg == 0) { if (Toward(mo, (8420, 2212))) m3Leg = 1; }
			else StayAt(mo, (8384, 2300));
			if (alarmTic >= 0 && o == alarmTic + 300) View33(mo, "stand 3 in the fight (go 3): both earlier selves firing again", 8384, 2300, 70, 10);
			if (alarmTic >= 0 && o >= alarmTic + M33_CROSS && exitDoor.IsOpen())
			{
				Check("exitOpenAtTheCrossing", exitDoor.IsOpen() && lastGate.IsOpen() && plates[0].pressed && plates[1].pressed);
				m3Step = 12; m3Was = mo.pos.xy; m3NoMove = 0;
				Console.Printf("AJARTEST info go 3 crosses at %d (the alarm + %d), guards living %d", o, o - alarmTic, LastLiving());
			}
		}
		if (m3Step == 12)
		{
			if (!m3Crossed && SecTagged(mo.pos.xy, lastMark.args[0]) && mo.pos.y > 2500) m3Crossed = true;
			if (m3Crossed && mo.pos.x > 8620 && Once33(13)) { View33(mo, "the crossing (go 3): the exit door ahead", mo.pos.x, mo.pos.y, 20, 4); return; }
			// something stands in the way: it is killed by script (said)
			if ((mo.pos.xy - m3Was).Length() < 1) m3NoMove++; else m3NoMove = 0;
			m3Was = mo.pos.xy;
			if (m3NoMove > 15)
			{
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next()))
					if (a.bIsMonster && a.health > 0 && a.Distance2D(mo) < 96)
					{
						Console.Printf("AJARTEST info a %s stood in the way at (%d,%d): killed by script", a.GetClassName(), a.pos.x, a.pos.y);
						a.DamageMobj(null, null, 10000, 'None');
					}
				m3NoMove = 0;
			}
			if (m3Crossed && Once33(19))
			{
				View33(mo, "the panes from the hall floor (go 3, before the door): the control room lit behind the two northern bays", 8400, 3060, 10, -6);
				return;
			}
			if (Walk33(mo, 22, 12)) { m3Step = 40; Console.Printf("AJARTEST info go 3 in the control room at %d (the alarm + %d)", o, o - alarmTic); }
		}
		Control33(mo);
	}

	// --- go 3's end: the control room behind the exit door (PLAN.md, "MAP33: the control room, the level's end") ---
	const M33_PANE_X = 9024;                // the panes' line (map_station.py's PANES), the console's wall
	static const double M33_EYE_Y[] = { 3072, 3296 };   // 32 east of each pane's middle (PANE_EYES)
	bool m3GoesOn;
	int m3PaneAt;
	int m3ThroughAt;            // the tic of go 3 the player was first through the exit door (in the lobby)
	int m3Rooms;                // where behind the door the player has been: 1 the lobby, 2 the stair, 4 the landing, 8 the room
	int m3RkAt;
	double m3RkMin;
	Actor m3Rk;

	// Sight in the sectors only (map_station.py's sees()): every point of the line, 8 apart, inside the level (not in
	// the solid between rooms: IsPointInLevel) and between its sector's floor and ceiling. The panes, the railings
	// and the bays' mouths are lines: what the player sees through, not what a monster does (the panes block sight).
	bool GeoSees33(Vector3 a, Vector3 b)
	{
		Vector3 d = b - a;
		int n = max(1, int(d.xy.Length() / 8));
		for (int i = 1; i < n; i++)
		{
			Vector3 p = a + d * (double(i) / n);
			if (!level.IsPointInLevel(p)) return false;
			Sector s = level.PointInSector(p.xy);
			if (!(s.floorplane.ZAtPoint(p.xy) < p.z && p.z < s.ceilingplane.ZAtPoint(p.xy))) return false;
		}
		return true;
	}

	// Self k (0, 1) on its plate: there, not pale, the plate pressed by it.
	bool OnPlate33(int k)
	{
		if (k >= ghosts.Size() || !ghosts[k] || k >= plates.Size() || !plates[k] || k >= takes.Size() - 1 || ot >= takes[k].x.Size()) return false;
		return plates[k].pressed && !plates[k].mine && !PaleAt(takes[k], ot) && (ghosts[k].pos.xy - plates[k].pos.xy).Length() < 32;
	}

	string SelfAt33(int k)
	{
		if (k >= ghosts.Size() || !ghosts[k]) return "none";
		double dx = 0, dy = 0;
		if (k < plates.Size() && plates[k]) { dx = ghosts[k].pos.x - plates[k].pos.x; dy = ghosts[k].pos.y - plates[k].pos.y; }
		return String.Format("(%d,%d), %d,%d from its plate", int(ghosts[k].pos.x), int(ghosts[k].pos.y), int(dx), int(dy));
	}

	bool SeenFrom33(int k, Vector3 eye)
	{
		return k < ghosts.Size() && ghosts[k] && GeoSees33(eye, ghosts[k].pos + (0, 0, 41));
	}

	Line Switch33()
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.special == 243 && l.v1.p.x == M33_PANE_X && l.v2.p.x == M33_PANE_X) return l;
		}
		return null;
	}

	void Control33(PlayerPawn mo)
	{
		int o = ot;
		if (m3Step >= 12 && Through(mo))
		{
			int was = m3Rooms;
			if (mo.pos.x < 9104) m3Rooms |= 1;
			else if (mo.pos.x < 9296 && mo.pos.y < 2944) m3Rooms |= 2;
			else if (mo.pos.y < 2960) m3Rooms |= 4;
			else m3Rooms |= 8;
			if (was != m3Rooms) Console.Printf("AJARTEST info behind the exit door at %d: %s", o,
				m3Rooms == 1 ? "the lobby" : m3Rooms == 3 ? "the stair" : m3Rooms == 7 ? "the landing" : "the control room");
		}
		if (m3Through && !m3GoesOn && o >= m3ThroughAt + 35) { m3GoesOn = true; Check("levelGoesOnBehindTheDoor", Through(mo) && mo.health > 0 && !paradox); }
		if (m3Step == 40)
		{
			// to the south pane: the hall through it, both selves on their plates; no monster sees through it
			if (!Walk33(mo, 27)) return;
			mo.angle = 168; mo.pitch = 0;
			// (go 1's self steps off plate 1 for the sphere at the alarm + 900, about when the script comes here:
			// it looks until both stand on their plates, 5 seconds at most)
			if (!m3PaneAt) m3PaneAt = o;
			if (!(OnPlate33(0) && OnPlate33(1)) && o < m3PaneAt + 175) return;
			if (o > m3PaneAt) Console.Printf("AJARTEST info at the south pane from %d: waited %d tics for both selves on their plates", m3PaneAt, o - m3PaneAt);
			Vector3 eye = (mo.pos.xy, mo.pos.z + 41);
			// (plate 2 is seen whole from here; plate 1 but for its north-east corner, behind the bay's mouth: where
			// the first self stands on it is the player's in go 1, so its sight is said, and checked at the console)
			Console.Printf("AJARTEST info at the south pane at %d (the alarm + %d): self 1 on plate 1 %d at %s, seen %d; self 2 on plate 2 %d at %s, seen %d",
				o, o - alarmTic, OnPlate33(0), SelfAt33(0), SeenFrom33(0, eye), OnPlate33(1), SelfAt33(1), SeenFrom33(1, eye));
			Check("southPaneShowsTheSelves", OnPlate33(0) && OnPlate33(1) && SeenFrom33(1, eye));
			// a monster's eye in the bay behind the pane, and one in the room: only the room's sees the player
			let bay = Actor.Spawn("AjarTourCam33", (8992, 3072, -24 + 48));
			let room = Actor.Spawn("AjarTourCam33", (9200, 3100, 48));
			bool bs = bay.CheckSight(mo, SF_IGNOREVISIBILITY), rs = room.CheckSight(mo, SF_IGNOREVISIBILITY);
			bay.Destroy(); room.Destroy();
			Check("noMonsterSeesThroughThePane", !bs && rs);
			// a bullet from the room at the hall stops at the pane
			FLineTraceData tr;
			mo.LineTrace(VectorAngle(-1312, -192), 2048, 0, TRF_THRUACTORS, 41, data: tr);
			Console.Printf("AJARTEST info a bullet through the south pane: hit %d at (%d,%d)", tr.HitType, tr.HitLocation.x, tr.HitLocation.y);
			Check("paneStopsABullet", tr.HitType == TRACE_HitWall && tr.HitLine && tr.HitLine.v1.p.x == M33_PANE_X && tr.HitLocation.x >= M33_PANE_X - 1);
			m3Step = 42;
			View33(mo, "the hall through the south pane (go 3): the first self on plate 1, the second on plate 2, a revenant in the bay before it", mo.pos.x, mo.pos.y, 168, 0);
			return;
		}
		if (m3Step == 42)
		{
			if (!Walk33(mo, 28)) return;
			mo.angle = 196; mo.pitch = 0;
			Vector3 eye = (mo.pos.xy, mo.pos.z + 41);
			Console.Printf("AJARTEST info at the north pane at %d: self 1 at %s seen %d, self 2 at %s seen %d", o, SelfAt33(0), SeenFrom33(0, eye), SelfAt33(1), SeenFrom33(1, eye));
			Check("northPaneShowsSelfTwo", OnPlate33(1) && SeenFrom33(1, eye));
			m3Step = 43;
			View33(mo, "the hall through the north pane (go 3): the second self on plate 2 across the hall", mo.pos.x, mo.pos.y, 196, 0);
			return;
		}
		if (m3Step == 43)
		{
			// a rocket fired at the south pane from the room bursts on it (the player away at the north pane, out of its blast)
			if (!m3Rk && !m3RkAt)
			{
				m3Rk = Actor.Spawn("Rocket", (9060, 3040, 30));
				m3Rk.target = mo;
				m3Rk.angle = 180;
				m3Rk.vel = (-m3Rk.speed, 0, 0);
				m3RkAt = o; m3RkMin = 1e9;
			}
			if (m3Rk && m3Rk.bMissile) m3RkMin = min(m3RkMin, m3Rk.pos.x);
			if (o < m3RkAt + 8) return;
			Console.Printf("AJARTEST info a rocket at the south pane: as far west as x %d", m3RkMin);
			Check("paneStopsARocket", m3RkMin > M33_PANE_X && (!m3Rk || !m3Rk.bMissile));
			m3Step = 45;
		}
		if (m3Step == 45)
		{
			if (!Walk33(mo, 29)) return;
			mo.angle = 180; mo.pitch = 0;
			// at the console: the selves still on their plates, each seen from a pane; the level not ended on the way;
			// the master switch the level's one end
			Vector3 e1 = (9056, M33_EYE_Y[0], 41), e2 = (9056, M33_EYE_Y[1], 41);
			bool seen1 = SeenFrom33(0, e1) || SeenFrom33(0, e2), seen2 = SeenFrom33(1, e1) || SeenFrom33(1, e2);
			Console.Printf("AJARTEST info at the console at %d (the alarm + %d; plate 1 held to %d, the exit door open to %d): self 1 on plate 1 %d at %s seen %d, self 2 on plate 2 %d at %s seen %d",
				o, o - alarmTic, heldLast, exitUntil, OnPlate33(0), SelfAt33(0), seen1, OnPlate33(1), SelfAt33(1), seen2);
			Check("selvesOnTheirPlatesAtTheConsole", OnPlate33(0) && OnPlate33(1) && seen1 && seen2);
			Check("noEndBeforeTheSwitch", m3Rooms == 15 && Through(mo) && !paradox);
			int exits = 0;
			for (int i = 0; i < level.lines.Size(); i++) if (level.lines[i].special == 243 || level.lines[i].special == 244) exits++;
			Line sw = Switch33();
			Check("theSwitchIsTheOnlyEnd", exits == 1 && sw && (sw.activation & SPAC_Use) != 0 && (sw.activation & SPAC_Cross) == 0
				&& min(sw.v1.p.y, sw.v2.p.y) <= mo.pos.y && mo.pos.y <= max(sw.v1.p.y, sw.v2.p.y));
			m3Step = 46; m3Mark = o;
			View33(mo, "the console and the master switch (go 3), a pane at each hand", 9200, 3184, 180, 6);
			return;
		}
		if (m3Step == 46)
		{
			// USE, as a player presses it (the use line traced from the player at the console)
			mo.angle = 180; mo.pitch = 0;
			Line sw = Switch33();
			mo.player.cmd.buttons = BT_USE;
			mo.CheckUse();
			mo.player.cmd.buttons = 0;
			Console.Printf("AJARTEST info USE at the console at %d: the master switch %s", o, sw && sw.special == 0 ? "thrown" : "not thrown");
			Check("masterSwitchEndsTheLevel", sw && sw.special == 0);
			m3Step = 47;
		}
	}

	// --- the wrecks and the scorched walls (third.zs: Bursts, ThirdMarks; PLAN.md, "MAP33: the wrecks and the
	// scorched walls (built 2026-12-10)") -------------------------------------------------------------------------
	// Every tic of every go (all modes but the tour): each bursting post's marks (its scorch, its soot up the wall,
	// its burn down its floor's edge, its floodlight's wreck) are all there or all not, and there exactly when its body is, by what the test sees
	// itself: go 1 the post's body (an AjarFigure); go 2 its monster dead (the tic noted, m3MkDied); go 3 the clock at
	// or past that tic. In go 3 the record's puppet at the post is checked too: alive 2 tics before the noted death,
	// in its death 2 tics after (m3MkRec, m3MkRecOk).
	int m3MkLook[3];
	int m3MkBad[3];
	int m3MkSaid, m3MkDeaths, m3MkAtDeath, m3MkRec, m3MkRecOk;
	Array<int> m3MkDied;
	Array<int> m3MkSlot;                    // the record's slot of each bursting post's monster (go 2; its puppet in go 3)
	Array<bool> m3MkSeenS, m3MkSeenU;       // go 1 on the gantry: each bursting post's scorch, an upright mark of it, in sight
	Array<bool> m3MkSeenT, m3MkSeenE, m3MkSeenL;    // and each soot, each burn down an edge, each fallen floodlight
	bool m3Wrecks;                          // mode 7: the views of the marks
	int m3MkFirst, m3MkLast;

	int Burst33()
	{
		int n = 0;
		for (int i = 0; i < postBursts.Size(); i++) if (postBursts[i]) n++;
		return n;
	}

	// a bursting post's marks: 1 all there (scorch, soots and burns seen, floodlights toppled and dark), 0 none of
	// them (hidden, the floodlights standing whole and lit), -1 some and not others
	int MarksAt33(int i)
	{
		int on = 0, off = 0;
		if (postScorch[i]) { if (postScorch[i].bInvisible) off++; else on++; }
		for (int k = 0; k < soots.Size(); k++) if (sootPost[k] == i && soots[k]) { if (soots[k].bInvisible) off++; else on++; }
		for (int k = 0; k < drips.Size(); k++) if (dripPost[k] == i && drips[k]) { if (drips[k].bInvisible) off++; else on++; }
		for (int k = 0; k < lamps.Size(); k++)
		{
			let l = lamps[k];
			if (lampPost[k] != i || !l) continue;
			bool bright = l.CurState && l.CurState.bFullbright;
			if (l.bFlatSprite || l.bInvisible || l.pos != l.home) return -1;
			if (l.wrecked && !bright && l.CurState == l.FindState("Wreck")) on++;
			else if (!l.wrecked && bright && l.CurState == l.SpawnState) off++;
			else return -1;
		}
		return on && off ? -1 : on ? 1 : 0;
	}

	// the marks seen now: scorches, soots, burns down an edge, floodlights fallen, floodlights whole
	int, int, int, int, int MarkCounts33()
	{
		int s = 0, t = 0, e = 0, w = 0, l = 0;
		for (int i = 0; i < postScorch.Size(); i++) if (postScorch[i] && !postScorch[i].bInvisible) s++;
		for (int k = 0; k < soots.Size(); k++) if (soots[k] && !soots[k].bInvisible) t++;
		for (int k = 0; k < drips.Size(); k++) if (drips[k] && !drips[k].bInvisible) e++;
		for (int k = 0; k < lamps.Size(); k++) if (lamps[k]) { if (lamps[k].wrecked) w++; else l++; }
		return s, t, e, w, l;
	}

	// every mark of the level is a bursting post's, where it belongs: its scorch at the post; its soot on R's south wall
	// (the first wall south), within FAN_SHIFT of straight behind the post, its foot over the post's floor; its burn
	// against the edge of the post's floor; its floodlight beside it (within 160)
	bool MarksOnlyAtBursting33()
	{
		let it = ThinkerIterator.Create("AjarThirdBurn");
		AjarThirdBurn a;
		int n = 0;
		while (a = AjarThirdBurn(it.Next()))
		{
			n++;
			int i = -1;
			if (a is "AjarThirdScorch") i = postScorch.Find(AjarThirdScorch(a));
			else if (a is "AjarThirdSoot") { int k = soots.Find(AjarThirdSoot(a)); if (k < soots.Size()) i = sootPost[k]; }
			else if (a is "AjarThirdDrip") { int k = drips.Find(AjarThirdDrip(a)); if (k < drips.Size()) i = dripPost[k]; }
			else if (a is "AjarThirdLamp") { int k = lamps.Find(AjarThirdLamp(a)); if (k < lamps.Size()) i = lampPost[k]; }
			if (i < 0 || i >= posts.Size() || !postBursts[i]) return false;
			Vector2 p = posts[i].pos.xy;
			double fz = level.PointInSector(p).floorplane.ZAtPoint(p);
			if (a is "AjarThirdScorch" && (a.pos.xy != p || a.pos.z != fz + 1)) return false;
			if (a is "AjarThirdSoot" && (abs(a.pos.x - p.x) > FAN_SHIFT || a.pos.y != M33_RSOUTH + 1 || a.pos.z < fz)) return false;
			if (a is "AjarThirdDrip" && (a.pos.x != p.x || level.PointInSector(a.pos.xy - (0, 2)).floorplane.ZAtPoint(a.pos.xy - (0, 2)) != fz
				|| a.pos.z + a.height != fz)) return false;
			if (a is "AjarThirdLamp" && (AjarThirdLamp(a).home.xy - p).Length() > 160) return false;
		}
		return n == Burst33() + soots.Size() + drips.Size() + lamps.Size();
	}

	// (the record's puppet of post i's monster, by its slot, shows a picture of its class's death)
	bool PuppetDying33(int i, out bool found)
	{
		found = false;
		class<Actor> cls = AjarHandler.AmbushClass(posts[i].args[1]);
		int r = HallIx(posts[i].args[0]);
		if (i >= m3MkSlot.Size() || m3MkSlot[i] < 0) return false;
		for (int k = 0; k < puppets.Size(); k++)
		{
			AjarEcho e = puppets[k];
			if (!e || puppetTrack[k] != 100 + r || puppetSlot[k] != m3MkSlot[i] || slotCls[puppetSlot[k]] != cls) continue;
			found = true;
			State st = GetDefaultByType(cls).FindState("Death");
			for (int n = 0; st && n < 60; n++)
			{
				if (st.sprite == e.sprite && st.Frame == e.frame) return true;
				if (st.tics == -1) break;
				st = st.NextState;
			}
			return false;
		}
		return false;
	}

	void MarkTick33()
	{
		if (paradox || tgo < 1 || tgo > 3) return;
		while (m3MkDied.Size() < posts.Size()) { m3MkDied.Push(-1); m3MkSlot.Push(-1); }
		for (int i = 0; i < posts.Size(); i++)
		{
			if (!postBursts[i]) continue;
			Actor m = postIs[i];
			bool want;
			if (tgo == 1) want = m is "AjarFigure";
			else if (tgo == 2)
			{
				want = m && m.bIsMonster && m.health <= 0;
				if (want && m3MkDied[i] < 0)
				{
					m3MkDied[i] = ot; m3MkDeaths++;
					AjarTrack tr = hTrack[HallIx(posts[i].args[0])];
					int j = tr ? tr.live.Find(m) : 0;
					if (tr && j < tr.live.Size()) m3MkSlot[i] = tr.liveSlot[j];
					// (the monster walks its island: the body lies where it died, the marks at the post, as go 1 saw them)
					Console.Printf("AJARTEST info marks: post %d (%d) dead at %d of go 2, %d from its post, on its floor %d; its record's slot %d",
						i, posts[i].args[1], ot, int((m.pos.xy - posts[i].pos.xy).Length()), m.pos.z == postScorch[i].pos.z - 1, m3MkSlot[i]);
				}
				if (m3MkDied[i] >= 0 && ot == m3MkDied[i] + 1 && MarksAt33(i) == 1) m3MkAtDeath++;
			}
			else
			{
				want = m3MkDied[i] >= 0 && ot >= m3MkDied[i];
				if (m3MkDied[i] >= 2 && (ot == m3MkDied[i] - 2 || ot == m3MkDied[i] + 2))
				{
					bool found;
					bool dying = PuppetDying33(i, found);
					m3MkRec++;
					if (found && dying == (ot > m3MkDied[i])) m3MkRecOk++;
					else Console.Printf("AJARTEST info marks: post %d's puppet at %d of go 3 (death %d): found %d, dying %d", i, ot, m3MkDied[i], found, dying);
				}
			}
			int got = MarksAt33(i);
			m3MkLook[tgo - 1]++;
			if (got != (want ? 1 : 0))
			{
				m3MkBad[tgo - 1]++;
				if (m3MkSaid++ < 12) Console.Printf("AJARTEST info marks wrong: post %d (%d) in go %d at %d: wanted %d, there %d", i, posts[i].args[1], tgo, ot, want, got);
			}
		}
	}

	void MarkReport33(string when)
	{
		int s, t, e, w, l;
		[s, t, e, w, l] = MarkCounts33();
		string died = "";
		for (int i = 0; i < m3MkDied.Size(); i++) if (postBursts[i]) died = died .. String.Format(" %d:%d", posts[i].args[1], m3MkDied[i]);
		Console.Printf("AJARTEST info marks %s (go %d, ot %d): seen %d scorches, %d soots, %d burns down an edge, %d floodlights fallen, %d whole; tics looked at by go %d, %d, %d, wrong %d, %d, %d; deaths in go 2 (kind:tic)%s",
			when, tgo, ot, s, t, e, w, l, m3MkLook[0], m3MkLook[1], m3MkLook[2], m3MkBad[0], m3MkBad[1], m3MkBad[2], died);
	}

	// no mark anywhere, every floodlight standing whole and lit
	bool MarksNone33()
	{
		int s, t, e, w, l;
		[s, t, e, w, l] = MarkCounts33();
		for (int i = 0; i < posts.Size(); i++) if (postBursts[i] && MarksAt33(i) != 0) return false;
		return Burst33() == M33_BURST && !s && !t && !e && !w && l == M33_BURST;
	}

	// every bursting post's marks there, no floodlight standing
	bool MarksAll33()
	{
		int s, t, e, w, l;
		[s, t, e, w, l] = MarkCounts33();
		for (int i = 0; i < posts.Size(); i++) if (postBursts[i] && MarksAt33(i) != 1) return false;
		return Burst33() == M33_BURST && s == M33_BURST && t == M33_SOOTS && e == 0 && w == M33_BURST && !l;
	}

	// the tics of go 2 at which the test saw each bursting post's monster dead are the engine's (third.zs's postDied)
	bool MarkTicsAsEngine33()
	{
		for (int i = 0; i < posts.Size(); i++)
			if (postBursts[i] && (i >= m3MkDied.Size() || m3MkDied[i] < 0 || m3MkDied[i] != postDied[i])) return false;
		return true;
	}

	// the first and the last death of a bursting post in go 2
	void MarkSpan33()
	{
		m3MkFirst = 1000000; m3MkLast = -1;
		for (int i = 0; i < m3MkDied.Size(); i++)
			if (postBursts[i] && m3MkDied[i] >= 0) { m3MkFirst = min(m3MkFirst, m3MkDied[i]); m3MkLast = max(m3MkLast, m3MkDied[i]); }
	}

	// go 1, the start: a body at every post that leaves one, and at each that bursts its marks
	void MarksGoOne33()
	{
		int s, t, e, w, l;
		[s, t, e, w, l] = MarkCounts33();
		int bad = 0;
		for (int i = 0; i < posts.Size(); i++) if (postBursts[i] && MarksAt33(i) != 1) bad++;
		Console.Printf("AJARTEST info marks: %d posts of %d burst (%d scorches, %d soots, %d burns down an edge, %d floodlights); scorch radii%s; soots%s",
			Burst33(), posts.Size(), s, soots.Size(), drips.Size(), lamps.Size(), ScorchRadii33(), Soots33());
		MarkReport33("at the start");
		Check("marksAtTheStart", Burst33() == M33_BURST && !bad && s == M33_BURST && soots.Size() == M33_SOOTS && t == M33_SOOTS && drips.Size() == 0 && e == 0 && lamps.Size() == M33_BURST && w == M33_BURST && !l
			&& MarksOnlyAtBursting33()
			&& ScorchesOnTheirFloors33());
	}

	// each soot: its post's kind, where it stands (x, its foot's z)
	string Soots33()
	{
		string r = "";
		for (int k = 0; k < soots.Size(); k++) if (soots[k]) r = r .. String.Format(" %d:%d,%d", posts[sootPost[k]].args[1], soots[k].pos.x, soots[k].pos.z);
		return r;
	}

	string ScorchRadii33()
	{
		string r = "";
		for (int i = 0; i < postScorch.Size(); i++) if (postScorch[i]) r = r .. String.Format(" %d:%d", posts[i].args[1], int(postScorch[i].scale.x * SCORCH_PX + .5));
		return r;
	}

	// each scorch: three times its monster's radius across or less, and the floor all at its height out to 8 past it
	bool ScorchesOnTheirFloors33()
	{
		for (int i = 0; i < postScorch.Size(); i++)
		{
			let s = postScorch[i];
			if (!s) continue;
			double r = s.scale.x * SCORCH_PX, fz = s.pos.z - 1;
			class<Actor> cls = AjarHandler.AmbushClass(posts[i].args[1]);
			if (r > 1.5 * GetDefaultByType(cls).radius + .01 || r < GetDefaultByType(cls).radius) return false;
			for (int a = 0; a < 360; a += 5)
				for (double d = 0; d <= r + SCORCH_EDGE; d += 8)
				{
					Vector2 q = s.pos.xy + (cos(a), sin(a)) * min(d, r + SCORCH_EDGE);
					if (level.PointInSector(q).floorplane.ZAtPoint(q) != fz) return false;
				}
		}
		return true;
	}

	// go 1 on the gantry: what of each bursting post's marks is in sight
	void MarksSeen33(PlayerPawn mo)
	{
		while (m3MkSeenS.Size() < posts.Size()) { m3MkSeenS.Push(false); m3MkSeenU.Push(false); }
		while (m3MkSeenT.Size() < soots.Size()) m3MkSeenT.Push(false);
		while (m3MkSeenE.Size() < drips.Size()) m3MkSeenE.Push(false);
		while (m3MkSeenL.Size() < lamps.Size()) m3MkSeenL.Push(false);
		for (int i = 0; i < posts.Size(); i++) if (postBursts[i] && postScorch[i] && mo.CheckSight(postScorch[i], SF_IGNOREVISIBILITY)) m3MkSeenS[i] = true;
		// (the upright ones: the soot, the burn, the toppled floodlight)
		for (int k = 0; k < soots.Size(); k++) if (soots[k] && mo.CheckSight(soots[k], SF_IGNOREVISIBILITY)) { m3MkSeenT[k] = true; m3MkSeenU[sootPost[k]] = true; }
		for (int k = 0; k < drips.Size(); k++) if (drips[k] && mo.CheckSight(drips[k], SF_IGNOREVISIBILITY)) { m3MkSeenE[k] = true; m3MkSeenU[dripPost[k]] = true; }
		for (int k = 0; k < lamps.Size(); k++)
			if (lamps[k] && lampPost[k] >= 0 && lamps[k].wrecked && mo.CheckSight(lamps[k], SF_IGNOREVISIBILITY)) { m3MkSeenL[k] = true; m3MkSeenU[lampPost[k]] = true; }
	}

	// a view of the marks (mode 7; held as View33's), `z` over the floor there
	void ViewW33(PlayerPawn mo, string what, double x, double y, double ang, double pitch = 0, double z = 0)
	{
		if (!m3Wrecks) return;
		ViewAt33(mo, what, x, y, ang, pitch);
		m3VZ += z;
		HoldView33(mo);
	}

	// mode 7, go 2 in R's fight: once an arachnotron's post is dead, two views (one a tic, each held); true while one
	// is being set
	bool WreckViews33(PlayerPawn mo)
	{
		if (!m3Wrecks || m3Hold > 0) return false;
		int ara = -1;
		for (int i = 0; i < posts.Size(); i++)
		{
			if (!postBursts[i] || m3MkDied.Size() <= i || m3MkDied[i] < 0 || ot < m3MkDied[i] + 30) continue;
			if (posts[i].args[1] == 68 && ara < 0) ara = i;
		}
		if (ara < 0) return false;
		Vector2 a = posts[ara].pos.xy;
		if (Once33(25)) { ViewW33(mo, String.Format("an arachnotron dead in its condenser pit (go 2), from 200 off (a camera 64 over the floor): the scorch, the wreck (post at %d,%d)", a.x, a.y), a.x + (a.x < 6048 ? 141 : -141), a.y - 141, a.x < 6048 ? 135 : 45, 30, 64); return true; }
		if (Once33(28)) { ViewW33(mo, "R from across the hall (go 2, the fight on): from the floor at its east end", 6960, 2820, 180, 2); return true; }
		return false;
	}

	// --- mode 2: go 2 too slow ------------------------------------------------------------
	void Map33Paradox(PlayerPawn mo, int t)
	{
		if (thirdLoads)
		{
			// loaded: the save of go 2's start (made before the paradox, so m3Pdx is 0 in it)
			if (m3Pdx >= 0)
			{
				m3Pdx = -1;
				Check("loadedGoTwoStart", tgo == 2 && ot < 5 && !paradox && mo.health > 0 && takes.Size() == 2 && takes[0].x.Size() > alarmAt
					&& PostsLiving() == posts.Size() && Open3(M33_GSHUT) && !Bodies33() && gwCame < 0 && !gwMon.Size());
				Check("noMarksAfterLoad", MarksNone33());
				m3Mark = ot;
			}
			if (ot == m3Mark + 30)
			{
				Check("loadedPlays", Selves3() == 1 && SelfAsRecord(0) && HallPuppets(HallIx(1)) > 0 && HallThings(HallIx(1), true) == 0);
				MarkReport33("after the load");
				Check("marksAsTheBodies", !m3MkBad[0] && !m3MkBad[1] && m3MkLook[0] > 0 && m3MkLook[1] > 0 && MarksNone33());
			}
			return;
		}
		if (paradox)
		{
			if (!m3Pdx)
			{
				m3Pdx = t;
				Console.Printf("AJARTEST info paradox at t %d, ot %d: %s", t, ot, paradoxWhy);
				Check("tooLateParadox", tgo == 2 && paradoxCopy == 0 && mo.health <= 0 && paradoxWhy.IndexOf("never opened") >= 0 && ot == heldLast + 2
					&& ot > watchTic[0] + 35 && wonTic[HallIx(3)] < 0 && PostsLiving() > 0);
			}
			if (t == m3Pdx + 200) Check("theDarkAfter", ParadoxDark());
			// (USE: smoke_MAP33_2.cfg presses it, +use)
			return;
		}
		m3Quick = true;
		NewGo33(mo);
		LockChecks33();
		if (tgo == 1) { Checks33One(mo); Go33One(mo); }
		else if (tgo == 2)
		{
			// (the first self comes onto the gantry over R not won: no paradox any more, the second wave comes)
			if (watchTic[0] >= 0 && ot == watchTic[0] + 35) Check("noGantryParadox", !paradox && gwCame == watchTic[0] && gwMon.Size() == seconds.Size() && wonTic[HallIx(3)] < 0);
			Go33Two(mo, true);
		}
	}

	// --- mode 6: the gantry's time lock as the map has it ----------------------------------------
	bool m3GateSet, m3Wound, m3WoundByScript, m3OntoGantry, m3SelfGantry, m3GateDone;
	int m3Parked, m3OpensSaid, m3WaySeen6, m3WayBad6, m3Sample, m3SampleAt, m3WayBad2;
	string m3PrevSaid;
	static const int M33_SAMPLES[] = { 3000, 6000, 9000, 12000, 14000, 14600, 14690 };

	AjarThirdWind Wind33()
	{
		let it = ThinkerIterator.Create("AjarThirdWind");
		AjarThirdWind q;
		while (q = AjarThirdWind(it.Next())) if (q.args[0] == 1) return q;
		return null;
	}

	void Map33Gate(PlayerPawn mo, int t)
	{
		if (m3GateDone) { mo.vel = (0, 0, 0); return; }     // (the test is over: go 2 stays in box 2 until the cfg quits)
		if (paradox)
		{
			if (!m3Pdx) { m3Pdx = t; Check("noParadox", false); Console.Printf("AJARTEST info paradox at go %d ot %d: %s", tgo, ot, paradoxWhy); }
			return;
		}
		m3Quick = true;
		if (tgo == 2 && m3Go == 1)
		{
			Console.Printf("AJARTEST info go 1: \"opens at\" said %d times; way 1 shut while waiting for its time: %d tics looked at, %d bad", m3OpensSaid, m3WaySeen6, m3WayBad6);
			Check("gantryOpensAtSaidOnce", m3OpensSaid == 1 && m3WaySeen6 > 1000 && !m3WayBad6);
		}
		NewGo33(mo);
		if (tgo == 1)
		{
			LockChecks33();
			Yard33Checks(mo);
			Checks33One(mo);
			Gate33One(mo);
			Go33One(mo);
		}
		else if (tgo == 2) Gate33Two(mo);
	}

	// Go 1, every tic: the timetable's line, way 1 shut until 7:00, the lines said, the plate's refusal and its wind.
	void Gate33One(PlayerPawn mo)
	{
		int o = ot;
		AjarShutter way = FindShutter(M33_WAY1);
		let wp = Wind33();
		let tt = AjarThirdTake(takes[0]);
		if (o == 2)
		{
			Console.Printf("AJARTEST info go 1: way 1's time %d, the line \"%s\"; the plate at (%d,%d) args %d", WayTime(1), CommonWayLine(), wp ? wp.pos.x : 0, wp ? wp.pos.y : 0, wp ? wp.args[0] : -1);
			Check("gantryGateAtStart", WayTime(1) == M33_GATE_T && CommonWayLine() == "the gantry opens 7:00" && way && way.IsShut() && !way.keyed
				&& wp && wp.InStateSequence(wp.CurState, wp.FindState("Shutter")));
		}
		if (SaidY() != m3PrevSaid)
		{
			m3PrevSaid = SaidY();
			if (m3PrevSaid.IndexOf("Your way on from the yard opens at") >= 0) { m3OpensSaid++; Console.Printf("AJARTEST info said at %d: %s", o, m3PrevSaid); }
		}
		if (o > 2 && o < M33_GATE_T)
		{
			m3WaySeen6++;
			if (cmOpen[1] >= 0 || way.keyed || !way.IsShut() || CommonWayLine() != "the gantry opens 7:00") m3WayBad6++;
		}
		if (cmCome[1] >= 0 && o == cmCome[1] + 5)
		{
			TestWind(mo, wp);
			Console.Printf("AJARTEST info go 1 at %d, group 1 alive, USE on the plate: %s", o, SaidY());
			Check("windRefusedWhileTheyLive", ot == o && !tt.paleFrom.Size() && SaidY().IndexOf("opens at 7:00, once nothing of them lives") >= 0);
		}
		if (cmDone[1] >= 0 && o == cmDone[1])
			Check("gantryShutAfterTheGroup", cmDone[1] < M33_GATE_T - 70 && cmOpen[1] < 0 && !way.keyed && way.IsShut()
				&& SaidY().IndexOf("opens at 7:00:\nthe plate on the wall winds the clock on") >= 0);
		if (tt.paleFrom.Size() && o == tt.paleTo[0] && !m3Wound)
		{
			m3Wound = true;
			int y = HallIx(1), b = HallIx(4);
			Console.Printf("AJARTEST info go 1 wound from %d to %d (by %s at t %d): %s; halls 1 and 4 recorded to %d, %d",
				tt.paleFrom[0], tt.paleTo[0], m3WoundByScript ? "the script" : "USE from the cfg", m3T, SaidY(), hTrack[y].first.Size(), hTrack[b].first.Size());
			Check("windByUse", !m3WoundByScript);
			Check("windInGoOne", o == M33_GATE_T - 70 && tt.paleFrom.Size() == 1 && tt.paleFrom[0] > cmDone[1] && tt.x.Size() == o + 1 && tt.Pale(o - 1) && !tt.Pale(o)
				&& SaidY().IndexOf("The clock goes on to 6:58: two seconds before\nyour way on from the yard opens.") >= 0 && way.IsShut() && cmOpen[1] < 0
				&& hTrack[y].first.Size() == o + 1 && hTrack[b].first.Size() == o + 1);
		}
		if (o == M33_GATE_T)
			Check("gantryOpensAtSeven", cmOpen[1] == M33_GATE_T && way.keyed == HELD_OPEN && CommonWayLine() == ""
				&& SaidY().IndexOf("It is 7:00: your way on from the yard is open.") >= 0);
		if (!m3OntoGantry && SecTagged(mo.pos.xy, M33_GANTRY_TAG))
		{
			m3OntoGantry = true;
			Console.Printf("AJARTEST info go 1 onto the gantry at %d", o);
			Check("goOneOntoTheGantryAtSeven", o >= M33_GATE_T && Open3(M33_WAY1));
		}
	}

	// Go 1 (Go33One's step 9): before the wind plate, facing it; USE comes from the cfg at t M33_USE_T (else the
	// script's, and windByUse fails). True once way 1 is open.
	bool Gate33Wait(PlayerPawn mo)
	{
		Vector2 at = (4996, 3208);
		StayAt(mo, at);
		if ((mo.pos.xy - at).Length() > 2) return false;
		mo.angle = 0;
		mo.pitch = 0;
		if (!m3Parked) { m3Parked = m3T; Console.Printf("AJARTEST info go 1 before the wind plate from t %d (ot %d)", m3T, ot); }
		if (!m3Wound && !m3WoundByScript && m3T >= M33_USE_T + 70)
		{
			m3WoundByScript = true;
			TestWind(mo, Wind33());
		}
		return cmOpen[1] >= 0 && Open3(M33_WAY1);
	}

	// Go 2: in box 2; R won by script, the clock wound on in steps; way 1 as in go 1, the first self onto the gantry after 7:00.
	void Gate33Two(PlayerPawn mo)
	{
		int o = ot;
		int r = HallIx(3);
		AjarShutter way = FindShutter(M33_WAY1);
		let tt = AjarThirdTake(takes[0]);
		AjarLastSelf g = null;
		if (ghosts.Size()) g = AjarLastSelf(ghosts[0]);
		mo.vel = (0, 0, 0);
		if (m3GateDone) return;
		if (o == 1)
		{
			Console.Printf("AJARTEST info go 2: way 1 opened at %d in go 1, group 1 dead at %d; the first self pale %d to %d, onto the gantry at %d, in the yard %d to %d",
				cmOpen[1], cmDone[1], tt.paleFrom.Size() ? tt.paleFrom[0] : -1, tt.paleTo.Size() ? tt.paleTo[0] : -1, watchTic.Size() ? watchTic[0] : -1, cmCome[1], cmLeave[1]);
			Check("goTwoKnowsTheGate", cmOpen[1] == M33_GATE_T && tt.paleFrom.Size() == 1 && tt.paleTo[0] == M33_GATE_T - 70 && watchTic.Size() == 1
				&& watchTic[0] >= M33_GATE_T && way.IsShut() && !way.keyed && CommonWayLine() == "");
			// R is won at once (as THIRD MODE=8), so that the first self may cross the gantry
			for (int i = 0; i < postIs.Size(); i++) if (postIs[i] && postIs[i].health > 0) postIs[i].DamageMobj(mo, mo, 10000, 'None');
		}
		if (o > 1 && o < 100 && o % 5 == 0)
		{
			// (and what R's pain elementals threw, wherever it flew: HallLives follows it)
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && HallAt(a.pos.xy) == r) a.DamageMobj(mo, mo, 10000, 'None');
			for (int i = 0; i < hallOwn.Size(); i++) if (hallOwn[i] && hallOwnOf[i] == r && hallOwn[i].health > 0) hallOwn[i].DamageMobj(mo, mo, 10000, 'None');
		}
		if (o == 100) Check("rWonByScript", wonTic[r] >= 0 && wonTic[r] < 100 && gwCame < 0 && Open3(M33_STEEL) && Shut3(M33_STORE));
		if (o > 2 && o < M33_GATE_T && (way.keyed || !way.IsShut())) m3WayBad2++;
		// the samples: wound to each, looked at the tic after
		if (o >= 100 && m3Sample < M33_SAMPLES.Size() && (!m3SampleAt || o == m3SampleAt + 10))
		{
			TestWind(mo, null, M33_SAMPLES[m3Sample]);
			m3SampleAt = -1;
			return;
		}
		if (m3SampleAt < 0)
		{
			int want = M33_SAMPLES[m3Sample];
			bool pale = PaleAt(tt, o);
			Console.Printf("AJARTEST info go 2 wound to %d: way 1 shut %d keyed %d; the first self at (%d,%d) pale %d, in the yard's fight %d, shootable %d",
				o, way.IsShut(), way.keyed, g ? g.pos.x : 0, g ? g.pos.y : 0, pale, CommonThere(0), g && g.bShootable);
			bool self = pale ? g && !CommonThere(0) && !g.bShootable && g.alpha < 1 : g && CommonThere(0) && g.bShootable && g.alpha == 1;
			Check(String.Format("gantryShutAt%d", want), o == want && way.IsShut() && !way.keyed && SelfAsRecord(0) && self
				&& pale == (want < M33_GATE_T - 70));
			m3Sample++;
			m3SampleAt = o;
		}
		if (o == M33_GATE_T - 1) Check("gantryShutBeforeSeven", way.IsShut() && !way.keyed && !m3WayBad2);
		if (o == M33_GATE_T) Check("gantryOpensAtSevenAsInGoOne", way.keyed == HELD_OPEN);
		if (g && !m3SelfGantry && SecTagged(g.pos.xy, M33_GANTRY_TAG))
		{
			m3SelfGantry = true;
			m3Mark = o;
			Console.Printf("AJARTEST info go 2: the first self onto the gantry at %d (R won at %d)", o, wonTic[r]);
			Check("selfOntoTheGantryAfterSeven", o >= M33_GATE_T && o == watchTic[0] && wonTic[r] >= 0 && gwCame == o && gwMon.Size() == seconds.Size() && way.keyed == HELD_OPEN);
		}
		if (m3SelfGantry && o == m3Mark + 35)
		{
			Check("noGantryParadox", !paradox && g && SecTagged(g.pos.xy, M33_GANTRY_TAG));
			Console.Printf("AJARTEST info mode 6 done at t %d (go 2, ot %d)", m3T, o);
			MarkReport33("mode 6, wound on");
			Check("marksAsTheBodies", !m3MkBad[0] && !m3MkBad[1] && m3MkLook[1] > 0 && m3MkDeaths == Burst33() && MarksAll33() && MarkTicsAsEngine33());
			m3GateDone = true;
		}
	}

	// --- mode 4: the stand's save -------------------------------------------------------------
	void Map33StandSave(PlayerPawn mo, int t)
	{
		if (paradox) { if (!m3Pdx) { m3Pdx = t; Check("noParadox", false); Console.Printf("AJARTEST info paradox: %s", paradoxWhy); } return; }
		m3Quick = true;
		if (thirdLoads)
		{
			// loaded: the save made at stand 2 (the alarm not yet rung in it; m3Died is 0 in it)
			if (m3Died >= 0)
			{
				m3Died = -1;
				Console.Printf("AJARTEST info loaded: go=%d ot=%d alarm=%d (rings at %d) len1=%d", tgo, ot, alarmTic, alarmAt, takes[0].x.Size());
				Check("loadedStandSave", tgo == 2 && alarmTic < 0 && ot < alarmAt && SecTagged(mo.pos.xy, StandTag(2)) && mo.health > 0
					&& LastLiving() == 0 && LastLoose() == 0 && standSaved && takes.Size() == 2);
				Check("marksAtTheStandSave", MarksAll33());          // (R was won before stand 2)
			}
			if (tgo == 2)
			{
				AlarmChecks(mo);
				Extras33(mo);
				if (Hold33(mo)) return;
				Go33Two(mo, false);
			}
			if (tgo == 3 && m3Go != 3)
			{
				m3Go = 3;
				Check("goThreeAfterLoad", !tdOpen && takes.Size() == 3 && takes[1].x.Size() > alarmAt && HallShots(1) > 0);
			}
			if (tgo == 3 && ot == 100)
			{
				MarkReport33("after the stand's save");
				Check("marksAfterTheStandSave", !m3MkBad[0] && !m3MkBad[1] && !m3MkBad[2] && m3MkLook[2] > 0 && MarkTicsAsEngine33() && MarksNone33());
			}
			return;
		}
		NewGo33(mo);
		LockChecks33();
		AlarmChecks(mo);
		Extras33(mo);
		Yard33Checks(mo);
		if (tgo == 1) { Checks33One(mo); Go33One(mo); }
		else if (tgo == 2)
		{
			if (m3Step == 10) { Last33Two(mo, true); return; }
			Go33Two(mo, false);
		}
		// (USE: smoke_MAP33_4.cfg presses it, +use)
	}

	// --- the tour (MODE=5) -----------------------------------------------------------------
	AjarTourCam33 tourCam;

	void Tour33(PlayerPawn mo, int t)
	{
		if (t < 163) return;       // (after the level's first words are gone)
		int i = (t - 163) / 80, st = (t - 163) % 80;
		if (st != 0) return;
		double x, y, z, ang, pitch;
		String name;
		[x, y, z, ang, pitch, name] = TourView33(i);
		if (name == "")
		{
			if (i == TOUR33_N) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST tour over: %d views", i);
			return;
		}
		if (!tourCam)
		{
			tourCam = AjarTourCam33(Actor.Spawn("AjarTourCam33", (x, y, 0)));
			mo.A_SetRenderStyle(1.0, STYLE_None);
		}
		Sector sec = level.PointInSector((x, y));
		if (z <= -1e8) z = sec.floorplane.ZatPoint((x, y)) + 41;
		tourCam.SetOrigin((x, y, z), false);
		tourCam.angle = ang;
		tourCam.pitch = pitch;
		mo.player.camera = tourCam;
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST view=%d t=%d %s (%d,%d,%d) %d", i, t, name, x, y, z, ang);
	}

	const TOUR33_N = 55;
	double, double, double, double, double, String TourView33(int i)
	{
		double F = -1e9;            // (the floor under the view, + 41)
		switch (i)
		{
		case 0: return 120, 2620, F, 45, 0, "S: the gatehouse towards its pictures";
		case 1: return 640, 3120, F, 225, 5, "S: the counter and the boxes' glass";
		case 2: return 512, 3770, F, 60, 0, "the coal yard from its mouth";
		case 3: return 760, 4300, F, 0, 0, "the coal yard to the gate and the bunker";
		case 4: return 2300, 3880, F, 80, -5, "the boiler house floor to a boiler's front";
		case 5: return 3400, 4900, F, 200, 15, "the boiler house from the catwalk";
		case 6: return 3640, 3904, F, 0, 0, "the ash tunnel";
		case 7: return 3700, 4450, F, 30, 5, "the pump room";
		case 8: return 4950, 4650, F, 322, -8, "the stack court and the chimney";
		case 9: return 4980, 3350, F, 180, 15, "the terrace over the middle yard";
		case 10: return 5100, 3330, F, 340, 18, "the gantry down into R";
		case 11: return 950, 3608, F, 0, 0, "the gallery along its windows";
		case 12: return 2750, 3000, F, 315, 5, "the workshop";
		case 13: return 2800, 2368, F, 180, 0, "the armoury through its bars";
		case 14: return 4350, 2800, F, 90, -18, "the middle yard's floor up at the ledges";
		case 15: return 4900, 2720, F, 0, 10, "the mezzanine into R";
		case 16: return 5150, 2200, F, 20, -5, "R's floor to a casing and the bays";
		case 17: return 6050, 3200, F, 270, 9, "R to the pits";
		case 18: return 300, 2048, F, 0, 0, "the cable tunnel";
		case 19: return 1700, 1300, F, 30, 0, "the switchyard among the transformers";
		case 20: return 2600, 1950, F, 220, -5, "the switchyard's walls and gantry";
		case 21: return 3000, 2100, F, 330, 5, "the relay room";
		case 22: return 3100, 1650, F, 315, 5, "the pond";
		case 23: return 4600, 1024, F, 0, -18, "the tower from its floor";
		case 24: return 5184, 1624, F, 270, 18, "the tower from its ledge";
		case 25: return 5100, 1944, F, 0, 0, "the duct along its windows";
		case 26: return 8384, 3500, F, 270, 20, "stand 1 over L";
		case 27: return 7900, 2880, F, 0, -5, "L's floor to the cabinets, a pedestal, the bays";
		case 28: return 7700, 2880, F, 0, 15, "stand 2 over L";
		case 29: return 8990, 2880, F, 0, -8, "the exit door's lobby: the stair up to the control room";
		case 30: return 288, 3060, 110, 90, 0, "picture 1, the station plan";
		case 31: return 620, 2976, 106, 0, 0, "picture 2, the safety rules";
		case 32: return 3690, 2560, 110, 0, 0, "picture 3, the shadow board";
		case 33: return 3420, 1984, 108, 0, 0, "picture 4, the single-line diagram";
		case 34: return 8000, 3230, 138, 90, 0, "picture 5, the synchroscope";
		// the detail's (tools/detail33.py)
		case 35: return 1100, 4610, F, 90, -26, "the coal yard: the conveyor gallery from the bunker's wall";
		case 36: return 1000, 3780, F, 90, -10, "the coal yard: its skyline from the south";
		case 37: return 520, 3360, F, 146, -4, "a corridor's lamp niche close up";
		case 38: return 5000, 3700, F, 46, -22, "the stack court: the chimney on its plinth";
		case 39: return 2300, 3800, F, 60, -22, "the boiler house: the trusses and the high windows";
		case 40: return 384, 2700, F, 90, -24, "S: the coffered ceiling";
		// part 2's detail (tools/detail33_p2.py)
		case 41: return 2760, 2240, F, 40, -22, "the workshop: the north-light roof, the lineshaft, its belts";
		case 42: return 4100, 2300, F, 45, -14, "the middle yard: the pipe bridge, the walls drawn up";
		case 43: return 6300, 2250, F, 40, -24, "R: the crane, its rails, the roof trusses";
		case 44: return 3600, 3620, F, 185, 4, "the gallery: lockers, radiators, beams, coffers";
		case 45: return 4000, 3510, F, 300, 2, "the middle yard from the north ledge: the turbine hall's side";
		// part 3's detail (tools/detail33_p3.py)
		case 46: return 2176, 1010, F, 90, -20, "the switchyard: the catenary, the portals";
		case 47: return 2140, 1700, F, 270, -12, "the switchyard to the south: the pylons beyond its wall";
		case 48: return 3500, 1300, F, 0, -16, "the pond: the tower's shell over its east wall";
		case 49: return 5000, 900, F, 10, -30, "the tower: the shell to its rim, the ladder, the ring beam, the spray main";
		case 50: return 8600, 2900, F, 160, -20, "L: the trusses, the busbars, the high windows";
		// the control room behind the exit door (PLAN.md, "MAP33: the control room, the level's end")
		case 51: return 9344, 2880, F, 100, 0, "the control room from the landing: the mimic board, the racks";
		case 52: return 9200, 3184, F, 180, 6, "the control room: the console and the master switch, a pane at each hand";
		case 53: return 9056, 3072, F, 168, 0, "the control room: the hall through the south pane, to stands 1 and 2";
		case 54: return 8400, 3060, F, 10, -6, "L from its floor: the control room's panes behind the two northern bays";
		}
		return 0, 0, 0, 0, 0, "";
	}

	// --- the second wave (gantry.zs) -------------------------------------------------------------------
	int m3GHits, m3GDealt;
	int m3GFired;               // what the first self fired from the gantry in go 2 (Yard33Checks)
	int m3GFrom, m3GTo;
	const M33_GFIGHT = 140;     // go 1 stays and fires so many tics in modes 1, 3, 4 and 7
	const M33_GHP = 10000;

	// The health what stands on the gantry loses, measured: no god mode, much health.
	void Naked33(PlayerPawn mo, bool on)
	{
		if (on) { mo.player.cheats &= ~CF_GODMODE; mo.player.health = mo.health = M33_GHP; mo.TakeInventory("BasicArmor", 1000); }
		else mo.player.health = mo.health = 100;
	}

	// The nearest of the wave faced, a bullet each 4 tics and a rocket each 24, as a player's keys could (nothing killed
	// by script), the ammunition spent, so that the record sees it.
	void GantryFire33(PlayerPawn mo)
	{
		Actor best = null;
		double bd = 1e12;
		for (int i = 0; i < gwMon.Size(); i++)
		{
			Actor a = gwMon[i];
			if (!a || a.health <= 0 || !mo.CheckSight(a)) continue;
			double d = a.Distance3D(mo);
			if (d < bd) { bd = d; best = a; }
		}
		if (!best) return;
		Face(mo, best);
		if (mo.CountInv("Clip") < 20 || mo.CountInv("RocketAmmo") < 3) { mo.GiveInventory("Clip", 60); mo.GiveInventory("RocketAmmo", 5); return; }
		if (ot % 4 == 1)
		{
			mo.TakeInventory("Clip", 1);
			mo.LineAttack(mo.angle, 8192, mo.pitch, 5 * random(1, 3), 'Hitscan', "BulletPuff");
			mo.A_StartSound("weapons/chngun", CHAN_WEAPON);
		}
		if (ot % 24 == 2) { mo.TakeInventory("RocketAmmo", 1); mo.SpawnPlayerMissile("Rocket"); }
	}

	// Modes 1, 3, 4, 7: go 1 stands in the gantry's middle and fires for M33_GFIGHT tics. True while it does.
	bool GantryFight33(PlayerPawn mo)
	{
		if (m3Mode == 2 || m3Mode == 6 || m3GTo) return false;
		if (!m3GFrom) { m3GFrom = ot; Naked33(mo, true); }
		mo.player.cheats &= ~CF_GODMODE;
		mo.vel.xy = (0, 0);
		if (ot < m3GFrom + M33_GFIGHT) { GantryFire33(mo); return true; }
		m3GTo = ot;
		Console.Printf("AJARTEST info go 1 on the gantry, standing and firing for %d tics: %d health lost, %d of the wave's %d left; %d shots written from there",
			ot - m3GFrom, M33_GHP - mo.health, GantryLiving33(), gwMon.Size(), GantryShots33());
		Naked33(mo, false);
		mo.player.cheats |= CF_GODMODE;
		mo.pitch = 0;
		return false;
	}

	// The shots of the first take fired from the gantry.
	int GantryShots33()
	{
		AjarTake t = takes[0];
		int n = 0;
		for (int e = 0; e < t.evTic.Size(); e++)
		{
			int j = t.evTic[e];
			if (j < t.x.Size() && SecTagged((t.x[j], t.y[j]), M33_GANTRY_TAG)) n++;
		}
		return n;
	}

	// --- mode 8 ---------------------------------------------------------------------------------------
	int g8Lost, g8Left, g8Plate, g8Won, g8Shots, g8Go, g8Hp, g8Wave, g8Seen, g8MaxSelf, g8Real, g8Pup, g8Kills;
	int g8Total;
	bool g8Shut, g8Steel;
	Actor g8Baron, g8Caco;
	double g8Far;

	int Shed8(bool seen)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory v;
		Sector s = level.PointInSector((4050, 2505));
		while (v = Inventory(it.Next())) if (!v.owner && v.CurSector == s && v.bInvisible != seen) n++;
		return n;
	}

	void At8(PlayerPawn mo, double x, double y, double ang, double pitch = 0)
	{
		double z = level.PointInSector((x, y)).floorplane.ZAtPoint((x, y));
		if (mo.pos != (x, y, z)) mo.SetOrigin((x, y, z), false);
		mo.vel = (0, 0, 0);
		mo.angle = ang; mo.pitch = pitch;
	}

	// Part 3's fallen things: how many, with a body due, the bodies there, living monsters of them.
	int, int, int, int Fallen8()
	{
		int n, want, body, living;
		for (int i = 0; i < fallenAt.Size(); i++)
		{
			if (fallenAt[i].args[0] != 3) continue;
			n++;
			if (LeavesBody(AjarHandler.AmbushClass(fallenAt[i].args[1]))) want++;
			if (fallenIs[i] is "AjarFigure") body++;
			else if (fallenIs[i] && fallenIs[i].health > 0) living++;
		}
		return n, want, body, living;
	}

	int WaveHealth8()
	{
		int n = 0;
		for (int i = 0; i < gwMon.Size(); i++) if (gwMon[i] && gwMon[i].health > 0) n += gwMon[i].health;
		return n;
	}

	// The missiles in R and over it that earlier selves fired, really.
	int SelfMissiles8()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bMissile && a.target is "AjarGhost" && HallAt(a.pos.xy) == gwHi) n++;
		return n;
	}

	void Map33Second(PlayerPawn mo, int t)
	{
		if (paradox) { if (!m3Pdx) { m3Pdx = t + 1; Check("noParadox", false); Console.Printf("AJARTEST info paradox: %s", paradoxWhy); } return; }
		if (tgo > 1 && ot == 0) heldLast = 0x7FFFFFFF;     // (no self here ever held its plate: that end is not asked)
		if (tgo == 1) Second8One(mo);
		else if (tgo == 2) { if (m3Mode == 9) Second9Two(mo); else Second8Two(mo); }
		else Second8Three(mo);
	}

	const G8_ON = 700;          // go 1 steps onto the gantry

	void Second8One(PlayerPawn mo)
	{
		int o = ot, n, want, body, living;
		if (o == 2)
		{
			[n, want, body, living] = Fallen8();
			Console.Printf("AJARTEST info part 3's fallen things in go 1: %d, %d leave a body, %d bodies, %d living", n, want, body, living);
			Check("partThreeFallenInGoOne", n > 15 && body == want && !living);
			Check("shedEmptiedInGoOne", Shed8(false) == 3 && !Shed8(true));
			Check("noWaveAtTheStart", gwCame < 0 && !gwMon.Size() && !HallLives(gwHi) && Open3(M33_GSHUT));
			// the wave's cast by skill (map_station.py, SECOND): mancubi, barons, cacodemons
			int sk = clamp(G_SkillPropertyInt(SKILLP_ACSReturn), 0, 3), fat = 0, bar = 0, cac = 0;
			for (int i = 0; i < seconds.Size(); i++) { int k = seconds[i].args[0]; if (k == 67) fat++; else if (k == 3003) bar++; else if (k == 3005) cac++; }
			static const int FATS[] = { 2, 3, 4, 4 };
			static const int BARONS[] = { 2, 2, 3, 3 };
			static const int CACOS[] = { 1, 2, 3, 3 };
			Console.Printf("AJARTEST info skill %d: the wave is %d mancubi, %d barons, %d cacodemons; %d posts", sk + 1, fat, bar, cac, posts.Size());
			Check("theWavesCast", fat == FATS[sk] && bar == BARONS[sk] && cac == CACOS[sk] && fat + bar + cac == seconds.Size());
			g8Total = level.total_monsters; g8Kills = level.killed_monsters;
		}
		if (o < 5) return;
		if (o < G8_ON) At8(mo, 4960, 3230, 270);
		if (o == 20) Check("groupOneCame", cmCome[1] >= 0);
		if (o == G8_ON - 1) { Check("noWaveBeforeTheGantry", gwCame < 0 && !gwMon.Size()); g8Total = level.total_monsters; }
		if (o == G8_ON) { At8(mo, 5080, 3330, 0); Naked33(mo, true); }
		if (o == G8_ON + 1)
		{
			// (the script runs after the tic's own: so the step is seen the tic after)
			Check("waveComesInGoOne", gwCame == o && gwMon.Size() == seconds.Size() && GantryLiving33() == gwMon.Size() && level.total_monsters == g8Total + gwMon.Size());
			Check("bodiesUnderTheWave", Bodies33() == WantBodies33() && Open3(M33_GSHUT));
			int on = 0;
			for (int i = 0; i < gwMon.Size(); i++) if (gwMon[i].target == mo) on++;
			Check("waveTurnsOnThePlayer", on == gwMon.Size());
			Console.Printf("AJARTEST info said: %s", Doors().said);
		}
		if (o >= G8_ON && o < 2200) mo.player.cheats &= ~CF_GODMODE;
		// the crossing at a run, once from end to end
		if (o > G8_ON && !g8Left)
		{
			mo.angle = 0; mo.vel = (16, 0, 0);
			if (mo.pos.x >= 7000)
			{
				g8Left = o; g8Lost = M33_GHP - mo.health;
				Console.Printf("AJARTEST info go 1: over the gantry at a run in %d tics, %d health lost; %d of the wave alive", o - G8_ON, g8Lost, GantryLiving33());
				Check("theCrossingCanBeRun", o - G8_ON < 160);
			}
			return;
		}
		if (!g8Left) return;
		// then a fight from it: standing at the rail in two places
		if (o == g8Left + 1) { Naked33(mo, true); g8Hp = WaveHealth8(); }
		if (o > g8Left && o <= g8Left + 700)
		{
			double x = o < g8Left + 350 ? 5800 : 6300;
			if (mo.pos.x != x) At8(mo, x, 3296, 270);
			mo.vel = (0, 0, 0);
			GantryFire33(mo);
			if ((o - g8Left) % 70 == 0)
				Console.Printf("AJARTEST info go 1 at %d, standing at the rail and firing for %d tics: %d health lost; the wave %d health of %d, %d alive", o, o - g8Left,
					M33_GHP - mo.health, WaveHealth8(), g8Hp, GantryLiving33());
			if (o == g8Left + 700)
			{
				g8Shots = GantryShots33();
				Check("theWaveFires", mo.health < M33_GHP);
				Check("shotsFromTheGantryWritten", g8Shots > 50);
				Console.Printf("AJARTEST info go 1: %d shots written from the gantry", g8Shots);
			}
			return;
		}
		if (o == g8Left + 701) { Naked33(mo, false); Check("storesShutInGoOne", Shut3(M33_STORE)); }
		if (o < g8Left + 745) At8(mo, 6600, 3290, 339, 15);        // (a view: the steel door and the stores from the gantry)
		if (o >= g8Left + 745) mo.player.cheats |= CF_GODMODE;
		if (o == g8Left + 745) At8(mo, 7240, 3330, 0);
		// (cameras: what goes 1 and 2 see of the change, for the renderers; smoke_MAP33_8.cfg shoots at t + 20 of each)
		Cam8(mo, o - (g8Left + 750), 0);
		if (o == g8Left + 880) At8(mo, 640, 2360, 90);     // box 2: go 2
	}

	void Second8Two(PlayerPawn mo)
	{
		int o = ot, n, want, body, living, r = gwHi;
		if (o == 1)
		{
			[n, want, body, living] = Fallen8();
			Check("waveGoneAtGoTwosStart", gwCame < 0 && !gwMon.Size() && PostsLiving() == posts.Size() && Shut3(M33_STEEL) && Shut3(M33_STORE) && Open3(M33_GSHUT));
			Check("partThreeFallenInGoTwo", n > 15 && body == want && !living);
			Check("shedFullInGoTwo", Shed8(true) == 3 && !Shed8(false));
			for (int i = 0; i < tLine.Size(); i++) Console.Printf("AJARTEST info timetable: %s", tLine[i]);
			Check("timetableSaysTheWave", tLine.Size() && tLine[0].IndexOf("1 comes onto the gantry") == 0 && tLine[0].IndexOf("second wave") > 0);
			Console.Printf("AJARTEST info the first self onto the gantry at %d; monsters in the level %d, killed %d", watchTic[gwW], level.total_monsters, level.killed_monsters);
		}
		// the views of part 3 as left: the relay room through its glass, the tower's passage over the yard
		if (o >= 5 && o < 75) At8(mo, 3264, 2300, 270, 2);
		else if (o >= 75 && o < 145) At8(mo, 3420, 2230, 262, 2);
		else if (o >= 145 && o < 1e9 && o < 215) At8(mo, 5150, 2400, 63, 0);
		if (o == 215)
		{
			for (int i = 0; i < postIs.Size(); i++) if (postIs[i] && postIs[i].health > 0) postIs[i].DamageMobj(mo, mo, 10000, 'None');
		}
		if (o > 215 && o < 400 && o % 5 == 0) KillR8(mo);
		if (o >= 215 && gwCame < 0 && !g8Plate) At8(mo, 5190, 2656, 0, 0);
		if (o == 400)
		{
			Console.Printf("AJARTEST info said: %s", Doors().said);
			Check("steelOpenOnTheFirstWaveAlone", wonTic[r] >= 0 && gwCame < 0 && Open3(M33_STEEL) && Shut3(M33_STORE));
			// the plate on the casing
			AjarThirdWind wp = null;
			for (int i = 0; i < winds.Size(); i++) if (HallAt(winds[i].pos.xy) == r) wp = winds[i];
			Check("plateInSight", wp && mo.CheckSight(wp, SF_IGNOREVISIBILITY) && mo.Distance2D(wp) < 64);
			TestWind(mo, wp);
			g8Plate = o;
			return;
		}
		if (g8Plate && !g8Seen)
		{
			g8Seen = o;
			Console.Printf("AJARTEST info the plate on the casing at %d: the clock at %d; said: %s", g8Plate, o, Doors().said);
			Check("windsToTheWave", o == watchTic[gwW] - WIND_LEAD && gwCame < 0);
		}
		if (o <= 400) return;
		if (gwCame < 0) { At8(mo, 5150, 3150, 0); return; }
		if (o == gwCame)
		{
			Check("waveComesWithTheFirstSelf", o == watchTic[gwW] && gwMon.Size() == seconds.Size() && GantryLiving33() == gwMon.Size() && ghosts[0].bShootable);
			g8Hp = WaveHealth8(); g8Wave = o;
			Console.Printf("AJARTEST info said: %s", Doors().said);
		}
		bool there = GantryThere(0);
		if (there && ghosts[0].bShootable) g8MaxSelf++;
		if (GantryLiving33() && !Shut3(M33_STORE)) g8Shut = true;
		if (!Open3(M33_STEEL)) g8Steel = true;
		// the player stands in the hall's north-west corner and does nothing; two views
		if (there)
		{
			if (o < g8Wave + 350) At8(mo, 5150, 3150, 340, 0);
			else At8(mo, 5700, 2960, 50, -14);
			if ((o - g8Wave) % 70 == 0)
				Console.Printf("AJARTEST info go 2 at %d: the first self at (%d,%d): %d fired again from the gantry, %d hit, %d damage; the wave %d health of %d, %d alive",
					o, ghosts[0].pos.x, ghosts[0].pos.y, gwShots, gwHits, gwDealt, WaveHealth8(), g8Hp, GantryLiving33());
			return;
		}
		if (!g8Won)
		{
			g8Won = o;
			g8Shots = GantryShots33();      // (the last tic's shot was written the tic after go 1's count)
			Console.Printf("AJARTEST info go 2 at %d: the first self has left the gantry: %d of its %d shots fired again, %d hit, %d damage; the wave %d health of %d, %d alive",
				o, gwShots, g8Shots, gwHits, gwDealt, WaveHealth8(), g8Hp, GantryLiving33());
			Check("shotsFiredAgain", gwShots == g8Shots);
			Check("theyHurtTheWave", gwHits > 10 && gwDealt > 200);
			Check("theSelfCanBeShotThere", g8MaxSelf > 600);
			Check("someOfTheWaveLeft", GantryLiving33() > 0 && gwDone < 0);
		}
		// a baron and a cacodemon (not of the wave) driven at the open steel door, then the player the same way
		if (o == g8Won + 5)
		{
			g8Baron = Actor.Spawn("BaronOfHell", (6900, 2850, -128)); g8Caco = Actor.Spawn("Cacodemon", (6900, 2910, -100));
			g8Baron.ClearCounters(); g8Caco.ClearCounters();
			At8(mo, 6700, 3200, 300);
		}
		if (o > g8Won + 5 && o < g8Won + 70)
		{
			for (int k = 0; k < 2; k++)
			{
				Actor a = k ? g8Caco : g8Baron;
				if (!a) continue;
				a.vel = (12, 0, 0);
				g8Far = max(g8Far, a.pos.x + a.radius);
			}
		}
		if (o == g8Won + 70)
		{
			Console.Printf("AJARTEST info go 2: a baron and a cacodemon driven at the open steel door for 64 tics came to x %.1f (its line at 7040); the baron at (%d,%d), the cacodemon at (%d,%d)",
				g8Far, g8Baron.pos.x, g8Baron.pos.y, g8Caco.pos.x, g8Caco.pos.y);
			Check("noMonsterThroughTheSteelDoor", Open3(M33_STEEL) && g8Far > 7030 && g8Far <= 7041);
			g8Baron.Destroy(); g8Caco.Destroy();
			At8(mo, 6900, 2880, 0);
		}
		if (o > g8Won + 70 && o < g8Won + 110) { mo.angle = 0; mo.vel = (12, 0, 0); }
		if (o == g8Won + 110) Check("thePlayerThroughIt", mo.pos.x > 7100);
		// what is left of the wave dies: the stores
		if (o == g8Won + 115) { At8(mo, 6880, 3120, 0, 4); KillR8(mo); }
		if (gwDone >= 0 && o > gwDone && o < gwDone + 115) At8(mo, 6880, 3120, 0, 4);
		if (gwDone >= 0 && o == gwDone + 40)
		{
			Console.Printf("AJARTEST info said: %s", Doors().said);
			Check("storesShutWhileTheWaveLives", !g8Shut);
			Check("steelOpenAllTheTime", !g8Steel);
			Check("storesOpenOnceItIsDead", Open3(M33_STORE) && !GantryLiving33() && Stores8() == 3);
			Console.Printf("AJARTEST info R won at %d, the wave dead at %d; monsters in the level %d, killed %d", wonTic[r], gwDone, level.total_monsters, level.killed_monsters);
		}
		if (gwDone >= 0 && o == gwDone + 115) At8(mo, 5700, 1960, 60, 0);      // (out of the cameras' sight, and not where go 3 will stand)
		if (gwDone >= 0) Cam8(mo, o - (gwDone + 116), 3);
		if (gwDone >= 0 && o == gwDone + 330) At8(mo, 192, 2424, 90);      // box 3: go 3
	}

	// Views from cameras (the player stays where he is), 40 tics each, `at` tics after the first: 0 to 2 in go 1, 3 to
	// 7 in go 2 with the stores open.
	const G8_CAM = 40;
	static const double EYES8[] = {
		4230, 2512, -87, 180, 2,        // the pump shed's doorway from the yard's floor (go 1: emptied)
		6048, 3300, 41, 270, 8,         // R's south wall from the gantry's middle: the shut bay between two others
		6300, 3300, 41, 322, 8,         // the east wall from the gantry: the stores, the steel door, the shut bay
		6420, 2656, 9, 0, 4,            // the east wall from the second casing's top (go 2: the stores open)
		6300, 3300, 41, 322, 8,         // ... from the gantry
		7220, 2880, -60, 180, 0,        // R through the steel door, from the steps behind it
		7062, 2830, -87, 158, 0,        // ... from inside its frame, askew
		6880, 3120, -87, 0, 0 };        // the stores, straight on

	void Cam8(PlayerPawn mo, int at, int first)
	{
		int n = first ? 5 : 3;
		if (at < 0 || at > n * G8_CAM) return;
		if (at == n * G8_CAM) { mo.player.camera = mo; return; }
		if (at % G8_CAM) return;
		int k = first + at / G8_CAM, i = k * 5;
		if (!tourCam) tourCam = AjarTourCam33(Actor.Spawn("AjarTourCam33", (EYES8[i], EYES8[i + 1], 0)));
		tourCam.SetOrigin((EYES8[i], EYES8[i + 1], EYES8[i + 2]), false);
		tourCam.angle = EYES8[i + 3]; tourCam.pitch = EYES8[i + 4];
		mo.player.camera = tourCam;
		Console.Printf("AJARTEST info camera %d (go %d, ot %d, t %d)", k, tgo, ot, m3T);
	}

	// --- mode 9: the wave over a first fight not won -----------------------------------------------------
	int g9Won, g9Posts;
	double g9Far;               // how far east anything of the wave came with STEEL open
	Actor g9A, g9B;             // what of it is driven at STEEL

	const G9_WON = 450;         // the first fight is killed so long after the wave came
	const G9_BAIT = 300;        // ... then the player stands behind STEEL so long

	// what lives in R and is not of the wave
	void KillFirst9(PlayerPawn mo)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && HallAt(a.pos.xy) == gwHi && gwMon.Find(a) == gwMon.Size()) a.DamageMobj(mo, mo, 10000, 'None');
		for (int i = 0; i < hallOwn.Size(); i++) if (hallOwn[i] && hallOwnOf[i] == gwHi && hallOwn[i].health > 0) hallOwn[i].DamageMobj(mo, mo, 10000, 'None');
	}

	void Second9Two(PlayerPawn mo)
	{
		int o = ot, r = gwHi;
		if (o == 1)
		{
			Check("waveGoneAtGoTwosStart", gwCame < 0 && !gwMon.Size() && PostsLiving() == posts.Size() && Shut3(M33_STEEL) && Shut3(M33_STORE) && Open3(M33_GSHUT));
			return;
		}
		if (gwCame < 0)
		{
			// out of R's sight until two seconds before, then on its floor
			if (o >= watchTic[gwW] - 70) At8(mo, 5150, 3150, 340, 0);
			return;
		}
		if (o == gwCame)
		{
			int at = 0;
			for (int i = 0; i < gwMon.Size() && i < seconds.Size(); i++) if ((gwMon[i].pos.xy - seconds[i].pos.xy).Length() < 40) at++;      // (a step or two of its own by now; one that found its place taken stands 80 off)
			g9Posts = PostsLiving();
			g8Hp = WaveHealth8(); g8Wave = o;
			Console.Printf("AJARTEST info go 2: the wave comes at %d over %d of the first fight's %d; %d of its %d at their places; said: %s", o, g9Posts, posts.Size(), at, gwMon.Size(), Doors().said);
			Check("waveComesOverTheFirstFight", o == watchTic[gwW] && g9Posts > 0 && wonTic[r] < 0 && gwMon.Size() == seconds.Size() && GantryLiving33() == gwMon.Size() && ghosts[0].bShootable);
			Check("atItsPlaces", at == gwMon.Size());
			Check("bothShutThen", Shut3(M33_STEEL) && Shut3(M33_STORE));
		}
		bool there = GantryThere(0);
		if (GantryLiving33() && !Shut3(M33_STORE)) g8Shut = true;
		if (wonTic[r] < 0 && !Shut3(M33_STEEL)) g8Steel = true;
		if (there && (o - g8Wave) % 70 == 0)
			Console.Printf("AJARTEST info go 2 at %d: %d fired again from the gantry, %d hit, %d damage (%d of it the first fight's); the wave %d health of %d, %d alive; %d posts alive",
				o, gwShots, gwHits, gwDealt, gwDealt1, WaveHealth8(), g8Hp, GantryLiving33(), PostsLiving());
		// the player on R's floor, doing nothing, under both
		if (o < g8Wave + G9_WON) { At8(mo, 5150, 3150, 340, 0); return; }
		if (!g9Won)
		{
			if (o == g8Wave + G9_WON) Check("theFirstFightHeldTheDoor", wonTic[r] < 0 && PostsLiving() > 0 && !g8Steel && GantryLiving33() > 0);
			if ((o - g8Wave) % 5 == 0) KillFirst9(mo);
			if (wonTic[r] < 0) return;
			g9Won = o;
			Console.Printf("AJARTEST info go 2: the first fight won at %d with %d of the wave alive; said: %s", wonTic[r], GantryLiving33(), Doors().said);
		}
		if (o == g9Won + 20) Check("steelOpensOnTheFirstFightAlone", Open3(M33_STEEL) && Shut3(M33_STORE) && GantryLiving33() > 0 && gwDone < 0);
		if (o > g9Won + 20 && !Open3(M33_STEEL)) g8Steel = true;
		// behind the open door, seen through it
		if (o >= g9Won + 20 && !g8Won) for (int i = 0; i < gwMon.Size(); i++) if (gwMon[i] && gwMon[i].health > 0) g9Far = max(g9Far, gwMon[i].pos.x + gwMon[i].radius);
		int d = o - (g9Won + 20 + G9_BAIT);
		if (o >= g9Won + 20 && d < 80) At8(mo, 7200, 2880, 180, 0);
		if (d == 0)
		{
			// two of the wave (a flyer first, if one lives) before the door, then driven at it
			for (int i = gwMon.Size() - 1; i >= 0; i--)
			{
				Actor a = gwMon[i];
				if (!a || a.health <= 0) continue;
				if (!g9A) { g9A = a; a.SetOrigin((6900, 2850, a.bNoGravity ? -100 : -128), false); }
				else if (!g9B && !(a.bNoGravity && g9A.bNoGravity)) { g9B = a; a.SetOrigin((6780, 2890, a.bNoGravity ? -100 : -128), false); }
			}
		}
		if (d > 0 && d < 70)
		{
			if (g9A) g9A.vel = (12, 0, g9A.vel.z);
			if (g9B && d > 30) { if (g9A && d == 31) g9A.SetOrigin((6700, 3000, g9A.pos.z), false); g9B.vel = (12, 0, g9B.vel.z); }
		}
		if (d == 75)
		{
			Console.Printf("AJARTEST info go 2: the player %d tics behind the open steel door, a %s and a %s of the wave driven at it: the furthest east of the wave %.1f (its line at 7040); %d alive",
				G9_BAIT + 75, g9A ? String.Format("%s", g9A.GetClassName()) : "-", g9B ? String.Format("%s", g9B.GetClassName()) : "-", g9Far, GantryLiving33());
			Check("nothingOfTheWaveThroughIt", g9A && g9Far > 7030 && g9Far <= 7041);
		}
		if (d < 80) return;
		if (there) { At8(mo, 6880, 3000, 180, 0); return; }
		if (!g8Won)
		{
			g8Won = o;
			g8Shots = GantryShots33();
			Console.Printf("AJARTEST info go 2 at %d: the first self has left the gantry: %d of its %d shots fired again, %d hit, %d damage (%d of it the first fight's); the wave %d health of %d, %d alive",
				o, gwShots, g8Shots, gwHits, gwDealt, gwDealt1, WaveHealth8(), g8Hp, GantryLiving33());
			Check("shotsFiredAgain", gwShots == g8Shots);
			Check("theyHurtWhatLives", gwHits > 10 && gwDealt > 200 && gwDealt > gwDealt1);
			Check("someOfTheWaveLeft", GantryLiving33() > 0 && gwDone < 0 && Shut3(M33_STORE));
		}
		if (o == g8Won + 5) KillR8(mo);
		At8(mo, 6880, 3120, 0, 4);
		if (gwDone >= 0 && o == gwDone + 40)
		{
			Check("storesShutWhileTheWaveLives", !g8Shut);
			Check("steelByTheFirstFightOnly", !g8Steel && wonTic[r] < gwDone);
			Check("storesOpenOnceItIsDead", Open3(M33_STORE) && !GantryLiving33() && Stores8() == 3);
			Console.Printf("AJARTEST info R won at %d, the wave dead at %d; monsters in the level %d, killed %d", wonTic[r], gwDone, level.total_monsters, level.killed_monsters);
		}
		if (gwDone >= 0 && o == gwDone + 115) At8(mo, 192, 2424, 90);      // box 3: go 3
	}

	int Stores8()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory v;
		Sector s = level.PointInSector((7100, 3120));
		while (v = Inventory(it.Next())) if (!v.owner && v.CurSector == s && !v.bInvisible) n++;
		return n;
	}

	void KillR8(PlayerPawn mo)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && HallAt(a.pos.xy) == gwHi) a.DamageMobj(mo, mo, 10000, 'None');
		for (int i = 0; i < hallOwn.Size(); i++) if (hallOwn[i] && hallOwnOf[i] == gwHi && hallOwn[i].health > 0) hallOwn[i].DamageMobj(mo, mo, 10000, 'None');
	}

	void Second8Three(PlayerPawn mo)
	{
		int o = ot, n, want, body, living, r = gwHi;
		if (o == 1)
		{
			[n, want, body, living] = Fallen8();
			Check("partThreeAliveInGoThree", n > 15 && !body && living == n);
			Check("noWaveInGoThree", gwCame < 0 && !gwMon.Size() && HallThings(r, true) == 0);
		}
		if (o == 10) { TestWind(mo, null, g8Wave - 20); return; }
		if (o < g8Wave - 20 || o <= 10) return;
		At8(mo, 5300, 1960, 60, 0);         // (the duct: R through its glass)
		if (o > g8Wave && ghosts[0] && OnGantry(ghosts[0].pos.xy))
		{
			g8Pup = max(g8Pup, HallPuppets(r));
			if (SelfMissiles8() || HallThings(r, true) || ghosts[0].bShootable) g8Real++;
			g8Go++;
		}
		if (m3Mode == 9 && o == wonTic[r] - 2) Check("steelShutBeforeItsTic", Shut3(M33_STEEL) && Shut3(M33_STORE));
		if (m3Mode == 9 && o == wonTic[r] + 20) Check("steelOpenAsItDid", Open3(M33_STEEL) && Shut3(M33_STORE));
		if (o == g8Wave + 690)
		{
			Console.Printf("AJARTEST info go 3: %d tics looked at with the first self on the gantry, up to %d puppets in R; %d tics with something real; %d shots fired again", g8Go, g8Pup, g8Real, gwShots);
			Check("puppetsOnly", g8Go > 600 && g8Pup > gwMon.Size() + 5 && !g8Real);
			Check("noShotDoubled", !gwShots && gwCame < 0 && !gwMon.Size());
		}
		// the stores as go 2 had them
		if (o == g8Wave + 700) { TestWind(mo, null, gwDone - 10); return; }
		if (o == gwDone - 2) Check("storesShutBeforeTheirTic", Shut3(M33_STORE) && Open3(M33_STEEL));
		if (o == gwDone + 30) { Check("storesOpenAsTheyDid", Open3(M33_STORE)); Check(m3Mode == 9 ? "mode9Done" : "mode8Done", true); }
	}
}

// --- modes 10 and 11: the Pair behind bars at the start (bars.zs) -----------------------------------------
extend class AjarTimeHandler
{
	const P10_GO2 = 1040;       // go 1 of mode 10 ends at this ot (of mode 11: P11_GO2)
	const P10_USE = 890;        // ... and the player's own USE at S's frame, by the cfg, is after this
	const P11_GO2 = 40;
	int pHung, pFirstOpen, pShots, pDied, pLeft, pHp, pTotal, pKills, pSeen, pFirst, pLost, pMeds;
	bool pOut, pShut, pTour, pRust;
	int pSweep, pSwept, pStray;

	int CageLiving() { int n = 0; for (int i = 0; i < cgMon.Size(); i++) if (cgMon[i] && cgMon[i].health > 0) n++; return n; }
	int CageAwake() { int n = 0; for (int i = 0; i < cgMon.Size(); i++) if (cgMon[i] && cgMon[i].health > 0 && cgMon[i].target) n++; return n; }
	AjarDoor Leaf10(bool far) { for (int i = 0; i < dDoor.Size(); i++) if (dDoor[i] && dDoor[i].IsPair() && dDoor[i].rusted == far) return dDoor[i]; return null; }

	// The nearest living of the cage, as it is seen (`door`: through the door).
	bool Aim10(PlayerPawn mo, bool door)
	{
		double bd = 1e12;
		for (int i = 0; i < cgMon.Size(); i++)
		{
			Actor a = cgMon[i];
			if (!a || a.health <= 0) continue;
			Vector3 p = door ? PairSeen(a.pos) : a.pos;
			Vector2 d = p.xy - mo.pos.xy;
			if (d.Length() >= bd) continue;
			bd = d.Length();
			mo.angle = VectorAngle(d.x, d.y); mo.pitch = 0;
		}
		return bd < 1e12;
	}

	void Cam10(PlayerPawn mo, double x, double y, double ang, double pitch = 0)
	{
		if (!tourCam) tourCam = AjarTourCam33(Actor.Spawn("AjarTourCam33", (x, y, 41)));
		tourCam.SetOrigin((x, y, 41), false);
		tourCam.angle = ang; tourCam.pitch = pitch;
		mo.player.camera = tourCam;
	}

	void Map33Pair(PlayerPawn mo, int t)
	{
		if (paradox) { if (!m3Pdx) { m3Pdx = t + 1; Check("noParadox", false); Console.Printf("AJARTEST info paradox: %s", paradoxWhy); } return; }
		if (tgo > 1 && ot == 0) heldLast = 0x7FFFFFFF;     // (no self here ever held its plate: that end is not asked)
		for (int i = 0; i < cgMon.Size(); i++) if (cgMon[i] && cgMon[i].health > 0 && cgMon[i].CurSector != caged[0].CurSector) pOut = true;
		if (CageLiving() && !Shut3(pairMark.args[2])) pShut = true;
		if (m3Mode == 11) { if (tgo == 1) { if (ot == P11_GO2) At8(mo, 640, 2360, 90); } else if (tgo == 2) Pair11Two(mo); }
		else if (tgo == 1) Pair10One(mo);
		else if (tgo == 2) Pair10Two(mo);
		else Pair10Three(mo);
	}

	// Mode 12, for hands: the start of goes 1 and 2 without part 1 between them.
	int l12Dead;
	void Look12(PlayerPawn mo)
	{
		if (tgo > 1 && ot == 0) heldLast = 0x7FFFFFFF;
		if (tgo != 1 || mo.health <= 0) return;
		if (cgDone >= 0 && !l12Dead) l12Dead = ot;
		if (ot == (l12Dead ? l12Dead + 175 : 1400)) At8(mo, 640, 2360, 90);
	}

	void Pair10One(PlayerPawn mo)
	{
		int o = ot;
		let h = Doors();
		AjarFrame fa = h.FindFrame(pairMark.args[0]), fb = h.FindFrame(pairMark.args[1]);
		AjarDoor a = Leaf10(false), b = Leaf10(true);
		if (o == 2)
		{
			Check("framesAndLeaves", fa && fb && a && b && !a.frame && b.frame == fb && b.Shut() && !PairOpen());
			Check("cageAliveAndIdle", cgMon.Size() == 3 && CageLiving() == 3 && !CageAwake());
			Check("lockerShut", Shut3(pairMark.args[2]));
			pTotal = level.total_monsters; pKills = level.killed_monsters;
		}
		if (o < 5) return;
		if (o < 25) At8(mo, 728, 3130, 90);
		if (o == 20) { a.Used(mo); Check("leafTaken", h.carried == a); }
		if (o == 25) At8(mo, 512, 3170, 90);
		if (o > 25 && o < 66) mo.vel = (0, 12, 0);
		if (o == 66)
		{
			Console.Printf("AJARTEST info the leaf in hand, walked at the doorway north for 40 tics: at (%.1f,%.1f); said: %s", mo.pos.x, mo.pos.y, h.said);
			Check("leafStaysInS", h.carried == a && h.said.IndexOf("stays in the gatehouse") >= 0 && mo.pos.y < 3216 && mo.pos.y > 3180);
		}
		if (o >= 70 && o < 80) At8(mo, 656, 3150, 90);
		if (o == 75) { fa.Activate(mo); pHung = o; }
		if (o == 78)
		{
			Check("pairOpenBothLinked", a.frame == fa && a.args[0] == pairMark.args[1] && b.args[0] == pairMark.args[0] && PairOpen()
				&& h.FindLine(pairMark.args[0]).isLinePortal() && h.FindLine(pairMark.args[1]).isLinePortal());
		}
		// at the bars with all speed: straight, and sliding along them
		if (o >= 80 && o < 120) { if (o == 100) At8(mo, 640, 3150, 90); mo.angle = 90; mo.vel = (o < 100 ? 0 : 6, 24, 0); }
		if (o == 120)
		{
			Console.Printf("AJARTEST info pushed at S's bars for 40 tics: at (%.1f,%.1f)", mo.pos.x, mo.pos.y);
			Actor z = Actor.Spawn("ZombieMan", (656, 3100, 0));
			for (int j = 1; j <= 130 && z.TryMove((656, 3100 + j), 1); j++) {}
			double y = z.pos.y;
			z.ClearCounters(); z.Destroy();
			Console.Printf("AJARTEST info ... a zombieman to y %.1f", y);
			Check("nobodyThroughTheBars", mo.pos.y <= 3200.1 && mo.pos.y > 3170 && y <= 3196.1);
			mo.vel = (0, 0, 0);
			mo.TryMove((656, 3150), 1);
			Check("notStuckAtTheBars", mo.pos.y == 3150);
			Check("cageIdleWithTheDoorOpen", CageLiving() == 3 && !CageAwake());
		}
		if (o >= 121 && o < P10_USE)
		{
			if (o < 145) { At8(mo, 656, 3196, 90); if (o >= 124) Sweep10(mo, o - 124); }
			mo.vel = (0, 0, 0);
			if (cgDone < 0) { if (o > 145) Aim10(mo, true); }
			else
			{
				Vector3 v = PairSeen((576, 2280, 0));
				Vector2 d = v.xy - mo.pos.xy;
				if (o == cgDone + 1) At8(mo, 634, 3196, 90);
				mo.angle = VectorAngle(d.x, d.y);
			}
		}
		if (o == 158) Check("cageIdleUntilShotAt", CageLiving() == 3 && !CageAwake());
		if (!pFirst && takes[0].evTic.Size()) pFirst = takes[0].evTic[0];
		if (cgDone >= 0 && o == cgDone + 30)
		{
			pShots = takes[0].evTic.Size();
			pDied = cgDone;
			Console.Printf("AJARTEST info go 1: first shot at %d, the cage dead at %d (%.1f s): %d shots written, %d cartridges left; said: %s", pFirst, cgDone, (cgDone - pFirst) / 35., pShots, mo.CountInv("Clip"), h.said);
			Check("cageDeadInGoOneUnderTwentySeconds", pFirst > 0 && cgDone - pFirst < 700);
			Check("lockerOpensInGoOne", Open3(pairMark.args[2]) && !pShut);
			Check("killsCounted", level.killed_monsters >= pKills + 3);      // (S's own men may shoot one another)
		}
		if (h.said.IndexOf("Rusted") >= 0) pRust = true;
		if (o == P10_USE + 30) Console.Printf("AJARTEST info USE at S's frame: carried %s; said: %s", h.carried ? h.carried.Label() : "-", h.said);
		if (o == P10_USE + 30) Check("useTakesHisOwnLeaf", h.carried == a && !PairOpen());
		if (o == P10_USE + 85) Check("useHangsItAgain", a.frame == fa && PairOpen() && !pRust);
		if (o == P10_USE - 1) Check("noShotFromSLeavesTheLane", pSwept > 1000 && !pStray);
		if (o == P10_USE - 1) Console.Printf("AJARTEST info lines from S through the Pair: %d tried, %d came through, %d left the lane", pSweep, pSwept, pStray);
		if (o == P10_GO2 - 1) { Check("cageDeadBeforeGoTwo", pDied > 0); pKills = level.killed_monsters - 3; pFirstOpen = prOpened; pShots = takes[0].evTic.Size(); }
		if (o == P10_GO2) At8(mo, 640, 2360, 90);
	}

	void Pair10Two(PlayerPawn mo)
	{
		int o = ot, lock = pairMark.args[2];
		let h = Doors();
		AjarDoor a = Leaf10(false), b = Leaf10(true);
		if (o == 1)
		{
			Console.Printf("AJARTEST info go 2 begins at t %d; the cage was dead at %d in go 1; monsters %d (%d at the start), killed %d (%d without the cage)", m3T, cgEnd, level.total_monsters, pTotal, level.killed_monsters, pKills);
			Check("cageAliveAgainInGoTwo", CageLiving() == 3 && !CageAwake() && cgEnd == pDied && Shut3(lock));
			Check("leafLeansAgain", !a.frame && !a.carried && b.Shut() && !PairOpen());
			Check("killsPutRight", level.killed_monsters == pKills);
		}
		// where go 2 comes out, looking at the lane; the player stands still there till the cage is dead
		if (o >= 1 && cgDone < 0) { At8(mo, o < 190 ? 656 : 640, o < 190 ? 2305 : 2400, o < 190 ? 118 : 150); mo.player.cheats &= ~CF_GODMODE; mo.player.health = mo.health = M33_GHP; }
		if (o == 2)
		{
			bool has = false;
			for (int i = 0; i < tLine.Size(); i++) { Console.Printf("AJARTEST info timetable: %s", tLine[i]); if (tLine[i].IndexOf("1 is at the bars  " .. ThirdClock(pFirstOpen)) >= 0) has = true; }
			Check("timetableHasTheBars", has);
		}
		if (o == pHung - 1) Check("shutUntilItsTic", !PairOpen() && b.Shut());
		if (o == pFirstOpen + 1) Check("hungAgainAtItsTic", PairOpen() && prOpened == pFirstOpen && b.args[0] == pairMark.args[0] && logs[0].broken.Size() == 0);
		if (o == pHung + 5)
		{
			Check("selfCanBeShotAtTheBars", PairThere(0) && ghosts[0].bShootable);
		}
		if (o == pFirst) Check("firstSelfSeenFromTheStart", SeenFlat10(mo, ghosts[0].pos.xy));
		if (o == pFirst - 1) Check("cageIdleUntilHisShots", CageLiving() == 3 && !CageAwake() && !prShots);
		if (o == cgEnd - 1) pLeft = CageLiving();
		if (cgDone < 0) return;
		int d = o - cgDone;
		if (d == 1)
		{
			Console.Printf("AJARTEST info go 2: the cage dead at %d (go 1: %d); up to then %d of the first self's %d shots fired again, %d hit, %d damage; %d fell at the tic itself", cgDone, cgEnd, prShots, pShots, prHits, prDealt, cgFell);
			Check("cageDeadByHisShotsAndTheRule", cgDone <= cgEnd && prShots > 3 && prHits > 0 && prDealt >= 40);
		}
		if (d == 30)
		{
			Check("lockerOpensForGoTwo", Open3(lock) && !pShut);
			At8(mo, 576, 2330, 270, 10);
			mo.player.health = mo.health = 50;
			mo.TakeInventory("BasicArmor", 1000);
		}
		if (d > 60 && d < 110) { mo.angle = 270; mo.vel = (0, -6, 0); }
		if (d == 110)
		{
			Console.Printf("AJARTEST info go 2: out of the locker: health %d of 50 before, armour %d; at (%d,%d)", mo.health, mo.CountInv("BasicArmor"), mo.pos.x, mo.pos.y);
			Check("takenFromTheLocker", mo.health == 100 && mo.CountInv("BasicArmor") == 100);
			Check("noneLeftTheCage", !pOut);
			mo.player.health = mo.health = M33_GHP;
		}
		// the first self goes on firing: the second stands at the pane, by it, in the way out, before the gap, in the corridor
		if (d > 0) mo.player.cheats &= ~CF_GODMODE;
		if (d >= 115 && o < P10_USE)
		{
			static const int at[] = { 430, 2410, 560, 2412, 660, 2412, 704, 2368, 792, 2412, 850, 2400, 960, 2368 };
			int k = (d - 115) / 15 % 7;
			At8(mo, at[2 * k], at[2 * k + 1], 90);
			if ((d - 115) / 15 == 6) pTour = true;
		}
		if (o == P10_USE - 2)
		{
			Console.Printf("AJARTEST info go 2: the first self's %d shots: %d damage to the second, at the start and on the way out (toured %d)", prShots, prHurt, pTour);
			Check("everyShotFiredAgain", prShots == pShots);
			Check("noneHurtTheSecondSelf", prHurt == 0 && pTour);
			mo.player.health = mo.health = 100;
		}
		if (o == P10_GO2 - 10) At8(mo, 192, 2424, 90);      // box 3: go 3
	}

	// Is q, a place in S, seen from the player through the open Pair past everything but panes and bars (in the plane)?
	bool SeenFlat10(PlayerPawn mo, Vector2 q)
	{
		Vector3 v = PairSeen2((q, 0));
		Line l = Doors().FindLine(pairMark.args[1]);
		Vector2 d = v.xy - mo.pos.xy, u = l.delta.Unit(), m = l.v1.p + l.delta / 2;
		// where the line of sight crosses the mouth (16 before the frame line) and the frame line: within the opening
		for (int k = 0; k <= 16; k += 16)
		{
			double x = m.x + k, y = mo.pos.y + d.y * (x - mo.pos.x) / d.x;
			if (abs(y - m.y) > 32) return false;
		}
		return true;
	}

	// ... and where a place on the near side stands as the far frame shows it (PairSeen the other way).
	Vector3 PairSeen2(Vector3 p)
	{
		Line b = Doors().FindLine(pairMark.args[0]), a = Doors().FindLine(pairMark.args[1]);
		Vector2 ua = a.delta.Unit(), ub = b.delta.Unit();
		Vector2 r = p.xy - (b.v1.p + b.delta / 2);
		return (a.v1.p + a.delta / 2 - ua * (r dot ub) - (ua.y, -ua.x) * (r dot (ub.y, -ub.x)), p.z);
	}

	// Every line a shot from S can take through the open Pair, from every place before it: none ends where a later self walks.
	// (one row of places a call; pSweep counts the lines, pSwept those that came through, pStray those that strayed)
	void Sweep10(PlayerPawn mo, int row)
	{
		Vector3 was = mo.pos;
		for (int x = 600; x <= 712; x += 8)
		{
			mo.SetOrigin((x, 3199 - 6 * row, 0), false);
			for (double a = 1; a < 180; a += 0.5)
				for (int p = -6; p <= 6; p += 6)
				{
					FLineTraceData t;
					pSweep++;
					if (!mo.LineTrace(a, 8192, p, 0, 36, 0, 0, t)) continue;
					Vector3 h = t.HitLocation;
					if (h.y > 2560 || t.NumPortals < 1) continue;
					pSwept++;
					if (h.x > 408 && (h.y < 2432.5 || h.x > 842))     // (up to 408: through the very corner of the mouth, into the wall behind it)
						 { if (!pStray++) Console.Printf("AJARTEST info stray: from (%d,%d) at %.1f to (%.1f,%.1f)", x, mo.pos.y, a, h.x, h.y); }
				}
		}
		mo.SetOrigin(was, false);
	}

	void Pair10Three(PlayerPawn mo)
	{
		int o = ot;
		if (o == 1) { Console.Printf("AJARTEST info go 3 begins at t %d", m3T); Check("cageAliveAgainInGoThree", CageLiving() == 3 && Shut3(pairMark.args[2])); }
		if (o >= 1) At8(mo, 200, 2440, 59);
		if (o == pHung + 1) Check("hungAgainInGoThree", PairOpen());
		if (cgDone >= 0 && o == cgDone + 30)
		{
			Console.Printf("AJARTEST info go 3: the cage dead at %d (go 2: %d); %d shots fired again, %d hit, %d fell at the tic itself", cgDone, cgEnd, prShots, prHits, cgFell);
			Check("cageDeadAndLockerInGoThree", cgDone <= cgEnd && Open3(pairMark.args[2]));
			Check("mode10Done", true);
		}
	}

	void Pair11Two(PlayerPawn mo)
	{
		int o = ot, lock = pairMark.args[2];
		let h = Doors();
		AjarFrame fb = h.FindFrame(pairMark.args[1]);
		if (o == 1) Check("cageAliveInGoTwo", CageLiving() == 3 && !CageAwake() && cgEnd < 0 && Shut3(lock));
		if (o >= 1 && o < 205) At8(mo, 656, 2305, 142);
		if (o == 2)
		{
			bool has = false;
			for (int i = 0; i < tLine.Size(); i++) if (tLine[i].IndexOf("at the bars") >= 0) has = true;
			Check("timetableWithoutTheBars", !has);
		}
		if (o == 100) { fb.Activate(mo); Check("farLeafNotTaken", fb.door && fb.door.rusted && !h.carried); Console.Printf("AJARTEST info USE at box 2's frame; said: %s", h.said); }
		if (o == 200) Check("shutAndIdleWhereGoTwoComesOut", !PairOpen() && Leaf10(true).Shut() && CageLiving() == 3 && !CageAwake());
		if (o == 205) { At8(mo, 832, 2368, 125); Naked33(mo, true); }
		if (o > 205 && cgDone < 0) { mo.player.cheats &= ~CF_GODMODE; mo.vel = (0, 0, 0); Aim10(mo, false); }
		if (o == 215) pSeen = CageAwake();
		if (o == 540)
		{
			pLost = M33_GHP - mo.health;
			Console.Printf("AJARTEST info go 2: at the way out for 335 tics, not firing: %d of 3 awake after 10 tics, %d now; %d health lost", pSeen, CageAwake(), pLost);
			Check("cageSeesAndAttacks", CageAwake() == CageLiving() && pLost > 0);
			pFirst = o;
		}
		if (cgDone >= 0 && o == cgDone + 30)
		{
			Console.Printf("AJARTEST info go 2: the cage dead at %d, %.1f s after the first shot could go; %d health lost; said: %s", cgDone, (cgDone - pFirst) / 35., M33_GHP - mo.health, h.said);
			Naked33(mo, false);
			Check("lockerOpensOnHisKill", Open3(lock) && !pShut && !prShots && !PairOpen());
			Check("noneLeftTheCage", !pOut);
			Check("mode11Done", true);
		}
	}
}

class AjarTourCam33 : Actor        // the tour's eye (MODE=5): holds still where it is put
{
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH CameraHeight 0; Height 2; Radius 1; }
	States { Spawn: TNT1 A -1; Stop; }
}
