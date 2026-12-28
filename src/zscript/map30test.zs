// MAP30 "As You Were", task 1 (the town and the round): its checks (tools/map_asyouwere.py; the rules are then.zs
// AfterOpen, OldOpenWords, ClearOfLine and leak.zs RegionTime, as the four-times lab's, roundtest.zs). MAP=MAP30
// MODE=n tools/smoke.sh. NOW's coordinates; THEN y + 8192, BEFORE y + 16384, AFTER y - 8192.
// The square R0 x 1664..2400, y 64..656 (the shelter x 2400..2688, y 496..656; the bus's south face y 704, its strip
// y 656..704); the gateway x 2224..2352, y 48..64. The High Street x 2048..2400: R1 y -1120..64 (with the forecourt
// and the night room's hall x 2400..2560, y -368..-272), R2 y -1776..-1120 (its wall strip y -1136..-1120), R3 y
// -2944..-1776 (its strip y -1792..-1776; the safe deposit's pavement x 2400..2480 south of y -2048), and south of it
// MAP29's town (tools/map_secondfix_town.py): the street to the viaduct (y -3840), the picture house x 1104..2048, y
// -3584..-3104 (its front open at x 2048, y -3408..-3280, the foyer at 48, the auditorium x 1136..1648 in tiers, its back
// exit x 1104..1136, y -3552..-3488), the market x 2400..3232, y -3760..-3088 (gateways y -3616..-3488, -3360..-3232),
// the arcade x 1560..2048, y -1776..-1648, the back lane L1 x 1432..1560, y -2976..-800 (the dock's gate at y -800,
// shut), L2 and L3 to the back exit. AFTER: R2 also the arcade and L1 north of y -1776 (Doom's wall across L1 a strip y
// -1792..-1776 as the street's), R3 all south of it. Frames: a 105 in the square's south side (x 1920..1984, y 80), b
// 106 in the auditorium's south wall (x 1184..1248, y -3572, facing north), c 107 in the market hall's east wall under
// the clock (x 3220, y -3456..-3392, facing west). Rooms: X1 x 2480..2800, y -256..0 (floor 48), X2 x 2528..2848, y -1008..-752 (96), X3 x 2592..2848,
// y -1776..-1456 (144); far sides BLUE 202, YELLOW 204, PINK 206; home frames 108, 109, 110. Ids: NOW n, THEN n + 20,
// BEFORE n + 40, AFTER n + 60. The bus's doorways: 151 NOW / 251 AFTER (x 2080..2144), 152 NOW / 252 THEN (2208..2272),
// 153 THEN / 253 BEFORE (2336..2400), each behind a squeeze at y 712. The town plan's lamps 600 + a frame's id.
// Regions AFTER: R1 1, R2 2, R3 3, X1 4, X2 5, X3 6 (sources). Doom's wall into R1: the gateway's passage, its floor up; into R2, R3:
// their strips' ceilings.
// The end (tools/ajarend.py; loop.zs, flood.zs): the old hall AFTER with MAP01's (0, 0) at (2688, -2880) (its gallery's
// west bay, the breach, at x 2688, y -2176..-2112, the passage to it x 2608..2672 beyond joint 2, 155/255; since task
// map30-places, the theatre and the hotel between: the breach's passage x 2480..2512 to joint 1, 154/254, tunnel 1, the
// theatre (MAP03's (0, 0) at (-2560, -11008)), tunnel 2, the hotel (MAP02's at (-3136, -9280)), tunnel 3, joint 2:
// tools/places30.py), the old cell, the watched cell and
// the capsule, the night room east of x 6000 AFTER; the true MAP01 NOW at MAP01's own place, its BLUE and GREEN leaning
// (two doors of a colour with the town's BLUE: a lookup by colour must find the town's), its YELLOW left out.
//   1 the start (the end's doors and places too); 2 the whole walk: the town's round (six door actions, the bus six
//   times), up the steps to the landing, the places (the breach's passage, joint 1, tunnel 1, the green room, the
//   corridor, the stage, down the heap, the stalls, the foyer, tunnel 2, the lobby, the hall, the dining
//   room, the kitchen, tunnel 3, joint 2), then looptest.zs's walk from the gallery's passage (LoopTest.TakeOver: through the breach,
//   Seize, the old hall, the old cell, the capsule, the night room, the mouth, RED hung in 101, THE END, the level
//   left); MAP01's two doors watched every tic; 3 refusals (and AFTER with R2 free and R3 taken: no way south); 4
//   views (screenshots, cfg); 5 round the bus at the four times (task `map30-square2`: the pockets x 1536..1776 and
//   2576..2816, y 656..896, the lane x 1536..2816, y 896..1152 and the strip behind the bus y 848..896, walked by real
//   movement; the lane's and the pockets' walls, the depot's gate and the wicket run at); 6 the views of the houses round
//   the square, the forecourt and the lane (mode 4 takes them too, from its view 32 on); 7 the bus as a block: views
//   over it from the square and from the lane, each door close (task `map30-square2`, the lab).
//   10 the south ground walked at every time (task `map30-whole`); 11 its views, the plan and the board's names.
//   19 the end's trap search (looptest.zs mode 19), handed over at once: MAP30's own end, its join as the level has it.
//   20 AFTER's look, the tour of the look board (task `map30-after-look`; tools/after30.py, AJAR_AFTER30): AFTER only,
//   thirteen cameras, those in or into R1, R2, R3 first taken, then all thirteen free.
//   21 THEN as MAP29 leaves it (task map30-then29): the hours' boards THEN and at no other time; frame b's plate THEN,
//   NOW and AFTER; the clocks THEN at half past three; frame b takes YELLOW and no other THEN, NOW and AFTER, any door
//   BEFORE; out of X3's way out THEN and NOW with a door in hand, down onto free pavement; nobody onto the yard's roof
//   (from the way out, jumping; from the pavement at the parapet). 22 its views (smoke_MAP30_22.cfg): frame b, the
//   boards, the clocks, the yard's front from across the street, up and down the street, out of the way, the exchange's
//   door, at THEN, NOW, AFTER (taken, then given back) and BEFORE; then the High Street THEN from its carriageway
//   looking east and west (y -300 .. -3400: the comparison with MAP29 by day); the yard's parapet from below, THEN, NOW.
// The companies NOW and THEN (task map30-company; map30.zs Map30Company): every mode but 1 and 12..18 takes them all out
// (monsters and ambushers, Map30Company.TakeOut) at its first tic, so that its walk and views are as before them. 1 also
// counts them (skill 3) and that nobody is BEFORE.
//   12 every company's spot on free floor in its place and of its line; the town's supplies by day (the first-aid post,
//   the fire point); 13 the rule: YELLOW down THEN, its company NOW away (living, a corpse, a drop, the ambushers held,
//   BLUE taken meanwhile and none comes), PINK's stay; YELLOW back (one spot taken: that one waits); PINK down BEFORE,
//   PINK's NOW and THEN away; the killed stay killed, no old bones NOW for one killed THEN; 14 the greeting: X1's imps
//   out through BLUE at him in the square; 15 BLUE first taken: its company comes unseen and at him (into the square, or
//   up to its fence in his sight); YELLOW first taken THEN: its company into the Palace's foyer (the placed companies out at its first tic:
//   the ambushers alone); 16 the nests: X2's out by b at him in
//   the aisle, X3's out by c at him in the market; 17 the bus: a chasing imp does not pass the squeeze; shots through
//   doorway 2 between NOW and THEN, measured; 18 views of the fights (smoke_MAP30_18.cfg).
// The places AFTER (task map30-places; tools/places30.py): 23 their ways (empty hands from tunnel 1's squeeze; monsters,
// shots and sight through the two joints both ways; no sound between the street, the theatre and the hotel; the heap up
// and down, a demon too; out from under the stage; back from the kitchen to the landing; no save on the stage since 2026-12-20);
// 24 their views (smoke_MAP30_24.cfg), 25 the joints' alone (for GLES: EXTRA="+vid_preferbackend 2").
// The secrets (task map30-secrets; SecretsRun and after): 31 the four in one run, walked, the bus between the times; 32
// what does not open or let in; 33 their views (smoke_MAP30_33.cfg; for GLES: EXTRA="+vid_preferbackend 2").
// The street as MAP29's, the film, the plates (task map30-street; Street34 and after): 34 the safe deposit's porch NOW and
// THEN only (its roof, piers, doors, sign, board, clock), the east pavement walked past it at both times, the first-aid
// post's niche THEN and BEFORE (its two medikits taken), the archway's gate THEN speaking, the market's clock NOW at
// 11.45, the film's camera and THEN's screen on it, the other screens as they were; 35 their views (smoke_MAP30_35.cfg);
// 36 the frame rate in THEN's auditorium facing the screen, the camera drawing and then gone (RenderOverlay).
// The end's small things (task map30-end): 39 the step through the mouth into the true cell, plain (no MAP01 dark since
// 2026-12-20), and sound through the mouth (looptest.zs mode 20, handed over at once; smoke_MAP30_39.cfg); 40 the town AFTER, R3 taken then all free: the safe
// deposit's front over the steps, the foyer stair's rails, the torn screen (smoke_MAP30_40.cfg); 41 the end's views:
// the breach shut, the capsule's door, the figure turning and gone (looptest.zs mode 21; smoke_MAP30_41.cfg).
// The leftovers (task map30-leftovers): 42 the town plan's lamps NOW all lit, then lamp 1 unlit (frame a's door taken
// down), THEN, and the route board by them; the depot's name from the gateway and the square's south-east part, NOW and THEN (smoke_MAP30_42.cfg);
// 43 BEFORE's site: the wheelbarrow and the mixer through the gate and from inside (smoke_MAP30_43.cfg).
// 46 BEFORE's frames are builders' doorways (task story-frames, 2026-12-20; PLAN.md, the section of that name): the
//    empty faces BEFORE AJRAWFR (a 145, b 146), THEN AJFRAME (a 125), and views of a, b, c (PINK in it) and the
//    cell's frame on the building site (smoke_MAP30_46.cfg; for GLES: EXTRA="+vid_preferbackend 2").
// 47 the fought walk (task fought-walk, 2026-12-24; foughtwalk.zs): the walk of mode 2 with every monster left in, no god
//    mode, the hand fighting what it sees; the walk's own checks run with it (tools/fought.sh MAP30 47).
// 48 the theatre's part of it alone (task fought-stalls-step, 2026-12-24): steps 22 to 25, from tunnel 1 to the
//    foyer, with what the whole walk brings there (TheatreArms); two to three minutes (tools/fought.sh MAP30 48).
// 49 the ammunition on the way (task map30-ammo-way, 2026-12-25; its changes of the map out again 2026-12-26, task
//    pistol-mends-out-5): the market's company NOW comes out at the street's fight, nothing at its gateways stops its sight; no
//    box of shells by frame b NOW; the rocket launcher in the star's room AFTER, there and taken, none in the green room.
//    51 the same company with not a shot fired: he stands before the south gateway, and they wake by sight alone.
// 50 its views (smoke_MAP30_50.cfg): the market's doorways from the street, its company behind them; frame b; the green room.
// 52 the time label from the time capsule on: looptest.zs mode 23, handed over at once (task notes-1225).

class Map30Test : EventHandler
{
	const OFF = 8192;
	const AY = -8192;
	const WALKKEY = 0x1900;
	int tic, step, stepTic, mode;
	int checks, fails;
	bool finished;
	AjarHandler h;
	AjarThenHandler th;
	AjarLeakHandler lk;
	AjarDoor blue, yellow, pink;
	AjarDoor map01Blue, map01Green;         // the true MAP01's, leaning (ajarend.true_map01)
	Vector3 map01BlueAt, map01GreenAt;
	int map01Bad, lookupBad;                // tics MAP01's doors were not as they lean / a lookup by colour found another door
	string map01BadWhy;
	LoopTest lt;
	int handedAt;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "MAP30"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done()
	{
		if (finished) return;
		finished = true;
		Console.Printf("AJARTEST map30Done=1 checks=%d failed=%d", checks, fails);
	}

	// --- the steps: each runs until it says it is over (Next); T() its tics so far ---------------------------------
	int T() { return tic - stepTic; }
	void Next() { step++; stepTic = tic + 1; Keys(); walking = false; wx.Clear(); wy.Clear(); wi = 0; }
	bool Upto(bool ok, int limit, string what, string info = "")
	{
		if (!ok && T() < limit) return false;
		Check(what, ok, info .. String.Format(" (%d tics)", T()));
		Next();
		return true;
	}

