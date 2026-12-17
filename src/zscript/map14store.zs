// MAP14's fitters' store with the Flip, the classic package's (tools/map_parts.py level14; PLAN.md, "MAP14: the
// fitters' store with the Flip, as built"). The store, Doom II MAP10's, south of the canteen at MAP10's (x, y) + (-832,
// -3264); the way in a squeeze in the canteen's west wall, a corridor of ours to id's doorway 1.
//   MAP=MAP14 MODE=n tools/smoke.sh, with the classic package (CLASSIC=...)
//   1  (map14.zs, the level's walk): in the classic package it fetches key 3 by the store (Errand below, between the
//      way down the gap to the canteen and the car to the top): the straight way, YELLOW, the lever, PINK, key 3
//   3  the store by real USE presses and real walks: the safe door shut with key 2 alone; RED taken and the squeeze
//      refusing it, RED hung in 101; in by the squeeze with empty hands; along the corridor; the Flip taken; the wrong
//      order first: hung (YELLOW), taken down, hung again (PINK), through it: the cage shut, the key out of reach, back;
//      taken down, hung (YELLOW, the third hang), through it, the lever: the gate up and staying up; back; taken down,
//      hung (PINK), through it, key 3; key 3's ambush, every member (in the store, and in the canteen outside the
//      squeeze); back along the corridor and out by the squeeze; the safe door open with 2 and 3
//   4  save and load between the two hangs (tools/smoke_MAP14_4.cfg, as the flip lab's MODE 3): hung onto YELLOW and
//      the lever thrown, saved; hung again (PINK), loaded: YELLOW hung and the gate up; hung again, onto PINK, walked
//   5  views (tools/smoke_MAP14_5.cfg: posed at 20 + 70 n, a screenshot at 50 + 70 n, the automap last); with
//      EXTRA="+vid_preferbackend 2" too, for GLES
//   6  the residents (the store's and the corridor's) stay asleep while the canteen is fought, and no monster comes
//      through the squeeze
// Ids: frame 102 (the store, id's line 328), far sides 204 YELLOW (closet 12) and 206 PINK (our closet behind bay 7);
// the lever 1401, the gate's mouth 1402, the panes 1403 (closet 12) and 1404 (ours), the gate's sector tag 1410; the
// squeeze's line 500 (ajarmap.SQUEEZE); the safe room's door 301 (locks 2 and 3), frame 101 (the canteen's).

class Map14StoreDone : Inventory
{
	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
	}
}

class Map14StoreTest : EventHandler
{
	const WALKKEY = 0x1900;
	const FRAME = 102;
	const YEL = 204;
	const PNK = 206;
	const LEVER = 1401;
	const GATE = 1402;
	const CAGE_TAG = 1410;
	const SQUEEZE = 500;
	const SAFE = 301;
	const CANTEEN_FRAME = 101;
	const NVIEWS = 32;
	int tic, cur, tt, checks, fails, mode;
	AjarHandler h;
	AjarDoor flip, red;
	Array<Actor> own;          // the level's monsters at the start
	Array<double> ownX, ownY;
	string summary;
	int key3At;                // (from here the monsters that come are recorded: just before key 3 is taken)
	int gotKey3;               // the tic key 3 came into the hand
	int ambWas;
	Array<string> spawned;     // the monsters that came after the start (key 3's ambush)
	Array<int> spawnedAt;
	Array<double> spawnedX, spawnedY;
	Array<Actor> kept;

	bool Store() { return h && h.FindLine(LEVER) != null; }
	bool Testing() { return level.mapname ~== "MAP14" && CVar.GetCVar("ajar_autotest").GetInt() >= 3; }
	Array<int> cutStart, cutLen;
	int segStart;
	bool Seg(int n)
	{
		int k = cutStart.Find(cur);
		if (k < cutStart.Size()) n = cutLen[k];
		bool now = tic >= cur && tic < cur + n;
		if (now) { tt = tic - cur; segStart = cur; }
		cur += n;
		return now;
	}
	void Cut() { if (cutStart.Find(segStart) == cutStart.Size()) { cutStart.Push(segStart); cutLen.Push(tt + 1); } }
	bool At() { return Seg(1); }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d (tic %d)", what, checks, fails, tic); summary = what; }

