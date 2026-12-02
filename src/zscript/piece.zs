// The Doom piece lab's checks (map PIECE, in build/ajar-classic.pk3: tools/classic.py, entryway_room(), joins
// tools/map_piece.py with Entryway's first room; PLAN.md, "The Doom piece lab"). MAP=PIECE MODE=n tools/smoke.sh.
// Nothing of id's is here: only coordinates of the joined level (Entryway as it is, at (0, 0)).
//   The corridor NOW: x -224..32, y 192..576, and its throat x -128..-64 up to y 704, where Entryway's line 1 (the
//   start ledge's south wall, behind Doom II's start at (-96, 784)) is the seam. The ledge is at 56, the hall
//   below it at 8 (y 832 up). THEN is NOW + (0, 4096): the corridor again and Ajar's anteroom where id's room is.
//   Frames: 101 cut into id's wall (the hall's north wall, x -320..-256 at y 1280), its twin 121 THEN; 103 in the
//   same wall east of the stairs (x 128..192), no twin; 102/122 in the corridor's west wall (y 352..416). RED's
//   far side 201 NOW, 221 THEN (the corridor's south wall). The closet's imp stands in the low passage (-352, 672).
// Tests: 1 the seam (walked both ways by the player and by a monster of the piece, shots and sight through it);
// 2 the clocked door in id's wall and its twin, both ways, the corridor's frame, the refusals; 3 company in id's
// room (the old corpse and the stand-in on id's floor); 4 music by place and time; 5 views (smoke_PIECE_5.cfg).

