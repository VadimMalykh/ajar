// MAP28's checks (tools/map_return.py; map28.zs the 15th's minute; quarter.zs the stillness and the rig's words; night.zs
// the door rest; PLAN.md, "MAP28, stage 1: the hall, as built"). MAP=MAP28 MODE=n tools/smoke.sh. The modes start at 3:
// ajar.zs runs MAP01's tour at MODE 2 on a map it does not name and clears the monsters at MODE 1.
//   3 part 1 whole, by walking and USE: AFTER, the leaf, the held cast, the checkpoint, the goods door sealed, the
//     hall's frames, the clocked door down, through RED, the rig (the room shuts), the 13th: held in the room, the
//     clocked door down (the room opens), the bare rig, the checkpoint, the goods door bolted, the rest, out by the
//     squeeze, the bolt drawn from the post, in by the goods door, out with the clocked door, the hall's frames
//     (dressing), the machine, the way out; STAGE 2 (Hill): on through the transit house's north door, the stop, PORTERS'
//     bay (the clocked door in 123, the shutter NOW down, the clock stopped, through to NOW), out on the knoll, the deck,
//     frame 104, the blasting box, the west steps, over the wreck, the low road past x 1056 and round its bend (one
//     tunnel); STAGE 3: from there
//     map28depottest.zs's MODE 9 walk goes on with the door he carries (Map28DepotTest.whole): the drop, the halt, 125,
//     the ruin, 106, YELLOW, the yard, the stand, the wicket, the lane (levelExited); its checks are counted here
//   4 arranged, ten runs each: BLUE in f1 across the mancubus's row, BLUE in f2 across the rocket; the baron turns
//   5 the edges: the rest on the 15th, the checkpoint and the monsters, the room shut behind him (one from the room
//     follows through the rig, killed on the 13th; none from the corridor), BLUE at the held room door, the machine
//     holds again, AFTER's monster through the leaf; MAP21's goods lift's doorway shut on both days, its words
//   6 views (tools/smoke_MAP28_6.cfg shoots at 70 n)
//   30 the empty test frame of the 15th (tools/stand21.py): what it says to empty hands, to BLUE and to the clocked
//     door, none of them hung; none on the 13th; its views on the 15th and of its wreck AFTER
//   29 views of the check frame's room, both days: the check frame, rig 2 (task map28-check-frame)
//   31 the night's company (task map28-night-company, 2026-12-25; map28.zs ArrivalTick, map28depot.zs NightTick): through the
//     check frame, the company that came after him and its words (EXTRA="+set ajar_flipphase 5": the door taken down at
//     once, that alone); the way out built: held for one far off, both mouths refuse, it is brought to the stair or the
//     hall and walks to him, dead they let go; five large and small brought once each; VIOLET down again, the mouths as before; held for a
//     fight sprung and still to come until the last has come and died; saved and loaded while held (tools/smoke_MAP28_31.cfg,
//     as smoke_FLIP_3.cfg), then out by the mouth
//   54 the fought walk (2026-12-25, foughtwalk.zs): the walk of mode 3 with every company left in, no god mode and no
//     1000 health, nobody killed by script, the hand fighting what it sees; the walk's own checks run with it
//     (tools/fought.sh MAP28 54). What it needs beside: Map28Fought, below
// NOW's coordinates; the 13th (THEN) y + 4096, the 15th (SIDE) y + 8192, AFTER y - 4096. The hall x -128..896, y
// 3584..4352 (its local frame: HL(x, y)); the post x 912..1168, y 4160..4480, its turnstile (a squeeze) x 1168..1184,
// y 4384..4432, the goods door beside it x 1168..1184, y 4224..4320; the corridor x 1184..1376, y 4096..4576 (the rest's
// rail at y 4576, x 1216..1344; RED's far side in its south wall, x 1248..1312, the 15th only); the rig's room x 1392..1648, y 4224..4480, the rig in its east wall (y 4320..4384). The way
// out (the 13th): x -384..-144 by y 3904..4032, south to the covered way x -320..-192, y 3296..3616, the transit house's
// north door at y 3280 (part 2, the hill: tools/map_return_hill.py; its modes 7 and 8 are map28hilltest.zs's).

// MODE=54, the fought walk (foughtwalk.zs): what the walk of mode 3 needs with the monsters in, for both its handlers
// (Map28Test to the low road, Map28DepotTest from there). null in every other mode.
class Map28Fought play
{
	const JUMP = 100;               // farther than this in a tic: through a door (the nearest far side is 200 off)
	Vector2 was;                    // where he was a tic ago
	bool hasWas;
	int hops;                       // the doors gone through since the leg through one began (X)
	int quick;                      // tics after a USE in which the hand is not asked: the walk looks at what the USE did
	int led;                        // the tics of the step in which he was led round (foughtwalk.zs, Round)
	int late;                       // the steps that ran out of time
	Vector2 xFrom, xLast;           // the leg through a door: where it began, where he last got on
	int xStuck;
	bool xBack;

	// the head of each of the walk's tics: true, the walk waits. `crossing`: the step is a leg through a door
	bool Waits(PlayerPawn mo, int step, string area, bool crossing)
	{
		let fw = AjarFoughtWalk.Get();
		if (hasWas && (mo.pos.xy - was).Length() > JUMP)
		{
			if (crossing) hops++;
			else
			{
				// thrown, or slid by his own pace, through a door the walk is not going through now: back before it
				fw.Note(String.Format("through a door out of turn, to (%.0f,%.0f): set back to (%.0f,%.0f)", mo.pos.x, mo.pos.y, was.x, was.y));
				mo.SetOrigin((was, level.PointInSector(was).floorplane.ZatPoint(was)), false);
				mo.vel = (0, 0, 0);
			}
		}
		was = mo.pos.xy;
		hasWas = true;
		if (quick > 0) { quick--; return false; }
		fw.area = area;
		bool waits = fw.Holds(mo, String.Format("step %d, %s", step, area));
		if ((mo.pos.xy - was).Length() > JUMP) hops++;      // (Holds set him back before the door)
		was = mo.pos.xy;
		return waits;
	}
	void Posed(Actor mo) { was = mo.pos.xy; }
	void Begins() { led = xStuck = 0; xBack = false; }
	// a leg that gets nowhere is walked round on foot, as in MAP30: true, he is led and the leg waits
	bool LedRound(Actor mo, Vector2 p)
	{
		if (led > 700 || !AjarFoughtWalk.Get().Round(PlayerPawn(mo), p)) return false;
		led++;
		return true;
	}
	void CrossBegins(Actor mo) { hops = 0; xFrom = xLast = mo.pos.xy; xStuck = 0; xBack = false; }
	// a leg through a door that gets nowhere (moved off the door's middle by a fight): true, back to where it began first
	bool CrossStuck(Actor mo)
	{
		if ((mo.pos.xy - xLast).Length() > 8) { xLast = mo.pos.xy; xStuck = 0; }
		else if (++xStuck >= 50) { xStuck = 0; xBack = true; }
		return xBack;
	}
	// a step out of time: the walk goes on with the next one, the third time it is given up; true: given up
	bool TooLate(PlayerPawn mo)
	{
		if (++late < 3) return false;
		AjarFoughtWalk.Get().Finish(mo, "the walk given up, its third step out of time");
		return true;
	}
	// the part of the map he is in, by its day, for the table's comparison of the runs
	static string Area(Actor mo, AjarThen when)
	{
		int t = when.TimeOf(mo.pos.xy);
		double x = mo.pos.x, y = mo.pos.y - (t == AjarThen.T_THEN ? 4096 : t == AjarThen.T_SIDE ? 8192 : t == AjarThen.T_AFTER ? -4096 : 0);
		string w = t == AjarThen.T_THEN ? "THEN, " : t == AjarThen.T_SIDE ? "the 15th, " : t == AjarThen.T_AFTER ? "AFTER, " : "NOW, ";
		if (x > 5100) return w .. "the station";
		if (x > 3280) return w .. "the theatre";
		if (y > 3624 && x > -400)
		{
			if (x < -128) return w .. "the hall's west end";
			if (x < 912) return w .. "the machine hall";
			return w .. (x < 1184 ? "the post" : x < 1392 ? "the wing's corridor" : "the check frame's room");
		}
		if (x < 860)
		{
			if (y > 3284) return w .. "the covered way";
			if (y > 2952) return w .. "the transit house";
			if (mo.pos.z < -60) return w .. "the ravine";
			return w .. (y > 2592 ? "the knoll" : y > 2400 ? "the footbridge" : "the hillside south");
		}
		if (x < 1056 && y > 3000) return w .. "the goods cellar";
		if (x < 1440 && y > 2400) return w .. "the low road";
		if (y > 3224) return w .. (x < 2256 ? "the back lane" : "the halt");
		if (y > 2800) return w .. (x < 2200 ? (t == AjarThen.T_NOW ? "the ruin" : "the shop") : "the shelter of the halt");
		if (y > 2180) return w .. "the yard";
		if (y > 1874) return w .. "the lane";
		if (x > 2440 && y < 1512) return w .. (x > 2704 && y > 1430 ? "the line office" : "the night room and its stair");
		if (x > 2704) return w .. (y > 1640 ? "the square" : "the line office");
		return w .. "the square";
	}
}

class Map28Test : EventHandler
{
	Map28Fought ft;                 // MODE=54
	const OFF = 4096;
	const SY = 8192;
	const AY = -4096;
	const WALKKEY = 0x1900;
	const STEP_LIMIT = 500;          // a step that takes longer has failed
	int tic, cur, tt;
	int checks, fails;
	bool finished;
	AjarHandler h;
	AjarThenHandler th;
	AjarStillness still;
	Map28Scene scene;
	AjarNight nh;
	AjarDoor clocked, shadow, red15, blue;
	NightStand stand15, stand13;
	Actor fatso, rev, baron, knight;
	int viewN;

