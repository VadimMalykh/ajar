// MAP09's fuse store and stores counter, their own test (tools/map_hinges9.py; map09.zs; PLAN.md, "MAP09: the hatch
// door in the fuse store"):  MAP=MAP09 MODE=4 tools/smoke.sh <dir>   (tools/smoke_MAP09_4.cfg; TIMEOUT 600)
//   views first (one screenshot at 50 + 70 n, n 0..7; two more at END_VIEWS + 50 and + 120), then by real USE presses,
//   real walks and real shots (PlayerPawn.FireWeapon) unless said: the HATCH door leaning in the counter, key 3 and two
//   imps in the store, the gate shut, neither 110 nor 216 in the Stray pool; from the battery room through the pane:
//   a pistol shot, a rocket at the pane and a rocket at the wall beside it leave the bolt as it is (the blasts come to
//   it and are let go), and the imps, awake, throw at the pane and nothing comes through; the squeeze refuses RED in
//   and the HATCH door out, and lets empty hands in; the HATCH door taken (its words) and hung in 110 (its words, both
//   recesses raised, sealed for the pool); neither the player nor an imp passes the hatch; the imps throw through the
//   hatch at the player (buddha) and are killed through it with the shotgun; the bolt shot through the hatch with the
//   pistol opens the gate; out with empty hands, through the gate on foot to key 3, and key 3's ambush comes; nine Stray
//   doors hung in the battery room's frame 105 with the HATCH door hanging nowhere: none opens onto the store.
//   (The bolt stands on the line through the hatch: during the fight it is made unshootable, or a pellet that missed
//   an imp would open the gate before the pistol's shot that is checked. In play it may.)
// Scaffolding: god mode and no target but where the monsters are to see the player; every monster but the store's two
// imps, the thief and the lodger taken away at the start; the rocket launcher, the shotgun and their ammunition given;
// the player posed (Pose) from one test to the next (and from the counter to the battery room); doors put into the hand,
// leant or hung by script where the taking is not what is tested.

class FuseStoreTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const FRAME = 110;
	const FAR = 216;
	const BATTERY_FRAME = 105;
	const PIT = -128;
	const NVIEWS = 8;
	const TESTS_AT = 600;          // where the tests begin, after the views
	const END_VIEWS = 5200;        // and the last two views, after the tests
	int tic, cur, tt, checks, fails;
	AjarHandler h;
	AjarDoor hatch, red, stray;
	AjarTarget bolt;
	Array<Actor> imps, made, missiles, puffs;
	int deafAtStart;
	Array<int> drawn;
	string summary;
	bool doneTests;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 4 && level.mapname ~== "MAP09"; }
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
	double Past(int id, Vector2 p) { return -((p - Mouth(id)) dot Inward(id)); }
	static bool InCounter(Vector2 p) { return AjarHandler.InCounter(p); }
	static bool InStore(Vector2 p) { return AjarHandler.InFuseStore(p); }
	static bool InBattery(Vector2 p) { return p.x > 864 && p.x < 1504 && p.y > 480 && p.y < 928; }
	static string RegionAt(Vector2 p)
	{
		if (InCounter(p)) return "counter";
		if (InStore(p)) return "store";
		if (InBattery(p)) return "battery";
		if (p.x >= 1504 && p.x <= 1520 && p.y >= 752 && p.y <= 896) return "wall";
		if (p.x > -768 && p.x < 768 && p.y > -288 && p.y < 224) return "switchroom";
		return "?";
	}
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) facing %.1f", RegionAt(a.pos.xy), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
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
	void PoseAt(Actor mo, int id, double k) { Vector2 p = Off(id, k); Pose(mo, p.x, p.y, InAngle(id) + 180); }
	double AngleTo(Actor mo, double x, double y) { return VectorAngle(x - mo.pos.x, y - mo.pos.y); }
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id, string mid) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination() && TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)) ~== mid; }
	string Line_(int id)
	{
		Line l = L(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: portal to %d, %s, mid %s", id, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open",
			TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
	}
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	string PoolS()
	{
		Array<int> ids;
		h.StrayPool(ids);
		string s = "pool:";
		for (int i = 0; i < ids.Size(); i++) s = s .. String.Format(" %d%s", ids[i], h.StrayUsed(ids[i]) ? "(used)" : "");
		return s;
	}
	bool PoolSealed() { Array<int> ids; h.StrayPool(ids); return ids.Size() > 0 && ids.Find(FAR) == ids.Size() && ids.Find(FRAME) == ids.Size(); }
	// the recess in front of portal line id, raised (its room's floor + SILL / + TOP) or flat
	double Base(int id) { return id == FAR ? PIT : 0; }
	bool RaisedAt(int id) { Sector r = L(id).frontsector; return abs(r.CenterFloor() - Base(id) - AjarHatch.SILL) < 0.01 && abs(r.CenterCeiling() - Base(id) - AjarHatch.TOP) < 0.01; }
	bool FlatAt(int id) { Sector r = L(id).frontsector; return abs(r.CenterFloor() - Base(id)) < 0.01 && abs(r.CenterCeiling() - Base(id) - 96) < 0.01; }
	string RecS(int id) { Sector r = L(id).frontsector; return String.Format("%d: floor %.0f ceiling %.0f", id, r.CenterFloor(), r.CenterCeiling()); }
	bool HungRaised() { return hatch.frame == F(FRAME) && LinkedTo(FRAME, FAR) && LinkedTo(FAR, FRAME) && RaisedAt(FRAME) && RaisedAt(FAR) && AjarHatch.Raised(hatch); }
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: args %d %d, frame %d, carried %d (hand %d), at (%.0f,%.0f)", d.Label(), d.args[0], d.args[1],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.pos.x, d.pos.y);
	}
	double Gap() { return h.FuseGateGap(); }
	int Alive() { int n = 0; for (int i = 0; i < imps.Size(); i++) if (imps[i] && imps[i].health > 0) n++; return n; }
	bool IsImp(Actor a) { return a && imps.Find(a) < imps.Size(); }
	string ImpsS()
	{
		string s = String.Format("%d alive", Alive());
		for (int i = 0; i < imps.Size(); i++) if (imps[i]) s = s .. String.Format("; imp %d %s, target %s, eye %d", imps[i].health, Where(imps[i]),
			imps[i].target ? imps[i].target.GetClassName() : 'none', imps[i].FindInventory("AjarHatchEye") && AjarHatchEye(imps[i].FindInventory("AjarHatchEye")).on);
		return s;
	}

	// --- the player's controls (as the hatch door lab's tests) --------------------------------------------------------
	int fwd, sideKey;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0, int s = 0) { fwd = f; btn = b; sideKey = s; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; fwd = 0; sideKey = 0; mo.vel.xy = (0, 0); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = d.Length() < 32 ? 0x800 : WALKKEY; }
		}
		if (!(fwd || btn || sideKey)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = sideKey;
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
	void UseAt(Actor mo, int id, double k = 48) { PoseAt(mo, id, k); PressUse(mo); }
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (h.carried) Info("Carry: " .. h.carried.Label() .. " was in the hand");
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void Lean(AjarDoor d, double x, double y, double ang = 90)
	{
		if (d.frame) h.Unhang(d.frame);
		if (h.carried == d) h.carried = null;
		d.carried = false;
		d.SetOrigin((x, y, FloorAt((x, y))), false);
		d.angle = ang;
		d.Show();
	}
	// a real shot: the weapon in hand fired through its own states (as the fire key does), when it is ready
	int shots;
	bool Fire(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp || !pp.player.ReadyWeapon || !(pp.player.WeaponState & WF_WEAPONREADY)) return false;
		pp.FireWeapon(null);
		shots++;
		return true;
	}
	string WeaponS() { return players[consoleplayer].ReadyWeapon ? String.Format("%s", players[consoleplayer].ReadyWeapon.GetClassName()) : "none"; }
	Actor Make(class<Actor> cls, double x, double y, double ang = 0)
	{
		Actor a = Actor.Spawn(cls, (x, y, FloorAt((x, y))));
		if (!a) return null;
		a.angle = ang;
		made.Push(a);
		return a;
	}
	void ClearMade()
	{
		for (int i = 0; i < made.Size(); i++) if (made[i]) { made[i].ClearCounters(); made[i].Destroy(); }
		made.Clear();
	}
	void Hold(Actor a, double x, double y, double ang)
	{
		if (!a || a.health <= 0) return;
		a.SetOrigin((x, y, FloorAt((x, y))), false);
		a.angle = ang;
		a.vel = (0, 0, 0);
		a.tics = -1;
	}
	void Wake(Actor a) { if (a && a.health > 0 && a.tics < 0) a.tics = 1; }
	void Buddha(Actor mo, bool on)
	{
		if (on) { mo.player.cheats &= ~(CF_NOTARGET | CF_GODMODE); mo.player.cheats |= CF_BUDDHA; }
		else { mo.player.cheats &= ~CF_BUDDHA; mo.player.cheats |= CF_GODMODE | CF_NOTARGET; }
		mo.health = mo.player.health = 100;
	}

	// --- what happens (missiles, puffs, what hurt the player, ambushers) ------------------------------------------------
	Array<string> hurtBy;
	int fatsos, demons;
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !e.Thing) return;
		let t = e.Thing;
		if (t.bMissile) missiles.Push(t);
		if (t is "BulletPuff" || t is "Blood") puffs.Push(t);
	}
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !e.Thing || !e.Thing.player) return;
		hurtBy.Push(String.Format("%s/%s", e.DamageSource ? e.DamageSource.GetClassName() : 'none', e.Inflictor ? e.Inflictor.GetClassName() : 'none'));
	}
	int HurtByImps() { int n = 0; for (int i = 0; i < hurtBy.Size(); i++) if (hurtBy[i].Left(7) == "DoomImp") n++; return n; }
	// each tic: where the imps' balls and the player's missiles are (thrown, and seen in `there`)
	int ballsThrown, ballsThere, rockets;
	Array<Actor> thrown, cameThere, fired;
	double rocketFarX;
	string there;
	void Watch(Actor mo)
	{
		for (int i = 0; i < missiles.Size(); i++)
		{
			Actor m = missiles[i];
			if (!m || !m.bMissile) continue;
			if (IsImp(m.target))
			{
				if (thrown.Find(m) == thrown.Size()) { thrown.Push(m); ballsThrown++; }
				if (there != "" && RegionAt(m.pos.xy) == there && cameThere.Find(m) == cameThere.Size()) { cameThere.Push(m); ballsThere++; }
			}
			else if (m.target == mo)
			{
				if (fired.Find(m) == fired.Size()) { fired.Push(m); rockets++; }
				if (m.pos.x > rocketFarX) rocketFarX = m.pos.x;
			}
		}
	}
	void Count(string where) { there = where; ballsThrown = ballsThere = 0; rockets = 0; rocketFarX = -1e9; hurtBy.Clear(); puffs.Clear(); }
	string PuffsS()
	{
		string s = "puffs and blood:";
		for (int i = 0; i < puffs.Size(); i++) if (puffs[i]) s = s .. String.Format(" %s (%.0f,%.0f,%.0f)", puffs[i].GetClassName(), puffs[i].pos.x, puffs[i].pos.y, puffs[i].pos.z);
		return s;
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
			hatch = h.HatchDoor();
			bolt = h.FuseBolt();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (d.args[1] == 1) red = d;
			int gone = 0;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.bIsMonster || a.health <= 0 || a is "AjarThief" || a is "AjarLodger") continue;
				if (InStore(a.pos.xy)) { imps.Push(a); if (a.bAmbush) deafAtStart++; continue; }
				a.ClearCounters();
				a.Destroy();
				gone++;
			}
			mo.GiveInventory("Shotgun", 1);
			mo.GiveInventory("Shell", 50);
			mo.GiveInventory("RocketLauncher", 1);
			mo.GiveInventory("RocketAmmo", 20);
			mo.A_SelectWeapon("Pistol");
			Info(String.Format("start %s; %s; %s; %d monsters taken away; %s", Where(mo), DoorS(hatch), DoorS(red), gone, ImpsS()));
		}
		Watch(mo);
		if (tic < TESTS_AT) Views(mo);
		cur = TESTS_AT;
		if (!doneTests) Tests(mo);
		if (tic >= END_VIEWS) EndViews(mo);
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (Testing() && tic && summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
	}

	// === views (posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ==================================
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f", n, what, x, y, ang)); }
		if (tic == 45 + 70 * n) Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; hand " .. (h.carried ? h.carried.Label() : "-"));
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void Views(Actor mo)
	{
		// the imps held where the views show them
		if (tic == 2) { if (imps.Size() > 0) Hold(imps[0], 1600, 784, 180); if (imps.Size() > 1) Hold(imps[1], 1664, 864, 180); }
		View(mo, 0, 608, -150, 270, "the counter's hole in the switchroom's south wall");
		View(mo, 1, 640, -320, 230, "in the stores counter: the HATCH door leaning beside frame 110, the counter");
		View(mo, 2, 1440, 760, 21, "the fuse store through the pane, from the battery room: the imps, key 3, the bolt, the far side shut");
		if (Set(3)) { h.Hang(hatch, F(FRAME)); Check("viewHung", HungRaised(), RecS(FRAME) .. "; " .. RecS(FAR)); }
		View(mo, 3, 1440, 760, 21, "the same, the HATCH door hung in 110 (by script): the far side's hatch");
		// (for the views through the hatch the imps stand aside, so that the bolt is seen)
		if (Set(4)) { if (imps.Size() > 0) Hold(imps[0], 1590, 760, 0); if (imps.Size() > 1) Hold(imps[1], 1650, 872, 0); }
		View(mo, 4, 640, -400, 180, "the fuse store through the hatch, from the counter at 96: the bolt straight ahead");
		View(mo, 5, 584, -385, 195, "the fuse store through the hatch, close, a little aslant: the gate");
		View(mo, 6, 1680, 840, 180, "inside the fuse store: the bolt, the gate shut, the pane, the battery room beyond");
		View(mo, 7, 1300, 700, 31, "the battery room's east wall: the gate and the pane");
		if (Set(NVIEWS))
		{
			Lean(hatch, 568, -480, 0);
			if (imps.Size() > 0) Hold(imps[0], 1600, 784, 180);
			if (imps.Size() > 1) Hold(imps[1], 1664, 864, 180);
			Check("viewsDone", !hatch.frame && FlatAt(FRAME) && FlatAt(FAR) && Walled(FAR, "AJDR16"), RecS(FAR) .. "; " .. Line_(FAR));
		}
	}
	void EndViews(Actor mo)
	{
		if (tic == END_VIEWS + 20) { Pose(mo, 1300, 700, 31); Info("end view 1: the battery room's east wall, the gate open"); }
		if (tic == END_VIEWS + 90) { Pose(mo, 1460, 864, 0); Info("end view 2: through the open gate into the fuse store"); }
	}

	// === the tests (fixed lengths, so that the end views come when the cfg takes them) ================================
	Vector2 runFrom;
	bool crossedOver, took;
	int crossed;
	Actor mon;
	double blastsBefore;
	void Tests(Actor mo)
	{
		// --- the level as built ---
		if (At())
		{
			let ki = ThinkerIterator.Create("AjarKey3");
			Actor key = Actor(ki.Next());
			Check("hatchLeansInTheCounter", hatch && !hatch.frame && !hatch.carried && InCounter(hatch.pos.xy) && hatch.args[0] == FAR && hatch.Label() == "HATCH", DoorS(hatch));
			Check("key3InTheFuseStore", key && InStore(key.pos.xy), key ? Where(key) : "no key 3");
			Check("frame110Empty", F(FRAME) && !F(FRAME).door);
			Check("gateShutBoltThere", Gap() < 1 && bolt && !bolt.done && bolt.args[3] == 1 && InStore(bolt.pos.xy), String.Format("gap %.0f", Gap()));
			Check("twoImpsInTheStore", imps.Size() == 2 && Alive() == 2 && InStore(imps[0].pos.xy) && InStore(imps[1].pos.xy) && deafAtStart == 2, String.Format("deaf at the start %d; ", deafAtStart) .. ImpsS());
			Check("farSideShut", Walled(FAR, "AJDR16") && FlatAt(FAR), Line_(FAR) .. "; " .. RecS(FAR));
			Check("sealedWhileLeaning", PoolSealed() && h.SealedPlace(FRAME) && h.SealedPlace(FAR) && !h.SealedPlace(BATTERY_FRAME), PoolS());
		}
		// --- from the battery room, through the pane (the imps held) ---
		// a pistol shot at the bolt
		if (At()) { Pose(mo, 1440, 760, 0); mo.angle = AngleTo(mo, 1536, 820); mo.A_SelectWeapon("Pistol"); Count(""); }
		if (Seg(70)) { if (tt == 0) took = false; if (tt >= 35 && !took) took = Fire(mo); }
		if (Seg(20) && tt == 19)
		{
			FLineTraceData td;
			mo.LineTrace(mo.angle, 400, 0, 0, 36, 0, 0, td);
			Check("paneStopsAPistolShot", took && bolt && !bolt.done && Alive() == 2 && imps[0].health == imps[0].SpawnHealth() && imps[1].health == imps[1].SpawnHealth(),
				String.Format("fired %d, weapon %s; a trace along the shot ends at (%.0f,%.0f,%.0f), type %d; ", took, WeaponS(), td.HitLocation.x, td.HitLocation.y, td.HitLocation.z, td.HitType) .. PuffsS() .. "; " .. ImpsS());
		}
		// a rocket at the pane, straight at the bolt: the pane stops it, its blast comes to the bolt and is let go
		if (At()) { Pose(mo, 1440, 760, 0); mo.angle = AngleTo(mo, 1536, 820); mo.A_SelectWeapon("RocketLauncher"); Count(""); blastsBefore = bolt ? bolt.blasts : 0; }
		if (Seg(50)) { if (tt == 0) took = false; if (tt >= 30 && !took) took = Fire(mo); }
		if (Seg(40) && tt == 39)
		{
			Check("paneStopsARocket", took && rockets > 0 && rocketFarX < 1521 && bolt && !bolt.done, String.Format("rockets %d, the furthest east %.0f", rockets, rocketFarX));
			Check("rocketBlastAtThePaneIsNoHit", bolt && !bolt.done && bolt.blasts > blastsBefore, String.Format("blasts let go %d", bolt ? bolt.blasts - blastsBefore : -1));
		}
		// a rocket at the wall just south of the pane: its blast comes to the bolt through the pane, and is let go
		if (At()) { Pose(mo, 1440, 700, 0); mo.angle = AngleTo(mo, 1504, 744); Count(""); blastsBefore = bolt ? bolt.blasts : 0; }
		if (Seg(30)) { if (tt == 0) took = false; if (tt >= 10 && !took) took = Fire(mo); }
		if (Seg(40) && tt == 39)
			Check("rocketBlastBesideThePaneIsNoHit", took && rockets > 0 && bolt && !bolt.done && bolt.blasts > blastsBefore,
				String.Format("rockets %d, the furthest east %.0f, blasts let go %d", rockets, rocketFarX, bolt ? bolt.blasts - blastsBefore : -1));
		// the imps let go, the player before the pane (buddha): they wake on sight and throw, and nothing comes through
		if (At())
		{
			mo.A_SelectWeapon("Pistol");
			Pose(mo, 1440, 784, 0);
			Buddha(mo, true);
			for (int i = 0; i < imps.Size(); i++) Wake(imps[i]);
			Count("battery");
		}
		if (Seg(300))
		{
			mo.angle = 0;
			if (tt % 100 == 0) Info(String.Format("at the pane %d: ", tt) .. ImpsS());
			if (tt == 299)
			{
				bool woke = imps.Size() == 2 && imps[0].target && imps[1].target;
				Check("impsWakeOnSightThroughThePane", woke, ImpsS());
				Check("impBallsStopAtThePane", ballsThrown > 0 && ballsThere == 0 && HurtByImps() == 0 && Alive() == 2 && InStore(imps[0].pos.xy) && InStore(imps[1].pos.xy),
					String.Format("balls thrown %d, in the battery room %d, hurt by imps %d; ", ballsThrown, ballsThere, HurtByImps()) .. ImpsS());
				Check("boltNotSetOffByImps", bolt && !bolt.done);
				Buddha(mo, false);
			}
		}
		// --- the squeeze: RED refused in; empty hands let in; the HATCH door taken by USE and refused out ---
		if (At()) { Carry(red); Pose(mo, 608, -232, 270); Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); mo.vel = (0, 0, 0); Check("squeezeRefusesRedIn", mo.pos.y >= -272.5 && h.carried == red, Where(mo) .. "; " .. SaidNow()); }
		if (At()) { Lean(red, -364, -324, 0); Pose(mo, 608, -232, 270); Keys(WALKKEY); }
		if (Seg(30) && tt == 29) { Keys(); mo.vel = (0, 0, 0); Check("squeezeLetsEmptyHandsIn", InCounter(mo.pos.xy) && !h.carried, Where(mo)); }
		if (At()) { Pose(mo, 604, -480, 180); PressUse(mo); }
		if (Seg(5) && tt == 4)
			Check("hatchTakenSaysFirst", h.carried == hatch && h.said == AjarHatch.FIRST && hatch.Label() == "HATCH" && PoolSealed(), SaidNow() .. "; " .. PoolS());
		Seg(70);                                        // (the squeeze says so once in three seconds)
		if (At()) { Pose(mo, 608, -360, 90); Keys(WALKKEY); }
		if (Seg(40) && tt == 39)
		{
			Keys();
			mo.vel = (0, 0, 0);
			Check("squeezeRefusesHatchOut", mo.pos.y <= -303.5 && h.carried == hatch, Where(mo) .. "; " .. SaidNow());
		}
		// --- hung in 110 by a real USE ---
		if (At()) UseAt(mo, FRAME);
		if (Seg(3) && tt == 2)
		{
			Check("hatchHungIn110", HungRaised() && !h.carried && h.said == AjarHatch.HUNG, SaidNow() .. "; " .. Line_(FRAME) .. "; " .. Line_(FAR) .. "; " .. RecS(FRAME) .. "; " .. RecS(FAR));
			Check("sealedWhileHung", PoolSealed(), PoolS());
		}
		// --- nobody passes the hatch: the player runs at it; an imp in the store is stepped at it ---
		if (At()) { PoseAt(mo, FRAME, 88); runFrom = mo.pos.xy; crossedOver = false; Keys(RUNKEY); }
		if (Seg(60))
		{
			if (!InCounter(mo.pos.xy) || (mo.pos.xy - runFrom).Length() > 200) crossedOver = true;
			if (tt == 59) { Keys(); mo.vel = (0, 0, 0); Check("playerDoesNotPassTheHatch", !crossedOver && InCounter(mo.pos.xy) && -Past(FRAME, mo.pos.xy) > 16, Where(mo)); }
		}
		if (At())
		{
			Vector2 p = Off(FAR, 40);
			mon = Make("DoomImp", p.x, p.y, InAngle(FAR) + 180);
			if (mon) { let si = mon.FindInventory("AjarSense"); if (si) si.Destroy(); mon.target = null; mon.tics = -1; }
			crossed = 0;
		}
		if (Seg(24))
		{
			if (mon)
			{
				Vector2 before = mon.pos.xy;
				mon.TryMove(before + Actor.AngleToVector(mon.angle, 8), 0);
				mon.vel = (0, 0, 0);
				if ((mon.pos.xy - before).Length() > 20) crossed++;
			}
			if (tt == 23)
			{
				Check("impDoesNotPassTheHatch", mon && crossed == 0 && InStore(mon.pos.xy) && -Past(FAR, mon.pos.xy) > 16, String.Format("%s, crossings %d", Where(mon), crossed));
				ClearMade();
			}
		}
		// --- the imps throw through the hatch at the player (buddha) ---
		if (At()) { PoseAt(mo, FRAME, 88); Buddha(mo, true); Count("counter"); for (int i = 0; i < imps.Size(); i++) Wake(imps[i]); }
		if (Seg(350))
		{
			mo.angle = InAngle(FRAME) + 180;
			if (tt % 70 == 0) Info(String.Format("at the hatch %d: ", tt) .. ImpsS());
			if (tt == 349)
			{
				string s = "";
				for (int i = 0; i < hurtBy.Size(); i++) s = s .. " " .. hurtBy[i];
				Check("impsThrowThroughTheHatch", (ballsThere > 0 || HurtByImps() > 0) && InCounter(mo.pos.xy) && Alive() == 2 && InStore(imps[0].pos.xy) && InStore(imps[1].pos.xy),
					String.Format("balls thrown %d, out in the counter %d, hurt by:%s; ", ballsThrown, ballsThere, s) .. ImpsS());
			}
		}
		// --- killed through the hatch with the shotgun: aim at whichever is seen through it, fire ---
		// (the bolt stands on the line through the hatch: a pellet that misses an imp sets it off, as it would in play;
		// it is made unshootable for the fight, so that the pistol's shot after it is what is checked)
		if (At()) { mo.A_SelectWeapon("Shotgun"); shots = 0; if (bolt) bolt.bShootable = false; }
		if (Seg(1050))
		{
			Actor best;
			double bd = 1e9;
			Line a = L(FRAME), b = L(FAR);
			for (int i = 0; i < imps.Size(); i++)
			{
				Actor m = imps[i];
				if (!m || m.health <= 0) continue;
				Vector2 img = AjarSight.ImageThrough(a, b, m.pos.xy);
				double ang;
				if (!AjarSight.ClearTo(mo, a, img, 2, ang)) continue;
				double dd = (img - mo.pos.xy).Length();
				if (dd < bd) { bd = dd; best = m; }
			}
			if (best && Alive())
			{
				Vector2 img = AjarSight.ImageThrough(a, b, best.pos.xy);
				mo.angle = VectorAngle(img.x - mo.pos.x, img.y - mo.pos.y);
				Fire(mo);
			}
			else mo.angle = InAngle(FRAME) + 180;
			if (tt % 140 == 0) Info(String.Format("fight %d: %d shots, ", tt, shots) .. ImpsS());
			if (tt == 1049)
			{
				Check("impsKilledThroughTheHatch", !Alive() && InCounter(mo.pos.xy) && HungRaised(), String.Format("%d shots; ", shots) .. ImpsS());
				Buddha(mo, false);
			}
		}
		// --- the bolt, shot through the hatch with the pistol: the gate opens ---
		if (At()) { if (bolt) bolt.bShootable = true; mo.A_SelectWeapon("Pistol"); PoseAt(mo, FRAME, 64); Check("boltStillThere", bolt && !bolt.done && Gap() < 1, String.Format("gap %.0f", Gap())); }
		Seg(30);
		if (Seg(40)) { if (tt == 0) took = false; if (!took) took = Fire(mo); }
		if (Seg(60) && tt == 59) Check("boltShotThroughTheHatch", took && bolt && bolt.done && Gap() > 100, String.Format("gap %.0f, weapon %s", Gap(), WeaponS()));
		// --- out with empty hands, through the gate on foot: key 3, and its ambush ---
		if (At()) { Pose(mo, 608, -400, 90); WalkTo(608, -320); }
		if (Seg(40) && tt == 39) WalkTo(608, -240);
		if (Seg(40) && tt == 39) Check("outOfTheCounterEmptyHanded", mo.pos.y > -288 && !h.carried && HungRaised(), Where(mo));
		if (At()) { Pose(mo, 1400, 864, 0); WalkTo(1560, 864); fatsos = h.ambushShown[3]; }
		if (Seg(60) && tt == 59) { Check("throughTheGateOnFoot", InStore(mo.pos.xy), Where(mo)); WalkTo(1616, 860); }
		if (Seg(40) && tt == 39) Check("key3TakenInTheStore", h.Has(mo, 3) && InStore(mo.pos.xy), Where(mo));
		if (Seg(280) && tt == 279)
		{
			// (the autotest takes each ambusher away as it comes, AjarHandler.AmbushTick: counted as they come)
			Check("key3AmbushComes", fatsos == 0 && h.ambushShown[3] == 3, String.Format("key 3's ambushers before %d, after %d (a mancubus, two demons)", fatsos, h.ambushShown[3]));
		}
		// --- Stray doors in the battery room's frame, the HATCH door hanging nowhere: none opens onto the store ---
		if (At())
		{
			Lean(hatch, 568, -480, 0);
			Check("hatchLeansAgainSealed", !hatch.frame && PoolSealed() && Walled(FAR, "AJDR16"), PoolS() .. "; " .. Line_(FAR));
		}
		for (int k = 0; k < 9; k++)
		{
			if (At())
			{
				stray = AjarDoor(Actor.Spawn("AjarDoor", (1132, 800, PIT)));
				stray.args[1] = AjarDoor.STRAY;
				Carry(stray);
				UseAt(mo, BATTERY_FRAME);
			}
			if (At())
			{
				int to = stray && stray.frame ? stray.args[0] : -1;
				drawn.Push(to);
				Info(String.Format("Stray door %d in 105: onto %d; %s", k + 1, to, PoolS()));
			}
			Seg(185);
		}
		if (At())
		{
			string s = "";
			bool onto = false, none = false;
			for (int i = 0; i < drawn.Size(); i++) { s = s .. String.Format(" %d", drawn[i]); if (drawn[i] == FAR || drawn[i] == FRAME) onto = true; if (drawn[i] < 0) none = true; }
			Check("strayNeverOntoTheStore", drawn.Size() == 9 && !onto && !none && Walled(FAR, "AJDR16"), "drawn:" .. s);
		}
		if (At())
		{
			Done("fuseStore");
			doneTests = true;
			if (cur > END_VIEWS) Check("testsEndBeforeTheEndViews", false, String.Format("they end at %d", cur));
		}
	}
}
