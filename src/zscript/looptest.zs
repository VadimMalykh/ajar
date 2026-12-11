// The loop lab's tests (map LOOP: tools/map_loop.py; the rules loop.zs; PLAN.md, "The end's lab, as designed").
//   MAP=LOOP MODE=n tools/smoke.sh (TIMEOUT 400 on a busy machine)
//   1  the whole walk by script, with the game's own moves (walking by the player's controls, USE, a frame's
//      Activate): the flood let in, through RED into the old cell, RED taken down, the time door, the capsule, RED out
//      of his hands, the scene step by step, the capsule's door shut before and open after, the night room from its
//      west end, through the mouth, his place and facing two steps in, no way back, RED at RED_LEANS and frame 101
//      empty, MAP01's company asleep, RED taken and hung, the step and 192 on into the hall (he cannot be killed there),
//      THE END, the level left. The figure's going proved unseen: at the tic it is removed no eye place in the capsule
//      (a grid every 16 over its floor, eye 41 over it) sees any of its box (four corners at its feet, middle and head):
//      by the engine (a sight line traced from each eye through the glass and the portal, LineTrace) and by geometry
//      (the glass and the doorway, unfolded through the portal: the worst margin printed); it was unseen for its last
//      32 of walk, and seen in the hall before it turned (the proof can see). His weapon: down within a second of
//      his coming into the capsule, nothing fired by ten tics of attack, the same weapon up within a second of the
//      capsule's door opening. RED carried at the figure's left side (LoopPack, a flat panel along its way).
//   2  killed in the old cell: the company let in, RED left hanging, his health taken down by real damage there: at 1
//      he is in the capsule, his shape left where he fell; then on as in 1 (the scene, the night room, the true cell); in
//      the hall a blow of 1000 leaves him at 1, back in the cell he can be hurt again and nothing happens, then on
//   3  killed in hall A: the same damage kills him
//   4  RED off the frame with a monster in the opening (and one over hall A's far side) and two inside the cell:
//      nothing stuck in a line, the ones in the opening on hall A's side, those inside still hurting him, none through
//      the time door after him
//   5  pictures (tools/smoke_LOOP_5.cfg: the scene from the glass at four moments; held at the tic before the figure
//      is removed, from the glass's middle, its two ends and the capsule's back; RED carried, held mid-walk and at the
//      frame; the night room from its west end and
//      its middle; the mouth at several distances and angles, on its line and half a unit before; the true cell
//      looking south and north; the last view through RED, then 0 and 96 into the hall, and 192: THE END)
//   6  the same view as MAP01's: frame 101 hung at tic 35 as MAP01's own walk does (ajar.zs BorrowedRoomsScript), then
//      held, and the picture from that spot (tools/smoke_LOOP_6.cfg); MAP01's: MAP=MAP01 MODE=9 CFG=smoke_LOOP_6.cfg
//      (ajar.zs: the walk's hang, held). Both pictures late, when both views stand still and the messages are gone.
//   7  T1, the mouth onto brick, measured: walking, running, at a slant and backing through it; on its line; from
//      inside, into the wall; shots both ways; a monster's sight both ways; sound both ways; a monster through it.
//      Each crossing is measured as the first: the south piece opened again before it (loop.zs shuts it once he is
//      clear). With CELL_SOUTH one-sided (the first build) a walk, a slow walk and backing held him for good on
//      arrival, his box still over the wall (y -1493.66, -1497.77, -1498.64); a run (12.8 a tic) went on.
// Ids: AjarLoop's constants (loop.zs).

class LoopTestDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

// An eye in the capsule, for the sight lines to the figure (LineTrace from it).
class LoopEye : Actor
{
	Default { Radius 1; Height 1; +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +NOTARGET }
	States { Spawn: TNT1 A -1; Stop; }
}

// Something to shoot at and to look for (modes 1 and 7).
class LoopDummy : Actor
{
	Default { Radius 16; Height 56; Health 1000; +SHOOTABLE +NOBLOOD +DONTTHRUST +NOGRAVITY }
	States { Spawn: POSS A -1; Stop; }
}

class LoopTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	int tic, mode, checks, fails;
	int st, stT;                    // the mode's step and the tics in it
	AjarHandler h;
	AjarLoop L;
	AjarDoor red;
	string summary;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "LOOP"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails); summary = what; }
	void Go() { st++; stT = 0; }
	void Jump(int n) { st = n; stT = 0; }

	// --- places ---------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line Ln(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = Ln(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = Ln(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	bool Near(double a, double b, double tol) { return abs(a - b) <= tol; }
	bool Facing(Actor a, double ang, double tol = 0.5) { return abs(Actor.DeltaAngle(a.angle, ang)) <= tol; }
	string Region(Actor a)
	{
		if (!a) return "gone";
		Vector2 p = a.pos.xy;
		if (AjarLoop.InOld(p)) return "oldcell";
		if (AjarLoop.InCapsule(p)) return "capsule";
		if (p.x >= 4000 && p.x <= 4256 && p.y >= -1500 && p.y <= -1180) return "watched";
		if (AjarLoop.InNight(p)) return "night";
		if (AjarLoop.InTrueCell(p)) return "truecell";
		if (AjarLoop.InHallF(p)) return "hallF";
		if (AjarLoop.InHallA(p)) return "hallA";
		if (p.x >= 784 && p.x <= 1040 && p.y >= 2160 && p.y <= 2480) return "pen";
		return "?";
	}
	string Where(Actor a) { return a ? String.Format("%s (%.2f,%.2f,%.1f) facing %.2f", Region(a), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	void PoseAt(Actor mo, int id, double k) { Vector2 p = Off(id, k); Pose(mo, p.x, p.y, InAngle(id) + 180); }
	string LineS(int id)
	{
		Line l = Ln(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: portal to %d, %s%s, mid %s", id, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open",
			(l.flags & Line.ML_BLOCKMONSTERS) ? ", bars monsters" : "", TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
	}
	bool LinkedTo(int id, int to) { Line l = Ln(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id, string mid) { Line l = Ln(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid; }
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: far %d, frame %d, carried %d (hand %d), %s at (%.1f,%.1f) facing %.0f", d.Label(), d.args[0],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.bInvisible ? "hidden" : "shown", d.pos.x, d.pos.y, d.angle);
	}
	bool Leans(AjarDoor d, Vector2 p) { return d && !d.frame && !d.carried && h.carried != d && !d.bInvisible && (d.pos.xy - p).Length() < 0.5 && Facing(d, AjarLoop.RED_ANGLE); }
	string Hand() { return h.carried ? h.carried.Label() : "-"; }
	bool ShutterUp()
	{
		let it = level.CreateSectorTagIterator(AjarLoop.FLOOD_TAG);
		int i = it.Next();
		if (i < 0) return false;
		Sector s = level.sectors[i];
		return s.CenterCeiling() > s.CenterFloor() + 64;
	}
	// the monsters of MAP01's hall, pit, ledge and gallery (the true MAP01's company): how many have woken
	int map01Count, map01MaxAwake;
	int Map01Awake(bool count = false)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		int n = 0, all = 0;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || !AjarLoop.InHallF(a.pos.xy)) continue;
			all++;
			if (a.target || a.health <= 0) n++;
		}
		if (count) map01Count = all;
		if (n > map01MaxAwake) map01MaxAwake = n;
		return n;
	}
	// one of the flood's company: an imp (1) or a demon (2)
	Actor Company(int kind)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && a.SpawnHealth() == (kind == 1 ? 60 : 150) && Region(a) != "hallF") return a;
		return null;
	}
	int RegionCount(string r)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		int n = 0;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && Region(a) == r) n++;
		return n;
	}

	// --- the player's controls ------------------------------------------------------------------------------------
	int fwd, strafe;
	uint btn;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; strafe = s; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || pp.health <= 0) return;
		if (!(fwd || btn || strafe)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = strafe;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || mo.FindInventory("LoopTestDone")) return;
		int t = tic++;
		stT++;
		if (t == 0)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			L = AjarLoop(EventHandler.Find("AjarLoop"));
			red = h.DoorOf(1);
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			Map01Awake(true);
			Info(String.Format("start %s; %s; MAP01's company %d", Where(mo), DoorS(red), map01Count));
		}
		if (mode == 1 || mode == 2) WeaponWatch(mo);
		if (mode == 1) TheWalk(mo);
		else if (mode == 2) KilledInCell(mo);
		else if (mode == 3) KilledOutside(mo);
		else if (mode == 4) InTheOpening(mo);
		else if (mode == 5) Pictures(mo, t);
		else if (mode == 6) SameView(mo, t);
		else if (mode == 7) T1Mouth(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("LoopTestDone"))) return;
		if (mode == 1 || mode == 2)
		{
			Check("levelLeft", L.phase == AjarLoop.ENDED && e.NextMap ~== "LOOP" && tic - endTic >= AjarLoop.END_TICS - 2 && tic - endTic <= AjarLoop.END_TICS + 3,
				String.Format("%d tics after THE END, next %s", tic - endTic, e.NextMap));
			Done(mode == 1 ? "walk" : "killedInCell");
		}
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("LoopTestDone", 1);
	}

	// === the walk's pieces (modes 1 and 2) ===========================================================================
	void PullTheFlood(PlayerPawn mo)
	{
		if (stT == 1) { Pose(mo, 744, 2528, 0); PressUse(mo); }
		if (stT == 40) { Check("floodLetIn", ShutterUp(), String.Format("pen %d, hall A %d", RegionCount("pen"), RegionCount("hallA"))); Go(); }
	}

	// through RED's far side in hall A into the old cell
	void IntoOldCell(PlayerPawn mo)
	{
		if (stT == 1) { Pose(mo, 48, 2320, 180); Keys(WALKKEY); }
		else if (Region(mo) == "oldcell")
		{
			Keys();
			Check("throughRedIntoOldCell", Facing(mo, 270, 1) && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.HALL_A_FAR), Where(mo) .. "; " .. LineS(AjarLoop.OLD_FRAME));
			Go();
		}
		else if (stT > 60) { Check("throughRedIntoOldCell", false, Where(mo)); Go(); }
	}

	void CountShut()
	{
		Map01Awake();
		if (!L.capsuleOpen && Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX)) shutTics++;
		if (!L.capsuleOpen && !Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX)) openBefore++;
	}

	// --- the figure's going, from the capsule ------------------------------------------------------------------------
	// map_loop.py: the capsule's floor RISE, its glass (x 4048..4208, sill 8, top 120) from y GI to GI + 16; the watched
	// frame's doorway x 4096..4160, 96 high, y -1244 to the portal at -1228, and on its far side RED's recess (16 deep)
	// in MAP01's hall's west wall (y 288..352): unfolded, the doorway a tube to y -1212, then the hall.
	const RISE = 64;
	const EYE = 41;
	Actor probe;
	static Vector2 Unfold(Vector2 h) { return (4128 - (h.y - 320), -1228 + (h.x + 16)); }
	static double, double At(Vector3 e, Vector3 q, double y) { double t = (y - e.y) / (q.y - e.y); return e.x + t * (q.x - e.x), e.z + t * (q.z - e.z); }
	// how far inside every opening the sight line e-q (q unfolded) runs: > 0 seen
	static double Margin(Vector3 e, Vector3 q)
	{
		double m = 1e9, x, z;
		for (int i = 0; i < 4; i++)
		{
			double y = i == 0 ? AjarLoop.GI : i == 1 ? AjarLoop.GI + 16 : i == 2 ? -1244 : -1212;
			[x, z] = At(e, q, y);
			if (i < 2) m = min(m, min(min(x - 4048, 4208 - x), min(z - (RISE + 8), RISE + 120 - z)));
			else m = min(m, min(min(x - 4096, 4160 - x), min(z, 96 - z)));
		}
		return m;
	}
	// a point of the figure's box: corner k (of four), height j (feet, middle, head)
	static Vector3 BoxPoint(Vector2 h, int k, int j) { Vector2 c = h + ((k & 1) ? 16 : -16, (k & 2) ? 16 : -16); return (Unfold(c), j == 0 ? 1 : j == 1 ? 28 : 55); }
	static Vector3 EyeAt(int i, int j) { return (4032 + 16 * i, AjarLoop.GI - 16 - 16 * j, RISE + EYE); }
	// the worst (largest) margin from every eye place to every point of the box at h (MAP01's hall)
	double Worst(Vector2 h)
	{
		double w = -1e9;
		for (int i = 0; i <= 12; i++) for (int j = 0; j <= 13; j++)
		{
			Vector3 e = EyeAt(i, j);
			for (int k = 0; k < 4; k++) for (int n = 0; n < 3; n++) w = max(w, Margin(e, BoxPoint(h, k, n)));
		}
		return w;
	}
	// the engine's sight lines from every eye place to every point of the box at h: how many reach it
	int traced;
	int SeenByTrace(Vector2 h)
	{
		if (!probe) probe = Actor.Spawn("LoopEye", (4128, AjarLoop.GI - 16, RISE));
		int seen = 0;
		traced = 0;
		for (int i = 0; i <= 12; i++) for (int j = 0; j <= 13; j++)
		{
			Vector3 e = EyeAt(i, j);
			probe.SetOrigin((e.xy, RISE), false);
			for (int k = 0; k < 4; k++) for (int n = 0; n < 3; n++)
			{
				Vector3 d = BoxPoint(h, k, n) - e;
				FLineTraceData t;
				probe.LineTrace(VectorAngle(d.x, d.y), d.Length(), atan2(-d.z, d.xy.Length()), TRF_THRUBLOCK | TRF_THRUACTORS, EYE, 0, 0, t);
				traced++;
				if (t.NumPortals == 1 && (t.HitType == TRACE_HitNone || t.Distance >= d.Length() - 0.5)) seen++;
			}
		}
		return seen;
	}
	// during the figure's walk out: where it was last seen, and whether the proof saw it in the hall at all
	double lastSeenWalk, firstHiddenWalk, inHallWorst;
	int seenInHallTraces;
	bool seenAgain;
	void FollowFigure()
	{
		let f = L.fig;
		if (!f || L.step != 8 || !AjarLoop.InHallF(f.pos.xy)) return;
		double w = Worst(f.pos.xy);
		if (w >= 0) { lastSeenWalk = L.walked; if (firstHiddenWalk) seenAgain = true; }
		else if (!firstHiddenWalk) firstHiddenWalk = L.walked;
		if (L.walked >= AjarLoop.STRAIGHT - 2 && L.walked < AjarLoop.STRAIGHT + 2)
		{
			inHallWorst = w;
			seenInHallTraces = SeenByTrace(f.pos.xy);
			Info(String.Format("the figure at its turn, %s: seen by %d of %d sight lines, worst margin %.2f", Where(f), seenInHallTraces, traced, w));
		}
	}

	// his weapon (modes 1 and 2): put away in the capsule, back when its door opens
	Weapon startWeapon;
	int clipBefore;
	bool wDown, wFire, wBack;
	void WeaponWatch(PlayerPawn mo)
	{
		let p = mo.player;
		if (L.phase == AjarLoop.BEFORE) { startWeapon = p.ReadyWeapon; return; }
		let psp = p.GetPSprite(PSP_WEAPON);
		string ws = String.Format("ready %s, pending %s, sprite at %.1f; put away %s", p.ReadyWeapon ? p.ReadyWeapon.GetClassName() : 'none',
			!p.PendingWeapon ? 'none' : p.PendingWeapon == WP_NOCHANGE ? 'no change' : p.PendingWeapon.GetClassName(), psp ? psp.y : -1, L.putAway ? L.putAway.GetClassName() : 'none');
		if (L.phase == AjarLoop.CAPSULE && !L.capsuleOpenAt)
		{
			if (L.scene == 35 && !wDown)
			{
				wDown = true;
				Check("weaponDownInTheCapsule", startWeapon && !p.ReadyWeapon && (!psp || psp.y >= WEAPONBOTTOM) && L.putAway == startWeapon, String.Format("scene %d: %s", L.scene, ws));
				clipBefore = mo.CountInv("Clip");
			}
			if (wDown && !wFire && L.scene > 35 && L.scene <= 45) { p.cmd.buttons |= BT_ATTACK; mo.FireWeapon(null); }
			if (L.scene == 46 && wDown && !wFire)
			{
				wFire = true;
				p.cmd.buttons &= ~BT_ATTACK;
				Check("nothingFiredInTheCapsule", mo.CountInv("Clip") == clipBefore && !p.ReadyWeapon, String.Format("clips %d (were %d); %s", mo.CountInv("Clip"), clipBefore, ws));
			}
		}
		if (L.capsuleOpenAt && !wBack && level.maptime >= L.capsuleOpenAt + 35)
		{
			wBack = true;
			Check("weaponBackWhenTheDoorOpens", startWeapon && p.ReadyWeapon == startWeapon && psp && psp.y <= WEAPONTOP + 0.01,
				String.Format("%d tics after it opened: %s", level.maptime - L.capsuleOpenAt, ws));
		}
	}

	// the scene, step by step (from the tic he came into the capsule)
	int lastStep, shutTics, openBefore;
	void WatchScene(PlayerPawn mo)
	{
		CountShut();
		FollowFigure();
		if (L.fig && (L.scene == 40 || L.scene == 100 || L.scene == 150 || L.scene == 200 || L.scene == 240))
			Info(String.Format("scene %d: the figure %s, step %d; %s", L.scene, Where(L.fig), L.step, DoorS(red)));
		if (L.step == lastStep) return;
		lastStep = L.step;
		let f = L.fig;
		string at = String.Format("scene %d: %s; %s", L.scene, Where(f), DoorS(red));
		if (L.step == 1)
			Check("sceneFigureAppears", f && (f.pos.xy - AjarLoop.W(128, -1420)).Length() < 0.5 && Facing(f, 90) && L.scene >= 35 && L.scene <= 37
				&& f.sprite == Actor.GetSpriteIndex("PLAY") && f.translation == mo.translation && f.alpha == 1 && f.GetRenderStyle() == STYLE_Normal, at);
		else if (L.step == 3) Check("sceneFigureAtRed", f && (f.pos.xy - AjarLoop.W(60, -1294)).Length() < 0.5, at);
		else if (L.step == 4)
			Check("sceneFigureTakesRed", f && red.carried && red.bInvisible && !red.frame && h.carried != red && L.pack && !L.pack.bInvisible
				&& L.pack.sprite == Actor.GetSpriteIndex("AJD1"), at);
		else if (L.step == 6)
		{
			Check("sceneFigureAtFrame", f && (f.pos.xy - AjarLoop.W(128, -1270)).Length() < 0.5 && L.pack && !L.pack.bInvisible, at);
			// RED at its left side, a panel along its way (the figure faces north here: RED to its west)
			Vector2 side = f ? f.pos.xy + Actor.AngleToVector(f.angle + 90, AjarLoop.PACK_SIDE) : (0, 0);
			Check("redCarriedAtItsLeftSide", f && L.pack && L.pack.bWallSprite && (L.pack.pos.xy - side).Length() < 0.5 && Facing(L.pack, f.angle + 90, 0.5)
				&& L.pack.pos.x < f.pos.x - 10, String.Format("the panel at (%.1f,%.1f) facing %.1f, the figure %s", L.pack.pos.x, L.pack.pos.y, L.pack.angle, Where(f)));
		}
		else if (L.step == 7)
			Check("sceneFigureHangsRed", red.frame == F(AjarLoop.WATCH_FRAME) && LinkedTo(AjarLoop.WATCH_FRAME, AjarLoop.RED_FAR)
				&& LinkedTo(AjarLoop.RED_FAR, AjarLoop.WATCH_FRAME) && !red.bInvisible && L.pack && L.pack.bInvisible, at .. "; " .. LineS(AjarLoop.WATCH_FRAME));
		else if (L.step == 9)
		{
			Check("sceneFigureOutIntoMap01Hall", !L.fig && L.figGone && AjarLoop.InHallF(L.figLast.xy) && L.figLast.x > 150 && L.figLast.y < 240 && L.blocked == 0,
				String.Format("scene %d: gone at (%.1f,%.1f), walked %.0f, blocked %d", L.scene, L.figLast.x, L.figLast.y, L.walked, L.blocked));
			// at the tic it is removed: no eye place sees any of it, by the engine's sight lines and by geometry
			int seen = SeenByTrace(L.figLast.xy);
			double w = Worst(L.figLast.xy);
			Check("figureGoneUnseen", seen == 0 && w < 0, String.Format("sight lines reaching it %d of %d; worst margin %.2f (the most any line from an eye clears the glass and the doorway by)", seen, traced, w));
			Check("figureUnseenItsLast32", firstHiddenWalk > 0 && !seenAgain && L.walked - lastSeenWalk >= 32,
				String.Format("last seen at walk %.0f, hidden from %.0f, gone at %.0f, seen again %d", lastSeenWalk, firstHiddenWalk, L.walked, seenAgain));
			Check("figureSeenInTheHallBeforeItTurned", seenInHallTraces > 0 && inHallWorst > 0, String.Format("%d sight lines, margin %.2f", seenInHallTraces, inHallWorst));
		}
		else if (L.step == 10)
		{
			string steps = "";
			for (int i = 0; i < L.stepAt.Size(); i++) steps.AppendFormat(" %d", L.stepAt[i]);
			Check("sceneLength", L.scene >= 280 && L.scene <= 360, String.Format("%d tics (%.1f s); steps ended at%s", L.scene, L.scene / 35., steps));
			Check("capsuleDoorShutBefore", shutTics > 250 && !openBefore, String.Format("shut %d tics, open %d", shutTics, openBefore));
			Check("weaponChecked", wDown && wFire, String.Format("down %d, fire %d", wDown, wFire));
			Check("capsuleDoorOpensAfter", L.capsuleOpen && LinkedTo(AjarLoop.CAPSULE_DOOR, AjarLoop.NIGHT_WEST) && LinkedTo(AjarLoop.NIGHT_WEST, AjarLoop.CAPSULE_DOOR),
				LineS(AjarLoop.CAPSULE_DOOR));
			Check("sceneMap01Asleep", map01MaxAwake == 0, String.Format("woken %d of %d", map01MaxAwake, map01Count));
		}
	}

	// from the capsule to THE END (modes 1 and 2): steps 100 on
	double firstNightX, firstNightAngle;
	int endTic;
	Actor marker;
	Vector3 heldAt;
	int crossedAt, notBuddha;
	bool hitInHall;
	Actor heldMonster;
	Vector3 heldMonsterAt;
	void FromCapsule(PlayerPawn mo)
	{
		switch (st)
		{
		case 100:   // behind the pane, the scene to its end
			if (stT == 1) { if (!(mo.player.cheats & CF_FROZEN)) Pose(mo, 4128, AjarLoop.GI - 20, 90); lastStep = L.step; }
			WatchScene(mo);
			if (L.step >= 10) Go();
			else if (stT > 450) { Check("sceneEnds", false, String.Format("step %d at scene %d", L.step, L.scene)); Go(); }
			break;
		case 101:   // out by the capsule's door into the night room's west end
			if (stT == 1) { Pose(mo, 4128, AjarLoop.GI - 200, 270); Keys(WALKKEY); firstNightX = 0; }
			if (Region(mo) == "night" && !firstNightX) { firstNightX = mo.pos.x; firstNightAngle = mo.angle; }
			if (L.phase == AjarLoop.NIGHT)
			{
				Keys();
				Check("nightRoomEnteredAtItsWestEnd", firstNightX >= AjarLoop.NX - 16 && firstNightX < AjarLoop.NX + 20 && Facing(mo, 0, 0.5) && !h.carried,
					String.Format("first at x %.2f facing %.2f; hand %s", firstNightX, firstNightAngle, Hand()));
				Go();
			}
			else if (stT > 120) { Check("nightRoomEnteredAtItsWestEnd", false, Where(mo)); Go(); }
			break;
		case 102:
			if (stT == 2)
			{
				Check("capsuleDoorShutBehindHim", Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX) && Walled(AjarLoop.NIGHT_WEST, AjarLoop.TIME_TEX), LineS(AjarLoop.CAPSULE_DOOR) .. "; " .. LineS(AjarLoop.NIGHT_WEST));
				Check("redLeansAtRedLeans", Leans(red, (AjarLoop.RED_X, AjarLoop.RED_Y)) && red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("frame101Empty", !F(101).door && Walled(101, "AJFRAME") && Walled(AjarLoop.RED_FAR, "AJDR1"), LineS(101) .. "; " .. LineS(AjarLoop.RED_FAR));
				Check("watchedFrameEmpty", !F(AjarLoop.WATCH_FRAME).door, LineS(AjarLoop.WATCH_FRAME));
				Go();
			}
			break;
		case 103:   // east along the runner, into the mouth
			if (stT == 1) { Pose(mo, AjarLoop.NX + 60, AjarLoop.NY + 128, 0); Keys(WALKKEY); }
			if (Region(mo) == "truecell")
			{
				Check("throughTheMouthIntoTheCell", Facing(mo, 90, 0.5) && Near(mo.pos.x, 128, 1) && mo.pos.y > -1500 && mo.pos.y < -1480, Where(mo));
				Go();
			}
			else if (stT > 400) { Check("throughTheMouthIntoTheCell", false, Where(mo)); Go(); }
			break;
		case 104:   // two steps on, and he stops
			if (fwd && mo.pos.y >= -1424) { Keys(); mo.vel = (0, 0, 0); }
			if (stT == 40)
			{
				Check("twoStepsInOnMap01sStartFacingNorth", Near(mo.pos.x, 128, 1) && Facing(mo, 90, 0.5) && mo.pos.y >= -1430 && mo.pos.y <= -1410, Where(mo));
				Go();
			}
			break;
		case 105:   // no way back: south into the wall, walking; no sight to the night room
			if (stT == 1)
			{
				Pose(mo, 128, -1420, 270);
				Keys(WALKKEY);
				marker = Actor.Spawn("LoopDummy", (AjarLoop.NX + AjarLoop.NIGHT_LEN - 160, AjarLoop.NY + 128, 0));
			}
			if (stT == 40)
			{
				Keys();
				Check("noWayBack", Region(mo) == "truecell" && mo.pos.y >= -1500 + 15.9 && mo.pos.y < -1480, Where(mo));
				Check("noSightBack", marker && !mo.CheckSight(marker, SF_IGNOREVISIBILITY) && !marker.CheckSight(mo, SF_IGNOREVISIBILITY), "");
				FLineTraceData d;
				mo.LineTrace(270, 256, 0, 0, 32, 0, 0, d);
				Check("southWallIsBrickToAShot", d.HitType == TRACE_HitWall && d.HitLine && d.HitLine.GetID(0) == AjarLoop.CELL_SOUTH && d.NumPortals == 0
					&& TexMan.GetName(d.HitLine.sidedef[0].GetTexture(Side.mid)) ~== "AJBRICK",
					String.Format("hit %d, line %d, portals %d, at (%.1f,%.1f)", d.HitType, d.HitLine ? d.HitLine.GetID(0) : 0, d.NumPortals, d.HitLocation.x, d.HitLocation.y));
				if (marker) marker.Destroy();
				Go();
			}
			break;
		case 106:   // RED taken (USE at it) and hung in frame 101 (USE at the frame)
			if (stT == 1)
			{
				Check("map01AsleepUntilHung", Map01Awake() == 0 && map01MaxAwake == 0, String.Format("%d of %d woken at most", map01MaxAwake, map01Count));
				Vector2 p = (AjarLoop.RED_X + 24, AjarLoop.RED_Y - 40);
				Vector2 d = (AjarLoop.RED_X, AjarLoop.RED_Y) - p;
				Pose(mo, p.x, p.y, VectorAngle(d.x, d.y));
				PressUse(mo);
			}
			if (stT == 3) Check("redTaken", h.carried == red, DoorS(red));
			if (stT == 4) { PoseAt(mo, 101, 40); PressUse(mo); }
			if (stT == 6)
			{
				Check("redHungIn101", red.frame == F(101) && LinkedTo(101, AjarLoop.RED_FAR) && LinkedTo(AjarLoop.RED_FAR, 101) && L.phase == AjarLoop.HUNG && !h.carried,
					DoorS(red) .. "; " .. LineS(101));
				Go();
			}
			break;
		case 107:   // the step through RED, and on into the hall: THE END 192 past RED's far side
			if (stT == 1) { Pose(mo, 128, -1340, 90); Keys(WALKKEY); crossedAt = 0; notBuddha = 0; }
			if (!crossedAt && Region(mo) == "hallF") { crossedAt = tic; Info(String.Format("into the hall at tic %d: %s, buddha %d, health %d", stT, Where(mo), mo.bBuddha, mo.health)); }
			if (crossedAt && L.phase == AjarLoop.HUNG && !mo.bBuddha) notBuddha++;
			if (mode == 2 && crossedAt && !hitInHall && mo.pos.x >= 64 && L.phase == AjarLoop.HUNG)
			{
				// a blow that would kill anyone: he stays at 1
				hitInHall = true;
				mo.DamageMobj(null, null, 1000, 'None');
				Check("cannotBeKilledInTheHall", mo.health == 1 && mo.player.playerstate == PST_LIVE && mo.bBuddha && L.phase == AjarLoop.HUNG, String.Format("%s, health %d", Where(mo), mo.health));
				mo.health = mo.player.health = 100;
				Jump(110);
				break;
			}
			if (L.phase == AjarLoop.ENDED)
			{
				Keys();
				endTic = tic;
				Check("theEnd192IntoTheHall", Region(mo) == "hallF" && mo.pos.x >= AjarLoop.STEP_ON && mo.pos.x < AjarLoop.STEP_ON + 10 && Near(mo.pos.y, 320, 1),
					String.Format("%s, %d tics after he crossed", Where(mo), tic - crossedAt));
				Check("notKillableOnTheSteps", crossedAt && notBuddha == 0 && mo.health > 0, String.Format("buddha off %d tics in the hall; health %d at THE END", notBuddha, mo.health));
				Check("theEndShown", L.caption == "THE END", L.caption);
				Check("heldFrozen", (mo.player.cheats & CF_TOTALLYFROZEN) && level.isFrozen(), String.Format("cheats %x, frozen %d", mo.player.cheats, level.isFrozen()));
				heldAt = mo.pos;
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && Region(a) == "hallF" && a.target) { heldMonster = a; break; }
				if (!heldMonster)
				{
					it = ThinkerIterator.Create("Actor");
					while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && Region(a) == "hallF") { heldMonster = a; break; }
				}
				if (heldMonster) heldMonsterAt = heldMonster.pos;
				Info(String.Format("MAP01's company woken by then: %d of %d; his health %d", Map01Awake(), map01Count, mo.health));
				Go();
			}
			else if (stT > 150) { Check("theEnd192IntoTheHall", false, Where(mo)); Go(); }
			break;
		case 108:
			if (stT == 30)
			{
				Check("stillHeld", mo.pos == heldAt && heldMonster && heldMonster.pos == heldMonsterAt && L.caption == "THE END",
					String.Format("%s; a monster %s", Where(mo), heldMonster ? heldMonster.GetClassName() .. " " .. Where(heldMonster) : "none"));
				Go();
			}
			break;
		case 110:   // (mode 2) back into the cell from the hall: nothing happens, and he can be hurt again
			if (stT == 1) { Pose(mo, mo.pos.x, mo.pos.y, 180); Keys(WALKKEY); }
			if (Region(mo) == "truecell" && mo.pos.y < -1300)
			{
				Keys();
				Check("backInTheCellNothingHappens", L.phase == AjarLoop.HUNG && L.caption == "" && !mo.bBuddha && !level.isFrozen(), String.Format("%s, phase %d, buddha %d", Where(mo), L.phase, mo.bBuddha));
				Jump(107);
			}
			else if (stT > 120) { Check("backInTheCellNothingHappens", false, Where(mo)); Jump(107); }
			break;
		}
	}

	// === MODE=1: the whole walk ======================================================================================
	void TheWalk(PlayerPawn mo)
	{
		if (st >= 100) { FromCapsule(mo); return; }
		switch (st)
		{
		case 0:
			if (stT == 1)
			{
				Check("startInHallA", Region(mo) == "hallA" && Facing(mo, 180), Where(mo));
				Check("startRedHungInOldCell", red.frame == F(AjarLoop.OLD_FRAME) && red.args[0] == AjarLoop.HALL_A_FAR && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.HALL_A_FAR)
					&& LinkedTo(AjarLoop.HALL_A_FAR, AjarLoop.OLD_FRAME), DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME));
				Check("startOneRed", CountRed() == 1, String.Format("%d", CountRed()));
				Check("startShut", Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX) && Walled(AjarLoop.NIGHT_WEST, AjarLoop.TIME_TEX) && Walled(AjarLoop.RED_FAR, "AJDR1")
					&& Walled(101, "AJFRAME") && Walled(AjarLoop.WATCH_FRAME, "AJFRAME"), LineS(AjarLoop.CAPSULE_DOOR) .. "; " .. LineS(AjarLoop.RED_FAR));
				Check("startMouthOpen", LinkedTo(AjarLoop.NIGHT_MOUTH, AjarLoop.CELL_SOUTH), LineS(AjarLoop.NIGHT_MOUTH));
				Check("startCompany", RegionCount("pen") == 6 && map01Count == 5 && Map01Awake() == 0, String.Format("pen %d, MAP01's %d", RegionCount("pen"), map01Count));
				Go();
			}
			break;
		case 1: PullTheFlood(mo); break;
		case 2: IntoOldCell(mo); break;
		case 3:     // RED taken down, by USE at the frame from the cell
			if (stT == 2) { PoseAt(mo, AjarLoop.OLD_FRAME, 40); PressUse(mo); }
			if (stT == 5)
			{
				Line lf = Ln(AjarLoop.OLD_FRAME);
				Check("redTakenDown", h.carried == red && !red.frame, DoorS(red));
				Check("timeDoorInTheSameFrame", L.timeDoor && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR) && (lf.flags & Line.ML_BLOCKMONSTERS), LineS(AjarLoop.OLD_FRAME));
				Check("hallAShutOut", Walled(AjarLoop.HALL_A_FAR, "AJDR1"), LineS(AjarLoop.HALL_A_FAR));
				Info(String.Format("set clear of the opening: %d; hall A %d, pen %d, old cell %d", L.cleared, RegionCount("hallA"), RegionCount("pen"), RegionCount("oldcell")));
				Go();
			}
			break;
		case 4:     // walked through the time door
			if (stT == 1) { PoseAt(mo, AjarLoop.OLD_FRAME, 40); Keys(WALKKEY); }
			if (Region(mo) == "capsule") { Keys(); Go(); }
			else if (stT > 60) { Check("intoTheCapsule", false, Where(mo)); Go(); }
			break;
		case 5:
			if (stT == 2)
			{
				Check("intoTheCapsule", L.phase == AjarLoop.CAPSULE && Facing(mo, 90, 0.5), Where(mo));
				Check("redLeftHisHands", !h.carried && Leans(red, AjarLoop.W(AjarLoop.RED_X, AjarLoop.RED_Y)), DoorS(red));
				Check("redGivenItsOtherFarSide", red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("timeDoorShutBehindHim", Walled(AjarLoop.OLD_FRAME, "AJFRAME") && !(Ln(AjarLoop.OLD_FRAME).flags & Line.ML_BLOCKMONSTERS) && !L.timeDoor, LineS(AjarLoop.OLD_FRAME));
				Check("notRescued", !L.rescued && mo.health == 100, String.Format("health %d", mo.health));
				Jump(100);
			}
			break;
		}
	}

	int CountRed()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		int n = 0;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 1) n++;
		return n;
	}

	// real damage from one of the company (an imp, whose blow it would be)
	int hurts;
	void Hurt(PlayerPawn mo, int amount)
	{
		Actor src = Company(1);
		if (!src) src = Company(2);
		mo.DamageMobj(src, src, amount, 'Melee');
		hurts++;
	}

	// === MODE=2: killed in the old cell ==============================================================================
	void KilledInCell(PlayerPawn mo)
	{
		if (st >= 100) { FromCapsule(mo); return; }
		switch (st)
		{
		case 0: Go(); break;
		case 1: PullTheFlood(mo); break;
		case 2: IntoOldCell(mo); break;
		case 3:
			if (stT == 1)
			{
				Pose(mo, 2128, 2600, 90);
				Check("redStillHangs", red.frame == F(AjarLoop.OLD_FRAME) && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.HALL_A_FAR), DoorS(red));
			}
			if (!L.rescued && stT % 4 == 2) Hurt(mo, 12);
			if (!L.rescued && mo.health < 1) { Check("neverKilledInCell", false, String.Format("health %d", mo.health)); Go(); }
			else if (L.rescued)
			{
				Check("rescuedIntoTheCapsule", Region(mo) == "capsule" && mo.health == AjarLoop.RESCUE_HEALTH && L.phase == AjarLoop.CAPSULE,
					String.Format("%s, health %d, after %d blows", Where(mo), mo.health, hurts));
				Check("shapeLeftWhereHeFell", L.snatch && AjarLoop.InOld(L.fellAt.xy) && L.snatch.pos.xy == L.fellAt.xy && L.snatch.sprite == mo.sprite,
					String.Format("fell at (%.1f,%.1f)", L.fellAt.x, L.fellAt.y));
				Check("heldAMoment", (mo.player.cheats & CF_FROZEN) != 0, "");
				Check("redOffTheFrameToTheWatchedCell", Leans(red, AjarLoop.W(AjarLoop.RED_X, AjarLoop.RED_Y)) && red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("oldFrameAndHallAShut", Walled(AjarLoop.OLD_FRAME, "AJFRAME") && Walled(AjarLoop.HALL_A_FAR, "AJDR1"), LineS(AjarLoop.OLD_FRAME) .. "; " .. LineS(AjarLoop.HALL_A_FAR));
				Go();
			}
			else if (stT > 600) { Check("rescuedIntoTheCapsule", false, String.Format("%s, health %d", Where(mo), mo.health)); Go(); }
			break;
		case 4:
			CountShut();
			if (stT == 36) { Check("freeAfterASecond", !(mo.player.cheats & CF_FROZEN), ""); Jump(100); }
			break;
		}
	}

	// === MODE=3: killed in hall A ====================================================================================
	void KilledOutside(PlayerPawn mo)
	{
		switch (st)
		{
		case 0: PullTheFlood(mo); break;
		case 1:
			if (stT == 1) Pose(mo, 400, 2320, 0);
			if (mo.health > 0 && stT % 4 == 2) Hurt(mo, 12);
			if (mo.health <= 0 || stT > 600)
			{
				Check("killedInHallA", mo.health <= 0 && mo.player.playerstate == PST_DEAD && !L.rescued && Region(mo) == "hallA" && L.phase == AjarLoop.BEFORE,
					String.Format("%s, health %d, after %d blows", Where(mo), mo.health, hurts));
				Done("outside");
				Go();
			}
			break;
		}
	}

	// === MODE=4: RED off the frame with things in the opening ========================================================
	Actor inOpening, overFar, inside1, inside2;
	int healthAtTake;
	bool Stuck(Actor a)
	{
		// its box over a line that blocks it, or no room for it there
		if (!a) return false;
		return !a.TestMobjLocation() || !a.CheckPosition(a.pos.xy);
	}
	void InTheOpening(PlayerPawn mo)
	{
		switch (st)
		{
		case 0:
			if (stT == 1)
			{
				mo.player.cheats |= CF_NOTARGET;
				Pose(mo, 2128, 2680, 90);
				Vector2 m = Mouth(AjarLoop.OLD_FRAME) + Inward(AjarLoop.OLD_FRAME) * 8;     // its box over the frame's line
				inOpening = Actor.Spawn("DoomImp", (m, FloorAt(m)));
				inOpening.angle = 270;
				inside1 = Actor.Spawn("DoomImp", (2040, 2560, 0));
				inside2 = Actor.Spawn("DoomImp", (2216, 2560, 0));
				inside1.angle = 90;
				inside2.angle = 90;
				Info(String.Format("in the opening: %s; over hall A's far side: %s", Where(inOpening), Where(overFar)));
			}
			if (stT == 2 || stT == 5) Info(String.Format("tic %d: in the opening %s; over the far side %s; cleared %d", stT, Where(inOpening), Where(overFar), L.cleared));
			if (stT == 3)
			{
				// one over hall A's far side, put there now (the engine sets a thing there clear of it within a tic or two)
				Vector2 q = Mouth(AjarLoop.HALL_A_FAR) + Inward(AjarLoop.HALL_A_FAR) * 8;
				overFar = Actor.Spawn("DoomImp", (q, FloorAt(q)));
				overFar.angle = 0;
				Info("over hall A's far side, put there at the take: " .. Where(overFar));
				F(AjarLoop.OLD_FRAME).Activate(mo);      // the frame's own USE (as MAP01's walk takes its frames)
				healthAtTake = mo.health;
			}
			if (stT == 6)
			{
				Check("openingRedTaken", h.carried == red && L.timeDoor && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR), DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME));
				Check("openingSetClearOnHallASide", Region(inOpening) == "hallA" && !Stuck(inOpening), Where(inOpening) .. String.Format("; cleared %d", L.cleared));
				Check("overFarSideSetClear", Region(overFar) == "hallA" && !Stuck(overFar), Where(overFar));
				Check("insideStayInCell", Region(inside1) == "oldcell" && Region(inside2) == "oldcell" && !Stuck(inside1) && !Stuck(inside2), Where(inside1) .. "; " .. Where(inside2));
				// let them at him
				mo.player.cheats &= ~CF_NOTARGET;
				inside1.target = mo;
				inside2.target = mo;
				inside1.SetState(inside1.SeeState);
				inside2.SetState(inside2.SeeState);
				Go();
			}
			break;
		case 1:
			if (stT == 140)
			{
				Check("insideStillHurtHim", mo.health < healthAtTake || L.rescued, String.Format("health %d (was %d), rescued %d", mo.health, healthAtTake, L.rescued));
				Check("noneThroughTheTimeDoor", RegionCount("capsule") == 0 && Region(inside1) == "oldcell" && Region(inside2) == "oldcell", Where(inside1) .. "; " .. Where(inside2));
				Go();
			}
			break;
		case 2:     // he goes through it; they do not follow
			// (the imps' blows may have thrown him through already)
			if (stT == 1) Info(String.Format("before the walk through: %s, phase %d, rescued %d", Where(mo), L.phase, L.rescued));
			if (stT == 1 && L.phase == AjarLoop.BEFORE) { PoseAt(mo, AjarLoop.OLD_FRAME, 24); Keys(WALKKEY); }
			if (Region(mo) == "capsule") Keys();
			if (stT == 120)
			{
				Check("heInCapsule", Region(mo) == "capsule" && L.phase == AjarLoop.CAPSULE, Where(mo));
				Check("theyStayInTheCell", RegionCount("capsule") == 0 && RegionCount("oldcell") >= 1 && !Stuck(inside1) && !Stuck(inside2),
					String.Format("capsule %d, old cell %d; %s; %s", RegionCount("capsule"), RegionCount("oldcell"), Where(inside1), Where(inside2)));
				Done("opening");
				Go();
			}
			break;
		}
	}

	// === MODE=5: pictures (the cfg takes one at each tic named) ======================================================
	void View(Actor mo, int t, int at, double x, double y, double ang, string what, double pitch = 0)
	{
		if (t == at) { Pose(mo, x, y, ang, pitch); Info(String.Format("view at tic %d: %s; at (%.1f,%.1f) facing %.0f", at + 20, what, x, y, ang)); }
	}
	// held at the tic before the figure is removed (the scene stands still while the pictures of it are taken); held
	// twice while it carries RED (mid-walk to the frame, and at the frame) for a picture each
	int holdAt, carryHold, carryHolds;
	void Pictures(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		double nx = AjarLoop.NX, ny = AjarLoop.NY + 128, ex = nx + AjarLoop.NIGHT_LEN - 320;
		double gy = AjarLoop.GI - 17;                   // at the glass
		if (t == 5) { Pose(mo, 2128, 2680, 90); F(AjarLoop.OLD_FRAME).Activate(mo); }
		if (t == 9) Pose(mo, 4128, gy, 90);
		// the scene: he came at tic 10 (shots at 60, 95, 166, 214, 275; the software renderer draws a frame every so
		// often, so a moving scene's picture is of a tic or more before)
		if (t == 60 || t == 95 || t == 275)
			Info(String.Format("shot at tic %d: scene %d, step %d, the figure %s; %s; weapon %s", t, L.scene, L.step, Where(L.fig), DoorS(red),
				mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none'));
		if (!carryHold && ((carryHolds == 0 && L.scene == 136) || (carryHolds == 1 && L.scene == 154)))
		{
			L.hold = true;
			carryHold = t;
			carryHolds++;
			Info(String.Format("held at tic %d (shot at %d), RED carried: the figure %s; the panel at (%.1f,%.1f) facing %.1f", t, t + 20, Where(L.fig),
				L.pack.pos.x, L.pack.pos.y, L.pack.angle));
		}
		if (carryHold && t == carryHold + 30) { L.hold = false; carryHold = 0; }
		// the next step would remove it: held
		if (!holdAt && L.fig && L.step == 8 && L.walked + AjarLoop.SPEED >= AjarLoop.WALK_GONE)
		{
			L.hold = true;
			holdAt = t;
			Info(String.Format("held at tic %d, the tic before the figure is removed: %s, walked %.0f", t, Where(L.fig), L.walked));
		}
		if (t == 370 && !L.hold) Info("not held by tic 370");
		View(mo, t, 380, 4128, gy, 90, "from the glass's middle, the scene held");
		View(mo, t, 410, 4056, gy, VectorAngle(4128 - 4056, -1244 - gy), "from the glass's west end, at the doorway");
		View(mo, t, 440, 4200, gy, VectorAngle(4128 - 4200, -1244 - gy), "from the glass's east end, at the doorway");
		View(mo, t, 470, 4128, AjarLoop.GI - 224, 90, "from the capsule's back");
		if (t == 495) { L.hold = false; Pose(mo, 4128, gy, 90); }
		if (t == 540) Pose(mo, nx + 60, ny, 0);           // into the room: RED goes to the true cell
		if (t == 541 && L.phase != AjarLoop.NIGHT) Info(String.Format("not out by tic 540: phase %d, capsule open %d", L.phase, L.capsuleOpen));
		View(mo, t, 550, nx + 60, ny, 0, "the night room from its west end, east at the mouth");
		View(mo, t, 580, nx + AjarLoop.NIGHT_LEN / 2, ny, 0, "from its middle");
		View(mo, t, 610, ex + 280, ny, 0, "close");
		View(mo, t, 640, ex + 160, ny - 56, 20, "160 from the mouth, at a slant");
		View(mo, t, 670, ex + 336, ny, 0, "exactly on the mouth's line");
		View(mo, t, 700, ex + 335.5, ny, 0, "half a unit before it");
		View(mo, t, 730, ex + 336, ny - 8, 25, "on the line, at a slant");
		View(mo, t, 760, 128, -1380, 270, "inside the true cell looking south at the wall he came through");
		View(mo, t, 790, 128, -1420, 90, "inside the true cell looking north, as MAP01 begins");
		if (t == 815) { red.Used(mo); F(101).Activate(mo); }
		View(mo, t, 820, 128, -1340, 90, "the last view through RED");
		View(mo, t, 850, 0, 320, 0, "0 into the hall");
		View(mo, t, 880, 96, 320, 0, "96 into the hall");
		if (t == 910) { Pose(mo, 96, 320, 0); Keys(WALKKEY); }
		if (L.phase == AjarLoop.ENDED && fwd) { Keys(); Info(String.Format("THE END at tic %d: %s", t, Where(mo))); }
		if (t == 950) Info(String.Format("shot at tic 960: 192 into the hall, THE END, phase %d, %s", L.phase, Where(mo)));
		if (t == 970) { Check("picturesEnded", L.phase == AjarLoop.ENDED && L.caption == "THE END", Where(mo)); Done("pictures"); }
	}

	// === MODE=6: the same view as MAP01's ============================================================================
	void SameView(PlayerPawn mo, int t)
	{
		if (t == 0)
		{
			// the true cell as he finds it: RED at RED_LEANS, frame 101 empty; he on MAP01's start spot
			L.phase = AjarLoop.NIGHT;
			if (red.frame) h.Unhang(red.frame);
			red.args[0] = AjarLoop.RED_FAR;
			L.Lean((AjarLoop.RED_X, AjarLoop.RED_Y));
			mo.SetOrigin((128, -1420, 0), false);
			mo.angle = 90;
			mo.vel = (0, 0, 0);
			mo.ClearInterpolation();
		}
		// as ajar.zs BorrowedRoomsScript at its t 35: Take(mo, 1), FindFrame(101).Activate(mo), Pose(mo, 128, -1340, 0, 90)
		if (t == 35) { h.Take(mo, 1); F(101).Activate(mo); h.Pose(mo, 128, -1340, 0, 90); }
		if (t == 36)
		{
			Info(String.Format("view: %s; %s; MAP01's company woken %d", Where(mo), DoorS(red), Map01Awake()));
			Check("sameViewHung", red.frame == F(101) && LinkedTo(101, AjarLoop.RED_FAR) && mo.pos.xy == (128, -1340) && Facing(mo, 90, 0.01), DoorS(red));
			Done("sameView");
		}
	}

	// === MODE=7: T1, the mouth onto brick, measured ==================================================================
	Vector3 was;
	double wasSpeed;
	int crossT, crossAt;
	Vector3 rocketLast;
	bool rocketBurst;
	// each crossing is measured as the first: the south piece open again (loop.zs shuts it once he is clear)
	void Reopen()
	{
		Line sl = Ln(AjarLoop.CELL_SOUTH);
		sl.flags &= ~(Line.ML_BLOCKING | Line.ML_BLOCKEVERYTHING | Line.ML_SOUNDBLOCK);
		L.southShut = false;
	}
	Actor dummy, imp;
	Actor rocket;
	void CrossOver(PlayerPawn mo, string name, double x, double y, double ang, int keys, int sidekeys = 0)
	{
		if (stT == 1) { Reopen(); Pose(mo, x, y, ang); Keys(keys, 0, sidekeys); crossT = 0; }
		if (!crossT && Region(mo) == "truecell")
		{
			crossT = stT;
			crossAt = level.maptime;
			Info(String.Format("%s: in the cell at tic %d: %s, speed %.2f (before: %.2f at (%.2f,%.2f))", name, stT, Where(mo), mo.vel.xy.Length(), wasSpeed, was.x, was.y));
		}
		if (!crossT) { was = mo.pos; wasSpeed = mo.vel.xy.Length(); }
		if (crossT && stT == crossT + 25)
		{
			Keys();
			// it goes on into the cell: not held at the wall
			Check(name, Region(mo) == "truecell" && mo.pos.y > -1500 + 16 + 20 && L.southShut && (Ln(AjarLoop.CELL_SOUTH).flags & Line.ML_BLOCKING),
				Where(mo) .. String.Format(" 25 tics after; the south piece shut %d tics after he came", L.southShutAt - crossAt));
			Go();
		}
		else if (!crossT && stT > 120) { Keys(); Check(name, false, "never crossed: " .. Where(mo)); Go(); }
	}
	void T1Mouth(PlayerPawn mo)
	{
		mo.player.cheats |= CF_GODMODE;
		// nx: where the night room's west end would be were it 320 long, so that every place keeps its way to the mouth
		double nx = AjarLoop.NX + AjarLoop.NIGHT_LEN - 320, ny = AjarLoop.NY + 128;
		switch (st)
		{
		case 0:
			if (stT == 1)
			{
				Map01Awake(true);
				L.phase = AjarLoop.NIGHT;      // the night room and the cell as he finds them: RED at RED_LEANS
				if (red.frame) h.Unhang(red.frame);
				red.args[0] = AjarLoop.RED_FAR;
				L.Lean((AjarLoop.RED_X, AjarLoop.RED_Y));
				Info(LineS(AjarLoop.NIGHT_MOUTH) .. "; " .. LineS(AjarLoop.CELL_SOUTH));
				Line s = Ln(AjarLoop.CELL_SOUTH), mth = Ln(AjarLoop.NIGHT_MOUTH);
				Info(String.Format("CELL_SOUTH (%.0f,%.0f)-(%.0f,%.0f) %s-sided; the mouth (%.0f,%.0f)-(%.0f,%.0f)", s.v1.p.x, s.v1.p.y, s.v2.p.x, s.v2.p.y,
					s.backsector ? "two" : "one", mth.v1.p.x, mth.v1.p.y, mth.v2.p.x, mth.v2.p.y));
				Go();
			}
			break;
		case 1: CrossOver(mo, "t1Walk", nx + 200, ny, 0, WALKKEY); break;
		case 2: CrossOver(mo, "t1Run", nx + 160, ny, 0, RUNKEY); break;
		case 3: CrossOver(mo, "t1WalkOffCentre", nx + 200, ny + 12, 0, WALKKEY); break;
		case 4: CrossOver(mo, "t1Slant30", nx + 240, ny - 55, 30, WALKKEY); break;
		case 5: CrossOver(mo, "t1RunSlant30", nx + 200, ny - 78, 30, RUNKEY); break;
		case 6: CrossOver(mo, "t1Backing", nx + 240, ny, 180, -WALKKEY); break;
		case 7: CrossOver(mo, "t1Slow", nx + 300, ny, 0, 0x800); break;
		case 8:     // posed exactly on the mouth's line: 35 tics standing; then a slow step east
			if (stT == 1) { Reopen(); Pose(mo, nx + 336, ny, 0); }
			if (stT == 36) { Info("t1OnTheLine after 35 tics standing: " .. Where(mo)); Keys(0x800); }
			if (stT == 60) { Keys(); Info("t1OnTheLine then a slow step east: " .. Where(mo)); Go(); }
			break;
		case 9:     // inside: into the wall, walking, running, at a slant, sideways along it
			if (stT == 1) { Pose(mo, 128, -1440, 270); Keys(WALKKEY); }
			if (stT == 30) { Check("t1WallWalk", Region(mo) == "truecell" && mo.pos.y >= -1484.01, Where(mo)); Pose(mo, 128, -1440, 270); Keys(RUNKEY); }
			if (stT == 60) { Check("t1WallRun", Region(mo) == "truecell" && mo.pos.y >= -1484.01, Where(mo)); Pose(mo, 96, -1440, 250); Keys(WALKKEY); }
			if (stT == 90) { Check("t1WallSlant", Region(mo) == "truecell" && mo.pos.y >= -1484.01, Where(mo)); Pose(mo, 40, -1482, 0); Keys(0, 0, 0x1800); }
			if (stT == 140) { Keys(); Check("t1WallAlong", Region(mo) == "truecell" && mo.pos.y >= -1484.01, Where(mo)); Go(); }
			break;
		case 10:    // shots from inside south: a bullet's trace, a rocket
			if (stT == 1)
			{
				Pose(mo, 128, -1440, 270);
				FLineTraceData d;
				mo.LineTrace(270, 512, 0, 0, 32, 0, 0, d);
				Check("t1ShotFromInsideHitsBrick", d.HitType == TRACE_HitWall && d.HitLine && d.HitLine.GetID(0) == AjarLoop.CELL_SOUTH && d.NumPortals == 0,
					String.Format("hit %d, line %d, portals %d, at (%.1f,%.1f)", d.HitType, d.HitLine ? d.HitLine.GetID(0) : 0, d.NumPortals, d.HitLocation.x, d.HitLocation.y));
				rocket = mo.SpawnPlayerMissile("Rocket", 270);
			}
			if (rocket)
			{
				rocketLast = rocket.pos;
				if (rocket.InStateSequence(rocket.CurState, rocket.FindState("Death"))) rocketBurst = true;
			}
			if (stT == 30)
			{
				Check("t1RocketFromInsideBurstsOnTheWall", rocketBurst && rocketLast.y > -1510 && rocketLast.y < -1470 && AjarLoop.InTrueCell(rocketLast.xy),
					String.Format("burst %d, last at (%.1f,%.1f)", rocketBurst, rocketLast.x, rocketLast.y));
				Go();
			}
			break;
		case 11:    // a shot from the night room through the mouth, at a dummy in the cell
			if (stT == 1)
			{
				dummy = Actor.Spawn("LoopDummy", (128, -1300, 0));
				Pose(mo, nx + 200, ny, 0);
				FLineTraceData d;
				mo.LineTrace(0, 4096, 0, 0, 32, 0, 0, d);
				Info(String.Format("t1 a trace east from the night room: hit %d, portals %d, at (%.1f,%.1f), thing %s", d.HitType, d.NumPortals, d.HitLocation.x, d.HitLocation.y,
					d.HitActor ? d.HitActor.GetClassName() : 'none'));
				mo.LineAttack(0, 4096, 0, 10, 'Hitscan', "BulletPuff");
			}
			if (stT == 3)
			{
				Check("t1ShotThroughTheMouthHitsTheCell", dummy && dummy.health < 1000, dummy ? String.Format("dummy health %d", dummy.health) : "no dummy");
				Info(String.Format("MAP01's company woken by the shot: %d of %d", Map01Awake(), map01Count));
				if (dummy) dummy.Destroy();
				Go();
			}
			break;
		case 12:    // a monster's sight: an imp in the night room facing the mouth, he in the cell in plain view through it
			if (stT == 1)
			{
				Pose(mo, 128, -1380, 270);
				imp = Actor.Spawn("DoomImp", (nx + 240, ny, 0));
				imp.angle = 0;
			}
			if (stT == 70)
			{
				Check("t1NoSightFromNightRoomIntoCell", !imp.CheckSight(mo, SF_IGNOREVISIBILITY) && !imp.target,
					String.Format("sight %d, target %s", imp.CheckSight(mo, SF_IGNOREVISIBILITY), imp.target ? "the player" : "none"));
				imp.Destroy();
				imp = Actor.Spawn("DoomImp", (128, -1440, 0));      // and an imp in the cell facing the wall, he in the night room facing it
				imp.angle = 270;
				Pose(mo, nx + 200, ny, 0);
			}
			if (stT == 140)
			{
				Check("t1NoSightFromCellIntoNightRoom", !imp.CheckSight(mo, SF_IGNOREVISIBILITY) && !imp.target,
					String.Format("sight %d, target %s", imp.CheckSight(mo, SF_IGNOREVISIBILITY), imp.target ? "the player" : "none"));
				Go();
			}
			break;
		case 13:    // sound: a shot's alarm in the night room: does the imp in the cell (and MAP01's company) hear it?
			if (stT == 1) { Pose(mo, nx + 200, ny, 0); mo.SoundAlert(mo); }
			if (stT == 20)
			{
				Info(String.Format("t1 sound from the night room: the imp in the cell %s; MAP01's company woken %d of %d", imp.target ? "heard it" : "did not hear it", Map01Awake(), map01Count));
				imp.Destroy();
				imp = Actor.Spawn("DoomImp", (nx + 240, ny, 0));
				imp.angle = 180;
				Pose(mo, 128, -1440, 90);
				mo.SoundAlert(mo);
			}
			if (stT == 40)
			{
				Info(String.Format("t1 sound from the cell: the imp in the night room %s", imp.target ? "heard it" : "did not hear it"));
				imp.Destroy();
				Go();
			}
			break;
		case 14:    // a monster walked through the mouth (TryMove, 8 a step), then back south into the wall
			if (stT == 1) { Pose(mo, 6100, -2340, 0); mo.player.cheats |= CF_NOTARGET; imp = Actor.Spawn("DoomImp", (nx + 280, ny, 0)); imp.angle = 0; }
			if (stT == 1) Reopen();
			if (stT >= 2 && stT < 30) imp.TryMove(imp.pos.xy + Actor.AngleToVector(imp.angle, 8), false);
			if (stT == 30)
			{
				Check("t1ImpThroughTheMouthAndOn", Region(imp) == "truecell" && Facing(imp, 90, 0.5) && imp.pos.y > -1500 + 20 + 20, Where(imp));
				imp.angle = 270;
				L.ShutSouth();      // as it is shut once he is clear (only he comes this way in play)
			}
			if (stT > 30 && stT < 50) imp.TryMove(imp.pos.xy + Actor.AngleToVector(imp.angle, 8), false);
			if (stT == 50) { Check("t1ImpNoWayBack", Region(imp) == "truecell" && imp.pos.y >= -1500 + 19.9, Where(imp)); imp.Destroy(); Done("mouth"); Go(); }
			break;
		}
	}
}