	// --- places (MAP14's coordinates) ------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line L(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = L(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = L(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k, double side = 0) { Line l = L(id); return Mouth(id) + Inward(id) * k + (l.v2.p - l.v1.p).Unit() * side; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	double Past(int id, Vector2 p) { return -((p - Mouth(id)) dot Inward(id)); }
	bool Facing(Actor a, double ang) { return abs(Actor.DeltaAngle(a.angle, ang)) < 1; }
	static bool Box(Vector2 p, double x1, double y1, double x2, double y2) { return p.x > x1 && p.x < x2 && p.y > y1 && p.y < y2; }
	static string RegionAt(Vector2 p, double z)
	{
		if (Box(p, -448, -896, 448, -160) && z < 1) return "canteen";
		if (Box(p, -464, -256, -448, -208)) return "squeeze";
		if (Box(p, 0, -1536, 184, -1408)) return "closet12";        // with YELLOW's far side's recess (x 0..64)
		if (Box(p, 576, -1520, 624, -1424)) return "cage";
		if (Box(p, 624, -1520, 640, -1424)) return "gate";
		if (Box(p, 640, -1520, 752, -1424)) return "pinkCloset";   // with PINK's far side's recess (x 688..752)
		if (Box(p, -512, -2304, 1088, -960)) return "store";
		if (Box(p, -784, -1984, -464, -160) || Box(p, -464, -1984, -160, -1792)) return "corridor";
		if (z > 380) return "top";
		return "?";
	}
	string Region(Actor a) { return a ? RegionAt(a.pos.xy, a.pos.z) : "gone"; }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f) facing %.1f", Region(a), a.pos.x, a.pos.y, a.pos.z, a.angle) : "gone"; }
	static bool InStore(Vector2 p) { return Box(p, -512, -2304, 1088, -960) || Box(p, -784, -1984, -464, -160) || Box(p, -464, -1984, -160, -1792) || Box(p, 512, -1536, 752, -1408); }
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
	string Line_(int id)
	{
		Line l = L(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: %s%d, %s, mid %s", id, d ? "onto " : "", d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "walled" : "open",
			TexMan.GetName(l.sidedef[0].GetTexture(Side.mid)));
	}
	string Lines() { return Line_(FRAME) .. "; " .. Line_(YEL) .. "; " .. Line_(PNK); }
	string FlipS()
	{
		if (!flip) return "no Flip";
		return String.Format("%s: frame %d, carried %d (hand %d), next %d side %d hangs %d, at (%.0f,%.0f)", flip.Label(), flip.frame ? flip.frame.args[0] : 0,
			flip.carried, h.carried == flip, AjarFlip.Next(flip), AjarFlip.Side(flip), flip.flipHangs, flip.pos.x, flip.pos.y);
	}
	bool LinkedTo(int id, int to) { Line l = L(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	bool Walled(int id) { Line l = L(id); return l && (l.flags & Line.ML_BLOCKING) && !l.getPortalDestination(); }
	bool Said(string w) { return h.said.IndexOf(w) >= 0; }
	string SaidNow() { return "said: " .. h.said; }
	string Hand() { return h.carried ? h.carried.Label() : "-"; }
	double CageUp()
	{
		let it = level.CreateSectorTagIterator(CAGE_TAG);
		int i = it.Next();
		if (i < 0) return -1;
		Sector s = level.sectors[i];
		return s.CenterCeiling() - s.CenterFloor();
	}
	string LeverTex() { return TexMan.GetName(L(LEVER).sidedef[0].GetTexture(Side.mid)); }
	bool HasKey(Actor mo, int k) { return mo.FindInventory(String.Format("AjarKey%d", k)) != null; }
	double SafeUp() { Line l = L(SAFE); return l ? l.backsector.CenterCeiling() - l.backsector.CenterFloor() : -1; }
	string Keys_(Actor mo) { string s = ""; for (int k = 1; k <= 4; k++) if (HasKey(mo, k)) s = s .. k; return "keys " .. (s == "" ? "none" : s); }

	// --- the player's controls ------------------------------------------------------------------------------------
	int fwd;
	uint btn;
	Vector2 walkGoal;
	bool walking;
	void Keys(int f = 0, uint b = 0) { fwd = f; btn = b; }
	void WalkTo(double x, double y) { walkGoal = (x, y); walking = true; }
	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		if (walking)
		{
			Vector2 d = walkGoal - mo.pos.xy;
			if (d.Length() < 6) { walking = false; fwd = 0; mo.vel.xy = (0, 0); }
			else { mo.angle = VectorAngle(d.x, d.y); fwd = d.Length() < 32 ? 0x800 : WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = 0;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
		if (btn & BT_ATTACK) pp.CheckWeaponFire();
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	bool CameOut(Actor mo, int to) { return mo && (mo.pos.xy - Mouth(to)).Length() < 320 && Past(to, mo.pos.xy) < 0 && Facing(mo, InAngle(to)); }
	// in front of a frame or a far side (48 from its mouth, facing it), and on through it
	void Walk(Actor mo, string name, int from, int to, int n = 30)
	{
		if (At()) { PoseAt(mo, from, 48); Keys(WALKKEY); }
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); Check(name, CameOut(mo, to), String.Format("%s; %.1f in front of %d", Where(mo), -Past(to, mo.pos.xy), to)); }
	}
	// walked (no pose) to a frame or far side: up to it along a path, then facing it, on through it
	void Through(Actor mo, string name, int from, int to, int n = 30)
	{
		if (At()) { Vector2 p = Off(from, 48); WalkTo(p.x, p.y); }
		if (Seg(200)) { if (!walking) Cut(); }
		if (At()) { mo.angle = InAngle(from) + 180; mo.vel = (0, 0, 0); Keys(WALKKEY); }
		if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); Check(name, CameOut(mo, to), String.Format("%s; %.1f in front of %d", Where(mo), -Past(to, mo.pos.xy), to)); }
	}
	// a path of points "x,y;x,y;..." walked one after the other; stuck: a failed check
	Array<double> pathX, pathY;
	int pathI;
	void Path(Actor mo, string name, string pts, int n = 900)
	{
		if (At())
		{
			Array<string> ps;
			pts.Split(ps, ";");
			pathX.Clear();
			pathY.Clear();
			for (int i = 0; i < ps.Size(); i++)
			{
				Array<string> c;
				ps[i].Split(c, ",");
				pathX.Push(c[0].ToDouble());
				pathY.Push(c[1].ToDouble());
			}
			pathI = 0;
			WalkTo(pathX[0], pathY[0]);
		}
		if (Seg(n))
		{
			if (!walking)
			{
				if (++pathI < pathX.Size()) WalkTo(pathX[pathI], pathY[pathI]);
				else { Cut(); Check(name, true, Where(mo)); return; }
			}
			if (tt == n - 1) { walking = false; Keys(); Check(name, false, String.Format("stuck before (%.0f,%.0f): %s", pathX[pathI], pathY[pathI], Where(mo))); }
		}
	}
	// up to a frame (40 in front of it), facing it
	void Front(Actor mo, int id)
	{
		if (At()) { Vector2 p = Off(id, 40); WalkTo(p.x, p.y); }
		if (Seg(200)) { if (!walking) Cut(); }
		if (At()) { mo.angle = InAngle(id) + 180; mo.vel = (0, 0, 0); }
	}
	void Turn(Actor mo, double ang) { if (At()) { mo.angle = ang; mo.vel = (0, 0, 0); } }
	void Face(Actor mo, int id) { if (At()) { mo.angle = InAngle(id) + 180; mo.vel = (0, 0, 0); } }
	void Use(Actor mo) { if (At()) PressUse(mo); }
	void Forward(Actor mo, int n) { if (At()) Keys(WALKKEY); if (Seg(n) && tt == n - 1) { Keys(); mo.vel = (0, 0, 0); } }
	void Wait(int n) { Seg(n); }

	// --- the doors, by script (views, save and load) -------------------------------------------------------------
	void Carry(AjarDoor d)
	{
		if (h.carried == d) return;
		if (d.frame) d = h.Unhang(d.frame);
		h.carried = d;
		d.carried = true;
		d.Hide();
	}
	void HangIn(AjarDoor d, int id, Actor mo) { Carry(d); h.UseFrame(F(id), mo); }
	static void Freeze(Actor a)
	{
		if (!a) return;
		let si = a.FindInventory("AjarSense");
		if (si) si.Destroy();
		a.target = null;
		a.tics = -1;
		a.vel = (0, 0, 0);
	}
	int ClearOwn() { int n = 0; for (int i = 0; i < own.Size(); i++) if (own[i]) { own[i].ClearCounters(); own[i].Destroy(); n++; } own.Clear(); return n; }
	void Find()
	{
		h = AjarHandler(EventHandler.Find("AjarHandler"));
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next()))
		{
			if (AjarFlip.IsFlip(d)) flip = d;
			else if (d.args[1] == 1) red = d;
		}
	}

	// --- what comes (key 3's ambush) -----------------------------------------------------------------------------
	override void WorldThingSpawned(WorldEvent e)
	{
		if (!(level.mapname ~== "MAP14") || !e.Thing || !e.Thing.bIsMonster || tic < 2 || !key3At) return;
		spawned.Push(e.Thing.GetClassName());
		spawnedAt.Push(tic);
		spawnedX.Push(e.Thing.pos.x);
		spawnedY.Push(e.Thing.pos.y);
		kept.Push(e.Thing);
	}
	int Came(string cls, bool inStore)
	{
		int n = 0;
		for (int i = 0; i < spawned.Size(); i++)
			if (spawned[i] ~== cls && InStore((spawnedX[i], spawnedY[i])) == inStore && spawnedAt[i] >= key3At) n++;
		return n;
	}
	string CameS()
	{
		string s = "came:";
		for (int i = 0; i < spawned.Size(); i++) s = s .. String.Format(" %s %d tics after key 3 at (%.0f,%.0f);", spawned[i], spawnedAt[i] - gotKey3, spawnedX[i], spawnedY[i]);
		return s;
	}
	int AmbushLeft(int cause)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarAmbush");
		Actor a;
		while (a = Actor(it.Next())) if (a.args[0] == cause) n++;
		return n;
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo || mo.FindInventory("Map14StoreDone")) return;
		tic++;
		if (tic == 1)
		{
			Find();
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster && a.health > 0) { own.Push(a); ownX.Push(a.pos.x); ownY.Push(a.pos.y); }
			mo.player.cheats |= mode == 6 ? CF_BUDDHA : CF_GODMODE;
			if (mode != 6) mo.player.cheats |= CF_NOTARGET;
			Info(String.Format("start %s; the store %s; %d monsters; %s; RED %s", Where(mo), Store() ? "here" : "NOT HERE", own.Size(), FlipS(),
				red ? String.Format("at (%.0f,%.0f)", red.pos.x, red.pos.y) : "none"));
			if (!Store()) { Check("storeInThisPackage", false, "no line 1401: the plain package? (the store is the classic package's)"); Done("none"); Finish(mo); return; }
			if (mode == 3 || mode == 4) Info(String.Format("%d monsters taken out", ClearOwn()));
			if (mode == 5) for (int i = 0; i < own.Size(); i++) Freeze(own[i]);
		}
		if (!gotKey3 && HasKey(mo, 3)) gotKey3 = tic;
		cur = 2;
		if (mode == 3) TheStore(mo);
		else if (mode == 4) SaveLoad(mo);
		else if (mode == 5) Views(mo);
		else if (mode == 6) Asleep(mo);
		Drive(mo);
	}
	void Finish(Actor mo)
	{
		CVar.FindCVar("ajar_done").SetInt(1);
		if (mo) mo.GiveInventory("Map14StoreDone", 1);
	}
	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("Map14StoreDone"))) return;
		if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
	}

	// === MODE=1: the level's walk fetches key 3 by the store (called from map14.zs, OnTheLevelScript, while its
	// clock stands; true until it is done). From the canteen with empty hands, and back to where he stood ============
	int eTic;
	Vector3 eFrom;
	double eAngle;
	bool eDone;
	bool Errand(Actor mo)
	{
		if (eDone) return false;
		if (!eTic) { Find(); eFrom = mo.pos; eAngle = mo.angle; Console.Printf("AJARTEST info errand: from %s, hand %s; %s", Where(mo), Hand(), FlipS()); }
		tic = ++eTic;
		cur = 1;
		if (At()) Check("errandEmptyHands", !h.carried && Region(mo) == "canteen", Where(mo) .. "; hand " .. Hand());
		InByTheSqueeze(mo, "errand");
		ToTheFlip(mo, "errand");
		Front(mo, FRAME); Use(mo);
		if (At()) Check("errandHungOntoYellow", flip.frame == F(FRAME) && LinkedTo(FRAME, YEL) && Walled(PNK), SaidNow() .. "; " .. Lines());
		Through(mo, "errandThroughYellow", FRAME, YEL);
		TheLever(mo, "errand");
		Through(mo, "errandBackFromYellow", YEL, FRAME);
		Front(mo, FRAME); Use(mo); Use(mo);
		if (At()) Check("errandHungOntoPink", flip.frame == F(FRAME) && LinkedTo(FRAME, PNK) && Walled(YEL), SaidNow() .. "; " .. Lines());
		Through(mo, "errandThroughPink", FRAME, PNK);
		Path(mo, "errandToKey3", "600,-1472");
		if (At()) Check("errandKey3", HasKey(mo, 3) && Region(mo) == "cage", Where(mo) .. "; " .. Keys_(mo));
		Path(mo, "errandOutOfTheCage", "664,-1472");
		Through(mo, "errandBackFromPink", PNK, FRAME);
		OutOfTheStore(mo, "errand");
		if (At())
		{
			Check("errandBackInTheCanteen", Region(mo) == "canteen" && HasKey(mo, 3) && !h.carried, Where(mo) .. String.Format("; the errand took %d tics", eTic));
			mo.SetOrigin(eFrom, false);
			mo.angle = eAngle;
			mo.vel = (0, 0, 0);
			Keys();
			eDone = true;
		}
		Drive(mo);
		return !eDone;
	}

	// --- the ways, walked ------------------------------------------------------------------------------------------
	// from the canteen, west through the squeeze, along the corridor, into the store by id's doorway 1
	void InByTheSqueeze(Actor mo, string p)
	{
		Path(mo, p .. "ToTheSqueeze", "-400,-232");
		Turn(mo, 180);
		Forward(mo, 24);
		if (At()) Check(p .. "ThroughTheSqueeze", Region(mo) == "corridor" && mo.pos.x < -470, Where(mo));
		Path(mo, p .. "AlongTheCorridor", "-592,-232;-592,-1184;-720,-1184;-720,-1920;-288,-1920;-288,-1830");
		Path(mo, p .. "IntoTheStore", "-288,-1700;-288,-1664");
		if (At()) Check(p .. "InTheStore", Region(mo) == "store", Where(mo));
	}
	// along the walk between the blocks to the Flip (leaning on the south-west block's north face) and USE it; then
	// before frame 102, round the corner in the block's east face
	void ToTheFlip(Actor mo, string p)
	{
		Path(mo, p .. "ToTheFlip", String.Format("150,-1630;%.0f,%.0f", flip.pos.x, flip.pos.y + 56));
		Turn(mo, 270); Use(mo);
		if (At()) Check(p .. "FlipTaken", h.carried == flip, SaidNow() .. "; " .. FlipS());
		Path(mo, p .. "ToFrame102", "304,-1640;304,-1776");
	}
	// in closet 12: the lever, the gate up and staying up
	void TheLever(Actor mo, string p)
	{
		if (At()) { Vector2 q = Off(LEVER, 36); WalkTo(q.x, q.y); }
		if (Seg(120)) { if (!walking) Cut(); }
		Face(mo, LEVER); Use(mo);
		Wait(100);
		if (At()) Check(p .. "LeverThrownGateUp", LeverTex() ~== "AJI14LVN" && CageUp() > 90, String.Format("lever %s, gate %.0f up; %s", LeverTex(), CageUp(), Where(mo)));
	}
	// from before frame 102 (come out of it) back to the canteen: the store's walk, the corridor, the squeeze
	void OutOfTheStore(Actor mo, string p)
	{
		Path(mo, p .. "OutAlongTheStore", "304,-1640;-288,-1664;-288,-1830");
		Path(mo, p .. "BackAlongTheCorridor", "-288,-1920;-720,-1920;-720,-1184;-592,-1184;-592,-232;-520,-232");
		Turn(mo, 0);
		Forward(mo, 24);
		if (At()) Check(p .. "OutByTheSqueeze", Region(mo) == "canteen", Where(mo));
	}

	// === MODE=3: the store ==========================================================================================
	void TheStore(Actor mo)
	{
		// the safe room's door with key 2 alone: shut (posed on the top floor; key 2 given)
		if (At()) { mo.GiveInventory("AjarKey2", 1); Pose(mo, 400, 890, 90); PressUse(mo); }
		Wait(60);
		if (At()) Check("safeShutWithKey2Alone", SafeUp() < 1 && HasKey(mo, 2) && !HasKey(mo, 3) && L(SAFE).args[3] == 46,
			String.Format("its leaf %.0f up; %s; lock %d; %s", SafeUp(), Keys_(mo), L(SAFE).args[3], Where(mo)));
		if (At()) Pose(mo, 0, -840, 90);
		// RED, leaning in the canteen: taken; the squeeze refuses it; hung in the canteen's frame 101
		if (At()) { Pose(mo, red.pos.x, red.pos.y + 60, 270); PressUse(mo); }     // (from the north: a table east of it)
		if (At()) Check("redTaken", h.carried == red, SaidNow());
		Path(mo, "redToTheSqueeze", "-400,-232");
		if (At()) h.said = "";
		Turn(mo, 180);
		Forward(mo, 30);
		Wait(5);
		if (At())
		{
			// (the words only as information: ajar.zs's squeeze words wait for the engine's BlockingLine, which a player
			// walking straight at a line is not always left with: MAP12's test bay's note)
			Check("squeezeRefusesRed", Region(mo) == "canteen" && mo.pos.x > -448 && h.carried == red, Where(mo));
			Info("squeeze words " .. (Said("will not go through here") ? "said" : "not said"));
		}
		Path(mo, "redToFrame101", "-400,-544");
		Face(mo, CANTEEN_FRAME); Use(mo);
		if (At()) Check("redHungIn101", red.frame == F(CANTEEN_FRAME) && !h.carried, SaidNow());
		Path(mo, "emptyHandsBack", "-400,-300");
		InByTheSqueeze(mo, "store");
		ToTheFlip(mo, "store");
		// the wrong order: hung twice before the lever
		Front(mo, FRAME); Use(mo);
		if (At()) Check("hangOneYellow", flip.frame == F(FRAME) && LinkedTo(FRAME, YEL) && LinkedTo(YEL, FRAME) && Walled(PNK) && Said("opens onto YELLOW"), SaidNow() .. "; " .. Lines());
		Use(mo);
		if (At()) Check("takenDownUnwalked", h.carried == flip && AjarFlip.Next(flip) == 2 && Walled(YEL) && Walled(PNK), SaidNow() .. "; " .. FlipS());
		Use(mo);
		if (At()) Check("hangTwoPinkBeforeLever", flip.frame == F(FRAME) && LinkedTo(FRAME, PNK) && Walled(YEL) && Said("opens onto PINK"), SaidNow() .. "; " .. Lines());
		Walk(mo, "throughPinkBeforeLever", FRAME, PNK);
		if (At()) Check("pinkClosetCageShut", Region(mo) == "pinkCloset" && CageUp() < 1 && LeverTex() ~== "AJI14LV", String.Format("%s; gate %.0f up; lever %s", Where(mo), CageUp(), LeverTex()));
		Turn(mo, 180);
		Forward(mo, 40);
		if (At()) Check("keyOutOfReachBeforeLever", !HasKey(mo, 3) && Region(mo) == "pinkCloset", Where(mo) .. "; " .. Keys_(mo));
		Use(mo);
		Wait(40);
		if (At()) Check("gateNoUseFromPink", CageUp() < 1, String.Format("gate %.0f up", CageUp()));
		Through(mo, "backFromPinkBeforeLever", PNK, FRAME);
		// round once more: taken down, hung (the third hang): YELLOW; the lever
		Front(mo, FRAME); Use(mo);
		if (At()) Check("takenDownAgain", h.carried == flip && AjarFlip.Next(flip) == 1, SaidNow() .. "; " .. FlipS());
		Use(mo);
		if (At()) Check("hangThreeYellow", flip.frame == F(FRAME) && LinkedTo(FRAME, YEL) && Walled(PNK) && flip.flipHangs == 3, SaidNow() .. "; " .. FlipS());
		Through(mo, "throughYellow", FRAME, YEL);
		if (At()) Check("inCloset12", Region(mo) == "closet12", Where(mo));
		TheLever(mo, "store");
		Use(mo);
		Wait(150);
		if (At()) Check("gateStaysUp", LeverTex() ~== "AJI14LVN" && CageUp() > 90, String.Format("lever %s, gate %.0f up", LeverTex(), CageUp()));
		Through(mo, "backFromYellow", YEL, FRAME);
		// taken down, hung (the fourth): PINK; key 3 in the open cage
		Front(mo, FRAME); Use(mo); Use(mo);
		if (At()) Check("hangFourPink", flip.frame == F(FRAME) && LinkedTo(FRAME, PNK) && Walled(YEL) && flip.flipHangs == 4, SaidNow() .. "; " .. FlipS());
		Through(mo, "throughPink", FRAME, PNK);
		if (At()) { h.keepAmbushers = true; ambWas = h.ambushShown[3] + h.ambushHid[3]; key3At = tic + 1; }
		Path(mo, "toKey3", "600,-1472");
		if (At()) Check("key3Taken", HasKey(mo, 3) && Region(mo) == "cage", Where(mo) .. "; " .. Keys_(mo) .. String.Format(" (taken at tic %d)", gotKey3));
		// key 3's ambush: in the store between him and the way out, and in the canteen outside the squeeze
		Wait(240);
		if (At())
		{
			int came = h.ambushShown[3] + h.ambushHid[3] - ambWas;
			int si = Came("DoomImp", true), sd = Came("Demon", true), ci = Came("DoomImp", false), cs = Came("ShotgunGuy", false);
			int left = AmbushLeft(3);
			Check("key3AmbushAllCame", came == 8 && left == 0, String.Format("%d came of cause 3, %d spots left; ", came, left) .. CameS());
			Check("key3AmbushInTheStore", si == 3 && sd == 2, String.Format("in the store %d imps, %d demons", si, sd));
			Check("key3AmbushInTheCanteen", ci == 1 && cs == 2, String.Format("in the canteen %d imps, %d sergeants", ci, cs));
			h.keepAmbushers = false;
			for (int i = 0; i < kept.Size(); i++) if (kept[i]) { kept[i].ClearCounters(); kept[i].Destroy(); }
		}
		Path(mo, "outOfTheCage", "664,-1472");
		Through(mo, "backFromPinkWithKey3", PNK, FRAME);
		OutOfTheStore(mo, "store");
		if (At()) Check("key3InTheCanteen", HasKey(mo, 3) && !h.carried, Keys_(mo));
		// the safe room's door with 2 and 3: open
		if (At()) { Pose(mo, 400, 890, 90); PressUse(mo); }
		Wait(60);
		if (At()) Check("safeOpenWith2And3", SafeUp() > 56, String.Format("its leaf %.0f up; %s", SafeUp(), Keys_(mo)));
		if (At()) { Done("store"); Finish(mo); }
	}

	// === MODE=4: save and load between the two hangs =================================================================
	bool changed, compared;
	string State()
	{
		return String.Format("side %d next %d frame %d hangs %d; %s; lever %s gate %s", AjarFlip.Side(flip), AjarFlip.Next(flip), flip.frame ? flip.frame.args[0] : 0,
			flip.flipHangs, Lines(), LeverTex(), CageUp() > 90 ? "up" : "shut");
	}
	void SaveLoad(Actor mo)
	{
		if (At()) HangIn(flip, FRAME, mo);              // YELLOW
		if (At()) { PoseAt(mo, LEVER, 36); PressUse(mo); }
		Wait(100);
		if (At())
		{
			CVar.FindCVar("ajar_flipstate").SetString(State());
			Info("before the save: " .. State());
			Check("hungOnceLeverThrownBeforeSave", AjarFlip.Side(flip) == 1 && AjarFlip.Next(flip) == 2 && flip.flipHangs == 1 && LinkedTo(FRAME, YEL) && Walled(PNK)
				&& CageUp() > 90, State());
			PoseAt(mo, FRAME, 48);
			CVar.FindCVar("ajar_flipsave").SetInt(1);
		}
		if (Seg(5000))
		{
			int ph = CVar.FindCVar("ajar_flipphase").GetInt();
			if (ph == 1 && !changed)
			{
				changed = true;
				HangIn(flip, FRAME, mo);                  // after the save: PINK
				Info("saved; hung again since: " .. State());
				CVar.FindCVar("ajar_flipload").SetInt(1);
			}
			if (ph == 2 && !compared)
			{
				compared = true;
				Find();                                   // (the loaded game's actors and handler)
				string want = CVar.FindCVar("ajar_flipstate").GetString();
				Info("loaded: " .. State() .. " (saved: " .. want .. ")");
				Check("loadSameState", State() == want && LinkedTo(FRAME, YEL) && LinkedTo(YEL, FRAME) && Walled(PNK) && CageUp() > 90 && LeverTex() ~== "AJI14LVN", State());
				HangIn(flip, FRAME, mo);
				Check("loadHangsOnToPink", AjarFlip.Side(flip) == 2 && flip.flipHangs == 2 && LinkedTo(FRAME, PNK) && Walled(YEL) && Said("opens onto PINK"),
					State() .. "; " .. SaidNow());
				h.carried = null;
				PoseAt(mo, FRAME, 48);
				Cut();
			}
		}
		if (At()) Keys(WALKKEY);
		if (Seg(30) && tt == 29) { Keys(); Check("loadedWalkThroughPink", CameOut(mo, PNK) && (Region(mo) == "pinkCloset" || Region(mo) == "gate" || Region(mo) == "cage"), Where(mo) .. " (the gate up: on into the cage)"); }
		if (At()) { Done("save"); Finish(mo); }
	}

	// === MODE=5: views (posed at 20 + 70 n, checked at 45 + 70 n, a screenshot at 50 + 70 n) ==========================
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Still(); Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; at (%.0f,%.0f) facing %.0f; hand %s", n, what, x, y, ang, Hand())); }
		if (tic == 45 + 70 * n)
		{
			Check(String.Format("view%d", n), (mo.pos.xy - (x, y)).Length() < 1, Where(mo) .. "; " .. FlipS() .. String.Format("; gate %.0f up", CageUp()));
			string mv = "";
			for (int i = 0; i < own.Size(); i++)
				if (own[i] && (own[i].pos.xy - (ownX[i], ownY[i])).Length() > 1)
					mv = mv .. String.Format(" %s from (%.0f,%.0f) to (%.0f,%.0f) state %s;", own[i].GetClassName(), ownX[i], ownY[i], own[i].pos.x, own[i].pos.y,
						own[i].InStateSequence(own[i].CurState, own[i].SpawnState) ? "spawn" : "other");
			if (mv != "") Info("moved since the start:" .. mv);
		}
	}
	// the level's monsters where they stood at the start, asleep (a hung door lets them see the player and wake them:
	// AjarSense; the views want them as the player first finds them)
	void Still()
	{
		for (int i = 0; i < own.Size(); i++)
		{
			Actor a = own[i];
			if (!a || a.health <= 0) continue;
			if ((a.pos.xy - (ownX[i], ownY[i])).Length() > 1 || !a.InStateSequence(a.CurState, a.SpawnState))
			{
				a.SetOrigin((ownX[i], ownY[i], FloorAt((ownX[i], ownY[i]))), false);
				a.SetState(a.SpawnState);
			}
			Freeze(a);
		}
	}
	// for a view only: the monsters within r of p moved by d (Still() puts them back at the next view)
	void Aside(Vector2 p, double r, Vector2 d)
	{
		for (int i = 0; i < own.Size(); i++)
			if (own[i] && (own[i].pos.xy - p).Length() < r) own[i].SetOrigin((own[i].pos.xy + d, own[i].pos.z), false);
	}
	void ViewAt(Actor mo, int n, int id, double k, string what, double side = 0, double turn = 0, double pitch = 0)
	{
		Vector2 p = Off(id, k, side);
		View(mo, n, p.x, p.y, InAngle(id) + 180 + turn, what, pitch);
	}
	bool Set(int n) { return tic == 10 + 70 * n; }
	void Views(Actor mo)
	{
		View(mo, 0, 0, -840, 90, "the canteen from the start: the squeeze in the west wall, its plate");
		View(mo, 1, -300, -232, 180, "the squeeze close: FITTERS STORE");
		View(mo, 2, -592, -200, 270, "the corridor from the squeeze: south, the notice board and bench");
		View(mo, 3, -592, -1000, 250, "the corridor's step west, the fire point");
		View(mo, 4, -720, -1300, 270, "the corridor south of the step");
		View(mo, 5, -740, -1920, 0, "the corridor east under the store: SAFETY FIRST at its end");
		View(mo, 6, -288, -1900, 90, "the way into the store: id's doorway 1");
		View(mo, 7, -100, -1640, 0, "the walk between the blocks: the Flip leaning by the corner");
		View(mo, 8, 400, -1640, 215, "the Flip and frame 102 round the corner");
		View(mo, 9, 352, -1472, 180, "the aisle: bay 14, the pane, closet 12 (the lever, YELLOW's far side)");
		View(mo, 10, 352, -1472, 0, "the aisle: bay 7, the pane, the bars, key 3, the cage's gate");
		View(mo, 11, 352, -1640, 90, "the aisle north: both closets' panes", 0);
		Vector2 lv = Off(LEVER, 36);
		View(mo, 12, lv.x, lv.y, 0, "from the lever: through both panes, the cage shut");
		if (Set(13)) L(LEVER).Activate(mo, 0, SPAC_Use);
		View(mo, 13, lv.x, lv.y, 0, "from the lever, thrown: the gate up");
		if (Set(14)) { HangIn(flip, FRAME, mo); Check("v14OntoYellow", LinkedTo(FRAME, YEL), Lines()); }
		ViewAt(mo, 14, FRAME, 120, "the Flip hung in 102 onto YELLOW: closet 12 beyond it", 0, 0);
		ViewAt(mo, 15, YEL, 80, "closet 12 through YELLOW's far side: the store beyond", 0, 0);
		if (Set(16)) { HangIn(flip, FRAME, mo); Check("v16OntoPink", LinkedTo(FRAME, PNK), Lines()); }
		ViewAt(mo, 16, FRAME, 120, "the Flip hung onto PINK: our closet beyond, the gate open, the cage", 0, 0);
		ViewAt(mo, 17, PNK, 40, "our closet through PINK's far side: the store beyond", 0, 0);
		View(mo, 18, 630, -1472, 180, "from PINK's closet: the open gate, the cage, key 3, the bars");
		View(mo, 19, 990, -1664, 0, "id's mouth 280: a goods hatch");
		View(mo, 20, 990, -1920, 0, "id's mouth 374: a goods hatch");
		View(mo, 21, 400, 800, 90, "the safe room's door: keys 2 and 3 (the plain level's demon before it put aside for the view)");
		if (tic == 21 + 70 * 21) Aside((400, 864), 100, (160, 0));
		View(mo, 22, 400, 1060, 270, "the safe room's door from inside");
		View(mo, 23, -620, -232, 0, "the squeeze from the corridor: CANTEEN");
		// through the hung Flip askew, both ways (GLES draws through a door without a clip plane: portalcheck.py names
		// bays 13 and 16 by YELLOW's far side and bay 50 by frame 102)
		if (Set(24)) { HangIn(flip, FRAME, mo); h.carried = null; Check("v24OntoYellow", LinkedTo(FRAME, YEL), Lines()); }
		ViewAt(mo, 24, FRAME, 90, "onto YELLOW, askew from the left", 40, 22);
		ViewAt(mo, 25, FRAME, 90, "onto YELLOW, askew from the right", -40, -22);
		ViewAt(mo, 26, YEL, 70, "closet 12 through YELLOW's far side, askew", 25, 20);
		ViewAt(mo, 27, YEL, 70, "closet 12 through YELLOW's far side, askew the other way", -25, -20);
		if (Set(28)) { HangIn(flip, FRAME, mo); h.carried = null; Check("v28OntoPink", LinkedTo(FRAME, PNK), Lines()); }
		ViewAt(mo, 28, FRAME, 90, "onto PINK, askew from the left", 40, 22);
		ViewAt(mo, 29, FRAME, 90, "onto PINK, askew from the right", -40, -22);
		ViewAt(mo, 30, PNK, 44, "our closet through PINK's far side, askew", 14, 18);
		ViewAt(mo, 31, PNK, 44, "our closet through PINK's far side, askew the other way", -14, -18);
		if (tic == 20 + 70 * NVIEWS) { Pose(mo, 300, -1640, 180); Done("views"); }
	}

	// === MODE=6: the residents stay asleep while the canteen is fought ================================================
	Array<Actor> res;
	Array<double> resX, resY;
	void Asleep(Actor mo)
	{
		if (At())
		{
			for (int i = 0; i < own.Size(); i++)
				if (own[i] && InStore(own[i].pos.xy)) { res.Push(own[i]); resX.Push(own[i].pos.x); resY.Push(own[i].pos.y); }
			int deaf = 0;
			for (int i = 0; i < res.Size(); i++) if (res[i].bAmbush) deaf++;
			Check("residentsDeaf", res.Size() >= 10 && deaf == res.Size(), String.Format("%d residents, %d deaf", res.Size(), deaf));
			mo.GiveInventory("Shotgun", 1);
			mo.GiveInventory("Shell", 50);
			mo.player.PendingWeapon = Weapon(mo.FindInventory("Shotgun"));
			Pose(mo, -300, -260, 0);
		}
		Wait(40);
		// a fight in the canteen: shots, by the squeeze, for twenty seconds
		if (At()) Keys(0, BT_ATTACK);
		Seg(700);
		if (At()) Keys();
		if (At())
		{
			// (asleep: in its spawn state, where it stood. A deaf monster that hears the shots takes the player for its
			// target, as Doom's A_Look does, and stays asleep until it sees him: the heard are counted, as information)
			int woke = 0, moved = 0, heard = 0;
			string s = "";
			for (int i = 0; i < res.Size(); i++)
			{
				if (!res[i]) continue;
				bool w = res[i].health <= 0 || !res[i].InStateSequence(res[i].CurState, res[i].SpawnState), mv = (res[i].pos.xy - (resX[i], resY[i])).Length() > 1;
				if (res[i].target) heard++;
				if (w) woke++;
				if (mv) moved++;
				if (w || mv) s = s .. String.Format(" %s at (%.0f,%.0f) target %s;", res[i].GetClassName(), res[i].pos.x, res[i].pos.y, res[i].target ? res[i].target.GetClassName() : 'none');
			}
			Info(String.Format("%d of the %d residents heard the shots (their target the player), asleep still", heard, res.Size()));
			int fought = 0;
			for (int i = 0; i < own.Size(); i++) if (own[i] && !InStore(own[i].pos.xy) && (own[i].target || own[i].health <= 0)) fought++;
			Check("canteenFought", fought > 0, String.Format("%d of the level's own monsters woke or died", fought));
			Check("residentsAsleep", woke == 0 && moved == 0, String.Format("%d woke, %d moved:", woke, moved) .. s);
		}
		// in the corridor, in sight of the canteen through the squeeze: no monster comes through it
		if (At()) Pose(mo, -560, -232, 0);
		Seg(350);
		if (At())
		{
			int through = 0;
			for (int i = 0; i < own.Size(); i++) if (own[i] && own[i].health > 0 && InStore(own[i].pos.xy) && res.Find(own[i]) == res.Size()) through++;
			Check("noMonsterThroughTheSqueeze", through == 0, String.Format("%d of the canteen's side in the corridor or the store; %s", through, Where(mo)));
			int woke = 0;
			for (int i = 0; i < res.Size(); i++) if (res[i] && (res[i].health <= 0 || !res[i].InStateSequence(res[i].CurState, res[i].SpawnState))) woke++;
			Check("residentsAsleepWithHimInTheCorridor", woke == 0, String.Format("%d woke", woke));
			Done("asleep");
			Finish(mo);
		}
	}
}