	// --- the place -----------------------------------------------------------------------------------------------
	static double Y(int t) { return t == AjarThen.T_THEN ? OFF : t == AjarThen.T_BEFORE ? 2 * OFF : t == AjarThen.T_AFTER ? AY : 0; }
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return AjarMapCount.Name(t); }
	Sector SectorAt(double x, double y) { return level.PointInSector((x, y)); }
	double CZ(double x, double y) { Sector s = SectorAt(x, y); return s.ceilingplane.ZatPoint(s.centerspot); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	string Where(Actor mo) { return mo ? String.Format("(%.1f,%.1f,%.1f) %s", mo.pos.x, mo.pos.y, mo.pos.z, TN(TimeOf(mo))) : "none"; }
	// in place p (0 R0 with the shelter and the bus's strip, 1..3 R1..R3, 4..6 X1..X3) at time t
	bool InPlace(Actor a, int p, int t)
	{
		static const double x1[] = { 1664, 2048, 2048, 2048, 2480, 2528, 2592 };
		static const double x2[] = { 2688, 2560, 2400, 2496, 2800, 2848, 2848 };
		static const double y1[] = { 64, -1120, -1776, -2944, -256, -1008, -1776 };
		static const double y2[] = { 704, 48, -1120, -1776, 0, -752, -1456 };
		if (!a || TimeOf(a) != t) return false;
		double y = a.pos.y - Y(t);
		return a.pos.x > x1[p] && a.pos.x < x2[p] && y > y1[p] && y < y2[p];
	}
	bool Linked(int a, int b) { return L(a) && L(b) && L(a).getPortalDestination() == L(b); }
	bool Shut(int id) { return L(id) && !L(id).getPortalDestination(); }
	// Doom's wall into R1, R2, R3 AFTER: the gateway's passage, what is left over Doom's stone up to the piers' top (0
	// shut, 144 open: task map30-square2, the passage open to the sky); the strips' ceilings (0 shut, 512 open)
	double Gate(int n, int t = AjarThen.T_AFTER)
	{
		static const double gy[] = { 0, 56, -1128, -1784 };
		if (n == 1) return 144 - FloorAt((2288, gy[1] + Y(t)));
		return CZ(2224, gy[n] + Y(t));
	}
	string Gates() { return String.Format("walls AFTER %.0f %.0f %.0f; taken %x", Gate(1), Gate(2), Gate(3), lk.taken); }
	string Old(int id)
	{
		AjarFrame f = F(id);
		AjarDoor d = f ? f.door : null;
		if (!d) return String.Format("%d empty", id);
		return String.Format("%d %s%s %dy onto %d%s", id, d.IsOld() ? "old " : "", d.Label(), d.oldYears, d.args[0], d.oldShut ? " shut" : "");
	}
	bool OldIn(int id, AjarDoor of, int years, int far)
	{
		AjarFrame f = F(id);
		AjarDoor d = f ? f.door : null;
		return d && d.IsOld() && d.oldOf == of && d.oldYears == years && d.args[0] == far && !d.oldShut && Linked(id, far) && Linked(far, id);
	}
	int Tenants(int n, bool away)
	{
		int k = 0;
		for (int i = 0; i < lk.tenants.Size(); i++) if (lk.tenantRegion[i] == n && lk.isAway[i] == away) k++;
		return k;
	}
	string TenantsS() { return String.Format("tenants away R1 %d R2 %d R3 %d X1 %d X2 %d X3 %d", Tenants(1, true), Tenants(2, true), Tenants(3, true), Tenants(4, true), Tenants(5, true), Tenants(6, true)); }
	bool Spr(int id, name n) { AjarFrame f = F(id); return f && f.door && f.door.sprite == Actor.GetSpriteIndex(n); }
	string Sprite(int id) { AjarFrame f = F(id); return f && f.door ? String.Format("%d", f.door.sprite) : "-"; }
	string Lamp(int id) { Line l = L(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "none"; }
	// the route board's eight pictures at time t, line 1's first: the shelter's east wall, x 2688, from y 648 down to 520
	string Board(int t)
	{
		string s = "";
		for (int k = 0; k < 8; k++)
		{
			string n = "none";
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				double lo = 632 - 16 * k + Y(t);        // (lamp 6's 16 are two pieces, cut by the roof's corner at y 560)
				if (l.v1.p.x != 2688 || l.v2.p.x != 2688 || min(l.v1.p.y, l.v2.p.y) < lo || max(l.v1.p.y, l.v2.p.y) > lo + 16) continue;
				string m = TexMan.GetName(l.sidedef[0].GetTexture(Side.mid));
				n = n == "none" || n == m ? m : n .. "/" .. m;
			}
			s = s .. (k ? " " : "") .. n;
		}
		return s;
	}
	string Flat(double x, double y, bool ceiling = false) { return TexMan.GetName(SectorAt(x, y).GetTexture(ceiling ? Sector.ceiling : Sector.floor)); }

	// --- the player's controls, as roundtest.zs ---------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = false;
		Keys();
	}
	void Front(Actor mo, int id, double back = 40)
	{
		Line l = L(id);
		AjarFrame f = F(id);
		if (!l || !f) { Info(String.Format("no frame %d", id)); return; }
		Vector2 m = l.v1.p + l.delta / 2;
		Vector2 n = (l.delta.y, -l.delta.x).Unit();
		if ((f.pos.xy - m) dot n < 0) n = -n;
		Pose(mo, m.x + n.x * back, m.y + n.y * back, VectorAngle(-n.x, -n.y));
	}
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	Array<double> wx, wy;
	int wi;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void Go(double x, double y) { wx.Push(x); wy.Push(y); }
	bool Arrived() { return !walking && wi >= wx.Size(); }
	void Through(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Keys(WALKKEY); }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (!walking && wi < wx.Size()) { walkGoal = (wx[wi], wy[wi]); wi++; walking = true; }
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; Keys(); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
			if (fought) { Rest(mo); if (walking && AjarFoughtWalk.Get().Round(pp, walkGoal)) return; }
		}
		else if (fought && BackAt(pp)) return;
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	// the fought walk: at rest off a step's last point, and the step not over: he came there at full pace and slid on, or a
	// blow took him off it (the heap: in the air off its last tread as he passed x 904, then on by his pace onto the seats,
	// 16 high, where the step asks for the floor): back to it, slowly, so that he stops there. True: he is on his way
	int offTics;
	bool backOn;
	bool BackAt(PlayerPawn mo)
	{
		if (fwd || btn || !wx.Size() || wi < wx.Size()) { offTics = 0; backOn = false; return false; }
		if (!backOn)
		{
			if (mo.vel.Length() > 0.1 || (walkGoal - mo.pos.xy).Length() < 12) { offTics = 0; return false; }
			if (++offTics < 20) return false;
			Info(String.Format("step %d: at rest at %s, off the step's last point by %.0f: back to it", step, WhereP(mo), (walkGoal - mo.pos.xy).Length()));
			backOn = true;
		}
		if (AjarFoughtWalk.Get().Step(mo, walkGoal, 6)) { backOn = false; offTics = 0; return false; }
		return true;
	}
	// the fought walk: where a leg of it gets nowhere, and against what, every 20 tics
	Vector2 restAt;
	int restTics;
	void Rest(Actor mo)
	{
		if ((mo.pos.xy - restAt).Length() > 4) { restAt = mo.pos.xy; restTics = 0; return; }
		if (++restTics % 20) return;
		Line b = mo.BlockingLine;
		Vector2 g = walkGoal - TPl(0, 0), v1, v2;
		if (b) { v1 = b.v1.p - TPl(0, 0); v2 = b.v2.p - TPl(0, 0); }
		Info(String.Format("step %d: at rest for %d tics at %s, to theatre (%.0f,%.0f); against %s, line %s", step, restTics, WhereP(mo), g.x, g.y,
			mo.BlockingMobj ? String.Format("%s", mo.BlockingMobj.GetClassName()) : "nobody", b ? String.Format("(%.0f,%.0f)-(%.0f,%.0f)", v1.x, v1.y, v2.x, v2.y) : "none"));
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		h.said = "";
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	// the shelter's brass door by day: MAP22's lock's words, said by the engine (they are in the log), by voice `tid`
	int BrassTried(int tid) { let v = AjarThenLocked(level.CreateActorIterator(tid, "AjarThenLocked").Next()); return v && v.args[0] == 47 ? v.tried : -1; }
	void UseBy(Actor mo, int id) { h.said = ""; h.UseFrame(F(id), mo); }

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		lk = AjarLeakHandler.Get();
		if (!th || !th.ready || !lk || !lk.ready) return;
		if (fought) AjarFoughtWalk.Get().area = FoughtArea(mo);
		if (fought && step < WALK_END && AjarFoughtWalk.Get().Holds(PlayerPawn(mo), FoughtPlace(mo))) return;     // (the walk waits)
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			if (AjarFoughtWalk.On()) { fought = true; theatreOnly = mode == 48; mode = 2; }
			// the town's three doors by the frames they hang in; MAP01's two by their colours, leaning
			blue = F(105) ? F(105).door : null;
			yellow = F(126) ? F(126).door : null;
			pink = F(147) ? F(147).door : null;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsOld() || d.frame) continue;
				if (d.args[1] == 2) map01Blue = d;
				else if (d.args[1] == 3) map01Green = d;
			}
			if (map01Blue) map01BlueAt = map01Blue.pos;
			if (map01Green) map01GreenAt = map01Green.pos;
			lt = LoopTest(EventHandler.Find("LoopTest"));
			if (!fought) mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			stepTic = 1;
			if (theatreOnly) { step = 22; PoseT(mo, 2200, 1472, 0); TheatreArms(PlayerPawn(mo)); }     // (not from the street's side: its monsters are all in still)
			// the companies (task map30-company) out at once, but in modes 1 and 12..18, theirs
			mc = Map30Company.Get();
			if (mc && !fought && mode != 1 && mode != 45 && mode != 49 && mode != 50 && mode != 51 && (mode < 12 || mode > 18)) mc.TakeOut();     // (45: the archway's, otherone.zs; 49..51: the market's)
			// the places' company (task map30-places, stage 3) with them, but in modes 1, 12..18 and its own, 26..29
			if (!fought && mode != 1 && (mode < 12 || mode > 18) && (mode < 26 || mode > 30)) PlacesOut();
		}
		WatchMap01Doors();
		if (mode == 1) Start(mo);
		else if (mode == 2) Walk(mo);
		else if (mode == 3) Refusals(mo);
		else if (mode == 4) Views(mo);
		else if (mode == 10) Ground(mo);
		else if (mode == 11) GroundViews(mo);
		else if (mode == 37) SiteChecks(mo);
		else if (mode == 38) SiteViews(mo);
		else if (mode == 5) Lane(mo);
		else if (mode == 6 && T() % 70 == 0) SquareViews(mo, T() / 70);
		else if (mode == 7 && T() % 70 == 0) BusViews(mo, T() / 70);
		else if (mode == 20) Tour(mo);
		else if (mode == 12) Spots(mo);
		else if (mode == 13) Rule(mo);
		else if (mode == 14) Greeting(mo);
		else if (mode == 15) Taken(mo);
		else if (mode == 16) Nests(mo);
		else if (mode == 17) BusFight(mo);
		else if (mode == 18) FightViews(mo);
		else if (mode == 21) Then29(mo);
		else if (mode == 22) Then29Views(mo);
		else if (mode == 23) PlaceWays(mo);
		else if (mode == 24) PlaceViews(mo, false);
		else if (mode == 25) PlaceViews(mo, true);
		else if (mode == 26) PlacesCompany(mo);
		else if (mode == 27 || mode == 30) HouseWakes(mo);
		else if (mode == 28) HotelNests(mo);
		else if (mode == 29) PlacesFightViews(mo);
		else if (mode == 31) SecretsRun(mo);
		else if (mode == 32) SecretsRefused(mo);
		else if (mode == 33) SecretsViews(mo);
		else if (mode == 34) Street34(mo);
		else if (mode == 35) StreetViews(mo);
		else if (mode == 36) FilmRate(mo);
		else if (mode == 19 && tic == 2 && lt) lt.TakeOver(19);     // the end's trap search, at once (looptest.zs mode 19)
		else if (mode == 39 && tic == 2 && lt) lt.TakeOver(20);     // the plain step into the true cell (looptest.zs mode 20)
		else if (mode == 40) EndTownViews(mo);
		else if (mode == 41 && tic == 2 && lt) lt.TakeOver(21);     // the end's views (looptest.zs mode 21)
		else if (mode == 42) BoardViews(mo);
		else if (mode == 43) BarrowViews(mo);
		else if (mode == 44) OtherViews(mo);      // the store's arcade's gate (task other-one; otherone.zs)
		else if (mode == 45) OtherScene(mo);      // ... the marine behind it and the archway's company
		else if (mode == 46) RawFrameViews(mo);   // BEFORE's frames builders' doorways (task story-frames)
		else if (mode == 49 || mode == 51) AmmoWay(mo);         // the market's company kept in, the box, the launcher (task map30-ammo-way)
		else if (mode == 50) AmmoViews(mo);       // ... their views
		else if (mode == 52 && tic == 2 && lt) lt.TakeOver(23);     // the time label from the capsule on (looptest.zs mode 23)
		Drive(mo);
	}

	// (not by Testing(): LoopTest, which ends the walk, may have set the CVar to 0 first)
	override void WorldUnloaded(WorldEvent e)
	{
		if (!tic || finished || !(level.mapname ~== "MAP30")) return;
		if (mode == 2)
		{
			// after THE END and the closing sequence (short in the tests: loop.zs, finale.zs), on to the title (EndTitle)
			Check("levelLeftAtTheEnd", lt && lt.NextOk(e.NextMap) && step == WALK_END && lt.L && lt.L.phase == AjarLoop.ENDED && lt.L.finale && lt.L.finale.over,
				String.Format("next %s, step %d, at tic %d (%d after the end took over); the end's walk %s", e.NextMap, step, tic, tic - handedAt, lt ? lt.summary : "none"));
			Check("map01DoorsChangeNothingToTheEnd", map01Bad == 0 && lookupBad == 0, String.Format("%d tics; lookups %d tics; %s", map01Bad, lookupBad, map01BadWhy));
		}
		else if (mode != 19) Check("levelEndedEarly", false, String.Format("at tic %d, step %d", tic, step));
		Done();
		CVar.FindCVar("ajar_autotest").SetInt(0);       // (the title next: nothing to start again)
	}

	// --- MAP01's leaning BLUE and GREEN (the true MAP01, NOW) and the lookups by colour, every tic ----------------------
	// Leaning where they were, in no frame and in no hand, no old self of either; AjarHandler.DoorOf (the first door of a
	// colour in the thinkers' order: the order the things were spawned, the town's made first) finds the town's.
	bool OldOf(AjarDoor of)
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld() && d.oldOf == of) return true;
		return false;
	}
	bool Leaning(AjarDoor d, Vector3 at) { return d && !d.frame && !d.carried && h.carried != d && d.pos == at && !d.bInvisible; }
	void WatchMap01Doors()
	{
		if (!h || !blue) return;
		string why = "";
		if (!Leaning(map01Blue, map01BlueAt)) why = why .. " MAP01's BLUE moved";
		if (!Leaning(map01Green, map01GreenAt)) why = why .. " MAP01's GREEN moved";
		if ((map01Blue && OldOf(map01Blue)) || (map01Green && OldOf(map01Green))) why = why .. " an old self of MAP01's";
		if (why != "") { map01Bad++; if (map01BadWhy == "") map01BadWhy = String.Format("at tic %d:%s", tic, why); }
		if (h.DoorOf(2) != blue || h.DoorOf(4) != yellow || h.DoorOf(6) != pink)
		{
			lookupBad++;
			if (map01BadWhy == "") map01BadWhy = String.Format("at tic %d: DoorOf found another door", tic);
		}
	}
	int CountColour(int c)
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		int n = 0;
		while (d = AjarDoor(di.Next())) if (!d.IsOld() && d.args[1] == c) n++;
		return n;
	}

	// --- 1: the start ---------------------------------------------------------------------------------------------
	void Start(Actor mo)
	{
		if (step == 0 && T() == 1)
		{
			let w = th.when;
			Check("fourTimes", w.Has(AjarThen.T_NOW) && w.Has(AjarThen.T_THEN) && w.Has(AjarThen.T_BEFORE) && w.Has(AjarThen.T_AFTER) && w.AfterOpen() && w.OldDoors(),
				String.Format("args %d %d %d %d %d", w.args[0], w.args[1], w.args[2], w.args[3], w.args[4]));
			Check("timeBySpot", w.TimeOf((2200, -2900)) == AjarThen.T_NOW && w.TimeOf((2200, 900)) == AjarThen.T_NOW && w.TimeOf((2200, -2900 + OFF)) == AjarThen.T_THEN
				&& w.TimeOf((2200, 900 + 2 * OFF)) == AjarThen.T_BEFORE && w.TimeOf((2200, 900 + AY)) == AjarThen.T_AFTER && w.TimeOf((2200, -2900 + AY)) == AjarThen.T_AFTER,
				String.Format("%s %s %s %s", TN(w.TimeOf((2200, -2900))), TN(w.TimeOf((2200, -2900 + OFF))), TN(w.TimeOf((2200, 900 + 2 * OFF))), TN(w.TimeOf((2200, -2900 + AY)))));
			// where he stands: AFTER, in the shelter before its brass door, facing the square; a shotgun and two boxes by him
			int guns = 0, boxes = 0;
			let ii = ThinkerIterator.Create("Inventory");
			Inventory it;
			while (it = Inventory(ii.Next()))
			{
				if (it.owner || it.Distance2D(mo) > 128) continue;
				if (it is "Shotgun") guns++;
				else if (it is "ShellBox") boxes++;
			}
			Check("startAtTheShelterAfter", InPlace(mo, 0, AjarThen.T_AFTER) && abs(mo.pos.x - 2496) < 1 && abs(mo.pos.y - (536 + AY)) < 1 && abs(mo.angle - 180) < 1
				&& guns == 1 && boxes == 2, String.Format("%s facing %.0f; shotguns %d, shell boxes %d", Where(mo), mo.angle, guns, boxes));
			Check("doorsAtStart", blue && yellow && pink && blue.frame == F(105) && yellow.frame == F(126) && pink.frame == F(147) && Linked(105, 202) && Linked(126, 224) && Linked(147, 246),
				String.Format("BLUE %d YELLOW %d PINK %d", blue && blue.frame ? blue.frame.args[0] : 0, yellow && yellow.frame ? yellow.frame.args[0] : 0, pink && pink.frame ? pink.frame.args[0] : 0));
			// the old selves: BLUE hung NOW: AFTER; YELLOW hung THEN: NOW, AFTER; PINK hung BEFORE: THEN, NOW, AFTER
			Check("oldSelvesOpen", OldIn(165, blue, 40, 262) && OldIn(106, yellow, 40, 204) && OldIn(166, yellow, 80, 264) && OldIn(127, pink, 10, 226) && OldIn(107, pink, 50, 206)
				&& OldIn(167, pink, 90, 266), String.Format("%s; %s; %s; %s; %s; %s", Old(165), Old(106), Old(166), Old(127), Old(107), Old(167)));
			Check("noOtherOldSelves", !F(125).door && !F(145).door && !F(146).door && !F(108).door && !F(128).door && !F(168).door && !F(169).door && !F(170).door,
				String.Format("%s; %s; %s; %s", Old(125), Old(145), Old(146), Old(168)));
			Check("oldLeavesByAge", Spr(165, 'AJQ2') && Spr(166, 'AJE4') && Spr(167, 'AJE6') && Spr(127, 'AJO6') && Spr(106, 'AJQ4') && Spr(107, 'AJQ6'),
				String.Format("165 %s, 166 %s, 167 %s, 127 %s, 106 %s, 107 %s", Sprite(165), Sprite(166), Sprite(167), Sprite(127), Sprite(106), Sprite(107)));
			// the bus's line
			Check("busLinked", Linked(151, 251) && Linked(251, 151) && Linked(152, 252) && Linked(252, 152) && Linked(153, 253) && Linked(253, 153));
			Check("busSqueezes", L(500) != null);
			// the leak AFTER
			int nf = lk.frames.Size(), after = 0;
			for (int i = 0; i < nf; i++) if (w.TimeOf(lk.frames[i].pos.xy) == AjarThen.T_AFTER) after++;
			Check("leakFramesAfter", nf == 6 && after == 6, String.Format("%d frames, %d AFTER", nf, after));
			Check("leakAllTaken", lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && lk.IsTaken(4) && lk.IsTaken(5) && lk.IsTaken(6), String.Format("taken %x sources %x", lk.taken, lk.sources));
			Check("wallsDownAfter", Gate(1) < 1 && Gate(2) < 1 && Gate(3) < 1, Gates());
			Check("wallsOpenAtOtherTimes", Gate(1, AjarThen.T_NOW) == 144 && Gate(1, AjarThen.T_THEN) == 144 && Gate(1, AjarThen.T_BEFORE) == 144
				&& Gate(2, AjarThen.T_NOW) == 512 && Gate(2, AjarThen.T_BEFORE) == 512 && Gate(3, AjarThen.T_THEN) == 512 && Gate(3, AjarThen.T_BEFORE) == 512);
			CompanyCounts();
			Check("tenantsHome", lk.tenants.Size() == 14 && Tenants(1, true) + Tenants(2, true) + Tenants(3, true) + Tenants(4, true) + Tenants(5, true) + Tenants(6, true) == 0, String.Format("%d tenants; ", lk.tenants.Size()) .. TenantsS());
			Check("stretchesLookDooms", Flat(2224, -700 + AY) ~== "FLOOR5_2" && Flat(2224, -1400 + AY) ~== "FLOOR6_2" && Flat(2224, -2400 + AY) ~== "RROCK09"
				&& Flat(2224, -1128 + AY, true) ~== "FLAT1" && Flat(2224, -1784 + AY, true) ~== "FLAT1",
				String.Format("%s %s %s; strips %s %s", Flat(2224, -700 + AY), Flat(2224, -1400 + AY), Flat(2224, -2400 + AY), Flat(2224, -1128 + AY, true), Flat(2224, -1784 + AY, true)));
			// the square keeps its floor taken: NOW's, or (with AFTER's own look, AJAR_AFTER30) one its look does not swap
			string sq = Flat(2000, 300 + AY), sqlook = SectorAt(2000, 300 + AY).GetUDMFString('user_look');
			Check("squareNeverDooms", !(sq ~== "FLOOR5_2") && (sq ~== Flat(2000, 300) || sqlook.IndexOf(sq.MakeUpper() .. "=") < 0), sq .. " look '" .. sqlook .. "'");
			// the rooms' ways out BEFORE, THEN and NOW, not AFTER; the open ground BEFORE only; the breach AFTER only
			bool ways = true;
			for (int t = 0; t < 4; t++)
				ways = ways && level.IsPointInLevel((2528, -264 + Y(t), 60)) == (t != AjarThen.T_AFTER) && level.IsPointInLevel((2464, -976 + Y(t), 120)) == (t != AjarThen.T_AFTER)
					&& level.IsPointInLevel((2500, -1690 + Y(t), 200)) == (t == AjarThen.T_BEFORE) && level.IsPointInLevel((2488, -2144 + Y(t), 200)) == (t == AjarThen.T_AFTER || t == AjarThen.T_BEFORE);
			// (BEFORE the point is the safe deposit's building site, open to the sky: tools/site30.py, its ground at -32)
			Check("waysOutEarlierOpenGroundBeforeBreachAfter", ways && FloorAt((2528, -264)) == 48 && FloorAt((2580, -1616 + 2 * OFF)) == 144
				&& FloorAt((2488, -2144 + 2 * OFF)) == -32);
			// the end: its doors, its places, the breach open, no flood
			let lp = AjarLoop.Get();
			let fl = AjarFlood(EventHandler.Find("AjarFlood"));
			AjarDoor red = h.DoorOf(1);
			AjarDoor green = F(113) ? F(113).door : null;
			Check("endRedInOldCellOntoTheOldHall", red && CountColour(1) == 1 && red.frame == F(111) && red.args[0] == 261 && Linked(111, 261) && Linked(261, 111),
				red ? String.Format("RED in %d onto %d", red.frame ? red.frame.args[0] : 0, red.args[0]) : "no RED");
			Check("endGreenOldIn113OntoTheVault", green && green.IsOld() && green.oldColour == 3 && green.oldYears == 40 && Linked(113, 263) && Linked(263, 113), Old(113));
			Check("endPlaces", lp && lp.placed && lp.bLine && lp.breachSec && lp.slams.Size() == 3 && !lp.seized && lp.breachSec.CenterFloor() == 160 && lp.breachSec.CenterCeiling() == 224
				&& abs(lp.oldHallO.x - 2688) < 1 && abs(lp.oldHallO.y - (-2880 + AY)) < 1 && abs(lp.trueO.x) < 1 && abs(lp.trueO.y) < 1,
				lp ? String.Format("old hall (%.0f,%.0f), true cell (%.0f,%.0f), %d spots, breach %.0f..%.0f", lp.oldHallO.x, lp.oldHallO.y, lp.trueO.x, lp.trueO.y, lp.slams.Size(),
				lp.breachSec ? lp.breachSec.CenterFloor() : -1, lp.breachSec ? lp.breachSec.CenterCeiling() : -1) : "no AjarLoop");
			Check("endPassageThroughTheFront", FloorAt((2496, -2144 + AY)) == 160 && CZ(2496, -2144 + AY) == 256 && !level.IsPointInLevel((2496, -2144, 200))
				&& FloorAt((2640, -2144 + AY)) == 160 && CZ(2640, -2144 + AY) == 256, String.Format("floor %.0f ceiling %.0f; the gallery's passage %.0f %.0f",
				FloorAt((2496, -2144 + AY)), CZ(2496, -2144 + AY), FloorAt((2640, -2144 + AY)), CZ(2640, -2144 + AY)));
			// the places (task map30-places): the two joints open both ways, the places' ground there, nothing of it in the
			// town's band
			Vector2 g = TPl(2300, 1024), k = HPl(-1664, 700), lb = HPl(256, 96);
			Check("placesJointsAndGround", Linked(154, 254) && Linked(254, 154) && Linked(155, 255) && Linked(255, 155) && FloorAt(g) == 64 && FloorAt(k) == 0
				&& FloorAt(lb) == 0 && TimeOf(mo) == AjarThen.T_AFTER && th.when.TimeOf(g) == AjarThen.T_AFTER && th.when.TimeOf(k) == AjarThen.T_AFTER,
				String.Format("green room %.0f, kitchen %.0f, lobby %.0f", FloorAt(g), FloorAt(k), FloorAt(lb)));
			Check("endNoFloodYet", fl && fl.placed && !fl.on && fl.redFar == 261 && fl.greenFar == 263, fl ? fl.Settings() : "no flood");
			// two doors of a colour: MAP01's BLUE and GREEN lean, no YELLOW of MAP01's (the pit's frame empty), the lookups find the town's
			Check("map01BlueAndGreenLean", Leaning(map01Blue, map01BlueAt) && Leaning(map01Green, map01GreenAt) && map01Blue.args[0] == 2696 && map01Green.args[0] == 0
				&& abs(map01Blue.pos.x - 1266) < 1 && abs(map01Blue.pos.y - 128) < 1 && abs(map01Green.pos.x - 754) < 1 && abs(map01Green.pos.y - 700) < 1,
				String.Format("BLUE (%.0f,%.0f) onto %d, GREEN (%.0f,%.0f) onto %d", map01Blue ? map01Blue.pos.x : 0, map01Blue ? map01Blue.pos.y : 0, map01Blue ? map01Blue.args[0] : -1,
				map01Green ? map01Green.pos.x : 0, map01Green ? map01Green.pos.y : 0, map01Green ? map01Green.args[0] : -1));
			Check("map01NoYellow", CountColour(4) == 1 && F(103) && !F(103).door && Shut(103) && L(2698) != null && L(2696) != null && L(212) == null && L(214) == null,
				String.Format("YELLOWs %d; %s", CountColour(4), Old(103)));
			Check("twoBluesOneLookup", CountColour(2) == 2 && CountColour(3) == 1 && h.DoorOf(2) == blue && h.DoorOf(4) == yellow && h.DoorOf(6) == pink && !OldOf(map01Blue) && !OldOf(map01Green),
				String.Format("BLUEs %d, GREENs %d (and the old one in 113)", CountColour(2), CountColour(3)));
			Next();
		}
		else if (step == 1 && T() == 40)
		{
			// the town plan's lamps (task map30-route-board; until then the route board's 1..3): the lines of a, b and c at each time
			Check("planLampsAfter", Lamp(765) ~== "AJRV2" && Lamp(766) ~== "AJRW4" && Lamp(767) ~== "AJRY6", Lamp(765) .. " " .. Lamp(766) .. " " .. Lamp(767));
			Check("planLampsNow", Lamp(705) ~== "AJRV2" && Lamp(706) ~== "AJRW4" && Lamp(707) ~== "AJRY6", Lamp(705) .. " " .. Lamp(706) .. " " .. Lamp(707));
			Check("planLampsThen", Lamp(725) ~== "AJRR0" && Lamp(726) ~== "AJRS4" && Lamp(727) ~== "AJRT6", Lamp(725) .. " " .. Lamp(726) .. " " .. Lamp(727));
			Check("planLampsBefore", Lamp(745) ~== "AJRR0" && Lamp(746) ~== "AJRS0" && Lamp(747) ~== "AJRT6", Lamp(745) .. " " .. Lamp(746) .. " " .. Lamp(747));
			// the route board: the eight lines' as in the other maps, lit those of the bus's doors that work at each time
			Check("routeBoardAfter", Board(AjarThen.T_AFTER) ~== "AJ30AR10 AJ30AR20 AJ30AR37 AJ30AR40 AJ30AR50 AJ30AR60 AJ30AR70 AJ30AR80", Board(AjarThen.T_AFTER));
			Check("routeBoardNow", Board(AjarThen.T_NOW) ~== "AJR10 AJR20 AJR37 AJR47 AJR50 AJR60 AJR70 AJR80", Board(AjarThen.T_NOW));
			Check("routeBoardThen", Board(AjarThen.T_THEN) ~== "AJR10 AJR20 AJR30 AJR47 AJR57 AJR60 AJR70 AJR80", Board(AjarThen.T_THEN));
			Check("routeBoardBefore", Board(AjarThen.T_BEFORE) ~== "AJR10 AJR20 AJR30 AJR40 AJR57 AJR60 AJR70 AJR80", Board(AjarThen.T_BEFORE));
			Done();
			Next();
		}
	}

	// --- 2: the walk ----------------------------------------------------------------------------------------------
	// the bus: through squeeze and doorway at x, from time t to time u (out of the other end's squeeze, onto the strip)
	void Bus(Actor mo, double x, int t, int u, string what)
	{
		if (T() == 0)
		{
			if (x == 2368) Go(x - 72, 668 + Y(t));     // door 3: round the lamp 80 before it (MAP22's (192, -80))
			Go(x, x == 2368 ? 668 + Y(t) : 640 + Y(t));
			return;
		}
		if (T() > 0 && Arrived() && !fwd) { Through(mo, x, 680 + Y(t), 90); return; }
		Upto(TimeOf(mo) == u && mo.pos.y - Y(u) < 690, 600, what, Where(mo));
	}
	// from the square through the gateway into the forecourt (time t)
	// (task square-30: the square's two benches stand at x 1984..2112 and 2240..2368, y 304..336, MAP22's: the walks
	// pass between them, x 2176, and stop short of them, y 280; on the forecourt the walks pass x 2150, between its
	// two lamps, where its bench facing the gate (x 2232..2344, y -176..-144, gone 2026-12-16) stood east of them)
	void ToStreet(int t)
	{
		Go(2176, 420 + Y(t)); Go(2176, 200 + Y(t)); Go(2288, 20 + Y(t)); Go(2150, -60 + Y(t)); Go(2150, -230 + Y(t));
		Go(2240, -230 + Y(t));
	}
	void ToSquare(int t)
	{
		Go(2150, -230 + Y(t)); Go(2150, -60 + Y(t)); Go(2288, 20 + Y(t)); Go(2176, 280 + Y(t));
	}
	// from the street into the picture house by its front, the foyer, the south passage, the auditorium's side aisle to
	// before b (on its south wall); and back out to the street
	void ToB(int t)
	{
		double y = Y(t);
		Go(2224, -3344 + y); Go(2100, -3344 + y); Go(1930, -3344 + y); Go(1930, -3504 + y); Go(1780, -3504 + y); Go(1640, -3504 + y);
		Go(1600, -3536 + y); Go(1216, -3528 + y);
	}
	void FromB(int t)
	{
		double y = Y(t);
		Go(1600, -3536 + y); Go(1640, -3504 + y); Go(1780, -3504 + y); Go(1930, -3504 + y); Go(1930, -3344 + y); Go(2100, -3344 + y); Go(2224, -3344 + y);
	}
	// from the street into the market by its north gateway, along the middle aisle and down the clock's to before c (on
	// the east wall); and back out to the street
	void ToC(int t)
	{
		double y = Y(t);
		Go(2240, -3296 + y); Go(2380, -3296 + y); Go(2600, -3312 + y); Go(3150, -3312 + y); Go(3150, -3424 + y);
	}
	void FromC(int t)
	{
		double y = Y(t);
		Go(3150, -3312 + y); Go(2600, -3312 + y); Go(2380, -3296 + y); Go(2240, -3296 + y);
	}
	void Walk(Actor mo)
	{
		if (theatreOnly && step == 26)
		{
			if (!finished) { Done(); AjarFoughtWalk.Get().Finish(PlayerPawn(mo), "the theatre walked"); }
			return;
		}
		switch (step)
		{
		case 0: Bus(mo, 2112, AjarThen.T_AFTER, AjarThen.T_NOW, "busAfterToNow"); break;
		case 1:     // 1. BLUE down, NOW, in a
			if (T() == 0) { Go(1952, 400); Go(1952, 300); Go(1952, 140); }   // (west of the square's west bench)
			else if (Arrived() && T() < 1000) { Front(mo, 105); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("blueTaken", h.carried == blue && !blue.frame && !F(165).door && Shut(165), h.said);
				Check("blueTakenFreesR1", !lk.IsTaken(1) && lk.IsTaken(2) && lk.IsTaken(3) && Gate(1) > 127 && Gate(2) < 1 && Tenants(1, true) == 3, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 2:     // through the gateway, down the street into the picture house to b, through YELLOW's old self (forty years) into X2
			if (T() == 0) { ToStreet(AjarThen.T_NOW); ToB(AjarThen.T_NOW); }
			else if (Arrived() && !fwd) { Front(mo, 106, 30); Keys(WALKKEY); }
			if (T() > 0) Upto(InPlace(mo, 5, AjarThen.T_NOW) && mo.pos.x > 2580, 2500, "throughYellowOldSelfNowIntoX2", Where(mo));
			break;
		case 3:     // the chain: down into X1, before h1
			if (T() == 0) { Go(2600, -880); Go(2688, -800); Go(2688, -700); Go(2688, -220); Go(2740, -128); }
			else Upto(Arrived() && InPlace(mo, 4, AjarThen.T_NOW), 800, "dropIntoX1", Where(mo));
			break;
		case 4:     // 2. BLUE into h1, NOW
			if (T() == 0) { Front(mo, 108); PressUse(mo); }
			else
			{
				Check("blueHome", blue.frame == F(108) && !h.carried && Linked(108, 202) && OldIn(168, blue, 40, 262), h.said .. "; " .. Old(168));
				Check("blueHomeR1StaysFree", !lk.IsTaken(1) && Gate(1) > 127, Gates());
				Next();
			}
			break;
		case 5:     // out of X1 into the hall, the street, back to the square
			if (T() == 0) { Go(2528, -200); Go(2528, -320); Go(2380, -320); Go(2288, -320); ToSquare(AjarThen.T_NOW); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_NOW), 1200, "outOfX1ToTheSquare", Where(mo));
			break;
		case 6: Bus(mo, 2240, AjarThen.T_NOW, AjarThen.T_THEN, "busNowToThen"); break;
		case 7:     // 3. YELLOW down, THEN, in b
			if (T() == 0) { ToStreet(AjarThen.T_THEN); ToB(AjarThen.T_THEN); }
			else if (Arrived() && T() < 1000) { Front(mo, 126); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("yellowTaken", h.carried == yellow && !yellow.frame && !F(106).door && !F(166).door && Shut(166) && Shut(106), h.said);
				Check("yellowTakenFreesR2", !lk.IsTaken(1) && !lk.IsTaken(2) && lk.IsTaken(3) && Gate(2) > 511 && Gate(3) < 1 && Tenants(2, true) == 2, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 8:     // out of the picture house, across the street into the market to c, through PINK's old self (ten years) into X3
			if (T() == 0) { FromB(AjarThen.T_THEN); ToC(AjarThen.T_THEN); }
			else if (Arrived() && !fwd) { Front(mo, 127, 30); Keys(WALKKEY); }
			if (T() > 0) Upto(InPlace(mo, 6, AjarThen.T_THEN) && mo.pos.y - OFF > -1740, 2000, "throughPinkOldSelfThenIntoX3", Where(mo));
			break;
		case 9:     // the chain: down into X2, before h2
			if (T() == 0) { Go(2816, -1700 + OFF); Go(2816, -1420 + OFF); Go(2816, -980 + OFF); Go(2780, -880 + OFF); }
			else Upto(Arrived() && InPlace(mo, 5, AjarThen.T_THEN), 800, "dropIntoX2", Where(mo));
			break;
		case 10:    // 4. YELLOW into h2, THEN
			if (T() == 0) { Front(mo, 129); PressUse(mo); }
			else
			{
				Check("yellowHome", yellow.frame == F(129) && !h.carried && Linked(129, 224) && OldIn(109, yellow, 40, 204) && OldIn(169, yellow, 80, 264), h.said .. "; " .. Old(109) .. "; " .. Old(169));
				Next();
			}
			break;
		case 11:    // out of X2 by its passage onto the pavement, back to the square
			if (T() == 0) { Go(2560, -976 + OFF); Go(2380, -976 + OFF); Go(2288, -976 + OFF); ToSquare(AjarThen.T_THEN); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_THEN), 1200, "outOfX2ToTheSquare", Where(mo));
			break;
		case 12: Bus(mo, 2368, AjarThen.T_THEN, AjarThen.T_BEFORE, "busThenToBefore"); break;
		case 13:    // 5. PINK down, BEFORE, in c
			if (T() == 0) { ToStreet(AjarThen.T_BEFORE); ToC(AjarThen.T_BEFORE); }
			else if (Arrived() && T() < 1000) { Front(mo, 147); PressUse(mo); stepTic = tic - 1000; }
			else if (T() == 1001)
			{
				Check("pinkTaken", h.carried == pink && !pink.frame && !F(127).door && !F(107).door && !F(167).door && Shut(167), h.said);
				Check("pinkTakenFreesR3", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3) && Gate(3) > 511 && Tenants(3, true) == 2, Gates() .. "; " .. TenantsS());
				Next();
			}
			break;
		case 14:    // out of the market, up the street, up the open ground into X3, before h3
			if (T() == 0) { FromC(AjarThen.T_BEFORE); Go(2240, -1616 + 2 * OFF); Go(2380, -1616 + 2 * OFF); Go(2640, -1616 + 2 * OFF); Go(2720, -1520 + 2 * OFF); }
			else Upto(Arrived() && InPlace(mo, 6, AjarThen.T_BEFORE), 2000, "upTheOpenGround", Where(mo));
			break;
		case 15:    // 6. PINK into h3, BEFORE
			if (T() == 0) { Front(mo, 150); PressUse(mo); }
			else
			{
				Check("pinkHome", pink.frame == F(150) && !h.carried && Linked(150, 246) && OldIn(130, pink, 10, 226) && OldIn(110, pink, 50, 206) && OldIn(170, pink, 90, 266),
					h.said .. "; " .. Old(130) .. "; " .. Old(110) .. "; " .. Old(170));
				Next();
			}
			break;
		case 16:    // down the open ground, back to the square
			if (T() == 0) { Go(2640, -1616 + 2 * OFF); Go(2380, -1616 + 2 * OFF); Go(2240, -1616 + 2 * OFF); Go(2240, -300 + 2 * OFF); ToSquare(AjarThen.T_BEFORE); }
			else Upto(Arrived() && InPlace(mo, 0, AjarThen.T_BEFORE), 1200, "downTheOpenGround", Where(mo));
			break;
		case 17: Bus(mo, 2368, AjarThen.T_BEFORE, AjarThen.T_THEN, "busBeforeToThen"); break;
		case 18: Bus(mo, 2240, AjarThen.T_THEN, AjarThen.T_NOW, "busThenToNow"); break;
		case 19: Bus(mo, 2112, AjarThen.T_NOW, AjarThen.T_AFTER, "busNowToAfter"); break;
		case 20:    // AFTER: the street free, along it to the safe deposit's steps and up them
			if (T() == 0)
			{
				Check("streetFreeAfter", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3) && Gate(1) > 127 && Gate(2) > 511 && Gate(3) > 511, Gates());
				ToStreet(AjarThen.T_AFTER); Go(2240, -2500 + AY); Go(2440, -2500 + AY); Go(2440, -2144 + AY);
			}
			else Upto(Arrived() && InPlace(mo, 3, AjarThen.T_AFTER) && mo.pos.z > 159, 2000, "upTheStepsAfter", Where(mo));
			break;
		// AFTER, the places (task map30-places; tools/places30.py): the breach's passage, joint 1, tunnel 1, the
		// theatre from behind, tunnel 2, the hotel, tunnel 3, joint 2, the gallery's passage
		case 21:    // east through the breach's passage and joint 1 (154/254) into tunnel 1
			if (T() == 0) { Pose(mo, 2440, -2144 + AY, 0); Keys(WALKKEY); }
			else if (mo.pos.x < 0 || T() > 300)
			{
				Keys();
				Check("throughJoint1IntoTunnel1", InT(mo, 2128, 1440, 2256, 1504) && abs(mo.pos.z - 160) < 1 && TimeOf(mo) == AjarThen.T_AFTER && !h.carried, WhereP(mo));
				Next();
			}
			break;
		case 22:    // through its squeeze, down its steps into the green room
			if (T() == 0) { GoT(2352, 1472); GoT(2352, 1250); GoT(2352, 1100); }
			else Upto(Arrived() && InT(mo, 2128, 896, 2384, 1152) && abs(mo.pos.z - 64) < 1, 900, "downTunnel1IntoTheGreenRoom", WhereP(mo));
			break;
		case 23:    // the corridor, the wings, onto the stage (no save there since 2026-12-20)
			if (T() == 0) { GoT(2200, 1024); GoT(2060, 1024); GoT(1632, 1024); GoT(1632, 928); GoT(1632, 820); }
			else Upto(Arrived() && InT(mo, 1424, 640, 1792, 896) && abs(mo.pos.z - 64) < 1, 900, "ontoTheStage", WhereP(mo));
			break;
		case 24:    // across the stage, down the heap into the stalls
			if (T() == 0) { GoT(1632, 500); GoT(1250, 208); GoT(1128, 208); GoT(1080, 208); GoT(1032, 208); GoT(984, 208); GoT(940, 208); if (fought) GoT(904, 208); }     // (short of the seats at x 832..880: he slides on; stopped on the heap by a fight he
				// comes slowly and does not: at x 940 he stood with his edge on its last tread, 16 high, so on until he is off it)
			else Upto(Arrived() && InT(mo, 0, 0, 960, 896) && abs(mo.pos.z) < 1, 900, "downTheHeapIntoTheStalls", WhereP(mo));
			break;
		case 25:    // along the cross aisle and the side aisle, the stalls' way into the foyer
			if (T() == 0) { GoT(930, 448); GoT(128, 448); GoT(128, 960); GoT(128, 1150); }
			else Upto(Arrived() && InT(mo, -640, 1024, 240, 1680) && abs(mo.pos.z) < 1, 1200, "throughTheStallsIntoTheFoyer", WhereP(mo));
			break;
		case 26:    // tunnel 2 from the foyer's north wall to the hotel's front doors, into the lobby
			if (T() == 0) { GoT(176, 1500); GoT(176, 1700); GoT(176, 1808); GoT(-150, 1808); }
			else Upto(Arrived() && InH(mo, 0, 0, 512, 448) && abs(mo.pos.z) < 1, 900, "tunnel2IntoTheLobby", WhereP(mo));
			break;
		case 27:    // the lobby, the hall west past the six rooms, the dining room
			if (T() == 0) { GoH(300, 224); GoH(-100, 224); GoH(-1300, 224); GoH(-1500, 224); GoH(-1500, 470); }
			else Upto(Arrived() && InH(mo, -1920, -64, -1408, 512), 1500, "throughTheHallIntoTheDiningRoom", WhereP(mo));
			break;
		case 28:    // the kitchen, by its door (torn off)
			if (T() == 0) { GoH(-1664, 470); GoH(-1664, 600); GoH(-1664, 830); }
			else Upto(Arrived() && InH(mo, -1920, 528, -1408, 848), 900, "intoTheKitchen", WhereP(mo));
			break;
		case 29:    // tunnel 3 from the kitchen's north wall, up its ten steps, east through joint 2 (155/255) into the
		            // gallery's passage (stopped there)
			if (T() == 0) { GoH(-1664, 880); GoH(-1664, 1248); GoH(-1580, 1248); }
			else if (mo.pos.x > 2000 || T() > 1500)
			{
				Keys();
				Check("throughJoint2IntoTheGallerysPassage", mo.pos.x > 2608 && mo.pos.x < 2672 && abs(mo.pos.y - (-2144 + AY)) < 24 && abs(mo.pos.z - 160) < 1 && !LoopSeized(),
					WhereP(mo));
				Next();
			}
			else if (Arrived() && !fwd) { mo.angle = 0; Keys(WALKKEY); }
			break;
		case 30:    // in the gallery's passage: the end's walk takes over (looptest.zs, LoopTest.TakeOver)
			if (T() == 0)
			{
				Check("map01DoorsChangeNothingInTheRound", map01Bad == 0 && lookupBad == 0 && !OldOf(map01Blue) && !OldOf(map01Green),
					String.Format("%d tics; lookups %d tics; %s", map01Bad, lookupBad, map01BadWhy));
				Check("theEndTakesOver", lt != null && !lt.onMap30 && AjarLoop.Get() && !AjarLoop.Get().seized, Where(mo));
				if (lt) lt.TakeOver();
				handedAt = tic;
				Next();
			}
			break;
		case WALK_END:  // the end's walk, to THE END and the level left (WorldUnloaded); 3600 tics at most (3000 until the
		                // night room was made 6400 long, 2026-12-13: its walk is 600 tics longer)
			if (T() == 3600) Check("theEndReached", false, Where(mo) .. (lt ? String.Format(", the end's walk at its step %d", lt.st) : ""));
			break;
		}
	}
	const WALK_END = 31;
	bool fought;                    // mode 47: the walk fought
	bool theatreOnly;               // mode 48: its steps 22 to 25
	// what the whole walk brings to tunnel 1 (as a full run had it): every gun but the launcher, no shells,
	// some bullets, no armour, health 43
	void TheatreArms(PlayerPawn mo)
	{
		static const class<Inventory> ARMS[] = { "Shotgun", "SuperShotgun", "Chaingun" };
		for (int i = 0; i < 3; i++) mo.GiveInventory(ARMS[i], 1);
		mo.SetInventory("Shell", 0);
		mo.SetInventory("Clip", 20);
		mo.health = mo.player.health = 43;
	}
	string FoughtPlace(Actor mo)
	{
		static const string leg[] = { "the stop AFTER, to the bus", "the square NOW, to frame a", "the street NOW and the picture house, to b", "X2 NOW", "X1 NOW", "X1 NOW and the street back", "the square NOW, the bus",
			"the street THEN and the picture house, to b", "the street THEN and the market, to c", "X3 and X2 THEN", "X2 THEN", "X2 THEN and the street back", "the square THEN, the bus", "the street BEFORE and the market, to c",
			"the market BEFORE and the open ground", "X3 BEFORE", "the street BEFORE, back", "the bus BEFORE", "the bus THEN", "the bus NOW", "the street AFTER, to the steps", "the breach's passage", "tunnel 1", "the theatre's corridor", "the stage and the stalls",
			"the stalls and the foyer", "tunnel 2", "the hotel's hall", "the dining room and the kitchen", "tunnel 3", "the gallery's passage" };
		return String.Format("%d %s [%s]", step, step < 31 ? leg[step] : "the end", TN(TimeOf(mo)));
	}
	// the part of the map he is in, for the table's comparison of the runs
	string FoughtArea(Actor mo)
	{
		int t = TimeOf(mo);
		double x = mo.pos.x, y = mo.pos.y - Y(t);
		string w = TN(t) .. ", ";
		if (InT(mo, 1424, 640, 3000, 1600)) return w .. "the theatre's corridor and wings";
		if (InT(mo, 0, -300, 1792, 960)) return w .. "the theatre's stage and stalls";
		if (InT(mo, -1000, 960, 1424, 1900) || InH(mo, 0, -200, 2300, 1400)) return w .. "the foyer, tunnel 2 and the lobby";
		if (InH(mo, -1408, -200, 0, 1400)) return w .. "the hotel's hall";
		if (InH(mo, -2100, -200, -1408, 1400)) return w .. "the hotel's dining room and kitchen";
		for (int p = 4; p < 7; p++) if (InPlace(mo, p, t)) return w .. String.Format("X%d", p - 3);
		if (t == AjarThen.T_AFTER && x > 2496 && y < -230) return w .. "the breach's and the gallery's passage";
		if (y > -230) return w .. "the square and its gateway";
		if (x > 2380 && y < -3000) return w .. "the market";
		if (x < 1660 && y < -3000) return w .. "the picture house's auditorium";
		if (x < 2060 && y < -3000) return w .. "the picture house's front and foyer";
		return w .. (y > -2000 ? "the High Street north of y -2000" : "the street before the picture house");
	}
	bool LoopSeized() { let lp = AjarLoop.Get(); return lp && lp.seized; }

	// --- the places AFTER (task map30-places; tools/places30.py): MAP03's coordinates (the theatre) and MAP02's (the
	// hotel) to the map's. The theatre's (0, 0) at (-2560, -11008), the hotel's at (-3136, -9280).
	static Vector2 TPl(double x, double y) { return (x - 2560, y - 11008); }
	static Vector2 HPl(double x, double y) { return (x - 3136, y - 9280); }
	void GoT(double x, double y) { Vector2 p = TPl(x, y); Go(p.x, p.y); }
	void GoH(double x, double y) { Vector2 p = HPl(x, y); Go(p.x, p.y); }
	void PoseT(Actor mo, double x, double y, double ang, double pitch = 0) { Vector2 p = TPl(x, y); Pose(mo, p.x, p.y, ang, pitch); }
	void PoseH(Actor mo, double x, double y, double ang, double pitch = 0) { Vector2 p = HPl(x, y); Pose(mo, p.x, p.y, ang, pitch); }
	bool InT(Actor a, double x1, double y1, double x2, double y2) { if (!a) return false; Vector2 q = a.pos.xy - TPl(0, 0); return q.x > x1 && q.x < x2 && q.y > y1 && q.y < y2; }
	bool InH(Actor a, double x1, double y1, double x2, double y2) { if (!a) return false; Vector2 q = a.pos.xy - HPl(0, 0); return q.x > x1 && q.x < x2 && q.y > y1 && q.y < y2; }
	// where: in the theatre's or the hotel's own coordinates when it is there
	string WhereP(Actor a)
	{
		if (!a) return "none";
		Vector2 t = a.pos.xy - TPl(0, 0), o = a.pos.xy - HPl(0, 0);
		if (InT(a, -1000, -300, 2500, 1690)) return String.Format("theatre (%.0f,%.0f,%.0f)", t.x, t.y, a.pos.z);
		if (InT(a, 2000, 1150, 2500, 1600)) return String.Format("tunnel 1 (%.0f,%.0f,%.0f)", t.x, t.y, a.pos.z);
		if (InT(a, -100, 1690, 300, 1900)) return String.Format("tunnel 2 (%.0f,%.0f,%.0f)", t.x, t.y, a.pos.z);
		if (InH(a, -2000, -200, 2300, 1400)) return String.Format("hotel (%.0f,%.0f,%.0f)", o.x, o.y, a.pos.z);
		return Where(a);
	}

	// --- 3: refusals ----------------------------------------------------------------------------------------------
	void Refusals(Actor mo)
	{
		switch (step)
		{
		case 0:     // an old self AFTER standing open: rusted, with its years once in a while
			if (T() == 0) { h.oldSaidAt = 0; Front(mo, 166); PressUse(mo); }
			else if (T() == 1)
			{
				Check("rustedEightyYears", h.said == "Rusted to its frame. Eighty years." && F(166).door && F(166).door.IsOld(), h.said);
				PressUse(mo);
			}
			else if (T() == 2)
			{
				Check("rustedQuietBetween", h.said == "Rusted to its frame." && F(166).door, h.said);
				h.oldSaidAt = 0; Front(mo, 165); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("rustedFortyYears", h.said == "Rusted to its frame. Forty years.", h.said);
				h.oldSaidAt = 0; Front(mo, 167); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("rustedNinetyYears", h.said == "Rusted to its frame. Ninety years.", h.said);
				h.oldSaidAt = 0; Front(mo, 106); PressUse(mo);
			}
			else if (T() == 5)
			{
				Check("rustedNowAsEver", h.said == "Rusted to its frame." && F(106).door.IsOld(), h.said);
				h.oldSaidAt = 0; Front(mo, 127); PressUse(mo);
			}
			else if (T() == 6)
			{
				Check("rustedThenAsEver", h.said == "Rusted to its frame." && F(127).door.IsOld(), h.said);
				h.said = ""; Pose(mo, 2496, 540 + OFF, 270); PressUse(mo);      // the shelter's brass door THEN answers as MAP22's
			}
			else if (T() == 7)
			{
				Check("brassDoorAnswersThen", h.said == "" && BrassTried(3441) == 1, String.Format("said '%s'; the lock's words said %d times", h.said, BrassTried(3441)));
				Next();
			}
			break;
		case 1:     // YELLOW in hand (down THEN): a later time's door keeps it out of a THEN and BEFORE; h1 refuses it
			if (T() == 0) { Front(mo, 126); PressUse(mo); }
			else if (T() == 1) { Check("yellowInHand", h.carried == yellow, h.said); Front(mo, 125); PressUse(mo); }
			else if (T() == 2)
			{
				Check("laterDoorBlocksThen", h.carried == yellow && !F(125).door && h.said.IndexOf("at a later time") >= 0, h.said);
				Front(mo, 145); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("laterDoorBlocksBefore", h.carried == yellow && !F(145).door && h.said.IndexOf("at a later time") >= 0, h.said);
				Front(mo, 108); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("h1RefusesYellow", h.carried == yellow && !F(108).door && h.said.IndexOf("and no other") >= 0 && h.said.IndexOf("takes the BLUE door") >= 0, h.said);
				Through(mo, 2240, 680 + OFF, 90);
			}
			else if (T() == 60)
			{
				Check("squeezeStopsYellow", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y - OFF < 760 && h.carried == yellow, Where(mo));
				Through(mo, 2368, 680 + OFF, 90);
			}
			else if (T() == 120)
			{
				Check("squeezeStopsYellowBus3", TimeOf(mo) == AjarThen.T_THEN && mo.pos.y - OFF < 760 && h.carried == yellow, Where(mo));
				Front(mo, 126); PressUse(mo);          // YELLOW back
			}
			else if (T() == 121) { Check("yellowBack", yellow.frame == F(126) && OldIn(166, yellow, 80, 264), h.said); Next(); }
			break;
		case 2:     // PINK in hand (down BEFORE): h2 refuses it, the squeeze stops it
			if (T() == 0) { Front(mo, 147); PressUse(mo); }
			else if (T() == 1) { Check("pinkInHand", h.carried == pink, h.said); Front(mo, 109); PressUse(mo); }
			else if (T() == 2)
			{
				Check("h2RefusesPink", h.carried == pink && !F(109).door && h.said.IndexOf("and no other") >= 0 && h.said.IndexOf("takes the YELLOW door") >= 0, h.said);
				Front(mo, 149); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("h2BeforeRefusesPink", h.carried == pink && !F(149).door && h.said.IndexOf("and no other") >= 0 && h.said.IndexOf("takes the YELLOW door") >= 0, h.said);
				Through(mo, 2368, 680 + 2 * OFF, 90);
			}
			else if (T() == 60)
			{
				Check("squeezeStopsPink", TimeOf(mo) == AjarThen.T_BEFORE && mo.pos.y - 2 * OFF < 760 && h.carried == pink, Where(mo));
				Front(mo, 147); PressUse(mo);
			}
			else if (T() == 61) { Check("pinkBack", pink.frame == F(147) && OldIn(167, pink, 90, 266), h.said); Next(); }
			break;
		case 3:     // BLUE in hand (down NOW): the bus's squeeze stops it too
			if (T() == 0) { Front(mo, 105); PressUse(mo); }
			else if (T() == 1) { Check("blueInHand", h.carried == blue, h.said); Through(mo, 2112, 680, 90); }
			else if (T() == 60)
			{
				Check("squeezeStopsBlue", TimeOf(mo) == AjarThen.T_NOW && mo.pos.y < 760 && h.carried == blue, Where(mo));
				Front(mo, 105); PressUse(mo);
			}
			else if (T() == 61) { Check("blueBack", blue.frame == F(105) && OldIn(165, blue, 40, 262) && lk.IsTaken(1), h.said); Next(); }
			break;
		case 4:     // AFTER with R1 and R2 free and R3 taken (BLUE and YELLOW home by script): Doom's wall across the lane and
			// across the street holds him north of y -1776
			if (T() == 0)
			{
				UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129);
			}
			else if (T() == 2)
			{
				Check("r2FreeR3Taken", !lk.IsTaken(1) && !lk.IsTaken(2) && lk.IsTaken(3) && Gate(2) > 511 && Gate(3) < 1 && CZ(1496, -1784 + AY) < 1
					&& CZ(1496, -1700 + AY) > 127, Gates() .. String.Format("; the lane's strip %.0f, the lane %.0f", CZ(1496, -1784 + AY), CZ(1496, -1700 + AY)));
				Through(mo, 1496, -1700 + AY, 270);
			}
			else if (T() == 72)
			{
				Check("r3TakenHoldsTheLane", TimeOf(mo) == AjarThen.T_AFTER && mo.pos.y - AY > -1776, Where(mo));
				Through(mo, 2224, -1700 + AY, 270);
			}
			else if (T() == 142)
			{
				Check("r3TakenHoldsTheStreet", TimeOf(mo) == AjarThen.T_AFTER && mo.pos.y - AY > -1776, Where(mo));
				Done(); Next();
			}
			break;
		}
	}

	// --- 10: the south ground walked at each time (real movement): from the stop down the street to the viaduct (its
	// gates hold), into the picture house by its front, through the foyer and a passage, down the auditorium's side
	// aisle, out by the back exit (USE), up the back lane (the dock's gate holds), through the arcade, across into the
	// market by a gateway and back to the square; NOW, THEN, BEFORE, and AFTER once the three stretches are freed
	int gTime, gLeg;
	static const int GTIMES[] = { AjarThen.T_NOW, AjarThen.T_THEN, AjarThen.T_BEFORE, AjarThen.T_AFTER };
	bool Near(Actor mo, double x, double y, int t, double r = 24) { return TimeOf(mo) == t && (mo.pos.xy - (x, y + Y(t))).Length() < r; }
	void G(double x, double y) { Go(x, y + Y(GTIMES[gTime])); }
	// The gateway's fence is a body (2026-12-16; Vadim: "monsters can shoot me through the fence"): at x on either side of
	// it nothing sees or shoots through at any height under its top, and over the top both do.
	string FenceLeaks(double x, double yt)
	{
		Actor a = Actor.Spawn("MapSpot", (x, yt + 160, 0)), b = Actor.Spawn("MapSpot", (x, yt - 16, 0));
		string leaks = "";
		for (int z = 8; z <= 120; z += 16)        // (sight starts 12 over a spot's foot; the top is at 144)
		{
			a.SetZ(z);
			b.SetZ(z);
			FLineTraceData hit;
			b.LineTrace(90, 170, 0, TRF_THRUACTORS, 1, 0, 0, hit);
			if (a.CheckSight(b, SF_IGNOREVISIBILITY) || b.CheckSight(a, SF_IGNOREVISIBILITY) || hit.HitType == TRACE_HitNone) leaks.AppendFormat("%d ", z);
		}
		a.SetZ(200);
		b.SetZ(200);
		FLineTraceData over;
		b.LineTrace(90, 170, 0, TRF_THRUACTORS, 1, 0, 0, over);
		if (!b.CheckSight(a, SF_IGNOREVISIBILITY) || over.HitType != TRACE_HitNone) leaks.AppendFormat("(shut over its top) ");
		a.Destroy();
		b.Destroy();
		return leaks;
	}
	void Ground(Actor mo)
	{
		if (gTime >= 4) return;
		int t = GTIMES[gTime];
		string tn = TN(t);
		double yt = Y(t);
		switch (gLeg)
		{
		case 0:     // at the stop; AFTER first the three doors home by script (all three stretches free)
			if (T() == 0)
			{
				if (t == AjarThen.T_AFTER)
				{
					UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150);
				}
				Pose(mo, 2176, 280 + yt, 270);
			}
			else if (T() == 40)
			{
				string leaks = FenceLeaks(2080, yt) .. FenceLeaks(2144, yt) .. FenceLeaks(2192, yt);
				Check("groundFenceStopsShots" .. tn, leaks == "", leaks == "" ? "at x 2080, 2144, 2192" : leaks);
				if (t == AjarThen.T_AFTER) Check("groundAfterFree", !lk.IsTaken(1) && !lk.IsTaken(2) && !lk.IsTaken(3), Gates());
				gLeg++; Next();
			}
			break;
		case 1:     // down the whole street to the viaduct
			if (T() == 0) { ToStreet(t); G(2240, -1500); G(2240, -3000); G(2224, -3790); }
			else if (Upto(Arrived() && Near(mo, 2224, -3790, t), 2500, "groundViaduct" .. tn, Where(mo))) gLeg++;
			break;
		case 2:     // the gates under the arch hold
			if (T() == 0) Through(mo, 2224, -3800 + yt, 270);
			else if (T() == 50) { Keys(); Check("groundGatesHold" .. tn, mo.pos.y - yt > -3840 + 15, Where(mo)); gLeg++; Next(); }
			break;
		case 3:     // into the picture house by its front, the foyer
			if (T() == 0) { G(2224, -3344); G(2100, -3344); G(1930, -3344); }
			else if (Upto(Arrived() && Near(mo, 1930, -3344, t) && mo.pos.z == 48, 800, "groundFoyer" .. tn, Where(mo))) gLeg++;
			break;
		case 4:     // a passage, the back of the auditorium, down its side aisle to the back exit
			if (T() == 0) { G(1930, -3504); G(1780, -3504); G(1640, -3504); G(1600, -3536); G(1170, -3528); G(1160, -3520); }
			else if (Upto(Arrived() && Near(mo, 1160, -3520, t) && mo.pos.z == 0, 1000, "groundAuditorium" .. tn, Where(mo))) gLeg++;
			break;
		case 5:     // out by the back exit: USE opens it
			if (T() == 0) { Pose(mo, 1160, -3520 + yt, 180); PressUse(mo); }
			else if (T() == 50) G(1040, -3520);
			else if (T() > 50 && Upto(Arrived() && Near(mo, 1040, -3520, t), 300, "groundBackExit" .. tn, Where(mo))) gLeg++;
			break;
		case 6:     // up the lane to the dock's gate
			if (T() == 0) { G(1040, -3040); G(1496, -3040); G(1496, -860); }
			else if (Upto(Arrived() && Near(mo, 1496, -860, t), 1200, "groundLane" .. tn, Where(mo))) gLeg++;
			break;
		case 7:     // the dock's gate holds
			if (T() == 0) Through(mo, 1496, -860 + yt, 90);
			else if (T() == 50) { Keys(); Check("groundDockGateShut" .. tn, mo.pos.y - yt < -800 - 15, Where(mo)); gLeg++; Next(); }
			break;
		case 8:     // back down the lane, through the arcade to the street
			if (T() == 0) { G(1496, -1712); G(1600, -1712); G(1800, -1712); }
			else if (T() > 0 && Arrived() && Near(mo, 1800, -1712, t) && wx.Size() == 3) { Check("groundInTheArcade" .. tn, SectorAt(1800, -1712 + yt).CenterCeiling() <= 200 + 8, Where(mo)); G(2100, -1712); }
			else if (Upto(Arrived() && Near(mo, 2100, -1712, t), 1000, "groundArcade" .. tn, Where(mo))) gLeg++;
			break;
		case 9:     // across into the market by its north gateway
			if (T() == 0) { G(2240, -1712); G(2240, -3296); G(2380, -3296); G(2600, -3312); }
			else if (Upto(Arrived() && Near(mo, 2600, -3312, t) && mo.pos.z == 8, 1500, "groundMarket" .. tn, Where(mo))) gLeg++;
			break;
		case 10:    // and back to the square
			if (T() == 0) { G(2380, -3296); G(2240, -3296); G(2240, -200); ToSquare(t); }
			else if (Upto(Arrived() && InPlace(mo, 0, t), 2500, "groundBackToTheSquare" .. tn, Where(mo)))
			{
				gLeg = 0; gTime++;
				if (gTime >= 4) Done();
			}
			break;
		}
	}

	// --- 11: views of the south ground, the plan and the board's names (the cfg's screenshot every 70 tics) ----------
	// shot n is view n (x, y NOW's, angle, pitch, time GTIMES[VT]); from view FREED_AT on the three doors are home by script
	//   0 NOW: south half to the viaduct
	//   1 NOW: north from the viaduct
	//   2 NOW: the picture house's front from across the street
	//   3 NOW: the foyer
	//   4 NOW: the auditorium toward the screen, b in view
	//   5 NOW: frame b close
	//   6 NOW: the market's front
	//   7 NOW: the hall toward the east wall, c and the clock
	//   8 NOW: frame c close
	//   9 NOW: the arcade from its street mouth
	//  10 NOW: the lane north at the arcade's west end
	//  11 NOW: the lane south at the arcade's west end
	//  12 NOW: the dock's gate shut
	//  13 THEN: south half to the viaduct
	//  14 THEN: north from the viaduct
	//  15 THEN: the picture house's front from across the street
	//  16 THEN: the foyer
	//  17 THEN: the auditorium toward the screen, b in view
	//  18 THEN: frame b close
	//  19 THEN: the market's front
	//  20 THEN: the hall toward the east wall, c and the clock
	//  21 THEN: frame c close
	//  22 THEN: the arcade from its street mouth
	//  23 THEN: the lane north at the arcade's west end
	//  24 THEN: the lane south at the arcade's west end
	//  25 THEN: the dock's gate shut
	//  26 BEFORE: south half to the viaduct
	//  27 BEFORE: north from the viaduct
	//  28 BEFORE: the picture house's front from across the street
	//  29 BEFORE: the foyer
	//  30 BEFORE: the auditorium toward the screen, b in view
	//  31 BEFORE: frame b close
	//  32 BEFORE: the market's front
	//  33 BEFORE: the hall toward the east wall, c and the clock
	//  34 BEFORE: frame c close
	//  35 BEFORE: the arcade from its street mouth
	//  36 BEFORE: the lane north at the arcade's west end
	//  37 BEFORE: the lane south at the arcade's west end
	//  38 BEFORE: the dock's gate shut
	//  39 AFTER taken: south half to the viaduct
	//  40 AFTER taken: north from the viaduct
	//  41 AFTER taken: the picture house's front from across the street
	//  42 AFTER taken: the foyer
	//  43 AFTER taken: the auditorium toward the screen, b in view
	//  44 AFTER taken: frame b close
	//  45 AFTER taken: the market's front
	//  46 AFTER taken: the hall toward the east wall, c and the clock
	//  47 AFTER taken: frame c close
	//  48 AFTER taken: the wall across the lane from the north
	//  49 AFTER taken: the wall across the lane from the south
	//  50 AFTER taken: the arcade from its street mouth
	//  51 AFTER freed: south half to the viaduct
	//  52 AFTER freed: the picture house's front from across the street
	//  53 AFTER freed: the auditorium toward the screen, b in view
	//  54 AFTER freed: frame b close
	//  55 AFTER freed: the hall toward the east wall, c and the clock
	//  56 AFTER freed: frame c close
	//  57 AFTER freed: the lane across the strip, south
	//  58 AFTER: the plan from the start
	//  59 AFTER: the plan close
	//  60 NOW: the plan close
	//  61 THEN: the plan close
	//  62 NOW: the route board
	//  63 THEN: the route board
	static const double VX[] = { 2224, 2224, 2370, 2016, 1620, 1216, 2160, 2600, 3130, 2110, 1496, 1496, 1496, 2224, 2224, 2370, 2016, 1620, 1216, 2160, 2600, 3130, 2110, 1496, 1496, 1496, 2224, 2224, 2370, 2016, 1620, 1216, 2160, 2600, 3130, 2110, 1496, 1496, 1496, 2224, 2224, 2370, 2016, 1620, 1216, 2160, 2600, 3130, 1496, 1496, 2110, 2224, 2370, 1620, 1216, 2600, 3130, 1496, 2496, 2608, 2608, 2608, 2600, 2600 };
	static const double VY[] = { -2980, -3780, -3344, -3344, -3280, -3470, -3424, -3312, -3424, -1712, -1712, -1712, -1000, -2980, -3780, -3344, -3344, -3280, -3470, -3424, -3312, -3424, -1712, -1712, -1712, -1000, -2980, -3780, -3344, -3344, -3280, -3470, -3424, -3312, -3424, -1712, -1712, -1712, -1000, -2980, -3780, -3344, -3344, -3280, -3470, -3424, -3312, -3424, -1640, -1960, -1712, -2980, -3344, -3280, -3470, -3312, -3424, -1640, 536, 590, 590, 590, 600, 600 };
	static const double VA[] = { 270, 90, 180, 180, 205, 270, 0, 350, 0, 180, 90, 270, 90, 270, 90, 180, 180, 205, 270, 0, 350, 0, 180, 90, 270, 90, 270, 90, 180, 180, 205, 270, 0, 350, 0, 180, 90, 270, 90, 270, 90, 180, 180, 205, 270, 0, 350, 0, 270, 90, 180, 270, 180, 205, 270, 350, 0, 270, 330, 270, 270, 270, 0, 0 };
	static const double VP[] = { 0, 0, -4, 0, 4, 0, -4, -6, 0, 0, 0, 0, 0, 0, 0, -4, 0, 4, 0, -4, -6, 0, 0, 0, 0, 0, 0, 0, -4, 0, 4, 0, -4, -6, 0, 0, 0, 0, 0, 0, 0, -4, 0, 4, 0, -4, -6, 0, 0, 0, 0, 0, -4, 4, 0, -6, 0, 0, 0, 0, 0, 0, -14, -14 };
	static const int VT[] = { 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 0, 1, 0, 1 };
	const FREED_AT = 51;
	void GroundViews(Actor mo)
	{
		if (T() % 70 != 35) return;         // (posed half way between two shots)
		int v = T() / 70;
		if (v >= VX.Size()) { Info(String.Format("views: %s", Gates())); Done(); return; }
		if (v == FREED_AT)
		{
			UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150);
			Info(String.Format("views: freed; %s", Gates()));
		}
		int t = GTIMES[VT[v]];
		Pose(mo, VX[v], VY[v] + Y(t), VA[v], VP[v]);
		Info(String.Format("view %d: %s %s", v, Where(mo), Gates()));
	}

	// --- 21: THEN as MAP29 leaves it (task map30-then29) -------------------------------------------------------------
	int CountOf(class<Actor> c, int t = -1)
	{
		let ti = ThinkerIterator.Create(c);
		Actor a;
		int n = 0;
		while (a = Actor(ti.Next())) if (a.GetClass() == c && (t < 0 || TimeOf(a) == t)) n++;
		return n;
	}
	int LinesWith(string tex)
	{
		TextureID id = TexMan.CheckForTexture(tex, TexMan.Type_Any);
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
			for (int k = 0; k < 2; k++)
				if (level.lines[i].sidedef[k] && level.lines[i].sidedef[k].GetTexture(Side.mid) == id) n++;
		return n;
	}
	int StandsAt(int t, int frm)
	{
		let ti = ThinkerIterator.Create("AjarTownStand");
		Actor a;
		int n = 0;
		while (a = Actor(ti.Next())) if (TimeOf(a) == t && a.frame == frm) n++;
		return n;
	}
	int LampsLit(int t)
	{
		let ti = ThinkerIterator.Create("Column");
		Actor a;
		int n = 0;
		while (a = Actor(ti.Next())) if (a.GetClass() == "Column" && TimeOf(a) == t && a.translation == 0) n++;
		return n;
	}
	string Stands()
	{
		let ti = ThinkerIterator.Create("AjarTownStand");
		Actor a;
		string s = "";
		while (a = Actor(ti.Next())) s = s .. String.Format(" %s arg %d frame %d;", Where(a), a.args[0], a.frame);
		return s;
	}
	double maxZ;
	void OutOfX3(Actor mo, int t, AjarDoor d, string what)
	{
		// set down in X3's way out (x 2400..2592, y -1648..-1584, floor 144), facing west, walking out over its sill
		if (T() == 0) { Pose(mo, 2560, -1616 + Y(t), 180); Keys(WALKKEY); }
		else if (T() == 22) Keys();
		else if (T() == 70)
		{
			double fz = FloorAt(mo.pos.xy);
			Check(what, h.carried == d && TimeOf(mo) == t && mo.pos.x < 2390 && mo.pos.x > 2048 && abs(mo.pos.z - fz) < 1 && fz < 16,
				String.Format("%s, floor %.0f, carrying %s", Where(mo), fz, h.carried ? h.carried.Label() : "nothing"));
			Next();
		}
	}
	void Then29(Actor mo)
	{
		let T_N = AjarThen.T_NOW, T_T = AjarThen.T_THEN, T_B = AjarThen.T_BEFORE, T_A = AjarThen.T_AFTER;
		switch (step)
		{
		case 0:
			Check("hoursBoardsThenOnly", CountOf("Map29Hours") == 5 && CountOf("Map29Hours", T_T) == 5,
				String.Format("%d, THEN %d", CountOf("Map29Hours"), CountOf("Map29Hours", T_T)));
			Check("frameBPlates", LinesWith("AJ29B4P") == 1 && LinesWith("AJ30BPN") == 1 && LinesWith("AJ30BPA") == 0,
				String.Format("THEN %d NOW %d AFTER %d (R3 taken: Doom's wall)", LinesWith("AJ29B4P"), LinesWith("AJ30BPN"), LinesWith("AJ30BPA")));
			Next();
			break;
		case 1:     // YELLOW down THEN (from b), home in h2 THEN: b empty at every time
			if (T() == 0) { Front(mo, 126); PressUse(mo); }
			else if (T() == 1)
			{
				// (the stands' faces are set in their PostBeginPlay, after the level's first tic)
				Check("clocksThenHalfPastThree", StandsAt(T_T, 11) == 2 && StandsAt(T_N, 11) == 0 && CountOf("Map30Clock") == 3 && CountOf("Map30Clock", T_T) == 1
					&& CountOf("Map30Clock", T_B) == 1 && CountOf("Map29TownClock", T_T) == 0 && CountOf("Map29TownClock", T_B) == 0,
					String.Format("posts THEN at L %d (NOW %d); market clock THEN %d, MAP29's THEN %d;%s", StandsAt(T_T, 11), StandsAt(T_N, 11), CountOf("Map30Clock", T_T), CountOf("Map29TownClock", T_T), Stands()));
				Check("lampsOutByDay", LampsLit(T_T) == 0 && LampsLit(T_B) == 0 && LampsLit(T_N) > 0,
					String.Format("lit THEN %d, BEFORE %d, NOW %d", LampsLit(T_T), LampsLit(T_B), LampsLit(T_N)));
				Check("yellowFromB", h.carried == yellow, h.said); Front(mo, 129); PressUse(mo);
			}
			else if (T() == 2)
			{
				Check("yellowInH2", yellow.frame == F(129) && !F(106).door && !F(126).door && !F(146).door && !F(166).door, h.said);
				Front(mo, 147); PressUse(mo);     // PINK down BEFORE
			}
			else if (T() == 3)
			{
				Check("pinkInHand", h.carried == pink, h.said);
				Check("frameBPlateAfterR3Free", !lk.IsTaken(3) && LinesWith("AJ30BPA") == 1, String.Format("AFTER %d; %s", LinesWith("AJ30BPA"), Gates()));
				Next();
			}
			break;
		case 2:     // PINK refused by b THEN, NOW, AFTER; taken BEFORE
			if (T() == 0) { Front(mo, 126); PressUse(mo); }
			else if (T() == 1)
			{
				Check("frameBRefusesPinkThen", h.carried == pink && !F(126).door && h.said.IndexOf("and no other") >= 0 && h.said.IndexOf("takes the YELLOW door") >= 0, h.said);
				Front(mo, 106); PressUse(mo);
			}
			else if (T() == 2)
			{
				Check("frameBRefusesPinkNow", h.carried == pink && !F(106).door && h.said.IndexOf("and no other") >= 0 && h.said.IndexOf("takes the YELLOW door") >= 0, h.said);
				Front(mo, 166); PressUse(mo);
			}
			else if (T() == 3)
			{
				Check("frameBRefusesPinkAfter", h.carried == pink && !F(166).door && h.said.IndexOf("and no other") >= 0 && h.said.IndexOf("takes the YELLOW door") >= 0, h.said);
				Front(mo, 146); PressUse(mo);
			}
			else if (T() == 4)
			{
				Check("frameBTakesPinkBefore", pink.frame == F(146) && !h.carried, h.said);
				PressUse(mo);
			}
			else if (T() == 5)
			{
				Check("pinkOutOfBBefore", h.carried == pink && !F(146).door, h.said);
				Front(mo, 147); PressUse(mo);
			}
			else if (T() == 6)
			{
				Check("pinkBack", pink.frame == F(147) && !h.carried, h.said);
				Front(mo, 129); PressUse(mo);     // YELLOW out of h2
			}
			else if (T() == 7) { Check("yellowOutOfH2", h.carried == yellow, h.said); Next(); }
			break;
		case 3: OutOfX3(mo, T_T, yellow, "outOfX3ThenWithYellow"); break;
		case 4:     // YELLOW back in b THEN: taken, its old selves NOW and AFTER
			if (T() == 0) { Front(mo, 126); PressUse(mo); }
			else
			{
				Check("frameBTakesYellow", yellow.frame == F(126) && !h.carried && OldIn(106, yellow, 40, 204) && OldIn(166, yellow, 80, 264), h.said .. "; " .. Old(106) .. "; " .. Old(166));
				Next();
			}
			break;
		case 5:     // BLUE down NOW, out of X3's way NOW with it, back in a
			if (T() == 0) { Front(mo, 105); PressUse(mo); }
			else { Check("blueInHand", h.carried == blue, h.said); Next(); }
			break;
		case 6: OutOfX3(mo, T_N, blue, "outOfX3NowWithBlue"); break;
		case 7:
			if (T() == 0) { Front(mo, 105); PressUse(mo); }
			else { Check("blueBack", blue.frame == F(105) && !h.carried, h.said); Next(); }
			break;
		case 8: case 9:     // nobody onto the roof: in the way's mouth under the coping, jumping, THEN and NOW
		{
			int t = step == 8 ? T_T : T_N;
			if (T() == 0) { Pose(mo, 2408, -1616 + Y(t), 0); maxZ = mo.pos.z; }
			else if (T() < 60) { Keys(0, BT_JUMP); maxZ = max(maxZ, mo.pos.z); }
			else
			{
				Keys();
				Check(step == 8 ? "noRoofFromTheWayThen" : "noRoofFromTheWayNow", maxZ < 240 - 40 && mo.pos.x < 2420 && TimeOf(mo) == t, String.Format("%s, highest %.0f", Where(mo), maxZ));
				Next();
			}
			break;
		}
		case 10: case 11: case 12:     // nor from the pavement: running and jumping at the parapet north of the way, THEN, NOW, AFTER
		{
			int t = step == 10 ? T_T : step == 11 ? T_N : T_A;
			if (T() == 0) { Pose(mo, 2300, -1520 + Y(t), 0); maxZ = mo.pos.z; }
			else if (T() < 60) { Keys(WALKKEY, BT_JUMP); maxZ = max(maxZ, mo.pos.z); }
			else
			{
				Keys();
				Check(step == 10 ? "noRoofFromThePavementThen" : step == 11 ? "noRoofFromThePavementNow" : "noRoofFromThePavementAfter",
					mo.pos.x < 2400 && maxZ < 100 && TimeOf(mo) == t, String.Format("%s, highest %.0f", Where(mo), maxZ));
				Next();
			}
			break;
		}
		default: Done(); break;
		}
	}

	// --- 22: its views (a shot every 70 tics, posed half way between) ------------------------------------------------
	// (x, y NOW's, angle, pitch, time: 0 NOW 1 THEN 2 BEFORE 3 AFTER); from view T29_FREED on the three doors home by
	// script (AFTER given back)
	static const double ZTX[] = {
		1180, 1180, 1180, 1180,             // frame b and its plate: THEN NOW AFTER BEFORE
		2200, 2250, 2250, 2250,             // the boards THEN: the Palace's front, the yard's, the market's two
		2336, 2384, 3080, 2384,             // the clocks THEN: the street clock, the stop's post, the market's; NOW's post
		2080, 2080, 2080, 2080,             // the yard's front across the street: THEN NOW AFTER BEFORE
		2224, 2224, 2224, 2224,             // far up the street looking south (THEN NOW AFTER), far down looking north (THEN)
		2224, 2224,                         // far down looking north NOW, AFTER
		2560, 2560, 2300, 2300,             // out of X3's way THEN NOW; its mouth from the pavement THEN NOW
		2300, 2300, 2300, 2300,             // the exchange's door THEN NOW AFTER BEFORE
		2200, 2200,                         // the street NOW by night, its lamps' pools: from y -1000 south, from -2300 north
		2080, 2224, 2224, 1180,             // AFTER given back: the yard's front, up, down the street, frame b
		2224, 2224, 2224, 2224, 2224, 2224, 2224, 2224, 2224,     // the High Street THEN looking east
		2224, 2224, 2224, 2224, 2224, 2224, 2224, 2224, 2224, 2060, 2060,
		3080, 2224 };                       // BEFORE: the market's clock; the street looking south, its lamps out   // ... and west
	static const double ZTY[] = {
		-3470, -3470, -3470, -3470,
		-3160, -1480, -3688, -3160,
		-60, 380, -3424, 380,
		-1616, -1616, -1616, -1616,
		-500, -500, -500, -2700,
		-2700, -2700,
		-1616, -1616, -1616, -1616,
		-848, -848, -848, -848,
		-1000, -2300,
		-1616, -500, -2700, -3470,
		-300, -700, -1000, -1300, -1620, -2000, -2500, -3000, -3400,
		-300, -700, -1000, -1300, -1620, -2000, -2500, -3000, -3400, -1616, -1616,
		-3424, -500 };
	static const double ZTA[] = {
		255, 255, 255, 255,
		180, 0, 0, 0,
		90, 90, 0, 90,
		0, 0, 0, 0,
		270, 270, 270, 90,
		90, 90,
		180, 180, 0, 0,
		0, 0, 0, 0,
		270, 90,
		0, 270, 90, 255,
		0, 0, 0, 0, 0, 0, 0, 0, 0,
		180, 180, 180, 180, 180, 180, 180, 180, 180, 0, 0,
		0, 270 };
	static const double ZTP[] = {
		0, 0, 0, 0,
		0, -10, -10, -10,
		-24, -20, -20, -20,
		-12, -12, -12, -12,
		0, 0, 0, 0,
		0, 0,
		0, 0, -18, -18,
		0, 0, 0, 0,
		10, 10,
		-12, 0, 0, 0,
		0, 0, 0, 0, 0, 0, 0, 0, 0,
		0, 0, 0, 0, 0, 0, 0, 0, 0, -32, -32,
		-20, 0 };
	static const int ZTT[] = {
		1, 0, 3, 2,
		1, 1, 1, 1,
		1, 1, 1, 0,
		1, 0, 3, 2,
		1, 0, 3, 1,
		0, 3,
		1, 0, 1, 0,
		1, 0, 3, 2,
		0, 0,
		3, 3, 3, 3,
		1, 1, 1, 1, 1, 1, 1, 1, 1,
		1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0,
		2, 2 };
	const T29_FREED = 32;
	void Then29Views(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70;
		if (v >= ZTX.Size()) { Info(String.Format("views: %s", Gates())); Done(); return; }
		if (v == T29_FREED)
		{
			UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150);
			Info(String.Format("views: freed; %s", Gates()));
		}
		int t = GTIMES[ZTT[v]];
		Pose(mo, ZTX[v], ZTY[v] + Y(t), ZTA[v], ZTP[v]);
		Info(String.Format("view %d: %s %s", v, Where(mo), Gates()));
	}

	// --- 5: round the bus at each time (real movement) ------------------------------------------------------------
	// AFTER, NOW, THEN, BEFORE in turn (he is set down in the square at each; task `map30-square2`: the bus a block, the
	// pockets 240 wide, the lane walked, as MAP22's): into the west pocket (x 1536..1776, y 656..896), into the lane (x
	// 1536..2816, y 896..1152), along the strip behind the bus (y 848..896), into the east pocket (x 2576..2816), by the
	// shelter back to the square; then at each of RUNS he runs at a wall of the lane or a pocket, at the depot's gate or
	// at the wicket for 35 tics and must stay in the lane, behind the bus or in a pocket, at that time (every way out of
	// the lane shut, no doorway taken).
	static int LaneTime(int i) { return i == 0 ? AjarThen.T_AFTER : i == 1 ? AjarThen.T_NOW : i == 2 ? AjarThen.T_THEN : AjarThen.T_BEFORE; }
	static string LaneName(int i) { return i == 0 ? "After" : i == 1 ? "Now" : i == 2 ? "Then" : "Before"; }
	bool InBox(Actor mo, int t, double x1, double y1, double x2, double y2)
	{
		double y = mo.pos.y - Y(t);
		return TimeOf(mo) == t && mo.pos.x > x1 && mo.pos.x < x2 && y > y1 && y < y2;
	}
	// in the lane, behind the bus or in a pocket at time t (not on the bus, not through a way out)
	bool Behind(Actor mo, int t)
	{
		if (TimeOf(mo) != t) return false;
		double x = mo.pos.x, y = mo.pos.y - Y(t);
		if (x <= 1536 || x >= 2816 || y <= 656 || y >= 1152) return false;
		return !(x > 1776 && x < 2576 && y > 704 && y < 848);
	}
	// what stands in the lane, the pockets and the strip behind the bus at time t: lamps (Column), four but AFTER (task
	// square-30: MAP22's two more on the lane's north side); by day MAP22's decor (a tub and two bins by the benches)
	string LaneThings(int t, out int lamps, out int others, out int decor)
	{
		lamps = 0; others = 0; decor = 0;
		string what = "";
		let ai = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ai.Next()))
		{
			if (a.player || TimeOf(a) != t) continue;
			double x = a.pos.x, y = a.pos.y - Y(t);
			if (x < 1536 || x > 2816 || y < 656 || y > 1170 || (y < 848 && x > 1776 && x < 2576)) continue;
			if (a is "Column") lamps++;
			else if (a is "AjarTownDecor") decor++;
			else { others++; what = what .. " " .. a.GetClassName(); }
		}
		return String.Format("lamps %d, decor %d, others %d%s", lamps, decor, others, what);
	}
	static const double RUN_X[] = { 2000, 2368, 2640, 1580, 2780, 1580, 1580, 2780, 1600, 2750 };
	static const double RUN_Y[] = { 1100, 1110, 1110, 1000, 1000, 1110, 780, 780, 700, 700 };
	static const double RUN_A[] = { 90, 90, 90, 180, 0, 135, 180, 0, 270, 270 };
	static const string RUN_N[] = { "LaneNorthWall", "DepotGate", "Wicket", "LaneWestEnd", "LaneEastEnd", "LaneCorner",
		"WestPocketWall", "EastPocketWall", "WestPocketSouthWall", "EastPocketSouthWall" };
	const RUNS = 10;
	const LANE_STEPS = 6 + RUNS;
	void Lane(Actor mo)
	{
		int i = step / LANE_STEPS, k = step % LANE_STEPS;
		if (i >= 4)
		{
			if (!finished) Done();
			return;
		}
		int t = LaneTime(i);
		double dy = Y(t);
		string n = LaneName(i);
		if (k == 0)
		{
			Pose(mo, 1720, 600 + dy, 90);
			int lamps, others, decor;
			string s = LaneThings(t, lamps, others, decor);
			bool day = t == AjarThen.T_THEN || t == AjarThen.T_BEFORE;
			Check("laneThings" .. n, lamps == (t == AjarThen.T_AFTER ? 0 : 4) && decor == (day ? 3 : 0) && others == 0, s);
			Next();
		}
		else if (k == 1)
		{
			if (T() == 0) { Go(1700, 720 + dy); Go(1600, 800 + dy); }
			else Upto(Arrived() && InBox(mo, t, 1536, 656, 1776, 896), 600, "roundWestPocket" .. n, Where(mo));
		}
		else if (k == 2)
		{
			if (T() == 0) { Go(1640, 950 + dy); Go(2420, 960 + dy); Go(2420, 1080 + dy); }
			else Upto(Arrived() && InBox(mo, t, 1536, 896, 2816, 1152), 900, "roundLane" .. n, Where(mo));
		}
		else if (k == 3)
		{
			if (T() == 0) { Go(2176, 960 + dy); Go(2176, 872 + dy); }
			else Upto(Arrived() && InBox(mo, t, 1776, 848, 2576, 896), 900, "roundBehindTheBus" .. n, Where(mo));
		}
		else if (k == 4)
		{
			if (T() == 0) { Go(2660, 872 + dy); Go(2700, 760 + dy); }
			else Upto(Arrived() && InBox(mo, t, 2576, 656, 2816, 896), 600, "roundEastPocket" .. n, Where(mo));
		}
		else if (k == 5)
		{
			if (T() == 0) { Go(2600, 680 + dy); Go(2560, 560 + dy); }   // short of mid-square: AFTER a stranger may stand there
			                                                            // (by the bus's east end: the shelter's lamp at (2656, 624))
			else Upto(Arrived() && InPlace(mo, 0, t), 900, "roundBackToTheSquare" .. n, Where(mo));
		}
		else
		{
			int r = k - 6;
			if (T() == 0) { Pose(mo, RUN_X[r], RUN_Y[r] + dy, RUN_A[r]); Keys(WALKKEY); }
			else if (T() == 35)
			{
				Check("runAt" .. RUN_N[r] .. n, Behind(mo, t), Where(mo));
				Next();
			}
		}
	}

	// --- 4: views (the cfg's screenshot every 70 tics) ------------------------------------------------------------
	void Views(Actor mo)
	{
		if (T() % 70 != 0) return;
		int v = T() / 70;
		if (v == 0) Pose(mo, 2496, 536 + AY, 180);                    // 0 the start: the square AFTER from the brass door
		else if (v == 1) Pose(mo, 2288, 280 + AY, 270);                // 1 the gateway AFTER: Doom's wall (the passage's floor up)
		else if (v == 2) Pose(mo, 1952, 330 + AY, 270);                // 2 frame a AFTER: BLUE's old self, forty years
		else if (v == 3) Pose(mo, 2300, -300 + AY, 250);               // 3 R1 AFTER taken: Doom's; b's old self; R2's wall
		else if (v == 4) Pose(mo, 2300, -1300 + AY, 250);              // 4 R2 AFTER taken: c's old self; R3's wall
		else if (v == 5) Pose(mo, 2240, -2200 + AY, 300);              // 5 R3 AFTER taken: the safe deposit's front, the steps
		else if (v == 6) Pose(mo, 2300, -300, 250);                    // 6 R1 NOW
		else if (v == 7) Pose(mo, 2300, -1300, 250);                   // 7 R2 NOW
		else if (v == 8) Pose(mo, 2240, -2200, 300);                   // 8 R3 NOW
		else if (v == 9) Pose(mo, 2300, -300 + OFF, 250);              // 9 R1 THEN
		else if (v == 10) Pose(mo, 2300, -1300 + OFF, 250);            // 10 R2 THEN
		else if (v == 11) Pose(mo, 2240, -2200 + OFF, 300);            // 11 R3 THEN
		else if (v == 12) Pose(mo, 2300, -300 + 2 * OFF, 250);         // 12 R1 BEFORE
		else if (v == 13) Pose(mo, 2300, -1300 + 2 * OFF, 250);        // 13 R2 BEFORE
		else if (v == 14) Pose(mo, 2200, -1680 + 2 * OFF, 20);         // 14 BEFORE: the open ground up to X3
		else if (v == 15) Pose(mo, 2240, -2200 + 2 * OFF, 300);        // 15 R3 BEFORE
		else if (v == 16) Pose(mo, 2510, -128, 0);                     // 16 X1 NOW: from its far side to h1
		else if (v == 17) Pose(mo, 2560, -880, 0);                     // 17 X2 NOW
		else if (v == 18) Pose(mo, 2720, -1740, 90);                   // 18 X3 NOW
		else if (v == 19) Pose(mo, 2780, -128 + AY, 180);              // 19 X1 AFTER: Doom's, BLUE's old self open in its far side
		else if (v == 20) Pose(mo, 2176, 540, 90, -12);                // 20 the bus NOW: doors 1 and 2, their plates
		else if (v == 21) Pose(mo, 2304, 540 + OFF, 90, -12);          // 21 the bus THEN: doors 2 and 3
		else if (v == 22) Pose(mo, 2288, 120, 90);                     // 22 the square NOW from the gateway
		else if (v == 23)                                              // the doors home by script: AFTER all free
		{
			UseBy(mo, 105); UseBy(mo, 108);
			UseBy(mo, 126); UseBy(mo, 129);
			UseBy(mo, 147); UseBy(mo, 150);
			Info(String.Format("views: freed; %s", Gates()));
			Pose(mo, 2288, 280 + AY, 270);                             // 23 the gateway AFTER, open
		}
		else if (v == 24) Pose(mo, 2300, -300 + AY, 250);              // 24 R1 AFTER freed
		else if (v == 25) Pose(mo, 2300, -1300 + AY, 250);             // 25 R2 AFTER freed
		else if (v == 26) Pose(mo, 2300, -2600 + AY, 60);              // 26 R3 AFTER freed: the steps up to the breach
		else if (v == 27) Pose(mo, 2440, -2150 + AY, 0);               // 27 the breach's passage from the landing
		else if (v == 28) Pose(mo, 2680, -2144 + AY, 0);               // 28 the gallery from inside (onto it: Seize)
		else if (v == 29) Pose(mo, 2760, -2200 + AY, 300, 12);         // 29 the hall from the gallery
		else if (v == 30) Pose(mo, 2700, -2144 + AY, 180);             // 30 the breach shut, from the gallery
		else if (v == 31) Pose(mo, 2820, -2560 + AY, 180);             // 31 RED's far side from the hall floor
		else if (v >= 32) SquareViews(mo, v - 32);
	}

	// --- 40: the end's small things in the town AFTER (task map30-end; smoke_MAP30_40.cfg, a picture each 70 tics): R3
	// taken, then the doors home by script and all free: the safe deposit's front over the steps (view 5's and 26's
	// poses), the foyer stair's rails, the picture house's torn screen; the rails NOW (unchanged)
	void EndTownViews(Actor mo)
	{
		if (T() % 70 != 0) return;
		int v = T() / 70;
		if (v == 0) return;     // (the level settled first)
		if (v == 7)             // the doors home by script (all free a moment later), meanwhile the rails NOW
		{
			UseBy(mo, 105); UseBy(mo, 108);
			UseBy(mo, 126); UseBy(mo, 129);
			UseBy(mo, 147); UseBy(mo, 150);
			Info(String.Format("views: freed; %s", Gates()));
			Pose(mo, 1990, -3200, 236, 8);
			Info("endview 7: the foyer stair's rails NOW");
			return;
		}
		if (v >= 14) { Done(); return; }
		int k = v < 7 ? v - 1 : v - 8;
		if (k == 0) Pose(mo, 2300, -2260 + AY, 340, -12);              // the safe deposit's front over the steps, from the street
		else if (k == 1) Pose(mo, 2420, -2330 + AY, 0, -10);           // ... from the steps
		else if (k == 2) Pose(mo, 2420, -2420 + AY, 60, -14);          // ... from the steps' foot up them
		else if (k == 3) Pose(mo, 1990, -3200 + AY, 236, 8);           // the foyer stair's rails
		else if (k == 4) Pose(mo, 1500, -3344 + AY, 180, -12);         // the picture house's torn screen
		else if (k == 5) Pose(mo, 1280, -3344 + AY, 180, -24);         // ... close
		Info(String.Format("endview %d (%s): %s; %s", v, v < 7 ? "taken" : "free", Where(mo), Gates()));
	}

	// --- 4 (from view 32) and 6 (these alone): the houses round the square, the street open over the gate, the lane
	// walked behind the bus (tasks `map30-square`, `map30-square2`): at AFTER (the doors home by script: R1 free), NOW
	// and THEN the same twenty, BEFORE four, then AFTER with R1 taken again (BLUE back in a) his first spot. Time 0
	// AFTER, 1 NOW, 2 THEN, 3 BEFORE
	static const double SV_X[] = { 2300, 2290, 2700, 2030, 2176, 1580, 2780, 1700, 2360, 1700, 2360, 2224, 2070, 2224, 1600, 1580, 2560, 2470, 2180, 2790 };
	static const double SV_Y[] = { 450, 250, 872, 360, 1120, 1020, 1020, 620, 620, 110, 110, -150, -230, -700, 800, 700, 1130, 1040, 950, 880 };
	static const double SV_A[] = { 270, 270, 180, 90, 270, 0, 180, 316, 234, 38, 142, 90, 40, 90, 0, 30, 230, 60, 145, 210 };
	static const double SV_P[] = { 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, -6, 0, 0, 0, 0 };
	// his three spots (task `map30-square2`): south at the gateway from (2300, 450), south from (2290, 250), from the east
	// pocket west along the strip behind the bus (his picture's line; at (2660, 780) the bus's back end fills the view);
	// from the square's middle north over the bus; from the lane's north side south over the bus; the lane's west end,
	// its east end; the square's four corners across it (north-west, north-east, south-west, south-east); the forecourt
	// at the gateway; its south-west corner to the north-east; the street further south; the west pocket along the
	// strip behind the bus; the west pocket across the bus's front end at the houses; the lane's north side to the
	// south-west over the bus; the depot's gate and the wicket; a bench at a slant; the east pocket's north-east part
	// across the bus's back end
	const SV_N = 20;
	static const int SV_BEFORE[] = { 0, 3, 4, 11 };
	void SquareViews(Actor mo, int k)
	{
		if (k == 0)
		{
			let lp = AjarLoop.Get();
			Info(String.Format("views: BLUE %d; %s; seized %d, the breach shut %d", blue.frame ? blue.frame.args[0] : 0, Gates(), lp && lp.seized, lp && lp.breachShut));
			if (mode == 6)                  // (mode 4 freed them at view 23)
			{
				UseBy(mo, 105); UseBy(mo, 108);
				UseBy(mo, 126); UseBy(mo, 129);
				UseBy(mo, 147); UseBy(mo, 150);
				Info(String.Format("views: freed; %s", Gates()));
			}
		}
		int n = 3 * SV_N + 4;
		int t, i;
		if (k < 3 * SV_N) { t = k / SV_N; i = k % SV_N; }
		else if (k < n) { t = 3; i = SV_BEFORE[k - 3 * SV_N]; }
		else if (k == n)
		{
			// he stands in the gateway's passage AFTER when BLUE goes back in a: R1 taken, but Doom's stone does not come
			// up under him (then.zs HeldFloor: task map30-square2), it waits until he is out
			Pose(mo, 2288, 56 + AY, 270);
			UseBy(mo, 108); UseBy(mo, 105);
			Info(String.Format("views: BLUE back in a, he in the passage; %s", Gates()));
			return;
		}
		else if (k == n + 1)
		{
			Check("gateWaitsForHim", lk.IsTaken(1) && Gate(1) > 143 && mo.pos.z < 1 && TimeOf(mo) == AjarThen.T_AFTER, Gates() .. "; " .. Where(mo));
			Pose(mo, SV_X[0], SV_Y[0] + AY, SV_A[0]);
			return;
		}
		else if (k == n + 2)
		{
			Check("gateUpOnceHeIsOut", lk.IsTaken(1) && Gate(1) < 1, Gates());     // (he stays posed: the view of R1 taken)
			return;
		}
		else { Done(); return; }
		Pose(mo, SV_X[i], SV_Y[i] + Y(LaneTime(t)), SV_A[i], SV_P[i]);
	}

	// --- 20: AFTER's look, the look board's tour (the cfg's screenshot every 70 tics; posed half way between two) -----
	// AFTER only (run with -nomonsters). Shots 0..10 the cameras in or into R1, R2, R3 as the level starts (every
	// stretch taken: the old doors stand open in a, b, c); at shot 11 the three doors home by script (all free) and shots
	// 11..23 the thirteen cameras free. The cameras (NOW's x, y; angle, pitch), their stretch:
	//   1 the start at the shelter's brass door, facing the square (R0); 2 the square from the north-east, south at the
	//   gateway and the street's mouth (into R1); 3 the square to the north-west, the bus and the west house (R0); 4 the
	//   High Street at (2224, -700) facing south (R1); 5 the same spot facing north (R1); 6 the street's middle, the west
	//   front with the arcade's mouth square-on from the roadway (R2); 7 the safe deposit's front and the steps
	//   (R3); 8 the Palace's front (R3); 9 its foyer (R3); 10 the auditorium (R3); 11 the market hall (R3); 12 the
	//   arcade (R2); 13 the back lane south of the dock's gate (R2)
	//   14 the High Street from its north end (the forecourt) facing south, the whole street (R1); 15 from its south end
	// (before the Palace) facing north (R3) (task map30-after-far). After the free shots cameras 4, 14, 15 NOW, then THEN.
	//   16..19 each broken roofline up close, looking up at it across the street: the store's (west), the east houses',
	//   the safe deposit's (east), the west houses' (R1, R2, R3, R3). After the free shots cameras 4, 14..19 NOW, then THEN.
	static const double TX[] = { 2496, 2300, 2330, 2224, 2224, 2300, 2180, 2370, 2016, 1620, 2600, 2110, 1496, 2224, 2224, 2330, 2150, 2200, 2300 };
	static const double TY[] = { 536, 450, 240, -700, -700, -1712, -2560, -3344, -3344, -3280, -3312, -1712, -1300, 32, -3460, -1650, -2450, -3350, -3200 };
	static const double TA[] = { 180, 270, 145, 270, 90, 180, 45, 180, 180, 205, 350, 180, 270, 270, 90, 116, 65, 64, 244 };
	static const double TP[] = { 0, 0, 0, 0, 0, 0, -4, -4, 0, 4, -6, 0, 0, 0, 0, -14, -12, -12, -12 };
	static const int TAKEN_CAMS[] = { 1, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18 };      // (indices: cameras 2, 4..19)
	static const int TIME_CAMS[] = { 3, 13, 14, 15, 16, 17, 18 };
	void Tour(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70;
		int nt = TAKEN_CAMS.Size();
		int nf = nt + TX.Size();
		if (v >= nf + 2 * TIME_CAMS.Size()) { Info(String.Format("tour: %s", Gates())); Done(); return; }
		if (v >= nf)
		{
			int k = v - nf, c = TIME_CAMS[k % TIME_CAMS.Size()];
			int t = k < TIME_CAMS.Size() ? AjarThen.T_NOW : AjarThen.T_THEN;
			Pose(mo, TX[c], TY[c] + Y(t), TA[c], TP[c]);
			Info(String.Format("tour shot %d: camera %d %s; %s", v, c + 1, t == AjarThen.T_NOW ? "now" : "then", Where(mo)));
			return;
		}
		if (v == nt)
		{
			UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150);
			Info(String.Format("tour: freed; %s", Gates()));
		}
		int c = v < nt ? TAKEN_CAMS[v] : v - nt;
		Pose(mo, TX[c], TY[c] + AY, TA[c], TP[c]);
		Info(String.Format("tour shot %d: camera %d %s; %s %s", v, c + 1, v < nt ? "taken" : "free", Where(mo), Gates()));
	}

	// --- 7: the bus as a block (task `map30-square2`, the lab; tools/ajarmap.py bus(block=), bus_body): over its roof
	// from the square and from the lane, at AFTER, NOW and THEN the same ten (BEFORE two), then each door of each time's
	// bus close: looking in and up from the strip, up in the vestibule, through the doorway, back out from the squeeze.
	// Time 0 AFTER, 1 NOW, 2 THEN, 3 BEFORE
	static const double BV_X[] = { 2176, 2176, 1850, 2380, 1700, 2560, 1900, 2176, 1650, 2700 };
	static const double BV_Y[] = { 400, 620, 250, 250, 600, 680, 1130, 1100, 1050, 1050 };
	static const double BV_A[] = { 90, 90, 60, 110, 30, 178, 300, 270, 315, 225 };
	static const double BV_P[] = { 0, 0, 0, 0, 0, -8, 0, 0, 0, 0 };
	// from the square, mid-square; close at the strip; from the south-west corner; from the south-east; from the west
	// corner along the bus; along the bus's face from the east pocket, up; from the lane's north wall to the south-east;
	// from the lane's middle; from the lane's west end; from its east end
	const BV_N = 10;
	static const int BV_BEFORE[] = { 0, 6 };
	static const int BD_T[] = { 0, 1, 1, 2, 2, 3 };
	static const double BD_X[] = { 2080, 2080, 2208, 2208, 2336, 2336 };
	static const double BD_Y[] = { 668, 744, 736, 716 };
	static const double BD_A[] = { 90, 90, 90, 270 };
	static const double BD_P[] = { -25, -50, 0, -30 };
	// then (task `map30-depot`) at AFTER, NOW, THEN and BEFORE each: the bus's front end square-on from the west pocket's
	// far side (220 away: the pocket is 240 wide) and obliquely from it; its back end the same from the east pocket; the
	// depot's range on the lane's north side from the square's south side over the bus (the name: from x 2200 west, the
	// east house hides its east end further east), from the forecourt
	// through the gateway, along the lane from its west end and from its east end, from the east pocket
	static const double EV_X[] = { 1556, 1560, 2796, 2780, 2150, 2288, 1570, 2780, 2760 };
	static const double EV_Y[] = { 776, 680, 776, 680, 110, 0, 1040, 960, 700 };
	static const double EV_A[] = { 0, 24, 180, 155, 78, 90, 15, 160, 125 };
	static const double EV_P[] = { 0, 0, 0, 0, -10, -8, -14, -12, -8 };
	const EV_N = 9;
	void BusViews(Actor mo, int k)
	{
		int t;
		int n = 3 * BV_N + 2;
		if (k < 3 * BV_N)
		{
			t = k / BV_N;
			int i = k % BV_N;
			Pose(mo, BV_X[i], BV_Y[i] + Y(LaneTime(t)), BV_A[i], BV_P[i]);
		}
		else if (k < n)
		{
			int i = BV_BEFORE[k - 3 * BV_N];
			Pose(mo, BV_X[i], BV_Y[i] + Y(AjarThen.T_BEFORE), BV_A[i], BV_P[i]);
		}
		else if (k < n + 24)
		{
			int d = (k - n) / 4, j = (k - n) % 4;
			Pose(mo, BD_X[d] + 32, BD_Y[j] + Y(LaneTime(BD_T[d])), BD_A[j], BD_P[j]);
		}
		else if (k < n + 24 + 4 * EV_N)
		{
			int e = k - n - 24;
			if (e == 0)                     // AFTER: the doors home by script, so that R1 is free (the gateway's view)
			{
				UseBy(mo, 105); UseBy(mo, 108);
				UseBy(mo, 126); UseBy(mo, 129);
				UseBy(mo, 147); UseBy(mo, 150);
			}
			t = e / EV_N;
			int i = e % EV_N;
			Pose(mo, EV_X[i], EV_Y[i] + Y(LaneTime(t)), EV_A[i], EV_P[i]);
		}
		else { Done(); return; }
		Info(String.Format("busview %d: %s pitch %.0f", k, Where(mo), mo.pitch));
	}
	// =============================================================================================================
	// The companies (task map30-company; map30.zs Map30Company, tools/map_asyouwere.py COMPANY AND FIGHTS). The
	// companies: 0 YELLOW's NOW (3310, frame 106), 1 PINK's NOW (3311, 107), 2 PINK's THEN (3312, 127).
	// =============================================================================================================
	Map30Company mc;
	static int CoTime(int c) { return c == 2 ? AjarThen.T_THEN : AjarThen.T_NOW; }
	static string CoName(int c) { return c == 0 ? "YELLOW's NOW" : c == 1 ? "PINK's NOW" : "PINK's THEN"; }
	void Hunting(Actor mo, bool on)
	{
		if (on) mo.player.cheats &= ~CF_NOTARGET;
		else mo.player.cheats |= CF_NOTARGET;
	}
	bool AtHome(int i) { Actor a = mc.mon[i]; return a && (a.pos.xy - (mc.hx[i], mc.hy[i])).Length() < 1 && !a.bInvisible && !mc.isAway[i]; }
	bool InLimbo(int i) { Actor a = mc.mon[i]; return a && mc.isAway[i] && a.bInvisible && a.bDormant && TimeOf(a) == AjarThen.T_AFTER; }
	// company c's living: how many, away (in limbo), at home (on their spots)
	void CoState(int c, out int live, out int away, out int home)
	{
		live = away = home = 0;
		for (int i = 0; i < mc.mon.Size(); i++)
		{
			if (mc.monCo[i] != c || !mc.mon[i] || mc.mon[i].health <= 0) continue;
			live++;
			if (InLimbo(i)) away++;
			if (AtHome(i)) home++;
		}
	}
	string CoS(int c) { int l, a, hm; CoState(c, l, a, hm); return String.Format("%s %d living, %d away, %d home", CoName(c), l, a, hm); }
	int AmbHeld(int c, int cause, out int n)
	{
		int k = 0;
		n = 0;
		for (int j = 0; j < mc.amb.Size(); j++)
		{
			if (mc.ambCo[j] != c || !mc.amb[j]) continue;
			n++;
			if (mc.amb[j].args[0] == cause) k++;
		}
		return k;
	}
	bool InAny(Array<Actor> l, int t, double x1, double y1, double x2, double y2)
	{
		for (int i = 0; i < l.Size(); i++) if (l[i] && l[i].health > 0 && InBox(l[i], t, x1, y1, x2, y2)) return true;
		return false;
	}
	// one of l, living, within AT_HIM of him and in his sight: it has come at him
	const AT_HIM = 384;       // (the hall's mouth is 660 from frame a, the market's gateways 500 and more from the foyer)
	bool AtHim(Array<Actor> l, Actor mo)
	{
		for (int i = 0; i < l.Size(); i++)
			if (l[i] && l[i].health > 0 && l[i].Distance2D(mo) < AT_HIM && l[i].CheckSight(mo)) return true;
		return false;
	}
	string All(Array<Actor> l)
	{
		string s = ";";
		for (int i = 0; i < l.Size(); i++)
			s = s .. (l[i] ? String.Format(" %s %d (%d,%d)", l[i].GetClassName(), l[i].health, l[i].pos.x, l[i].pos.y) : " gone");
		return s;
	}
	string Nearest(Array<Actor> l, Actor mo)
	{
		Actor b = null;
		for (int i = 0; i < l.Size(); i++) if (l[i] && l[i].health > 0 && (!b || l[i].Distance3D(mo) < b.Distance3D(mo))) b = l[i];
		return b ? String.Format("nearest %s %s %s", b.GetClassName(), Where(b), b.target ? "hunting" : "idle") : "none living";
	}

	// --- 1: the companies' counts (skill 3) -------------------------------------------------------------------------
	void CompanyCounts()
	{
		int placed[3], amb[3];
		int wrong = 0, before = 0, after = 0;
		for (int c = 0; c < 3; c++)
		{
			placed[c] = 0; amb[c] = 0;
			let it = level.CreateActorIterator(Map30Company.TidOf(c));
			Actor a;
			while (a = it.Next())
			{
				if (a is "AjarAmbush") amb[c]++;
				else if (a.bIsMonster && a.health > 0) placed[c]++;
				else continue;
				if (TimeOf(a) != CoTime(c)) wrong++;
			}
		}
		let ti = ThinkerIterator.Create("Actor");
		Actor b;
		while (b = Actor(ti.Next()))
		{
			if (!(b.bIsMonster || b is "AjarAmbush")) continue;
			if (TimeOf(b) == AjarThen.T_BEFORE) before++;
			if (TimeOf(b) == AjarThen.T_AFTER && b.bIsMonster && b.tid == AjarLeakHandler.DOOMS) after++;
		}
		string s = String.Format("YELLOW's NOW %d + %d ambushers, PINK's NOW %d + %d, PINK's THEN %d + %d; at another time %d", placed[0], amb[0], placed[1], amb[1], placed[2], amb[2], wrong);
		int skill = CVar.GetCVar("skill").GetInt();
		// the generator's counts (tools/udmf.py _skills thins Doom's monsters and the ambushers by kind in the order
		// placed: skill 1 every second, skill 2 three in four), reckoned from MAP30.wad's things with the companies' ids
		// and their skill flags (task map30-end); 4 as 3
		if (skill == 2 || skill == 3)
			Check("companiesByLineSkill" .. (skill + 1), placed[0] == 32 && amb[0] == 10 && placed[1] == 36 && amb[1] == 0 && placed[2] == 12 && amb[2] == 6 && wrong == 0, s);
		else if (skill == 1)
			Check("companiesByLineSkill2", placed[0] == 23 && amb[0] == 8 && placed[1] == 30 && amb[1] == 0 && placed[2] == 9 && amb[2] == 4 && wrong == 0, s);
		else if (skill == 0)
			Check("companiesByLineSkill1", placed[0] == 17 && amb[0] == 5 && placed[1] == 19 && amb[1] == 0 && placed[2] == 5 && amb[2] == 3 && wrong == 0, s);
		else Info(String.Format("companies on skill %d: %s", skill + 1, s));
		Check("nobodyBefore", before == 0, String.Format("%d", before));
		Check("afterTenantsAsBuilt", after == 14, String.Format("%d", after));
		Check("companyHandler", mc && mc.ready && mc.stands == 7, mc ? String.Format("lines %x, %d monsters, %d ambushers", mc.stands, mc.mon.Size(), mc.amb.Size()) : "none");
	}

	// --- 12: every spot on free floor in its place, and of a line ------------------------------------------------------
	int CountIn(int c, int t, double x1, double y1, double x2, double y2, bool ambushers, name cls = 'None')
	{
		int n = 0;
		let it = level.CreateActorIterator(Map30Company.TidOf(c));
		Actor a;
		while (a = it.Next())
		{
			if (ambushers != (a is "AjarAmbush") || (!ambushers && !a.bIsMonster)) continue;
			if (cls != 'None' && a.GetClassName() != cls) continue;
			if (InBox(a, t, x1, y1, x2, y2)) n++;
		}
		return n;
	}
	int Pickups(class<Actor> cls, double x, double y, int t, double r = 40)
	{
		int n = 0;
		let it = ThinkerIterator.Create(cls);
		Actor a;
		while (a = Actor(it.Next())) if (!Inventory(a).owner && TimeOf(a) == t && (a.pos.xy - (x, y + Y(t))).Length() < r) n++;
		return n;
	}
	Line LineNear(double x, double y)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			Vector2 m = l.v1.p + l.delta / 2;
			if ((m - (x, y)).Length() < 2) return l;
		}
		return null;
	}
	void Spots(Actor mo)
	{
		if (T() != 2) return;
		int n = 0, bad = 0, tid = 0;
		string why = "";
		for (int c = 0; c < 3; c++)
		{
			let it = level.CreateActorIterator(Map30Company.TidOf(c));
			Actor a;
			Array<Actor> all;
			while (a = it.Next()) all.Push(a);
			for (int i = 0; i < all.Size(); i++)
			{
				a = all[i];
				let am = AjarAmbush(a);
				if (!am && !a.bIsMonster) continue;
				n++;
				bool ok = TimeOf(a) == CoTime(c);
				string what = a.GetClassName();
				if (am)
				{
					ok = ok && am.args[0] == (c == 0 ? 12 : 14);
					class<Actor> cls = AjarHandler.AmbushClass(am.args[1]);
					Actor tm = cls ? Actor.Spawn(cls, (am.pos.xy, am.floorz)) : null;
					ok = ok && tm && tm.TestMobjLocation() && tm.ceilingz - tm.floorz >= tm.height;
					what = String.Format("ambusher %s", tm ? tm.GetClassName() : 'None');
					if (tm) { tm.ClearCounters(); tm.Destroy(); }
				}
				else
				{
					bool high = a.bFloat && a.bNoGravity;
					ok = ok && a.TestMobjLocation() && a.ceilingz - a.pos.z >= a.height && (high ? a.pos.z >= a.floorz + 150 : abs(a.pos.z - a.floorz) < 1);
				}
				if (!ok) { bad++; if (bad <= 6) why = why .. String.Format(" %s %s of %s;", what, Where(a), CoName(c)); }
			}
		}
		Check("companySpotsOnFreeFloorByLine", n == 96 && bad == 0, String.Format("%d things, %d bad:%s", n, bad, why));
		// the places named in the design
		Check("greetingInX1", CountIn(0, AjarThen.T_NOW, 2480, -256, 2800, 0, false) == 3, String.Format("%d", CountIn(0, AjarThen.T_NOW, 2480, -256, 2800, 0, false)));
		Check("blueTakenInX1AndTheHall", CountIn(0, AjarThen.T_NOW, 2480, -256, 2800, 0, true) == 5 && CountIn(0, AjarThen.T_NOW, 2400, -368, 2560, -272, true) == 5,
			String.Format("X1 %d, the hall %d", CountIn(0, AjarThen.T_NOW, 2480, -256, 2800, 0, true), CountIn(0, AjarThen.T_NOW, 2400, -368, 2560, -272, true)));
		Check("nestsX2X3", CountIn(0, AjarThen.T_NOW, 2528, -1008, 2848, -752, false) == 7 && CountIn(1, AjarThen.T_NOW, 2592, -1776, 2848, -1456, false) == 4
			&& CountIn(2, AjarThen.T_THEN, 2592, -1776, 2848, -1456, false) == 3,
			String.Format("X2 %d, X3 NOW %d, X3 THEN %d", CountIn(0, AjarThen.T_NOW, 2528, -1008, 2848, -752, false), CountIn(1, AjarThen.T_NOW, 2592, -1776, 2848, -1456, false), CountIn(2, AjarThen.T_THEN, 2592, -1776, 2848, -1456, false)));
		// the back exit's three, their backs to L3's approach (from the north: they face south)
		int backs = 0, l3 = 0;
		let it2 = level.CreateActorIterator(Map30Company.TidOf(0));
		Actor b;
		while (b = it2.Next())
		{
			if (!b.bIsMonster || !InBox(b, AjarThen.T_NOW, 976, -3600, 1104, -3104)) continue;
			l3++;
			if (Actor.absangle(b.angle, 270) < 1) backs++;
		}
		Check("backExitThreeBacksToL3", l3 == 3 && backs == 3, String.Format("%d in L3, %d facing south", l3, backs));
		int cacos = 0;
		it2 = level.CreateActorIterator(Map30Company.TidOf(1));
		while (b = it2.Next()) if (b is "Cacodemon" && TimeOf(b) == AjarThen.T_NOW && b.pos.y < -3600 && b.pos.z >= b.floorz + 150) cacos++;
		Check("cacodemonsHighOverTheSouthEnd", cacos == 3, String.Format("%d", cacos));
		Check("baronUnderTheClock", CountIn(1, AjarThen.T_NOW, 3100, -3450, 3220, -3400, false, 'BaronOfHell') == 1);
		Check("yellowTakenInsideTheGateways", CountIn(2, AjarThen.T_THEN, 2416, -3616, 2560, -3232, true) == 6, String.Format("%d", CountIn(2, AjarThen.T_THEN, 2416, -3616, 2560, -3232, true)));
		// the town's own supplies by time: the first-aid post open THEN and BEFORE (two medikits), shut NOW; the fire point's berserk THEN
		int kN = Pickups("Medikit", 2560, -3090, AjarThen.T_NOW), kT = Pickups("Medikit", 2560, -3090, AjarThen.T_THEN), kB = Pickups("Medikit", 2560, -3090, AjarThen.T_BEFORE);
		double sN = CZ(2560, -3096), sT = CZ(2560, -3096 + OFF), sB = CZ(2560, -3096 + 2 * OFF);
		Check("aidPostOpenByDay", kN == 0 && kT == 2 && kB == 2 && sN == 48 && sT == 124 && sB == 124, String.Format("medikits NOW %d THEN %d BEFORE %d; shutter NOW %.0f THEN %.0f BEFORE %.0f", kN, kT, kB, sN, sT, sB));
		int bN = Pickups("Berserk", 2000, -3536, AjarThen.T_NOW), bT = Pickups("Berserk", 2000, -3536, AjarThen.T_THEN), bB = Pickups("Berserk", 2000, -3536, AjarThen.T_BEFORE);
		Line gN = LineNear(2000, -3520), gT = LineNear(2000, -3520 + OFF), gB = LineNear(2000, -3520 + 2 * OFF);
		bool glass = gN && gT && gB && (gN.flags & Line.ML_BLOCKING) && !(gT.flags & Line.ML_BLOCKING) && (gB.flags & Line.ML_BLOCKING)
			&& TexMan.GetName(gT.sidedef[0].GetTexture(Side.mid)) ~== "AJ29FH" && !(TexMan.GetName(gN.sidedef[0].GetTexture(Side.mid)) ~== "AJ29FH");
		Check("firePointBrokenThenOnly", bN == 0 && bT == 1 && bB == 0 && glass, String.Format("berserk NOW %d THEN %d BEFORE %d; glass %s %s %s", bN, bT, bB,
			gN ? TexMan.GetName(gN.sidedef[0].GetTexture(Side.mid)) : "-", gT ? TexMan.GetName(gT.sidedef[0].GetTexture(Side.mid)) : "-", gB ? TexMan.GetName(gB.sidedef[0].GetTexture(Side.mid)) : "-"));
		Done();
	}

	// --- 13: the rule: a company is its line's ------------------------------------------------------------------------
	Actor zk, pk, barrel;
	int corpses0, adopted0, blocked;
	Inventory drop;
	void TakeOrHang(Actor mo, int id) { Front(mo, id); PressUse(mo); }
	void Rule(Actor mo)
	{
		int l, a, hm, l2, a2, h2, l3, a3, h3, n;
		switch (step)
		{
		case 0:     // a corpse of each line's: one of YELLOW's NOW (it drops a clip), one of PINK's THEN
			if (T() != 1) break;
			for (int i = 0; i < mc.mon.Size(); i++)
			{
				if (!zk && mc.monCo[i] == 0 && mc.mon[i] is "ZombieMan") zk = mc.mon[i];
				if (!pk && mc.monCo[i] == 2 && mc.mon[i] is "DoomImp") pk = mc.mon[i];
			}
			corpses0 = th.corpses.Size();
			if (zk) zk.DamageMobj(null, null, 1000, 'None');
			if (pk) pk.DamageMobj(null, null, 1000, 'None');
			Next();
			break;
		case 1:
			if (T() != 40) break;
			for (int i = 0; i < mc.items.Size(); i++) if (mc.itemCo[i] == 0) drop = Inventory(mc.items[i]);
			Check("killedThenNoOldBonesNow", pk && pk.health <= 0 && th.corpses.Size() == corpses0, String.Format("stand-ins and bones %d, were %d", th.corpses.Size(), corpses0));
			Check("aDropOfYellowsNow", zk && zk.health <= 0 && drop != null, drop ? drop.GetClassName() .. " " .. Where(drop) : "none");
			TakeOrHang(mo, 126);           // YELLOW down, THEN
			Next();
			break;
		case 2:
			if (T() == 5)
			{
				CoState(0, l, a, hm); CoState(1, l2, a2, h2); CoState(2, l3, a3, h3);
				Check("yellowTakenThen", h.carried == yellow && !F(106).door && mc && !mc.LineStands(0) && mc.LineStands(1) && mc.LineStands(2), h.said);
				Check("yellowsNowAway", l > 0 && a == l, CoS(0));
				Check("yellowsNowCorpseAndDropHidden", zk.bInvisible && drop && drop.bInvisible && !drop.bSpecial);
				Check("yellowsNowAmbushersHeld", AmbHeld(0, 0, n) == 10 && n == 10, String.Format("%d of %d held", AmbHeld(0, 0, n), n));
				Check("pinksStay", a2 == 0 && h2 == l2 && a3 == 0 && h3 == l3 && l2 == 36 && !pk.bInvisible, CoS(1) .. "; " .. CoS(2));
				TakeOrHang(mo, 129);       // YELLOW into h2 (THEN): b NOW stays empty
			}
			else if (T() == 8)
			{
				Check("yellowHomeLineStillDown", !h.carried && yellow.frame == F(129) && !F(106).door && !mc.LineStands(0), h.said .. "; " .. Old(106));
				h.keepAmbushers = true;
				adopted0 = mc.mon.Size();  // (PINK's THEN, YELLOW first taken, may come meanwhile: theirs is not counted)
				TakeOrHang(mo, 105);       // BLUE first taken while YELLOW's line is down
			}
			else if (T() == 9)
			{
				Check("blueTakenLineDown", h.carried == blue, h.said);
				Next();
			}
			break;
		case 3:
			if (T() == 240)
			{
				CoState(0, l, a, hm);
				int came = 0;
				for (int i = adopted0; i < mc.mon.Size(); i++) if (mc.monCo[i] == 0) came++;
				Check("heldAmbushersDoNotCome", came == 0 && AmbHeld(0, 0, n) == 10 && n == 10 && a == l, String.Format("YELLOW's NOW came %d (all adopted %d); held %d of %d; %s", came, mc.adopted, AmbHeld(0, 0, n), n, CoS(0)));
				TakeOrHang(mo, 105);       // BLUE back in a
			}
			else if (T() == 243) TakeOrHang(mo, 129);      // YELLOW out of h2
			else if (T() == 246)
			{
				// a thing on one spot: that one waits
				blocked = -1;
				for (int i = 0; i < mc.mon.Size() && blocked < 0; i++) if (mc.monCo[i] == 0 && mc.mon[i].health > 0 && !(mc.mon[i] is "Cacodemon")) blocked = i;
				barrel = Actor.Spawn("ExplosiveBarrel", (mc.hx[blocked], mc.hy[blocked], mc.hz[blocked]));
				TakeOrHang(mo, 126);       // YELLOW hung back into b (THEN)
				Next();
			}
			break;
		case 4:
			if (T() != 5) break;
			CoState(0, l, a, hm);
			Check("yellowBackLineStands", yellow.frame == F(126) && OldIn(106, yellow, 40, 204) && mc.LineStands(0), h.said .. "; " .. Old(106));
			Check("yellowsBackOnTheirSpots", hm == l - 1 && a == 1 && InLimbo(blocked), CoS(0) .. String.Format("; the blocked one %s", Where(mc.mon[blocked])));
			Check("yellowsCorpseAndDropBack", !zk.bInvisible && zk.health <= 0 && drop && !drop.bInvisible && drop.bSpecial);
			Check("yellowsAmbushersBack", AmbHeld(0, 12, n) == 10 && n == 10, String.Format("%d of %d", AmbHeld(0, 12, n), n));
			if (barrel) barrel.Destroy();
			Next();
			break;
		case 5:
			if (T() != 5) break;
			Check("blockedOneBackWhenFree", AtHome(blocked), Where(mc.mon[blocked]));
			Check("killedStaysKilled", zk.health <= 0 && pk.health <= 0);
			TakeOrHang(mo, 147);           // PINK down, BEFORE
			Next();
			break;
		case 6:
			if (T() != 5) break;
			CoState(0, l, a, hm); CoState(1, l2, a2, h2); CoState(2, l3, a3, h3);
			Check("pinkTakenBefore", h.carried == pink && !F(107).door && !F(127).door && !mc.LineStands(1) && !mc.LineStands(2) && mc.LineStands(0), h.said);
			Check("pinksNowAndThenAway", l2 > 0 && a2 == l2 && l3 > 0 && a3 == l3 && pk.bInvisible, CoS(1) .. "; " .. CoS(2));
			Check("yellowsStay", a == 0 && hm == l, CoS(0));
			TakeOrHang(mo, 147);           // PINK hung back
			Next();
			break;
		case 7:
			if (T() != 5) break;
			CoState(1, l2, a2, h2); CoState(2, l3, a3, h3);
			Check("pinksBack", mc.LineStands(1) && mc.LineStands(2) && a2 == 0 && h2 == l2 && a3 == 0 && h3 == l3, CoS(1) .. "; " .. CoS(2));
			Check("pinksDeadStayDeadNoBones", pk.health <= 0 && !pk.bInvisible && th.corpses.Size() == corpses0, String.Format("bones %d", th.corpses.Size()));
			Info(String.Format("company flips %d", mc.flips));
			Done();
			Next();
			break;
		}
	}

	// --- 14: the greeting: him in the square NOW in BLUE's view; X1's imps come out through BLUE ------------------------
	Array<Actor> watch;
	int seenAtSpawn, cameN, n0;
	void Greeting(Actor mo)
	{
		if (step == 0 && T() == 1)
		{
			Hunting(mo, true);
			for (int i = 0; i < mc.mon.Size(); i++) if (mc.monCo[i] == 0 && InPlace(mc.mon[i], 4, AjarThen.T_NOW)) watch.Push(mc.mon[i]);
			Pose(mo, 1952, 330, 270);
			Next();
		}
		else if (step == 1)
		{
			if (Upto(InAny(watch, AjarThen.T_NOW, 1664, 64, 2400, 656), 1050, "greetingOutThroughBlue", String.Format("%d imps of X1; ", watch.Size()) .. Nearest(watch, mo)))
				Done();
		}
	}

	// --- 15: BLUE first taken (NOW) and YELLOW first taken (THEN): the companies come unseen, and come at him ------------
	// count the company's monsters made since n0 (its ambushers'); whether he saw each as it came
	int Came(int c)
	{
		int k = 0;
		for (int i = n0; i < mc.mon.Size(); i++)
		{
			if (mc.monCo[i] != c) continue;
			k++;
			if (watch.Find(mc.mon[i]) == watch.Size())
			{
				watch.Push(mc.mon[i]);
				if (mc.mon[i].CheckSight(players[consoleplayer].mo)) seenAtSpawn++;
			}
		}
		return k;
	}
	void Taken(Actor mo)
	{
		switch (step)
		{
		case 0:
			if (T() != 1) break;
			Hunting(mo, true);
			h.keepAmbushers = true;
			// the placed companies out: the ambushers' own way is tried, not the street's fight (awake, the exchange
			// and the archway see him through the gateway, come up the street and fight the hall's in crossfire)
			for (int i = 0; i < mc.mon.Size(); i++) if (mc.mon[i]) { mc.mon[i].ClearCounters(); mc.mon[i].Destroy(); }
			n0 = mc.mon.Size();
			TakeOrHang(mo, 105);
			Check("blueTakenNow", h.carried == blue, h.said);       // he stays before frame a, as in play: out of the
			// gateway's line (standing in it he is seen from the street, and those who shoot stop there and shoot)
			Next();
			break;
		case 1:
			Upto(Came(0) == 10, 300, "blueTakenCompanyCame", String.Format("%d came, %d seen as they came", Came(0), seenAtSpawn));
			break;
		case 2:
			if (T() == 1)
			{
				Check("blueTakenUnseen", seenAtSpawn == 0, String.Format("%d", seenAtSpawn));
				Check("blueTakenTheirLine", mc.adopted == 10, String.Format("adopted %d", mc.adopted));
				watch.Clear();          // those of the hall (their spots), out by its mouth
				for (int i = n0; i < mc.mon.Size(); i++) if (mc.monCo[i] == 0 && mc.hx[i] < 2560 && mc.hy[i] < -260) watch.Push(mc.mon[i]);
			}
			// (at him: in the square, or up to the square's fence or in the gateway in his sight: Doom's monsters walk
			// straight at him, so most stop at the railings beside the gateway and shoot through them)
			Upto(InAny(watch, AjarThen.T_NOW, 1664, 64, 2400, 656) || AtHim(watch, mo), 1500, "blueTakenCompanyAtHim", String.Format("%d from the hall; ", watch.Size()) .. Nearest(watch, mo) .. All(watch));
			break;
		case 3:
			if (T() == 1) TakeOrHang(mo, 105);       // BLUE back
			else if (T() == 3)
			{
				watch.Clear();
				seenAtSpawn = 0;
				n0 = mc.mon.Size();
				TakeOrHang(mo, 126);                   // YELLOW down THEN: he stays at b while they come (as in play: 20..45
				Check("yellowTakenThen", h.carried == yellow, h.said);      // tics, and b is 600 from the foyer)
				Next();
			}
			break;
		case 4:
			Upto(Came(2) == 6, 300, "yellowTakenCompanyCame", String.Format("%d came, %d seen as they came", Came(2), seenAtSpawn));
			break;
		case 5:
			if (T() == 1)
			{
				Check("yellowTakenUnseen", seenAtSpawn == 0, String.Format("%d", seenAtSpawn));
				Pose(mo, 1900, -3344 + OFF, 0);    // then in the foyer, facing the street
			}
			if (Upto(InAny(watch, AjarThen.T_THEN, 1808, -3568, 2048, -3120) || AtHim(watch, mo), 1500, "yellowTakenCompanyAtHim", String.Format("%d; ", watch.Size()) .. Nearest(watch, mo) .. All(watch)))     // (in the foyer, or at its doors in his sight)
				Done();
			break;
		}
	}

	// --- 16: the nests: him in the auditorium's aisle NOW, X2's out by b; him in the market NOW, X3's out by c -----------
	void Nests(Actor mo)
	{
		switch (step)
		{
		case 0:
			if (T() != 1) break;
			Hunting(mo, true);
			for (int i = 0; i < mc.mon.Size(); i++) if (mc.monCo[i] == 0 && InPlace(mc.mon[i], 5, AjarThen.T_NOW)) watch.Push(mc.mon[i]);
			Front(mo, 106, 140);
			Next();
			break;
		case 1:
			Upto(InAny(watch, AjarThen.T_NOW, 1104, -3584, 1648, -3104), 1200, "nestX2OutThroughB", String.Format("%d of X2; ", watch.Size()) .. Nearest(watch, mo));
			break;
		case 2:
			if (T() != 1) break;
			watch.Clear();
			for (int i = 0; i < mc.mon.Size(); i++) if (mc.monCo[i] == 1 && InPlace(mc.mon[i], 6, AjarThen.T_NOW)) watch.Push(mc.mon[i]);
			Pose(mo, 3180, -3424, 0);             // up the clock's aisle to c, past the baron (X3 sees him through c)
			Next();
			break;
		case 3:
			// seen, he steps back up the aisle (standing at c he is in the way out of it: AjarSense's RoomBeyond)
			if (T() == 35) Pose(mo, 3160, -3320, VectorAngle(60, -104));
			if (Upto(InAny(watch, AjarThen.T_NOW, 2416, -3744, 3216, -3104), 1200, "nestX3OutThroughC", String.Format("%d of X3; ", watch.Size()) .. Nearest(watch, mo)))
				Done();
			break;
		}
	}

	// --- 17: the bus: a chaser does not pass the squeeze; shots through a doorway between two times (measured) ----------
	Actor imp, zom;
	double maxY;
	int ph0, woke;
	void BusFight(Actor mo)
	{
		switch (step)
		{
		case 0:
			if (T() != 1) break;
			mc.TakeOut();
			Hunting(mo, true);
			Pose(mo, 2240, 744, 270);             // NOW, in doorway 2's vestibule (behind its squeeze)
			imp = Actor.Spawn("DoomImp", (2240, 560, 0));
			imp.ChangeTid(Map30Company.TidOf(0));   // (no stand-in of then.zs's)
			imp.target = mo;
			imp.SetState(imp.SeeState);
			maxY = -1e9;
			Next();
			break;
		case 1:
			if (imp && imp.health > 0) maxY = max(maxY, imp.pos.y);
			if (T() == 420)
			{
				Check("busSqueezeHoldsAChaser", imp && imp.health > 0 && maxY < 712 && TimeOf(imp) == AjarThen.T_NOW, String.Format("the imp's furthest y %.0f; %s; he %s", maxY, Where(imp), Where(mo)));
				Info(String.Format("bus: his health %d (god mode) after the imp's 420 tics", mo.health));
				if (imp) { imp.ClearCounters(); imp.Destroy(); }
				Next();
			}
			break;
		case 2:
			if (T() != 1) break;
			// a zombieman THEN on the square before doorway 2, facing it; he NOW in its vestibule, facing the doorway's
			// portal (it shows THEN's side, looking south)
			zom = Actor.Spawn("ZombieMan", (2240, 600 + OFF, 0));
			zom.ChangeTid(Map30Company.TidOf(2));
			zom.angle = 90;
			Pose(mo, 2240, 744, 90);
			woke = -1;
			Next();
			break;
		case 3:
			if (woke < 0 && zom.target == mo) woke = T();
			if (T() == 200)
			{
				Info(String.Format("bus: zombieman THEN %s, he NOW %s; it sees him %d, he sees it %d; it woke by its own look %s",
					Where(zom), Where(mo), zom.CheckSight(mo), mo.CheckSight(zom), woke >= 0 ? String.Format("at %d tics", woke) : "no"));
				int hp = zom.health;
				double p = mo.AimLineAttack(90, 2048);
				mo.LineAttack(90, 2048, p, 5, 'Hitscan', "BulletPuff");
				int hit1 = hp - zom.health;
				hp = zom.health;
				double ang = mo.AngleTo(zom);
				p = mo.AimLineAttack(ang, 2048);
				mo.LineAttack(ang, 2048, p, 5, 'Hitscan', "BulletPuff");
				int hit2 = hp - zom.health;
				Info(String.Format("bus: his shot north through the doorway hits it: %d damage; aimed by AngleTo (%.0f): %d damage", hit1, ang, hit2));
				Check("busShotsMeasured", true);
				// its shots: he mortal for 350 tics, his health 1000
				mo.player.cheats &= ~CF_GODMODE;
				mo.A_SetHealth(1000);
				ph0 = mo.health;
				zom.health = 1000;
				zom.target = mo;
				zom.SetState(zom.SeeState);
				Next();
			}
			break;
		case 4:
			if (T() == 350)
			{
				Info(String.Format("bus: the zombieman THEN shooting at him NOW through doorway 2 for 350 tics: %d damage; it %s", ph0 - mo.health, Where(zom)));
				mo.player.cheats |= CF_GODMODE;
				mo.A_SetHealth(100);
				Done();
				Next();
			}
			break;
		}
	}

	// --- 18: views of the fights (screenshots, smoke_MAP30_18.cfg: one each 280 tics) ----------------------------------
	void FightViews(Actor mo)
	{
		if (T() == 0)
		{
			int v = step;
			string what = "";
			switch (v)
			{
			case 0: Hunting(mo, true); Pose(mo, 1952, 330, 270); what = "the square NOW: the greeters out of BLUE"; break;
			case 1: h.keepAmbushers = true; TakeOrHang(mo, 105); Pose(mo, 2290, 360, 270); what = "the gateway from the square, BLUE taken"; break;
			case 2: Hunting(mo, false); TakeOrHang(mo, 105); Pose(mo, 2200, -720, 300); what = "the exchange (R1)"; break;
			case 3: Pose(mo, 2200, -1060, 290); what = "the archway (R2)"; break;
			case 4: Pose(mo, 2224, -3150, 270, -14); what = "the south street, the cacodemons over its end"; break;
			case 5: Pose(mo, 2440, -3424, 0); what = "the market NOW, the baron under the clock"; break;
			case 6: Pose(mo, 2028, -3344, 180); what = "the foyer NOW"; break;
			case 7: Pose(mo, 1630, -3344, 180); what = "the auditorium NOW"; break;
			case 8: Hunting(mo, true); Front(mo, 106, 140); what = "b, the nest X2 coming out"; break;
			case 9: Hunting(mo, false); Pose(mo, 1040, -3150, 270); what = "the back exit from L3"; break;
			case 10: Pose(mo, 2440, -3424 + OFF, 0); what = "the market THEN"; break;
			case 11: Hunting(mo, true); TakeOrHang(mo, 126); Pose(mo, 1900, -3344 + OFF, 0); what = "the Palace's foyer and front THEN, YELLOW taken"; break;
			case 12: Hunting(mo, false); Pose(mo, 2560, -3200 + OFF, 90); what = "the first-aid post THEN (open)"; break;
			case 13: Pose(mo, 2560, -3200, 90); what = "the first-aid post NOW (shut)"; break;
			case 14: Pose(mo, 2000, -3430 + OFF, 270, 10); what = "the fire point THEN (broken, the berserk pack)"; break;
			case 15: Pose(mo, 2000, -3430, 270, 10); what = "the fire point NOW (whole)"; break;
			case 16: Pose(mo, 2224, -1900 + 2 * OFF, 270); what = "BEFORE's street (empty)"; break;
			default: Done(); return;
			}
			Info(String.Format("fightview %d: %s; %s", v, what, Where(mo)));
		}
		else if (T() >= 279) Next();
	}

	// --- 49: the ammunition on the way (task map30-ammo-way): the market's company NOW, the box by b, the launcher AFTER ---
	// The street's company fights him (god mode) while he stands along the street and shoots, and the market's comes out at him.
	const HALL_X = 2416;                       // the market hall's west wall, the gateways' inner edge
	Array<double> watchX, watchY;
	Array<int> wokeAt;
	static const double STAND49[] = { 2240, -2300, 2240, -2700, 2240, -3050, 2224, -3296, 2224, -3424, 2224, -3552, 2224, -3720, 2100, -3344 };
	// (asleep: in its spawn state on its spot; a deaf one that has heard him has him for its target and sleeps on: Doom's A_Look)
	bool Sleeps(int i) { Actor a = watch[i]; return a && a.health > 0 && a.InStateSequence(a.CurState, a.SpawnState) && (a.pos.xy - (watchX[i], watchY[i])).Length() < 1; }
	int MarketAwake() { int n = 0; for (int i = 0; i < watch.Size(); i++) if (!Sleeps(i)) n++; return n; }
	string MarketS()
	{
		string s = "";
		for (int i = 0; i < watch.Size(); i++) if (!Sleeps(i))
			s = s .. String.Format(" %s of (%.0f,%.0f) at (%.0f,%.0f) from tic %d;", watch[i] ? String.Format("%s", watch[i].GetClassName()) : "gone", watchX[i], watchY[i],
				watch[i] ? watch[i].pos.x : 0, watch[i] ? watch[i].pos.y : 0, wokeAt[i]);
		return String.Format("%d of %d asleep on their spots;%s", watch.Size() - MarketAwake(), watch.Size(), s);
	}
	// a shot of his: its noise (P_NoiseAlert) and its bullet, at the nearest that hunts him in the street, else along ang
	void Shot49(Actor mo, double ang)
	{
		Actor best = null;
		for (int i = 0; i < mc.mon.Size(); i++)
		{
			Actor a = mc.mon[i];
			if (!a || a.health <= 0 || a.pos.x > 2400 || !a.CheckSight(mo)) continue;
			if (!best || a.Distance2D(mo) < best.Distance2D(mo)) best = a;
		}
		if (best) ang = mo.AngleTo(best);
		mo.SoundAlert(mo);
		mo.LineAttack(ang, 2048, best ? mo.AimLineAttack(ang, 2048) : 0, 10, 'Hitscan', "BulletPuff");
	}
	// how many of the market's two gateways NOW stop sight at the hall's edge (line id 3445 did, 2026-12-25 to 12-26)
	int SightShut()
	{
		bool shut[2];
		shut[0] = shut[1] = false;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.GetID(0) == 3445 && (l.flags & Line.ML_BLOCKSIGHT)) shut[l.v1.p.y < -3424 ? 0 : 1] = true;
		}
		return shut[0] + shut[1];
	}
	void HallAlone()                           // the hall's company alone from here
	{
		for (int i = mc.mon.Size() - 1; i >= 0; i--)
			if (mc.mon[i] && watch.Find(mc.mon[i]) == watch.Size()) { mc.mon[i].ClearCounters(); mc.mon[i].Destroy(); }
	}
	void AmmoWay(Actor mo)
	{
		for (int i = 0; i < watch.Size(); i++) if (!wokeAt[i] && !Sleeps(i)) wokeAt[i] = max(1, T());
		if (step && T() < 1) return;
		switch (step)
		{
		case 0:
			if (T() != 1) break;
			for (int i = 0; i < mc.mon.Size(); i++)
				if (mc.monCo[i] == 1 && InBox(mc.mon[i], AjarThen.T_NOW, HALL_X, -3744, 3216, -3104)) { watch.Push(mc.mon[i]); watchX.Push(mc.mon[i].pos.x); watchY.Push(mc.mon[i].pos.y); wokeAt.Push(0); }
			Check("marketDoorwaysOpenToSight", SightShut() == 0, String.Format("%d of the two gateways stop it", SightShut()));
			Check("marketsCompany", watch.Size() == 16 || CVar.GetCVar("skill").GetInt() < 2, String.Format("%d in the hall NOW", watch.Size()));
			Hunting(mo, true);
			Next();
			if (mode == 51) { step = 2; HallAlone(); }
			break;
		case 1:                                 // the street's fight, 4 s at each spot
		{
			int k = (T() - 1) / 140, n = STAND49.Size() / 2;
			if (k >= n)
			{
				int hunt = 0, dead = 0;
				for (int i = 0; i < mc.mon.Size(); i++) if (watch.Find(mc.mon[i]) == watch.Size()) { if (!mc.mon[i] || mc.mon[i].health <= 0) dead++; else if (!mc.mon[i].InStateSequence(mc.mon[i].CurState, mc.mon[i].SpawnState)) hunt++; }
				Info(String.Format("the street's fight: %d of the others dead, %d awake", dead, hunt));
				Check("marketComesOutAtTheStreetsFight", MarketAwake() * 2 > watch.Size() && dead + hunt > 5, MarketS());
				Next();
				step = 3;
				break;
			}
			if ((T() - 1) % 140 == 0) Pose(mo, STAND49[2 * k], STAND49[2 * k + 1], 270);
			if ((T() - 1) % 140 == 52) Info(String.Format("at (%.0f,%.0f), not a shot there yet: %d of %d awake%s", mo.pos.x, mo.pos.y, MarketAwake(), watch.Size(), Deaf49()));
			if ((T() - 1) % 140 > 52 && T() % 18 == 9) Shot49(mo, 270);
			break;
		}
		case 2:                                 // mode 51: he stands before the south gateway, not a shot fired
			if (T() == 1) { Info("before he stands there: " .. MarketS()); Pose(mo, 2240, -3552, 0); }
			if (T() == 35 || T() == 70 || T() == 175) Info(String.Format("%d s there: %d of %d awake", T() / 35, MarketAwake(), watch.Size()));
			if (T() == 350)
			{
				Check("marketWakesAtTheSightOfHim", MarketAwake() >= 4, MarketS());     // (7 of the 16 when this was written: those who see him there)
				Done();
				step = 9;
			}
			break;
		case 3:                                 // no box of shells by frame b NOW
			if (T() != 1) break;
			mc.TakeOut();
			watch.Clear(); watchX.Clear(); watchY.Clear(); wokeAt.Clear();
			Hunting(mo, false);
			Check("noShellBoxByB", Pickups("ShellBox", 1250, -3498, AjarThen.T_NOW, 8) == 0, String.Format("%d there", Pickups("ShellBox", 1250, -3498, AjarThen.T_NOW, 8)));
			Next();
			break;
		case 4:                                 // the launcher in the star's room AFTER, seen through its doorway, and taken
			if (T() == 1)
			{
				PoseT(mo, 1920, 1030, 90);
				Actor rl = null;
				int green = 0;
				let it = ThinkerIterator.Create("RocketLauncher");
				Actor a;
				while (a = Actor(it.Next()))
				{
					if (Inventory(a).owner || TimeOf(a) != AjarThen.T_AFTER) continue;
					Vector2 q = a.pos.xy - TPl(0, 0);
					if (q.x > 2112 && q.x < 2384 && q.y > 896 && q.y < 1152) green++;
					else if (q.x > 1700 && q.x < 2100) rl = a;
				}
				Check("launcherInTheStarsRoom", rl && green == 0 && mo.CheckSight(rl, SF_IGNOREVISIBILITY) && !mo.CountInv("RocketLauncher"), rl ? String.Format("%s, he %s sees it; the green room has %d", WhereP(rl), WhereP(mo), green) : "none");
				if (rl) { Vector2 q = rl.pos.xy; Go(q.x, q.y); }
			}
			else if (Arrived() || T() > 300)
			{
				Check("launcherTaken", mo.CountInv("RocketLauncher") == 1 && mo.CountInv("RocketAmmo") >= 2, String.Format("launcher %d, rockets %d; %s", mo.CountInv("RocketLauncher"), mo.CountInv("RocketAmmo"), WhereP(mo)));
				Done();
				Next();
			}
			break;
		}
	}
	// x, y, facing, pitch, time (4: the theatre's own coordinates, AFTER): what he sees on his way
	static const double AMMO_VIEWS[] = {
		2240, -2900, 300, 0, 0,     //  0 down the street before the picture house
		2240, -3120, 315, 0, 0,     //  1 on, the north gateway aslant
		2240, -3296, 0, 0, 0,       //  2 before the north gateway
		2240, -3424, 0, 0, 0,       //  3 between the two
		2240, -3552, 0, 0, 0,       //  4 before the south gateway
		2090, -3344, 0, 0, 0,       //  5 out of the picture house
		2384, -3296, 0, 0, 0,       //  6 on the north gateway's doorstep
		2450, -3296, 0, 0, 0,       //  7 inside
		2352, 1290, 270, 0, 4,      //  8 out of tunnel 1, down its steps
		2352, 1150, 240, 0, 4,      //  9 into the green room
		1600, -3536, 180, 4, 0,     // 10 the side aisle to frame b
		1380, -3536, 180, 8, 0 };   // 11 nearer
	void AmmoViews(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, i = 5 * v;
		if (i >= AMMO_VIEWS.Size()) { Done(); return; }
		int when = AMMO_VIEWS[i + 4];
		if (when == 4) { PoseT(mo, AMMO_VIEWS[i], AMMO_VIEWS[i + 1], AMMO_VIEWS[i + 2], AMMO_VIEWS[i + 3]); Info(String.Format("ammoview %d (shot %d): %s", v, v + 1, WhereP(mo))); }
		else LeftView(mo, v, AMMO_VIEWS[i], AMMO_VIEWS[i + 1], AMMO_VIEWS[i + 2], AMMO_VIEWS[i + 3], when, "ammoview");
	}
	string Deaf49() { int n = 0, t = 0, h = 0; for (int i = 0; i < watch.Size(); i++) if (watch[i]) { n += watch[i].bAmbush; if (watch[i].CurSector.SoundTarget) t++; if (watch[i].CheckSight(players[consoleplayer].mo)) h++; } return String.Format("; deaf %d, noise in the sector of %d, sight of him %d", n, t, h); }

	// --- 23: the places' ways (task map30-places; tools/places30.py) ---------------------------------------------------
	// Empty hands from tunnel 1's squeeze on (BLUE carried: through joint 1, no further); a demon and an imp led through
	// each joint, both ways; a hitscan and a projectile through each joint, both ways; sight through each, both ways
	// (AjarSight.DoorImage, the game's own rule for a hung door); no sound between the street and the places, nor
	// between the theatre and the hotel (two lines that stop it in each tunnel); the heap walked up, a demon led up it
	// and down; out of the room under the stage on foot; back from the kitchen to the landing on foot.
	Actor wm;
	Array<Actor> sleepers;
	Array<string> sleeperNames;
	int firstSave;
	Vector2 wB;
	// the joints' two sides: a spot in the passage a monster fits in, and his spot, far enough from the joint's line that
	// a monster coming through has room beyond it (AjarSense.RoomBeyond: else it waits for him to step back). On the
	// gallery's side his spot is on the gallery, 32 past the breach (Seize is 64 past it: loop.zs STEP_IN).
	Vector2 JointSide(int j, bool places, bool he = false)
	{
		if (j == 1) return places ? TPl(he ? 2240 : 2200, 1472) : (he ? 2416 : 2440, -2144 + AY);
		return places ? HPl(he ? -1664 : -1580, 1248) : (he ? 2720 : 2640, -2144 + AY);
	}
	double JointFacing(int j, bool places) { return (j == 1) == places ? 180 : 0; }
	void Lead(Actor mo, class<Actor> cls, Vector2 a, Vector2 b, double ang)
	{
		Pose(mo, b.x, b.y, ang);
		wB = b;
		wm = Actor.Spawn(cls, (a.x, a.y, FloorAt(a)));
		wm.angle = ang + 180;
		wm.target = mo;
		wm.SetState(wm.SeeState);
	}
	void Gone(Actor a) { if (a) { a.ClearCounters(); a.Destroy(); } }
	Actor Sleeper(class<Actor> cls, Vector2 p, string what)
	{
		Actor a = Actor.Spawn(cls, (p.x, p.y, FloorAt(p)));
		a.angle = 90;
		sleepers.Push(a);
		sleeperNames.Push(what);
		return a;
	}
	void ClearSleepers()
	{
		for (int i = 0; i < sleepers.Size(); i++) Gone(sleepers[i]);
		sleepers.Clear();
		sleeperNames.Clear();
	}
	bool Heard(int i) { return sleepers[i] && sleepers[i].target != null; }
	void PlaceWays(Actor mo)
	{
		static const string JN[] = { "", "Joint1", "Joint2" };
		if (step == 0)
		{
			if (T() != 1) return;
			Hunting(mo, true);
			UseBy(mo, 105);                         // BLUE down, NOW, by script; carried to the landing AFTER
			Check("waysBlueCarried", h.carried == blue, h.said);
			Pose(mo, 2440, -2144 + AY, 0);
			Next();
		}
		else if (step == 1)                         // walking east: through joint 1, not through the squeeze
		{
			if (T() == 0) Keys(WALKKEY);
			if (T() < 250) return;
			Keys();
			Check("carriedDoorThroughJoint1NotTheSqueeze", h.carried == blue && InT(mo, 2128, 1440, 2256, 1504), WhereP(mo) .. "; " .. h.said);
			UseBy(mo, 105);                         // hung back in a
			Check("waysBlueHungBack", blue.frame == F(105) && !h.carried, h.said);
			Next();
		}
		else if (step >= 2 && step <= 9)            // led: joint 1 then 2; from the places, from the town; a demon, an imp
		{
			int k = step - 2, j = 1 + k / 4;
			bool fromPlaces = (k / 2) % 2 == 0;
			class<Actor> cls = "Demon";
			if (k % 2) cls = "DoomImp";
			string what = String.Format("led%s%s%s", k % 2 ? "Imp" : "Demon", fromPlaces ? "OutOf" : "Into", j == 1 ? "Tunnel1" : "Tunnel3");
			if (T() == 1) Lead(mo, cls, JointSide(j, fromPlaces), JointSide(j, !fromPlaces, true), JointFacing(j, !fromPlaces));
			else if (T() > 1)
			{
				bool came = wm && wm.health > 0 && (wm.pos.xy - wB).Length() < 200;
				if (came || T() > 700)
				{
					Check(what, came, String.Format("it %s, he %s, after %d tics", WhereP(wm), WhereP(mo), T()));
					Gone(wm);
					Next();
				}
			}
		}
		else if (step >= 10 && step <= 13)          // shots: joint 1 then 2; he in the places, he in the town
		{
			int k = step - 10, j = 1 + k / 2;
			bool hePlaces = k % 2 == 0;
			Vector2 a = JointSide(j, !hePlaces), b = JointSide(j, hePlaces, true);
			string at = String.Format("%s%s", JN[j], hePlaces ? "FromThePlaces" : "FromTheTown");
			if (T() == 1)
			{
				Pose(mo, b.x, b.y, JointFacing(j, hePlaces));
				wm = Actor.Spawn("ZombieMan", (a.x, a.y, FloorAt(a)));
				wm.speed = 0;
				wm.health = 1000;
				wm.angle = JointFacing(j, !hePlaces);
			}
			else if (T() == 3)
			{
				int hp = wm.health;
				mo.LineAttack(mo.angle, 2048, 0, 5, 'Hitscan', "BulletPuff");
				Check("hitscanThrough" .. at, wm.health < hp, String.Format("%d damage; it %s, he %s", hp - wm.health, WhereP(wm), WhereP(mo)));
				firstSave = wm.health;
				mo.SpawnPlayerMissile("PlasmaBall", mo.angle);
			}
			else if (T() == 70)
			{
				Check("projectileThrough" .. at, wm && wm.health < firstSave, String.Format("%d damage; it %s", firstSave - wm.health, WhereP(wm)));
				Gone(wm);
				Next();
			}
		}
		else if (step == 14)                        // sight through each joint, each way
		{
			if (T() != 1) return;
			for (int j = 1; j <= 2; j++)
				for (int side = 0; side < 2; side++)
				{
					Vector2 a = JointSide(j, side == 0), b = JointSide(j, side != 0, true);
					Pose(mo, b.x, b.y, JointFacing(j, side != 0));
					Actor imp = Actor.Spawn("DoomImp", (a.x, a.y, FloorAt(a)));
					imp.angle = JointFacing(j, side == 0);
					bool seen; Vector2 img; Line src;
					[seen, img, src] = AjarSight.DoorImage(imp, mo);
					Check(String.Format("sightThrough%s%s", JN[j], side == 0 ? "FromThePlaces" : "FromTheTown"), seen && src != null,
						String.Format("the imp %s sees him %s: %d through line %d", WhereP(imp), WhereP(mo), seen, src ? src.Index() : -1));
					Gone(imp);
				}
			Next();
		}
		else if (step == 15)                        // a shot on the landing: the street hears it, the places do not
		{
			if (T() == 1)
			{
				Pose(mo, 2440, -2144 + AY, 180);
				Sleeper("DoomImp", (2300, -2400 + AY), "the street (the steps' foot)");
				Sleeper("DoomImp", TPl(2250, 1000), "the green room");
				Sleeper("DoomImp", TPl(-200, 1400), "the foyer");
				Sleeper("DoomImp", HPl(256, 300), "the lobby");
			}
			else if (T() == 3) mo.SoundAlert(mo);
			else if (T() == 75)
			{
				Check("landingShotHeardInTheStreet", Heard(0), sleeperNames[0]);
				Check("landingShotNotHeardInThePlaces", !Heard(1) && !Heard(2) && !Heard(3), String.Format("green room %d, foyer %d, lobby %d", Heard(1), Heard(2), Heard(3)));
				ClearSleepers();
				Next();
			}
		}
		else if (step == 16)                        // a shot in the stalls: the foyer hears it, the hotel does not
		{
			if (T() == 1)
			{
				PoseT(mo, 500, 448, 0);
				Sleeper("DoomImp", TPl(-200, 1400), "the foyer");
				Sleeper("DoomImp", HPl(256, 300), "the lobby");
				Sleeper("DoomImp", HPl(-1664, 700), "the kitchen");
			}
			else if (T() == 3) mo.SoundAlert(mo);
			else if (T() == 75)
			{
				Check("houseShotHeardInTheFoyer", Heard(0), sleeperNames[0]);
				Check("houseShotNotHeardInTheHotel", !Heard(1) && !Heard(2), String.Format("lobby %d, kitchen %d", Heard(1), Heard(2)));
				ClearSleepers();
				Next();
			}
		}
		else if (step == 17)                        // up the heap from the stalls onto the stage
		{
			if (T() == 1)
			{
				Hunting(mo, false);
				PoseT(mo, 900, 208, 0);
				GoT(984, 208); GoT(1032, 208); GoT(1080, 208); GoT(1128, 208); GoT(1250, 208);
			}
			else if (T() > 1) Upto(Arrived() && InT(mo, 1152, 0, 1792, 640) && abs(mo.pos.z - 64) < 1, 600, "upTheHeapOntoTheStage", WhereP(mo));
		}
		else if (step == 18 || step == 19)          // a demon led up the heap onto the stage; and down it
		{
			bool up = step == 18;
			if (T() == 1)
			{
				Hunting(mo, true);
				Lead(mo, "Demon", up ? TPl(800, 208) : TPl(1350, 208), up ? TPl(1350, 208) : TPl(800, 208), up ? 180 : 0);
			}
			else if (T() > 1)
			{
				// down: off the heap, in the stalls (west of the heap's aisle's east edge, on the floor or a seat row at 16; the
				// heap's first tread is 16 too, but east of x 944)
				bool there = wm && wm.health > 0 && (up ? InT(wm, 1104, 0, 1792, 640) && wm.pos.z > 63 : InT(wm, 0, 0, 940, 896) && wm.pos.z < 17);
				if (there || T() > 600)
				{
					Check(up ? "demonLedUpTheHeap" : "demonLedDownTheHeap", there, String.Format("it %s after %d tics", WhereP(wm), T()));
					Gone(wm);
					Next();
				}
			}
		}
		else if (step == 20)                        // out of the room under the stage on foot: the grate, the pit, the stalls
		{
			if (T() == 1)
			{
				Hunting(mo, false);
				PoseT(mo, 1300, 768, 180);
				Check("underTheStageFloor", abs(mo.pos.z + 64) < 1, WhereP(mo));
				GoT(1200, 768); GoT(1160, 768); GoT(1100, 768); GoT(1040, 700); GoT(950, 700);
			}
			else if (T() > 1) Upto(Arrived() && InT(mo, 880, 512, 1024, 896) && abs(mo.pos.z) < 1, 600, "outFromUnderTheStageOnFoot", WhereP(mo));
		}
		else if (step == 21)                        // back from the kitchen to the landing, on foot
		{
			if (T() == 1)
			{
				PoseH(mo, -1664, 700, 270);
				GoH(-1664, 600); GoH(-1664, 470); GoH(-1500, 470); GoH(-1500, 224); GoH(-1300, 224); GoH(-100, 224); GoH(300, 224);
				GoT(-150, 1808); GoT(176, 1808); GoT(176, 1700); GoT(176, 1500); GoT(128, 1150); GoT(128, 960); GoT(128, 448); GoT(930, 448);
				GoT(930, 208); GoT(984, 208); GoT(1032, 208); GoT(1080, 208); GoT(1128, 208); GoT(1250, 208); GoT(1632, 500); GoT(1632, 820);
				GoT(1632, 928); GoT(1632, 1024); GoT(2060, 1024); GoT(2200, 1024); GoT(2352, 1100); GoT(2352, 1250); GoT(2352, 1472); GoT(2170, 1472);
			}
			else if (T() > 1)
			{
				if (Arrived() && !fwd && mo.pos.x < 0) { mo.angle = 180; Keys(WALKKEY); }
				bool home = mo.pos.x > 2000;
				if (home || T() > 4000)
				{
					Keys();
					Check("backFromTheKitchenToTheLanding", home && mo.pos.x < 2512 && abs(mo.pos.z - 160) < 1 && TimeOf(mo) == AjarThen.T_AFTER, String.Format("%s after %d tics", WhereP(mo), T()));
					Next();
				}
			}
		}
		else if (step == 22) Done();
	}

	// --- 24: views of the places (screenshots, smoke_MAP30_24.cfg: one each 70 tics, posed half way between); 25 the
	// joints' views alone (for GLES, EXTRA="+vid_preferbackend 2": what is drawn through them) ----------------------------
	// (x, y, angle, pitch, where: 0 the town (NOW's coordinates AFTER), 1 the theatre (MAP03's), 2 the hotel (MAP02's))
	static const double PV[] = {
		2440, -2144, 0, 0, 0,       //  0 the landing: the breach's passage, joint 1 at its end
		2490, -2144, 0, 0, 0,       //  1 in the passage: through joint 1 into tunnel 1
		2240, 1472, 180, 0, 1,      //  2 tunnel 1 past joint 1, looking back through it: the passage, the landing
		2140, 1472, 0, 0, 1,        //  3 tunnel 1 at joint 1, looking east: its squeeze
		2352, 1490, 270, 10, 1,     //  4 tunnel 1's corner: the steps down
		2352, 1180, 90, -10, 1,     //  5 the steps from below
		2352, 1140, 270, 0, 1,      //  6 the break, into the green room
		2250, 940, 80, -6, 1,       //  7 the green room: the break in its north wall
		2090, 1024, 180, 0, 1,      //  8 the corridor from the green room's opening
		1280, 1030, 90, 0, 1,       //  9 dressing room 1 through its torn doorway
		1920, 1030, 90, 0, 1,       // 10 the star's room (RED's, two locks) through its torn doorway
		1632, 940, 270, 0, 1,       // 11 the wings: out onto the stage
		1600, 420, 180, 0, 1,       // 12 the house from the stage
		1230, 208, 180, 20, 1,      // 13 the heap from the stage's edge
		780, 208, 0, -8, 1,         // 14 the heap from the stalls
		1060, 768, 0, 0, 1,         // 15 the pit: the grate sunk, the room under the stage
		1350, 768, 180, 0, 1,       // 16 under the stage: the grate, the way out
		500, 700, 135, 0, 1,        // 17 the stalls toward their way into the foyer
		176, 1350, 90, 0, 1,        // 18 the foyer: tunnel 2's break in its north wall
		176, 1808, 180, 0, 1,       // 19 tunnel 2's corner, west to the hotel's front doors
		470, 80, 180, 0, 2,         // 20 the lobby from its front doors
		150, 80, 0, 0, 2,           // 21 the lobby toward its front doors (gone): tunnel 2
		-40, 224, 180, 0, 2,        // 22 the hall west, the torn doorways
		-1120, 200, 90, 0, 2,       // 23 room 105 (its two locks gone) through its doorway
		-1450, 224, 180, 0, 2,      // 24 the dining room
		-1664, 600, 90, 0, 2,       // 25 the kitchen: tunnel 3's break in its north wall
		-1664, 880, 90, -10, 2,     // 26 tunnel 3's steps from below
		-1664, 1248, 0, 0, 2,       // 27 tunnel 3's corner: east to joint 2
		-1530, 1248, 0, 0, 2,       // 28 tunnel 3 at joint 2: through it into the gallery's passage
		2650, -2144, 180, 0, 0,     // 29 the gallery's passage, looking back through joint 2: tunnel 3
		2616, -2144, 0, 0, 0,       // 30 the gallery's passage: the breach's squeeze
		// stage 2, the ruin's look (ruin30.py)
		1400, 320, 200, -24, 1,     // 31 the hole, the wall's broken top over the pocket, from the stage
		700, 300, 340, -20, 1,      // 32 the hole and the wall's broken top from the stalls
		700, 990, 165, -4, 1,       // 33 the break on the north side: on the circle, west along its back wall
		700, -48, 185, -4, 1,       // 34 the break on the south side: on the bridge, west along the wall over it
		700, 520, 145, -10, 1,      // 35 the break on the north side from the own side
		200, 300, 320, -10, 1,      // 36 the break on the south side from Doom's side
		900, 120, 50, 8, 1,         // 37 the mound close, from the aisle by the seats
		1500, 420, 30, -4, 1,       // 38 the stage's walls: the curtain
		600, 450, 180, -14, 1,      // 39 the back of the house (Doom's): the gods, the torches
		-300, 1350, 150, 0, 1,      // 40 the foyer (Doom's): the box office
		-1500, 300, 200, -14, 2,    // 41 the dining room's hole and mound
		-1880, 200, 340, -4, 2,     // 42 the dining room from its west end
		-60, 224, 147, 0, 2,        // 43 room 101's number from the hall
		-60, 224, 213, 0, 2,        // 44 room 102's number
		-480, 224, 180, 0, 2,       // 45 rooms 103's and 104's numbers, the break in the hall beyond them
		-930, 224, 180, 0, 2,       // 46 rooms 105's and 106's numbers (Doom's)
		-900, 224, 0, 0, 2,         // 47 the hall's break from Doom's side
		-570, 450, 190, 0, 2,       // 48 room 103: its break
		300, 150, 125, -6, 2,       // 49 the lobby: the desk, the key rack, the clock
		250, 300, 270, 0, 2,        // 50 the lobby: its two pictures
		1016, -380, 90, 6, 1,       // 51 in the pocket (nobody comes there): north to the wall's broken top, the hole
		6020, -1070, 15.8, 0, 0,    // 52 the old cell AFTER: through frame 111 (RED, onto 261) at its steepest, from the west
		6236, -1070, 164.2, 0, 0    // 53 the same from the east (GLES, mode 25: what is drawn of RED's far side)
	};
	static const int JOINT_VIEWS[] = { 1, 2, 3, 27, 28, 29, 0, 30, 52, 53 };
	void PlaceViews(Actor mo, bool joints)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, n = joints ? JOINT_VIEWS.Size() : PV.Size() / 5;
		if (v >= n) { Done(); return; }
		int i = joints ? JOINT_VIEWS[v] : v;
		double x = PV[5 * i], y = PV[5 * i + 1], ang = PV[5 * i + 2], pitch = PV[5 * i + 3];
		double w = PV[5 * i + 4];
		if (w < 0.5) Pose(mo, x, y + AY, ang, pitch);
		else if (w < 1.5) PoseT(mo, x, y, ang, pitch);
		else PoseH(mo, x, y, ang, pitch);
		Info(String.Format("placeview %d (shot %d): %s facing %.0f", i, v + 1, WhereP(mo), ang));
	}

	// =============================================================================================================
	// The places' company (task map30-places, stage 3; tools/places30.py COMPANY_T, COMPANY_H, SUPPLIES_T, SUPPLIES_H;
	// map30.zs Map30Places.InPlaces). Plain monsters of the level: no line, no region of the leak, told by where they
	// stand. 26 every one by place and kind (skill 3: the design's; other skills printed), on free floor of its size, not
	// over a drop, deaf only in the six nests, plain; 27 the house wakes as he walks on from the wings (by sight, then at
	// his first shot): the stalls hunt him, a demon up the mound onto the stage, the three cacodemons in the house's air,
	// the gods' mancubus hits him on the stage, each tier's line of fire to the stage, nobody of the house in the hotel or
	// the tunnels after 60 s, then what follows him to the hotel (told); a monster led stops at tunnel 1's squeeze, one
	// following him through tunnel 3 at the breach's squeeze; 28 the hotel's nests: a shot in the lobby wakes none, each
	// wakes as he stands in its doorway, and which spring as he runs down the hall's middle; 29 views with the company in
	// place, asleep (smoke_MAP30_29.cfg).
	// =============================================================================================================
	const RUNKEY = 0x3200;
	const H_ORIGIN_X = -3136;     // MAP02's (0, 0) here (HPl)
	void PlacesOut()
	{
		Array<Actor> all;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && Map30Places.InPlaces(a.pos.xy)) all.Push(a);
		for (int i = 0; i < all.Size(); i++) { all[i].ClearCounters(); all[i].Destroy(); }
		if (all.Size()) Info(String.Format("places' company taken out: %d", all.Size()));
	}
	// the places by name (PLN): 0..5 the theatre's, 6..13 the hotel's as the design names them; then where nobody stands at
	// the start (the hall, the kitchen, the stage), and elsewhere
	static const string PLN[] = { "stalls", "pit", "circle", "gods", "bridge", "pocket", "lobby", "101", "102", "103", "104",
		"105", "106", "dining", "hall", "kitchen", "stage", "elsewhere" };
	const NPL = 18;
	int PlaceOf(Actor a)
	{
		int w = Map30Places.InPlaces(a.pos.xy);
		if (w == 1)
		{
			Vector2 q = a.pos.xy - TPl(0, 0);
			double f = a.floorz;
			if (q.y < -112 && q.x > 880 && q.x < 1152) return 5;                 // the pocket
			if (f > 280 && q.x < 1152 && q.y < 128) return 4;                    // the bridge, and its landing
			if (f > 200 && q.x < 0) return 3;                                    // the gods
			if (f > 100 && q.y > 896 && q.x < 1024) return 2;                    // the circle
			if (q.x >= 1024 && q.x < 1152 && f < -20) return 1;                  // the pit
			if (q.x >= 1152 && q.x < 1792 && q.y < 900) return 16;               // the stage (and under it)
			if (q.x >= 0 && q.x < 1152 && q.y > -96 && q.y < 896) return 0;      // the stalls and the mound
			return 17;
		}
		if (w == 2)
		{
			Vector2 q = a.pos.xy - HPl(0, 0);
			if (q.x >= -96) return 6;
			if (q.x < -1408) return q.y > 520 ? 15 : 13;
			if (q.y > 160 && q.y < 288) return 14;
			int col = q.x >= -496 ? 0 : q.x >= -944 ? 1 : 2;                    // 101/102, 103/104, 105/106 and baths
			return 7 + 2 * col + (q.y >= 288 ? 0 : 1);
		}
		return 17;
	}
	static const name KINDS[] = { 'DoomImp', 'Demon', 'ShotgunGuy', 'ChaingunGuy', 'HellKnight', 'Revenant', 'Fatso', 'Cacodemon', 'Spectre' };
	static const string KN[] = { "imp", "demon", "sgt", "cg", "hk", "rev", "manc", "caco", "spectre" };
	const NK = 9;
	// skill 3, by place (PLN 0..13) and kind (KINDS): places30's tables
	static const int WANT[] = {
		8, 6, 4, 0, 0, 0, 0, 0, 0,      // the stalls
		0, 0, 0, 0, 2, 0, 0, 0, 0,      // the pit
		4, 0, 0, 2, 0, 0, 0, 0, 0,      // the circle
		0, 0, 0, 0, 0, 2, 1, 0, 0,      // the gods
		3, 0, 0, 0, 0, 0, 0, 0, 0,      // the bridge
		0, 0, 0, 0, 0, 0, 0, 3, 0,      // the pocket
		3, 0, 1, 2, 0, 0, 0, 0, 0,      // the lobby
		0, 0, 2, 0, 0, 0, 0, 0, 0,      // 101
		3, 0, 0, 0, 0, 0, 0, 0, 0,      // 102
		0, 0, 0, 0, 0, 0, 0, 0, 2,      // 103
		0, 0, 0, 0, 0, 1, 0, 0, 0,      // 104
		2, 0, 0, 0, 1, 0, 0, 0, 0,      // 105
		0, 0, 0, 2, 0, 0, 0, 0, 0,      // 106
		2, 0, 0, 0, 0, 0, 1, 0, 0 };    // the dining room
	int KindOf(Actor a) { for (int k = 0; k < NK; k++) if (a.GetClassName() == KINDS[k]) return k; return -1; }
	static bool Nest(int p) { return p >= 7 && p <= 12; }
	// a's box is on one floor: its floor at the box's corners and edges' middles is where it stands
	bool OnOneFloor(Actor a)
	{
		double r = a.radius - 1;
		for (int i = -1; i <= 1; i++)
			for (int j = -1; j <= 1; j++)
				if (abs(FloorAt(a.pos.xy + (i * r, j * r)) - a.floorz) > 1) return false;
		return true;
	}

	// --- 26: the places' company ------------------------------------------------------------------------------------
	void PlacesCompany(Actor mo)
	{
		if (T() != 2) return;
		int cnt[NPL * NK];
		for (int i = 0; i < NPL * NK; i++) cnt[i] = 0;
		int n = 0, bad = 0, deafBad = 0, plainBad = 0, strangers = 0, unknown = 0;
		string why = "", deafWhy = "", plainWhy = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || !Map30Places.InPlaces(a.pos.xy)) continue;
			n++;
			int p = PlaceOf(a), k = KindOf(a);
			if (k < 0) { unknown++; continue; }
			cnt[p * NK + k]++;
			bool free = a.TestMobjLocation() && a.ceilingz - a.floorz >= a.height && abs(a.pos.z - a.floorz) < 1 && OnOneFloor(a);
			if (!free) { bad++; if (bad <= 6) why = why .. String.Format(" %s %s;", a.GetClassName(), WhereP(a)); }
			if (a.bAmbush != Nest(p)) { deafBad++; if (deafBad <= 6) deafWhy = deafWhy .. String.Format(" %s %s deaf %d;", a.GetClassName(), WhereP(a), a.bAmbush); }
			bool plain = a.tid == 0 && Map30Company.CompanyOf(a) < 0 && lk.tenants.Find(a) == lk.tenants.Size() && a.bCountKill && TimeOf(a) == AjarThen.T_AFTER;
			if (!plain) { plainBad++; if (plainBad <= 6) plainWhy = plainWhy .. String.Format(" %s %s tid %d;", a.GetClassName(), WhereP(a), a.tid); }
			if (lk.strangers.Find(a) != lk.strangers.Size()) strangers++;
		}
		// by place
		string s = "", wrong = "";
		int tT = 0, tH = 0;
		for (int p = 0; p < NPL; p++)
		{
			string line = "";
			bool ok = true;
			for (int k = 0; k < NK; k++)
			{
				int c = cnt[p * NK + k], w = p < 14 ? WANT[p * NK + k] : 0;
				if (c) line = line .. String.Format(" %s %d", KN[k], c);
				if (c != w) ok = false;
				if (p < 6 || p == 16) tT += c; else tH += c;
			}
			if (line != "") s = s .. String.Format("; %s:%s", PLN[p], line);
			if (!ok) wrong = wrong .. " " .. PLN[p];
		}
		int skill = CVar.GetCVar("skill").GetInt();
		string total = String.Format("%d monsters (the theatre %d, the hotel %d)%s", n, tT, tH, s);
		if (skill == 2) Check("placesCompanyByPlaceSkill3", n == 57 && wrong == "" && unknown == 0, total .. (wrong != "" ? "; wrong:" .. wrong : ""));
		else Info(String.Format("places' company on skill %d: %s", skill + 1, total));
		Check("placesCompanyOnFreeFloor", bad == 0 && n > 0, String.Format("%d of %d not:%s", bad, n, why));
		Check("placesDeafOnlyTheNests", deafBad == 0, String.Format("%d wrong:%s", deafBad, deafWhy));
		Check("placesCompanyPlainMonsters", plainBad == 0, String.Format("%d not (a thing id, a line's, a tenant, not counted, not AFTER):%s", plainBad, plainWhy));
		Info(String.Format("the leak's strangers (plain monsters at the start that are no tenants; in no region, so never moved) %d of them; the leak's %d strangers in all; the level's monsters to kill %d",
			strangers, lk.strangers.Size(), level.total_monsters));
		Done();
	}

	// --- 27: the house wakes -----------------------------------------------------------------------------------------
	Array<Actor> house;
	Array<int> houseAt;
	Array<Actor> cacos;
	Actor manc;
	int onStageAt, shotAt, demonUpAt, cacosInAt, mancHitAt, onStage;
	double farX;
	string pitOut;
	int hitsBy[NPL];
	int cacoIn[3];
	void CollectHouse()
	{
		house.Clear(); houseAt.Clear(); cacos.Clear(); manc = null;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || Map30Places.InPlaces(a.pos.xy) != 1) continue;
			int p = PlaceOf(a);
			house.Push(a); houseAt.Push(p);
			if (p == 5) cacos.Push(a);
			if (p == 3 && a is "Fatso") manc = a;
		}
	}
	// awake: out of its spawn state, after someone (a deaf one that has heard him has him for its target already, but stays
	// where it is until it sees him: Doom's A_Look)
	static bool Awake(Actor a) { return a && a.health > 0 && a.target && !a.InStateSequence(a.CurState, a.SpawnState); }
	// of the house's place p (-1 all): living n, awake (after him, or another it fights) k, on him
	int Hunters(int p, Actor mo, out int n, out int onHim)
	{
		int k = 0;
		n = onHim = 0;
		for (int i = 0; i < house.Size(); i++)
		{
			if ((p >= 0 && houseAt[i] != p) || !house[i] || house[i].health <= 0) continue;
			n++;
			if (Awake(house[i])) k++;
			if (Awake(house[i]) && house[i].target == mo) onHim++;
		}
		return k;
	}
	// by place: awake (on him) / living
	string HuntS(Actor mo)
	{
		string s = "";
		for (int p = 0; p < 6; p++) { int n, h, k = Hunters(p, mo, n, h); s = s .. String.Format(" %s %d(%d)/%d", PLN[p], k, h, n); }
		return s;
	}
	// the stalls' demons: where, and after whom
	string DemonsS()
	{
		string s = "";
		for (int i = 0; i < house.Size(); i++)
		{
			Actor a = house[i];
			if (houseAt[i] != 0 || !(a is "Demon")) continue;
			if (!a || a.health <= 0) { s = s .. " dead;"; continue; }
			Vector2 q = a.pos.xy - TPl(0, 0);
			s = s .. String.Format(" (%.0f,%.0f,%.0f) %s;", q.x, q.y, a.pos.z, a.target ? (a.target.player ? "him" : String.Format("%s", a.target.GetClassName())) : "none");
		}
		return s;
	}
	// who of the house sees him: by place, how many of the living
	string SeesS(Actor mo, out int circleBridge, out int cbN)
	{
		int k[6], n[6];
		for (int p = 0; p < 6; p++) { k[p] = 0; n[p] = 0; }
		circleBridge = cbN = 0;
		for (int i = 0; i < house.Size(); i++)
		{
			Actor a = house[i];
			if (!a || a.health <= 0) continue;
			int p = houseAt[i];
			n[p]++;
			bool sees = a.CheckSight(mo, SF_IGNOREVISIBILITY);
			if (sees) k[p]++;
			if (p == 2 || p == 4) { cbN++; if (sees) circleBridge++; }
		}
		string s = "";
		for (int p = 0; p < 6; p++) s = s .. String.Format(" %s %d/%d", PLN[p], k[p], n[p]);
		return s;
	}
	override void WorldThingDamaged(WorldEvent e)
	{
		if (Testing() && (mode == 27 || mode == 30) && shotAt && e.DamageSource && e.Thing && !e.Thing.player)
		{
			int v = house.Find(e.Thing);
			if (v < house.Size())
			{
				while (lastHit.Size() < house.Size()) lastHit.Push(null);
				lastHit[v] = e.DamageSource;
				// the first time one of the house hurts another: who starts the house's fighting
				string a = HouseName(e.DamageSource), b = HouseName(e.Thing);
				if (a != "" && a != b && firstHurt.Find(e.Thing) == firstHurt.Size())
				{
					firstHurt.Push(e.Thing);
					string key = String.Format("%s -> %s", a, b);
					int j = hurtPair.Find(key);
					if (j == hurtPair.Size()) { hurtPair.Push(key); hurtN.Push(1); } else hurtN[j]++;
				}
			}
		}
		if (!Testing() || (mode != 27 && mode != 30) || !onStage || !e.DamageSource) return;
		let mo = players[consoleplayer].mo;
		if (e.Thing != mo) return;
		int i = house.Find(e.DamageSource);
		if (i == house.Size()) return;
		hitsBy[houseAt[i]]++;
		if (e.DamageSource == manc && !mancHitAt) mancHitAt = tic;
	}
	// who kills whom in the house, from his first shot on (modes 27 and 30): by kind and place, killer -> killed
	Array<Actor> lastHit, firstHurt;
	Array<string> hurtPair;
	Array<int> hurtN;
	Array<string> killPair;
	Array<int> killN;
	int killedByHim, killedByHouse, killedOther;
	string HouseName(Actor a)
	{
		int i = house.Find(a);
		if (i == house.Size()) return "";
		int k = KindOf(a);
		return String.Format("%s %s", PLN[houseAt[i]], k >= 0 ? KN[k] : String.Format("%s", a.GetClassName()));
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (!Testing() || (mode != 27 && mode != 30) || !shotAt || tic - shotAt > 2100) return;
		string victim = HouseName(e.Thing);
		if (victim == "") return;
		Actor k = e.Inflictor;
		if (k && !k.bIsMonster && !k.player && k.target) k = k.target;         // a missile's or a puff's shooter
		int v = house.Find(e.Thing);
		if ((!k || (!k.player && HouseName(k) == "")) && v < lastHit.Size() && lastHit[v]) k = lastHit[v];   // a puff: the last that hurt it
		string killer;
		if (k && k.player) { killer = "him"; killedByHim++; }
		else if (k && HouseName(k) != "") { killer = HouseName(k); killedByHouse++; }
		else { killer = k ? String.Format("%s", k.GetClassName()) : "nothing"; killedOther++; }
		string key = killer .. " -> " .. victim;
		int i = killPair.Find(key);
		if (i == killPair.Size()) { killPair.Push(key); killN.Push(1); } else killN[i]++;
	}
	void KillTable(string when)
	{
		string pairs = "", places = "";
		Array<string> pp; Array<int> pn;
		for (int i = 0; i < killPair.Size(); i++)
		{
			pairs = pairs .. String.Format(" %s %d;", killPair[i], killN[i]);
			// by place: the first word of each side
			Array<string> w; killPair[i].Split(w, " ");
			string key = w.Size() >= 5 ? String.Format("%s -> %s", w[0], w[w.Size() - 2]) : killPair[i];
			if (w.Size() > 0 && w[0] == "him") key = String.Format("him -> %s", w[w.Size() - 2]);
			int j = pp.Find(key);
			if (j == pp.Size()) { pp.Push(key); pn.Push(killN[i]); } else pn[j] += killN[i];
		}
		for (int j = 0; j < pp.Size(); j++) places = places .. String.Format(" %s %d;", pp[j], pn[j]);
		Info(String.Format("killed in the house %s: by him %d, by the house %d, by other %d", when, killedByHim, killedByHouse, killedOther));
		Info(String.Format("killed by place:%s", places));
		Info(String.Format("killed by kind:%s", pairs));
		string hurt = "";
		for (int j = 0; j < hurtPair.Size(); j++) hurt = hurt .. String.Format(" %s %d;", hurtPair[j], hurtN[j]);
		Info(String.Format("first hurt by one of the house (who starts it), by kind:%s", hurt));
	}
	void Buddha(Actor mo, bool on)
	{
		if (on) { mo.player.cheats &= ~CF_GODMODE; mo.player.cheats |= CF_BUDDHA; }
		else { mo.player.cheats &= ~CF_BUDDHA; mo.player.cheats |= CF_GODMODE; }
	}
	static const double STAGE_SPOTS[] = { 1632, 880, 1500, 320, 1240, 320 };      // the wings' mouth, mid-stage, the front
	static const string STAGE_SPOT_N[] = { "the wings' mouth", "mid-stage", "the stage's front" };
	void HouseWakes(Actor mo)
	{
		if (step == 0)
		{
			if (T() != 1) return;
			CollectHouse();
			for (int p = 0; p < NPL; p++) hitsBy[p] = 0;
			int n, h;
			Hunters(-1, mo, n, h);
			Info(String.Format("the house: %d monsters", n));
			// the line of fire to the stage from each tier (Doom's sight: what lets it shoot), asleep, he not seen
			int best = 0, cbN = 0;
			Array<bool> seen;
			for (int i = 0; i < house.Size(); i++) seen.Push(false);
			for (int s = 0; s < 3; s++)
			{
				PoseT(mo, STAGE_SPOTS[2 * s], STAGE_SPOTS[2 * s + 1], 180);
				int cb;
				Info(String.Format("seen at %s:%s", STAGE_SPOT_N[s], SeesS(mo, cb, cbN)));
				for (int i = 0; i < house.Size(); i++) if (house[i].CheckSight(mo, SF_IGNOREVISIBILITY)) seen[i] = true;
			}
			int cbSeen = 0, cbAll = 0;
			string not = "";
			for (int i = 0; i < house.Size(); i++)
			{
				if (houseAt[i] != 2 && houseAt[i] != 4 && houseAt[i] != 3) continue;
				cbAll++;
				if (seen[i]) cbSeen++;
				else not = not .. String.Format(" %s %s;", house[i].GetClassName(), WhereP(house[i]));
			}
			Check("tiersLineOfFireToTheStage", cbSeen == cbAll && cbAll == 12, String.Format("the circle's, the bridge's and the gods' %d of %d see one of the three spots%s", cbSeen, cbAll, not != "" ? "; not:" .. not : ""));
			PoseT(mo, 1632, 1024, 270);
			Next();
		}
		else if (step == 1)             // he walks on from the wings, not shooting
		{
			mo.health = mo.player.health = 100;
			if (T() == 1)
			{
				Hunting(mo, true);
				Buddha(mo, true);
				GoT(1632, 920); GoT(1632, 800); GoT(1500, 320);
			}
			if (!onStageAt && InT(mo, 1152, 0, 1792, 896) && abs(mo.pos.z - 64) < 1) { onStageAt = tic; onStage = 1; }
			if (Arrived()) mo.angle = 180;
			if (onStageAt && tic - onStageAt == 35) Info(String.Format("1 s on the stage, awake (on him) of the living:%s", HuntS(mo)));
			if (onStageAt && tic - onStageAt == 140)
			{
				Info(String.Format("4 s on the stage, not a shot, awake (on him) by sight:%s", HuntS(mo)));
				mo.SoundAlert(mo);              // his first shot
				mo.LineAttack(180, 2048, 0, 5, 'Hitscan', "BulletPuff");
				shotAt = tic;
				Next();
			}
			else if (T() > 600) { Check("onTheStage", false, WhereP(mo)); Next(); }
		}
		else if (step == 2 && mode == 30)   // he goes back into the wings' mouth, out of every line, for 60 s
		{
			mo.health = mo.player.health = 100;
			if (T() == 1) { GoT(1632, 800); GoT(1632, 920); GoT(1632, 1024); }
			if (T() == 2100)
			{
				int dead = 0, by[NPL];
				for (int p = 0; p < NPL; p++) by[p] = 0;
				for (int i = 0; i < house.Size(); i++) { if (!house[i] || house[i].health <= 0) dead++; else by[PlaceOf(house[i])]++; }
				string w = "";
				for (int p = 0; p < NPL; p++) if (by[p]) w = w .. String.Format(" %s %d", PLN[p], by[p]);
				Info(String.Format("he in the wings' corridor 60 s after his shot (%s): dead %d; living by place:%s", WhereP(mo), dead, w));
				KillTable("in 60 s, he in the corridor");
				Done();
			}
		}
		else if (step == 2)             // he stands on the stage: the house comes
		{
			mo.health = mo.player.health = 100;
			Vector2 here = TPl(1500, 320);
			if ((mo.pos.xy - here).Length() > 4 || mo.vel.Length() > 0) { mo.SetOrigin((here, 64), false); mo.vel = (0, 0, 0); }
			for (int i = 0; i < house.Size(); i++)
			{
				Actor a = house[i];
				if (!demonUpAt && a && a.health > 0 && houseAt[i] == 0 && a is "Demon" && InT(a, 1152, 0, 1792, 640) && a.pos.z > 63) demonUpAt = tic;
				if (a && a.health > 0 && houseAt[i] == 1 && PlaceOf(a) != 1 && a.pos.z > -1 && pitOut == "")
					pitOut = String.Format("%s out of the pit %d tics after his shot, at %s (%s)", a.GetClassName(), tic - shotAt, WhereP(a), PLN[PlaceOf(a)]);
			}
			for (int c = 0; c < cacos.Size() && c < 3; c++)
				if (!cacoIn[c] && cacos[c] && (cacos[c].health <= 0 || InT(cacos[c], 880, -96, 1792, 896))) cacoIn[c] = tic;
			if (T() == 35)
			{
				int n, h, k = Hunters(0, mo, n, h);
				Check("stallsAwakeAtHisFirstShot", k == n && n > 0, String.Format("1 s after it, awake (on him) of the living:%s", HuntS(mo)));
			}
			if (T() % 140 == 0 && T() <= 700) Info(String.Format("%d s after his shot: the stalls' demons:%s", T() / 35, DemonsS()));
			if (T() == 700)
			{
				int n = 0, last = 0;
				string s = "";
				for (int c = 0; c < 3; c++)
				{
					if (cacoIn[c]) { n++; last = max(last, cacoIn[c] - shotAt); }
					s = s .. String.Format(" %s%s", WhereP(cacos[c]), cacos[c] && cacos[c].health <= 0 ? " (dead)" : "");
				}
				Check("cacodemonsInTheHouseWithin20s", n == 3 && cacos.Size() == 3, String.Format("%d of %d, the last %d tics after his shot;%s", n, cacos.Size(), last, s));
				Check("demonUpTheMoundOntoTheStage", demonUpAt > 0, demonUpAt ? String.Format("%d tics after his shot", demonUpAt - shotAt) : "none");
			}
			if (T() == 2100)
				Check("godsMancubusHitsTheStage", mancHitAt > 0, mancHitAt ? String.Format("%d tics after his shot; %s", mancHitAt - shotAt, manc ? WhereP(manc) : "none") : (manc ? WhereP(manc) .. String.Format(" health %d", manc.health) : "none"));
			if (T() == 2100)
			{
				int gone = 0, dead = 0, by[NPL];
				for (int p = 0; p < NPL; p++) by[p] = 0;
				string s = "";
				for (int i = 0; i < house.Size(); i++)
				{
					Actor a = house[i];
					if (!a || a.health <= 0) { dead++; continue; }
					by[PlaceOf(a)]++;
					if (Map30Places.InPlaces(a.pos.xy) == 2 || InT(a, 2000, 1150, 2500, 1600) || InT(a, -100, 1690, 300, 1900) || !Map30Places.InPlaces(a.pos.xy))
					{
						gone++;
						s = s .. String.Format(" %s %s;", a.GetClassName(), WhereP(a));
					}
				}
				string w = "";
				for (int p = 0; p < NPL; p++) if (by[p]) w = w .. String.Format(" %s %d", PLN[p], by[p]);
				Check("houseStaysInTheTheatreAfter60s", gone == 0, String.Format("%d out%s; living by place:%s; dead %d", gone, s, w, dead));
				string hb = "";
				for (int p = 0; p < 6; p++) hb = hb .. String.Format(" %s %d", PLN[p], hitsBy[p]);
				Info(String.Format("hits on him on the stage in 60 s, by place:%s", hb));
				Info(String.Format("the pit's knights in 60 s: %s", pitOut == "" ? "neither left the pit" : pitOut));
				KillTable("in 60 s, he on the stage");
				onStage = 0;
				Next();
			}
		}
		else if (step == 3)             // he goes to the hotel's lobby: who of the house follows (told, not checked)
		{
			mo.health = mo.player.health = 100;
			if (T() == 1) { Buddha(mo, false); PoseH(mo, 256, 96, 90); }
			if (T() == 2100)
			{
				int n = 0, t2 = 0, living = 0;
				for (int i = 0; i < house.Size(); i++)
				{
					Actor a = house[i];
					if (!a || a.health <= 0) continue;
					living++;
					if (Map30Places.InPlaces(a.pos.xy) == 2) n++;
					if (InT(a, -100, 1690, 300, 1900)) t2++;
				}
				Info(String.Format("he in the lobby 60 s: of the house's %d living, %d in the hotel, %d in tunnel 2", living, n, t2));
				Next();
			}
		}
		else if (step == 4)             // led out of the theatre to the street: tunnel 1's squeeze stops it
		{
			if (T() == 1) { PlacesOut(); Lead(mo, "DoomImp", TPl(2330, 1472), TPl(2180, 1472), 0); farX = 99999; }
			if (wm) farX = min(farX, wm.pos.x + 2560);
			if (T() == 350)
			{
				Check("placesMonsterStopsAtTunnel1sSqueeze", wm && wm.health > 0 && farX >= 2272 && InT(wm, 2272, 1152, 2400, 1504),
					String.Format("its farthest west x %.0f (the squeeze x 2256..2272); it %s, he %s", farX, WhereP(wm), WhereP(mo)));
				Gone(wm);
				Next();
			}
		}
		else if (step == 5)             // following him from tunnel 3 through joint 2: the breach's squeeze stops it
		{
			if (T() == 1) { Lead(mo, "DoomImp", JointSide(2, true), JointSide(2, false, true), JointFacing(2, false)); firstSave = 0; farX = -99999; }
			if (wm && !Map30Places.InPlaces(wm.pos.xy))
			{
				if (!firstSave && wm.pos.x > 2560) firstSave = T();                                     // (through joint 2)
				farX = max(farX, wm.pos.x);
			}
			if (T() == 600)
			{
				Check("followerStopsAtTheBreachsSqueeze", wm && wm.health > 0 && firstSave > 0 && farX < 2672 && farX > 2608,
					String.Format("through joint 2 at %d tics; its farthest east x %.0f (the squeeze x 2672..2688); at 600 tics it %s, he %s", firstSave, farX, WhereP(wm), WhereP(mo)));
				Gone(wm);
				Next();
			}
		}
		else if (step == 6) Done();
	}

	// --- 28: the hotel's nests ----------------------------------------------------------------------------------------
	Array<Actor> hot;
	Array<int> hotAt;
	Array<double> hotX, hotY, hotA;
	int nestWoke[6];
	double nestX[6];
	void CollectHotel()
	{
		hot.Clear(); hotAt.Clear(); hotX.Clear(); hotY.Clear(); hotA.Clear();
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0 || Map30Places.InPlaces(a.pos.xy) != 2) continue;
			hot.Push(a); hotAt.Push(PlaceOf(a)); hotX.Push(a.pos.x); hotY.Push(a.pos.y); hotA.Push(a.angle);
		}
	}
	// every one of the hotel back on its spot, asleep, nobody heard
	void ResetHotel()
	{
		for (int i = 0; i < hot.Size(); i++)
		{
			Actor a = hot[i];
			if (!a || a.health <= 0) continue;
			a.SetOrigin((hotX[i], hotY[i], FloorAt((hotX[i], hotY[i]))), false);
			a.angle = hotA[i];
			a.vel = (0, 0, 0);
			a.target = null;
			a.lastenemy = null;
			a.LastHeard = null;
			a.ClearInterpolation();
			a.SetState(a.SpawnState);
		}
		for (int i = 0; i < level.sectors.Size(); i++) level.sectors[i].SoundTarget = null;
	}
	// of place p: living n, how many awake
	int HotHunt(int p, out int n)
	{
		int k = 0;
		n = 0;
		for (int i = 0; i < hot.Size(); i++)
		{
			if (hotAt[i] != p || !hot[i] || hot[i].health <= 0) continue;
			n++;
			if (Awake(hot[i])) k++;
		}
		return k;
	}
	string HotS()
	{
		string s = "";
		for (int p = 6; p <= 13; p++) { int n, k = HotHunt(p, n); s = s .. String.Format(" %s %d/%d", PLN[p], k, n); }
		return s;
	}
	static const double DOOR_X[] = { -224, -224, -672, -672, -1120, -1120 };
	void HotelNests(Actor mo)
	{
		if (step == 0)                  // a shot in the lobby: no nest wakes
		{
			if (T() == 1)
			{
				Hunting(mo, false);
				CollectHotel();
				Info(String.Format("the hotel: %d monsters", hot.Size()));
				PoseH(mo, 256, 96, 90);
			}
			else if (T() == 2) Hunting(mo, true);
			else if (T() == 3) { mo.SoundAlert(mo); mo.LineAttack(90, 2048, 0, 5, 'Hitscan', "BulletPuff"); }
			else if (T() == 105)
			{
				int woke = 0;
				for (int p = 7; p <= 12; p++) { int n; woke += HotHunt(p, n); }
				Check("lobbyShotWakesNoNest", woke == 0, String.Format("awake by place:%s", HotS()));
				Next();
			}
		}
		else if (step >= 1 && step <= 6)        // he stands in a nest's doorway: it wakes
		{
			int k = step - 1, p = 7 + k;
			bool north = k % 2 == 0;
			if (T() == 1)
			{
				Hunting(mo, false);
				ResetHotel();
				PoseH(mo, DOOR_X[k], north ? 296 : 152, north ? 90 : 270);
			}
			else if (T() == 3) Hunting(mo, true);
			else if (T() > 3)
			{
				int n, h = HotHunt(p, n);
				Upto(h == n && n > 0, 75, String.Format("nest%sWakesAtItsDoorway", PLN[p]), String.Format("%d of %d; by place:%s", h, n, HotS()));
			}
		}
		else if (step == 7)             // he runs down the hall's middle, east to west: which nests spring, and where he is then
		{
			if (T() == 1)
			{
				Hunting(mo, false);
				ResetHotel();
				for (int k = 0; k < 6; k++) { nestWoke[k] = 0; nestX[k] = 0; }
				PoseH(mo, -20, 224, 180);
			}
			else if (T() == 3) { Hunting(mo, true); Keys(RUNKEY); }
			else if (T() > 3)
			{
				mo.angle = 180;
				double hx = mo.pos.x - H_ORIGIN_X;
				for (int k = 0; k < 6; k++)
				{
					int n, h = HotHunt(7 + k, n);
					if (h && !nestWoke[k]) { nestWoke[k] = T(); nestX[k] = hx; }
				}
				if (hx < -1380 || T() > 600)
				{
					Keys();
					string s = "";
					int sprung = 0, asHePasses = 0;
					for (int k = 0; k < 6; k++)
					{
						if (nestWoke[k]) { sprung++; if (abs(nestX[k] - DOOR_X[k]) <= 160) asHePasses++; }
						s = s .. (nestWoke[k] ? String.Format(" %s at his x %.0f (its doorway %.0f, tic %d);", PLN[7 + k], nestX[k], DOOR_X[k], nestWoke[k]) : String.Format(" %s not;", PLN[7 + k]));
					}
					Info(String.Format("running down the hall:%s by place at the end:%s", s, HotS()));
					Check("eachNestSpringsAsHeRunsPast", sprung == 6 && asHePasses == 6, String.Format("%d sprung, %d within 160 of their doorways", sprung, asHePasses));
					Next();
				}
			}
		}
		else if (step == 8) Done();
	}

	// --- 29: views with the company in place, asleep (smoke_MAP30_29.cfg: one each 70 tics, posed half way between) ---
	// (x, y, angle, pitch, where: 1 the theatre (MAP03's), 2 the hotel (MAP02's))
	static const double FV[] = {
		1600, 860, 205, 0, 1,       //  0 from the wings: the house beyond the stage
		1500, 320, 180, 0, 1,       //  1 mid-stage
		1240, 320, 180, 0, 1,       //  2 the stage's front
		1120, 216, 180, 4, 1,       //  3 the mound's top (its third tread)
		300, 448, 0, -4, 1,         //  4 the stalls toward the stage
		1300, 240, 158, -12, 1,     //  5 from the stage's front: the circle
		1240, 448, 180, -8, 1,      //  6 from the stage's front: the gods
		1240, 160, 200, -12, 1,     //  7 from the stage's front: the bridge
		990, 470, 60, 18, 1,        //  8 the pit from the stalls: the knights
		1016, -380, 90, 6, 1,       //  9 in the pocket: the cacodemons
		480, 80, 180, 0, 2,         // 10 the lobby from its front doors
		300, 140, 90, -16, 2,       // 11 the balcony from the lobby
		-20, 224, 180, 0, 2,        // 12 the hall from its east end
		-700, 224, 180, 0, 2,       // 13 the hall from its middle
		-224, 296, 90, 0, 2,        // 14 101 from its doorway
		-224, 152, 270, 0, 2,       // 15 102
		-672, 296, 90, 0, 2,        // 16 103 (the dark room)
		-672, 152, 270, 0, 2,       // 17 104
		-1120, 296, 90, 0, 2,       // 18 105 (the suite)
		-1120, 152, 270, 0, 2,      // 19 106
		-1380, 224, 180, 0, 2       // 20 the dining room from the hall
	};
	void PlacesFightViews(Actor mo)
	{
		if (T() == 1) Hunting(mo, false);
		if (T() % 70 != 35) return;
		int v = T() / 70, n = FV.Size() / 5;
		if (v >= n) { Done(); return; }
		double x = FV[5 * v], y = FV[5 * v + 1], ang = FV[5 * v + 2], pitch = FV[5 * v + 3];
		if (FV[5 * v + 4] < 1.5) PoseT(mo, x, y, ang, pitch);
		else PoseH(mo, x, y, ang, pitch);
		int awake = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && a.target && Map30Places.InPlaces(a.pos.xy)) awake++;
		Info(String.Format("fightview %d (shot %d): %s facing %.0f; awake in the places %d", v, v + 1, WhereP(mo), ang, awake));
	}

	// --- 31..33: the secrets (task map30-secrets; tools/map_asyouwere.py kiosk(), cold_store(), yard(), after30.hole()) ---
	// The kiosk NOW (its room x 1712..1904, y -144..48, the secret y -144..-16; its steel door x 1728..1792 at y 64, the
	// bell at y -144 x 1840..1904; the shutter behind the window's bars x 1856..1904, y 48..56, a long cause THEN, its
	// handle THEN on the fence x 1664..1728); the cold store THEN (x 2976..3200, y -3728..-3600 in the market hall, its door
	// x 3088..3152 at y -3584, its latch BEFORE on the hall's side x 3024..3088, the secret x 3136..3200, y -3696..-3632, the
	// soul sphere on the block x 3040..3072); the yard BEFORE (behind the archway: the alley x 2496..2704, y -1280..-1184,
	// the return x 2608..2704 to y -1056, the secret its north end y -1120..-1056, blue armour); the room AFTER (behind the
	// east houses' fallen front: the opening at x 2400, y -1948..-1884, sill 44, top 136, the room x 2416..2576, y
	// -1984..-1840, the megasphere). 31 the four in one run, walked, the bus between the times; 32 what does not open or
	// let in; 33 views (smoke_MAP30_33.cfg; with EXTRA="+vid_preferbackend 2" for GLES).
	string Secrets() { return String.Format("secrets %d of %d", level.found_secrets, level.total_secrets); }
	double ShutterZ(int t) { return CZ(1880, 52 + Y(t)); }
	double KioskDoorZ() { return CZ(1760, 56); }
	double ColdDoorZ(int t) { return CZ(3120, -3592 + Y(t)); }
	string Kiosk() { return String.Format("shutter NOW %.0f THEN %.0f BEFORE %.0f AFTER %.0f; door %.0f", ShutterZ(AjarThen.T_NOW), ShutterZ(AjarThen.T_THEN),
		ShutterZ(AjarThen.T_BEFORE), ShutterZ(AjarThen.T_AFTER), KioskDoorZ()); }
	string Cold() { return String.Format("cold store's door NOW %.0f THEN %.0f BEFORE %.0f", ColdDoorZ(AjarThen.T_NOW), ColdDoorZ(AjarThen.T_THEN), ColdDoorZ(AjarThen.T_BEFORE)); }
	void Shoot(Actor mo) { mo.LineAttack(mo.angle, 1024, 0, 10, 'Hitscan', "BulletPuff"); }
	void KioskFromBus(int t) { double y = Y(t); Go(2176, 420 + y); Go(2176, 280 + y); Go(1760, 200 + y); }
	void KioskToBus(int t) { double y = Y(t); Go(1760, 200 + y); Go(2176, 280 + y); Go(2176, 420 + y); }
	// the market's cold store from the street (ToC's way to the clock's aisle) and back
	void ToCold(int t) { double y = Y(t); Go(2240, -3296 + y); Go(2380, -3296 + y); Go(2600, -3312 + y); Go(3150, -3312 + y); Go(3150, -3540 + y); }
	void FromCold(int t) { double y = Y(t); Go(3150, -3540 + y); Go(3150, -3312 + y); Go(2600, -3312 + y); Go(2380, -3296 + y); Go(2240, -3296 + y); Go(2240, -230 + y); }
	void ToSquareFromStreet(int t) { ToSquare(t); Go(2176, 420 + Y(t)); }
	bool PickedUp(class<Actor> c, int t) { return CountOf(c, t) == 0; }
	int found0, foundAtTaking;

	void SecretsRun(Actor mo)
	{
		let T_N = AjarThen.T_NOW, T_T = AjarThen.T_THEN, T_B = AjarThen.T_BEFORE, T_A = AjarThen.T_AFTER;
		switch (step)
		{
		case 0:
			Check("fourSecretsNoneFound", level.total_secrets == 4 && level.found_secrets == 0, Secrets());
			Check("secretPrizes", CountOf("Soulsphere") == 2 && CountOf("Soulsphere", T_N) == 1 && CountOf("Soulsphere", T_T) == 1 && CountOf("Megasphere", T_A) == 1
				&& CountOf("BlueArmor", T_B) >= 1, String.Format("soul spheres NOW %d THEN %d, megaspheres AFTER %d, blue armour BEFORE %d", CountOf("Soulsphere", T_N),
				CountOf("Soulsphere", T_T), CountOf("Megasphere", T_A), CountOf("BlueArmor", T_B)));
			Check("kioskShutAtStart", ShutterZ(T_N) == 32 && ShutterZ(T_T) == 32 && ShutterZ(T_B) == 32 && ShutterZ(T_A) == 32 && KioskDoorZ() == 0, Kiosk());
			Check("coldStoreShutAtStart", ColdDoorZ(T_N) == 8 && ColdDoorZ(T_T) == 8 && ColdDoorZ(T_B) == 8, Cold());
			Next();
			break;
		case 1: Bus(mo, 2112, T_A, T_N, "busAfterToNow"); break;
		case 2:     // NOW: the shutter down, a shot at the window rings nothing
			if (T() == 0) KioskFromBus(T_N);
			else if (Arrived() && T() < 1000) { Pose(mo, 1880, 120, 270); Shoot(mo); stepTic = tic - 1000; }
			else if (T() == 1035)
			{
				Check("kioskShutterDownShotRingsNothing", ShutterZ(T_N) == 32 && KioskDoorZ() == 0 && !level.IsPointInLevel((1760, 56, 30)), Kiosk());
				Pose(mo, 1760, 110, 270); Keys(WALKKEY);
			}
			else if (T() == 1070) { Check("kioskDoorBolted", mo.pos.y > 64 + 15 && level.found_secrets == 0, Where(mo) .. "; " .. Secrets()); Next(); }
			break;
		case 3:
			if (T() == 0) KioskToBus(T_N);
			else if (Arrived()) Next();
			break;
		case 4: Bus(mo, 2240, T_N, T_T, "busNowToThen"); break;
		case 5:     // THEN: the handle on the kiosk's front between its door and its window, used from straight before it, 40 out
			if (T() == 0) { KioskFromBus(T_T); Go(1824, 104 + OFF); }
			else if (Arrived() && T() < 1000) { mo.angle = 270; PressUse(mo); stepTic = tic - 1000; }
			else if (T() >= 1000) Upto(ShutterZ(T_T) == 96 && ShutterZ(T_N) == 88 && ShutterZ(T_B) == 32 && ShutterZ(T_A) == 32, 1400, "kioskHandleThenLiftsShutterThenAndNow", Kiosk());
			break;
		case 6:
			if (T() == 0) KioskToBus(T_T);
			else if (Arrived()) Next();
			break;
		case 7: Bus(mo, 2368, T_T, T_B, "busThenToBefore"); break;
		case 8:     // BEFORE: the yard behind the archway (no gate), the return's end: the first found, the blue armour
			if (T() == 0) { ToStreet(T_B); Go(2240, -1232 + 2 * OFF); Go(2380, -1232 + 2 * OFF); Go(2470, -1232 + 2 * OFF); Go(2656, -1232 + 2 * OFF);
				Go(2656, -1150 + 2 * OFF); Go(2656, -1084 + 2 * OFF); found0 = level.found_secrets; }
			else if (Upto(Arrived(), 2400, "yardBeforeWalkedIn", Where(mo)))
			{
				Check("yardBeforeSecretFoundArmourTaken", level.found_secrets == found0 + 1 && PickedUp("BlueArmor", T_B) && mo.CountInv("BasicArmor") >= 200,
					String.Format("%s; armour %d", Secrets(), mo.CountInv("BasicArmor")));
			}
			break;
		case 9:     // out of the yard, down the street to the market, the latch on the hall's side
			if (T() == 0) { Go(2656, -1232 + 2 * OFF); Go(2470, -1232 + 2 * OFF); Go(2300, -1232 + 2 * OFF); Go(2240, -1232 + 2 * OFF); ToCold(T_B); Go(3056, -3550 + 2 * OFF); }
			else if (Arrived() && T() < 3000) { mo.angle = 270; PressUse(mo); stepTic = tic - 3000; }
			else if (T() >= 3000) Upto(ColdDoorZ(T_B) > 131 && ColdDoorZ(T_T) > 131 && ColdDoorZ(T_N) > 131, 3400, "coldLatchBeforeOpensBeforeThenNow", Cold());
			break;
		case 10:    // BEFORE: in and out (bare: nothing, no count)
			if (T() == 0) { Go(3120, -3550 + 2 * OFF); Go(3120, -3640 + 2 * OFF); Go(3168, -3664 + 2 * OFF); found0 = level.found_secrets; }
			else if (Upto(Arrived(), 400, "coldStoreBeforeWalkedIn", Where(mo)))
				Check("coldStoreBeforeBareNoCount", level.found_secrets == found0 && CountOf("Soulsphere", T_B) == 0, Secrets());
			break;
		case 11:
			if (T() == 0) { Go(3120, -3640 + 2 * OFF); Go(3120, -3550 + 2 * OFF); FromCold(T_B); ToSquareFromStreet(T_B); }
			else Upto(Arrived(), 4000, "backToTheSquareBefore", Where(mo));
			break;
		case 12: Bus(mo, 2368, T_B, T_T, "busBeforeToThen"); break;
		case 13:    // THEN: from the door straight to the soul sphere on its block of ice (20 high): the
			        // secret found before or as it is taken (foundAtTaking: the count on the tic it is gone); he steps up onto the block
			if (T() == 0) { ToStreet(T_T); ToCold(T_T); Go(3120, -3550 + OFF); found0 = level.found_secrets; foundAtTaking = -1; }
			else if (T() < 1000 && Arrived()) { Go(3060, -3664 + OFF); stepTic = tic - 1000; }
			else if (T() >= 1000)
			{
				if (foundAtTaking < 0 && PickedUp("Soulsphere", T_T)) foundAtTaking = level.found_secrets;
				if (Upto(Arrived(), 1400, "coldStoreThenWalkedStraightToTheSphere", Where(mo)))
					Check("coldStoreThenSecretFoundAsTheSphereIsTaken", foundAtTaking == found0 + 1 && level.found_secrets == found0 + 1,
						String.Format("%s; when the sphere was taken %d", Secrets(), foundAtTaking));
			}
			break;
		case 14:
			if (T() == 0) { Go(3120, -3550 + OFF); FromCold(T_T); ToSquareFromStreet(T_T); }
			else Upto(Arrived(), 4000, "outOfTheColdStoreThen", Where(mo));
			break;
		case 15: Bus(mo, 2240, T_T, T_N, "busThenToNow"); break;
		case 16:    // NOW: the shutter up: the bell shot through the bars, the door unbolted
			if (T() == 0) KioskFromBus(T_N);
			else if (Arrived() && T() < 1000) { Pose(mo, 1880, 120, 270); Shoot(mo); stepTic = tic - 1000; }
			else if (T() >= 1000) Upto(KioskDoorZ() > 56, 1200, "kioskBellShotNowOpensTheDoor", Kiosk());
			break;
		case 17:    // in, the secret, the soul sphere; out
			if (T() == 0) { Go(1760, 110); Go(1760, 20); Go(1790, -60); Go(1824, -80); found0 = level.found_secrets; }
			else if (Upto(Arrived(), 600, "kioskNowWalkedIn", Where(mo)))
				Check("kioskNowSecretFoundSoulSphereTaken", level.found_secrets == found0 + 1 && PickedUp("Soulsphere", T_N), Secrets());
			break;
		case 18:
			if (T() == 0) { Go(1760, 20); Go(1760, 110); Go(1760, 200); }
			else Upto(Arrived() && mo.pos.y > 150, 600, "outOfTheKioskNow", Where(mo));
			break;
		case 19:    // NOW: the cold store stands open, dark and empty: in, nothing, no count
			if (T() == 0) { Go(2176, 280); ToStreet(T_N); ToCold(T_N); Go(3120, -3550); Go(3120, -3640); Go(3168, -3664); found0 = level.found_secrets; }
			else if (Upto(Arrived(), 4000, "coldStoreNowOpenWalkedIn", Where(mo)))
				Check("coldStoreNowNothingNoCount", level.found_secrets == found0 && CountOf("Soulsphere", T_N) == 0 && ColdDoorZ(T_N) > 131, Secrets() .. "; " .. Cold());
			break;
		case 20:    // back to the square; the three doors home by script (the stretches AFTER free), to AFTER
			if (T() == 0) { Go(3120, -3550); FromCold(T_N); ToSquareFromStreet(T_N); }
			else if (Upto(Arrived(), 4000, "backToTheSquareNow", Where(mo)))
			{
				UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150);
				Info("AFTER: " .. Gates());
			}
			break;
		case 21: Bus(mo, 2112, T_N, T_A, "busNowToAfter"); break;
		case 22:    // AFTER: down the street to the heap, up it, in at the opening, along the passage, round the corner north:
			        // the room, the megasphere
			if (T() == 0) { ToStreet(T_A); Go(2240, -1916 + AY); Go(2300, -1916 + AY); Go(2380, -1916 + AY); Go(2440, -1916 + AY);
				Go(2530, -1912 + AY); Go(2540, -1828 + AY); found0 = level.found_secrets; }
			else if (Upto(Arrived(), 3000, "roomAfterWalkedInUpTheHeap", Where(mo)))
				Check("roomAfterSecretFoundMegasphereTaken", level.found_secrets == found0 + 1 && PickedUp("Megasphere", T_A), Secrets());
			break;
		case 23:    // out and down the heap
			if (T() == 0) { Go(2530, -1912 + AY); Go(2440, -1916 + AY); Go(2380, -1916 + AY); Go(2300, -1916 + AY); Go(2240, -1916 + AY); }
			else if (Upto(Arrived() && abs(mo.pos.z - FloorAt((2240, -1916 + AY))) < 1, 800, "roomAfterOutDownTheHeap", Where(mo)))
			{
				Check("allFourFound", level.found_secrets == 4 && level.total_secrets == 4, Secrets());
				Done();
			}
			break;
		}
	}

	// --- 32: what does not open or let in ---------------------------------------------------------------------------
	// (gate(t, x, y): walked at, east, from the archway at t for 70 tics: still west of the gate's bars, x 2448)
	void SecretsRefused(Actor mo)
	{
		let T_N = AjarThen.T_NOW, T_T = AjarThen.T_THEN, T_B = AjarThen.T_BEFORE, T_A = AjarThen.T_AFTER;
		static const int GT[] = { AjarThen.T_THEN, AjarThen.T_NOW, AjarThen.T_AFTER };
		switch (step)
		{
		case 0:     // the kiosk's handle BEFORE (the fence: nothing fitted) and NOW (dead)
			if (T() == 0) { Pose(mo, 1824, 104 + 2 * OFF, 270); PressUse(mo); }
			else if (T() == 1) { Pose(mo, 1824, 104, 270); PressUse(mo); }
			else if (T() == 140)
			{
				Check("kioskHandleBeforeAndNowDoNothing", ShutterZ(T_N) == 32 && ShutterZ(T_T) == 32 && ShutterZ(T_B) == 32 && ShutterZ(T_A) == 32, Kiosk());
				Check("kioskOnlyNowAndThenBehind", level.IsPointInLevel((1800, -80, 40)) && level.IsPointInLevel((1800, -80 + OFF, 40)) && !level.IsPointInLevel((1800, -80 + 2 * OFF, 40))
					&& !level.IsPointInLevel((1800, -80 + AY, 40)));
				// AFTER: the kiosk's steel door rusted shut (AJ0BOLT), no bell
				Line l = null;
				for (int i = 0; i < level.lines.Size(); i++)
				{
					Line k = level.lines[i];
					if (min(k.v1.p.x, k.v2.p.x) == 1728 && max(k.v1.p.x, k.v2.p.x) == 1792 && k.v1.p.y == 64 + AY && k.v2.p.y == 64 + AY) l = k;
				}
				Check("kioskAfterRustedDoor", l && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== "AJ0BOLT", l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "no line");
				Next();
			}
			break;
		case 1:     // the cold store's latch THEN and NOW: dead
			if (T() == 0) { Pose(mo, 3056, -3550 + OFF, 270); PressUse(mo); }
			else if (T() == 1) { Pose(mo, 3056, -3550, 270); PressUse(mo); }
			else if (T() == 140)
			{
				Check("coldLatchThenAndNowDead", ColdDoorZ(T_N) == 8 && ColdDoorZ(T_T) == 8 && ColdDoorZ(T_B) == 8, Cold());
				// the door's line on the hall's side blocks monsters at the three times; AFTER Doom's stone, nothing behind
				int bm = 0;
				string stone = "-";
				for (int i = 0; i < level.lines.Size(); i++)
				{
					Line k = level.lines[i];
					if (min(k.v1.p.x, k.v2.p.x) != 3088 || max(k.v1.p.x, k.v2.p.x) != 3152 || k.v1.p.y != k.v2.p.y) continue;
					double y = k.v1.p.y;
					for (int t = 0; t < 3; t++) if (y == -3584 + Y(t) && (k.flags & Line.ML_BLOCKMONSTERS)) bm++;
					if (y == -3584 + AY) stone = TexMan.GetName(k.sidedef[0].GetTexture(Side.top));
				}
				Check("coldDoorBlocksMonsters", bm == 3, String.Format("%d of 3", bm));
				Check("coldStoreAfterStoneNothingBehind", stone ~== "STONE2" && !level.IsPointInLevel((3120, -3660 + AY, 40)), stone);
				Next();
			}
			break;
		case 2:     // the cold store opened BEFORE, shut again BEFORE: shut at the three times
			if (T() == 0) { Pose(mo, 3056, -3550 + 2 * OFF, 270); PressUse(mo); }
			else if (T() == 200) { Check("coldLatchOpens", ColdDoorZ(T_N) > 131 && ColdDoorZ(T_T) > 131 && ColdDoorZ(T_B) > 131, Cold()); PressUse(mo); }
			else if (T() == 400) { Check("coldLatchBackShutsAll", ColdDoorZ(T_N) == 8 && ColdDoorZ(T_T) == 8 && ColdDoorZ(T_B) == 8, Cold()); Next(); }
			break;
		case 3: case 4: case 5:     // the yard's gate THEN, NOW, AFTER: walked at from the archway, stopped at the bars
		{
			int t = GT[step - 3];
			if (T() == 0) Through(mo, 2410, -1232 + Y(t), 0);
			else if (T() == 70)
			{
				Check("yardGateStops" .. TN(t), mo.pos.x < 2448 && TimeOf(mo) == t, Where(mo));
				Next();
			}
			break;
		}
		case 6:     // the room: no opening at the other times; NOW the front whole, walked at from the heap's place
			if (T() == 0)
			{
				bool none = true;
				for (int t = 0; t < 3; t++) none = none && !level.IsPointInLevel((2480, -1912 + Y(t), 60)) && !level.IsPointInLevel((2408, -1916 + Y(t), 60));
				Check("roomAfterOnly", none && level.IsPointInLevel((2480, -1912 + AY, 60)) && level.IsPointInLevel((2408, -1916 + AY, 60)));
				UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150);     // the three doors home (the stretches AFTER free)
				Through(mo, 2380, -1916, 0);
			}
			else if (T() == 70)
			{
				Check("noOpeningNow", mo.pos.x < 2400 && TimeOf(mo) == T_N, Where(mo));
				// AFTER the front over and under the opening: its faces the front's picture with the wound
				string faces = "";
				int n = 0, good = 0;
				for (int i = 0; i < level.lines.Size(); i++)
				{
					Line k = level.lines[i];
					if (k.v1.p.x != 2400 || k.v2.p.x != 2400 || !k.backsector) continue;
					double y1 = min(k.v1.p.y, k.v2.p.y) - AY, y2 = max(k.v1.p.y, k.v2.p.y) - AY;
					if (y1 < -1948 || y2 > -1884) continue;
					string up = TexMan.GetName(k.sidedef[0].GetTexture(Side.top));
					n++;
					if (up ~== "AJ3W9XS1") good++;
					faces = faces .. String.Format(" %.0f..%.0f %s %.0f/%.0f %.0f..%.0f", y1, y2, up, k.frontsector.ceilingplane.ZatPoint(k.v1.p),
						k.backsector.ceilingplane.ZatPoint(k.v1.p), k.sidedef[0].GetTextureXOffset(Side.top), k.sidedef[0].GetTextureYOffset(Side.top));
				}
				Check("frontOverTheOpening", n > 0 && good == n, String.Format("%d of %d:%s", good, n, faces));
				string ms = MegasphereSeen(mo);
				Check("megasphereSeenFromNoPlaceOutside", ms == "", ms);
				Next();
			}
			break;
		case 7:
			Check("noneFound", level.found_secrets == 0, Secrets());
			Done();
			Next();
			break;
		}
	}

	// The megasphere AFTER seen (P_CheckSight, from his eye) from no place outside the passage: every 8 of the street
	// between its fronts (x 2056..2392: the pavements, the carriageway, the heap) and of the opening's sill (the reveal,
	// x 2400..2408), y -2400..-1400; "" or where it was seen
	string MegasphereSeen(Actor mo)
	{
		ThinkerIterator it = ThinkerIterator.Create("Megasphere");
		Actor mega = Actor(it.Next());
		if (!mega) return "no megasphere";
		Vector3 was = mo.pos;
		int n = 0, seen = 0;
		string at = "";
		for (double x = 2056; x <= 2408; x += 8)
			for (double y = -2400; y <= -1400; y += 8)
			{
				Vector2 p = (x, y + AY);
				Sector sec = level.PointInSector(p);
				if (!sec || !level.IsPointInLevel((p.x, p.y, FloorAt(p) + 1)) || CZ(x, y + AY) - FloorAt(p) < 56) continue;
				mo.SetOrigin((p.x, p.y, FloorAt(p)), false);
				n++;
				if (mo.CheckSight(mega, SF_IGNOREVISIBILITY))
				{
					seen++;
					if (seen <= 5) at = at .. String.Format(" (%.0f, %.0f)", x, y);
				}
			}
		mo.SetOrigin(was, false);
		Info(String.Format("the megasphere at (%.0f, %.0f) seen from %d of %d places outside", mega.pos.x, mega.pos.y - AY, seen, n));
		return seen ? String.Format("seen from %d of %d:%s", seen, n, at) : "";
	}

	// --- 33: views (smoke_MAP30_33.cfg: one each 70 tics, posed half way between); each row (x, y NOW's, angle, pitch,
	// time, what is done first: 1 the kiosk's handle THEN, 2 the bell shot NOW, 3 the cold store's latch BEFORE, 4 the
	// three doors home by script: the stretches AFTER free)
	static const double SV[] = {
		1880, 330, 270, -4, 0, 0,       //  0 the kiosk NOW from the square: the shutter down behind the bars
		1830, 300, 262, -4, 1, 0,       //  1 THEN, the handle on its front between the door and the window
		1830, 300, 262, -4, 2, 0,       //  2 BEFORE (the paper there)
		1830, 300, 262, -4, 3, 0,       //  3 AFTER (its door rusted, the paper)
		1824, 190, 270, 0, 1, 1,        //  4 THEN the handle used (from straight before it): the shutter goes up
		1880, 200, 270, 0, 1, 0,        //  5 THEN the shutter up: the bare room through the bars
		1880, 200, 270, 0, 0, 0,        //  6 NOW the shutter up (its edge rusted): the bell through the bars
		1880, 110, 270, 0, 0, 0,        //  7 NOW close at the window: the bell
		1880, 110, 270, 0, 0, 2,        //  8 the bell shot: the door unbolted
		1760, 200, 270, 0, 0, 0,        //  9 NOW the steel door open
		1760, 30, 270, 0, 0, 0,         // 10 NOW inside: the secret, the soul sphere, the bell
		1840, -120, 110, 0, 0, 0,       // 11 NOW inside, looking out (the door, the window)
		2800, -3420, 333, 0, 2, 0,      // 12 the cold store's door from the hall's middle BEFORE (shut, the plate, the latch)
		2800, -3420, 333, 0, 1, 0,      // 13 THEN
		2800, -3420, 333, 0, 0, 0,      // 14 NOW (the plate forty years on)
		2800, -3420, 333, 0, 3, 0,      // 15 AFTER (Doom's stone in the doorway)
		3090, -3490, 280, 4, 2, 0,      // 16 BEFORE close: the latch, the door, the plate
		3090, -3490, 280, 4, 2, 3,      // 17 the latch pulled: the door goes up
		3120, -3470, 270, 0, 2, 0,      // 18 BEFORE open: bare
		2800, -3420, 333, 0, 1, 0,      // 19 THEN from the hall: open
		2800, -3420, 333, 0, 0, 0,      // 20 NOW from the hall: open
		3120, -3608, 255, 0, 1, 0,      // 21 THEN inside: the ice, the block, the soul sphere
		3180, -3620, 215, 0, 1, 0,      // 22 THEN inside from the north-east corner
		3120, -3608, 255, 0, 0, 0,      // 23 NOW inside: dark, empty, rusted
		3120, -3608, 255, 0, 2, 0,      // 24 BEFORE inside: bare, new
		3112, -3500, 270, -24, 1, 0,    // 25 THEN the plate, close
		3112, -3500, 270, -24, 0, 0,    // 26 NOW the plate, close
		2290, -1232, 0, 0, 2, 0,        // 27 the archway from the street BEFORE: open, the yard
		2290, -1232, 0, 0, 1, 0,        // 28 THEN: the gate, the yard through its bars
		2290, -1232, 0, 0, 0, 0,        // 29 NOW
		2290, -1232, 0, 0, 3, 0,        // 30 AFTER (its stretch not free: Doom's wall)
		2470, -1232, 0, 0, 2, 0,        // 31 BEFORE in the archway's passage: the alley, the builders' things
		2640, -1220, 100, 0, 2, 0,      // 32 BEFORE at the alley's end: up the return, the secret's end, the poles
		2690, -1080, 250, 0, 2, 0,      // 33 BEFORE at the return's end, back south
		2690, -1210, 195, 0, 2, 0,      // 34 BEFORE the alley from its end: the plank on its trestles, the mortar, the bricks
		2240, -1916, 0, 0, 3, 0,        // 35 AFTER from the street, its stretch not free (Doom's wall)
		2240, -1916, 0, 0, 0, 0,        // 36 NOW the same front, whole
		2240, -1916, 0, 0, 3, 4,        // 37 AFTER the stretches free: the heap and the opening, its glow
		2200, -2150, 55, 0, 3, 0,       // 38 AFTER from up the street: the glow in the opening
		2330, -1916, 0, -8, 3, 0,       // 39 AFTER from the heap's foot
		2392, -1916, 0, 0, 3, 0,        // 40 AFTER at the heap's top: into the passage, the torch
		2370, -1916, 0, -40, 3, 0,      // 41 AFTER on the heap: the front over the opening
		2080, -1916, 0, 0, 3, 0,        // 42 AFTER from the west pavement, straight across
		2090, -2250, 45, 0, 3, 0,       // 43 AFTER from the west pavement south of it
		2090, -1600, 315, 0, 3, 0,      // 44 AFTER from the west pavement north of it
		2330, -2200, 70, 0, 3, 0,       // 45 AFTER from the east pavement south of the heap, along the front
		2330, -1640, 290, 0, 3, 0,      // 46 AFTER from the east pavement north of the heap, along the front
		2360, -1966, 15, 0, 3, 0,       // 47 AFTER on the heap's south side
		2360, -1866, 345, 0, 3, 0,      // 48 AFTER on the heap's north side
		2410, -1902, 25, 0, 3, 0,       // 49 AFTER on the opening's sill, looking in north of the passage's line
		2500, -1916, 0, 0, 3, 0,        // 50 AFTER at the passage's end: the room's east wall, the torch's glow
		2500, -1916, 70, 0, 3, 0,       // 51 AFTER at the passage's end, turned north: the megasphere
		2528, -1808, 260, 0, 3, 0,      // 52 AFTER by the megasphere, looking back to the passage
		2528, -1880, 313, 0, 3, 0       // 53 AFTER at the passage's end: the torch in the room's south-east corner
	};
	void SecretsViews(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, n = SV.Size() / 6;
		if (v >= n)
		{
			Info(String.Format("views: %s; %s; %s; the opening AFTER: floor %.0f ceiling %.0f, the room's %.0f %.0f", Kiosk(), Cold(), Gates(),
				FloorAt((2408, -1916 + AY)), CZ(2408, -1916 + AY), FloorAt((2544, -1860 + AY)), CZ(2544, -1860 + AY)));
			Done();
			return;
		}
		int t = SV[6 * v + 4], act = SV[6 * v + 5];
		if (act == 1) { Pose(mo, 1824, 104 + OFF, 270); PressUse(mo); }
		else if (act == 2) { Pose(mo, 1880, 110, 270); Shoot(mo); }
		else if (act == 3) { Pose(mo, 3056, -3550 + 2 * OFF, 270); PressUse(mo); }
		else if (act == 4) { UseBy(mo, 105); UseBy(mo, 108); UseBy(mo, 126); UseBy(mo, 129); UseBy(mo, 147); UseBy(mo, 150); }
		Pose(mo, SV[6 * v], SV[6 * v + 1] + Y(t), SV[6 * v + 2], SV[6 * v + 3]);
		Info(String.Format("secretview %d (shot %d): %s facing %.0f; %s; %s", v, v + 1, Where(mo), SV[6 * v + 2], Kiosk(), Cold()));
	}

	// --- the street as MAP29's, the film, the plates (task map30-street) -----------------------------------------------
	const PORCH_X = 2420;                   // a point under the safe deposit's porch (x 2400..2480, y -2832..-2464)
	const PORCH_Y = -2700;
	const SCREEN_X = 1136;                  // the Palace's screen: its line (x 1136, y -3472..-3216; the film 160..288)
	// the texture on part k of a line at x (a line along y) whose middle is at y (time t), "" none
	string TexAt(double x, double y, int t, int part)
	{
		y += Y(t);
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l.v1.p.x != x || l.v2.p.x != x) continue;
			double a = min(l.v1.p.y, l.v2.p.y), b = max(l.v1.p.y, l.v2.p.y);
			if (y <= a || y >= b) continue;
			for (int k = 0; k < 2; k++)
			{
				if (!l.sidedef[k]) continue;
				TextureID id = l.sidedef[k].GetTexture(part);
				if (id.IsValid() && id.Exists()) return TexMan.GetName(id);
			}
			return "";
		}
		return "none";
	}
	int LinesWithT(string tex, int t, int part = Side.mid)
	{
		TextureID id = TexMan.CheckForTexture(tex, TexMan.Type_Any);
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (th.when.TimeOf(l.v1.p + l.delta / 2) != t) continue;
			for (int k = 0; k < 2; k++) if (l.sidedef[k] && l.sidedef[k].GetTexture(part) == id) { n++; break; }
		}
		return n;
	}
	Actor OneOf(class<Actor> c, int t)
	{
		let ti = ThinkerIterator.Create(c);
		Actor a;
		while (a = Actor(ti.Next())) if (a.GetClass() == c && TimeOf(a) == t) return a;
		return null;
	}
	string SprOf(Actor a) { return a ? String.Format("%s %c", TexMan.GetName(a.CurState.GetSpriteTexture(0)), 65 + a.frame) : "none"; }
	bool SprIs(Actor a, name spr, int frm) { return a && a.sprite == Actor.GetSpriteIndex(spr) && a.frame == frm; }
	int KitsInNiche(int t)
	{
		let ti = ThinkerIterator.Create("Medikit");
		Actor a;
		int n = 0;
		while (a = Actor(ti.Next()))
			if (TimeOf(a) == t && a.pos.x > 2016 && a.pos.x < 2048 && a.pos.y - Y(t) > -144 && a.pos.y - Y(t) < -80) n++;
		return n;
	}
	// the free floor across the pavement beside a pier (x 2392..2440 at y): pavement height, the porch's roof or the sky
	bool PavementFree(double y, int t)
	{
		for (double x = 2392; x <= 2436; x += 4)
		{
			Sector s = SectorAt(x, y + Y(t));
			if (s.floorplane.ZatPoint((x, y + Y(t))) != 8 || CZ(x, y + Y(t)) < 128) return false;
		}
		return true;
	}
	string Porch(int t)
	{
		return String.Format("%s: ceiling %.0f, piers %.0f %.0f, doors %s, wicket %s, sign %s", TN(t), CZ(PORCH_X, PORCH_Y + Y(t)),
			FloorAt((2444, -2560 + Y(t))), FloorAt((2444, -2144 + Y(t))), TexAt(2480, -2752, t, Side.mid), TexAt(2496, -2648, t, Side.mid),
			TexAt(2400, -2752, t, Side.mid));
	}
	string Screens()
	{
		return String.Format("screens: NOW %s, THEN %s, BEFORE %s, AFTER %s", TexAt(SCREEN_X, -3344, AjarThen.T_NOW, Side.top),
			TexAt(SCREEN_X, -3344, AjarThen.T_THEN, Side.top), TexAt(SCREEN_X, -3344, AjarThen.T_BEFORE, Side.top),
			TexAt(SCREEN_X, -3344, AjarThen.T_AFTER, Side.top));
	}
	void Street34(Actor mo)
	{
		let T_N = AjarThen.T_NOW, T_T = AjarThen.T_THEN, T_B = AjarThen.T_BEFORE, T_A = AjarThen.T_AFTER;
		switch (step)
		{
		case 0:
			if (T() < 2) break;         // (the things' faces are set in their PostBeginPlay)
			Check("porchNowAndThen", CZ(PORCH_X, PORCH_Y) == 128 && CZ(PORCH_X, PORCH_Y + OFF) == 128 && FloorAt((2444, -2560)) == 128
				&& FloorAt((2444, -2560 + OFF)) == 128 && FloorAt((2444, -2144)) == 512 && FloorAt((2444, -2144 + OFF)) == 512,
				Porch(T_N) .. "; " .. Porch(T_T));
			// (BEFORE is task map30-site's building site there: no porch, no pier, none of the porch's pictures)
			Check("noPorchBeforeAfter", CZ(PORCH_X, PORCH_Y + 2 * OFF) != 128 && FloorAt((2444, -2560 + 2 * OFF)) != 128
				&& CZ(PORCH_X, PORCH_Y + AY) != 128 && FloorAt((2444, -2560 + AY)) != 128, Porch(T_B) .. "; " .. Porch(T_A));
			Check("porchPictures", TexAt(2480, -2752, T_N, Side.mid) == "AJ29GO" && TexAt(2480, -2752, T_T, Side.mid) == "AJ29GO"
				&& TexAt(2496, -2648, T_N, Side.mid) == "AJ29WK" && TexAt(2496, -2648, T_T, Side.mid) == "AJ29WK"
				&& TexAt(2400, -2752, T_N, Side.mid) == "AJ29S1" && TexAt(2400, -2752, T_T, Side.mid) == "AJ29S1"
				&& LinesWithT("AJ29GO", T_B) == 0 && LinesWithT("AJ29GO", T_A) == 0 && LinesWithT("AJ29S1", T_B) == 0 && LinesWithT("AJ29S1", T_A) == 0
				&& LinesWithT("AJ29WK", T_B) == 0, Porch(T_N) .. "; " .. Porch(T_T) .. "; " .. Porch(T_B));
			Check("porchBoard", CountOf("Map30Board") == 2 && SprIs(OneOf("Map30Board", T_T), 'AJ2G', 0) && SprIs(OneOf("Map30Board", T_N), 'AJ3U', 0),
				String.Format("%d; THEN %s, NOW %s", CountOf("Map30Board"), SprOf(OneOf("Map30Board", T_T)), SprOf(OneOf("Map30Board", T_N))));
			Check("porchClock", CountOf("Map30PorchClock") == 2 && SprIs(OneOf("Map30PorchClock", T_T), 'AJ3Z', 2) && SprIs(OneOf("Map30PorchClock", T_N), 'AJ3Z', 3)
				&& Bright(OneOf("Map30PorchClock", T_T)) == 1 && Bright(OneOf("Map30PorchClock", T_N)) == 0,
				String.Format("%d; THEN %s, NOW %s", CountOf("Map30PorchClock"), SprOf(OneOf("Map30PorchClock", T_T)), SprOf(OneOf("Map30PorchClock", T_N))));
			Check("porchLamp", LampAt(2376, -2462, T_N) == 1 && LampAt(2376, -2462, T_T) == 2,
				String.Format("NOW %d, THEN %d (1 lit, 2 grey)", LampAt(2376, -2462, T_N), LampAt(2376, -2462, T_T)));
			Check("marketClockNow", CountOf("Map29TownClock") == 0 && CountOf("Map30Clock", T_N) == 1 && SprIs(OneOf("Map30Clock", T_N), 'AJ3Y', 22)
				&& SprIs(OneOf("Map30Clock", T_T), 'AJ3Z', 0) && SprIs(OneOf("Map30Clock", T_B), 'AJ3Z', 1),
				String.Format("NOW %s (MAP29's 11.45: AJ3Y W), THEN %s, BEFORE %s; MAP29's %d", SprOf(OneOf("Map30Clock", T_N)),
				SprOf(OneOf("Map30Clock", T_T)), SprOf(OneOf("Map30Clock", T_B)), CountOf("Map29TownClock")));
			let fm = Map30Film.Get();
			Check("filmCamera", fm && fm.cam && TimeOf(fm.cam) == T_N && (fm.cam.pos.xy - (2240, 104)).Length() < 0.5 && abs(fm.cam.pos.z - FloorAt((2240, 104)) - 64) < 0.5
				&& fm.cam.pitch == 5 && fm.cam.angle == 90 && fm.whirr && TimeOf(fm.whirr) == T_T,
				fm && fm.cam ? String.Format("camera %s pitch %.0f angle %.0f; whirr %s", Where(fm.cam), fm.cam.pitch, fm.cam.angle, Where(fm.whirr)) : "none");
			Check("screens", TexAt(SCREEN_X, -3344, T_T, Side.top) == "AJ29FM" && LinesWithT("AJ29FM", T_T, Side.top) == 1
				&& LinesWithT("AJ29FM", T_N, Side.top) + LinesWithT("AJ29FM", T_B, Side.top) + LinesWithT("AJ29FM", T_A, Side.top) == 0
				&& TexAt(SCREEN_X, -3344, T_N, Side.top) == "AJYR03" && TexAt(SCREEN_X, -3344, T_B, Side.top) == "AJYR01", Screens());
			Check("pavementFree", PavementFree(-2560, T_N) && PavementFree(-2144, T_N) && PavementFree(-2560, T_T) && PavementFree(-2144, T_T)
				&& PavementFree(-2648, T_N) && PavementFree(-2648, T_T), "x 2392..2440 beside the piers and the wicket, NOW and THEN");
			Check("voiceThen", CountOf("Map30Voice") == 1 && CountOf("Map30Voice", T_T) == 1, String.Format("%d", CountOf("Map30Voice")));
			Next();
			break;
		case 1:     // down the east pavement past the porch NOW, north to south, a body's width from the piers
			if (T() == 0) { Pose(mo, 2340, -1980, 270); Go(2340, -2120); Go(2416, -2130); Go(2416, -2900); }
			Upto(Arrived() && mo.pos.y < -2890, 400, "walkPastPorchNow", Where(mo));
			break;
		case 2:
			if (T() == 0) { Pose(mo, 2340, -1980 + OFF, 270); Go(2340, -2120 + OFF); Go(2416, -2130 + OFF); Go(2416, -2900 + OFF); }
			Upto(Arrived() && mo.pos.y < -2890 + OFF, 400, "walkPastPorchThen", Where(mo));
			break;
		case 3:     // the first-aid post's niche THEN, BEFORE: two medikits each; NOW and AFTER the plain front
			if (T() == 0)
			{
				Check("nicheThenBefore", KitsInNiche(T_T) == 2 && KitsInNiche(T_B) == 2 && KitsInNiche(T_N) == 0 && KitsInNiche(T_A) == 0
					&& FloorAt((2032, -112 + OFF)) == 40 && CZ(2032, -112 + OFF) == 120 && FloorAt((2032, -112 + 2 * OFF)) == 40
					&& TexAt(2048, -112, T_T, Side.top) == "AJ29FA" && TexAt(2048, -112, T_N, Side.mid) == "AJ8XS",
					String.Format("kits THEN %d BEFORE %d NOW %d AFTER %d; THEN %.0f..%.0f %s; NOW %s", KitsInNiche(T_T), KitsInNiche(T_B),
					KitsInNiche(T_N), KitsInNiche(T_A), FloorAt((2032, -112 + OFF)), CZ(2032, -112 + OFF), TexAt(2048, -112, T_T, Side.top), TexAt(2048, -112, T_N, Side.mid)));
				Pose(mo, 2070, -124 + OFF, 180);
				mo.health = mo.player.health = 30;
				Keys(WALKKEY);
			}
			else if (T() == 20) { Pose(mo, 2070, -100 + OFF, 180); Keys(WALKKEY); }
			else if (T() >= 40) Upto(KitsInNiche(T_T) == 0, 200, "nicheTakenThen", String.Format("health %d, left %d; %s", mo.health, KitsInNiche(T_T), Where(mo)));
			break;
		case 4:
			if (T() == 0)
			{
				Pose(mo, 2070, -124 + 2 * OFF, 180);
				mo.health = mo.player.health = 30;
				Keys(WALKKEY);
			}
			else if (T() == 20) { Pose(mo, 2070, -100 + 2 * OFF, 180); Keys(WALKKEY); }
			else if (T() >= 40) Upto(KitsInNiche(T_B) == 0, 200, "nicheTakenBefore", String.Format("health %d, left %d; %s", mo.health, KitsInNiche(T_B), Where(mo)));
			break;
		case 5:     // the archway's gate THEN, used: MAP29's words; NOW nothing
			if (T() == 0) { Pose(mo, 2420, -1232 + OFF, 0); PressUse(mo); }
			else if (T() == 1)
			{
				let v = Map30Voice(OneOf("Map30Voice", T_T));
				Check("gateSpeaksThen", h.said == "The yard is locked by day." && v && v.heard == 1, String.Format("\"%s\" heard %d", h.said, v ? v.heard : -1));
				Pose(mo, 2420, -1232, 0); PressUse(mo);
			}
			else if (T() == 2)
			{
				Check("gateSilentNow", h.said == "", String.Format("\"%s\"", h.said));
				Pose(mo, 2072, -3160 + OFF, 180); PressUse(mo);      // the Palace's board's wall THEN: nothing to use
			}
			else if (T() == 3)
			{
				Check("palaceBoardSilentThen", h.said == "", String.Format("\"%s\"", h.said));
				Next();
			}
			break;
		default:
			Done();
		}
	}
	int Bright(Actor a) { return a ? (a.bBright ? 1 : 0) : -1; }
	// a Column (Doom's lamp) at (x, y) at time t: 1 lit, 2 grey (Map30Day), 0 none
	int LampAt(double x, double y, int t)
	{
		let ti = ThinkerIterator.Create("Column");
		Actor a;
		while (a = Actor(ti.Next()))
			if (a.GetClass() == "Column" && TimeOf(a) == t && (a.pos.xy - (x, y + Y(t))).Length() < 2) return a.translation == 0 ? 1 : 2;
		return 0;
	}

	// mode 35: the views (x, y in NOW's coordinates, angle, pitch, time)
	static const double STV[] = {
		2200, -2330, 304, 0, 0,        //  - (shot 1: the level's first words still on the screen; not a view)
		2200, -2330, 304, 0, 0,        //  0 the porch NOW from the street's north-west, the pier's board, the clock
		2150, -2700, 0, -4, 0,         //  1 NOW across the street: the doors, the sign, the wicket
		2200, -2330, 304, 0, 1,        //  2 THEN
		2150, -2700, 0, -4, 1,         //  3 THEN across
		2150, -2700, 0, -4, 2,         //  4 BEFORE: the plain front (another task's site)
		2150, -2700, 0, -4, 3,         //  5 AFTER: Doom's steps and the breach
		2400, -2350, 270, 0, 0,        //  6 NOW down the pavement past the piers
		2250, -112, 180, -4, 1,        //  7 the first-aid post's niche THEN, its plate over it
		2250, -112, 180, -4, 2,        //  8 BEFORE
		2250, -112, 180, -4, 0,        //  9 NOW: the plain front
		1590, -3344, 180, -17, 1,      // 10 THEN's screen from the back row: NOW's square, live, grey
		1300, -3344, 180, -28, 1,      // 11 from the front row
		1590, -3344, 180, -17, 0,      // 12 NOW's screen (blank)
		1590, -3344, 180, -17, 2,      // 13 BEFORE's (lit)
		3020, -3424, 0, -22, 0,        // 14 the market's clock NOW, at 11.45
		2240, 354, 90, -10, 0,         // 15 the bus's face from the square's middle NOW (350 away)
		2240, 354, 90, -10, 1,         // 16 THEN
		2240, 354, 90, -10, 2,         // 17 BEFORE
		2240, 354, 90, -10, 3,         // 18 AFTER
		2288, 56, 90, -6, 0,           // 19 from the gateway NOW (650 away)
		2288, 56, 90, -6, 1,           // 20 THEN
		2288, 56, 90, -6, 2,           // 21 BEFORE
		2288, 56, 90, -6, 3,           // 22 AFTER
		2240, 104, 90, 5, 0            // 23 where the film's camera stands NOW (the player's eye 41 up, the camera's 64)
	};
	void StreetViews(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, n = STV.Size() / 5;
		if (v >= n) { Info(Screens() .. "; " .. Gates()); Done(); return; }
		int t = STV[5 * v + 4];
		static const int TT[] = { AjarThen.T_NOW, AjarThen.T_THEN, AjarThen.T_BEFORE, AjarThen.T_AFTER };
		Pose(mo, STV[5 * v], STV[5 * v + 1] + Y(TT[t]), STV[5 * v + 2], STV[5 * v + 3]);
		Info(String.Format("streetview %d (shot %d): %s facing %.0f", v - 1, v + 1, Where(mo), STV[5 * v + 2]));
	}

	// mode 36: the frame rate in THEN's auditorium facing the screen (the back row), the camera drawing (phase 1), then
	// the camera gone (phase 2: the screen draws no second scene), then the same spot NOW (phase 3, no film there);
	// counted in RenderOverlay (a frame each), over 6 seconds of the clock each, after 2 to settle
	int fpsPhase;
	void FilmRate(Actor mo)
	{
		if (T() == 0) { Pose(mo, 1590, -3344 + OFF, 180, -17); fpsPhase = 1; }
		else if (T() == 8 * 35) { let fm = Map30Film.Get(); if (fm) fm.StopCamera(); fpsPhase = 2; }
		else if (T() == 16 * 35) { Pose(mo, 1590, -3344, 180, -17); fpsPhase = 3; }
		else if (T() == 24 * 35) { fpsPhase = 0; Done(); }
	}
	ui int uiPhase, uiFrames, uiStart;
	override void RenderOverlay(RenderEvent e)
	{
		if (fpsPhase == 0 || mode != 36) return;
		int now = MSTime();
		if (fpsPhase != uiPhase) { uiPhase = fpsPhase; uiFrames = 0; uiStart = now + 2000; return; }
		if (now < uiStart) return;
		uiFrames++;
		if (now - uiStart >= 4000 && uiFrames > 0)
		{
			Console.Printf("AJARTEST info fps phase %d (%s): %d frames in %d ms: %.1f fps", uiPhase,
				uiPhase == 1 ? "THEN facing the screen, the camera drawing" : uiPhase == 2 ? "THEN facing the screen, the camera gone" : "NOW, the same spot",
				uiFrames, now - uiStart, uiFrames * 1000.0 / (now - uiStart));
			uiStart = 0x7fffffff;
		}
	}

	// --- the safe deposit a building site BEFORE (task map30-site; tools/site30.py): 37 its checks, 38 its views
	// (smoke_MAP30_38.cfg; for GLES: EXTRA="+vid_preferbackend 2"). BEFORE the hoarding x 2400..2416, y -2944..-2048
	// (top 144), the gate y -2624..-2496 (its line at x 2400: AJ30KG, blocking, masked), the board y -2432..-2304; the
	// site dug to -32; the cell inside x 2528..2784, y -2656..-2400 (floor -24), its walls 16 thick round it, RED's
	// frame in its west wall (jambs y -2568..-2560 and -2496..-2488 to 80, the mouth y -2560..-2496 behind the gate's
	// north leaf y -2560..-2496, its head a 3D floor 72..80). NOW, THEN and AFTER the front at x 2480 as main's.
	Line SiteLine(double x, double y, int t)
	{
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line k = level.lines[i];
			if (k.v1.p.x != x || k.v2.p.x != x) continue;
			double a = min(k.v1.p.y, k.v2.p.y) - Y(t), b = max(k.v1.p.y, k.v2.p.y) - Y(t);
			if (a < y && y < b) return k;
		}
		return null;
	}
	string SideTex(Line l, int part)
	{
		if (!l) return "none";
		string s = TexMan.GetName(l.sidedef[0].GetTexture(part));
		if (l.sidedef[1]) s = s .. "/" .. TexMan.GetName(l.sidedef[1].GetTexture(part));
		return s;
	}
	static const double SITE_FLOORS[] = {
		2408, -2900, 144,   2408, -2700, 144,   2408, -2300, 144,   2408, -2100, 144,   // the hoarding
		2408, -2560, 8,     2460, -2900, -32,   3000, -2400, -32,   2656, -2528, -24,   // the gate, the ground, the cell's floor
		2520, -2664, 72,    2608, -2664, 56,    2792, -2568, 56,    2624, -2392, 40,    // the cell's four walls
		2520, -2564, 80,    2520, -2492, 80,    2520, -2528, -24                        // the jambs, the mouth
	};
	static const double SITE_FRONT_Y[] = { -2900, -2300, -2080 };
	static const double SITE_PUSH_Y[] = { -2560, -2880, -2300, -2160 };
	static const double SITE_LEAF_SEEN[] = {      // the jambs' inner edges (1 into the mouth) at 48 over the cell's floor; the floor behind
		2520, -2559, 24,    2520, -2497, 24,    2600, -2528, -20
	};
	void SiteChecks(Actor mo)
	{
		let T_B = AjarThen.T_BEFORE;
		if (step == 0 && T() == 0)
		{
			string bad = "";
			int n = SITE_FLOORS.Size() / 3;
			for (int i = 0; i < n; i++)
			{
				double x = SITE_FLOORS[3 * i], y = SITE_FLOORS[3 * i + 1] + Y(T_B), z = FloorAt((x, y));
				if (z != SITE_FLOORS[3 * i + 2]) bad = bad .. String.Format(" (%.0f, %.0f) %.0f not %.0f", x, y - Y(T_B), z, SITE_FLOORS[3 * i + 2]);
			}
			Check("siteHeights", bad == "", String.Format("%d places%s", n, bad));
			Sector ms = SectorAt(2520, -2528 + Y(T_B));
			string head = "none";
			bool headOk = false;
			if (ms.Get3DFloorCount() > 0)
			{
				F3DFloor ff = ms.Get3DFloor(0);
				double lo = ff.bottom.ZatPoint((2520, -2528 + Y(T_B))), hi = ff.top.ZatPoint((2520, -2528 + Y(T_B)));
				head = String.Format("%.0f..%.0f", lo, hi);
				headOk = lo == 72 && hi == 80;
			}
			Check("siteFrameHead", headOk && CZ(2520, -2528 + Y(T_B)) == 512, "the head " .. head);
			Line g = SiteLine(2400, -2560, T_B);
			Check("siteGateLine", g && g.sidedef[1] && (g.flags & Line.ML_BLOCKING) && SideTex(g, Side.mid).IndexOf("AJ30KG") == 0
				&& min(g.v1.p.y, g.v2.p.y) == -2624 + Y(T_B) && max(g.v1.p.y, g.v2.p.y) == -2496 + Y(T_B), SideTex(g, Side.mid));
			Line b = SiteLine(2400, -2368, T_B);
			Check("siteBoard", b && b.sidedef[1] && SideTex(b, Side.bottom).IndexOf("AJ30KP") >= 0, SideTex(b, Side.bottom));
			// sight: from the pavement before the gate into the cell, through the gate and the frame; not through the hoarding
			Actor spot = Actor.Spawn("MapSpot", (2700, -2528 + Y(T_B), -16));
			Pose(mo, 2380, -2528 + Y(T_B), 0);
			bool through = mo.CheckSight(spot, SF_IGNOREVISIBILITY);
			// the frame through ONE leaf: from the pavement before the north leaf's middle (2380, -2528, the eye 41 over
			// the pavement's 8), the lines to both jambs' inner edges at 48 over the cell's floor and to the cell's floor
			// behind the mouth's middle cross the gate's line (x 2400) inside that leaf (y -2560..-2496), 12 or more from
			// its stiles (the meeting stiles and the padlock at -2560, the hinge stile at -2496), and are not stopped
			string leaf = "";
			bool leafOk = true;
			for (int i = 0; i < 3; i++)
			{
				double tx = SITE_LEAF_SEEN[3 * i], ty = SITE_LEAF_SEEN[3 * i + 1], tz = SITE_LEAF_SEEN[3 * i + 2];
				double cy = -2528 + (2400 - 2380) / (tx - 2380) * (ty + 2528), cz = 49 + (2400 - 2380) / (tx - 2380) * (tz - 49);
				spot.SetOrigin((tx, ty + Y(T_B), tz), false);
				bool seen = mo.CheckSight(spot, SF_IGNOREVISIBILITY);
				bool ok = seen && cy >= -2560 + 12 && cy <= -2496 - 12 && cz > 8 && cz < 152;
				leafOk = leafOk && ok;
				leaf = leaf .. String.Format("%s(%.0f, %.0f, %.0f) crosses at y %.1f z %.1f%s", i ? "; " : "", tx, ty, tz, cy, cz, seen ? "" : " NOT SEEN");
			}
			Check("siteFrameThroughOneLeaf", leafOk, leaf);
			Pose(mo, 2380, -2800 + Y(T_B), 0);
			spot.SetOrigin((2700, -2800 + Y(T_B), -16), false);
			bool blind = !mo.CheckSight(spot, SF_IGNOREVISIBILITY);
			spot.Destroy();
			Check("siteSeenThroughGateAndFrame", through && blind, String.Format("through the gate %d, through the hoarding %d", through, !blind));
			// NOW, THEN, AFTER: the front at x 2480 as main's (main's package of 67615fb)
			static const int TS[] = { AjarThen.T_NOW, AjarThen.T_THEN, AjarThen.T_AFTER };
			string fronts = "";
			for (int i = 0; i < 3; i++)
				for (int j = 0; j < 3; j++)
					fronts = fronts .. String.Format("%s%s %.0f %s", fronts == "" ? "" : "; ", TN(TS[i]), SITE_FRONT_Y[j], SideTex(SiteLine(2480, SITE_FRONT_Y[j], TS[i]), Side.mid));
			Check("siteOtherTimesFront", fronts == SITE_MAIN_FRONTS, fronts);
			string before = "";     // BEFORE no front at x 2480: no line there, or the site's ground on both sides, no picture
			for (int j = 0; j < 3; j++)
			{
				Line l = SiteLine(2480, SITE_FRONT_Y[j], T_B);
				if (l && (!l.sidedef[1] || SideTex(l, Side.mid) != "-/-")) before = before .. String.Format(" %.0f %s", SITE_FRONT_Y[j], SideTex(l, Side.mid));
			}
			Check("siteNoFrontBefore", before == "", before);
			Through(mo, 2370, SITE_PUSH_Y[0] + Y(T_B), 0);
		}
		else if (step < 4 && T() == 70)
		{
			Check("siteNoWayIn" .. step, mo.pos.x < 2400 && TimeOf(mo) == T_B, String.Format("pushed east at y %.0f for 70 tics: %s", SITE_PUSH_Y[step], Where(mo)));
			if (step == 3) { Done(); return; }
			Next();
			Through(mo, 2370, SITE_PUSH_Y[step] + Y(T_B), 0);
		}
	}
	const SITE_MAIN_FRONTS = "NOW -2900 AJ29SF; NOW -2300 AJ29SF; NOW -2080 AJ29SF; THEN -2900 AJ29SF; THEN -2300 AJ29SF; THEN -2080 AJ29SF; AFTER -2900 BSTONE2; AFTER -2300 BSTONE2; AFTER -2080 BSTONE2";	// (main's, read from its package of 67615fb; AFTER -2300 since task map30-end: the steps' front there in R3's stretch as its neighbours, AJ30ASF only while R3 is untaken)
	static const double SITE_VIEWS[] = {
		2176, -2528, 0, 0, 2,       //  0 BEFORE the frontage from the carriageway opposite
		2072, -2528, 0, 0, 2,       //  1 from the west pavement opposite
		2090, -2120, 315, 0, 2,     //  2 from the west pavement north of it
		2090, -2900, 45, 0, 2,      //  3 from the west pavement south of it
		2370, -1960, 275, 0, 2,     //  4 from the east pavement at its north end, along the hoarding
		2370, -2990, 85, 0, 2,      //  5 from the east pavement south of it, along the hoarding
		2240, -1600, 290, 0, 2,     //  6 from far up the street
		2240, -3100, 65, 0, 2,      //  7 from far down the street
		2200, -2528, 0, 0, 2,       //  8 the gate from 200
		2304, -2528, 0, 0, 2,       //  9 the gate from 96
		2376, -2528, 0, 0, 2,       // 10 the gate close: the cell, its frame
		2376, -2528, 0, 12, 2,      // 11 close, looking down: the cell's floor through the frame
		2392, -2528, 50, 0, 2,      // 12 through the gate to the left (north-east)
		2392, -2528, 310, 0, 2,     // 13 through the gate to the right (south-east)
		2304, -2368, 0, 0, 2,       // 14 the board from 96
		2352, -2368, 0, -8, 2,      // 15 the board close
		2272, -2368, 0, 0, 2,       // 16 the board from 128
		2176, -2528, 0, 0, 1,       // 17 THEN the same place from the carriageway (unchanged)
		2304, -2528, 0, 0, 1,       // 18 THEN from 96
		2176, -2528, 0, 0, 0,       // 19 NOW from the carriageway (unchanged)
		2440, -2900, 45, 0, 2,      // 20 (a camera inside the site, never stood on by him) from its south-west corner
		2700, -2300, 240, 0, 2,     // 21 (inside) north of the cell: the scaffold, the frame's back
		3150, -2200, 210, 0, 2,     // 22 (inside) from the north-east over the hall
		2650, -2528, 180, 0, 2,     // 23 (inside) in the cell: the frame from inside, the gate beyond
		2450, -2528, 0, 0, 2,       // 24 (inside) behind the gate: the cell square ahead
		3000, -2930, 110, 0, 2      // 25 (inside) from the south: the hall, the pit, the ledge
	};
	static const double RAW_VIEWS[] = {
		1952, 250, 270, 0, 2,       //  0 BEFORE frame a in the square's pier, empty
		1952, 250, 270, 0, 1,       //  1 THEN the same: the Institute's frame
		1216, -3480, 270, 0, 2,     //  2 BEFORE frame b in the auditorium, empty
		3130, -3424, 0, 0, 2,       //  3 BEFORE frame c in the market hall, PINK in it
		2376, -2528, 0, 0, 2,       //  4 BEFORE the cell's frame through the site's gate
		2650, -2528, 180, 0, 2      //  5 BEFORE the cell's frame from inside the cell
	};
	string FaceOf(int id) { Line l = L(id); return l ? TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) : "-"; }
	void RawFrameViews(Actor mo)
	{
		if (T() == 20)
		{
			string faces = String.Format("145 %s, 146 %s, 125 %s, 127 %s", FaceOf(145), FaceOf(146), FaceOf(125), FaceOf(127));
			Check("rawFacesBefore30", FaceOf(145) ~== "AJRAWFR" && FaceOf(146) ~== "AJRAWFR", faces);
			Check("instituteFaceThen30", FaceOf(125) ~== "AJFRAME", faces);     // (127 THEN holds PINK's old self)
		}
		if (T() % 70 != 35) return;
		int v = T() / 70, n = RAW_VIEWS.Size() / 5;
		if (v >= n) { Done(); return; }
		int t = RAW_VIEWS[5 * v + 4];
		Pose(mo, RAW_VIEWS[5 * v], RAW_VIEWS[5 * v + 1] + Y(t), RAW_VIEWS[5 * v + 2], RAW_VIEWS[5 * v + 3]);
		Info(String.Format("rawview %d (shot %d): %s facing %.0f", v, v + 1, Where(mo), RAW_VIEWS[5 * v + 2]));
	}
	void SiteViews(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, n = SITE_VIEWS.Size() / 5;
		if (v >= n) { Done(); return; }
		int t = SITE_VIEWS[5 * v + 4];
		Pose(mo, SITE_VIEWS[5 * v], SITE_VIEWS[5 * v + 1] + Y(t), SITE_VIEWS[5 * v + 2], SITE_VIEWS[5 * v + 3]);
		Info(String.Format("siteview %d (shot %d): %s facing %.0f", v, v + 1, Where(mo), SITE_VIEWS[5 * v + 2]));
	}

	// --- the leftovers' views (task map30-leftovers): modes 42 and 43, a view every 70 tics (x, y, angle, pitch, time) --
	static const double BOARD_VIEWS[] = {
		2608, 564, 270, 0, 0,       //  0 NOW the town plan at reading distance (68): lamps 1..3 lit
		2608, 624, 270, 0, 0,       //  1 from 128
		2200, 584, 0, 0, 0,         //  2 the shelter from the square: the route board, lines 3 and 4 lit
		2540, 640, 315, 0, 0,       //  3 the plan and the route board, one round the corner from the other
		2608, 564, 270, 0, 0,       //  4 lamp 1 unlit (frame a's door taken down at the view's tic 20): reading distance
		2608, 624, 270, 0, 0,       //  5 from 128
		2540, 640, 315, 0, 0,       //  6 both boards
		2608, 564, 270, 0, 1,       //  7 THEN at reading distance (lamp 1 unlit THEN)
		2288, 56, 94, -6, 0,        //  8 NOW the depot's name from the gateway, toward the garage's middle
		2288, 56, 80, -6, 0,        //  9 ... toward its east end
		2340, 120, 96, -6, 0,       // 10 NOW from the square's south-east part, toward the garage's middle
		2385, 90, 98, -6, 0,        // 11 ... from its south-east corner, by the east house's front
		2288, 56, 94, -6, 1,        // 12 THEN from the gateway
		2288, 56, 80, -6, 1,        // 13
		2340, 120, 96, -6, 1,       // 14 THEN from the square's south-east part
		2385, 90, 98, -6, 1         // 15
	};
	static const double BARROW_VIEWS[] = {
		2200, -2528, 0, 0, 2,       //  0 BEFORE the gate from 200
		2304, -2528, 0, 0, 2,       //  1 from 96
		2376, -2528, 0, 0, 2,       //  2 close: the frame clear
		2392, -2528, 310, 0, 2,     //  3 through the gate to the right (south-east)
		2385, -2500, 300, 10, 2,    //  4 close, looking south-east down through the south leaf
		2380, -2470, 295, 8, 2,     //  5 from the pavement at the gate's north end
		2370, -2990, 85, 0, 2,      //  6 along the hoarding from the south (the bodies unseen over it)
		2370, -1960, 275, 0, 2,     //  7 along the hoarding from the north
		2420, -2690, 326, 18, 2,    //  8 (a camera inside the site) just behind the gate: the wheelbarrow
		2464, -2650, 270, 14, 2,    //  9 (inside) the wheelbarrow's side from 70
		2528, -2720, 270, 18, 2,    // 10 (inside) the mixer from 64 north
		2492, -2752, 320, 10, 2,    // 11 (inside) the mixer from the north-west, close
		2620, -2880, 134, 12, 2     // 12 (inside) both from the south-east, by the ladder
	};
	void LeftView(Actor mo, int v, double x, double y, double ang, double pitch, int t, string what)
	{
		Pose(mo, x, y + Y(t), ang, pitch);
		Info(String.Format("%s %d (shot %d): %s facing %.0f pitch %.0f", what, v, v + 1, Where(mo), ang, pitch));
	}
	void BoardViews(Actor mo)
	{
		int v = T() / 70, n = BOARD_VIEWS.Size() / 5;
		if (v == 4 && T() % 70 == 20)
		{
			AjarFrame f = F(105);
			if (f && f.door) h.Unhang(f);
			Info(String.Format("frame a's door taken down: %s", f && !f.door ? "done" : "not done"));
		}
		if (T() % 70 == 30 && v < n) Info(String.Format("plan lamps: %s %s %s", Lamp(705), Lamp(706), Lamp(707)));
		if (T() % 70 != 35) return;
		if (v >= n) { Done(); return; }
		int i = 5 * v, t = BOARD_VIEWS[i + 4];
		LeftView(mo, v, BOARD_VIEWS[i], BOARD_VIEWS[i + 1], BOARD_VIEWS[i + 2], BOARD_VIEWS[i + 3], t, "boardview");
	}
	// mode 44 (task other-one): the store's arcade's gate in the High Street's west front (y -1456..-1328) and MAP08's
	// arcade behind its bars NOW (tools/other30.py), the marine before the store's door; the board doors THEN, BEFORE,
	// AFTER (x, y, angle, pitch, time)
	static const double OTHER_VIEWS[] = {
		2230, -1400, 182, 0, 0,     //  0 NOW straight on from the carriageway: the marine at the far end
		2300, -1420, 182, 0, 0,     //  1 from the east kerb
		2080, -1392, 180, 0, 0,     //  2 close to the bars
		2300, -1000, 237, 0, 0,     //  3 from up the street, at a flat angle
		2300, -1800, 122, 0, 0,     //  4 from down the street
		2230, -300, 262, 0, 0,      //  5 from the square's side, far
		2120, -1200, 249, 0, 0,     //  6 close, at a flat angle from the north
		2070, -1392, 180, -25, 0,   //  7 close, looking up through the bars: the glass roof
		2230, -1400, 182, 0, 1,     //  8 THEN straight on: the board doors
		2230, -1400, 182, 0, 2,     //  9 BEFORE
		2230, -1400, 182, 0, 3,     // 10 AFTER
		2120, -1250, 240, 0, 1,     // 11 THEN close, at a slant
		// one wall (task arcade-one-wall, 2026-12-25; Vadim's two spots): the block between THE ARCADE and the gate
		2100, -1724, 159, 0, 0,     // 12 NOW THE ARCADE's mouth from the pavement, the block's street end at the right
		2140, -1365, 212, -4, 0,    // 13 NOW from the lamp before the gate: the mouth, the three shops, the bars
		2090, -1345, 228, 0, 0,     // 14 NOW close: the arcade's south wall behind the bars, the shops beside them
		2330, -1530, 180, -8, 0,    // 15 NOW the front from across the street
		2140, -1365, 212, -4, 1     // 16 THEN as 13
	};
	void OtherViews(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, n = OTHER_VIEWS.Size() / 5;
		if (v >= n) { Done(); return; }
		int i = 5 * v;
		int t = OTHER_VIEWS[i + 4];
		LeftView(mo, v, OTHER_VIEWS[i], OTHER_VIEWS[i + 1], OTHER_VIEWS[i + 2], OTHER_VIEWS[i + 3], t, "otherview");
	}
	// mode 45 (task other-one): in the High Street NOW before the gate, looking at the marine through the bars. While the
	// archway's company stands he only looks about; the company killed, the scene runs: he turns, they look, he goes in
	// at the store's door, it shuts, he is gone. The gate lets no one and no shot by. Shots every 35 tics from tic 140
	// (tools/smoke_MAP30_45.cfg).
	void OtherScene(Actor mo)
	{
		let o = OtherOne30.Get();
		int t = T();
		if (!o) { if (t == 5) { Check("otherHandler", false); Done(); } return; }
		if (t == 4)
		{
			Pose(mo, 2100, -1392, 180, 0);
			Check("otherGateBlocksWalk", !mo.CheckMove((1990, -1392)) && !mo.CheckMove((2000, -1420)));
			FLineTraceData d;
			mo.LineTrace(180, 200, 0, TRF_THRUACTORS, 32, data: d);
			Check("otherGateStopsShots", d.HitType == TRACE_HitWall && d.HitLocation.x >= 2008,
				String.Format("hit %d at %.0f", d.HitType, d.HitLocation.x));
		}
		if (t >= 6 && o.fig)
		{
			Vector2 s = o.Seen(o.fig.pos.xy);
			Vector2 e = (2230, -1400);
			Pose(mo, e.x, e.y, VectorAngle(s.x - e.x, s.y - e.y), 0);
		}
		if (t == 10)
			Check("otherFigureStands", o.fig != null && o.step == 1, String.Format("step %d", o.step));
		if (t == 12)
			Check("otherArchFound", o.arch.Size() >= 6 && o.ArchLeft() >= 6, String.Format("%d found, %d alive", o.arch.Size(), o.ArchLeft()));
		if (t == 100) Check("otherSeenThroughGate", o.Sees(mo));
		if (t == 140)
		{
			Check("otherWaitsForCompany", o.step == 1 && o.looked == 0, String.Format("step %d looked %d", o.step, o.looked));
			for (int i = 0; i < o.arch.Size(); i++)
				if (o.arch[i] && o.arch[i].health > 0) o.arch[i].DamageMobj(null, null, 100000, "None", DMG_FORCED);
			Info(String.Format("other: the archway's company killed, %d left", o.ArchLeft()));
		}
		if (t > 140 && o.step >= 2 && !sceneAt) { sceneAt = t; Info(String.Format("other: the scene begins at tic %d", t)); }
		if (t == 230) Check("otherSceneBegins", sceneAt > 0 && sceneAt <= 140 + 50, String.Format("at %d", sceneAt));
		if (t > 140 && o.step == 3 && !faceAt) faceAt = t;
		if (t > 140 && o.step == 6 && !doorAt)
		{
			doorAt = t;
			Info(String.Format("other: the door opens at tic %d (they looked from %d)", t, faceAt));
		}
		if (t == 600)
		{
			Check("otherLookedAtEachOther", faceAt > 0 && doorAt - faceAt >= 70, String.Format("%d..%d", faceAt, doorAt));
			Check("otherGone", o.step == 9 && !o.fig, String.Format("step %d", o.step));
			let si = level.CreateSectorTagIterator(OtherOne30.DOOR_TAG);
			int sn = si.Next();
			bool shut = sn >= 0 && level.sectors[sn].ceilingplane.ZAtPoint(level.sectors[sn].centerspot) <= level.sectors[sn].floorplane.ZAtPoint(level.sectors[sn].centerspot) + 1;
			Check("otherDoorShut", shut, String.Format("sector %d", sn));
			Done();
		}
	}
	int sceneAt, faceAt, doorAt;
	void BarrowViews(Actor mo)
	{
		if (T() % 70 != 35) return;
		int v = T() / 70, n = BARROW_VIEWS.Size() / 5;
		if (v >= n) { Done(); return; }
		int i = 5 * v, t = BARROW_VIEWS[i + 4];
		LeftView(mo, v, BARROW_VIEWS[i], BARROW_VIEWS[i + 1], BARROW_VIEWS[i + 2], BARROW_VIEWS[i + 3], t, "barrowview");
	}
}