class PieceTest : EventHandler
{
	const OFF = 4096;
	const WALKKEY = 0x1900;
	int tic, cur, tt;
	int checks, fails;
	AjarHandler h;
	AjarThenHandler th;
	AjarClassic c;
	AjarDoor clocked, shadow, red;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "PIECE"; }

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

	int PieceOf(Actor a) { return a.CurSector.GetUDMFInt('user_piece'); }
	bool InThen(Actor a) { return th.when.InThen(a.pos.xy); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	string Where(Actor a)
	{
		if (!a) return "(gone)";
		return String.Format("(%.1f,%.1f,%.1f) angle %.1f %s piece %d sector %d", a.pos.x, a.pos.y, a.pos.z, a.angle, InThen(a) ? "THEN" : "NOW", PieceOf(a), a.CurSector.Index());
	}
	bool Facing(Actor a, double ang) { return abs(Actor.DeltaAngle(a.angle, ang)) < 1; }
	AjarFrame F(int id) { return h.FindFrame(id); }
	string Music() { return String.Format("playing %s (the engine: %s), changes %d, the last at %d (now %d), wanted %s for %d; the THEN handler's changes %d", c.playing, musplaying.name, c.musicChanges, c.musicAt, level.maptime, c.doomWant, c.doomWaited, th.musicChanges); }
	bool Said(string part) { return h.said.IndexOf(part) >= 0; }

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

	// --- the player's controls: keys "held" for this tic, as classic.zs does ----------------------------------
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
			if (d.Length() < 6) { walking = false; Keys(); mo.vel.xy = (0, 0); }     // (it stops there: the ledge is 128 deep)
			else { mo.angle = VectorAngle(d.x, d.y); fwd = WALKKEY; }
		}
		if (!(fwd || btn)) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.buttons = btn;
		pp.HandleMovement();
	}
	// a real USE: the engine's own CheckUse, looking where the player looks
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}
	void Put(AjarDoor d, Actor mo, Vector2 p)
	{
		h.DropDoor(d, mo);
		h.carried = null;
		d.SetOrigin((p, FloorAt(p)), false);
		d.angle = 90;
	}

	// the monsters of the piece, and what is done with the rest
	Actor Nearest(Vector2 p)
	{
		Actor best;
		double bd = 1e9;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!a.bIsMonster || a.health <= 0) continue;
			double d = (a.pos.xy - p).Length();
			if (d < bd) { bd = d; best = a; }
		}
		return best;
	}
	void ClearBut(Actor k1, Actor k2 = null)
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> gone;
		while (a = Actor(it.Next())) if (a.bIsMonster && a != k1 && a != k2) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
	}
	void Wake(Actor a, Actor mo)
	{
		if (!a) return;
		a.target = mo;
		a.bNoInfighting = true;
		a.SetState(a.SeeState);
	}
	string Monsters()
	{
		string s = "";
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster) s = s .. String.Format("%s %s hp %d; ", a.GetClassName(), Where(a), a.health);
		return s;
	}

	Line seamLine;
	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		tic++;
		int mode = CVar.GetCVar("ajar_autotest").GetInt();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			c = AjarClassic.Get();
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow()) shadow = d;
				else if (d.IsClocked()) clocked = d;
				else if (d.args[1] == 1) red = d;
			}
			for (int i = 0; i < level.lines.Size(); i++) if (level.lines[i].GetUDMFInt('user_seam')) seamLine = level.lines[i];
			mo.player.cheats |= CF_GODMODE;
			if (mode == 2 || mode == 4 || mode == 5) mo.player.cheats |= CF_NOTARGET;
			if (mode == 2 || mode == 4 || mode == 5) ClearBut(null);
			Info(String.Format("clocked %d shadow %d red %d; frames 101 %d 102 %d 103 %d 121 %d 122 %d; start %s; %s; monsters: %s", clocked != null, shadow != null,
				red != null, F(101) != null, F(102) != null, F(103) != null, F(121) != null, F(122) != null, Where(mo), Music(), Monsters()));
		}
		cur = 2;
		if (mode == 1) Seam(mo);
		else if (mode == 2) Door(mo);
		else if (mode == 3) Company(mo);
		else if (mode == 4) Tunes(mo);
		else if (mode == 5) Views(mo);
		Drive(mo);
		if (mode != 5 && tic == cur + 2) Console.Printf("AJARTEST pieceDone=1 checks=%d failed=%d", checks, fails);
	}

	// === MODE=1: the seam, on foot both ways; a monster of the piece through it; shots and sight ============
	Actor imp, target;
	int targetWas, impOutAt, impBackAt;
	void Seam(Actor mo)
	{
		if (At())
		{
			int n = 0;
			for (int i = 0; i < level.lines.Size(); i++) if (level.lines[i].GetUDMFInt('user_seam')) n++;
			Sector f = seamLine ? seamLine.frontsector : null, b = seamLine ? seamLine.backsector : null;
			Check("oneSeamLine", n == 1 && seamLine && b && !(seamLine.flags & Line.ML_BLOCKING) && abs(seamLine.delta.Length() - 64) < 0.01,
				seamLine ? String.Format("%d lines; line %d, %.0f long, flags %x, back sector %d", n, seamLine.Index(), seamLine.delta.Length(), seamLine.flags, b ? b.Index() : -1) : "none");
			Check("seamJoinsIdsLedgeAndAjarsCorridor", f && b && f.GetUDMFInt('user_piece') == 1 && f.GetUDMFInt('user_doom') && b.GetUDMFInt('user_piece') == 0 && !b.GetUDMFInt('user_doom'),
				f && b ? String.Format("front sector %d piece %d, back %d piece %d", f.Index(), f.GetUDMFInt('user_piece'), b.Index(), b.GetUDMFInt('user_piece')) : "-");
			Check("seamFloorsMeet", f && b && abs(f.CenterFloor() - b.CenterFloor()) < 0.01 && f.CenterFloor() == 56,
				f && b ? String.Format("id's %.0f..%.0f, Ajar's %.0f..%.0f", f.CenterFloor(), f.CenterCeiling(), b.CenterFloor(), b.CenterCeiling()) : "-");
			imp = Nearest((-352, 672));
			ClearBut(imp);
			Info(String.Format("the monster of the piece on the ledge's level: %s %s", imp ? imp.GetClassName() : 'none', Where(imp)));
			imp.Deactivate(null);           // (it stands until its part of the test)
			mo.player.cheats |= CF_NOTARGET;
		}
		// the player walks north from the corridor through the seam onto Doom II's start ledge, and back
		if (At()) { Pose(mo, -96, 400, 90); Check("startsInAjarsCorridor", PieceOf(mo) == 0 && !InThen(mo), Where(mo)); WalkTo(-96, 780); }
		if (Seg(90) && tt == 89) Check("walkedIntoEntryway", PieceOf(mo) == 1 && mo.pos.y > 760 && abs(mo.pos.z - 56) < 0.5 && mo.CurSector.GetUDMFInt('user_doom') == 1, Where(mo));
		if (At()) WalkTo(-96, 400);
		if (Seg(90) && tt == 89) Check("walkedBackIntoTheCorridor", PieceOf(mo) == 0 && mo.pos.y < 410 && abs(mo.pos.z - 56) < 0.5, Where(mo));
		// the imp after the player on the ledge, who walks off south into the corridor: it follows out through the seam
		if (At()) { Pose(mo, -96, 760, 180); mo.player.cheats &= ~CF_NOTARGET; imp.Activate(null); Wake(imp, mo); }
		if (Seg(30)) {}
		if (At()) WalkTo(-96, 260);
		if (Seg(600))
		{
			if (!impOutAt && imp && PieceOf(imp) == 0) { impOutAt = tt + 1; Info(String.Format("the imp is in Ajar's corridor after %d tics: %s", tt, Where(imp))); }
			if (tt % 70 == 0) Info("imp " .. Where(imp) .. "; player " .. Where(mo));
			if (tt == 599) Check("impFollowsOutIntoTheCorridor", impOutAt > 0, Where(imp));
		}
		// and back in: the player on the ledge again, the imp after him from the corridor into id's room
		if (At()) { Pose(mo, -96, 800, 270); Wake(imp, mo); }
		if (Seg(600))
		{
			if (impOutAt && !impBackAt && imp && PieceOf(imp) == 1) { impBackAt = tt + 1; Info(String.Format("the imp is back in Entryway after %d tics: %s", tt, Where(imp))); }
			if (tt % 70 == 0 && imp) Info(String.Format("imp %s speed %.0f %s target %s dormant %d; player %s", Where(imp), imp.speed, imp.InStateSequence(imp.CurState, imp.SeeState) ? "chasing" : "not chasing",
				imp.target ? imp.target.GetClassName() : 'none', imp.bDormant, Where(mo)));
			if (tt == 599) Check("impFollowsBackIntoEntryway", impBackAt > 0, Where(imp));
		}
		// sight, hitscan and a rocket through the seam: a zombie on the ledge, the player in the corridor, and back
		if (At())
		{
			if (imp) { imp.ClearCounters(); imp.Destroy(); }
			mo.player.cheats |= CF_NOTARGET;
			target = Actor.Spawn("ZombieMan", (-96, 790, FloorAt((-96, 790))));
			target.speed = 0;
			target.Deactivate(null);
			targetWas = target.health;
			Pose(mo, -96, 450, 90);
		}
		if (At()) Check("seenThroughTheSeam", target.CheckSight(mo) && mo.CheckSight(target), String.Format("zombie %s; player %s", Where(target), Where(mo)));
		if (At()) { target.Activate(null); mo.LineAttack(90, 4096, 0, 10, 'Hitscan', "BulletPuff"); }
		if (At()) Check("hitscanCorridorToEntryway", target.health < targetWas, String.Format("health %d of %d", target.health, targetWas));
		if (At()) { targetWas = target.health; mo.SpawnPlayerMissile("Rocket", 90); }
		if (Seg(40) && tt == 39) Check("rocketCorridorToEntryway", !target || target.health < targetWas, String.Format("health %d", target ? target.health : -1));
		if (At())
		{
			if (target) target.Destroy();
			target = Actor.Spawn("ZombieMan", (-96, 450, FloorAt((-96, 450))));
			target.speed = 0;
			targetWas = target.health;
			Pose(mo, -96, 790, 270);
		}
		if (At()) { mo.LineAttack(270, 4096, 0, 10, 'Hitscan', "BulletPuff"); }
		if (At()) Check("hitscanEntrywayToCorridor", target.health < targetWas, String.Format("health %d of %d; zombie %s", target.health, targetWas, Where(target)));
	}

	// === MODE=2: the clocked door in id's wall and its twin THEN, both ways; the corridor's frame; refusals ====
	void Door(Actor mo)
	{
		if (At()) { clocked.Used(mo); Check("tookClocked", h.carried == clocked, h.said); }
		// hung in frame 101, cut into Entryway's wall, by a real USE: its shadow in 121 THEN, Ajar's anteroom
		if (At()) Pose(mo, -288, 1230, 90);
		if (At()) { Check("standingInIdsHall", PieceOf(mo) == 1 && !InThen(mo), Where(mo)); PressUse(mo); }
		if (At())
		{
			Check("hungInIdsWall", clocked.frame == F(101) && F(101).door == clocked && !h.carried, h.said);
			Check("twinThenShowsIt", shadow.frame == F(121) && F(121).door == shadow && !shadow.bInvisible, String.Format("shadow at (%.0f,%.0f)", shadow.pos.x, shadow.pos.y));
			Check("sameSpotPlusTheShift", (F(121).pos.xy - F(101).pos.xy - (0, OFF)).Length() < 0.001,
				String.Format("101 at (%.3f,%.3f), 121 at (%.3f,%.3f)", F(101).pos.x, F(101).pos.y, F(121).pos.x, F(121).pos.y));
			Check("linkedBothWays", clocked.args[0] == 121 && shadow.args[0] == 101, String.Format("%d %d", clocked.args[0], shadow.args[0]));
		}
		if (At()) Keys(WALKKEY);
		if (Seg(30) && tt == 29)
		{
			Keys();
			Check("walkedFromIdsHallIntoThen", InThen(mo) && PieceOf(mo) == 0 && abs(mo.pos.x + 288) < 4 && mo.pos.y > OFF + 1100 && mo.pos.y < OFF + 1280, Where(mo));
			Check("arrivedFacingIntoTheAnteroom", Facing(mo, 270), Where(mo));
		}
		if (At()) { mo.angle = 90; Keys(WALKKEY); }
		if (Seg(40) && tt == 39)
		{
			Keys();
			Check("walkedBackIntoIdsHall", !InThen(mo) && PieceOf(mo) == 1 && abs(mo.pos.x + 288) < 4 && mo.pos.y < 1280 && Facing(mo, 270) && abs(mo.pos.z - 8) < 0.5, Where(mo));
		}
		// taken from the twin THEN: both leaves down; hung THEN in 121, its shadow in id's wall; both ways again
		if (At()) Pose(mo, -288, OFF + 1230, 90);
		if (At()) PressUse(mo);
		if (At()) Check("tookItThen", h.carried == clocked && !F(101).door && !F(121).door && !clocked.frame && !shadow.frame, h.said);
		if (At()) PressUse(mo);
		if (At()) Check("hungThenShadowInIdsWall", clocked.frame == F(121) && shadow.frame == F(101) && clocked.args[0] == 101 && shadow.args[0] == 121, h.said);
		if (At()) Keys(WALKKEY);
		if (Seg(30) && tt == 29) { Keys(); Check("thenIntoIdsHall", !InThen(mo) && PieceOf(mo) == 1 && abs(mo.pos.x + 288) < 4 && mo.pos.y < 1280 && Facing(mo, 270), Where(mo)); }
		if (At()) { mo.angle = 90; Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("idsHallIntoThenAgain", InThen(mo) && abs(mo.pos.x + 288) < 4 && Facing(mo, 270), Where(mo)); }
		if (At()) Pose(mo, -288, OFF + 1230, 90);
		if (At()) PressUse(mo);
		if (At()) Check("tookItThenAgain", h.carried == clocked && !F(101).door && !F(121).door, h.said);
		// the corridor's own frame, twinned as usual (102 NOW, 122 THEN)
		if (At()) Pose(mo, -200, 384, 180);
		if (At()) PressUse(mo);
		if (At()) Check("hungInTheCorridor", clocked.frame == F(102) && shadow.frame == F(122), h.said);
		if (At()) Keys(WALKKEY);
		if (Seg(30) && tt == 29) { Keys(); Check("corridorNowToThen", InThen(mo) && mo.pos.x > -224 && Facing(mo, 0), Where(mo)); }
		if (At()) { mo.angle = 180; Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("corridorThenToNow", !InThen(mo) && PieceOf(mo) == 0 && mo.pos.x > -224 && Facing(mo, 0), Where(mo)); }
		if (At()) Pose(mo, -200, 384, 180);
		if (At()) PressUse(mo);
		if (At()) Check("tookItFromTheCorridor", h.carried == clocked && !clocked.frame && !shadow.frame, h.said);
		// refused: frame 103, the other frame cut into id's wall, has no twin THEN
		if (At()) Pose(mo, 160, 1230, 90);
		if (At()) { Check("standingBy103", PieceOf(mo) == 1, Where(mo)); PressUse(mo); }
		if (At()) Check("twinlessFrameInIdsWallRefuses", h.carried == clocked && !F(103).door && Said("no other time"), h.said);
		// refused: RED hung THEN in 121 (it opens onto its far side THEN, 221), the clocked door will not go into 101
		if (At()) { Put(clocked, mo, (-176, 232)); red.Used(mo); Pose(mo, -288, OFF + 1230, 90); }
		if (At()) PressUse(mo);
		if (At()) Check("redHungInTheTwinThen", red.frame == F(121) && red.args[0] == 221 && !h.carried, h.said);
		if (At()) { clocked.Used(mo); Pose(mo, -288, 1230, 90); }
		if (At()) PressUse(mo);
		if (At()) Check("refusedWhereTheTwinHoldsRed", h.carried == clocked && !clocked.frame && !F(101).door && F(121).door == red && Said("a door hangs in this frame"), h.said);
	}

	// === MODE=3: company in id's room: a monster of the piece led THEN and killed, one left alive THEN ==========
	Array<Actor> led;
	Actor killed, alive;
	Vector2 killedAt;
	AjarThenCorpse FindCorpse(Vector2 p, Actor of, double near = 1)
	{
		for (int i = 0; i < th.corpses.Size(); i++)
		{
			let k = th.corpses[i];
			if (k && k.of == of && (k.pos.xy - p).Length() < near) return k;
		}
		return null;
	}
	string OnIdsFloor(Actor k, out bool ok)
	{
		ok = false;
		if (!k) return "no corpse";
		Sector s = level.PointInSector(k.pos.xy);
		double fz = s.floorplane.ZatPoint(k.pos.xy);
		ok = s.GetUDMFInt('user_piece') == 1 && s.GetUDMFInt('user_doom') == 1 && abs(k.pos.z - fz) < 0.5 && !k.bSolid && k.Translation != 0;
		return String.Format("corpse at (%.1f,%.1f,%.1f) in sector %d (piece %d, id's %d, floor %.1f), solid %d", k.pos.x, k.pos.y, k.pos.z, s.Index(),
			s.GetUDMFInt('user_piece'), s.GetUDMFInt('user_doom'), fz, k.bSolid);
	}
	int CountThen()
	{
		int n = 0;
		for (int i = 0; i < led.Size(); i++) if (led[i] && led[i].health > 0 && InThen(led[i])) n++;
		return n;
	}
	void Company(Actor mo)
	{
		if (At())
		{
			// Entryway's two zombiemen on the stairs (things 6 and 7 of its map); the rest of the monsters go
			Actor z1 = Nearest((-112, 1136)), z2 = Nearest((-16, 1216));
			led.Push(z1);
			if (z2 != z1) led.Push(z2);
			ClearBut(z1, z2);
			Check("twoMonstersOfThePieceInTheHall", led.Size() == 2 && PieceOf(z1) == 1 && PieceOf(z2) == 1, Monsters());
			// id keeps them on the stairs: the stairs' foot (its lines 34 and 35) blocks monsters. Brought
			// down onto the hall floor west of the stairs, where they can make for frame 101.
			int held = 0;
			for (int i = 0; i < level.lines.Size(); i++)
			{
				Line l = level.lines[i];
				if ((l.flags & Line.ML_BLOCKMONSTERS) && l.frontsector && l.backsector
					&& l.frontsector.GetUDMFInt('user_piece') == 1 && l.backsector.floorplane.ZAtPoint(l.v1.p) == 16) held++;
			}
			Check("idsStairsHoldTheirMonsters", held == 2, String.Format("%d lines at the stairs' foot block monsters", held));
			for (int i = 0; i < led.Size(); i++)
			{
				Vector2 p = i ? (-200, 1070) : (-320, 1070);
				led[i].SetOrigin((p, FloorAt(p)), false);
			}
			clocked.Used(mo);
			Pose(mo, -288, 1230, 90);
			PressUse(mo);
		}
		if (At()) { Check("hungIn101", clocked.frame == F(101), h.said); Pose(mo, -288, 1150, 90); for (int i = 0; i < led.Size(); i++) Wake(led[i], mo); }
		if (Seg(35)) {}
		// through the door into THEN, and on into the anteroom: they follow
		if (At()) Keys(WALKKEY);
		if (Seg(40) && tt == 39) { Keys(); Check("playerThroughIntoThen", InThen(mo), Where(mo)); }
		if (At()) WalkTo(0, OFF + 1100);
		if (Seg(500))
		{
			if (tt % 70 == 0) Info(Monsters() .. " player " .. Where(mo));
			if (tt == 499) Check("monstersOfThePieceFollowIntoThen", CountThen() >= 1, String.Format("%d of %d THEN; %s", CountThen(), led.Size(), Monsters()));
		}
		// one killed THEN: its old corpse NOW at the same spot, on id's floor
		if (At())
		{
			for (int i = 0; i < led.Size() && !killed; i++) if (led[i] && led[i].health > 0 && InThen(led[i])) killed = led[i];
			if (!killed) { killed = led[0]; killed.SetOrigin((-96, OFF + 1100, FloorAt((-96, OFF + 1100))), false); Info("none followed: one brought THEN by the script"); }
			killedAt = killed.pos.xy;
			killed.DamageMobj(null, mo, 10000, 'None');
		}
		if (Seg(5) && tt == 4)
		{
			bool ok;
			let k = FindCorpse(killedAt - (0, OFF), null);
			string s = OnIdsFloor(k, ok);
			Check("killedThenOldCorpseOnIdsFloor", ok && k.sprite == killed.sprite, String.Format("killed THEN at (%.0f,%.0f): %s", killedAt.x, killedAt.y, s));
		}
		// one alive THEN (brought by the script if it did not follow), the door taken down THEN: its stand-in NOW on id's floor
		if (At())
		{
			for (int i = 0; i < led.Size(); i++) if (led[i] != killed && led[i].health > 0) alive = led[i];
			if (alive && !InThen(alive)) { alive.SetOrigin((0, OFF + 1150, FloorAt((0, OFF + 1150))), false); Info("the other did not follow: brought THEN by the script"); }
			if (alive) { alive.Deactivate(null); alive.vel = (0, 0, 0); }
			Pose(mo, -288, OFF + 1230, 90);
		}
		if (At()) PressUse(mo);
		if (Seg(3) && tt == 2)
		{
			Check("doorDownThen", h.carried == clocked && !F(101).door && !F(121).door, h.said);
			bool ok;
			let k = alive ? FindCorpse(alive.pos.xy - (0, OFF), alive, 1) : null;
			string s = OnIdsFloor(k, ok);
			Check("aliveThenStandInOnIdsFloor", alive && InThen(alive) && ok, Where(alive) .. "; " .. s);
			Check("deadOneStays", FindCorpse(killedAt - (0, OFF), null) != null);
		}
		// hung again: the stand-in goes (over AjarThenCorpse.FADE tics), the dead one's stays
		if (At()) PressUse(mo);
		if (Seg(45) && tt == 44)
		{
			Check("standInGoesWhenJoined", clocked.frame == F(121) && !FindCorpse(alive.pos.xy - (0, OFF), alive, 1), h.said);
			Check("deadOneStillStays", FindCorpse(killedAt - (0, OFF), null) != null);
		}
	}

	// === MODE=4: music by place and time; the three do not fight ==============================================
	// (PLAN.md, "Music: a change by place waits until the one playing has had 30 seconds", 2026-12-02: the real
	// 30 s, AjarClassic.MUSIC_MIN_TICS, and the 70-tic wait; a change of time at once)
	Array<int> changedAt;      // every change of music seen, its level.maptime
	int thenAt, nowAt;         // the first tic of the player THEN, and NOW again, through the door in frame 102
	int danceFrom, danceTo;    // the walk to and fro across the seam: its first and last tic
	int waitLen[3], waitFrom;
	bool sawBefore;
	int MinT() { return AjarClassic.MUSIC_MIN_TICS; }
	void Watch(Actor mo)
	{
		while (changedAt.Size() < c.musicChanges) changedAt.Push(c.musicAt);
		bool now = !InThen(mo);
		if (!now && !thenAt && danceTo) thenAt = level.maptime;
		if (now && thenAt && !nowAt) nowAt = level.maptime;
	}
	// the wait for a change by place: set at the tic before (k: 0..2) to end 2 tics after the last change + 30 s
	void StartWait(int k) { waitFrom = c.musicAt; sawBefore = false; waitLen[k] = waitFrom + MinT() + 2 - level.maptime; }
	void Thirty(int k, string name, string before, string after)
	{
		if (!Seg(waitLen[k])) return;
		if (level.maptime == waitFrom + MinT() - 1)
		{
			sawBefore = true;
			Check(name .. "NotBeforeThirtySeconds", c.playing == before && c.doomWant == after && c.doomWaited >= AjarClassic.DOOM_MUSIC_WAIT,
				String.Format("%d tics since the last change; ", level.maptime - waitFrom) .. Music());
		}
		if (tt == waitLen[k] - 1)
			Check(name .. "AtThirtySeconds", sawBefore && c.playing == after && c.musicAt - waitFrom == MinT(), String.Format("changed %d tics after the last change; ", c.musicAt - waitFrom) .. Music());
	}
	string Changes()
	{
		string s = "";
		for (int i = 0; i < changedAt.Size(); i++) s = s .. String.Format(" %d", changedAt[i]);
		return "changes at" .. s;
	}
	void Tunes(Actor mo)
	{
		Watch(mo);
		if (Seg(3) && tt == 2) Check("corridorNowPlaysTheLevels", c.playing == "AJM_DEAD" && c.musicChanges == 0, Music());
		// into id's room 90 tics after the level's first music: Entryway's only once that has played 30 s
		if (At()) WalkTo(-96, 780);
		if (Seg(90) && tt == 89) { Check("idsRoomNowWaits", PieceOf(mo) == 1 && c.playing == "AJM_DEAD" && c.doomWant == "D_RUNNIN", Music()); StartWait(0); }
		Thirty(0, "idsRoom", "AJM_DEAD", "D_RUNNIN");
		// the clocked door hung in the corridor's frame 102 (for later)
		if (At()) { clocked.Used(mo); Pose(mo, -200, 384, 180); }
		if (At()) { PressUse(mo); Check("clockedHungInTheCorridor", clocked.frame == F(102), h.said); }
		// to and fro across the seam every 3 s (105 tics) for 60 s: at most two changes, none within 30 s of another
		if (At()) danceFrom = level.maptime;
		if (Seg(2100))
		{
			if (tt % 105 == 0) Pose(mo, -96, (tt / 105) % 2 ? 780 : 600, 90);
			if (tt == 2099)
			{
				danceTo = level.maptime;
				int n = 0, last = 0, gap = 1 << 30;
				for (int i = 0; i < changedAt.Size(); i++)
				{
					if (changedAt[i] < danceFrom) { last = changedAt[i]; continue; }
					n++;
					gap = min(gap, changedAt[i] - last);
					last = changedAt[i];
				}
				Check("toAndFroAtMostTwoChanges", n >= 1 && n <= 2 && gap >= MinT(), String.Format("%d changes in 60 s, the closest %d tics after the one before; ", n, gap) .. Changes());
			}
		}
		// the walk ends in id's room (its last 105 tics): there until Entryway's plays again, 30 s after the walk's change
		if (At()) StartWait(1);
		Thirty(1, "idsRoomAgain", "AJM_DEAD", "D_RUNNIN");
		// a change of time 1 s after a change by place: at once
		if (At()) Pose(mo, -200, 384, 180);
		if (Seg(34) && tt == 33) Keys(WALKKEY);
		if (Seg(30) && tt == 29)
		{
			Keys();
			int was = changedAt.Size() > 1 ? changedAt[changedAt.Size() - 2] : -1;
			Check("corridorThenPlaysThensAtOnce", InThen(mo) && c.playing == th.ThenMusic() && c.playing == "AJM_AFTR" && thenAt && c.musicAt - thenAt <= 1
				&& c.musicAt - was < AjarClassic.DOOM_MUSIC_WAIT, String.Format("THEN from %d, the change before at %d; ", thenAt, was) .. Music());
		}
		// back NOW: at once; and the 30 s count from then (into id's hall: Entryway's after them)
		if (At()) { mo.angle = 180; Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("corridorNowFromThenAtOnce", !InThen(mo) && c.playing == "AJM_DEAD" && nowAt && c.musicAt - nowAt <= 1, String.Format("NOW from %d; ", nowAt) .. Music()); }
		if (At()) { Pose(mo, -200, 384, 180); PressUse(mo); }
		if (At()) Pose(mo, -288, 1230, 90);
		if (Seg(3) && tt == 2) { Check("idsHallNowWaits", PieceOf(mo) == 1 && c.playing == "AJM_DEAD", Music()); StartWait(2); }
		Thirty(2, "idsHall", "AJM_DEAD", "D_RUNNIN");
		if (At())
		{
			int n = changedAt.Size();
			Check("idsHallThirtySecondsFromNow", n >= 2 && changedAt[n - 1] - changedAt[n - 2] == MinT() && changedAt[n - 2] - nowAt <= 1, String.Format("NOW from %d; ", nowAt) .. Changes());
		}
		// the clocked door hung in id's wall (frame 101): THEN (Ajar's anteroom) and back, each at once
		if (At()) PressUse(mo);
		if (At()) Keys(WALKKEY);
		if (Seg(30) && tt == 29) { Keys(); Check("anteroomThenPlaysThens", InThen(mo) && c.playing == "AJM_AFTR", Music()); }
		if (At()) { mo.angle = 90; Keys(WALKKEY); }
		if (Seg(40) && tt == 39) { Keys(); Check("idsHallFromThenPlaysEntryways", !InThen(mo) && PieceOf(mo) == 1 && c.playing == "D_RUNNIN", Music()); }
		// the changes: the first room, the walk to and fro (one or two), id's room again, THEN, NOW, id's hall, THEN,
		// NOW (the first tune, the level's, was no change); the THEN handler made none
		if (Seg(35) && tt == 34)
		{
			int dance = 0;
			for (int i = 0; i < changedAt.Size(); i++) if (changedAt[i] >= danceFrom && changedAt[i] <= danceTo) dance++;
			Check("theThreeDoNotFight", c.musicChanges == 7 + dance && changedAt.Size() == c.musicChanges && th.musicChanges == 0 && (musplaying.name == "" || musplaying.name ~== c.playing),
				Music() .. "; " .. Changes());
		}
	}

	// === MODE=5: views (tools/smoke_PIECE_5.cfg: a screenshot at 50 + 70 n) ==================================
	void View(Actor mo, int n, double x, double y, double ang, string what, double pitch = 0)
	{
		if (tic == 20 + 70 * n) { Pose(mo, x, y, ang, pitch); Info(String.Format("view %d: %s; %s", n + 1, what, Where(mo))); }
	}
	void Views(Actor mo)
	{
		View(mo, 0, -96, 260, 90, "the corridor NOW from the start: the throat, Entryway through it");
		View(mo, 1, -96, 694, 90, "the doorway (the seam): Entryway as Doom II begins, from 90 behind its start");
		View(mo, 2, -96, 784, 90, "Doom II's own start, for comparison");
		View(mo, 3, -96, 828, 270, "the seam from id's side: the doorway in the ledge's south wall, the corridor beyond", 8);
		View(mo, 4, -96, 1000, 270, "the seam from the hall below the ledge", -12);
		if (tic == 20 + 70 * 5) { h.Hang(clocked, F(101)); h.carried = null; }
		View(mo, 5, -288, 1080, 90, "the clocked door in frame 101, cut into id's wall: Ajar's anteroom THEN through it");
		View(mo, 6, -288, OFF + 1080, 90, "the same spot THEN: frame 121 in the anteroom's wall, id's hall NOW through it");
		View(mo, 7, -96, OFF + 784, 90, "THEN: the anteroom from where Doom II's start is NOW");
		View(mo, 8, -96, OFF + 694, 90, "THEN: the anteroom from the throat");
		View(mo, 9, -110, 760, 200, "the ledge's low passage west, the barred window and the yard under the sky");
		View(mo, 10, 16, 560, 220, "the corridor NOW: frame 102, the clocked door's place, RED");
		if (tic == 20 + 70 * 11 + 10) Console.Printf("AJARTEST pieceViews=1");
	}
}