	bool Testing() { int k = CVar.GetCVar("ajar_autotest").GetInt(); return (k >= 3 && k <= 6 || k == 29 || k == 30 || k == 31 || k == 54) && level.mapname ~== "MAP28"; }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		if (now) tt = tic - cur;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	bool End(int n) { return Seg(n) && tt == n - 1; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done() { if (!finished) Console.Printf("AJARTEST returnDone=1 checks=%d failed=%d", checks, fails); finished = true; }

	// --- the place ---------------------------------------------------------------------------------------------------
	static Vector2 HL(double x, double y, double dy = 0) { return (x - 128, y + 3584 + dy); }     // the hall's local point
	static double HX(double x) { return x - 128; }
	static double HY(double y, double dy = 0) { return y + 3584 + dy; }
	int TimeOf(Actor a) { return th.when.TimeOf(a.pos.xy); }
	string TN(int t) { return t == AjarThen.T_SIDE ? "SIDE" : AjarMapCount.Name(t); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Line L(int id) { return h.FindLine(id); }
	int Dest(int id) { Line l = L(id); return l && l.getPortalDestination() ? l.getPortalDestination().GetID(0) : 0; }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) angle %.0f %s", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z, a.angle, TN(TimeOf(a))) : "gone"; }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Carried() { return h.carried ? h.carried.Label() : "nothing"; }
	// the goods door (x 1168..1184, y 4224..4320) at time dy: open?
	bool GoodsOpen(double dy) { Sector s = level.PointInSector((1176, 4272 + dy)); return s.ceilingplane.ZAtPoint((1176, 4272 + dy)) - s.floorplane.ZAtPoint((1176, 4272 + dy)) > 56; }
	// frames 131 and 132 are the last part's since its third version (2026-12-10: the station's and the property store's,
	// THEN alone, east of x 3300), not the 13th's copies of the dummy frames 111 and 112
	bool LastOnly(int id) { AjarFrame f = F(id); return !f || f.pos.x > 3300; }
	int NoColourThen()
	{
		int n = 0;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		// (the depot's ground THEN is left out: YELLOW and the halt's two fixed doors are stage 3's, not the 13th's hall; and
		// VIOLET in the last part's square, door 4 of the bus, 2026-12-09: there and nowhere else; the second version, the
		// same day: the fixed doorway behind door 5 of the bus, and GREEN in MAP05's station; the third version, 2026-12-10:
		// GREEN in the theatre's property store, x 3300..4600, y 1840..2930)
		while (d = AjarDoor(di.Next())) if (!d.IsClocked() && !d.IsShadow() && TimeOf(d) == AjarThen.T_THEN && !Map28Depot.InBox(d.pos.xy, 1056, 1920, 3264, 3632)
			&& !((d.args[1] == 5 || d.nailer == d) && Map28Depot.InBox(d.pos.xy, 1536, 860, 2816, 1930))
			&& !Map28Depot.InBox(d.pos.xy, 5120, 1728, 7616, 3920) && !Map28Depot.InBox(d.pos.xy, 3300, 1840, 4600, 2930)) n++;
		return n;
	}
	string Doors()
	{
		return String.Format("clocked in %d, its leaf in %d; 141->%d 161->%d 142->%d 122->%d 134->%d 135->%d 136->%d; carried %s; said: %s",
			clocked.frame ? clocked.frame.args[0] : 0, shadow.frame ? shadow.frame.args[0] : 0, Dest(141), Dest(161), Dest(142), Dest(122),
			Dest(134), Dest(135), Dest(136), Carried(), h.said);
	}
	bool Said(string s) { return h.said.IndexOf(s) >= 0; }
	string StillSaid() { return String.Format("held %d, stills %d, lets %d", still.heldNow, still.stills, still.lets); }
	bool InBox(Actor a, double x1, double y1, double x2, double y2) { return a && a.pos.x >= x1 && a.pos.x <= x2 && a.pos.y >= y1 && a.pos.y <= y2; }

	// --- the player's controls (as quartertest.zs) ----------------------------------------------------------------
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		if (ft) ft.Posed(mo);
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
	void MachineIn(Actor mo) { HangIn(mo, clocked, 141); still.Update(); }
	void MachineOut(Actor mo) { TakeDown(mo, 141); still.Update(); }
	Actor Put(class<Actor> kind, double x, double y, double ang, Actor victim = null)
	{
		let a = Actor.Spawn(kind, (x, y, FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		if (victim) { a.target = victim; a.SetState(a.SeeState); }
		return a;
	}
	// everything of Doom's at a time gone (monsters, dead or alive, and missiles)
	void Clear(int t)
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile) && TimeOf(a) == t) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
	}
	// the living monsters at a time killed (as by a shot: they die and fall), how many
	int Kill(int t, double xMax = 100000)
	{
		Array<Actor> them;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == t && a.pos.x < xMax) them.Push(a);
		for (int i = 0; i < them.Size(); i++) them[i].DamageMobj(null, null, 100000, 'None', DMG_FORCED);
		return them.Size();
	}
	int Alive(int t)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) == t) n++;
		return n;
	}

	// --- the walk: steps, each run every tic until it says it is done --------------------------------------------------
	int step, sn, stepAt;
	Vector2 lastP;
	int crossStep;                  // the step the last X() call was for, + 1
	bool St() { return sn++ == step; }
	void Next() { step++; stepAt = tic; Keys(); if (ft) ft.Begins(); }
	bool Waited(int n) { return tic - stepAt >= n; }
	void Aim(Actor mo, Vector2 p) { mo.angle = VectorAngle(p.x - mo.pos.x, p.y - mo.pos.y); mo.pitch = 0; }
	// walk to p; done within r of it
	bool W(Actor mo, Vector2 p, double r = 12)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() < r) { Keys(); return true; }
		if (ft && ft.LedRound(mo, p)) { stepAt++; Keys(); return false; }
		Aim(mo, p);
		Keys(d.Length() < 40 ? 0x0a00 : WALKKEY);
		return false;
	}
	// walk toward p, beyond a frame: done the tic the walk jumps (he has come out of the frame's other side)
	bool X(Actor mo, Vector2 p)
	{
		if (ft && crossStep != step + 1) ft.CrossBegins(mo);
		bool jumped = crossStep == step + 1 && (ft ? ft.hops % 2 == 1 : (mo.pos.xy - lastP).Length() > 40);
		crossStep = step + 1;
		lastP = mo.pos.xy;
		if (jumped) { Keys(); return true; }
		if (ft && ft.CrossStuck(mo)) { if (W(mo, ft.xFrom)) ft.xBack = false; return false; }
		Aim(mo, p);
		Keys(WALKKEY);
		return false;
	}
	// face the way given, still; USE
	void UseAt(Actor mo, double ang)
	{
		mo.angle = ang;
		mo.pitch = 0;
		mo.vel = (0, 0, 0);
		Keys();
		h.said = "";
		PressUse(mo);
		if (ft) ft.quick = 6;
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;       // (MODE 31's load: the test goes on in the level loaded)
		if (Testing() && out31)
		{
			Check("theMouthLetsHimOut", !Map28Depot.Get().mouthsHeld, "the level ends");
			Done();
			CVar.FindCVar("ajar_done").SetInt(1);
		}
		// MAP28's next is MAP28 again: no test runs there twice
		if (Testing()) { Info("the level ends"); CVar.FindCVar("ajar_autotest").SetInt(0); }
	}

	// MODE 4: who hit the baron (or the hell knight), and with whose shot
	bool baronHitByFatso, baronHitByRev;
	string firstHit;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || CVar.GetCVar("ajar_autotest").GetInt() != 4) return;
		if (e.Thing && (e.Thing == baron || e.Thing == knight))
		{
			if (firstHit == "") firstHit = String.Format("%s by %s (inflictor %s) at %d, its target then %s, threshold %d", e.Thing.GetClassName(), e.DamageSource ? e.DamageSource.GetClassName() : 'none',
				e.Inflictor ? e.Inflictor.GetClassName() : 'none', level.maptime, e.Thing.target ? e.Thing.target.GetClassName() : 'none', e.Thing.threshold);
			if (fatso && e.DamageSource == fatso) baronHitByFatso = true;
			if (rev && e.DamageSource == rev) baronHitByRev = true;
		}
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		still = AjarStillness.Get();
		scene = Map28Scene.Get();
		nh = AjarNight.Get();
		if (!th || !th.ready || !still || !still.ready || !scene || !nh || !nh.ready) return;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (AjarFoughtWalk.On())
		{
			mode = 3;
			if (!ft) ft = new("Map28Fought");
			// (from tic 3 on: the start's checks first; the depot's handler asks once the walk is handed on)
			if (tic >= 3 && !handed && !finished && ft.Waits(PlayerPawn(mo), step, Map28Fought.Area(mo, th.when), crossStep == step + 1)) return;
		}
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red15 = d;
				else if (d.args[1] == 2) blue = d;
			}
			for (int i = 0; i < nh.stands.Size(); i++)
			{
				if (nh.stands[i].tid == 2890) stand15 = nh.stands[i];
				if (nh.stands[i].tid == 2891) stand13 = nh.stands[i];
			}
			FindCast();
			if (!ft)
			{
				mo.player.cheats |= CF_GODMODE;
				mo.player.health = mo.health = 1000;
			}
			stepAt = 1;
		}
		cur = 2;
		sn = 0;
		if (handed) return;             // MODE 3 on at the depot: Map28DepotTest walks and counts into ours
		if (!finished && mode != 6 && mode != 29 && mode != 30 && mode != 4 && tic - stepAt > STEP_LIMIT)
		{
			Check(String.Format("step%dInTime", step), false, "timed out: " .. Where(mo) .. "; " .. Doors());
			if (!ft || ft.TooLate(PlayerPawn(mo))) Done(); else Next();
		}
		if (finished) { Keys(); return; }
		if (mode == 3) Whole(mo);
		else if (mode == 4) Arranged(mo);
		else if (mode == 5) Edges(mo);
		else if (mode == 6) Views(mo);
		else if (mode == 29) RoomViews(mo);
		else if (mode == 30) TestFrame(mo);
		else if (mode == 31) Night31(mo);
		Drive(mo);
	}
	void FindCast()
	{
		fatso = Map28Scene.Tid(Map28Scene.FATSO);
		rev = Map28Scene.Tid(Map28Scene.REV);
		baron = Map28Scene.Tid(Map28Scene.BARON);
		knight = Map28Scene.Tid(Map28Scene.KNIGHT);
	}
	int CastThere() { int n = 0; for (int t = Map28Scene.FIRST; t <= Map28Scene.LAST; t++) if (Map28Scene.Tid(t)) n++; return n; }
	int CastHeld() { int n = 0; for (int t = Map28Scene.FIRST; t <= Map28Scene.LAST; t++) { let a = Map28Scene.Tid(t); if (a && still.IsHeld(a)) n++; } return n; }
	int ShotsThere() { int n = 0; for (int i = 0; i < scene.missiles.Size(); i++) if (scene.missiles[i]) n++; return n; }
	int ShotsHeld() { int n = 0; for (int i = 0; i < scene.missiles.Size(); i++) if (scene.missiles[i] && still.IsHeld(scene.missiles[i])) n++; return n; }

	// === MODE=3: part 1 whole, by walking and USE ======================================================================
	int afterCompany, heldAtStart, sideKilled;
	bool handed;                    // the walk handed on to Map28DepotTest at the low road (MODE 3)
	void Whole(Actor mo)
	{
		// --- AFTER: the start, the company, the way to the leaf
		if (St() && Waited(2))
		{
			Check("startsAfter", TimeOf(mo) == AjarThen.T_AFTER && (mo.pos.xy - (-160, -128)).Length() < 2 && abs(mo.angle) < 1, Where(mo));
			Check("hungAtStart", clocked.frame == F(141) && shadow.frame == F(161) && Dest(141) == 161 && Dest(161) == 141, Doors());
			Check("theThirteenthHasNoColourDoor", NoColourThen() == 0 && LastOnly(131) && LastOnly(132) && !F(133) && !L(221) && !L(222) && !L(261) && !L(262) && L(241) && L(242)
				&& red15 && blue && !red15.frame && !blue.frame && !Dest(241) && !Dest(242), String.Format("colour doors on the 13th %d; frames 131..133 %d %d %d; far sides 221 %d 222 %d", NoColourThen(), F(131) != null, F(132) != null, F(133) != null, L(221) != null, L(222) != null));
			Check("goodsDoorsShut", !GoodsOpen(OFF) && !GoodsOpen(SY), String.Format("13th open %d, 15th open %d", GoodsOpen(OFF), GoodsOpen(SY)));
			Check("roomDoorOpenWhileRigEmpty", Map28Rig.Open(OFF) && Map28Rig.Open(SY), String.Format("head the 13th %.1f, the 15th %.1f", Map28Rig.HeadAt(OFF), Map28Rig.HeadAt(SY)));
			afterCompany = Alive(AjarThen.T_AFTER);
			Check("afterHasItsCompany", afterCompany >= (G_SkillPropertyInt(SKILLP_ACSReturn) >= 2 ? 20 : 10) && afterCompany <= 20 && Alive(AjarThen.T_THEN) == 0, String.Format("%d alive AFTER at skill %d, %d on the 13th", afterCompany, G_SkillPropertyInt(SKILLP_ACSReturn), Alive(AjarThen.T_THEN)));
			heldAtStart = still.heldNow;
			Check("castHeldFromTheStart", CastHeld() == CastThere() && CastThere() >= 12 && ShotsHeld() == ShotsThere() && ShotsThere() == 7 && still.heldNow == CastThere() + ShotsThere(),
				String.Format("cast %d of %d held, shots %d of %d; ", CastHeld(), CastThere(), ShotsHeld(), ShotsThere()) .. StillSaid());
			if (!ft) Info(String.Format("script kill: AFTER's company of %d killed at the start (the walk is the test, not the fight)", Kill(AjarThen.T_AFTER)));
			Next();
		}
		if (St() && W(mo, HL(30, 304, AY))) Next();
		if (St() && W(mo, HL(210, 304, AY))) Next();
		if (St() && W(mo, HL(300, 230, AY))) Next();
		if (St() && W(mo, HL(512, 230, AY))) Next();
		if (St() && W(mo, HL(512, 286, AY), 6))
		{
			// MAP28's music (2026-12-08): AJM_ENF4 where Doom's company is (AFTER, the 15th, NOW), AJM_ENS4 on the 13th
			Check("musicAfter", TimeOf(mo) == AjarThen.T_AFTER && th.musicPlaying == "AJM_ENF4", "playing " .. th.musicPlaying);
			Next();
		}
		if (St() && X(mo, HL(512, 420, AY)))
		{
			Check("throughTheLeaf", TimeOf(mo) == AjarThen.T_SIDE && InBox(mo, HX(464), HY(200, SY), HX(560), HY(345, SY)), Where(mo));
			Check("musicOnTheFifteenth", th.musicPlaying == "AJM_ENF4", "playing " .. th.musicPlaying);
			Check("armedAfter", mo.FindInventory("Shotgun") != null || mo.FindInventory("Chaingun") != null, String.Format("shotgun %d, chaingun %d, rocket launcher %d",
				mo.FindInventory("Shotgun") != null, mo.FindInventory("Chaingun") != null, mo.FindInventory("RocketLauncher") != null));
			Next();
		}
		// --- the 15th, held: the cast counted; BLUE to the checkpoint (refused)
		if (St() && Waited(3))
		{
			Check("theCastHeldAsHeComes", (ft ? still.heldNow >= heldAtStart : still.heldNow == heldAtStart) && CastHeld() == CastThere() && ShotsHeld() == ShotsThere() && still.lets == 0,
				String.Format("cast %d of %d, shots %d of %d; ", CastHeld(), CastThere(), ShotsHeld(), ShotsThere()) .. StillSaid());
			Next();
		}
		if (St() && W(mo, HL(590, 186, SY), 6)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1))
		{
			Check("takesBlue", h.carried == blue, Carried() .. "; said: " .. h.said);
			if (h.carried != blue) { Info("BLUE taken by script"); blue.Used(mo); }
			Next();
		}
		if (St() && W(mo, HL(800, 300, SY))) Next();
		if (St() && W(mo, HL(900, 736, SY))) Next();
		if (St() && W(mo, (1040, 4300 + SY))) Next();
		if (St() && W(mo, (1140, 4408 + SY), 8)) { h.said = ""; Next(); }
		if (St()) { mo.angle = 0; Keys(WALKKEY); if (Waited(40)) { Keys(); Check("checkpointRefusesBlue", mo.pos.x < 1168 && h.carried == blue && Map28Rig.Get().squeezeSays == 1, Where(mo) .. String.Format("; the checkpoint's words said %d times", Map28Rig.Get().squeezeSays)); Next(); } }
		// BLUE hung in f1, and through the checkpoint with empty hands
		if (St() && W(mo, (1040, 4300 + SY))) Next();
		if (St() && W(mo, HL(900, 736, SY))) Next();
		if (St() && W(mo, HL(700, 600, SY))) Next();
		if (St() && W(mo, HL(250, 560, SY))) Next();
		if (St() && W(mo, HL(150, 480, SY))) Next();
		if (St() && W(mo, HL(150, 300, SY))) Next();
		if (St() && W(mo, HL(40, 192, SY), 6)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("blueHungInF1", blue.frame == F(134) && Dest(134) == 242 && !h.carried, Doors()); Next(); }
		if (St() && W(mo, HL(150, 300, SY))) Next();
		if (St() && W(mo, HL(150, 480, SY))) Next();
		if (St() && W(mo, HL(250, 560, SY))) Next();
		if (St() && W(mo, HL(700, 600, SY))) Next();
		if (St() && W(mo, HL(900, 736, SY))) Next();
		if (St() && W(mo, (1040, 4300 + SY))) Next();
		if (St() && W(mo, (1140, 4272 + SY), 5)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(30)) { Check("goodsDoorSealedFromThePost", !GoodsOpen(SY) && h.said == Map28Voice.SEALED, "said: " .. h.said); Next(); }
		if (St() && W(mo, (1140, 4408 + SY), 8)) Next();
		if (St() && W(mo, (1240, 4408 + SY))) { Check("checkpointPassesEmptyHands", mo.pos.x > 1184 && TimeOf(mo) == AjarThen.T_SIDE && !h.carried, Where(mo)); Next(); }
		if (St() && W(mo, (1214, 4272 + SY), 5)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(30)) { Check("goodsDoorSealedFromTheWing", !GoodsOpen(SY) && h.said == Map28Voice.SEALED, "said: " .. h.said); Next(); }
		if (St() && W(mo, (1240, 4408 + SY))) Next();
		if (St() && W(mo, (1140, 4408 + SY), 8)) Next();
		// RED in f3; the clocked door down
		if (St() && W(mo, (1040, 4300 + SY))) Next();
		if (St() && W(mo, HL(900, 736, SY))) Next();
		if (St() && W(mo, HL(700, 560, SY))) Next();
		if (St() && W(mo, HL(700, 200, SY))) Next();
		if (St() && W(mo, HL(440, 200, SY), 6)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1))
		{
			Check("takesRedOfTheFifteenth", h.carried == red15, Carried() .. "; said: " .. h.said);
			if (h.carried != red15) { Info("RED taken by script"); red15.Used(mo); }
			Next();
		}
		// (round the west side of the test frame's stand, x 208..304, y 328..432: since 2026-12-23)
		if (St() && W(mo, HL(300, 236, SY))) Next();
		if (St() && W(mo, HL(150, 300, SY))) Next();
		if (St() && W(mo, HL(150, 480, SY))) Next();
		if (St() && W(mo, HL(256, 560, SY))) Next();
		if (St() && W(mo, HL(256, 720, SY), 6)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1)) { Check("redHungInF3", red15.frame == F(136) && Dest(136) == 241 && Dest(241) == 136 && !h.carried, Doors()); Next(); }
		if (St() && W(mo, HL(256, 560, SY))) Next();
		if (St() && W(mo, HL(150, 480, SY))) Next();
		if (St() && W(mo, HL(150, 300, SY))) Next();
		if (St() && W(mo, HL(300, 236, SY))) Next();
		if (St() && W(mo, HL(512, 236, SY))) Next();
		if (St() && W(mo, HL(512, 290, SY), 5)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1))
		{
			Check("clockedDownTheFifteenthRunsOn", h.carried == clocked && !clocked.frame && !shadow.frame && !Dest(141) && !Dest(161) && still.heldNow == 0 && still.lets == 1
				&& h.said == AjarStillness.MACHINE_DOWN, Doors() .. "; " .. StillSaid());
			if (!ft) sideKilled = Kill(AjarThen.T_SIDE);
			if (!ft) Info(String.Format("script kill: the 15th's %d, the moment they were let go (the walk is the test, not the fight)", sideKilled));
			Next();
		}
		// the hall's frames refuse the clocked door on the 15th; through RED with it
		if (St() && W(mo, HL(700, 236, SY))) Next();
		if (St() && W(mo, HL(984, 192, SY), 6)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(1)) { Check("f2RefusesTheClockedOnTheFifteenth", h.carried == clocked && !F(135).door && Said("clock does not reach this time"), Doors()); Next(); }
		if (St() && W(mo, HL(800, 450, SY))) Next();
		if (St() && W(mo, HL(400, 560, SY))) Next();
		if (St() && W(mo, HL(256, 700, SY), 6)) Next();
		if (St() && X(mo, HL(256, 900, SY)))
		{
			Check("throughRedCarryingTheClocked", TimeOf(mo) == AjarThen.T_SIDE && InBox(mo, 1184, 4064 + SY, 1376, 4576 + SY) && h.carried == clocked, Where(mo) .. "; carried " .. Carried());
			Next();
		}
		// the rig
		if (St() && W(mo, (1280, 4250 + SY))) Next();
		if (St() && W(mo, (1330, 4352 + SY))) Next();
		if (St() && W(mo, (1420, 4352 + SY))) Next();
		if (St() && W(mo, (1600, 4352 + SY), 5)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(2)) { Check("hungInTheRig", clocked.frame == F(142) && shadow.frame == F(122) && Dest(142) == 122 && !h.carried && h.said == AjarStillness.RIG_HUNG, Doors()); Next(); }
		if (St() && Waited(40)) { Check("roomShutWhileRigLive", Map28Rig.Shut(SY) && Map28Rig.Shut(OFF), String.Format("head the 15th %.1f, the 13th %.1f", Map28Rig.HeadAt(SY), Map28Rig.HeadAt(OFF))); Next(); }
		if (St() && X(mo, (1760, 4352 + SY)))
		{
			Check("throughTheRigToTheThirteenth", TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 1392, 4224 + OFF, 1680, 4480 + OFF), Where(mo));
			Check("musicOnTheThirteenth", th.musicPlaying == "AJM_ENS4", "playing " .. th.musicPlaying);
			Next();
		}
		if (St()) { Aim(mo, (1200, 4352 + OFF)); Keys(WALKKEY); if (Waited(70)) { Keys(); Check("cannotLeaveTheRoomWhileTheLeafHangs", mo.pos.x > 1392 && Map28Rig.Shut(OFF) && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); } }
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("theRoomDoorSaysItIsHeld", h.said == Map28Voice.HELD, "said: " .. h.said); Next(); }
		if (St() && W(mo, (1560, 4352 + OFF))) Next();
		if (St() && W(mo, (1600, 4352 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(2)) { Check("takenDownOnTheThirteenth", h.carried == clocked && !clocked.frame && !shadow.frame && !Dest(142) && !Dest(122) && h.said == AjarStillness.RIG_DOWN, Doors()); Next(); }
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(1)) { Check("bareRigRefuses", h.carried == clocked && !F(122).door && h.said == AjarHandler.RIG_BARE_WORDS, Doors()); Next(); }
		if (St() && Waited(40)) { Check("roomOpensWhenRigEmpty", Map28Rig.Open(OFF) && Map28Rig.Open(SY), String.Format("head the 13th %.1f, the 15th %.1f", Map28Rig.HeadAt(OFF), Map28Rig.HeadAt(SY))); Next(); }
		// the 13th: the checkpoint refuses him with it, the rest takes it
		if (St() && W(mo, (1420, 4352 + OFF))) Next();
		if (St() && W(mo, (1330, 4352 + OFF))) Next();
		if (St() && W(mo, (1220, 4408 + OFF), 8)) { h.said = ""; Next(); }
		if (St()) { mo.angle = 180; Keys(WALKKEY); if (Waited(40)) { Keys(); Check("checkpointRefusesTheClocked", mo.pos.x > 1184 && h.carried == clocked && Map28Rig.Get().squeezeSays == 2, Where(mo) .. String.Format("; the checkpoint's words said %d times", Map28Rig.Get().squeezeSays)); Next(); } }
		if (St() && W(mo, (1214, 4272 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(30)) { Check("goodsDoorBoltedFromTheWing", !GoodsOpen(OFF) && h.said == Map28Voice.BOLTED && h.carried == clocked, "said: " .. h.said); Next(); }
		if (St() && W(mo, (1280, 4530 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1))
		{
			Check("theRestTakesIt", stand13 && stand13.door == clocked && !h.carried && !clocked.frame && h.said == "You lean the clocked door on the stand.\nThere it opens nothing.", Doors());
			Next();
		}
		if (St() && W(mo, (1220, 4408 + OFF), 8)) Next();
		if (St() && W(mo, (1140, 4408 + OFF), 8)) { Check("checkpointEmptyOnTheThirteenth", mo.pos.x < 1168 && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); }
		// the bolt drawn from the post, back in by the goods door, the door off the rest, out with it
		if (St() && W(mo, (1140, 4272 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(60)) { Check("goodsDoorUnboltedFromThePost", GoodsOpen(OFF), Where(mo)); Next(); }
		if (St() && W(mo, (1240, 4272 + OFF))) { Check("inByTheGoodsDoor", InBox(mo, 1184, 4096 + OFF, 1376, 4576 + OFF) && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); }
		if (St() && W(mo, (1280, 4530 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1)) { Check("theDoorOffTheRest", h.carried == clocked && stand13.door == null && h.said == "You take the clocked door off the stand.", Doors()); Next(); }
		if (St() && W(mo, (1240, 4272 + OFF))) Next();
		if (St() && W(mo, (1100, 4272 + OFF))) { Check("outByTheGoodsDoorWithIt", InBox(mo, 912, 4160 + OFF, 1168, 4480 + OFF) && h.carried == clocked, Where(mo)); Next(); }
		if (St() && W(mo, (1040, 4300 + OFF))) Next();
		if (St() && W(mo, HL(900, 736, OFF))) Next();
		if (St() && W(mo, HL(600, 620, OFF))) Next();
		// the hall's frames refuse it on the 13th, the machine takes nothing
		if (St() && W(mo, HL(256, 600, OFF))) Next();
		if (St() && W(mo, HL(150, 300, OFF))) Next();
		if (St() && W(mo, HL(40, 192, OFF), 6)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("f1OnTheThirteenthIsNoFrame", h.carried == clocked && !clocked.frame && h.said == "", Doors()); Next(); }
		if (St() && W(mo, HL(150, 300, OFF))) Next();
		if (St() && W(mo, HL(512, 236, OFF))) Next();
		if (St() && W(mo, HL(512, 286, OFF), 5)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && Waited(1))
		{
			Check("theMachineTakesNothing", h.carried == clocked && !clocked.frame && !F(121) && !F(101) && (h.said == "" || Said("shutter")), Doors());
			Next();
		}
		// the way out
		if (St() && W(mo, HL(300, 236, OFF))) Next();
		if (St() && W(mo, HL(200, 384, OFF))) Next();
		if (St() && W(mo, (-170, 3968 + OFF))) Next();
		if (St() && W(mo, (-300, 3968 + OFF))) Next();
		if (St() && W(mo, (-300, 3720 + OFF))) Next();
		if (St() && W(mo, (-272, 3624 + OFF))) Next();
		if (St() && W(mo, (-256, 3330 + OFF), 6))
		{
			Check("theCoveredWayReached", TimeOf(mo) == AjarThen.T_THEN && InBox(mo, -320, 3296 + OFF, -192, 3616 + OFF), Where(mo));
			Next();
		}
		Hill(mo);
	}

	// --- STAGE 2 (map28hilltest.zs has the hill's own modes, 7 and 8): the walk on from the covered way, over the hill -----
	// the transit house's north door, the stop, the clocked door through PORTERS' bay to NOW (the shutter NOW down, then
	// up once the clock is stopped), out on the knoll, the deck, frame 104 to THEN, the blasting box, the west steps, the wreck,
	// the low road, one tunnel past x 1056 into stage 3's, where MODE 9's walk takes over (map28depottest.zs)
	const HOUSE_X1 = -448;
	const HOUSE_X2 = -64;
	double ShutterCeil(double dy) { Vector2 p = (-52, 3152 + dy); return level.PointInSector(p).ceilingplane.ZAtPoint(p); }
	double DeckFloor(double dy) { return FloorAt((160, 2496 + dy)); }
	NightClock StopClock() { for (int i = 0; i < nh.clocks.Size(); i++) if (nh.clocks[i].tid == 2900) return nh.clocks[i]; return null; }
	bool InHouse(Actor a, double dy) { return InBox(a, HOUSE_X1, 2960 + dy, HOUSE_X2, 3280 + dy); }
	Map28Hoist hoist28;
	Map28Hoist TheHoist() { if (!hoist28) hoist28 = Map28Hoist(ThinkerIterator.Create("Map28Hoist").Next()); return hoist28; }
	void Hill(Actor mo)
	{
		if (St() && W(mo, (-256, 3312 + OFF), 6)) Next();
		if (St()) { UseAt(mo, 270); Next(); }
		if (St() && Waited(30) && W(mo, (-256, 3240 + OFF), 8)) { Check("inTheTransitHouseThen", InHouse(mo, OFF) && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); }
		// the stop: the clock going at 23.45, PORTERS' shutter up THEN, down NOW
		if (St() && W(mo, (-96, 3152 + OFF), 6))
		{
			let c = StopClock();
			Check("theStopAt2345", c && c.going && c.minute == 1425 && ShutterCeil(OFF) > 95 && ShutterCeil(0) < 1,
				String.Format("clock %d going %d at %d; shutter THEN %.0f NOW %.0f", c != null, c && c.going, c ? c.minute : -1, ShutterCeil(OFF), ShutterCeil(0)));
			Next();
		}
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(1)) { Check("clockedHungIn123", clocked.frame == F(123) && shadow.frame == F(103), Doors()); Next(); }
		// at the leaf: NOW's shutter is down behind 103, there is no room for him there, and the walk stops at the portal
		// (as the night lab's THE DOOR: "the player stays NOW"): he stays THEN
		if (St())
		{
			if (!Waited(1) && !ft) Kill(AjarThen.T_NOW, 1056);     // (NOW's company on the hill: the walk is not a fight; the depot's is MODE 9's walk's)
			mo.angle = 0;
			Keys(WALKKEY);
			if (Waited(40)) { Keys(); Check("shutterNowStopsHimAtTheLeaf", TimeOf(mo) == AjarThen.T_THEN && mo.pos.x > -48 && mo.pos.x < -16
				&& h.said == "Forty years on, PORTERS is shut:\nthe clock there stands at 11.45.", Where(mo) .. "; said: " .. h.said); Next(); }
		}
		if (St() && W(mo, (-96, 3152 + OFF), 6)) Next();
		// the clock stopped: NOW shows 23.45, the shutter NOW goes up
		if (St() && W(mo, (-96, 3072 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 0); Next(); }
		if (St() && Waited(80))
		{
			let c = StopClock();
			Check("clockStoppedShutterNowUp", c && !c.going && c.minute == 1425 && Said("stops at 23.45") && ShutterCeil(0) > 95 && ShutterCeil(OFF) > 95,
				String.Format("going %d; shutter THEN %.0f NOW %.0f; said: %s", c && c.going, ShutterCeil(OFF), ShutterCeil(0), h.said));
			Next();
		}
		if (St() && W(mo, (-96, 3152 + OFF), 6)) Next();
		if (St() && X(mo, (0, 3152 + OFF))) Next();
		if (St() && W(mo, (-120, 3152), 8))
		{
			Check("throughTheBayIntoTheHouseNow", TimeOf(mo) == AjarThen.T_NOW && InHouse(mo, 0), Where(mo));
			Check("musicNowAfterTheBay", th.musicPlaying == "AJM_ENF4", "playing " .. th.musicPlaying);
			Next();
		}
		if (St() && W(mo, (-90, 3152), 5)) Next();
		if (St()) { h.said = ""; UseAt(mo, 0); Next(); }
		if (St() && Waited(1)) { Check("clockedDownNow", h.carried == clocked && !clocked.frame, Doors()); Next(); }
		// out by the house's door (it opens from inside NOW) onto the knoll, to the deck
		if (St() && W(mo, (-256, 2990), 6)) Next();
		if (St()) { UseAt(mo, 270); Next(); }
		if (St() && Waited(30) && W(mo, (-256, 2880))) { Check("outOnTheKnollNow", InBox(mo, -480, 2592, 416, 2944) && TimeOf(mo) == AjarThen.T_NOW, Where(mo)); Next(); }
		if (St() && W(mo, (160, 2680))) Next();
		if (St() && W(mo, (160, 2500))) { Check("onTheDeckNow", InBox(mo, 104, 2400, 216, 2592) && abs(mo.pos.z) < 1, Where(mo)); Next(); }
		if (St() && W(mo, (160, 2376))) Next();
		if (St() && W(mo, (64, 2336), 5)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("clockedHungIn104", clocked.frame == F(104) && shadow.frame == F(124), Doors()); Next(); }
		if (St() && X(mo, (-40, 2336))) Next();
		if (St() && W(mo, (72, 2336 + OFF), 6)) { Check("throughTheStumpThen", TimeOf(mo) == AjarThen.T_THEN && InBox(mo, 32, 2272 + OFF, 96, 2400 + OFF), Where(mo)); Next(); }
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("clockedDownIn124", h.carried == clocked && !clocked.frame, Doors()); Next(); }
		// the blasting box (Vadim, 2026-12-08: the bridge is blown, not levered; 2026-12-09: on the hillside south of the
		// deck, x 88..112, y 2132..2156, pushed from its north side): its plunger fells the bridge, at both times (the
		// charges go off half a second after the push)
		if (St() && W(mo, (100, 2240 + OFF))) Next();
		if (St() && W(mo, (100, 2180 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 270); Next(); }
		if (St() && Waited(90))
		{
			Check("theBridgeIsDown", Said("goes down") && abs(DeckFloor(OFF) + 120) < 1 && abs(DeckFloor(0) + 120) < 1,
				String.Format("deck THEN %.1f NOW %.1f; health %d; said: %s", DeckFloor(OFF), DeckFloor(0), mo.health, h.said));
			Next();
		}
		// the hillside west to the steps, down into the ravine, east over the wreck, the low road
		if (St() && W(mo, (130, 2300 + OFF))) Next();
		if (St() && W(mo, (130, 2200 + OFF))) Next();
		if (St() && W(mo, (-450, 2200 + OFF))) Next();
		if (St() && W(mo, (-976, 2360 + OFF))) Next();
		if (St() && W(mo, (-976, 2432 + OFF))) Next();
		if (St() && W(mo, (-700, 2440 + OFF))) { Check("downTheWestSteps", mo.pos.z < -120 && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); }
		if (St() && W(mo, (-300, 2470 + OFF))) Next();
		if (St() && W(mo, (60, 2490 + OFF))) Next();
		if (St() && W(mo, (160, 2496 + OFF))) Next();
		if (St() && W(mo, (300, 2496 + OFF))) { Check("overTheWreckIntoTheEastHalf", mo.pos.x > 224 && mo.pos.z < -120, Where(mo)); Next(); }
		if (St() && W(mo, (780, 2496 + OFF))) Next();
		if (St() && W(mo, (1020, 2496 + OFF), 6)) Next();
		if (St())
		{
			// no wall ahead: the trace east along the tunnel's middle meets nothing for 112 (on to the bend, x 1152, where the
			// low road turns north since part 3 moved 1024 north on 2026-12-09)
			mo.angle = 0;
			mo.pitch = 0;
			FLineTraceData d;
			mo.LineTrace(0, 112, 0, TRF_THRUACTORS, 40, 0, 0, d);
			Check("theLowRoadRunsOnPast1056", TimeOf(mo) == AjarThen.T_THEN && d.HitType == TRACE_HitNone && InBox(mo, 800, 2448 + OFF, 1056, 2544 + OFF),
				Where(mo) .. String.Format("; the trace ahead hit %d at x %.0f", d.HitType, d.HitLocation.x));
			Next();
		}
		// round the bend: up the north leg (x 1056..1152) to the gate (y 3208), and round it by the goods cellar (2026-12-10,
		// PLAN.md "MAP28: the goods cellar, as built"): the hoist called up to the landing, the door hung in its frame (129),
		// through it to NOW at the top, down the fallen landing, through the wreck's frame (109) at home back to THEN in the
		// cellar, the door taken down there, up the ramp into the road past the gate
		if (St() && W(mo, (1120, 2480 + OFF))) Next();
		if (St() && W(mo, (1120, 3150 + OFF))) Next();
		if (St()) { mo.angle = 90; Keys(WALKKEY); if (Waited(35)) { Keys(); Check("theGateStopsHim", mo.pos.y < 3208 + OFF && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); } }
		if (St() && W(mo, (1000, 3100 + OFF))) Next();
		if (St() && W(mo, (992, 3112 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 90); Next(); }
		if (St() && TheHoist() && TheHoist().Up()) { Check("hoistCalledUp", TheHoist().calls == 1 && TimeOf(mo) == AjarThen.T_THEN, Where(mo)); Next(); }
		if (St() && W(mo, (920, 3072 + OFF), 5)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("clockedHungInTheHoist", clocked.frame == F(129) && shadow.frame == F(109) && !h.carried, Doors()); Next(); }
		if (St() && X(mo, (840, 3072 + OFF))) { Check("throughTheHoistToNowAtTheTop", TimeOf(mo) == AjarThen.T_NOW && abs(mo.pos.z + 128) < 2, Where(mo)); Next(); }
		if (St() && W(mo, (920, 3072), 8)) Next();
		if (St() && W(mo, (1000, 3060))) Next();
		if (St() && W(mo, (1000, 3240))) { Check("downTheFallNow", TimeOf(mo) == AjarThen.T_NOW && mo.pos.z < -230, Where(mo)); Next(); }
		if (St() && W(mo, (960, 3290))) Next();
		if (St() && W(mo, (912, 3220))) Next();
		if (St() && W(mo, (912, 3128))) Next();
		if (St() && W(mo, (912, 3072), 6)) Next();
		if (St() && TheHoist().Home()) { Check("theWreckHomeWithTheDoor", clocked.frame == F(129) && shadow.frame == F(109) && TheHoist().sentHome == 1, Doors()); Next(); }
		if (St() && X(mo, (840, 3072))) { Check("throughTheWreckIntoTheCellarThen", TimeOf(mo) == AjarThen.T_THEN && abs(mo.pos.z + 256) < 2, Where(mo)); Next(); }
		if (St() && W(mo, (912, 3072 + OFF), 6)) Next();
		if (St()) { UseAt(mo, 180); Next(); }
		if (St() && Waited(1)) { Check("clockedDownInTheCellar", h.carried == clocked && !clocked.frame, Doors()); Next(); }
		if (St() && W(mo, (912, 3128 + OFF))) Next();
		if (St() && W(mo, (912, 3170 + OFF))) Next();
		if (St() && W(mo, (992, 3170 + OFF))) Next();
		if (St() && W(mo, (992, 3400 + OFF))) { Check("upTheRamp", abs(mo.pos.z + 128) < 2, Where(mo)); Next(); }
		if (St() && W(mo, (1120, 3410 + OFF))) Next();
		if (St() && W(mo, (1120, 3504 + OFF))) Next();
		if (St() && W(mo, (1300, 3520 + OFF), 6))
		{
			Check("onTheLowRoadsLowerStretchWithTheDoor", TimeOf(mo) == AjarThen.T_THEN && abs(mo.pos.z + 128) < 1 && h.carried == clocked
				&& InBox(mo, 1056, 3472 + OFF, 1440, 3568 + OFF), Where(mo) .. "; " .. Doors());
			// STAGE 3: MODE 9's walk on from here, with the door in his hands (map28depottest.zs, Map28DepotTest.whole)
			let dt = Map28DepotTest(EventHandler.Find("Map28DepotTest"));
			Check("theDepotsWalkTakesOver", dt != null, "");
			if (dt) { dt.whole = self; handed = true; } else Done();
			Keys();
			Next();
		}
	}

	// === MODE=4: arranged, ten runs each =============================================================================
	const RUNS = 10;
	const RUN_TICS = 105;
	int run, nHit1, nTurn1, nHit2, nTurn2;
	bool turned;
	void Arrange(Actor mo, int r, int frame)
	{
		if (red15.frame) TakeDown(mo, red15.frame.args[0]);
		if (blue.frame) TakeDown(mo, blue.frame.args[0]);
		h.carried = null;
		if (!clocked.frame) { Clear(AjarThen.T_SIDE); scene.Restage(mo); FindCast(); MachineIn(mo); }
		h.carried = null;
		HangIn(mo, blue, frame);
		HangIn(mo, red15, 136);
		h.carried = null;
		Pose(mo, 1520, 4440 + SY, 270);         // in the rig's room, out of it all
		mo.player.cheats |= CF_NOTARGET;
		baronHitByFatso = baronHitByRev = turned = false;
		firstHit = "";
		Check(String.Format("run%d%sArranged", r, frame == 134 ? "F1" : "F2"), blue.frame == F(frame) && Dest(frame) == 242 && red15.frame == F(136) && CastHeld() == CastThere() && fatso && rev && baron,
			StillSaid() .. "; " .. Doors());
	}
	void Arranged(Actor mo)
	{
		if (Seg(3)) {}
		for (int pass = 0; pass < 2; pass++)
		{
			int frame = pass == 0 ? 134 : 135;
			for (int r = 0; r < RUNS; r++)
			{
				if (At()) Arrange(mo, r, frame);
				if (Seg(20)) {}
				if (At()) { MachineOut(mo); h.carried = null; }
				if (Seg(RUN_TICS))
				{
					Actor shooter = pass == 0 ? fatso : rev;
					if (baron && shooter && baron.target == shooter) turned = true;
					if (knight && shooter && knight.target == shooter && knight.health < knight.SpawnHealth()) turned = true;
					if (r == 0 && tt % 15 == 0) Info(String.Format("+%d: baron %s target %s; %s", tt, Where(baron), baron && baron.target ? baron.target.GetClassName() : 'none',
						pass == 0 ? Where(scene.row.Size() ? scene.row[0] : null) : Where(scene.rocket)));
				}
				if (At())
				{
					bool hit = pass == 0 ? baronHitByFatso : baronHitByRev;
					if (pass == 0) { nHit1 += hit ? 1 : 0; nTurn1 += turned ? 1 : 0; } else { nHit2 += hit ? 1 : 0; nTurn2 += turned ? 1 : 0; }
					Info(String.Format("run %d, BLUE in f%d: the %s's shot out of BLUE's far side hit the baron %d, it turned on him %d; first hit: %s; the baron's target now %s", r, pass + 1, pass == 0 ? "mancubus" : "revenant", hit, turned,
						firstHit, baron && baron.target ? baron.target.GetClassName() : 'none'));
				}
			}
		}
		if (At())
		{
			Info(String.Format("in %d runs: BLUE in f1: the mancubus's row into the baron's back %d, the baron turned on the mancubus %d; BLUE in f2: the rocket into the baron's back %d, the baron turned on the revenant %d",
				RUNS, nHit1, nTurn1, nHit2, nTurn2));
			Check("f1ShotsComeOutIntoTheBaron", nHit1 == RUNS, String.Format("%d of %d", nHit1, RUNS));
			Check("f1TheBaronTurnsOnTheMancubus", nTurn1 >= 8, String.Format("%d of %d", nTurn1, RUNS));
			Check("f2ShotsComeOutIntoTheBaron", nHit2 == RUNS, String.Format("%d of %d", nHit2, RUNS));
			Check("f2TheBaronTurnsOnTheRevenant", nTurn2 >= 8, String.Format("%d of %d", nTurn2, RUNS));
			Done();
		}
	}

	// === MODE=5: the edges ===========================================================================================
	Actor imp, demon, inside;
	int restUses;
	void Edges(Actor mo)
	{
		// the rest on the 15th takes RED, gives it back, opens nothing
		if (St() && Waited(2))
		{
			mo.player.cheats |= CF_NOTARGET;
			red15.carried = true; red15.Hide(); h.carried = red15;
			Pose(mo, 1280, 4530 + SY, 90);
			UseAt(mo, 90);
			Check("restOnTheFifteenthTakes", stand15 && stand15.door == red15 && !h.carried && Said("There it opens nothing.") && !Dest(241) && !red15.frame, Doors());
			Next();
		}
		if (St() && Waited(2)) { UseAt(mo, 90); Check("restOnTheFifteenthGives", h.carried == red15 && stand15.door == null && !Dest(241), Doors()); Next(); }
		// the checkpoint and a monster of the 15th (the minute let go and cleared: one imp after him)
		if (St())
		{
			MachineOut(mo);              // (RED stays in his hands; the clocked door is left on the 15th's rest)
			Clear(AjarThen.T_SIDE);
			nh.Lean(stand15, clocked);
			h.carried = red15;
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, 1300, 4408 + SY, 180);
			imp = Put("DoomImp", 1000, 4300 + SY, 0, mo);
			Next();
		}
		if (St() && Waited(250))
		{
			Check("aMonsterDoesNotPassTheCheckpoint", imp && imp.health > 0 && imp.pos.x < 1168 && TimeOf(imp) == AjarThen.T_SIDE, Where(imp));
			// through RED hung in f3: it follows
			HangIn(mo, red15, 136);
			h.carried = null;
			imp.SetOrigin((HL(256, 600, SY), FloorAt(HL(256, 600, SY))), false);
			imp.ClearInterpolation();
			imp.target = mo;
			imp.angle = 90;                 // (put down facing him: it keeps no walk from the checkpoint, where it
			imp.movedir = 2;                // was going south, and that took it the length of the hall away first)
			imp.movecount = 0;
			Pose(mo, HX(256), HY(700, SY), 90);
			Next();
		}
		if (St() && Waited(20)) Next();         // (the imp sees him at the frame before he goes)
		if (St() && X(mo, HL(256, 900, SY)))
		{
			let sn = imp ? AjarSense(imp.FindInventory("AjarSense")) : null;
			Info(String.Format("as he went through RED: the imp %s, health %d, target him %d, sees him %d, led %d", Where(imp), imp ? imp.health : 0, imp && imp.target == mo, imp && imp.CheckSight(mo), sn && sn.via != null));
			Next();
		}
		// (he walks on into the corridor; the imp, as it comes out of RED's far side, may stand in his way: then he is there)
		if (St() && (InBox(imp, 1184, 4096 + SY, 1376, 4576 + SY) || W(mo, (1300, 4300 + SY)))) Next();
		if (St()) { if (InBox(imp, 1184, 4096 + SY, 1376, 4576 + SY) || Waited(300)) { Check("itFollowsThroughRed", InBox(imp, 1184, 4096 + SY, 1376, 4576 + SY), Where(imp) .. String.Format(" after %d tics", tic - stepAt)); Next(); } }
		// through the rig: the room shuts behind him; one that was in the room with him follows him to the 13th (and dies
		// there), the one in the corridor does not
		if (St())
		{
			h.carried = null;
			nh.UseStand(stand15, mo);       // the clocked door off the rest
			Pose(mo, 1600, 4352 + SY, 0);
			inside = Put("DoomImp", 1440, 4444 + SY, 0, mo);     // (4260 until rig 2 stood there: the same place across the room)
			imp.SetOrigin((1280, 4140 + SY, FloorAt((1280, 4140 + SY))), false);
			imp.ClearInterpolation();
			HangIn(mo, clocked, 142);
			h.carried = null;
			Next();
		}
		if (St() && Waited(40)) { Check("roomShutBehindHim", Map28Rig.Shut(SY) && InBox(imp, 1184, 4096 + SY, 1376, 4576 + SY), Where(imp) .. String.Format("; head %.1f", Map28Rig.HeadAt(SY))); Next(); }
		if (St() && X(mo, (1760, 4352 + SY))) Next();
		if (St() && W(mo, (1460, 4460 + OFF))) Next();
		if (St()) { if (inside && TimeOf(inside) == AjarThen.T_THEN || Waited(350)) { Check("oneFromTheRoomFollowsThroughTheRig", inside && TimeOf(inside) == AjarThen.T_THEN, Where(inside) .. String.Format(" after %d tics", tic - stepAt)); Next(); } }
		if (St() && Waited(150)) { Check("noneFromTheCorridorFollows", imp && imp.health > 0 && TimeOf(imp) == AjarThen.T_SIDE && !InBox(imp, 1392, 4224 + SY, 1648, 4480 + SY), Where(imp)); imp.Destroy(); imp = inside; Next(); }
		if (St())
		{
			mo.player.cheats |= CF_NOTARGET;
			int shots = 0;
			while (imp && imp.health > 0 && shots < 20)
			{
				Aim(mo, imp.pos.xy);
				FTranslatedLineTarget t;
				double pitch = mo.AimLineAttack(mo.angle, 1024);
				mo.LineAttack(mo.angle, 2048, pitch, 20, 'Hitscan', "BulletPuff", 0, t);
				shots++;
			}
			Check("aFollowerDiesOnTheThirteenth", imp && imp.health <= 0 && TimeOf(imp) == AjarThen.T_THEN && !still.IsHeld(imp), Where(imp) .. String.Format(" after %d shots", shots));
			// BLUE at the room's door on the 15th while the rig is live: shut to him
			blue.carried = true; blue.Hide(); h.carried = blue;
			Pose(mo, 1300, 4352 + SY, 0);
			Keys(WALKKEY);
			Next();
		}
		if (St()) { Keys(WALKKEY); if (Waited(50)) { Keys(); Check("roomShutToBlue", mo.pos.x < 1376 && h.carried == blue && Map28Rig.Shut(SY), Where(mo)); UseAt(mo, 0); Next(); } }
		if (St() && Waited(1)) { Check("heldSaidToBlue", h.said == Map28Voice.HELD, "said: " .. h.said); h.carried = null; nh.Lean(stand15, blue); Next(); }
		// the clocked door hung in the machine again: the 15th is held again, as it stands
		if (St())
		{
			TakeDown(mo, 142);
			Check("clockedInHand", h.carried == clocked, Doors());
			demon = Put("Demon", HX(700), HY(500, SY), 180, mo);
			Pose(mo, HX(512), HY(290, SY), 90);
			UseAt(mo, 90);
			still.Update();
			Check("theMachineHoldsAgain", clocked.frame == F(141) && shadow.frame == F(161) && Dest(141) == 161 && still.stills == 2 && demon && still.IsHeld(demon), Doors() .. "; " .. StillSaid());
			Next();
		}
		// AFTER: one of its company after him through the leaf, held as it comes
		if (St())
		{
			mo.player.cheats &= ~CF_NOTARGET;
			Pose(mo, HX(512), HY(150, SY), 90);
			demon = Put("DoomImp", HX(512), HY(296, AY), 90, mo);
			Next();
		}
		// (AFTER has no company: nothing leads it after him through the leaf. It walks into it here because it is pushed,
		// by script, north at 8 a tic: what is tested is that it is held the moment it comes out on the 15th. An imp: a
		// demon (radius 30) pushed the same way stays AFTER, stopped at the leaf's 64-wide recess, measured 2026-12-07)
		if (St()) { if (demon && TimeOf(demon) == AjarThen.T_SIDE || Waited(300)) { Next(); } else if (demon) { demon.vel.xy = (0, 8); demon.angle = 90; } }
		if (St() && Waited(2))
		{
			Check("afterMonsterHeldAsItComes", demon && TimeOf(demon) == AjarThen.T_SIDE && still.IsHeld(demon) && !demon.bSolid && !demon.bShootable, Where(demon) .. String.Format(" after %d tics; ", tic - stepAt) .. StillSaid());
			// (the porters' store THEN, MAP07's cave; the night shelter THEN. The megasphere AFTER is no secret since 2026-12-08)
			Check("twoSecrets", level.total_secrets == 2, String.Format("%d secrets (the porters' store, the night shelter)", level.total_secrets));
			// MAP21's goods lift's doorway in the corridor's east wall (post21.LIFT_WAY), shut on both days: its words
			mo.player.cheats |= CF_NOTARGET;
			Pose(mo, 1340, 4520 + SY, 0);
			UseAt(mo, 0);
			Next();
		}
		if (St() && Waited(3)) { Check("goodsLiftSealedOnTheFifteenth", h.said == Map28Voice.SEALED, "said: " .. h.said .. " " .. Where(mo)); Pose(mo, 1340, 4520 + OFF, 0); UseAt(mo, 0); Next(); }
		if (St() && Waited(3)) { Check("goodsLiftLockedOnTheThirteenth", h.said == "Locked for the night.", "said: " .. h.said .. " " .. Where(mo)); Done(); Next(); }
	}

	// === MODE=29: the check frame's room on the 15th and the 13th (tools/smoke_MAP28_29.cfg shoots at 70 n) =============
	void RoomViews(Actor mo)
	{
		static const string what[] = { "from its door", "the check frame, near", "the check frame, from its south side", "the north post, its lamp",
			"the south post, its clocks", "the check trays", "the calendar and the north post", "rig 2 from the front", "rig 2 from the check frame", "rig 2's end",
			"its cage, near", "the hatch through the cage", "its plate and tag", "the catch pole", "from the check frame to the door" };
		static const double at[] = { 1410, 4352, 0, 0,  1550, 4352, 0, -8,  1575, 4300, 25, -6,  1585, 4385, 0, -22,
			1590, 4306, 0, -4,  1585, 4262, 0, 6,  1570, 4425, 0, -4,  1472, 4440, 270, -4,  1610, 4410, 225, -2,  1590, 4252, 180, -4,
			1530, 4350, 235, 12,  1472, 4340, 270, 10,  1472, 4370, 270, -34,  1580, 4300, 270, -6,  1625, 4352, 180, 0 };
		if (At())
		{
			mo.bInvisible = true;
			mo.player.cheats |= CF_NOTARGET;
			MachineOut(mo);
			h.carried = null;
			clocked.carried = true;
			Clear(AjarThen.T_SIDE);
		}
		if (Seg(294)) {}                    // (the words of the take-down gone)
		for (int day = 15; day >= 13; day -= 2)
		{
			double dy = day == 15 ? SY : OFF;
			for (int i = 0; i < what.Size(); i++)
			{
				if (At()) View(mo, String.Format("the %dth: %s", day, what[i]), (at[4 * i], at[4 * i + 1] + dy), at[4 * i + 2], at[4 * i + 3]);
				if (Seg(69)) {}
			}
			if (day == 13) continue;
			if (At()) { HangIn(mo, clocked, 142); h.carried = null; View(mo, "the 15th: from its door, the clocked door hung", (1410, 4352 + SY), 0, 0); }
			if (Seg(69)) {}
			if (At()) { Info(String.Format("the check frame hums: %d", still.hums)); View(mo, "the 15th: near, the clocked door hung", (1550, 4352 + SY), 0, -8); }
			if (Seg(69)) {}
			if (At()) View(mo, "the 15th: through the leaf, the 13th's west calendar", (1580, 4336 + SY), 6, -6);
			if (Seg(69)) {}
			if (At()) View(mo, "the 13th: near, the leaf in the frame", (1550, 4352 + OFF), 0, -8);
			if (Seg(69)) {}
			if (At()) { TakeDown(mo, 142); h.carried = null; clocked.carried = true; }
		}
		if (At()) Done();
	}

	// === MODE=30: the test frame, empty on the 15th, a wreck AFTER (tools/smoke_MAP28_30.cfg shoots every 35 tics) ==========
	void TestFrame(Actor mo)
	{
		if (Seg(15)) {}
		if (At())
		{
			mo.bInvisible = true;
			mo.player.cheats |= CF_NOTARGET;
			Kill(AjarThen.T_AFTER);
			AjarFrame f = F(172);
			Check("theTestFrameStandsEmptyOnThe15th", f && !f.door && TimeOf(f) == AjarThen.T_SIDE && (f.pos.xy - HL(256, 352, SY)).Length() < 40, Where(f));
			Check("noTestFrameAtTheOtherTimes", !h.FrameAt(f, AjarThen.T_THEN) && !h.FrameAt(f, AjarThen.T_AFTER) && FloorAt(HL(216, 360, OFF)) == 0 && FloorAt(HL(216, 360, SY)) == 144,
				String.Format("the post's place: %.0f on the 13th, %.0f on the 15th", FloorAt(HL(216, 360, OFF)), FloorAt(HL(216, 360, SY))));
			let imp = Map28Scene.Tid(Map28Scene.IMP1), demon = Map28Scene.Tid(Map28Scene.DEMON1);
			Check("theCastClearOfTheStand", imp && demon && ClearOfStand(imp) >= 16 && ClearOfStand(demon) >= 16, String.Format("the imp %.0f, the demon %.0f clear", imp ? ClearOfStand(imp) : -1, demon ? ClearOfStand(demon) : -1));
			View(mo, "the held 15th from the west doorway: the empty test frame, the cast", HL(24, 384, SY), 0, 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the held 15th: the empty stand, its plate and tag, the imp east of it, the demon south of it", HL(190, 180, SY), 72, -4);
		if (Seg(69)) {}
		if (At()) View(mo, "the held 15th: the stand and the machine from the south", HL(440, 60, SY), 118, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the held 15th: the stand from behind, the imp beside it", HL(330, 580, SY), 250, 0);
		if (Seg(69)) {}
		if (At()) { Clear(AjarThen.T_SIDE); Pose(mo, HX(256), HY(312, SY), 90); UseAt(mo, 90); }
		if (At()) { Check("emptyHandsAtTheTestFrame", !h.carried && !F(172).door && h.said == "An empty frame. It wants a door.", h.said); }
		if (At()) { blue.Used(mo); Pose(mo, HX(256), HY(312, SY), 90); UseAt(mo, 90); }
		if (At()) { Check("blueRefusedAtTheTestFrame", h.carried == blue && !F(172).door && h.said == "This frame takes only the clocked door.", h.said); HangIn(mo, blue, 134); h.carried = null; }
		if (At()) { MachineOut(mo); Pose(mo, HX(256), HY(312, SY), 90); }
		if (At()) { Check("theClockedDoorInHand", h.carried == clocked && !clocked.frame, Doors()); UseAt(mo, 90); }
		if (At())
		{
			Check("theClockedDoorRefusedAtTheTestFrame", h.carried == clocked && !F(172).door && h.said == "The clocked door's clock does not reach this time.\nIt will not hang in this frame.", h.said);
			View(mo, "the test frame, near, empty: the clocked door refused", HL(256, 250, SY), 90, -8);
		}
		if (Seg(69)) {}
		// AFTER: the wreck
		if (At()) View(mo, "AFTER from the west doorway: the wreck, the medikit before it", HL(24, 384, AY), 0, 4);
		if (Seg(69)) {}
		if (At()) View(mo, "AFTER the wreck from the south: the plate on the fallen lintel", HL(300, 262, AY), 122, 18);
		if (Seg(69)) {}
		if (At()) View(mo, "AFTER the wreck from the north-east", HL(350, 500, AY), 230, 14);
		if (Seg(69)) {}
		if (At()) View(mo, "AFTER the wreck from the machine's mouth's side", HL(430, 200, AY), 136, 6);
		if (Seg(69)) {}
		if (At()) View(mo, "AFTER the wreck, near, down on it", HL(256, 300, AY), 90, 40);
		if (Seg(69)) {}
		// it stops nobody: walked over from the south, off to the north
		if (At()) { Clear(AjarThen.T_AFTER); Pose(mo, HX(262), HY(290, AY), 90); }
		if (Seg(60)) { Aim(mo, HL(262, 480, AY)); Keys(mo.pos.y < HY(470, AY) ? WALKKEY : 0); }
		if (At()) { Keys(); Check("walkedOverTheWreck", mo.pos.y > HY(440, AY), Where(mo)); }
		if (At()) { Info(String.Format("the 13th, where it is not yet: floor %.0f", FloorAt(HL(256, 380, OFF)))); View(mo, "the 13th: no test frame", HL(256, 200, OFF), 90, 0); }
		if (Seg(69)) {}
		if (At()) Done();
	}
	// how far a's box is from the stand's footprint
	double ClearOfStand(Actor a)
	{
		Vector2 p = a.pos.xy - HL(256, 380, SY);
		return max(abs(p.x) - 48, abs(p.y) - 52) - a.radius;
	}

	// === MODE=31: the night's company (map28.zs ArrivalTick, map28depot.zs NightTick) =======================================
	AjarDoor violet31;
	Array<Actor> far31;
	string mouths31;                // the mouths as at the start
	int came31, says31, brought31, held31, seenHeld31, last31;
	bool once31, out31, killed31;
	Vector2 Station31(double x, double y) { return (5376 + x, 1728 + y + OFF); }
	Vector2 Foyer31(double x, double y) { return (4224 + x, 832 + y + OFF); }
	Actor PutAt31(class<Actor> kind, Vector2 p) { return Put(kind, p.x, p.y, 90); }
	Map28Depot Dep() { return Map28Depot.Get(); }
	// the mouths' specials and whether they stop him, one after another
	string Mouths()
	{
		string res = "";
		let it = level.CreateLineIdIterator(590);
		int i;
		while ((i = it.Next()) >= 0) res = res .. String.Format("%d%s ", level.lines[i].special, level.lines[i].flags & Line.ML_BLOCK_PLAYERS ? " shut" : "");
		return res;
	}
	bool MouthsAll(int special, bool shut)
	{
		int n = 0;
		let it = level.CreateLineIdIterator(590);
		int i;
		while ((i = it.Next()) >= 0)
		{
			n++;
			if (level.lines[i].special != special || ((level.lines[i].flags & Line.ML_BLOCK_PLAYERS) != 0) != shut) return false;
		}
		return n >= 2;
	}
	string Night31State(Actor mo)
	{
		let d = Dep();
		return String.Format("built %d, held %d, alive %d, to come %d, brought %d, refusals %d, mouths %s; he %s; said: %s", h.wayOutBuilt, d.mouthsHeld,
			d.nightAlive, d.nightToCome, d.brought, d.mouthSays, Mouths(), Where(mo), h.said);
	}
	// what was put far off (far31) and where each came: looked at every tic
	Array<int> came31at;            // 1 once it stood on the night room's ground
	Array<double> came31x, came31y;
	Array<int> sees31;              // 1 once it stood in the night room itself, or had him in sight from the landing
	bool pin31;
	Array<double> speed31;
	bool InRoom31(Actor a) { return InBox(a, 2480, 1168 + OFF, 2800, 1424 + OFF); }
	void Arrivals31(bool pin)
	{
		came31at.Clear(); came31x.Clear(); came31y.Clear(); sees31.Clear(); speed31.Clear();
		pin31 = pin;
		for (int i = 0; i < far31.Size(); i++) { came31at.Push(0); came31x.Push(0); came31y.Push(0); sees31.Push(0); speed31.Push(far31[i] ? far31[i].speed : 0); }
	}
	void Watch31(Actor mo)
	{
		for (int i = 0; i < came31at.Size() && i < far31.Size(); i++)
		{
			Actor a = far31[i];
			if (!a || a.health <= 0) continue;
			if (!came31at[i] && Dep().InNightArea(a.pos.xy)) { came31at[i] = 1; came31x[i] = a.pos.x; came31y[i] = a.pos.y - OFF; if (pin31) a.speed = 0; }
			if (came31at[i] && !sees31[i] && (InRoom31(a) || a.CheckSight(mo))) sees31[i] = 1;
		}
	}
	void LetGo31() { pin31 = false; for (int i = 0; i < far31.Size(); i++) if (far31[i]) far31[i].speed = speed31[i]; }
	int Arrived31() { int n = 0; for (int i = 0; i < came31at.Size(); i++) n += came31at[i]; return n; }
	int Seen31(Actor mo) { int n = 0; for (int i = 0; i < sees31.Size(); i++) n += sees31[i]; return n; }
	int OutsideTheRoom31() { int n = 0; for (int i = 0; i < came31at.Size(); i++) if (came31at[i] && came31y[i] > 1424) n++; return n; }
	string Came31s()
	{
		string s = "";
		for (int i = 0; i < came31at.Size(); i++) s = s .. String.Format("%s came %d at (%.0f,%.0f), to him %d, now %s; ", far31[i] ? far31[i].GetClassName() : 'none', came31at[i], came31x[i], came31y[i], sees31[i], Where(far31[i]));
		return s;
	}
	void VioletHome(Actor mo) { TakeDown(mo, 127); HangIn(mo, violet31, 128); h.carried = null; }     // (in one tic: fight 2 not sprung)
	void Night31(Actor mo)
	{
		let rig = Map28Rig.Get();
		Watch31(mo);
		if (St() && Waited(2))
		{
			h.keepAmbushers = true;
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == 5 && TimeOf(d) == AjarThen.T_THEN) violet31 = d;
			once31 = CVar.FindCVar("ajar_flipphase").GetInt() == 5;
			mouths31 = Mouths();
			came31 = Map28Rig.ArrivalWaiting();
			int sk = G_SkillPropertyInt(SKILLP_ACSReturn);
			Check("theArrivalPlaced", came31 == (sk <= 0 ? 2 : sk == 1 ? 3 : 4), String.Format("%d at skill %d", came31, sk));
			Check("mouthsAtTheStartEndNothing", mouths31.IndexOf("243") < 0 && mouths31.IndexOf("shut") < 0 && Dep().mouths.Size() >= 2, String.Format("%s; %d lines", mouths31, Dep().mouths.Size()));
			MachineOut(mo);
			Clear(AjarThen.T_SIDE);
			h.carried = null;
			Pose(mo, 1600, 4352 + SY, 0);
			HangIn(mo, clocked, 142);
			h.carried = null;
			Check("nothingSprungOnTheFifteenth", !rig.arrivalSet && Alive(AjarThen.T_THEN) == 0, String.Format("alive THEN %d", Alive(AjarThen.T_THEN)));
			Next();
		}
		// (Waited(40): the words of the hanging long said)
		if (St() && Waited(40)) Next();
		if (St() && X(mo, (1760, 4352 + SY)))
		{
			Check("onTheThirteenth", TimeOf(mo) == AjarThen.T_THEN, Where(mo));
			if (once31) { TakeDown(mo, 122); Check("theDoorDownAtOnce", h.carried == clocked && !clocked.frame && !shadow.frame, Doors()); }
			Next();
		}
		// (he walks on from the frame's mouth, as he would)
		if (St()) { if (W(mo, (1520, 4352 + OFF)) || Waited(12)) Next(); }
		if (St())
		{
			if (tic - stepAt == 30) mo.angle = 0;        // (a look back at the frame, for the picture)
			if (tic - stepAt == 40) level.MakeScreenShot();
			if (Waited(48))
			{
				int n = 0;
				string where_ = "";
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				// (while the leaf hangs one of them may walk back through it: the room on the 15th counts too)
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && TimeOf(a) != AjarThen.T_NOW && TimeOf(a) != AjarThen.T_AFTER)
				{
					if (InBox(a, 1392, 4224 + OFF, 1660, 4480 + OFF) || InBox(a, 1392, 4224 + SY, 1660, 4480 + SY)) n++;
					where_ = where_ .. Where(a) .. "; ";
				}
				int took = level.maptime - rig.arrivalSetAt;
				Check("theCompanyCameAfterHim", n == came31 && took <= 65 && Map28Rig.ArrivalWaiting() == 0,
					String.Format("%d of %d in the room, %d still to come, %d tics after the cause; %s", n, came31, Map28Rig.ArrivalWaiting(), took, where_));
				Check("theWordsOnce", rig.arrivalSays == 1 && Said(Map28Rig.CAME_THROUGH), String.Format("%d times, first %d tics after the cause; said: %s", rig.arrivalSays, rig.arrivalSaidAt - rig.arrivalSetAt, h.said));
				Check("theRoomAsTheFrameHasIt", once31 ? !Map28Rig.Shut(OFF) : Map28Rig.Shut(OFF), String.Format("the door's head %.0f", Map28Rig.HeadAt(OFF)));
				Kill(AjarThen.T_THEN);
				Clear(AjarThen.T_SIDE);
				if (once31) { Done(); CVar.FindCVar("ajar_done").SetInt(1); }
				Next();
			}
		}
		// the way out built, one alive far off (the theatre's foyer), nobody else
		if (St() && Waited(10))
		{
			Clear(AjarThen.T_THEN);
			Clear(AjarThen.T_SIDE);
			Pose(mo, 2700, 1296 + OFF, 0);
			VioletHome(mo);
			Check("theWayOutIsBuilt", h.wayOutBuilt && violet31.frame == F(128), Mouths());
			Next();
		}
		if (St() && Waited(10))
		{
			Check("nobodyAliveNothingHeld", !Dep().mouthsHeld && MouthsAll(243, false), Night31State(mo));
			far31.Clear();
			far31.Push(PutAt31("DoomImp", Foyer31(128, 1500)));
			Arrivals31(true);                     // (kept where it comes, out of his way, while he tries both mouths)
			says31 = Dep().mouthSays;
			brought31 = Dep().brought;
			h.said = "";
			Next();
		}
		if (St() && Waited(8)) Next();            // (counted every seventh tic)
		if (St()) { mo.angle = 0; Keys(WALKKEY); if (Waited(50)) { Keys(); Check("theBrassMouthRefuses", mo.pos.x < 2800 - 15 && Dep().mouthsHeld && MouthsAll(0, true) && Dep().mouthSays == says31 + 1 && Said(Map28Depot.REFUSAL), Night31State(mo)); Next(); } }
		if (St()) { Check("itIsBroughtToTheStairOrTheHall", Arrived31() == 1 && OutsideTheRoom31() == 1 && Dep().brought == brought31 + 1 && far31[0].target == mo, Came31s()); Next(); }
		if (St() && Waited(60)) { h.said = ""; says31 = Dep().mouthSays; Next(); }
		if (St() && W(mo, (2520, 1296 + OFF))) Next();
		if (St()) { mo.angle = 180; Keys(WALKKEY); if (Waited(50)) { Keys(); Check("theFarSidesMouthRefuses", mo.pos.x > 2480 + 15 && Dep().mouthsHeld && Dep().mouthSays == says31 + 1 && Said(Map28Depot.REFUSAL), Night31State(mo)); Next(); } }
		// let go: it walks to him, who stands in the night room
		if (St()) { Pose(mo, 2700, 1296 + OFF, 135); LetGo31(); Next(); }
		if (St() && (InRoom31(far31[0]) || Waited(400)))
		{
			Check("itWalksToHim", InRoom31(far31[0]) && far31[0].CheckSight(mo) && Dep().brought == brought31 + 1, Where(far31[0]) .. String.Format(" after %d tics", tic - stepAt));
			Kill(AjarThen.T_THEN);
			Next();
		}
		if (St() && Waited(10)) { Check("deadTheMouthsLetGo", !Dep().mouthsHeld && MouthsAll(243, false), Night31State(mo)); Next(); }
		// five at once, small and large, from the theatre, the station, the check frame's room and the lane: each brought once,
		// while he stands in the night room; all but the arachnotron walk to him
		if (St())
		{
			brought31 = Dep().brought;
			far31.Clear();
			far31.Push(PutAt31("Arachnotron", Foyer31(128, 1450)));
			far31.Push(PutAt31("Fatso", Station31(1200, 400)));
			far31.Push(Put("Demon", 1500, 4352 + OFF, 0));
			far31.Push(PutAt31("Cacodemon", Station31(900, 400)));
			far31.Push(Put("DoomImp", 1700, 2050 + OFF, 0));
			Arrivals31(false);
			for (int i = 0; i < far31.Size(); i++) if (far31[i]) far31[i].bNoInfighting = true;
			Next();
		}
		if (St() && ((Arrived31() == 5 && Seen31(mo) >= 4) || Waited(480)))
		{
			Check("fiveBroughtOnceEach", Arrived31() == 5 && OutsideTheRoom31() == 5 && Dep().brought == brought31 + 5, String.Format("%d brought in %d tics; ", Dep().brought - brought31, tic - stepAt) .. Came31s());
			Check("allButTheArachnotronComeToHim", Seen31(mo) == 4 && !sees31[0], Came31s());
			for (int i = 1; i < far31.Size(); i++) if (far31[i]) far31[i].DamageMobj(null, null, 100000, 'None', DMG_FORCED);
			Next();
		}
		if (St() && Waited(100))
		{
			Check("theArachnotronIsLeftWhereItFits", far31[0] && Dep().InNightArea(far31[0].pos.xy) && Dep().brought == brought31 + 5 && Dep().mouthsHeld, Where(far31[0]) .. "; " .. Night31State(mo));
			Pose(mo, 2690, 1472 + OFF, 0);
			Next();
		}
		if (St() && Waited(2)) { Check("heSeesItFromTheHall", far31[0] && far31[0].CheckSight(mo), Where(far31[0])); Kill(AjarThen.T_THEN); Next(); }
		if (St() && Waited(10)) { Check("allDeadTheMouthsLetGo", !Dep().mouthsHeld && MouthsAll(243, false), Night31State(mo)); Next(); }
		// VIOLET down again: the mouths as they were; hung again: held again
		if (St())
		{
			Pose(mo, 2700, 1296 + OFF, 0);
			TakeDown(mo, 128);
			Next();
		}
		if (St() && Waited(1))
		{
			Check("takenDownTheMouthsAreAsBefore", h.carried == violet31 && !h.wayOutBuilt && !Dep().mouthsHeld && Mouths() == mouths31, Night31State(mo) .. " (at the start " .. mouths31 .. ")");
			Next();
		}
		// (VIOLET in his hands: the square's fight is sprung) hung again, then what comes dies
		if (St() && Waited(6))
		{
			HangIn(mo, violet31, 128);
			h.carried = null;
			Next();
		}
		if (St() && Waited(1))
		{
			Check("hungAgainHeldAgain", h.wayOutBuilt && Dep().mouthsHeld && MouthsAll(0, true) && Dep().nightToCome > 0, Night31State(mo));
			seenHeld31 = last31 = 0;
			Next();
		}
		// everything that lives dies as it comes: held all the same until the last of the fight has come and died
		if (St())
		{
			Kill(AjarThen.T_THEN);
			if (Dep().nightToCome > 0)
			{
				last31 = tic;
				if (Dep().mouthsHeld && MouthsAll(0, true)) seenHeld31++; else held31++;      // (held31: tics not held with one to come)
			}
			if ((!Dep().mouthsHeld && !Dep().nightToCome) || Waited(490))
			{
				int left = 0;
				let it = ThinkerIterator.Create("AjarAmbush");
				AjarAmbush a;
				while (a = AjarAmbush(it.Next())) if (a.args[0] == 15) left++;
				Check("heldUntilTheLastHasComeAndDied", left == 0 && held31 == 0 && seenHeld31 > 100 && !Dep().mouthsHeld && MouthsAll(243, false) && tic - last31 <= 15,
					String.Format("held %d tics with some still to come, not held %d, let go %d tics after the last came; left %d; ", seenHeld31, held31, tic - last31, left) .. Night31State(mo));
				Next();
			}
		}
		// saved and loaded while held
		if (St())
		{
			Clear(AjarThen.T_THEN);
			Pose(mo, 2700, 1296 + OFF, 0);
			far31.Clear();
			far31.Push(Put("Demon", 1500, 4352 + OFF, 0));
			Arrivals31(true);
			Next();
		}
		if (St() && Waited(60))
		{
			Check("heldBeforeTheSave", Dep().mouthsHeld && MouthsAll(0, true) && Arrived31() == 1, Night31State(mo) .. "; " .. Where(far31[0]));
			CVar.FindCVar("ajar_flipsave").SetInt(1);
			Next();
		}
		if (St())
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !killed31)       // (saved: this one dies, and the load brings it back)
			{
				killed31 = true;
				Kill(AjarThen.T_THEN);
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 2)
			{
				Check("heldAfterTheLoad", !killed31 && Dep().mouthsHeld && MouthsAll(0, true) && far31[0] && far31[0].health > 0, Night31State(mo));
				says31 = Dep().mouthSays;
				h.said = "";
				Next();
			}
		}
		if (St()) { mo.angle = 0; Keys(WALKKEY); if (Waited(60)) { Keys(); Check("theMouthRefusesAfterTheLoad", mo.pos.x < 2800 - 15 && Dep().mouthSays == says31 + 1 && Said(Map28Depot.REFUSAL), Night31State(mo)); Kill(AjarThen.T_THEN); Next(); } }
		if (St() && Waited(10)) { Check("deadAfterTheLoadTheMouthsLetGo", !Dep().mouthsHeld && MouthsAll(243, false), Night31State(mo)); out31 = true; Next(); }
		if (St()) { mo.angle = 0; Keys(WALKKEY); }        // (WorldUnloaded: theMouthLetsHimOut)
	}

	// === MODE=6: views (tools/smoke_MAP28_6.cfg shoots at 70 n) ======================================================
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
			Kill(AjarThen.T_AFTER);
			View(mo, "the start AFTER: the dead hall, roofless, the machine and its leaf", (-170, -128), 0, 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the 15th, stepping out of the mouth: the held cast, the shots in the air", HL(512, 300, SY), 270, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the mancubus's row on its way west to f1", HL(380, 300, SY), 210, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the rocket and the revenant's missile on their way east to f2; the baron by BLUE's far side", HL(700, 330, SY), 330, 0);
		if (Seg(69)) {}
		if (At()) { HangIn(mo, blue, 134); h.carried = null; View(mo, "BLUE hung in f1 across the row", HL(330, 300, SY), 200, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the hall's north-east corner: CALIBRATION over the wing's doorway", HL(760, 736, SY), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the checkpoint from the hall's side: the post, the turnstile", (960, 4300 + SY), 27, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the checkpoint from the wing: the turnstile and the plate NO DOORS PAST THIS POINT", (1340, 4380 + SY), 160, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the rest, empty (the 15th)", (1280, 4400 + SY), 90, 0);
		if (Seg(69)) {}
		if (At())
		{
			MachineOut(mo);
			Clear(AjarThen.T_SIDE);
			nh.UseStand(stand15, mo);
			h.carried = null;
			View(mo, "the rest with the clocked door (the 15th)", (1280, 4400 + SY), 90, 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the check frame on the 15th from its room's doorway: whole, 36 HOURS BACK", (1410, 4352 + SY), 0, 0);
		if (Seg(69)) {}
		if (At())
		{
			nh.UseStand(stand15, mo);
			HangIn(mo, clocked, 142);
			h.carried = null;
			View(mo, "the check frame on the 15th, the clocked door hung: the 13th through it, both calendars", (1410, 4352 + SY), 0, 0);
		}
		if (Seg(69)) {}
		if (At()) View(mo, "the check frame's room's door held shut, from the corridor on the 15th: DOOR HELD WHILE FRAME IS LIVE", (1290, 4352 + SY), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the room's door held shut, from inside on the 13th (the leaf in the check frame behind him)", (1560, 4352 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) { TakeDown(mo, 142); h.carried = null; clocked.carried = true; View(mo, "the check frame on the 13th: open, unwired, the room dark", (1410, 4352 + OFF), 0, 0); }
		if (Seg(69)) {}
		if (At()) View(mo, "the 13th's dark hall: its frames dressing only, the machine behind its shutter", HL(760, 120, OFF), 140, 0);
		if (Seg(69)) {}
		// the run card on the machine's east tower from the dais (2026-12-20), the 13th and the 15th
		if (At()) View(mo, "the 13th from the dais: the run card on the east tower, EXPERIMENT 1", HL(500, 200, OFF), 30, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "the 15th from the dais: the run card on the east tower", HL(500, 200, SY), 30, -6);
		if (Seg(69)) {}
		// the rig's plate (2026-12-20: THE CLOCK DEPARTMENT / RIG 2 / ...) from where the door is hung, both days
		if (At()) View(mo, "the check frame's plate on the 15th, from where the door is hung", (1570, 4352 + SY), 0, -30);
		if (Seg(69)) {}
		if (At()) View(mo, "the check frame's plate on the 13th, from where the door is hung", (1570, 4352 + OFF), 0, -30);
		if (Seg(69)) {}
		if (At()) View(mo, "the goods door on the 15th from the post: sealed for the experiment", (1060, 4272 + SY), 0, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the goods door on the 13th from the corridor: bolted on the other side", (1300, 4272 + OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the 13th's west doorway, open to the way out", HL(300, 384, OFF), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the covered way, south to the transit house's north door", (-256, 3600 + OFF), 270, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the 15th's west doorway, shut", HL(180, 384, SY), 180, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the corridor on the 15th: MAP21's goods lift's doorway, sealed", (1230, 4450 + SY), 25, 0);
		if (Seg(69)) {}
		if (At()) View(mo, "the corridor on the 13th: the goods lift's doorway, shut for the night", (1230, 4450 + OFF), 25, 0);
		if (Seg(69)) {}
		if (At()) Done();
	}
}
