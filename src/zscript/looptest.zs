// The loop lab's tests, second shape (map LOOP: tools/map_loop.py, the parts tools/ajarend.py; the rules loop.zs and
// flood.zs; PLAN.md, "MAP30's end as one piece (the LOOP lab, second shape), as built").
//   MAP=LOOP MODE=n tools/smoke.sh (TIMEOUT 400 on a busy machine). Places are AjarLoop's (found from the line ids).
//   1  the whole walk by script, with the game's own moves (walking by the player's controls, USE, a frame's
//      Activate), in god mode until the capsule: the start on the street (RED in 111 open onto 261, GREEN an old door in
//      113 open onto 263, the breach open, no flood); onto the first step from the side, up the seven steps to the
//      landing, east through the breach (empty hands) onto the gallery: Seize (the flood on, its settings; two walls
//      heard down the street 20 tics apart, the breach's own wall down 40 after, Doom's stone on the gallery's side, a
//      wall to everything); the flood logged each second while he is in the old hall; off the gallery's edge into the
//      hall, across to RED's far side and through into the old cell; RED taken down, the time door, the capsule, RED
//      out of his hands, the scene step by step, the capsule's door shut before and open after, the night room from its
//      west end, through the mouth, his place and facing two steps in, no way back, RED at RED_LEANS and frame 101
//      empty, MAP01's company asleep, RED taken and hung, the step and 192 on into the hall (he cannot be killed there),
//      THE END, the level left. The figure's going proved unseen (a grid of eye places in the capsule, the engine's
//      sight lines and geometry). His weapon: down in the capsule, nothing fired, up when the door opens. Through all
//      of it: no old self of RED anywhere, and nothing said (no refusal).
//   2  killed in the old cell: onto the gallery (Seize), into the old cell, his health taken down by real damage there:
//      at 1 he is in the capsule, his shape left where he fell; then on as in 1; in MAP01's hall a blow of 1000 leaves
//      him at 1, back in the cell he can be hurt again and nothing happens, then on
//   3  killed on the gallery: the same damage kills him (no rescue)
//   4  GREEN's words (USE at it: "Rusted to its frame. Forty years.", it stays); RED off the frame with a monster in the
//      opening (and one over the old hall's far side) and two inside the cell: nothing stuck in a line, the ones in the
//      opening on the hall's side, those inside still hurting him, none through the time door after him
//   5  pictures (tools/smoke_LOOP_5.cfg): the street toward the breach; the breach from the landing; the gallery over
//      the hall at 0, 15 and 45 seconds of flood; the breach shut, from the gallery; the hall floor toward RED's far
//      side; the old cell through RED; the time door in its frame; the capsule's view twice; held at the tic before the
//      figure is removed; the night room from its west end and from its middle; the last view through RED; THE END
//   6  the same view as MAP01's: frame 101 hung at tic 35 as MAP01's own walk does (ajar.zs BorrowedRoomsScript), then
//      held, and the picture from that spot (tools/smoke_LOOP_6.cfg); MAP01's: MAP=MAP01 MODE=9 CFG=smoke_LOOP_6.cfg
//   7  T1, the mouth onto brick, measured
//   8  killed in the hall: the same damage kills him (no rescue)
//   9  measured: he shoots from the gallery. The arms from the street and the gallery taken, onto the gallery,
//      killable; he holds fire at the nearest flood monster he sees (the shotgun while it has shells, then the
//      chaingun) and stays there: when he dies, his kills, his ammunition; the hall's count at 15, 30, 45 and 60 s
//  10  measured: he drops and runs for RED. The arms taken, onto the gallery; at `cross` seconds (CVar ajar_flood
//      "cross=N", default 0; shooting from the gallery until then) off the gallery's edge and at a run to RED's far side
//      and into the old cell: the time from Seize, his health at the run's start and in the cell, the damage on the way;
//      then in the cell's far corner, RED left hung, shooting at what comes in, until the rescue: when the first monster
//      comes in, when he is rescued. ("limit=N": modes 9 to 11 stop at N seconds, default 75; past 75 with
//      CFG=smoke_LOOP_long.cfg, 180 seconds.)
//  11  measured: the flood alone. He stands on the gallery, not killable, not shooting: the flood each 5 s, the hall at
//      15, 30, 45, 60 s; the kinds spawned before and after 30 s (light, then full)
//  12  the old hall a ruin (ajarend.ruin), walked, the flood held: from the pit's floor at its north end up the mound
//      onto the hall's floor; again onto the ledge; from the hall across the crest to the ledge and back; on the heap
//      under the gallery's broken end, run at the gallery four ways: he does not get up; dropped off the gallery at x
//      100, 350 and 580, at a run to RED's far side and into the old cell: the times, nothing stops him
//  13  measured: the flood alone (as 11) in the ruin: the hall at 15, 30, 45, 60 s; which of the flood go down into the
//      pit, come up again, cross the mound; none on the gallery on foot
//  14  pictures of the ruin (tools/smoke_LOOP_14.cfg, one 20 tics after each pose), the flood held: the first look from
//      the breach's inner end (east, south-east, south down), from the gallery's middle toward RED, from the hall's
//      floor, the pit, the crest and the ledge; then the true MAP01 from three of the same eye places
//  15  slow through the doors (Vadim, 2026-12-12: trapped by the time door at a slow step): the time door, the
//      capsule's door and the mouth, each at 1, 2 and 4 units a tic and once with a stop of a second at every 4 units
//      from 24 before the line to 40 past it; at each stop he still moves on and back (SlowDoors, below)
//  16  the closing sequence (finale.zs), short: theme 45 asked for, THE END then black, the pictures in order, the
//      cards in order and one at a time, the cast call in order and one at a time after card 6 and before THE END's card
//      (Vadim, 2026-12-13), the title's cell last (its 13 s at full time), as long as the music, then where the game goes
//  17  the closing sequence at full time: skipping (a press in the first picture does nothing; a press asks, a second
//      within SKIP_TICS ends it); 18 at full time, the frames on screen (tools/smoke_LOOP_18.cfg)
//  19  the trap search (Vadim, 2026-12-13: "I tried to open blue door (exit frame) just in case, and somehow I went to
//      the start room, but without any door there, just empty frame. I trapped there."): the end from the old cell on
//      by real movement and USE, every door-like thing tried at each stage, back and forth through each opening before
//      and after Arrive, GoneOut and ShutSouth, RED in each state it can be in (hung in 111, in his hands, hung there
//      again, leaning in the true cell, hung in 101, taken down again). Every tic from RED's first time off the old
//      frame the rule is asserted (neverWithoutWayOn): wherever he stands there is a way on (the old cell: RED in his
//      hands or hung, or the time door open; the capsule: its door open, or the scene still to open it; the night
//      room: the mouth; the true cell: RED in it, in his hands or hung; MAP01's hall: only with RED hung), and he is
//      never anywhere else; and no line of the end's opens onto anything but what tools/ajarend.py says
//      (portalsAsBuilt). The four far sides no door opens are walked into and then USE twice at each (2026-12-19): the
//      old hall's BLUE and YELLOW, forty years old, say GREEN's words, the true MAP01's nothing, and all stay shut walls.
//      MAP30's join: MAP=MAP30 MODE=19 (map30test.zs hands over at once, LoopTest.TakeOver(19)).
//  20  the step into the true cell, plain (task map30-plain-end, 2026-12-20; MAP01's first second was played here from
//      2026-12-19): first sound through the mouth, measured (a zombie in the true cell, a shot 200 before the mouth: as
//      built; with the mouth's lines blocking sound; no noise); then through the mouth walking: where the mouth leaves
//      him (at the south wall, x 128, facing north; not on MAP01's start spot), his pace kept, no MAP01 dark (no
//      AjarMap01 here), nothing said, he walks on, the south shut behind him once he is clear. Held four times for
//      pictures (tools/smoke_LOOP_20.cfg): the last tic before the mouth, the first in the cell, 10 and 35 tics later.
//      MAP30's join: map30test.zs mode 39.
//  21  the end's views (tools/smoke_LOOP_21.cfg): the breach shut from the gallery and closer, the capsule's door from
//      inside, the figure turning in MAP01's hall and gone (held), the capsule's door from the night room's west end.
//      MAP30's join: map30test.zs mode 41.
//  23  the time label from the capsule on (Vadim, 2026-12-25: "From the moment I've got to time capsule this should be
//      hidden (not known time from that)"; loop.zs noTime, timelabel.zs Text): MAP30 alone (map30test.zs mode 52;
//      LOOP has no label). In the old cell with RED taken down 40 YEARS ON; one slow step over the capsule's line, not
//      arrived yet: empty; back in the old cell: empty, and so after a save and a load there (tools/smoke_MAP30_52.cfg);
//      arrived, in the capsule; in the night room where his picture was taken, before and after a second save and load
//      (two pictures); in the true cell and in MAP01's hall: empty at every tic. The walk (modes 1, 2 on MAP30)
//      checks the same as he goes (LabelWatch).
// In every mode the closing sequence runs a tenth as long (AjarLoop.finaleShort) but in 17 and 18; modes 1 and 2
// check theme 45 at THE END, MAP01's piece from the capsule and the level left after the sequence.
// Ids: AjarLoop's constants (loop.zs).
// On MAP30 (map30test.zs MODE=2) mode 1 takes over from the landing before the breach, once the town's round is
// walked (TakeOver): the same walk from "east through the breach" on, with MAP30's three walls down the street.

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
	AjarFlood fl;
	AjarDoor red, green;
	string summary;

	bool Testing() { return onMap30 || (CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "LOOP"); }
	// MAP30 (map30test.zs): the walk from the landing before the breach on, as mode 1
	bool onMap30;
	void TakeOver(int m = 1)
	{
		onMap30 = true;
		takeMode = m;
		walkSt = 3;
	}
	int takeMode;
	int SlamsWanted() { return onMap30 ? 3 : 2; }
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
	Vector2 OH(double x, double y) { return (x, y) + L.oldHallO; }      // the old hall, MAP01's coordinates
	Vector2 OC(double x, double y) { return (x, y) + L.oldO; }          // the old cell
	bool InStreet(Vector2 p) { Vector2 q = p - L.oldHallO; return q.x >= -300 && q.x < -16 && q.y >= 400 && q.y <= 900; }
	string Region(Actor a)
	{
		if (!a) return "gone";
		Vector2 p = a.pos.xy;
		if (L.InOld(p)) return "oldcell";
		if (L.InCapsule(p)) return "capsule";
		if (L.InWatched(p)) return "watched";
		if (L.InNight(p)) return "night";
		if (L.InTrueCell(p)) return "truecell";
		if (L.InHallF(p)) return "hallF";
		if (InStreet(p)) return "street";
		if (L.InOldHall(p))
		{
			Vector2 q = p - L.oldHallO;
			if (L.OnGallery(a)) return "gallery";
			if (q.x > 768 && q.x < 1024 && q.y < 640) return "pit";
			return "oldhall";
		}
		if (fl && fl.Region(p) == AjarFlood.VAULT) return "vault";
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
	void PoseV(Actor mo, Vector2 p, double ang, double pitch = 0) { Pose(mo, p.x, p.y, ang, pitch); }
	void PoseAt(Actor mo, int id, double k) { Vector2 p = Off(id, k); Pose(mo, p.x, p.y, InAngle(id) + 180); }
	void PoseFacing(Actor mo, Vector2 p, Vector2 at) { Vector2 d = at - p; Pose(mo, p.x, p.y, VectorAngle(d.x, d.y)); }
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
		return String.Format("%s: far %d, frame %d, carried %d (hand %d), old %d (%d years), %s at (%.1f,%.1f) facing %.0f", d.Label(), d.args[0],
			d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.IsOld(), d.oldYears, d.bInvisible ? "hidden" : "shown", d.pos.x, d.pos.y, d.angle);
	}
	bool Leans(AjarDoor d, Vector2 p) { return d && !d.frame && !d.carried && h.carried != d && !d.bInvisible && (d.pos.xy - p).Length() < 0.5 && Facing(d, AjarLoop.RED_ANGLE); }
	string Hand() { return h.carried ? h.carried.Label() : "-"; }
	// the monsters of MAP01's hall, pit, ledge and gallery (the true MAP01's company): how many have woken
	int map01Count, map01MaxAwake;
	int Map01Awake(bool count = false)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		int n = 0, all = 0;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || !L.InHallF(a.pos.xy)) continue;
			all++;
			if (a.target || a.health <= 0) n++;
		}
		if (count) map01Count = all;
		if (n > map01MaxAwake) map01MaxAwake = n;
		return n;
	}
	int RegionCount(string r)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		int n = 0;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && Region(a) == r) n++;
		return n;
	}
	// the flood's monsters alive in one of its regions
	int InFlood(int r)
	{
		int n = 0;
		for (int i = 0; i < fl.mons.Size(); i++) { Actor a = fl.mons[i]; if (a && a.health > 0 && fl.Region(a.pos.xy) == r) n++; }
		return n;
	}
	int InHall() { return InFlood(AjarFlood.HALL); }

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
		if (fwd || strafe) pp.HandleMovement();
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
	// a step of a walk toward p at the given key (true there, and stopped)
	bool Toward(Actor mo, Vector2 p, int key = WALKKEY, double tol = 10)
	{
		Vector2 d = p - mo.pos.xy;
		if (d.Length() <= tol) { Keys(); return true; }
		mo.angle = VectorAngle(d.x, d.y);
		Keys(key);
		return false;
	}

	// --- watched through every mode: old selves of RED, what is said -----------------------------------------------
	int oldRedSeen;
	string saidLog, lastSaid;
	int saidCount, refusals;
	// a frame's refusal or a door that will not move (then.zs, ajar.zs UseFrame): what the walk must never meet
	static bool Refusal(string s)
	{
		static const string no[] = { "will not", "cannot", "does not", "takes only", "has no other", "Seized", "Locked", "Rusted" };
		for (int i = 0; i < 8; i++) if (s.IndexOf(no[i]) >= 0) return true;
		return false;
	}
	void Watch()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.IsOld() && d.oldColour == 1) { oldRedSeen++; break; }
		if (h.said != "")
		{
			saidCount++;
			string s = h.said;
			s.Replace("\n", " / ");
			if (Refusal(s)) refusals++;
			lastSaid = s;
			saidLog.AppendFormat("[%d: %s] ", tic, s);
			Info(String.Format("said at %d: \"%s\"", tic, s));
			h.said = "";
		}
	}

	// --- the flood, counted --------------------------------------------------------------------------------------------
	int seenMons, lightBefore, fullBefore, lightAfter, fullAfter;
	int hallAt[5];                  // the flood in the hall at 15, 30, 45, 60 s (index 1..4)
	int aliveAt[5];
	bool FullKind(Actor a) { return a is "ChaingunGuy" || a is "Spectre" || a is "LostSoul" || a is "Cacodemon" || a is "HellKnight" || a is "Revenant"; }
	void CountFlood()
	{
		if (!fl || !fl.on) return;
		int s = level.maptime - fl.startedAt;
		for (; seenMons < fl.mons.Size(); seenMons++)
		{
			Actor a = fl.mons[seenMons];
			if (!a) continue;
			bool full = FullKind(a);
			if (s < fl.grow * 35) { if (full) fullBefore++; else lightBefore++; }
			else { if (full) fullAfter++; else lightAfter++; }
		}
		if (s > 0 && s % 525 == 0 && s / 525 <= 4)
		{
			hallAt[s / 525] = InHall();
			aliveAt[s / 525] = fl.Alive();
		}
	}
	string FloodS()
	{
		return String.Format("t=%.1fs spawned %d alive %d [vault %d, hall %d, cell %d] died %d", (level.maptime - fl.startedAt) / 35., fl.spawned, fl.Alive(),
			InFlood(AjarFlood.VAULT), InFlood(AjarFlood.HALL), InFlood(AjarFlood.CELL), fl.died);
	}

	// --- the tic --------------------------------------------------------------------------------------------------
	// --- the time label on MAP30: as before up to the capsule, empty from his first step into it on -------------------
	string labelBefore, labelLeak, labelPlaces;
	int labelLeaks;
	void LabelWatch(Actor mo)
	{
		string s = AjarTimeLabel.Text(mo);
		if (!L.noTime) { if (!L.InCapsule(mo.pos.xy)) labelBefore = s; return; }
		string r = Region(mo) .. " ";
		if (labelPlaces.IndexOf(r) < 0) labelPlaces = labelPlaces .. r;
		if (s != "") { labelLeaks++; labelLeak = String.Format("\"%s\" at %s", s, Where(mo)); }
	}
	void LabelChecks()
	{
		Check("labelUntilTheCapsule", labelBefore == "40 YEARS ON", String.Format("\"%s\"", labelBefore));
		Check("labelEmptyFromTheCapsuleOn", L.noTime && labelLeaks == 0 && labelPlaces.IndexOf("capsule") >= 0 && labelPlaces.IndexOf("night") >= 0
			&& labelPlaces.IndexOf("truecell") >= 0 && labelPlaces.IndexOf("hallF") >= 0, String.Format("%d tics with a label %s; seen empty in: %s", labelLeaks, labelLeak, labelPlaces));
	}
	// his picture's place in the night room (2026-12-25): the thirteenth room's west archway, 2,450 before the mouth, looking east
	const LABEL_ROOM = 12 * 352 - 20;
	void LabelWalk(PlayerPawn mo)
	{
		string s = AjarTimeLabel.Text(mo);
		int loads = CVar.GetCVar("ajar_done").GetInt();     // (how many games the cfg has loaded: it says so after each)
		switch (st)
		{
		case 0:     // the old cell, RED taken down: the time door open in its frame
			if (stT == 1) { mo.player.cheats |= CF_GODMODE | CF_NOTARGET; PoseAt(mo, AjarLoop.OLD_FRAME, 40); PressUse(mo); }
			if (stT == 5)
			{
				Check("labelInTheOldCell", s == "40 YEARS ON" && L.timeDoor && h.carried == red && !L.noTime, String.Format("\"%s\"; %s", s, Where(mo)));
				Go();
			}
			break;
		case 1:     // a slow step over the capsule's line
			if (L.noTime) { mo.vel = (0, 0, 0); Go(); }
			else if (stT > 200) { Check("labelAtTheFirstStep", false, Where(mo)); Done("label"); Jump(99); }
			else mo.vel.xy = Actor.AngleToVector(mo.angle, 2);
			break;
		case 2:
			Check("labelAtTheFirstStep", s == "" && L.phase == AjarLoop.BEFORE && Region(mo) == "capsule", String.Format("\"%s\"; phase %d, %s", s, L.phase, Where(mo)));
			Go();
			break;
		case 3:     // and back into the old cell
			if (stT < 30) mo.vel.xy = Actor.AngleToVector(mo.angle, -2);
			else
			{
				mo.vel = (0, 0, 0);
				Check("labelBackInTheOldCell", s == "" && L.phase == AjarLoop.BEFORE && Region(mo) == "oldcell", String.Format("\"%s\"; phase %d, %s", s, L.phase, Where(mo)));
				Info("save 1");
				Go();
			}
			break;
		case 4:     // (saved and loaded here by the cfg)
			if (loads >= 1 && stT > 5 || stT > 400)
			{
				Check("labelAfterALoadInTheOldCell", loads == 1 && s == "" && L.noTime && Region(mo) == "oldcell", String.Format("\"%s\"; loads %d, %s", s, loads, Where(mo)));
				PoseAt(mo, AjarLoop.OLD_FRAME, 40);
				Keys(WALKKEY);
				Go();
			}
			break;
		case 5:     // through the time door for good, the scene, the capsule's door
			if (L.phase == AjarLoop.CAPSULE) Keys();
			if (L.capsuleOpen) { Check("labelInTheCapsule", s == "" && Region(mo) == "capsule", String.Format("\"%s\"; %s", s, Where(mo))); Pose(mo, L.cx, L.gi - 200, 270); Keys(WALKKEY); Go(); }
			else if (stT > 900) { Check("labelInTheCapsule", false, String.Format("the capsule not open; phase %d, %s", L.phase, Where(mo))); Done("label"); Jump(99); }
			break;
		case 6:     // the night room, the picture's place
			if (L.phase == AjarLoop.NIGHT) { Pose(mo, L.nx + LABEL_ROOM, L.ny + 128, 0); Info("save 2"); Go(); }
			else if (stT > 150) { Check("labelInTheNightRoom", false, Where(mo)); Done("label"); Jump(99); }
			break;
		case 7:
			if (stT == 3) Check("labelInTheNightRoom", s == "" && Region(mo) == "night", String.Format("\"%s\"; %s", s, Where(mo)));
			if (loads >= 2 && stT > 60 || stT > 500)
			{
				Check("labelAfterALoadInTheNightRoom", loads == 2 && s == "" && L.noTime && Region(mo) == "night", String.Format("\"%s\"; loads %d, %s", s, loads, Where(mo)));
				PoseV(mo, L.T(128, -1420), 90);
				Go();
			}
			break;
		case 8:     // the true cell and MAP01's hall (posed: the walk there is modes 1 and 2)
			if (stT == 3) PoseV(mo, L.hallFO + (300, 320), 0);
			if (stT == 6) { LabelChecks(); Done("label"); Go(); }
			break;
		}
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || mo.FindInventory("LoopTestDone")) return;
		// MAP30's fought walk (mode 47; foughtwalk.zs): up to the breach the hand as before; the flood is run through, not
		// fought (it never ends); from the capsule on nothing can hurt him
		bool fought = onMap30 && AjarFoughtWalk.On();
		if (fought && L)
		{
			let fw = AjarFoughtWalk.Get();
			if (L.phase != AjarLoop.BEFORE) fw.PassOver(mo);
			else if (L.seized) fw.Pass(mo, "31 the flood, run through");
			else if (fw.Holds(mo, "31 the gallery's passage")) return;
		}
		int t = tic++;
		stT++;
		if (t == 0)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			L = AjarLoop.Get();
			fl = AjarFlood(EventHandler.Find("AjarFlood"));
			red = h.DoorOf(1);
			let f = h.FindFrame(113);
			green = f ? f.door : null;
			mode = onMap30 ? takeMode : CVar.GetCVar("ajar_autotest").GetInt();
			L.finaleShort = mode != 17 && mode != 18;   // the closing sequence a tenth as long (modes 17 and 18: at full time)
			if (onMap30) mo.player.cheats &= ~CF_NOTARGET;     // (map30test.zs's walk had it on)
			Map01Awake(true);
			Info(String.Format("start %s; %s; GREEN %s; MAP01's company %d", Where(mo), DoorS(red), DoorS(green), map01Count));
			Info(String.Format("places: old cell (%.0f,%.0f), watched (%.0f,%.0f), true (%.0f,%.0f), MAP01's hall (%.0f,%.0f), old hall (%.0f,%.0f); capsule x %.0f, glass %.0f; night (%.0f,%.0f) %.0f long; breach %d, its sector %d, gallery %.0f, %d spots",
				L.oldO.x, L.oldO.y, L.watchO.x, L.watchO.y, L.trueO.x, L.trueO.y, L.hallFO.x, L.hallFO.y, L.oldHallO.x, L.oldHallO.y, L.cx, L.gi, L.nx, L.ny, L.nlen,
				L.bLine != null, L.breachSec != null, L.galleryZ, L.slams.Size()));
		}
		Watch();
		if (onMap30) LabelWatch(mo);
		CountFlood();
		if (mode == 1 || mode == 2) WeaponWatch(mo);
		if (mode == 1) TheWalk(mo);
		else if (mode == 2) KilledInCell(mo);
		else if (mode == 3 || mode == 8) KilledOutside(mo);
		else if (mode == 4) InTheOpening(mo);
		else if (mode == 5) Pictures(mo, t);
		else if (mode == 6) SameView(mo, t);
		else if (mode == 7) T1Mouth(mo);
		else if ((mode >= 9 && mode <= 11) || mode == 13) Measure(mo);
		else if (mode == 12) RuinWalk(mo);
		else if (mode == 14) RuinViews(mo, t);
		else if (mode == 15) SlowDoors(mo);
		else if (mode >= 16 && mode <= 18) Finale(mo, t);
		else if (mode == 19) TrapSearch(mo);
		else if (mode == 20) EndStep(mo);
		else if (mode == 21) EndViews(mo, t);
		else if (mode == 22) MouthViews(mo, t);
		else if (mode == 23) LabelWalk(mo);
		if (mode == 13) TrackFlood();
		Drive(mo);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		let mo = players[consoleplayer].mo;
		if (!Testing() || !tic || (mo && mo.FindInventory("LoopTestDone"))) return;
		if (mode == 1 || mode == 2)
		{
			// after the closing sequence (short): its length after THE END, then on to the title (MAP30) or LOOP again
			int len = L.finale ? L.finale.Length() : -99;
			Check("levelLeft", L.phase == AjarLoop.ENDED && NextOk(e.NextMap) && tic - endTic >= len - 2 && tic - endTic <= len + 3,
				String.Format("%d tics after THE END (the sequence %d), next %s", tic - endTic, len, e.NextMap));
			Check("noOldSelfOfRed", oldRedSeen == 0, String.Format("tics with an old RED: %d", oldRedSeen));
			if (onMap30) LabelChecks();
			Check("nothingRefused", refusals == 0, String.Format("%d refusals in %d said: %s", refusals, saidCount, saidLog));
			Done(mode == 1 ? "walk" : "killedInCell");
		}
		else if (mode >= 16 && mode <= 18) FinaleLeft(e);
		else if (summary == "") Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
		if (mo) mo.GiveInventory("LoopTestDone", 1);
	}

	// === the walk's pieces ===========================================================================================
	void StartChecks(PlayerPawn mo)
	{
		Check("startOnTheStreet", Region(mo) == "street" && (onMap30 ? Near(mo.pos.z, 160, 0.5) : Facing(mo, 90)), Where(mo));
		Check("startRedHungInOldCellOntoItsFarSideAfter", red.frame == F(AjarLoop.OLD_FRAME) && red.args[0] == AjarLoop.OLD_FAR && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.OLD_FAR)
			&& LinkedTo(AjarLoop.OLD_FAR, AjarLoop.OLD_FRAME) && !red.IsOld(), DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME));
		Check("startGreenOldIn113OntoTheVault", green && green.IsOld() && green.oldColour == 3 && LinkedTo(113, 263) && LinkedTo(263, 113),
			DoorS(green) .. "; " .. LineS(113));
		Check("startOneRed", CountRed() == 1, String.Format("%d", CountRed()));
		Check("startShut", Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX) && Walled(AjarLoop.NIGHT_WEST, AjarLoop.TIME_TEX) && Walled(AjarLoop.RED_FAR, "AJDR1")
			&& Walled(101, "AJFRAME") && Walled(AjarLoop.WATCH_FRAME, "AJFRAME") && Walled(114, "AJFRAME"), LineS(AjarLoop.CAPSULE_DOOR) .. "; " .. LineS(AjarLoop.RED_FAR) .. "; " .. LineS(114));
		Check("startMouthOpen", LinkedTo(AjarLoop.NIGHT_MOUTH, AjarLoop.CELL_SOUTH), LineS(AjarLoop.NIGHT_MOUTH));
		Sector b = L.breachSec;
		Check("startBreachOpen", b && L.bLine && !L.seized && b.CenterCeiling() - b.CenterFloor() == 64 && b.CenterFloor() == 160 && !(L.bLine.flags & Line.ML_BLOCKING) && L.slams.Size() == SlamsWanted(),
			b ? String.Format("floor %.0f ceiling %.0f; spots %d", b.CenterFloor(), b.CenterCeiling(), L.slams.Size()) : "no breach");
		Check("startNoFlood", fl && !fl.on && fl.spawned == 0 && fl.placed && fl.greenFar == 263 && fl.redFar == AjarLoop.OLD_FAR, fl ? fl.Settings() : "no flood");
		// MAP01's company in the true cell's hall: 5, at skill 1 the generator's 3 (task map30-end: the walk run at skills 1 and 2)
		Check("startCompany", map01Count == (AjarLoop.SkillIndex() == 0 ? 3 : 5) && Map01Awake() == 0 && RegionCount("oldhall") + RegionCount("gallery") + RegionCount("pit") == 0,
			String.Format("MAP01's %d; the old hall %d", map01Count, RegionCount("oldhall") + RegionCount("gallery") + RegionCount("pit")));
	}

	// onto the first step from the side, up the steps, through the breach onto the gallery: Seize (mode 1)
	int walkSt;
	bool UpAndIn(PlayerPawn mo)
	{
		switch (walkSt)
		{
		case 0:     // beside the first step, on the street
			if (Toward(mo, OH(-150, 474), WALKKEY, 6)) walkSt = 1;
			else if (stT > 300) { Check("toTheSteps", false, Where(mo)); walkSt = 9; }
			break;
		case 1:     // onto it
			if (Toward(mo, OH(-64, 474), WALKKEY, 6)) { walkSt = 2; Info("on the first step: " .. Where(mo)); }
			else if (stT > 450) { Check("ontoTheFirstStep", false, Where(mo)); walkSt = 9; }
			break;
		case 2:     // up to the landing
			if (Toward(mo, OH(-64, 736), WALKKEY, 6))
			{
				Check("upTheStepsToTheLanding", Near(mo.pos.z, 160, 0.5) && Region(mo) == "street", Where(mo));
				walkSt = 3;
			}
			else if (stT > 700) { Check("upTheStepsToTheLanding", false, Where(mo)); walkSt = 9; }
			break;
		case 3:     // east through the breach
			if (L.seized || Toward(mo, OH(80, 736), WALKKEY, 4))
			{
				Keys();
				Check("throughTheBreachOntoTheGallery", L.seized && Region(mo) == "gallery" && L.PastBreach(mo) >= AjarLoop.STEP_IN && L.PastBreach(mo) < AjarLoop.STEP_IN + 10 && !h.carried,
					Where(mo) .. String.Format(", %.1f past the breach", L.PastBreach(mo)));
				walkSt = 10;
				return true;
			}
			else if (stT > 900) { Check("throughTheBreachOntoTheGallery", false, Where(mo)); walkSt = 9; return true; }
			break;
		}
		return walkSt == 9;
	}

	// after Seize: the walls heard, the breach's own down (checked once it is due)
	bool breachChecked;
	void BreachChecks(PlayerPawn mo)
	{
		int n = SlamsWanted(), due = n * AjarLoop.SLAM_TICS;
		if (breachChecked || !L.seized || level.maptime < L.seizedAt + due + 20) return;
		breachChecked = true;
		Sector b = L.breachSec;
		Line bl = L.bLine;
		Side sd = bl.frontsector == b ? bl.sidedef[1] : bl.sidedef[0];
		Check("wallsHeardDownTheStreet", L.slamsHeard == n, String.Format("%d of %d", L.slamsHeard, n));
		// each heard where he stood (the engine's distance model, AjarLoop.Heard), the farthest first and fainter than the next
		string heard = "";
		bool louder = L.slamHeard.Size() == n;
		for (int i = 0; i < L.slamHeard.Size(); i++)
		{
			heard.AppendFormat(" %.2f", L.slamHeard[i]);
			if (L.slamHeard[i] < 0.2 || (i > 0 && L.slamHeard[i] <= L.slamHeard[i - 1])) louder = false;
		}
		Check("eachWallHeardNearerLouder", louder, String.Format("heard at%s (attenuation %.2f)", heard, AjarLoop.SLAM_ATTEN));
		// the floor come up to the ceiling (224): Doom's stone in the hole only (the gallery side's lower, 160..224), the
		// gallery's own wall over it as before (its upper, 224 up)
		Check("breachWallDown", L.breachShut && b.CenterCeiling() == b.CenterFloor() && b.CenterCeiling() == 224 && (bl.flags & Line.ML_BLOCKEVERYTHING) && (bl.flags & Line.ML_SOUNDBLOCK)
			&& TexMan.GetName(sd.GetTexture(Side.bottom)) ~== AjarLoop.STONE && TexMan.GetName(sd.GetTexture(Side.top)) ~== "AJ30HS"
			&& L.breachShutAt - L.seizedAt >= due && L.breachShutAt - L.seizedAt <= due + 10,
			String.Format("shut %d, %d tics after Seize (waited %d), floor %.0f up to ceiling %.0f, gallery side %s under %s", L.breachShut, L.breachShutAt - L.seizedAt, L.breachWaited,
				b.CenterFloor(), b.CenterCeiling(), TexMan.GetName(sd.GetTexture(Side.bottom)), TexMan.GetName(sd.GetTexture(Side.top))));
		// its pace and crowd by skill (loop.zs FloodSettings): 52 and 15 at skill 1, 44 and 23 at 2, 35 and 30 at 3 and 4
		int k = AjarLoop.SkillIndex();
		Check("floodOn", fl.on && fl.startedAt == L.seizedAt && fl.mix == 3 && fl.period == AjarLoop.FloodPeriod(k) && fl.cap == AjarLoop.FloodCap(k) && fl.lead == 1 && fl.grow == 30
			&& fl.period == (k == 0 ? 52 : k == 1 ? 44 : 35) && fl.cap == (k == 0 ? 15 : k == 1 ? 23 : 30), String.Format("skill %d: %s", k + 1, fl.Settings()));
	}

	// off the gallery into the hall, across to RED's far side, into the old cell (walkSt 10..)
	int runAt, runHealth;
	bool IntoOldCell(PlayerPawn mo, int key = WALKKEY)
	{
		switch (walkSt)
		{
		case 10:    // south off the edge
			if (Region(mo) == "oldhall" && mo.pos.z < 1) { walkSt = 11; Info("dropped into the hall: " .. Where(mo)); }
			else { mo.angle = 270; Keys(key); }
			if (stT > 200) { Check("dropIntoTheHall", false, Where(mo)); walkSt = 19; }
			break;
		case 11:    // to RED's far side, then into it
			if (Toward(mo, OH(48, 320), key, 4)) walkSt = 12;
			else if (stT > 500) { Check("acrossToRed", false, Where(mo)); walkSt = 19; }
			break;
		case 12:    // west into its recess, held on its middle
			if (Region(mo) == "oldcell") { Keys(); walkSt = 13; return true; }
			Toward(mo, OH(-64, 320), key, 0);
			if (stT > 700) { Check("throughRedIntoOldCell", false, Where(mo)); walkSt = 19; return true; }
			break;
		}
		return walkSt == 19;
	}

	void CountShut()
	{
		Map01Awake();
		if (!L.capsuleOpen && Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX)) shutTics++;
		if (!L.capsuleOpen && !Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX)) openBefore++;
	}

	// --- the figure's going, from the capsule ------------------------------------------------------------------------
	// ajarend.py: the capsule's floor RISE, its glass (cx -+ 80, sill 8, top 120) from y gi to gi + 16; the watched
	// frame's doorway W(96..160), 96 high, y W(-1244) to the portal at W(-1228), and on its far side RED's recess (16
	// deep) in MAP01's hall's west wall (y 288..352): unfolded, the doorway a tube to W(-1212), then the hall.
	const RISE = 64;
	const EYE = 41;
	Actor probe;
	Vector2 Unfold(Vector2 hp) { Vector2 q = hp - L.hallFO; return (L.watchO.x + 128 - (q.y - 320), L.watchO.y - 1228 + (q.x + 16)); }
	static double, double At(Vector3 e, Vector3 q, double y) { double t = (y - e.y) / (q.y - e.y); return e.x + t * (q.x - e.x), e.z + t * (q.z - e.z); }
	// how far inside every opening the sight line e-q (q unfolded) runs: > 0 seen
	double Margin(Vector3 e, Vector3 q)
	{
		double m = 1e9, x, z;
		double wx = L.watchO.x, wy = L.watchO.y;
		for (int i = 0; i < 4; i++)
		{
			double y = i == 0 ? L.gi : i == 1 ? L.gi + 16 : i == 2 ? wy - 1244 : wy - 1212;
			[x, z] = At(e, q, y);
			if (i < 2) m = min(m, min(min(x - (L.cx - 80), L.cx + 80 - x), min(z - (RISE + 8), RISE + 120 - z)));
			else m = min(m, min(min(x - (wx + 96), wx + 160 - x), min(z, 96 - z)));
		}
		return m;
	}
	// a point of the figure's box: corner k (of four), height j (feet, middle, head)
	Vector3 BoxPoint(Vector2 hp, int k, int j) { Vector2 c = hp + ((k & 1) ? 16 : -16, (k & 2) ? 16 : -16); return (Unfold(c), j == 0 ? 1 : j == 1 ? 28 : 55); }
	Vector3 EyeAt(int i, int j) { return (L.cx - 96 + 16 * i, L.gi - 16 - 16 * j, RISE + EYE); }
	// the worst (largest) margin from every eye place to every point of the box at hp (MAP01's hall)
	double Worst(Vector2 hp)
	{
		double w = -1e9;
		for (int i = 0; i <= 12; i++) for (int j = 0; j <= 13; j++)
		{
			Vector3 e = EyeAt(i, j);
			for (int k = 0; k < 4; k++) for (int n = 0; n < 3; n++) w = max(w, Margin(e, BoxPoint(hp, k, n)));
		}
		return w;
	}
	// the engine's sight lines from every eye place to every point of the box at hp: how many reach it
	int traced;
	int SeenByTrace(Vector2 hp)
	{
		if (!probe) probe = Actor.Spawn("LoopEye", (L.cx, L.gi - 16, RISE));
		int seen = 0;
		traced = 0;
		for (int i = 0; i <= 12; i++) for (int j = 0; j <= 13; j++)
		{
			Vector3 e = EyeAt(i, j);
			probe.SetOrigin((e.xy, RISE), false);
			for (int k = 0; k < 4; k++) for (int n = 0; n < 3; n++)
			{
				Vector3 d = BoxPoint(hp, k, n) - e;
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
		if (!f || L.step != 8 || !L.InHallF(f.pos.xy)) return;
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
		Name rw = p.ReadyWeapon ? p.ReadyWeapon.GetClassName() : 'none';
		Name pw = !p.PendingWeapon ? 'none' : p.PendingWeapon == WP_NOCHANGE ? 'nochange' : p.PendingWeapon.GetClassName();
		Name aw = L.putAway ? L.putAway.GetClassName() : 'none';
		string ws = String.Format("ready %s, pending %s, sprite at %.1f; put away %s", rw, pw, psp ? psp.y : -1, aw);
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
			Check("sceneFigureAppears", f && (f.pos.xy - L.W(128, -1420)).Length() < 0.5 && Facing(f, 90) && L.scene >= 35 && L.scene <= 37
				&& f.sprite == Actor.GetSpriteIndex("PLAY") && f.translation == mo.translation && f.alpha == 1 && f.GetRenderStyle() == STYLE_Normal, at);
		else if (L.step == 3) Check("sceneFigureAtRed", f && (f.pos.xy - L.W(60, -1294)).Length() < 0.5, at);
		else if (L.step == 4)
			Check("sceneFigureTakesRed", f && red.carried && red.bInvisible && !red.frame && h.carried != red && L.pack && !L.pack.bInvisible
				&& L.pack.sprite == Actor.GetSpriteIndex("AJD1"), at);
		else if (L.step == 6)
		{
			Check("sceneFigureAtFrame", f && (f.pos.xy - L.W(128, -1270)).Length() < 0.5 && L.pack && !L.pack.bInvisible, at);
			Vector2 side = f ? f.pos.xy + Actor.AngleToVector(f.angle + 90, AjarLoop.PACK_SIDE) : (0, 0);
			Check("redCarriedAtItsLeftSide", f && L.pack && L.pack.bWallSprite && (L.pack.pos.xy - side).Length() < 0.5 && Facing(L.pack, f.angle + 90, 0.5)
				&& L.pack.pos.x < f.pos.x - 10, String.Format("the panel at (%.1f,%.1f) facing %.1f, the figure %s", L.pack.pos.x, L.pack.pos.y, L.pack.angle, Where(f)));
		}
		else if (L.step == 7)
			Check("sceneFigureHangsRedOntoMap01sHall", red.frame == F(AjarLoop.WATCH_FRAME) && red.args[0] == AjarLoop.RED_FAR && LinkedTo(AjarLoop.WATCH_FRAME, AjarLoop.RED_FAR)
				&& LinkedTo(AjarLoop.RED_FAR, AjarLoop.WATCH_FRAME) && Walled(AjarLoop.OLD_FAR, "AJDR1") && !red.bInvisible && L.pack && L.pack.bInvisible,
				at .. "; " .. LineS(AjarLoop.WATCH_FRAME) .. "; " .. LineS(AjarLoop.OLD_FAR));
		else if (L.step == 9)
		{
			Vector2 last = L.figLast.xy - L.hallFO;
			Check("sceneFigureOutIntoMap01Hall", !L.fig && L.figGone && L.InHallF(L.figLast.xy) && last.x > 150 && last.y < 240 && L.blocked == 0,
				String.Format("scene %d: gone at (%.1f,%.1f), walked %.0f, blocked %d", L.scene, L.figLast.x, L.figLast.y, L.walked, L.blocked));
			int seen = SeenByTrace(L.figLast.xy);
			double w = Worst(L.figLast.xy);
			Check("figureGoneUnseen", seen == 0 && w < 0, String.Format("sight lines reaching it %d of %d; worst margin %.2f", seen, traced, w));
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
		Vector2 tc = L.trueO;
		switch (st)
		{
		case 100:   // behind the pane, the scene to its end
			if (stT == 1)
			{
				if (!(mo.player.cheats & CF_FROZEN)) Pose(mo, L.cx, L.gi - 20, 90);
				lastStep = L.step;
				Check("floodHeldInTheCapsule", fl.held, FloodS());
			}
			WatchScene(mo);
			if (L.step >= 10) Go();
			else if (stT > 450) { Check("sceneEnds", false, String.Format("step %d at scene %d", L.step, L.scene)); Go(); }
			break;
		case 101:   // out by the capsule's door into the night room's west end
			if (stT == 1) { Pose(mo, L.cx, L.gi - 200, 270); Keys(WALKKEY); firstNightX = 0; }
			if (Region(mo) == "night" && !firstNightX) { firstNightX = mo.pos.x; firstNightAngle = mo.angle; }
			if (L.phase == AjarLoop.NIGHT)
			{
				Keys();
				Check("nightRoomEnteredAtItsWestEnd", firstNightX >= L.nx - 16 && firstNightX < L.nx + 20 && Facing(mo, 0, 0.5) && !h.carried,
					String.Format("first at x %.2f facing %.2f; hand %s", firstNightX, firstNightAngle, Hand()));
				Go();
			}
			else if (stT > 120) { Check("nightRoomEnteredAtItsWestEnd", false, Where(mo)); Go(); }
			break;
		case 102:
			if (stT == 2)
			{
				Check("capsuleDoorShutBehindHim", Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX) && Walled(AjarLoop.NIGHT_WEST, AjarLoop.TIME_TEX), LineS(AjarLoop.CAPSULE_DOOR) .. "; " .. LineS(AjarLoop.NIGHT_WEST));
				Check("redLeansAtRedLeans", Leans(red, L.T(AjarLoop.RED_X, AjarLoop.RED_Y)) && red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("frame101Empty", !F(101).door && Walled(101, "AJFRAME") && Walled(AjarLoop.RED_FAR, "AJDR1"), LineS(101) .. "; " .. LineS(AjarLoop.RED_FAR));
				Check("watchedFrameEmpty", !F(AjarLoop.WATCH_FRAME).door, LineS(AjarLoop.WATCH_FRAME));
				Go();
			}
			break;
		case 103:   // east along the runner, into the mouth
			if (stT == 1) { Pose(mo, L.nx + 60, L.ny + 128, 0); Keys(WALKKEY); }
			if (Region(mo) == "truecell")
			{
				// the mouth leaves him at the south wall (y -1500..-1480), facing north, and he walks on (nothing set: loop.zs)
				Check("throughTheMouthIntoTheCell", Facing(mo, 90, 0.5) && Near(mo.pos.x - tc.x, 128, 1) && mo.pos.y - tc.y > -1500 && mo.pos.y - tc.y < -1480, Where(mo));
				Go();
			}
			else if (stT > 200 + int(L.nlen / 5)) { Check("throughTheMouthIntoTheCell", false, Where(mo)); Go(); }     // (a walk: about 8 a tic)
			break;
		case 104:   // two steps on, and he stops
			if (fwd && mo.pos.y - tc.y >= -1424) { Keys(); mo.vel = (0, 0, 0); }
			if (stT == 40)
			{
				Check("twoStepsInOnMap01sStartFacingNorth", Near(mo.pos.x - tc.x, 128, 1) && Facing(mo, 90, 0.5) && mo.pos.y - tc.y >= -1430 && mo.pos.y - tc.y <= -1410, Where(mo));
				Go();
			}
			break;
		case 105:   // no way back: south into the wall, walking; no sight to the night room
			if (stT == 1)
			{
				PoseV(mo, L.T(128, -1420), 270);
				Keys(WALKKEY);
				marker = Actor.Spawn("LoopDummy", (L.nx + L.nlen - 160, L.ny + 128, 0));
			}
			if (stT == 40)
			{
				Keys();
				Check("noWayBack", Region(mo) == "truecell" && mo.pos.y - tc.y >= -1500 + 15.9 && mo.pos.y - tc.y < -1480, Where(mo));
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
		case 106:   // RED taken (USE at it) and hung in frame 101 (USE at the frame): no refusal, no old self
			if (stT == 1)
			{
				Check("map01AsleepUntilHung", Map01Awake() == 0 && map01MaxAwake == 0, String.Format("%d of %d woken at most", map01MaxAwake, map01Count));
				Vector2 p = L.T(AjarLoop.RED_X + 24, AjarLoop.RED_Y - 40);
				Vector2 d = L.T(AjarLoop.RED_X, AjarLoop.RED_Y) - p;
				Pose(mo, p.x, p.y, VectorAngle(d.x, d.y));
				PressUse(mo);
			}
			if (stT == 3) Check("redTaken", h.carried == red, DoorS(red));
			if (stT == 4) { PoseAt(mo, 101, 40); PressUse(mo); }
			if (stT == 6)
			{
				Check("redHungIn101", red.frame == F(101) && red.args[0] == AjarLoop.RED_FAR && LinkedTo(101, AjarLoop.RED_FAR) && LinkedTo(AjarLoop.RED_FAR, 101) && L.phase == AjarLoop.HUNG && !h.carried,
					DoorS(red) .. "; " .. LineS(101));
				Check("noOldSelfOfRedAfterTheHang", CountOld(1) == 0 && Walled(AjarLoop.OLD_FRAME, "AJFRAME") && Walled(AjarLoop.WATCH_FRAME, "AJFRAME"), String.Format("old REDs %d", CountOld(1)));
				Go();
			}
			break;
		case 107:   // the step through RED, and on into the hall: THE END 192 past RED's far side
			if (stT == 1) { PoseV(mo, L.T(128, -1340), 90); Keys(WALKKEY); crossedAt = 0; notBuddha = 0; }
			if (!crossedAt && Region(mo) == "hallF") { crossedAt = tic; Info(String.Format("into the hall at tic %d: %s, buddha %d, health %d", stT, Where(mo), mo.bBuddha, mo.health)); }
			if (crossedAt && L.phase == AjarLoop.HUNG && !mo.bBuddha) notBuddha++;
			if (mode == 2 && crossedAt && !hitInHall && mo.pos.x - L.hallFO.x >= 64 && L.phase == AjarLoop.HUNG)
			{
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
				Check("theEnd192IntoTheHall", Region(mo) == "hallF" && mo.pos.x - L.hallFO.x >= AjarLoop.STEP_ON && mo.pos.x - L.hallFO.x < AjarLoop.STEP_ON + 10 && Near(mo.pos.y - L.hallFO.y, 320, 4),     // (4: one run in three of MAP30's walk had him 1.14 off the line, 2026-12-12; the claim is the 192)
					String.Format("%s, %d tics after he crossed", Where(mo), tic - crossedAt));
				Check("notKillableOnTheSteps", crossedAt && notBuddha == 0 && mo.health > 0, String.Format("buddha off %d tics in the hall; health %d at THE END", notBuddha, mo.health));
				Check("theEndShown", L.caption == "THE END", L.caption);
				Check("theme45AtTheEnd", L.finale && L.finale.music == "AJM_ENE2" && L.music == "AJM_ENA1" && L.musicAt == L.arrivedAt,
					String.Format("the end's %s; MAP01's piece %s since %d; the engine's %s", L.finale ? L.finale.music : "no sequence", L.music, L.musicAt, musplaying.name));
				Check("heldFrozen", (mo.player.cheats & CF_TOTALLYFROZEN) && level.isFrozen(), String.Format("cheats %x, frozen %d", mo.player.cheats, level.isFrozen()));
				heldAt = mo.pos;
				let it = ThinkerIterator.Create("Actor");
				Actor a;
				while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && Region(a) == "hallF") { heldMonster = a; break; }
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
					String.Format("%s; a monster %s", Where(mo), heldMonster ? Where(heldMonster) : "none"));
				Go();
			}
			break;
		case 110:   // (mode 2) back into the cell from the hall: nothing happens, and he can be hurt again
			if (stT == 1) { Pose(mo, mo.pos.x, mo.pos.y, 180); Keys(WALKKEY); }
			if (Region(mo) == "truecell" && mo.pos.y - tc.y < -1300)
			{
				Keys();
				Check("backInTheCellNothingHappens", L.phase == AjarLoop.HUNG && L.caption == "" && !mo.bBuddha && !level.isFrozen(), String.Format("%s, phase %d, buddha %d", Where(mo), L.phase, mo.bBuddha));
				Jump(107);
			}
			else if (stT > 120) { Check("backInTheCellNothingHappens", false, Where(mo)); Jump(107); }
			break;
		}
	}

	int CountRed()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		int n = 0;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 1 || (d.IsOld() && d.oldColour == 1)) n++;
		return n;
	}
	int CountOld(int colour)
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		int n = 0;
		while (d = AjarDoor(di.Next())) if (d.IsOld() && d.oldColour == colour) n++;
		return n;
	}

	// === MODE=1: the whole walk ======================================================================================
	int lastFloodLog;
	void TheWalk(PlayerPawn mo)
	{
		if (st >= 100) { FromCapsule(mo); return; }
		bool fought = AjarFoughtWalk.On();
		if (L.phase == AjarLoop.BEFORE && !fought) mo.player.cheats |= CF_GODMODE;
		else mo.player.cheats &= ~CF_GODMODE;
		BreachChecks(mo);
		if (fl.on && !fl.held && level.maptime - lastFloodLog >= 35) { lastFloodLog = level.maptime; Info("flood " .. FloodS() .. "; he " .. Where(mo)); }
		switch (st)
		{
		case 0:
			if (stT == 1) { StartChecks(mo); Go(); }
			break;
		case 1:     // to the steps, up, through the breach
			if (UpAndIn(mo)) Go();
			break;
		case 2:     // off the gallery, across, into the old cell
			if (IntoOldCell(mo))
			{
				Check("throughRedIntoOldCell", Region(mo) == "oldcell" && Facing(mo, 270, 10) && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.OLD_FAR),
					Where(mo) .. String.Format(", %.1f s after Seize; ", (level.maptime - L.seizedAt) / 35.) .. LineS(AjarLoop.OLD_FRAME) .. "; flood " .. FloodS());
				Go();
			}
			break;
		case 3:     // RED taken down, by USE at the frame from the cell
			if (stT == 2) { PoseAt(mo, AjarLoop.OLD_FRAME, 40); PressUse(mo); }
			if (stT == 5)
			{
				Line lf = Ln(AjarLoop.OLD_FRAME);
				Check("redTakenDown", h.carried == red && !red.frame && red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("timeDoorInTheSameFrame", L.timeDoor && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR) && (lf.flags & Line.ML_BLOCKMONSTERS), LineS(AjarLoop.OLD_FRAME));
				Check("oldHallShutOut", Walled(AjarLoop.OLD_FAR, "AJDR1"), LineS(AjarLoop.OLD_FAR));
				Info(String.Format("set clear of the opening: %d; the flood in the hall %d, monsters in the old cell %d", L.cleared, InHall(), RegionCount("oldcell")));
				Go();
			}
			break;
		case 4:     // walked through the time door
			if (stT == 1) { PoseAt(mo, AjarLoop.OLD_FRAME, 40); Keys(WALKKEY); }
			if (Region(mo) == "capsule" && L.phase == AjarLoop.CAPSULE) { Keys(); Go(); }     // (arrived: clear of the door)
			else if (stT > 60) { Check("intoTheCapsule", false, Where(mo)); Go(); }
			break;
		case 5:
			if (stT == 2)
			{
				Check("intoTheCapsule", L.phase == AjarLoop.CAPSULE && Facing(mo, 90, 0.5), Where(mo));
				Check("map01sPieceFromTheCapsule", L.music == AjarLoop.CAPSULE_MUSIC && L.music == "AJM_ENA1" && L.musicAt == L.arrivedAt && L.arrivedAt > 0,
					String.Format("asked %s at %d, arrived at %d; the level's %s, the engine's %s", L.music, L.musicAt, L.arrivedAt, level.Music, musplaying.name));
				Check("redLeftHisHands", !h.carried && Leans(red, L.W(AjarLoop.RED_X, AjarLoop.RED_Y)), DoorS(red));
				Check("redGivenItsOtherFarSide", red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("timeDoorShutBehindHim", Walled(AjarLoop.OLD_FRAME, "AJFRAME") && !(Ln(AjarLoop.OLD_FRAME).flags & Line.ML_BLOCKMONSTERS) && !L.timeDoor, LineS(AjarLoop.OLD_FRAME));
				Check("notRescued", !L.rescued && (mo.health == 100 || fought), String.Format("health %d", mo.health));
				Check("breachChecked", breachChecked, "");
				Jump(100);
			}
			break;
		}
	}

	// real damage from one of the flood (whose blow it would be), or from nothing
	int hurts;
	void Hurt(PlayerPawn mo, int amount)
	{
		Actor src = null;
		for (int i = 0; fl && i < fl.mons.Size() && !src; i++) if (fl.mons[i] && fl.mons[i].health > 0) src = fl.mons[i];
		mo.DamageMobj(src, src, amount, 'Melee');
		hurts++;
	}

	// posed onto the gallery, 80 past the breach: Seize
	void OntoGallery(PlayerPawn mo) { PoseV(mo, OH(80, 736), 300); }

	// === MODE=2: killed in the old cell ==============================================================================
	void KilledInCell(PlayerPawn mo)
	{
		if (st >= 100) { FromCapsule(mo); return; }
		switch (st)
		{
		case 0:
			if (stT == 1) OntoGallery(mo);
			if (stT == 3) { Check("seizedOnTheGallery", L.seized && Region(mo) == "gallery", Where(mo)); Go(); }
			break;
		case 1:
			if (stT == 1)
			{
				PoseV(mo, OC(128, -1300), 90);
				Check("redStillHangs", red.frame == F(AjarLoop.OLD_FRAME) && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.OLD_FAR), DoorS(red));
			}
			if (!L.rescued && stT % 4 == 2) Hurt(mo, 12);
			if (!L.rescued && mo.health < 1) { Check("neverKilledInCell", false, String.Format("health %d", mo.health)); Go(); }
			else if (L.rescued)
			{
				Check("rescuedIntoTheCapsule", Region(mo) == "capsule" && mo.health == AjarLoop.RESCUE_HEALTH && L.phase == AjarLoop.CAPSULE,
					String.Format("%s, health %d, after %d blows", Where(mo), mo.health, hurts));
				Check("shapeLeftWhereHeFell", L.snatch && L.InOld(L.fellAt.xy) && L.snatch.pos.xy == L.fellAt.xy && L.snatch.sprite == mo.sprite,
					String.Format("fell at (%.1f,%.1f)", L.fellAt.x, L.fellAt.y));
				Check("heldAMoment", (mo.player.cheats & CF_FROZEN) != 0, "");
				Check("redOffTheFrameToTheWatchedCell", Leans(red, L.W(AjarLoop.RED_X, AjarLoop.RED_Y)) && red.args[0] == AjarLoop.RED_FAR, DoorS(red));
				Check("oldFrameAndHallShut", Walled(AjarLoop.OLD_FRAME, "AJFRAME") && Walled(AjarLoop.OLD_FAR, "AJDR1"), LineS(AjarLoop.OLD_FRAME) .. "; " .. LineS(AjarLoop.OLD_FAR));
				Go();
			}
			else if (stT > 600) { Check("rescuedIntoTheCapsule", false, String.Format("%s, health %d", Where(mo), mo.health)); Go(); }
			break;
		case 2:
			CountShut();
			if (stT == 36) { Check("freeAfterASecond", !(mo.player.cheats & CF_FROZEN), ""); Jump(100); }
			break;
		}
	}

	// === MODE=3 (on the gallery) and MODE=8 (in the hall): killed ====================================================
	void KilledOutside(PlayerPawn mo)
	{
		string where = mode == 3 ? "gallery" : "oldhall";
		switch (st)
		{
		case 0:
			if (stT == 1) OntoGallery(mo);
			if (stT == 3) { Check("seized", L.seized, Where(mo)); Go(); }
			break;
		case 1:
			if (stT == 1 && mode == 8) PoseV(mo, OH(300, 320), 0);
			if (mo.health > 0 && stT % 4 == 2) Hurt(mo, 12);
			if (mo.health <= 0 || stT > 600)
			{
				Check(mode == 3 ? "killedOnTheGallery" : "killedInTheHall", mo.health <= 0 && mo.player.playerstate == PST_DEAD && !L.rescued && Region(mo) == where && L.phase == AjarLoop.BEFORE,
					String.Format("%s, health %d, after %d blows", Where(mo), mo.health, hurts));
				Done("outside");
				Go();
			}
			break;
		}
	}

	// === MODE=4: GREEN's words; RED off the frame with things in the opening ========================================
	Actor inOpening, overFar, inside1, inside2;
	int healthAtTake, saidBeforeTake;
	bool Stuck(Actor a)
	{
		if (!a) return false;
		return !a.TestMobjLocation() || !a.CheckPosition(a.pos.xy);
	}
	void InTheOpening(PlayerPawn mo)
	{
		switch (st)
		{
		case 0:     // GREEN: USE at it, twice
			if (stT == 1) OntoGallery(mo);
			if (stT == 3) { mo.player.cheats |= CF_NOTARGET | CF_GODMODE; PoseFacing(mo, Off(113, 40), Mouth(113)); PressUse(mo); }
			if (stT == 5)
			{
				string s = saidLog;
				Check("greenRustedFortyYears", s.IndexOf("Rusted to its frame. Forty years.") >= 0 && F(113).door == green && !h.carried && LinkedTo(113, 263), s .. "; " .. DoorS(green));
				PressUse(mo);
			}
			if (stT == 7)
			{
				// the second time the short words (ajar.zs UseFrame says the years once)
				Check("greenRustedAgain", lastSaid.IndexOf("Rusted to its frame.") == 0 && F(113).door == green && !h.carried && LinkedTo(113, 263), saidLog);
				Go();
			}
			break;
		case 1:
			if (stT == 1)
			{
				Pose(mo, L.oldO.x + 128, L.oldO.y - 1320, 90);
				Vector2 m = Mouth(AjarLoop.OLD_FRAME) + Inward(AjarLoop.OLD_FRAME) * 8;     // its box over the frame's line
				inOpening = Actor.Spawn("DoomImp", (m, FloorAt(m)));
				inOpening.angle = 270;
				inside1 = Actor.Spawn("DoomImp", (OC(40, -1440), FloorAt(OC(40, -1440))));
				inside2 = Actor.Spawn("DoomImp", (OC(216, -1440), FloorAt(OC(216, -1440))));
				inside1.angle = 90;
				inside2.angle = 90;
				Info(String.Format("in the opening: %s", Where(inOpening)));
			}
			if (stT == 2 || stT == 5) Info(String.Format("tic %d: in the opening %s; over the far side %s; cleared %d", stT, Where(inOpening), Where(overFar), L.cleared));
			if (stT == 3)
			{
				Vector2 q = Mouth(AjarLoop.OLD_FAR) + Inward(AjarLoop.OLD_FAR) * 8;
				overFar = Actor.Spawn("DoomImp", (q, FloorAt(q)));
				overFar.angle = 0;
				Info("over the old hall's far side, put there at the take: " .. Where(overFar));
				saidBeforeTake = saidCount;
				F(AjarLoop.OLD_FRAME).Activate(mo);
				healthAtTake = mo.health;
			}
			if (stT == 6)
			{
				Check("openingRedTaken", h.carried == red && L.timeDoor && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR), DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME));
				// from the gallery on the tutorial's words are not said (ajar.zs actsQuiet): RED taken down in silence,
				// where GREEN's refusal above was said
				Check("redTakenInSilenceAfterSeize", L.seized && h.actsQuiet && saidCount == saidBeforeTake && saidLog.IndexOf("Rusted to its frame") >= 0,
					String.Format("said since the take: %d; %s", saidCount - saidBeforeTake, saidLog));
				Check("openingSetClearOnTheHallsSide", Region(inOpening) == "oldhall" && !Stuck(inOpening), Where(inOpening) .. String.Format("; cleared %d", L.cleared));
				Check("overFarSideSetClear", Region(overFar) == "oldhall" && !Stuck(overFar), Where(overFar));
				Check("insideStayInCell", Region(inside1) == "oldcell" && Region(inside2) == "oldcell" && !Stuck(inside1) && !Stuck(inside2), Where(inside1) .. "; " .. Where(inside2));
				mo.player.cheats &= ~(CF_NOTARGET | CF_GODMODE);
				inside1.target = mo;
				inside2.target = mo;
				inside1.SetState(inside1.SeeState);
				inside2.SetState(inside2.SeeState);
				Go();
			}
			break;
		case 2:
			if (stT == 140)
			{
				Check("insideStillHurtHim", mo.health < healthAtTake || L.rescued, String.Format("health %d (was %d), rescued %d", mo.health, healthAtTake, L.rescued));
				Check("noneThroughTheTimeDoor", RegionCount("capsule") == 0 && Region(inside1) == "oldcell" && Region(inside2) == "oldcell", Where(inside1) .. "; " .. Where(inside2));
				Go();
			}
			break;
		case 3:     // he goes through it; they do not follow
			if (stT == 1) Info(String.Format("before the walk through: %s, phase %d, rescued %d", Where(mo), L.phase, L.rescued));
			if (stT == 1 && L.phase == AjarLoop.BEFORE) { PoseAt(mo, AjarLoop.OLD_FRAME, 24); Keys(WALKKEY); }
			if (Region(mo) == "capsule") Keys();
			if (stT == 120)
			{
				Check("heInCapsule", Region(mo) == "capsule" && L.phase == AjarLoop.CAPSULE, Where(mo));
				Check("theyStayInTheCell", RegionCount("capsule") == 0 && RegionCount("oldcell") >= 1 && !Stuck(inside1) && !Stuck(inside2),
					String.Format("capsule %d, old cell %d; %s; %s", RegionCount("capsule"), RegionCount("oldcell"), Where(inside1), Where(inside2)));
				Check("noOldSelfOfRed", oldRedSeen == 0, String.Format("%d", oldRedSeen));
				Done("opening");
				Go();
			}
			break;
		}
	}

	// === MODE=5: pictures (tools/smoke_LOOP_5.cfg takes one 20 tics after each pose) ===================================
	void View(Actor mo, int t, int at, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (t == at) { PoseV(mo, p, ang, pitch); Info(String.Format("view at tic %d: %s; at (%.1f,%.1f) facing %.0f; %s", at + 20, what, p.x, p.y, ang, fl.on ? FloodS() : "no flood")); }
	}
	double Toward2(Vector2 from, Vector2 to) { Vector2 d = to - from; return VectorAngle(d.x, d.y); }
	int holdAt;
	void Pictures(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_GODMODE;
		Vector2 st0 = OH(-232, 480);
		View(mo, t, 10, st0, Toward2(st0, OH(-16, 736)), "from the street piece toward the breach");
		View(mo, t, 40, OH(-72, 736), 0, "the breach from the landing");
		View(mo, t, 70, OH(80, 736), 300, "the gallery over the hall: the flood at 0 s (Seize now)", 12);
		View(mo, t, 595, OH(80, 736), 300, "the gallery over the hall: 15 s", 12);
		View(mo, t, 1645, OH(80, 736), 300, "the gallery over the hall: 45 s", 12);
		View(mo, t, 1680, OH(140, 736), 180, "the breach shut, from the gallery");
		if (t == 1709) mo.player.cheats |= CF_NOTARGET;
		View(mo, t, 1710, OH(260, 320), 180, "the hall's floor toward RED's far side");
		View(mo, t, 1740, OC(128, -1440), 90, "the old cell, through RED");
		if (t == 1769) F(AjarLoop.OLD_FRAME).Activate(mo);
		View(mo, t, 1770, OC(128, -1440), 90, "RED off: the time door in the frame");
		if (t == 1799) PoseV(mo, (L.cx, L.gi - 17), 90);
		if (t == 1920 || t == 1976) Info(String.Format("shot at tic %d: scene %d, step %d, the figure %s; %s", t, L.scene, L.step, Where(L.fig), DoorS(red)));
		if (!holdAt && L.fig && L.step == 8 && L.walked + AjarLoop.SPEED >= AjarLoop.WALK_GONE)
		{
			L.hold = true;
			holdAt = t;
			Info(String.Format("held at tic %d, the tic before the figure is removed: %s, walked %.0f", t, Where(L.fig), L.walked));
		}
		if (t == 2169 && !L.hold) Info("not held by tic 2169");
		View(mo, t, 2170, (L.cx, L.gi - 17), 90, "from the glass's middle, the scene held");
		if (t == 2195) { L.hold = false; PoseV(mo, (L.cx, L.gi - 17), 90); }
		View(mo, t, 2250, (L.nx + 60, L.ny + 128), 0, "the night room from its west end, east at the mouth");
		View(mo, t, 2280, (L.nx + L.nlen / 2, L.ny + 128), 0, "the night room from its middle, east at the mouth");
		if (t == 2309) { red.Used(mo); F(101).Activate(mo); }
		View(mo, t, 2310, L.T(128, -1340), 90, "the last view through RED");
		if (t == 2340) { PoseV(mo, L.hallFO + (96, 320), 0); Keys(WALKKEY); }
		if (L.phase == AjarLoop.ENDED && fwd) { Keys(); Info(String.Format("THE END at tic %d: %s", t, Where(mo))); }
		if (t == 2380) Info(String.Format("shot at tic 2380: 192 into the hall, THE END, phase %d, %s", L.phase, Where(mo)));
		if (t == 2390) { Check("picturesEnded", L.phase == AjarLoop.ENDED && L.caption == "THE END", Where(mo)); Done("pictures"); }
	}

	// === MODE=22: the mouth's views (task map30-leftovers; tools/smoke_LOOP_22.cfg, a pose every 70 tics, a shot between): the
	// mouth from 128 and 48, its two side walls from before it, and each side wall from inside the recess's front half,
	// where the cut (ajarend.mouth_hush) divides them: nothing of the two halves or the cut is to be seen
	void MouthViews(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		double fx = L.nx + L.nlen, my = L.ny + 128;     // the recess's front, the runner's middle
		View(mo, t, 35, (fx - 128, my), 0, "the mouth from 128");
		View(mo, t, 105, (fx - 48, my), 0, "the mouth from 48");
		View(mo, t, 175, (fx - 24, my - 8), 30, "the recess's north side from before it");
		View(mo, t, 245, (fx - 24, my + 8), 330, "the recess's south side from before it");
		View(mo, t, 315, (fx + 4, my), 90, "inside the recess's front half, its north side");
		View(mo, t, 385, (fx + 4, my), 270, "inside the recess's front half, its south side");
		View(mo, t, 455, (fx + 4, my), 0, "inside the recess's front half, east at the portal");
		if (t == 35 + 70 * 7) Done("mouthViews");
	}

	// === MODE=21: the end's views (task map30-end; tools/smoke_LOOP_21.cfg, one 20 tics after each pose; MAP30: map30test.zs
	// mode 41, tools/smoke_MAP30_41.cfg): the breach shut from the gallery (mode 5's pose, 140 from the hole) and closer
	// (64); the capsule's door from inside the capsule; through the glass the figure as it turns south in MAP01's hall
	// (held) and the hall after it is gone (held); the capsule's door from the night room's west end
	int turnHeldAt, goneHeldAt;
	void EndViews(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 1) fl.held = true;
		if (t == 10) PoseV(mo, OH(80, 736), 300);                  // onto the gallery: Seize, the breach shuts
		View(mo, t, 200, OH(140, 736), 180, "the breach shut, from the gallery (140 from the hole)");
		View(mo, t, 230, OH(64, 736), 180, "the breach shut, from the gallery (64 from the hole)");
		if (t == 259) PoseV(mo, OC(128, -1440), 90);
		if (t == 260) F(AjarLoop.OLD_FRAME).Activate(mo);           // RED taken: the time door in the frame
		if (t == 280) PoseV(mo, (L.cx, L.gi - 17), 90);            // into the capsule: the scene
		View(mo, t, 300, (L.cx, L.gi - 17), 270, "the capsule's door from inside the capsule");
		if (t == 330) PoseV(mo, (L.cx, L.gi - 17), 90);
		if (!turnHeldAt && L.fig && L.step == 8 && L.walked >= AjarLoop.STRAIGHT + 12)
		{
			L.hold = true;
			turnHeldAt = t;
			Info(String.Format("held at tic %d, the figure turning: %s facing %.0f, walked %.0f", t, Where(L.fig), L.fig.angle, L.walked));
		}
		View(mo, t, 580, (L.cx, L.gi - 17), 90, "from the glass's middle: the figure turning south in the hall (held)");
		if (t == 610) { L.hold = false; if (!turnHeldAt) Info("the figure not turning by tic 610"); }
		if (!goneHeldAt && turnHeldAt && L.figGone)
		{
			L.hold = true;
			goneHeldAt = t;
			Info(String.Format("held at tic %d, the figure gone (last at %.0f,%.0f)", t, L.figLast.x, L.figLast.y));
		}
		View(mo, t, 700, (L.cx, L.gi - 17), 90, "from the glass's middle: the hall, the figure gone (held)");
		if (t == 730) { L.hold = false; if (!goneHeldAt) Info("the figure not gone by tic 730"); }
		if (t == 860) Info(String.Format("at tic 860: the capsule %s", L.capsuleOpen ? "open" : "shut"));
		View(mo, t, 870, (L.nx + 100, L.ny + 128), 180, "the night room's west end: the capsule's door");
		View(mo, t, 900, (L.cx, L.gi - 17), 270, "the capsule's door from inside the capsule, open");
		if (t == 930) Done("endViews");
	}

	// === MODE=20: the step into the true cell, plain, and sound through the mouth ===================================
	// (first the sound trials: five of 3 s, the mouth's two sound-blocking lines, ajarend.mouth_hush; then the walk in)
	// tools/smoke_LOOP_20.cfg (MAP30: map30test.zs mode 39, tools/smoke_MAP30_39.cfg): the world held STEP_HOLD tics at
	// the last tic before the mouth, the first in the cell, and STEP_SHOTS[2], [3] tics after it, one picture in each.
	const STEP_HOLD = 150;
	static const int STEP_SHOTS[] = { -1, 0, 10, 35 };     // the holds, in his walking tics from the first in the cell
	Actor listener;
	int stepHolds, holdUntil, inCellAt, inCellTics, saidAtStep;
	Vector3 holdVel;
	Vector2 wasPos, wasVel;
	// the world held for a picture: he and everything still; let go as it was (his pace as before)
	void StepHold(PlayerPawn mo, string what)
	{
		holdVel = mo.vel;
		mo.vel = (0, 0, 0);
		mo.player.cheats |= CF_TOTALLYFROZEN;
		level.SetFrozen(true);
		holdUntil = tic + STEP_HOLD;
		stepHolds++;
		Info(String.Format("the step held %d (%s) at tic %d, level tic %d: %s", stepHolds, what, tic, level.maptime, Where(mo)));
	}
	bool StepHeld(PlayerPawn mo)
	{
		if (!holdUntil) return false;
		if (tic < holdUntil) return true;
		holdUntil = 0;
		level.SetFrozen(false);
		mo.player.cheats &= ~CF_TOTALLYFROZEN;
		mo.vel = holdVel;
		return false;
	}
	const SOUND_TRIAL = 105;        // a trial of sound through the mouth: 3 seconds
	const SOUND_TRIALS = 5;
	const TRIALS_AT = 40;          // (his pistol up first: a shot at once after the start was not fired)
	int heardAt;                    // the tic of its trial the listener first had a target (0: never)
	int clipsBefore;                // his bullets before the trials: given back after them (the final picture as MAP01's)
	Line mouthCut, mouthFront;
	// the mouth's two sound-blocking lines (ajarend.mouth_hush): the cut 8 behind the recess's front, and the front,
	// both two-sided, upright, 8 and 16 before the portal line (NIGHT_MOUTH)
	void MouthLines()
	{
		Line p = Ln(AjarLoop.NIGHT_MOUTH);
		Vector2 m = Mouth(AjarLoop.NIGHT_MOUTH);
		mouthCut = null;
		mouthFront = null;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (l == p || !l.backsector || abs(l.v1.p.x - l.v2.p.x) > 0.5 || abs((l.v1.p.y + l.v2.p.y) / 2 - m.y) > 1) continue;
			double d = m.x - l.v1.p.x;
			if (abs(d - 8) < 0.5) mouthCut = l;
			if (abs(d - 16) < 0.5) mouthFront = l;
		}
	}
	bool SameSides(Line l)
	{
		Sector a = l.frontsector, b = l.backsector;
		return a && b && a.CenterFloor() == b.CenterFloor() && a.CenterCeiling() == b.CenterCeiling() && a.lightlevel == b.lightlevel
			&& a.GetTexture(Sector.floor) == b.GetTexture(Sector.floor) && a.GetTexture(Sector.ceiling) == b.GetTexture(Sector.ceiling);
	}
	void EndStep(PlayerPawn mo)
	{
		Vector2 tc = L.trueO;
		switch (st)
		{
		case 0:     // the night room and the cell as the walk leaves them (as mode 7): RED leaning at RED_LEANS
			if (stT == 1)
			{
				mo.player.cheats |= CF_GODMODE;
				mo.player.cheats &= ~CF_NOTARGET;       // (heard: a monster does not hear one not to be targeted)
				fl.held = true;
				L.phase = AjarLoop.NIGHT;
				if (h.carried == red) h.carried = null;
				if (red.frame) h.Unhang(red.frame);
				red.args[0] = AjarLoop.RED_FAR;
				L.Lean(L.T(AjarLoop.RED_X, AjarLoop.RED_Y));
				MouthLines();
				clipsBefore = mo.CountInv("Clip");
				bool ok = mouthCut && mouthFront && (mouthCut.flags & Line.ML_SOUNDBLOCK) && (mouthFront.flags & Line.ML_SOUNDBLOCK)

					&& SameSides(mouthCut);
				Check("mouthTwoLinesBlockSound", ok, String.Format("the cut %s, the front %s", mouthCut ? "found" : "none", mouthFront ? "found" : "none"));
			}
			// sound through the mouth (task map30-leftovers; PLAN.md, MAP30's end, 9): a zombie in the true cell facing
			// away, every sector's sound forgotten before each trial, his noise (a real shot and SoundAlert) at its tic
			// 8, the zombie watched for the trial's 3 seconds: 0 at the night room's east end (200 before the mouth), 1
			// in its middle, 2 at the mouth (his box 8 before its front); 3 the control: the cut's flag taken off, the
			// shot at the mouth again (one sound-blocking line, the front: GZDoom carries it through the portal into
			// the cell, so the listener can hear); 4 no noise at all (the zombie wakes by nothing else)
			if (stT >= TRIALS_AT && stT < TRIALS_AT + SOUND_TRIALS * SOUND_TRIAL)
			{
				int trial = (stT - TRIALS_AT) / SOUND_TRIAL, at = (stT - TRIALS_AT) % SOUND_TRIAL;
				static const string WHERE[] = { "at the night room's east end", "in the night room's middle", "at the mouth", "at the mouth, the cut's flag off (the control)", "no noise" };
				if (at == 0)
				{
					double px = trial == 0 ? L.nx + L.nlen - 200 : trial == 1 ? L.nx + L.nlen / 2 : L.nx + L.nlen - 24;
					Pose(mo, px, L.ny + 128, 180);
					if (trial == 3 && mouthCut) mouthCut.flags &= ~Line.ML_SOUNDBLOCK;
					if (listener) listener.Destroy();
					for (int i = 0; i < level.sectors.Size(); i++) level.sectors[i].SoundTarget = null;
					Vector2 lp = L.T(128, -1300);
					listener = Actor.Spawn("ZombieMan", (lp, FloorAt(lp)));
					listener.angle = 90;
					heardAt = 0;
				}
				if (at == 8 && trial < 4) { Keys(0, BT_ATTACK); mo.SoundAlert(mo); }
				if (at == 11) Keys();
				if (at > 0 && !heardAt && listener && listener.target) heardAt = at;
				if (at == SOUND_TRIAL - 1)
				{
					bool woken = heardAt > 0;
					Info(String.Format("sound trial %d (%s, from %s): the zombie in the true cell %s; MAP01's company woken %d; his bullets %d", trial, WHERE[trial],
						Where(mo), woken ? String.Format("woken at its tic %d", heardAt) : "asleep for 3 s", Map01Awake(), mo.CountInv("Clip")));
					if (trial == 0)
					{
						Check("shotInTheNightRoomWakesNoneOfMap01sCompany", Map01Awake() == 0, String.Format("woken %d", Map01Awake()));
						Check("shotAtTheEastEndWakesNothingInTheTrueCell", !woken, Where(listener));
					}
					if (trial == 1) Check("shotInTheMiddleWakesNothingInTheTrueCell", !woken, Where(listener));
					if (trial == 2) Check("shotAtTheMouthWakesNothingInTheTrueCell", !woken, Where(listener));
					if (trial == 3)
					{
						Check("controlOneLineLetsTheShotThrough", woken, Where(listener));
						if (mouthCut) mouthCut.flags |= Line.ML_SOUNDBLOCK;
					}
					if (trial == 4) Check("nothingElseWakesTheZombie", !woken, Where(listener));
				}
			}
			if (stT == TRIALS_AT + SOUND_TRIALS * SOUND_TRIAL)
			{
				if (listener) listener.Destroy();
				mo.A_SetInventory("Clip", clipsBefore);
				mo.player.cheats |= CF_NOTARGET;
				Go();
			}
			break;
		case 1:     // east along the runner into the mouth, walking: the plain step
			if (stT == 1) { Pose(mo, L.nx + L.nlen - 160, L.ny + 128, 0); Keys(WALKKEY); saidAtStep = saidCount; }
			if (StepHeld(mo)) break;
			if (!inCellAt && Region(mo) != "truecell")
			{
				wasPos = mo.pos.xy;
				wasVel = mo.vel.xy;
				// the last tic before he crosses: this tic's move takes his centre over the mouth's line
				Vector2 mouth = Mouth(AjarLoop.NIGHT_MOUTH);
				if (stepHolds == 0 && mo.vel.x > 1 && mouth.x - mo.pos.x <= mo.vel.x)
					StepHold(mo, "the last tic in the night room, the mouth ahead");
				else if (stT > 400) { Keys(); Check("stepThroughTheMouth", false, "never through the mouth: " .. Where(mo)); Done("endStep"); Go(); }
				break;
			}
			if (!inCellAt)
			{
				// the first tic in the cell: where the mouth left him, at his pace, facing north; nothing set, nothing dark
				inCellAt = level.maptime;
				double speed = mo.vel.xy.Length(), wasSpeed = wasVel.Length();
				Check("stepWhereTheMouthLeftHim", Facing(mo, 90, 0.5) && Near(mo.pos.x - tc.x, 128, 1) && mo.pos.y - tc.y > -1500 && mo.pos.y - tc.y < -1480
					&& (mo.pos.xy - L.T(128, -1420)).Length() > 40,
					String.Format("%s; MAP01's start spot %.1f ahead", Where(mo), (L.T(128, -1420) - mo.pos.xy).Length()));
				Check("stepPaceKept", wasSpeed > 4 && abs(speed - wasSpeed) < 0.5 && mo.vel.y > 0 && abs(mo.vel.x) < 0.5,
					String.Format("before (%.2f,%.2f) %.2f a tic at (%.1f,%.1f); in the cell (%.2f,%.2f) %.2f", wasVel.x, wasVel.y, wasSpeed, wasPos.x, wasPos.y, mo.vel.x, mo.vel.y, speed));
				Check("stepNoDark", !EventHandler.Find("AjarMap01") && !(mo.player.cheats & CF_TOTALLYFROZEN) && L.phase == AjarLoop.NIGHT,
					String.Format("MAP01's handler %s, frozen %d", EventHandler.Find("AjarMap01") ? "here" : "none", (mo.player.cheats & CF_TOTALLYFROZEN) != 0));
				StepHold(mo, "the first tic in the cell");
				break;
			}
			inCellTics++;
			if (fwd && mo.pos.y - tc.y >= -1424) { Keys(); mo.vel = (0, 0, 0); }      // two steps on, and he stops
			if (stepHolds < 4 && inCellTics == STEP_SHOTS[stepHolds]) { StepHold(mo, String.Format("%d tics in the cell", inCellTics)); break; }
			if (inCellTics == STEP_SHOTS[3] + 1)
			{
				Check("stepOnIntoTheCell", Region(mo) == "truecell" && Near(mo.pos.x - tc.x, 128, 1) && Facing(mo, 90, 0.5) && mo.pos.y - tc.y >= -1430 && mo.pos.y - tc.y <= -1410, Where(mo));
				Check("stepSouthShutBehindHim", L.southShut && (Ln(AjarLoop.CELL_SOUTH).flags & Line.ML_BLOCKEVERYTHING) && L.southShutAt >= inCellAt,
					String.Format("shut %d, %d tics after he came in; %s", L.southShut, L.southShutAt - inCellAt, LineS(AjarLoop.CELL_SOUTH)));
				Check("stepNothingSaid", saidCount == saidAtStep, String.Format("said since the walk: %d; %s", saidCount - saidAtStep, saidLog));
				Check("stepRedLeans", Leans(red, L.T(AjarLoop.RED_X, AjarLoop.RED_Y)), DoorS(red));
			}
			if (inCellTics == STEP_SHOTS[3] + 100) { Done("endStep"); Go(); }
			break;
			break;
		}
	}

	// === MODE=6: the same view as MAP01's ============================================================================
	void SameView(PlayerPawn mo, int t)
	{
		if (t == 0)
		{
			L.phase = AjarLoop.NIGHT;
			if (red.frame) h.Unhang(red.frame);
			red.args[0] = AjarLoop.RED_FAR;
			L.Lean(L.T(AjarLoop.RED_X, AjarLoop.RED_Y));
			mo.SetOrigin((L.T(128, -1420), 0), false);
			mo.angle = 90;
			mo.vel = (0, 0, 0);
			mo.ClearInterpolation();
		}
		// as ajar.zs BorrowedRoomsScript at its t 35: Take(mo, 1), FindFrame(101).Activate(mo), Pose(mo, 128, -1340, 0, 90)
		if (t == 35) { h.Take(mo, 1); F(101).Activate(mo); Vector2 p = L.T(128, -1340); h.Pose(mo, p.x, p.y, 0, 90); }
		if (t == 36)
		{
			Info(String.Format("view: %s; %s; MAP01's company woken %d", Where(mo), DoorS(red), Map01Awake()));
			Check("sameViewHung", red.frame == F(101) && LinkedTo(101, AjarLoop.RED_FAR) && mo.pos.xy == L.T(128, -1340) && Facing(mo, 90, 0.01), DoorS(red));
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
			Check(name, Region(mo) == "truecell" && mo.pos.y - L.trueO.y > -1500 + 16 + 20 && L.southShut && (Ln(AjarLoop.CELL_SOUTH).flags & Line.ML_BLOCKING),
				Where(mo) .. String.Format(" 25 tics after; the south piece shut %d tics after he came", L.southShutAt - crossAt));
			Go();
		}
		else if (!crossT && stT > 120) { Keys(); Check(name, false, "never crossed: " .. Where(mo)); Go(); }
	}
	void T1Mouth(PlayerPawn mo)
	{
		mo.player.cheats |= CF_GODMODE;
		// nx: where the night room's west end would be were it 320 long, so that every place keeps its way to the mouth
		double nx = L.nx + L.nlen - 320, ny = L.ny + 128;
		Vector2 c = L.trueO;
		switch (st)
		{
		case 0:
			if (stT == 1)
			{
				Map01Awake(true);
				L.phase = AjarLoop.NIGHT;      // the night room and the cell as he finds them: RED at RED_LEANS
				if (red.frame) h.Unhang(red.frame);
				red.args[0] = AjarLoop.RED_FAR;
				L.Lean(L.T(AjarLoop.RED_X, AjarLoop.RED_Y));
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
			if (stT == 1) { Pose(mo, c.x + 128, c.y - 1440, 270); Keys(WALKKEY); }
			if (stT == 30) { Check("t1WallWalk", Region(mo) == "truecell" && mo.pos.y - c.y >= -1484.01, Where(mo)); Pose(mo, c.x + 128, c.y - 1440, 270); Keys(RUNKEY); }
			if (stT == 60) { Check("t1WallRun", Region(mo) == "truecell" && mo.pos.y - c.y >= -1484.01, Where(mo)); Pose(mo, c.x + 96, c.y - 1440, 250); Keys(WALKKEY); }
			if (stT == 90) { Check("t1WallSlant", Region(mo) == "truecell" && mo.pos.y - c.y >= -1484.01, Where(mo)); Pose(mo, c.x + 40, c.y - 1482, 0); Keys(0, 0, 0x1800); }
			if (stT == 140) { Keys(); Check("t1WallAlong", Region(mo) == "truecell" && mo.pos.y - c.y >= -1484.01, Where(mo)); Go(); }
			break;
		case 10:    // shots from inside south: a bullet's trace, a rocket
			if (stT == 1)
			{
				Pose(mo, c.x + 128, c.y - 1440, 270);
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
				Check("t1RocketFromInsideBurstsOnTheWall", rocketBurst && rocketLast.y - c.y > -1510 && rocketLast.y - c.y < -1470 && L.InTrueCell(rocketLast.xy),
					String.Format("burst %d, last at (%.1f,%.1f)", rocketBurst, rocketLast.x, rocketLast.y));
				Go();
			}
			break;
		case 11:    // a shot from the night room through the mouth, at a dummy in the cell
			if (stT == 1)
			{
				dummy = Actor.Spawn("LoopDummy", (L.T(128, -1300), 0));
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
		case 12:    // no sight across the mouth either way
			if (stT == 1)
			{
				Pose(mo, c.x + 128, c.y - 1380, 270);
				imp = Actor.Spawn("DoomImp", (nx + 240, ny, 0));
				imp.angle = 0;
			}
			if (stT == 70)
			{
				Check("t1NoSightFromNightRoomIntoCell", !imp.CheckSight(mo, SF_IGNOREVISIBILITY) && !imp.target,
					String.Format("sight %d, target %s", imp.CheckSight(mo, SF_IGNOREVISIBILITY), imp.target ? "the player" : "none"));
				imp.Destroy();
				imp = Actor.Spawn("DoomImp", (L.T(128, -1440), 0));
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
		case 13:    // sound across the mouth (reported)
			if (stT == 1) { Pose(mo, nx + 200, ny, 0); mo.SoundAlert(mo); }
			if (stT == 20)
			{
				Info(String.Format("t1 sound from the night room: the imp in the cell %s; MAP01's company woken %d of %d", imp.target ? "heard it" : "did not hear it", Map01Awake(), map01Count));
				imp.Destroy();
				imp = Actor.Spawn("DoomImp", (nx + 240, ny, 0));
				imp.angle = 180;
				Pose(mo, c.x + 128, c.y - 1440, 90);
				mo.SoundAlert(mo);
			}
			if (stT == 40)
			{
				Info(String.Format("t1 sound from the cell: the imp in the night room %s", imp.target ? "heard it" : "did not hear it"));
				imp.Destroy();
				Go();
			}
			break;
		case 14:    // a monster walks through the mouth and on, and has no way back either
			if (stT == 1) { Reopen(); Pose(mo, L.nx + 100, L.ny + 60, 0); mo.player.cheats |= CF_NOTARGET; imp = Actor.Spawn("DoomImp", (nx + 280, ny, 0)); imp.angle = 0; }
			if (stT >= 2 && stT < 30) imp.TryMove(imp.pos.xy + Actor.AngleToVector(imp.angle, 8), false);
			if (stT == 30)
			{
				Check("t1ImpThroughTheMouthAndOn", Region(imp) == "truecell" && Facing(imp, 90, 0.5) && imp.pos.y - c.y > -1500 + 20 + 20, Where(imp));
				imp.angle = 270;
				L.ShutSouth();
			}
			if (stT > 30 && stT < 50) imp.TryMove(imp.pos.xy + Actor.AngleToVector(imp.angle, 8), false);
			if (stT == 50) { Check("t1ImpNoWayBack", Region(imp) == "truecell" && imp.pos.y - c.y >= -1500 + 19.9, Where(imp)); imp.Destroy(); Done("mouth"); Go(); }
			break;
		}
	}

	// === MODES 9, 10, 11: measured =====================================================================================
	int Ammo(string cls) { let a = players[consoleplayer].mo.FindInventory(cls); return a ? a.amount : 0; }
	string AmmoS() { return String.Format("shells %d, bullets %d", Ammo("Shell"), Ammo("Clip")); }
	void TakeArms(PlayerPawn mo)
	{
		let it = ThinkerIterator.Create("Inventory");
		Inventory i;
		Array<Inventory> them;
		while (i = Inventory(it.Next())) if (!i.owner && (InStreet(i.pos.xy) || Region(i) == "gallery")) them.Push(i);
		string got = "";
		for (int k = 0; k < them.Size(); k++) { got.AppendFormat(" %s", them[k].GetClassName()); them[k].Touch(mo); }
		Info(String.Format("arms taken (the street's and the gallery's):%s; %s", got, AmmoS()));
	}
	void Select(PlayerPawn mo, string cls)
	{
		let w = Weapon(mo.FindInventory(cls));
		if (w && mo.player.ReadyWeapon != w && mo.player.PendingWeapon != w) mo.player.PendingWeapon = w;
	}
	Actor aim;
	Vector2 aimAt;
	double aimZ;
	void FindAim(PlayerPawn mo)
	{
		aim = null;
		double best = 1e9;
		for (int i = 0; i < fl.mons.Size(); i++)
		{
			Actor a = fl.mons[i];
			if (!a || a.health <= 0) continue;
			double d = (a.pos.xy - mo.pos.xy).Length();
			if (d < best && mo.CheckSight(a, SF_IGNOREVISIBILITY)) { best = d; aim = a; aimAt = a.pos.xy; aimZ = a.pos.z + a.height / 2; continue; }
			bool seen;
			Vector2 img;
			Line src;
			[seen, img, src] = AjarSight.DoorImage(mo, a);
			if (!seen) continue;
			d = (img - mo.pos.xy).Length();
			if (d < best) { best = d; aim = a; aimAt = img; aimZ = a.pos.z + a.height / 2; }
		}
	}
	int shots, ammoWas;
	void Fight(PlayerPawn mo, Vector2 rest)
	{
		if (mo.health <= 0) return;
		int ammo = Ammo("Shell") + Ammo("Clip");
		if (ammoWas && ammo < ammoWas) shots++;
		ammoWas = ammo;
		if (Ammo("Shell") > 0 && mo.FindInventory("Shotgun")) Select(mo, "Shotgun");
		else if (Ammo("Clip") > 0 && mo.FindInventory("Chaingun")) Select(mo, "Chaingun");
		if (tic % 4 == 0 || (aim && aim.health <= 0)) FindAim(mo);
		if (aim && aim.health > 0)
		{
			Vector2 d = aimAt - mo.pos.xy;
			mo.angle = VectorAngle(d.x, d.y);
			double eye = mo.pos.z + mo.height / 2 + 8;
			mo.pitch = clamp(-VectorAngle(d.Length(), aimZ - eye), -60, 60);
			Keys(0, BT_ATTACK);
		}
		else
		{
			Vector2 d = rest - mo.pos.xy;
			mo.angle = VectorAngle(d.x, d.y);
			mo.pitch = 0;
			Keys();
		}
	}
	string hurtBy;
	int dmg, kills, hisKills, deadAt, crossAfter, limit, cellAt, killsAtCell, firstIn;
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !fl || !e.Thing) return;
		if (e.Thing.player)
		{
			dmg += e.Damage;
			string by = e.DamageSource ? e.DamageSource.GetClassName() .. "" : "none";
			if (e.DamageSource && fl.Region(e.DamageSource.pos.xy) == AjarFlood.HALL && e.DamageSource.pos.z < 100) by = by .. "(hall floor)";
			else if (e.DamageSource && L.OnGallery(e.DamageSource)) by = by .. "(gallery)";
			else if (e.DamageSource) by = by .. "(" .. Region(e.DamageSource) .. ")";
			hurtBy.AppendFormat(" %s %d;", by, e.Damage);
			return;
		}
		if (e.DamageSource && e.DamageSource.player && fl.Index(e.Thing) >= 0 && e.Thing.health <= 0) hisKills++;
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (!Testing() || !fl || fl.Index(e.Thing) < 0) return;
		kills++;
	}
	string Result(PlayerPawn mo)
	{
		return String.Format("hall at 15/30/45/60 s: %d %d %d %d (alive %d %d %d %d); kinds before %d s: %d light, %d full; after: %d light, %d full; kills %d (his %d), shots %d, %s; health %d, damage %d",
			hallAt[1], hallAt[2], hallAt[3], hallAt[4], aliveAt[1], aliveAt[2], aliveAt[3], aliveAt[4], fl.grow, lightBefore, fullBefore, lightAfter, fullAfter,
			kills, hisKills, shots, AmmoS(), mo.health, dmg) .. "; hurt by:" .. hurtBy;
	}
	void Measure(PlayerPawn mo)
	{
		int s = fl.on ? level.maptime - fl.startedAt : 0;
		switch (st)
		{
		case 0:
			if (stT == 1)
			{
				if (!Alone()) TakeArms(mo);
				crossAfter = AjarFlood.Setting(CVar.FindCVar("ajar_flood").GetString(), "cross", 0);
				limit = AjarFlood.Setting(CVar.FindCVar("ajar_flood").GetString(), "limit", 75);
				OntoGallery(mo);
				if (Alone()) mo.player.cheats |= CF_GODMODE;
			}
			if (stT == 3)
			{
				Check("seized", L.seized && fl.on, Where(mo) .. "; " .. fl.Settings());
				Go();
			}
			break;
		case 1:
			if (s % 175 == 0) Info(String.Format("%s; he %s, health %d, %s, kills %d (his %d)", FloodS(), Where(mo), mo.health, AmmoS(), kills, hisKills));
			if (mode == 9 || (mode == 10 && s < crossAfter * 35)) Fight(mo, OH(400, 320));
			if (mode == 10 && s >= crossAfter * 35 && mo.health > 0)
			{
				Keys();
				runAt = level.maptime;
				runHealth = mo.health;
				walkSt = 10;
				Info(String.Format("the run begins at %.1f s: %s, health %d; the hall %d", s / 35., Where(mo), mo.health, InHall()));
				dmg = 0;
				hurtBy = "";
				Go();
				break;
			}
			if (mo.health <= 0 && !deadAt)
			{
				deadAt = level.maptime;
				Info(String.Format("result mode=%d dead at %.1f s on the %s; %s", mode, s / 35., Region(mo), Result(mo)));
				Done("measured");
				Jump(9);
			}
			else if (s >= limit * 35)
			{
				Info(String.Format("result mode=%d alive at %d s on the %s; %s", mode, limit, Region(mo), Result(mo)));
				if (mode == 13) FloodRuinChecks();
				Done("measured");
				Jump(9);
			}
			break;
		case 2:     // (mode 10) the run: off the gallery, across, into the old cell
			if (mo.health <= 0)
			{
				Info(String.Format("result mode=10 cross %d: dead on the way at %.1f s (%.1f s into the run), in the %s; damage on the way %d; %s", crossAfter, s / 35., (level.maptime - runAt) / 35.,
					Region(mo), dmg, Result(mo)));
				Done("measured");
				Jump(9);
				break;
			}
			if (IntoOldCell(mo, RUNKEY))
			{
				Info(String.Format("result mode=10 cross %d: in the old cell at %.1f s after Seize, the run %.1f s; health %d at the run's start, %d in the cell; damage on the way %d; the hall %d; %s",
					crossAfter, s / 35., (level.maptime - runAt) / 35., runHealth, mo.health, dmg, InHall(), Result(mo)));
				Check("inTheOldCell", Region(mo) == "oldcell", Where(mo));
				cellAt = level.maptime;
				killsAtCell = kills;
				Jump(3);
			}
			break;
		case 3:     // (mode 10) in the old cell's far corner, RED left hung, shooting at what comes in: until the rescue
			if (stT == 1) PoseFacing(mo, OC(40, -1472), Mouth(AjarLoop.OLD_FRAME));
			if (!firstIn && InFlood(AjarFlood.CELL) > 0) firstIn = level.maptime;
			if (s % 175 == 0) Info(String.Format("in the cell: %s; he health %d, %s", FloodS(), mo.health, AmmoS()));
			if (L.rescued)
			{
				Info(String.Format("result mode=10 cell: rescued %.1f s after he came into the cell (%.1f s after Seize); the first monster in the cell %.1f s after him; kills in the cell %d; %s",
					(L.rescuedAt - cellAt) / 35., s / 35., firstIn ? (firstIn - cellAt) / 35. : -1., kills - killsAtCell, AmmoS()));
				Done("measured");
				Jump(9);
			}
			else if (s >= limit * 35)
			{
				Info(String.Format("result mode=10 cell: alive in the cell at %.1f s after Seize; the first monster in %.1f s after him; kills in the cell %d; health %d, %s",
					s / 35., firstIn ? (firstIn - cellAt) / 35. : -1., kills - killsAtCell, mo.health, AmmoS()));
				Done("measured");
				Jump(9);
			}
			else Fight(mo, Mouth(AjarLoop.OLD_FRAME));
			break;
		case 9:
			Keys();
			break;
		}
	}

	// === MODES 12, 13, 14: the old hall a ruin (ajarend.ruin) ====================================================
	bool Alone() { return mode == 11 || mode == 13; }
	// where in the old hall: hall, pit, ledge (MAP01's x 0..768, 768..1024, 1024..1280 under y 640), gallery, heap
	string Part(Actor a)
	{
		Vector2 q = a.pos.xy - L.oldHallO;
		if (!L.InOldHall(a.pos.xy)) return Region(a);
		if (L.OnGallery(a)) return "gallery";
		if (q.y >= 640) return "under the gallery";
		if (q.x > 768 && q.x < 1024) return a.pos.z < -2 ? "pit" : "crest";
		return q.x >= 1024 ? "ledge" : "hall";
	}
	// a route of points (MAP01's) walked at `key`; true when the last is reached or a leg runs out (legFail)
	Array<double> rx, ry;
	int leg, legT;
	bool legFail;
	double maxZ, minProgress;
	Vector2 lastPos;
	int stillT;
	void Route(Array<double> xs, Array<double> ys) { rx.Copy(xs); ry.Copy(ys); leg = 0; legT = 0; legFail = false; stillT = 0; }
	bool Walk(PlayerPawn mo, int key, int legTics = 260)
	{
		maxZ = max(maxZ, mo.pos.z);
		if ((mo.pos.xy - lastPos).Length() < 0.2) stillT++; else stillT = 0;
		lastPos = mo.pos.xy;
		if (leg >= rx.Size()) { Keys(); return true; }
		legT++;
		if (Toward(mo, OH(rx[leg], ry[leg]), key, 10)) { leg++; legT = 0; return leg >= rx.Size(); }
		if (legT > legTics || stillT > 24)
		{
			legFail = true;
			Info(String.Format("leg %d to (%.0f,%.0f) failed: %s, still %d tics", leg, rx[leg], ry[leg], Where(mo), stillT));
			Keys();
			return true;
		}
		return false;
	}
	void Pts(out Array<double> xs, out Array<double> ys, double x0, double y0, double x1, double y1, double x2 = 1e9, double y2 = 0,
		double x3 = 1e9, double y3 = 0, double x4 = 1e9, double y4 = 0)
	{
		xs.Clear(); ys.Clear();
		xs.Push(x0); ys.Push(y0); xs.Push(x1); ys.Push(y1);
		if (x2 < 1e8) { xs.Push(x2); ys.Push(y2); }
		if (x3 < 1e8) { xs.Push(x3); ys.Push(y3); }
		if (x4 < 1e8) { xs.Push(x4); ys.Push(y4); }
	}
	int runStart;
	double dropX;
	void RuinWalk(PlayerPawn mo)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		Array<double> xs, ys;
		switch (st)
		{
		case 0:
			if (stT == 1) { fl.held = true; Info("the flood held: " .. fl.Settings()); }
			if (stT == 2) Go();
			break;
		// (a) up the mound: the pit's floor at its north end to the hall's floor
		case 1:
			if (stT == 1)
			{
				PoseV(mo, OH(900, 600), 270);
				Check("startOnThePitFloor", Part(mo) == "pit" && Near(mo.pos.z, -192, 0.5), Where(mo));
				Pts(xs, ys, 900, 560, 950, 380, 950, 180, 830, 110, 720, 90);
				Route(xs, ys);
			}
			else if (Walk(mo, WALKKEY))
			{
				Check("upTheMoundOntoTheHall", !legFail && Part(mo) == "hall" && mo.pos.z >= -0.5 && mo.pos.z <= 8.5, Where(mo));
				Go();
			}
			break;
		case 2:     // ... and onto the ledge
			if (stT == 1)
			{
				PoseV(mo, OH(900, 600), 270);
				Pts(xs, ys, 900, 560, 960, 380, 970, 250, 990, 112, 1120, 110);
				Route(xs, ys);
			}
			else if (Walk(mo, WALKKEY))
			{
				Check("upTheMoundOntoTheLedge", !legFail && Part(mo) == "ledge" && mo.pos.z >= -0.5 && mo.pos.z <= 8.5, Where(mo));
				Go();
			}
			break;
		case 3:     // the hall across the crest to the ledge
			if (stT == 1)
			{
				PoseV(mo, OH(700, 110), 0);
				Pts(xs, ys, 800, 110, 960, 108, 1120, 110);
				Route(xs, ys);
				maxZ = -1e9;
			}
			else if (Walk(mo, WALKKEY))
			{
				Check("acrossTheCrestToTheLedge", !legFail && Part(mo) == "ledge", Where(mo) .. String.Format(", the crest's top on the way %.0f", maxZ));
				Go();
			}
			break;
		case 4:     // ... and back
			if (stT == 1)
			{
				Pts(xs, ys, 960, 108, 800, 110, 700, 110);
				Route(xs, ys);
			}
			else if (Walk(mo, WALKKEY))
			{
				Check("backAcrossTheCrestToTheHall", !legFail && Part(mo) == "hall", Where(mo));
				Go();
			}
			break;
		// (b) the heap under the gallery's broken end: from its top at the gallery, four ways, at a run
		case 5: case 6: case 7: case 8:
		{
			static const double ang[] = { 90, 135, 180, 60 };
			if (stT == 1)
			{
				PoseV(mo, OH(752, 744), ang[st - 5]);
				maxZ = mo.pos.z;
				if (st == 5) Info("on the heap's top: " .. Where(mo));
				Keys(RUNKEY);
			}
			else
			{
				maxZ = max(maxZ, mo.pos.z);
				mo.angle = ang[st - 5];
				Keys(RUNKEY);
			}
			if (stT == 80)
			{
				Keys();
				Check(String.Format("heapNoWayUp%d", st - 4), maxZ < 100 && !L.OnGallery(mo), String.Format("facing %.0f: highest %.0f; now %s", ang[st - 5], maxZ, Where(mo)));
				Go();
			}
			break;
		}
		case 9:     // ... and from the hall's floor under it, at the edge
			if (stT == 1) { PoseV(mo, OH(660, 660), 60); maxZ = mo.pos.z; Keys(RUNKEY); }
			else { maxZ = max(maxZ, mo.pos.z); mo.angle = 60; Keys(RUNKEY); }
			if (stT == 80)
			{
				Keys();
				Check("heapNoWayUpFromTheFloor", maxZ < 100 && !L.OnGallery(mo), String.Format("highest %.0f; now %s", maxZ, Where(mo)));
				Go();
			}
			break;
		// (c) dropped off the gallery at three places, at a run to RED's far side and into the old cell
		case 10: case 11: case 12:
		{
			static const double xs3[] = { 100, 350, 580 };
			if (stT == 1)
			{
				dropX = xs3[st - 10];
				PoseV(mo, OH(dropX, 700), 270);
				runStart = level.maptime;
				walkSt = 0;
				stillT = 0;
			}
			if (walkSt == 0)
			{
				mo.angle = 270;
				Keys(RUNKEY);
				if (mo.pos.z < 1 && Part(mo) == "hall") walkSt = 1;
				else if (stT > 120) { Check(String.Format("dropAt%.0f", dropX), false, Where(mo)); Go(); }
			}
			else if (walkSt == 1)
			{
				if ((mo.pos.xy - lastPos).Length() < 0.2) stillT++; else stillT = 0;
				lastPos = mo.pos.xy;
				if (Toward(mo, OH(48, 320), RUNKEY, 6)) walkSt = 2;
			}
			else if (walkSt == 2)
			{
				if (Region(mo) == "oldcell")
				{
					Keys();
					double secs = (level.maptime - runStart) / 35.;
					Info(String.Format("dropped at x %.0f: in the old cell %.2f s after leaving the gallery", dropX, secs));
					Check(String.Format("dropAt%.0fRunToRed", dropX), secs < 4.0 && stillT < 6, String.Format("%.2f s; %s", secs, Where(mo)));
					Go();
					break;
				}
				Toward(mo, OH(-64, 320), RUNKEY, 0);
			}
			if (walkSt > 0 && (stT > 400 || stillT > 12))
			{
				Keys();
				Check(String.Format("dropAt%.0fRunToRed", dropX), false, "stopped: " .. Where(mo));
				Go();
			}
			break;
		}
		case 13:
			Keys();
			Done("ruinWalk");
			Jump(99);
			break;
		}
	}

	// mode 13: the flood in the ruin, each of its monsters followed
	Array<int> wasDown, side0, crossed, upAgain, onGal;
	int downN, upN, crossN, galN, maxPit;
	void TrackFlood()
	{
		if (!fl || !fl.on) return;
		int inPit = 0;
		for (int i = 0; i < fl.mons.Size(); i++)
		{
			while (wasDown.Size() <= i) { wasDown.Push(0); side0.Push(0); crossed.Push(0); upAgain.Push(0); onGal.Push(0); }
			Actor a = fl.mons[i];
			if (!a || a.health <= 0) continue;
			Vector2 q = a.pos.xy - L.oldHallO;
			if (!L.InOldHall(a.pos.xy)) continue;
			bool pit = q.x > 768 && q.x < 1024 && q.y < 640 && a.pos.z < -60;
			if (pit) inPit++;
			if (pit && !wasDown[i]) { wasDown[i] = 1; downN++; Info(String.Format("into the pit at %.1f s: %s %s", (level.maptime - fl.startedAt) / 35., a.GetClassName(), Where(a))); }
			if (wasDown[i] && !upAgain[i] && a.pos.z > -4 && (q.x < 768 || q.x > 1024) && q.y < 640)
			{
				upAgain[i] = 1;
				upN++;
				Info(String.Format("up out of the pit at %.1f s: %s %s", (level.maptime - fl.startedAt) / 35., a.GetClassName(), Where(a)));
			}
			int sd = q.y < 640 ? (q.x < 760 ? -1 : q.x > 1032 ? 1 : 0) : 0;
			if (sd && side0[i] && sd != side0[i] && !crossed[i]) { crossed[i] = 1; crossN++; Info(String.Format("across the mound at %.1f s: %s %s", (level.maptime - fl.startedAt) / 35., a.GetClassName(), Where(a))); }
			if (sd) side0[i] = sd;
			if (L.OnGallery(a) && !onGal[i])
			{
				onGal[i] = 1;
				if (!a.bFloat && !a.bNoGravity) galN++;
				Info(String.Format("on the gallery at %.1f s: %s %s%s", (level.maptime - fl.startedAt) / 35., a.GetClassName(), Where(a), (a.bFloat || a.bNoGravity) ? " (flying)" : " (ON FOOT)"));
			}
		}
		maxPit = max(maxPit, inPit);
	}
	void FloodRuinChecks()
	{
		Info(String.Format("the ruin: %d of the flood went down into the pit (at most %d there at once), %d came up out of it again, %d crossed the mound from the hall to the ledge or back; %d on the gallery on foot",
			downN, maxPit, upN, crossN, galN));
		Check("floodNotOnTheGalleryOnFoot", galN == 0, String.Format("%d", galN));
	}

	// mode 14: the pictures
	void RuinView(Actor mo, int t, int at, Vector2 p, double ang, string what, double pitch = 0)
	{
		if (t == at) { PoseV(mo, p, ang, pitch); Info(String.Format("view at tic %d: %s; at (%.1f,%.1f,%.1f) facing %.0f pitch %.0f", at + 20, what, p.x, p.y, mo.pos.z, ang, pitch)); }
	}
	Vector2 TH(double x, double y) { return (x, y) + L.hallFO; }
	void RuinViews(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 1) fl.held = true;
		double se = Toward2(OH(80, 736), OH(820, 160));
		RuinView(mo, t, 10, OH(80, 736), 0, "01 the first look from the breach's inner end: east along the gallery");
		RuinView(mo, t, 40, OH(80, 736), se, "02 the first look: south-east across the hall to the hole and the mound", 10);
		RuinView(mo, t, 70, OH(80, 736), 270, "03 the first look: south, down at GREEN's wall", 18);
		RuinView(mo, t, 100, OH(384, 736), Toward2(OH(384, 736), OH(0, 320)), "04 from the gallery's middle toward RED's wall", 14);
		RuinView(mo, t, 130, OH(500, 320), 180, "05 the hall's floor from x 500 toward RED's far side");
		RuinView(mo, t, 160, OH(384, 430), 270, "06 the hall's floor toward frame 113 and the pictures");
		RuinView(mo, t, 190, OH(400, 320), Toward2(OH(400, 320), OH(896, 150)), "07 from x 400, y 320 toward the mound and the hole", -12);
		RuinView(mo, t, 220, OH(430, 420), Toward2(OH(430, 420), OH(720, 700)), "08 the north-east corner, the gallery's broken end and the heap", -4);
		RuinView(mo, t, 250, OH(896, 600), 270, "09 from the pit's floor south up the mound", -14);
		RuinView(mo, t, 280, OH(896, 470), 90, "10 from the pit's floor north at frame 114", -4);
		RuinView(mo, t, 310, OH(880, 100), 165, "11 from the mound's crest back west over the hall", 4);
		RuinView(mo, t, 340, OH(1200, 320), 180, "12 from the ledge west");
		RuinView(mo, t, 370, OH(140, 736), 300, "13 from the gallery toward the hall's south-west, GREEN and the runner", 16);
		RuinView(mo, t, 400, TH(80, 736), se, "14 TRUE MAP01: as 02", 10);
		RuinView(mo, t, 430, TH(500, 320), 180, "15 TRUE MAP01: as 05");
		RuinView(mo, t, 460, TH(400, 320), Toward2(OH(400, 320), OH(896, 150)), "16 TRUE MAP01: as 07", -12);
		if (t == 490) { Check("viewsTaken", true); Done("ruinViews"); }
	}

	// === MODE=15: slow through the doors (Vadim, 2026-12-12: "I often get trapped by time door, when I step into
	// capsule slowly") =================================================================================================
	// Three doors, each walked by the engine's own movement (his speed set each tic, the move the engine's: portals,
	// lines, sliding): the time door (OLD_FRAME onto CAPSULE_DOOR, from the old cell north into the capsule), the
	// capsule's door (CAPSULE_DOOR onto NIGHT_WEST, south out of the capsule into the night room's west end) and the
	// mouth (NIGHT_MOUTH onto CELL_SOUTH). Each at 1, 2 and 4 units a tic from 40 before the line to 40 past the far
	// line, and once stopping for a second at every 4 units from 24 before the line to 40 past it: at each stop a step
	// of 2 on, 4 back and 2 on again. His progress d: before the crossing minus his distance from the near line, after
	// it his distance past the far line. Stuck: 3 tics with no progress while he is driven. On: a step on moves him on
	// (all three doors); back: a step back moves him back, through the time door and the capsule's door into the room
	// he came from while the door is still open behind him (the mouth has no way back: reported only).
	enum SlowDoorKinds { SD_TIME, SD_CAPSULE, SD_MOUTH }
	int sdDoor, sdTrial, sdStop, sdPhase, sdStill, sdT, sdStuckAt;
	double sdLast, sdD0;
	bool sdOn, sdBack, sdAll;
	string sdLog;
	int sdA() { return sdDoor == SD_TIME ? AjarLoop.OLD_FRAME : sdDoor == SD_CAPSULE ? AjarLoop.CAPSULE_DOOR : AjarLoop.NIGHT_MOUTH; }
	int sdB() { return sdDoor == SD_TIME ? AjarLoop.CAPSULE_DOOR : sdDoor == SD_CAPSULE ? AjarLoop.NIGHT_WEST : AjarLoop.CELL_SOUTH; }
	string sdName() { return sdDoor == SD_TIME ? "timeDoor" : sdDoor == SD_CAPSULE ? "capsuleDoor" : "mouth"; }
	// a line's signed distance, positive on the side of the room ref stands in
	double SideDist(int id, Vector2 p, Vector2 ref)
	{
		Line l = Ln(id);
		Vector2 d = l.delta.Unit(), n = (d.y, -d.x);
		double s = ((ref - l.v1.p) dot n) > 0 ? 1 : -1;
		return s * ((p - l.v1.p) dot n);
	}
	// a point in the room before the door, and one in the room past it
	Vector2 NearRef() { return sdDoor == SD_TIME ? OC(128, -1400) : sdDoor == SD_CAPSULE ? (L.cx, L.gi - 128) : (L.nx + L.nlen - 100, L.ny + 128); }
	Vector2 FarRef() { return sdDoor == SD_TIME ? (L.cx, L.gi - 128) : sdDoor == SD_CAPSULE ? (L.nx + 100, L.ny + 128) : L.T(128, -1400); }
	// his progress: which side is told by the region he stands in
	double Progress(Actor mo)
	{
		string r = Region(mo);
		bool near = sdDoor == SD_TIME ? r == "oldcell" : sdDoor == SD_CAPSULE ? r == "capsule" : r == "night";
		bool far = sdDoor == SD_TIME ? r == "capsule" : sdDoor == SD_CAPSULE ? r == "night" : r == "truecell";
		if (near) return -SideDist(sdA(), mo.pos.xy, NearRef());
		if (far || sdDoor == SD_MOUTH) return SideDist(sdB(), mo.pos.xy, FarRef());   // (the mouth: the nook behind the brick is past the line, negative)
		return -999;
	}
	// the door as it is before he walks: the state the walk to it leaves
	void SdReset(PlayerPawn mo)
	{
		if (L.fig) L.fig.Destroy();
		if (L.pack) L.pack.Destroy();
		L.hold = true;                  // the capsule's scene does not run (it is not walked here)
		if (sdDoor == SD_TIME)
		{
			L.phase = AjarLoop.BEFORE;  // the next tic opens the time door again (RED is off its frame)
			L.scene = -1;
		}
		else if (sdDoor == SD_CAPSULE)
		{
			L.phase = AjarLoop.CAPSULE;
			if (!L.capsuleOpen) L.OpenCapsule();
		}
		else Reopen();
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
	}
	// posed d before the near line, facing through it
	void SdPose(PlayerPawn mo, double d)
	{
		Line l = Ln(sdA());
		Vector2 u = l.delta.Unit(), n = (u.y, -u.x);
		if (SideDist(sdA(), Mouth(sdA()) + n, NearRef()) < 0) n = -n;     // into the room before the door
		Vector2 p = Mouth(sdA()) + n * d;
		PoseV(mo, p, VectorAngle(-n.x, -n.y));
		mo.vel = (0, 0, 0);
	}
	// driven at v a tic straight on (his facing: a portal turns it)
	void SdDrive(PlayerPawn mo, double v) { mo.vel.xy = Actor.AngleToVector(mo.angle, v); }
	void SdOut(string name, bool ok, string info)
	{
		if (!ok) sdAll = false;
		Check(name, ok, info);
	}
	// the door's state for the log
	string SdState()
	{
		return String.Format("phase %d, time door %d, capsule open %d, south shut %d; %s; %s", L.phase, L.timeDoor, L.capsuleOpen, L.southShut, LineS(sdA()), LineS(sdB()));
	}
	void SlowDoors(PlayerPawn mo)
	{
		switch (st)
		{
		case 0:     // RED taken down from the old cell (as the walk does): the time door opens in the frame
			if (stT == 1)
			{
				mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
				PoseAt(mo, AjarLoop.OLD_FRAME, 40);
				PressUse(mo);
			}
			if (stT == 3)
			{
				Check("slowTimeDoorOpen", L.timeDoor && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR) && h.carried == red, SdState());
				h.carried = null;           // (Arrive takes it out of his hands; in his hands or not, the doors are the same)
				red.carried = true;
				red.Hide();
				sdDoor = SD_TIME; sdTrial = 0; sdAll = true;
				Go();
			}
			break;
		case 1:     // a trial: speeds 1, 2, 4 (trials 0..2), then the stops (trial 3)
			// posed before the door first, then the door made as it was (posed after, the tic between would find him
			// still where the last trial left him, past the door, and shut it again)
			if (stT == 1) { SdPose(mo, 40); sdPhase = 0; sdStill = 0; sdStop = 0; sdT = 0; sdStuckAt = 0; sdOn = sdBack = true; sdLog = ""; }
			if (stT == 2) SdReset(mo);
			if (stT == 3) { SdPose(mo, 40); sdLast = Progress(mo); }
			if (stT < 4) break;
			if (sdTrial < 3) SlowWalk(mo, sdTrial == 0 ? 1 : sdTrial == 1 ? 2 : 4);
			else SlowStops(mo);
			break;
		case 2:     // the next trial, the next door
			if (++sdTrial > 3) { sdTrial = 0; sdDoor++; }
			if (sdDoor > SD_MOUTH)
			{
				Check("slowThroughEveryDoor", sdAll, "");
				Done("slowDoors");
				Go();
			}
			else Jump(1);
			break;
		}
	}
	// at v a tic from 40 before to 40 past: never stuck, and in at the end; then a step back and on
	void SlowWalk(PlayerPawn mo, double v)
	{
		string name = String.Format("slow%s%d", sdName(), v);
		double d = Progress(mo);
		if (sdPhase == 0)
		{
			if (d >= 40 - 0.01) { mo.vel = (0, 0, 0); sdPhase = 1; sdT = 0; return; }
			if (stT > 4 && d < sdLast + 0.01) { if (++sdStill >= 3 && !sdStuckAt) { sdStuckAt = stT; sdLog = String.Format("stuck at d %.2f: %s; %s", d, Where(mo), SdState()); } }
			else sdStill = 0;
			sdLast = d;
			if (sdStuckAt && stT > sdStuckAt + 35) { SdOut(name, false, sdLog); Go(); return; }
			SdDrive(mo, min(v, 40 - d));
			if (stT > 300) { SdOut(name, false, String.Format("not through in 300 tics: d %.2f, %s", d, Where(mo))); Go(); }
			return;
		}
		// at 40 past: a step back and one on
		sdT++;
		if (sdT == 1) { sdD0 = d; SdDrive(mo, -2); }
		else if (sdT == 2) { mo.vel = (0, 0, 0); sdBack = d < sdD0 - 1.5; sdD0 = d; SdDrive(mo, 2); }
		else if (sdT == 3)
		{
			mo.vel = (0, 0, 0);
			sdOn = d > sdD0 + 1.5;
			SdOut(name, !sdStuckAt && sdBack && sdOn, String.Format("through at d %.2f, %s; back %d, on %d; %s", d, Where(mo), sdBack, sdOn, SdState()));
			Go();
		}
	}
	// stops every 4 from 24 before to 40 past, a second each; at each a step of 2 on, 4 back, 2 on
	void SlowStops(PlayerPawn mo)
	{
		string name = String.Format("slow%sStops", sdName());
		double d = Progress(mo);
		double at = -24 + 4 * sdStop;
		if (sdPhase == 0)       // to the stop
		{
			if (d >= at - 0.01) { mo.vel = (0, 0, 0); sdPhase = 1; sdT = 0; return; }
			if (d < sdLast + 0.01) { if (++sdStill >= 3) { SdOut(name, false, String.Format("stuck before the stop at %.0f: d %.2f, %s; %s", at, d, Where(mo), SdState())); Go(); return; } }
			else sdStill = 0;
			sdLast = d;
			SdDrive(mo, min(2, at - d));
			return;
		}
		sdT++;                  // stopped: a second, then the steps
		if (sdT < 35) { mo.vel = (0, 0, 0); return; }
		if (sdT == 35) { sdD0 = d; SdDrive(mo, 2); }
		else if (sdT == 36) { mo.vel = (0, 0, 0); bool on = d > sdD0 + 1.5; if (!on) { sdOn = false; sdLog.AppendFormat(" [on refused at %.0f: d %.2f, %s]", at, d, Where(mo)); } sdD0 = d; SdDrive(mo, -2); }
		else if (sdT == 37) { SdDrive(mo, -2); }
		else if (sdT == 38)
		{
			mo.vel = (0, 0, 0);
			bool back = d < sdD0 - 3;
			if (!back && sdDoor != SD_MOUTH) { sdBack = false; sdLog.AppendFormat(" [back refused at %.0f: d %.2f from %.2f, %s]", at, d, sdD0, Where(mo)); }
			if (!back && sdDoor == SD_MOUTH) sdLog.AppendFormat(" [mouth: no back at %.0f]", at);
			sdD0 = d;
			SdDrive(mo, 2);
		}
		else if (sdT == 39) { SdDrive(mo, 2); }
		else if (sdT == 40)
		{
			mo.vel = (0, 0, 0);
			sdLast = d;
			if (++sdStop > 16)
			{
				SdOut(name, sdOn && sdBack, String.Format("at the last stop d %.2f, %s;%s; %s", d, Where(mo), sdLog, SdState()));
				Go();
				return;
			}
			sdPhase = 0;
			sdStill = 0;
		}
	}

	// === MODE 19: the trap search ======================================================================================
	// Each stage: a short walk or a USE, then what came of it (Info), the rule watched every tic (TrapRule). The walks are
	// real movement (the player's own commands); a pose only where he could have walked (along the night room).
	bool trArmed;
	int trBad, trPortBad, trTics;
	string trLog, trPortLog, trSeen;
	void TrapRule(PlayerPawn mo)
	{
		if (!trArmed && h.carried == red) trArmed = true;
		if (!trArmed) return;
		trTics++;
		string r = Region(mo);
		bool redInTrue = red.frame == F(AjarLoop.TRUE_FRAME) || h.carried == red || (!red.frame && !red.carried && L.InTrueCell(red.pos.xy));
		bool ok;
		if (r == "oldcell") ok = h.carried == red || red.frame == F(AjarLoop.OLD_FRAME) || LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR);
		else if (r == "capsule") ok = LinkedTo(AjarLoop.CAPSULE_DOOR, AjarLoop.OLD_FRAME) || LinkedTo(AjarLoop.CAPSULE_DOOR, AjarLoop.NIGHT_WEST) || (L.phase == AjarLoop.CAPSULE && !L.capsuleOpen && L.step < 10);
		else if (r == "night") ok = LinkedTo(AjarLoop.NIGHT_MOUTH, AjarLoop.CELL_SOUTH) && (L.phase == AjarLoop.NIGHT || L.phase == AjarLoop.HUNG || (L.phase == AjarLoop.CAPSULE && L.capsuleOpen));
		else if (r == "truecell") ok = redInTrue;
		else if (r == "hallF") ok = L.phase == AjarLoop.HUNG || L.phase == AjarLoop.ENDED;
		else ok = InRecess(mo);
		if (trSeen.IndexOf(r .. " ") < 0) trSeen.AppendFormat("%s ", r);
		if (!ok)
		{
			trBad++;
			if (trBad <= 4) trLog.AppendFormat(" [tic %d, step %d: %s; phase %d, %s; RED %s]", tic, st, Where(mo), L.phase, LineS(AjarLoop.CAPSULE_DOOR), DoorS(red));
		}
		// what the end's lines open onto (tools/ajarend.py): never anything else
		static const int IDS[] = { 111, 2682, 2683, 2684, 101, 201, 112, 261, 2692, 2694, 2696, 2698 };
		for (int i = 0; i < IDS.Size(); i++)
		{
			Line l = Ln(IDS[i]);
			if (!l) continue;
			Line d = l.getPortalDestination();
			int to = d && !(l.flags & Line.ML_BLOCKING) ? d.GetID(0) : 0;
			bool good;
			switch (IDS[i])
			{
			case 111: good = to == 0 || to == AjarLoop.OLD_FAR || to == AjarLoop.CAPSULE_DOOR; break;
			case 2682: good = to == 0 || to == AjarLoop.OLD_FRAME || to == AjarLoop.NIGHT_WEST; break;
			case 2683: good = to == 0 || to == AjarLoop.CAPSULE_DOOR; break;
			case 2684: good = to == AjarLoop.CELL_SOUTH; break;
			case 101: good = to == 0 || to == AjarLoop.RED_FAR; break;
			case 201: good = to == 0 || to == AjarLoop.TRUE_FRAME || to == AjarLoop.WATCH_FRAME; break;
			case 112: good = to == 0 || to == AjarLoop.RED_FAR; break;
			case 261: good = to == 0 || to == AjarLoop.OLD_FRAME; break;
			default: good = to == 0; break;
			}
			if (!good)
			{
				trPortBad++;
				if (trPortBad <= 4) trPortLog.AppendFormat(" [tic %d, step %d: %s]", tic, st, LineS(IDS[i]));
			}
		}
	}
	// in one of the end's recesses (16 deep, then the stub), crossing: between two of the places
	bool InRecess(Actor mo)
	{
		static const int IDS[] = { 111, 2682, 2683, 2684, 2685, 101, 201 };
		for (int i = 0; i < IDS.Size(); i++)
		{
			Line l = Ln(IDS[i]);
			if (l && AjarSense.DistTo(l, mo.pos.xy) < 72) return true;
		}
		return false;
	}
	bool trTurned, trLooksDone;
	string trWas;
	// every line portal open at the start, and onto what (the far sides of the doors hung, nothing else)
	void OpenPortals()
	{
		string s = "";
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			Line d = l.getPortalDestination();
			if (!d || (l.flags & Line.ML_BLOCKING)) continue;
			n++;
			if (n <= 40) s.AppendFormat(" %d>%d", l.GetID(0), d.GetID(0));
		}
		Info(String.Format("trap search: %d line portals open at the start:%s", n, s));
	}
	// what came of a stage
	void TrInfo(PlayerPawn mo, string what)
	{
		Info(String.Format("trap search %d %s: %s; hand %s; phase %d, capsule open %d, south shut %d; RED %s; 111 %s; 2682 %s; 2683 %s; said \"%s\"",
			st, what, Where(mo), Hand(), L.phase, L.capsuleOpen, L.southShut, DoorS(red), LineS(AjarLoop.OLD_FRAME), LineS(AjarLoop.CAPSULE_DOOR), LineS(AjarLoop.NIGHT_WEST), lastSaid));
		lastSaid = "";
	}
	Vector2 trTo;
	AjarDoor trHand;
	string trSaid;
	void TrapSearch(PlayerPawn mo)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		TrapRule(mo);
		Vector2 tc = L.trueO;
		switch (st)
		{
		case 0:     // in the old cell, RED hung in 111: USE at it with empty hands (takes it), again (hangs it again), again
			if (stT == 1 && !trLooksDone) { OpenPortals(); Jump(50); break; }
			if (stT == 1)
			{
				Check("trapStartRedHungIn111", red.frame == F(AjarLoop.OLD_FRAME) && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.OLD_FAR) && L.phase == AjarLoop.BEFORE, DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME));
				PoseAt(mo, AjarLoop.OLD_FRAME, 40);
				PressUse(mo);
			}
			if (stT == 3) { TrInfo(mo, "RED taken off 111"); Check("trapRedTaken", h.carried == red && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR), DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME)); PressUse(mo); }
			if (stT == 6) { TrInfo(mo, "RED hung in 111 again"); Check("trapRedHungAgain", red.frame == F(AjarLoop.OLD_FRAME) && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.OLD_FAR) && !LinkedTo(AjarLoop.CAPSULE_DOOR, AjarLoop.OLD_FRAME), DoorS(red) .. "; " .. LineS(AjarLoop.OLD_FRAME)); PressUse(mo); }
			if (stT == 9) { TrInfo(mo, "RED taken again"); Go(); }
			break;
		case 1:     // north into the time door, a step into the capsule (not clear of its door), and back: in the old cell, RED in hand
			if (stT == 1) { PoseAt(mo, AjarLoop.OLD_FRAME, 40); mo.angle = 90; Keys(WALKKEY); }
			if (stT < 30 && Region(mo) == "capsule" && fwd) { Keys(); mo.vel = (0, 0, 0); }
			if (stT == 30) { TrInfo(mo, "a step into the capsule"); Check("trapStepIntoCapsuleNotArrived", Region(mo) == "capsule" && L.phase == AjarLoop.BEFORE, Where(mo)); mo.angle = 270; Keys(WALKKEY); }
			if (stT > 30 && Region(mo) == "oldcell" && mo.pos.y - L.oldO.y < -1300) Keys();
			if (stT == 90) { TrInfo(mo, "back in the old cell"); Check("trapBackInOldCellRedInHand", Region(mo) == "oldcell" && h.carried == red && LinkedTo(AjarLoop.OLD_FRAME, AjarLoop.CAPSULE_DOOR), Where(mo)); Go(); }
			break;
		case 2:     // into the capsule, clear: Arrive
			if (stT == 1) { PoseAt(mo, AjarLoop.OLD_FRAME, 40); mo.angle = 90; Keys(WALKKEY); }
			if (L.phase == AjarLoop.CAPSULE && fwd) { Keys(); }
			if (stT == 60) { TrInfo(mo, "into the capsule"); Check("trapArrived", L.phase == AjarLoop.CAPSULE && Region(mo) == "capsule" && Walled(AjarLoop.CAPSULE_DOOR, AjarLoop.TIME_TEX) && Walled(AjarLoop.OLD_FRAME, "AJFRAME"), Where(mo)); Go(); }
			break;
		case 3:     // back south at the time door, shut: he stays; USE at it
			if (stT == 1) { mo.angle = 270; Keys(WALKKEY); }
			if (stT == 40) { Keys(); PressUse(mo); }
			if (stT == 42) { TrInfo(mo, "at the shut time door, from the capsule"); Check("trapTimeDoorShutBehind", Region(mo) == "capsule" && L.phase == AjarLoop.CAPSULE, Where(mo)); Go(); }
			break;
		case 4:     // behind the pane to the scene's end
			if (stT == 1) Pose(mo, L.cx, L.gi - 20, 90);
			if (L.capsuleOpen) { TrInfo(mo, "the capsule's door open"); Go(); }
			else if (stT > 700) { Check("trapCapsuleOpens", false, String.Format("step %d", L.step)); Go(); }
			break;
		case 5:     // out of the capsule into the night room's west end, not 48 in; back into the capsule; out again
			if (stT == 1) { Pose(mo, L.cx, L.gi - 200, 270); Keys(WALKKEY); }
			if (Region(mo) == "night" && fwd && stT < 100) { Keys(); mo.vel = (0, 0, 0); }
			if (stT == 60) { TrInfo(mo, "a step into the night room"); Check("trapNightBeforeGoneOut", Region(mo) == "night" && mo.pos.x < L.nx + 48 && L.phase == AjarLoop.CAPSULE, Where(mo)); mo.angle = 180; Keys(WALKKEY); }
			if (stT > 60 && stT < 140 && Region(mo) == "capsule" && mo.pos.y > L.gi - 180) Keys();
			if (stT == 140) { TrInfo(mo, "back in the capsule"); Check("trapBackIntoCapsule", Region(mo) == "capsule" && L.phase == AjarLoop.CAPSULE && L.capsuleOpen, Where(mo)); PressUse(mo); }
			if (stT == 142) { Pose(mo, L.cx, L.gi - 200, 270); Keys(WALKKEY); }
			if (stT > 142 && Region(mo) == "night" && fwd) { Keys(); mo.vel = (0, 0, 0); }
			if (stT == 200) { mo.angle = 180; PressUse(mo); }
			if (stT == 202) { TrInfo(mo, "USE west at the night room's west end, still open"); Go(); }
			break;
		case 6:     // east past 48: GoneOut; then back west at the west end: shut; USE at it
			if (stT == 1) { mo.angle = 0; Keys(WALKKEY); }
			if (L.phase == AjarLoop.NIGHT && mo.pos.x > L.nx + 80 && fwd) { Keys(); }
			if (stT == 60) { TrInfo(mo, "gone out"); Check("trapGoneOutRedInTrueCell", L.phase == AjarLoop.NIGHT && Leans(red, L.T(AjarLoop.RED_X, AjarLoop.RED_Y)) && Walled(AjarLoop.NIGHT_WEST, AjarLoop.TIME_TEX), DoorS(red)); mo.angle = 180; Keys(WALKKEY); }
			if (stT == 140) { Keys(); PressUse(mo); }
			if (stT == 142) { TrInfo(mo, "at the shut west end, USE"); Check("trapWestEndShut", Region(mo) == "night", Where(mo)); Go(); }
			break;
		case 7:     // along the room (posed 300 short of the mouth), east into the mouth: the true cell; at once back south
			if (stT == 1) { Pose(mo, L.nx + L.nlen - 300, L.ny + 128, 0); Keys(WALKKEY); }
			if (stT > 1 && !trTurned && Region(mo) == "truecell") { trTurned = true; mo.vel = (0, 0, 0); TrInfo(mo, "through the mouth"); mo.angle = 270; Keys(WALKKEY); trTo = mo.pos.xy; }
			if (stT == 140) { Keys(); TrInfo(mo, "back south at once"); mo.angle = 90; Keys(WALKKEY); }
			if (stT > 140 && Region(mo) == "truecell" && mo.pos.y - tc.y > -1440) Keys();
			if (stT == 220)
			{
				// the stub behind the cell's south wall is open to him only until he is clear of it (ShutSouth): back
				// into it is no trap, he walks out again into the cell, and then it is a wall
				TrInfo(mo, "north again");
				Check("trapNoWayBackThroughTheMouth", Region(mo) == "truecell" && L.southShut && !LinkedTo(AjarLoop.CELL_SOUTH, AjarLoop.NIGHT_MOUTH), Where(mo));
				Go();
			}
			break;
		case 50: case 51: case 52: case 53:     // the far sides no door opens: walked into, from in front of each
			{
				static const int LK[] = { 2692, 2694, 2696, 2698 };
				int id = LK[st - 50];
				if (stT == 1)
				{
					if (!Ln(id)) { Info(String.Format("trap search: no line %d", id)); Go(); break; }
					PoseAt(mo, id, 40);
					trWas = Region(mo);
					Keys(WALKKEY);
				}
				if (stT == 40)
				{
					Keys();
					string r = Region(mo);
					TrInfo(mo, String.Format("walked into %d from the %s", id, trWas));
					Check(String.Format("trapLook%dShut", id), r == trWas && (Ln(id).flags & Line.ML_BLOCKING) && !Ln(id).getPortalDestination(),
						String.Format("from the %s to %s; %s", trWas, Where(mo), LineS(id)));
					// then USE at it, twice (Vadim, 2026-12-19: the old hall's BLUE and YELLOW forty years old, as GREEN in 113):
					// the old hall's two say GREEN's words (the long ones first, then within then.zs OLD_QUIET the short), the
					// true MAP01's nothing; nothing changes: the face shut with its picture, he where he was, his hands as they were
					PoseAt(mo, id, 40);
					trTo = mo.pos.xy;
					trHand = h.carried;
					h.oldSaidAt = 0;
					lastSaid = "";
					PressUse(mo);
				}
				bool oldFace = id == AjarLoop.OLD_BLUE || id == AjarLoop.OLD_YELLOW;
				string pic = AjarLoop.LOOKS_TEX[st - 50];
				if (stT == 42)
				{
					trSaid = lastSaid;
					lastSaid = "";
					PressUse(mo);
				}
				if (stT == 44)
				{
					bool same = Region(mo) == trWas && (mo.pos.xy - trTo).Length() < 1 && h.carried == trHand && Walled(id, pic);
					string second = lastSaid;
					TrInfo(mo, String.Format("USE at %d twice: \"%s\", \"%s\"", id, trSaid, second));
					if (oldFace) Check(String.Format("trapLook%dOldWords", id), trSaid == "Rusted to its frame. Forty years." && second == "Rusted to its frame." && same,
						String.Format("said \"%s\" then \"%s\"; %s; %s, mid %s", trSaid, second, Where(mo), LineS(id), TexMan.GetName(Ln(id).sidedef[0].GetTexture(Side.mid))));
					else Check(String.Format("trapLook%dUseSilent", id), trSaid == "" && second == "" && same,
						String.Format("said \"%s\" then \"%s\"; %s; %s, mid %s", trSaid, second, Where(mo), LineS(id), TexMan.GetName(Ln(id).sidedef[0].GetTexture(Side.mid))));
					Go();
				}
			}
			break;
		case 54:
			trLooksDone = true;
			Jump(0);
			break;
		case 8:     // USE at the cell's south wall, at the empty frame 101 with empty hands
			if (stT == 1) { PoseV(mo, L.T(128, -1460), 270); PressUse(mo); }
			if (stT == 3) { TrInfo(mo, "USE at the south wall"); PoseAt(mo, AjarLoop.TRUE_FRAME, 40); PressUse(mo); }
			if (stT == 5) { TrInfo(mo, "USE at 101, empty-handed"); Check("trapRedLeansInTrueCell", Leans(red, L.T(AjarLoop.RED_X, AjarLoop.RED_Y)) && !F(AjarLoop.TRUE_FRAME).door, DoorS(red)); Go(); }
			break;
		case 9:     // RED taken, hung in 101, taken down again (in hand in the true cell), hung again
			if (stT == 1)
			{
				Vector2 p = L.T(AjarLoop.RED_X + 24, AjarLoop.RED_Y - 40);
				Vector2 d = L.T(AjarLoop.RED_X, AjarLoop.RED_Y) - p;
				Pose(mo, p.x, p.y, VectorAngle(d.x, d.y));
				PressUse(mo);
			}
			if (stT == 3) { TrInfo(mo, "RED taken in the true cell"); PoseAt(mo, AjarLoop.TRUE_FRAME, 40); PressUse(mo); }
			if (stT == 5) { TrInfo(mo, "RED hung in 101"); Check("trapHungIn101", L.phase == AjarLoop.HUNG && LinkedTo(AjarLoop.TRUE_FRAME, AjarLoop.RED_FAR), DoorS(red)); PressUse(mo); }
			if (stT == 7) { TrInfo(mo, "RED taken down again"); Check("trapTakenDownAgain", L.phase == AjarLoop.NIGHT && h.carried == red, DoorS(red)); PressUse(mo); }
			if (stT == 9) { TrInfo(mo, "RED hung again"); Check("trapHungAgain", L.phase == AjarLoop.HUNG && red.frame == F(AjarLoop.TRUE_FRAME), DoorS(red)); Go(); }
			break;
		case 10:    // a step through RED into MAP01's hall (short of 192), and back into the cell
			if (stT == 1) { PoseV(mo, L.T(128, -1340), 90); Keys(WALKKEY); }
			if (Region(mo) == "hallF" && fwd && stT < 50) { Keys(); mo.vel = (0, 0, 0); }
			if (stT == 50) { TrInfo(mo, "a step into MAP01's hall"); Check("trapIntoHallNotEnded", Region(mo) == "hallF" && L.phase == AjarLoop.HUNG, Where(mo)); mo.angle += 180; Keys(WALKKEY); }
			if (stT > 50 && Region(mo) == "truecell" && mo.pos.y - tc.y < -1300) Keys();
			if (stT == 140) { TrInfo(mo, "back in the true cell"); Check("trapBackInTrueCell", Region(mo) == "truecell" && L.phase == AjarLoop.HUNG, Where(mo)); Go(); }
			break;
		case 11:    // and through: THE END
			if (stT == 1) { PoseV(mo, L.T(128, -1340), 90); Keys(WALKKEY); }
			if (L.phase == AjarLoop.ENDED)
			{
				Keys();
				TrInfo(mo, "THE END");
				Check("trapTheEnd", Region(mo) == "hallF", Where(mo));
				Check("neverWithoutWayOn", trBad == 0, String.Format("%d tics of %d without a way on;%s; places seen: %s", trBad, trTics, trLog, trSeen));
				Check("portalsAsBuilt", trPortBad == 0, String.Format("%d;%s", trPortBad, trPortLog));
				Done("traps");
				mo.GiveInventory("LoopTestDone", 1);
				Go();
			}
			else if (stT > 200) { Check("trapTheEnd", false, Where(mo)); Check("neverWithoutWayOn", trBad == 0, trLog); Done("traps"); mo.GiveInventory("LoopTestDone", 1); Go(); }
			break;
		}
	}

	// === MODES 16, 17, 18: the closing sequence (finale.zs) ============================================================
	// 16 short: the order (music, THE END, the pictures in order, the cards in order, the last card, the title over the
	//    last picture), its length, and where the game goes after it; 17 at full time: skipping (a press in the first
	//    picture does nothing; from the second a press asks, a second press within SKIP_TICS ends it, one after them
	//    asks again); 18 at full time, for the frames on screen (tools/smoke_LOOP_18.cfg takes them).
	// To the step quickly, as mode 6 does: RED leaning in the true cell, taken and hung in 101, then the walk into
	// MAP01's hall (as the walk's step 107). The presses are AjarFinale.Press(), as a USE or fire key's would be (the
	// key is read from the player's command, which a test cannot set for the next tic: the engine writes it anew).
	int finAt, finPress, finAsked;
	bool finSkipOk;
	string finLog;
	bool NextOk(string next)
	{
		if (!onMap30) return next ~== level.mapname;
		// EndTitle: the engine names the end sequence it makes of it "enDSeQ" and a number (g_mapinfo.cpp)
		return next ~== "EndTitle" || next.Left(6) ~== "enDSeQ";
	}
	void Finale(PlayerPawn mo, int t)
	{
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (t == 0)
		{
			L.phase = AjarLoop.NIGHT;
			if (red.frame) h.Unhang(red.frame);
			red.args[0] = AjarLoop.RED_FAR;
			L.Lean(L.T(AjarLoop.RED_X, AjarLoop.RED_Y));
			PoseV(mo, L.T(128, -1420), 90);
		}
		if (t == 2) { h.Take(mo, 1); F(101).Activate(mo); }
		if (t == 4) { PoseV(mo, L.T(128, -1340), 90); Keys(WALKKEY); }
		if (t > 4 && !finAt && L.phase == AjarLoop.ENDED)
		{
			Keys();
			finAt = tic;
			endTic = tic;
			Check("finaleStarts", L.finale && L.finale.music == "AJM_ENE2" && L.caption == "THE END" && level.isFrozen() && L.finale.brief == (mode == 16),
				String.Format("%s; music %s, caption %s, short %d", Where(mo), L.finale ? L.finale.music : "none", L.caption, L.finale ? L.finale.brief : -1));
			let f = L.finale;
			for (int i = 0; f && i < f.PicCount(); i++)
			{
				TextureID tx = TexMan.CheckForTexture(f.PicName(i), TexMan.Type_Any);
				Vector2 sz = tx.IsValid() ? TexMan.GetScaledSize(tx) : (0, 0);
				string nm = AjarFinale.LevelName(f.PicMap(i));
				bool ok = tx.IsValid() && sz.x == 1024 && sz.y == 640 && (f.PicMap(i) == "" ? i == f.PicCount() - 1 : nm != "");
				if (!ok) finLog.AppendFormat(" [%s: %s %dx%d, %s]", f.PicName(i), tx.IsValid() ? "there" : "MISSING", sz.x, sz.y, nm);
				Info(String.Format("picture %d: %s, %s \"%s\", %dx%d", i + 1, f.PicName(i), f.PicMap(i), nm, sz.x, sz.y));
			}
			Check("finalePicturesThere", f && finLog == "" && f.PicCount() == f.PicMapCount() && f.PicCount() >= 18 && f.PicCount() <= 20
				&& TexMan.CheckForTexture("AJLOGO", TexMan.Type_Any).IsValid(), String.Format("%d pictures;%s", f.PicCount(), finLog));
		}
		if (!finAt || !L.finale) return;
		let f = L.finale;
		int ft = tic - finAt;
		if (mode == 17)
		{
			int p2 = f.PicAt(1);
			if (ft == f.PicAt(0) + 20) { f.Press(); Check("skipNotInTheFirstPicture", f.skipAsk < 0 && !f.over, String.Format("asked at %d", f.skipAsk)); }
			if (ft == p2 + 10) { f.Press(); Check("skipAsks", f.skipAsk == f.t && !f.over, String.Format("asked at %d (its tic %d)", f.skipAsk, ft)); }
			if (ft == p2 + 10 + f.Tm(AjarFinale.SKIP_TICS) + 10) { f.Press(); Check("skipAsksAgainAfterItsTime", f.skipAsk == f.t && !f.over, String.Format("asked at %d (its tic %d)", f.skipAsk, ft)); }
			if (ft == p2 + 10 + f.Tm(AjarFinale.SKIP_TICS) + 40) { f.Press(); finPress = tic; Check("skippedByASecondPress", f.over && f.skipped, String.Format("over %d, skipped %d", f.over, f.skipped)); }
		}
		if (mode == 18 && ((ft % 105) == 0 || (f.CastIndex(ft) >= 0 && f.CastIndex(ft - 1) != f.CastIndex(ft))))
			Info(String.Format("the sequence at its tic %d (the level's %d): picture %d, card %d, cast %d", ft, level.maptime, f.PicIndex(ft), f.CardIndex(ft), f.CastIndex(ft)));
	}
	void FinaleLeft(WorldEvent e)
	{
		let f = L.finale;
		if (!f) { Check("finaleRan", false, "no sequence"); Done("finale"); return; }
		int len = tic - finAt;
		int n = f.PicCount();
		string pics = "", cards = "";
		bool inOrder = true;
		for (int i = 0; i < n; i++)
		{
			pics.AppendFormat(" %d", f.picShownAt[i]);
			if (!f.skipped && f.picShownAt[i] != f.PicAt(i)) inOrder = false;
		}
		bool cardsOk = f.CardHead(0) == "AJAR" && f.CardHead(f.CardCount() - 1) == "THE END";
		for (int c = 0; c < f.CardCount(); c++)
		{
			cards.AppendFormat(" %d", f.cardShownAt[c]);
			if (!f.skipped && f.cardShownAt[c] != f.PicAt(f.CardFrom(c))) cardsOk = false;
			if (c && f.CardFrom(c) < f.CardFrom(c - 1) + f.CardLen(c - 1)) cardsOk = false;     // one at a time
		}
		if (mode == 17)
		{
			Check("leftWhenSkipped", f.skipped && tic - finPress <= 2 && NextOk(e.NextMap), String.Format("%d tics after the press, next %s", tic - finPress, e.NextMap));
		}
		else
		{
			Check("finaleTheEndThenBlack", f.picShownAt[0] == f.Tm(AjarFinale.END_HOLD) + f.Tm(AjarFinale.TO_BLACK), String.Format("the first picture at %d", f.picShownAt[0]));
			Check("finalePicturesInOrder", inOrder, "shown at" .. pics);
			Check("finaleCardsInOrder", cardsOk, "shown at" .. cards);
			Check("finaleLastPictureTheTitlesCell", f.PicMap(n - 1) == "" && f.CardIndex(f.PicAt(n - 1) + 1) < 0 && f.PicIndex(f.Length() - 1) == n - 1,
				String.Format("the last picture %s from %d to %d", f.PicName(n - 1), f.PicAt(n - 1), f.Length()));
			Check("finaleAsLongAsTheMusic", !f.skipped && len >= f.Length() - 3 && len <= f.Length() + 2 && f.Length() == f.Tm(AjarFinale.MUSIC_TICS),
				String.Format("%d tics (the music %d)", len, f.Tm(AjarFinale.MUSIC_TICS)));
			Check("finaleThenNext", NextOk(e.NextMap), e.NextMap);
			// the cast call (Vadim, 2026-12-13): in order, one at a time, after card 6 and before THE END's card
			static const string WHO[] = { "THE DOOR THIEF", "THE LODGER", "YOUR EARLIER SELF", "OUR HERO" };
			string cast = "";
			bool castOk = f.CastCount() == 4;
			for (int k = 0; k < f.CastCount(); k++)
			{
				cast.AppendFormat(" %s %d", f.CastName(k), f.castShownAt[k]);
				if (k < 4 && f.CastName(k) != WHO[k]) castOk = false;
				if (f.castShownAt[k] != f.CastFrom(k) || (k && f.castShownAt[k] <= f.castShownAt[k - 1])) castOk = false;
				int mid = f.CastFrom(k) + int(f.CastSlot() / 2);
				if (f.CastIndex(mid) != k || f.CardIndex(mid) >= 0) castOk = false;      // alone: no card, no other member
			}
			int c6 = f.CardCount() - 2, cEnd = f.CardCount() - 1;
			int c6End = f.PicAt(f.CardFrom(c6) + f.CardLen(c6));
			bool placed = castOk && f.CardHead(c6) == "Idea and development" && f.CastAt() >= c6End && f.CastAt() + f.Tm(AjarFinale.CAST) <= f.cardShownAt[cEnd]
				&& f.CastIndex(f.CastAt() - 1) < 0 && f.CastIndex(f.cardShownAt[cEnd]) < 0;
			Check("finaleCastCallInOrder", placed, String.Format("shown at%s; card 6 ends %d, the cast %d..%d, THE END's card at %d", cast, c6End, f.CastAt(), f.CastAt() + f.Tm(AjarFinale.CAST), f.cardShownAt[cEnd]));
			Check("finaleTitleCellKeeps13s", AjarFinale.TitleCellTics() >= 455 && AjarFinale.TitleCellTics() <= 470 && f.PicMap(n - 1) == "",
				String.Format("%d tics at full time", AjarFinale.TitleCellTics()));
		}
		Done("finale");
	}
}
