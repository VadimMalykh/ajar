// The flood's lab's tests (map FLOOD: tools/map_flood.py; the rules flood.zs; PLAN.md, "The flood (question 4)").
//   MAP=FLOOD MODE=n tools/smoke.sh (TIMEOUT 300). Settings by the CVar ajar_flood, over each mode's own:
//   EXTRA="+set ajar_flood period=18,cap=40"; the test's own keys there too: len (seconds of flood, default 90), take
//   (mode 7), cross (mode 9). Another seed for the whole engine as well as the spawner:
//   EXTRA="+rngseed set 2 +set ajar_flood seed=2".
// Every mode: RED hung in 101 and GREEN in 102 at the start, USE at GREEN refused ("Rusted to its frame.", it stays); the
// lever pulled by USE at tic 10 (the flood's settings printed); then every 10 seconds a line `AJARTEST info t=..`:
// spawned, alive, how many have come into the hall and into the cell, his health, the damage he has taken and from what
// (melee, missile, hitscan, other; and from where: the hall, the cell, the vault), kills (his), monsters whose target is
// another monster, actors in the level, corpses waiting, tics a spawn waited for a free spot, and the milliseconds of a
// world tic (mean and worst in the ten seconds: from this handler's tic, which runs first, to a thinker that runs after
// every actor); mode 3 adds the queue at RED's far side. A last line `AJARTEST info result ...` and the done line.
//   1 the flow as the game is: lead 0; he stands in the hall's middle, not killable (buddha), not shooting
//   2 the flow led: lead 1, the same
//   3 the door's width: led; he stands in the cell's far corner, out of the doorway's line, not shooting, not killable
//   4 shots through the door: led; he stands in the cell in line with the doorway, as 3
//   5 standing in the hall with arms: led, mix 2, killable; the arms on the floor taken (touched); he holds fire at the
//     nearest monster he sees (straight, or through a door: AjarSight.DoorImage), the shotgun while it has shells, then
//     the chaingun: time to death, kills, ammunition left
//   6 holding the cell with arms: the same in the cell, in line with the doorway
//   7 RED taken down under pressure: led; he stands in the cell beside the frame (out of the opening), not killable, not
//     shooting; at `take` seconds (default 30) USE at the frame: who was in the cell then, what was set clear, nothing
//     left in a wall, and 25 seconds more: no monster in after him, no shot from the hall
//   8 pictures (tools/smoke_FLOOD_8.cfg; god mode): A the vault from its west wall, the spawns held still for it
//     (AjarFlood.still) for 17 s, then let go after him; C the hall through RED from the cell's door (standing there he
//     keeps them in the hall: the queue); B the doorway from the cell's far corner, what comes in
//   9 the crossing: as 5 from 600 east of RED's far side (x 600, y 320), firing for `cross` seconds (default 30), then a
//     run west to RED and through: in the cell alive or not, the time, his health
//  10 the flow through GREEN (Vadim, 2026-12-13: "two pinkies block GREEN's doorway"): led, demons only (mix 4; the
//     level's own mix by EXTRA="+set ajar_flood mix=3"), 60 s; he stands in the hall's north-east corner, far from
//     GREEN, not killable, not shooting. A monster waits to come out while it is alive in the vault 2 s after it
//     appeared; the gap is the time since the last came into the hall (or since one began to wait, if later). Checked:
//     the longest gap is at most 2 s (floodNeverStalls). The rate into the hall a minute, the longest gap, the most
//     waiting at once, and how many the watchdog helped through (AjarFlood.helped) are in the result; the first gap over
//     2 s is told with who stood at GREEN's far side then.
// Ids: AjarFlood's constants (flood.zs).

class FloodTestDone : Inventory
{
	Default { +INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE }
}

// A thinker that runs after every actor (STAT_BOT): the end of a world tic, for the tic's time
class FloodClock : Thinker
{
	FloodTest t;
	override void Tick() { if (t) t.TicEnd(); }
}

class FloodTest : EventHandler
{
	const WALKKEY = 0x1900;
	const RUNKEY = 0x3200;
	const LEVER_AT = 10;
	int tic, mode, checks, fails;
	AjarHandler h;
	AjarFlood fl;
	AjarDoor red, green;
	string summary;
	int len, take, crossAfter;
	int leverAt;                    // the level's tic the flood started
	bool ended;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() != 0 && level.mapname ~== "FLOOD"; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	void Done(string what) { Console.Printf("AJARTEST %sDone=1 checks=%d failed=%d", what, checks, fails); summary = what; ended = true; }

	override void OnRegister() { SetOrder(-1000); }      // its tic first: the tic's time is measured from here

	// --- places ---------------------------------------------------------------------------------------------------
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Line Ln(int id) { return h.FindLine(id); }
	AjarFrame F(int id) { return h.FindFrame(id); }
	Vector2 Mouth(int id) { Line l = Ln(id); return (l.v1.p + l.v2.p) / 2; }
	Vector2 Inward(int id) { Line l = Ln(id); Vector2 d = l.v2.p - l.v1.p; return (d.y, -d.x).Unit(); }
	Vector2 Off(int id, double k) { return Mouth(id) + Inward(id) * k; }
	double InAngle(int id) { Vector2 n = Inward(id); return VectorAngle(n.x, n.y); }
	string Where(Actor a) { return a ? String.Format("%s (%.1f,%.1f,%.1f)", AjarFlood.RegionName(fl.Region(a.pos.xy)), a.pos.x, a.pos.y, a.pos.z) : "gone"; }
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, FloorAt((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Keys();
	}
	void PoseFacing(Actor mo, Vector2 p, Vector2 at) { Vector2 d = at - p; Pose(mo, p.x, p.y, VectorAngle(d.x, d.y)); }
	bool LinkedTo(int id, int to) { Line l = Ln(id); Line d = l ? l.getPortalDestination() : null; return d && d.GetID(0) == to && !(l.flags & Line.ML_BLOCKING); }
	string LineS(int id)
	{
		Line l = Ln(id);
		if (!l) return String.Format("%d: none", id);
		Line d = l.getPortalDestination();
		return String.Format("%d: portal to %d, %s", id, d ? d.GetID(0) : 0, (l.flags & Line.ML_BLOCKING) ? "blocking" : "open");
	}
	string DoorS(AjarDoor d)
	{
		if (!d) return "none";
		return String.Format("%s: far %d, frame %d, carried %d (hand %d), rusted %d", d.Label(), d.args[0], d.frame ? d.frame.args[0] : 0, d.carried, h.carried == d, d.rusted);
	}
	// Its box over a line that blocks it, or no room for it there (looptest.zs)
	static bool Stuck(Actor a) { return a && (!a.TestMobjLocation() || !a.CheckPosition(a.pos.xy)); }
	// In a wall: its box over a line that blocks it (not only against another body, as the crowd stands)
	static bool InWall(Actor a) { return a && !a.CheckPosition(a.pos.xy) && !a.BlockingMobj; }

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
		if (btn & BT_ATTACK) pp.CheckWeaponFire();     // (as quartertest.zs: the tic's own buttons are not these by then)
	}
	void PressUse(Actor mo)
	{
		let pp = PlayerPawn(mo);
		pp.player.usedown = false;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}

	// --- the tic's time -------------------------------------------------------------------------------------------
	FloodClock clock;
	double ticStart, winSum, winMax, allMax, allSum;
	int winN, allN, over28;
	void TicEnd()
	{
		if (!ticStart) return;
		double ms = MSTimeF() - ticStart;
		ticStart = 0;
		if (!leverAt) return;
		winSum += ms;
		winN++;
		winMax = max(winMax, ms);
		allSum += ms;
		allN++;
		allMax = max(allMax, ms);
		if (ms > 28) over28++;
	}

	// --- what is counted ------------------------------------------------------------------------------------------
	int dmg, dmgMelee, dmgMissile, dmgHitscan, dmgOther;
	int dmgFrom[4];                 // by where the blow came from (AjarFlood regions: ?, vault, hall, cell)
	int kills, hisKills;
	int hisHits, hisDamage, hisThroughHits, shots, shotsThrough;      // his blows on the flood (through a door: aimed at an image)
	bool aimThrough;
	Array<Actor> hisKilled;
	Array<Actor> missiles;          // the flood's missiles, where each was fired, whether it has been in the cell
	Array<int> missileFrom;
	Array<bool> missileInCell;
	int hallMissilesInCell;         // missiles fired in the hall that came into the cell (through RED)
	int dmgAfterTake, dmgFromHallAfterTake, cellAfterTake;

	override void WorldThingSpawned(WorldEvent e)
	{
		if (!Testing() || !fl || !e.thing || !e.thing.bMissile || !e.thing.target) return;
		if (fl.Index(e.thing.target) < 0) return;
		missiles.Push(e.thing);
		missileFrom.Push(fl.Region(e.thing.target.pos.xy));
		missileInCell.Push(false);
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!Testing() || !fl || !e.Thing) return;
		if (!e.Thing.player)
		{
			if (e.DamageSource && e.DamageSource.player && fl.Index(e.Thing) >= 0)
			{
				hisHits++;
				hisDamage += e.Damage;
				if (aimThrough) hisThroughHits++;
				if (e.Thing.health <= 0 && hisKilled.Find(e.Thing) == hisKilled.Size()) { hisKilled.Push(e.Thing); hisKills++; }     // his blow killed it
			}
			return;
		}
		Actor inf = e.Inflictor, src = e.DamageSource;
		int from = 0;
		if (src == e.Thing) { dmgOther += e.Damage; dmg += e.Damage; return; }      // his own (a shot come back through a door)
		if (inf && inf.bMissile)
		{
			dmgMissile += e.Damage;
			for (int i = 0; i < missiles.Size(); i++) if (missiles[i] == inf) from = missileFrom[i];
			if (!from && src) from = fl.Region(src.pos.xy);
		}
		else
		{
			if (e.DamageType == 'Hitscan') dmgHitscan += e.Damage;
			else if (src && src.bIsMonster) dmgMelee += e.Damage;
			else dmgOther += e.Damage;
			if (src) from = fl.Region(src.pos.xy);
		}
		dmg += e.Damage;
		dmgFrom[clamp(from, 0, 3)] += e.Damage;
		if (takenAt)
		{
			dmgAfterTake += e.Damage;
			if (from == AjarFlood.HALL) dmgFromHallAfterTake += e.Damage;
		}
	}

	override void WorldThingDied(WorldEvent e)
	{
		if (!Testing() || !fl || fl.Index(e.Thing) < 0) return;
		kills++;
	}

	int Infighting()
	{
		int n = 0;
		for (int i = 0; i < fl.mons.Size(); i++)
		{
			Actor a = fl.mons[i];
			if (a && a.health > 0 && a.target && a.target.bIsMonster && a.target != a && !(a.target is "AjarLure")) n++;
		}
		return n;
	}
	int InRegion(int r)
	{
		int n = 0;
		for (int i = 0; i < fl.mons.Size(); i++) { Actor a = fl.mons[i]; if (a && a.health > 0 && fl.Region(a.pos.xy) == r) n++; }
		return n;
	}
	int Count(Array<int> at, int since = 0) { int n = 0; for (int i = 0; i < at.Size(); i++) if (at[i] && at[i] >= since) n++; return n; }
	int Actors() { let it = ThinkerIterator.Create("Actor"); int n = 0; while (it.Next()) n++; return n; }
	int Corpses() { int n = 0; for (int i = 0; i < fl.mons.Size(); i++) if (fl.mons[i] && fl.mons[i].health <= 0) n++; return n; }

	// the queue at RED's far side (mode 3): alive flood monsters in the hall within 160 of its mouth; how many of them
	// held (waiting: AjarSense.held), how many gave the door up (its noDoorUntil set anew), how many stood still
	Array<Actor> qWas;
	Array<double> qWasX, qWasY;
	int qMax, qSum, qN, heldMax, gaveUp, stillMax;
	Array<int> lastNoDoor;
	void Queue()
	{
		Vector2 m = Mouth(AjarFlood.RED_FAR);
		int n = 0, held = 0, still = 0;
		for (int i = 0; i < fl.mons.Size(); i++)
		{
			Actor a = fl.mons[i];
			while (lastNoDoor.Size() <= i) lastNoDoor.Push(0);
			if (!a || a.health <= 0) continue;
			let s = AjarSense(a.FindInventory("AjarSense"));
			if (s && s.noDoorUntil > lastNoDoor[i] && s.noDoorUntil > level.time) { gaveUp++; lastNoDoor[i] = s.noDoorUntil; }
			if (fl.Region(a.pos.xy) != AjarFlood.HALL || (a.pos.xy - m).Length() > 160) continue;
			n++;
			if (s && s.held) held++;
			if (tic % 70 == 0)
			{
				for (int j = 0; j < qWas.Size(); j++)
					if (qWas[j] == a && (a.pos.xy - (qWasX[j], qWasY[j])).Length() < 8) still++;
			}
		}
		if (tic % 70 == 0)
		{
			stillMax = max(stillMax, still);
			qWas.Clear(); qWasX.Clear(); qWasY.Clear();
			for (int i = 0; i < fl.mons.Size(); i++)
			{
				Actor a = fl.mons[i];
				if (a && a.health > 0) { qWas.Push(a); qWasX.Push(a.pos.x); qWasY.Push(a.pos.y); }
			}
		}
		qMax = max(qMax, n);
		qSum += n;
		qN++;
		heldMax = max(heldMax, held);
	}

	// the missiles fired in the hall that came into the cell
	void WatchMissiles()
	{
		for (int i = missiles.Size() - 1; i >= 0; i--)
		{
			Actor a = missiles[i];
			if (!a) { missiles.Delete(i); missileFrom.Delete(i); missileInCell.Delete(i); continue; }
			if (!missileInCell[i] && missileFrom[i] == AjarFlood.HALL && fl.Region(a.pos.xy) == AjarFlood.CELL) { missileInCell[i] = true; hallMissilesInCell++; }
		}
	}

	int lastCell, lastHall;
	string Report(PlayerPawn mo)
	{
		int s = (level.maptime - leverAt) / 35;
		int hallN = Count(fl.hallAt), cellN = Count(fl.cellAt);
		string r = String.Format("t=%ds spawned=%d alive=%d hall=%d (+%d) cell=%d (+%d) [vault %d, hall %d, cell %d now] health=%d dmg=%d (melee %d, missile %d, hitscan %d, other %d; from vault %d, hall %d, cell %d) kills=%d (his %d) infight=%d actors=%d corpses=%d removed=%d sunk=%d waited=%d leads=%d tic ms mean %.2f worst %.2f",
			s, fl.spawned, fl.Alive(), hallN, hallN - lastHall, cellN, cellN - lastCell, InRegion(AjarFlood.VAULT), InRegion(AjarFlood.HALL), InRegion(AjarFlood.CELL),
			mo.health, dmg, dmgMelee, dmgMissile, dmgHitscan, dmgOther, dmgFrom[1], dmgFrom[2], dmgFrom[3], kills, hisKills, Infighting(), Actors(), Corpses(),
			fl.removed, fl.sunk, fl.waitTics, fl.leads, winN ? winSum / winN : 0., winMax);
		if (arms) r.AppendFormat(" shots %d (through a door %d), his hits %d (through a door %d), his damage %d; %s", shots, shotsThrough, hisHits, hisThroughHits, hisDamage, AmmoS());
		if (mode == 3 || mode == 4 || mode == 7) r.AppendFormat(" queue now %d max %d mean %.1f held max %d gaveUp %d still max %d; hall missiles into the cell %d", QueueNow(), qMax, qN ? double(qSum) / qN : 0., heldMax, gaveUp, stillMax, hallMissilesInCell);
		lastHall = hallN;
		lastCell = cellN;
		winSum = 0;
		winN = 0;
		winMax = 0;
		return r;
	}
	int QueueNow()
	{
		Vector2 m = Mouth(AjarFlood.RED_FAR);
		int n = 0;
		for (int i = 0; i < fl.mons.Size(); i++) { Actor a = fl.mons[i]; if (a && a.health > 0 && fl.Region(a.pos.xy) == AjarFlood.HALL && (a.pos.xy - m).Length() <= 160) n++; }
		return n;
	}

	// --- arms (modes 5, 6, 9) --------------------------------------------------------------------------------------
	int Ammo(string cls) { let a = players[consoleplayer].mo.FindInventory(cls); return a ? a.amount : 0; }
	string AmmoS() { return String.Format("shells %d, bullets %d", Ammo("Shell"), Ammo("Clip")); }
	void TakeArms(PlayerPawn mo)
	{
		let it = ThinkerIterator.Create("Inventory");
		Inventory i;
		Array<Inventory> them;
		while (i = Inventory(it.Next())) if (!i.owner && fl.Region(i.pos.xy) == AjarFlood.HALL && i.pos.x < 768) them.Push(i);      // (the hall's west part: the lab's arms, not MAP01's on the ledge)
		string got = "";
		for (int k = 0; k < them.Size(); k++)
		{
			if (them[k] is "Health") continue;
			got.AppendFormat(" %s", them[k].GetClassName());
			them[k].Touch(mo);
		}
		Info(String.Format("arms taken:%s; %s", got, AmmoS()));
	}
	void Select(PlayerPawn mo, string cls)
	{
		let w = Weapon(mo.FindInventory(cls));
		if (w && mo.player.ReadyWeapon != w && mo.player.PendingWeapon != w) mo.player.PendingWeapon = w;
	}
	// the nearest flood monster he sees, straight or through a door, and where it appears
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
			if (d < best && mo.CheckSight(a, SF_IGNOREVISIBILITY)) { best = d; aim = a; aimAt = a.pos.xy; aimZ = a.pos.z + a.height / 2; aimThrough = false; continue; }
			bool seen;
			Vector2 img;
			Line src;
			[seen, img, src] = AjarSight.DoorImage(mo, a);
			if (!seen) continue;
			d = (img - mo.pos.xy).Length();
			if (d < best) { best = d; aim = a; aimAt = img; aimZ = a.pos.z + a.height / 2; aimThrough = true; }
		}
	}
	int ammoWas;
	void Fight(PlayerPawn mo, Vector2 rest)
	{
		if (mo.health <= 0) return;
		int ammo = Ammo("Shell") + Ammo("Clip");
		if (ammoWas && ammo < ammoWas) { shots++; if (aimThrough) shotsThrough++; }
		ammoWas = ammo;
		if (Ammo("Shell") > 0 && mo.FindInventory("Shotgun")) Select(mo, "Shotgun");
		else if (Ammo("Clip") > 0 && mo.FindInventory("Chaingun")) Select(mo, "Chaingun");
		if (tic % 4 == 0 || (aim && aim.health <= 0)) FindAim(mo);
		if (aim && aim.health > 0)
		{
			Vector2 d = aimAt - mo.pos.xy;
			mo.angle = VectorAngle(d.x, d.y);
			double eye = mo.pos.z + mo.height / 2 + 8;
			mo.pitch = clamp(-VectorAngle(d.Length(), aimZ - eye), -30, 30);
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

	// --- the tic --------------------------------------------------------------------------------------------------
	Vector2 stand, faceTo;
	bool killable, arms;
	int deadAt, takenAt, inCellAtTake, clearedAtTake;
	string defaults;

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo || mo.FindInventory("FloodTestDone")) return;
		int t = tic++;
		if (t == 0)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			fl = AjarFlood(EventHandler.Find("AjarFlood"));
			red = h.DoorOf(AjarFlood.RED_COLOUR);
			green = h.DoorOf(AjarFlood.GREEN_COLOUR);
			mode = CVar.GetCVar("ajar_autotest").GetInt();
			string cv = CVar.FindCVar("ajar_flood").GetString();
			len = AjarFlood.Setting(cv, "len", 90);
			take = AjarFlood.Setting(cv, "take", 30);
			crossAfter = AjarFlood.Setting(cv, "cross", 30);
			clock = new("FloodClock");
			clock.t = self;
			clock.ChangeStatNum(Thinker.STAT_BOT);
			Setup(mo);
			Check("startRedHung", red && red.frame == F(AjarFlood.RED_FRAME) && LinkedTo(AjarFlood.RED_FRAME, AjarFlood.RED_FAR) && LinkedTo(AjarFlood.RED_FAR, AjarFlood.RED_FRAME), DoorS(red));
			Check("startGreenHung", green && green.frame == F(AjarFlood.GREEN_FRAME) && LinkedTo(AjarFlood.GREEN_FRAME, AjarFlood.GREEN_FAR) && LinkedTo(AjarFlood.GREEN_FAR, AjarFlood.GREEN_FRAME) && green.rusted, DoorS(green));
			Check("startNoMonsters", Monsters() == 0, String.Format("%d", Monsters()));
		}
		if (t == 2) { PoseFacing(mo, Off(AjarFlood.GREEN_FRAME, 40), Mouth(AjarFlood.GREEN_FRAME)); PressUse(mo); }
		if (t == 4)
			Check("greenRefuses", h.said == "Rusted to its frame." && green.frame == F(AjarFlood.GREEN_FRAME) && !h.carried && LinkedTo(AjarFlood.GREEN_FRAME, AjarFlood.GREEN_FAR), String.Format("said \"%s\"; %s", h.said, DoorS(green)));
		if (t == 6 && arms) TakeArms(mo);
		if (t == LEVER_AT - 1) Pose(mo, 24, 512, 180);
		if (t == LEVER_AT)
		{
			fl.defaults = defaults;
			PressUse(mo);
			leverAt = level.maptime;
			Check("floodStarted", fl.on, fl.Settings() .. String.Format("; len %d s", len));
			Info("settings " .. fl.Settings());
			PoseFacing(mo, stand, faceTo);
			mo.bBuddha = !killable;
			if (mode == 7) Info(String.Format("take at %d s", take));
			if (mode == 9) Info(String.Format("cross after %d s", crossAfter));
		}
		if (leverAt && !ended) Run(mo, t);
		Drive(mo);
		if (t == 1) Info(String.Format("handler order: the test's tic %d, the game's %d (equal: the test's runs first)", t, h.testTic));
		ticStart = MSTimeF();      // the tic's time: from here (the test's own work done) to FloodClock, after every actor
	}

	// he stands where he was put: blows push him, so once a second he is put back if that place is free
	void HoldPlace(PlayerPawn mo)
	{
		if ((level.maptime - leverAt) % 35 || (mo.pos.xy - stand).Length() < 8) return;
		Vector3 was = mo.pos;
		mo.SetOrigin((stand, FloorAt(stand)), false);
		if (!mo.TestMobjLocation()) mo.SetOrigin(was, false);
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	int Monsters() { let it = ThinkerIterator.Create("Actor"); Actor a; int n = 0; while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0) n++; return n; }

	void Setup(PlayerPawn mo)
	{
		static const string D[] = { "", "lead=0,period=35,cap=30,mix=1", "lead=1,period=35,cap=30,mix=1", "lead=1,period=35,cap=30,mix=1",
			"lead=1,period=35,cap=30,mix=1", "lead=1,period=35,cap=30,mix=2", "lead=1,period=35,cap=30,mix=2", "lead=1,period=35,cap=30,mix=1",
			"lead=1,period=35,cap=30,mix=2", "lead=1,period=35,cap=30,mix=2", "lead=1,period=35,cap=30,mix=4" };
		defaults = D[clamp(mode, 0, 10)];
		Vector2 doorway = Mouth(AjarFlood.RED_FRAME);
		killable = mode == 5 || mode == 6 || mode == 9;
		arms = killable;
		switch (mode)
		{
		case 1: case 2: case 5: stand = (384, 320); faceTo = Mouth(AjarFlood.GREEN_FRAME); break;
		case 3: stand = (32, -1468); faceTo = doorway; break;
		case 4: case 6: stand = (128, -1468); faceTo = doorway; break;
		case 7: stand = (80, -1262); faceTo = Mouth(AjarFlood.RED_FRAME); break;
		case 8: stand = (384, 72); faceTo = Mouth(AjarFlood.GREEN_FRAME); break;
		case 9: stand = (600, 320); faceTo = Mouth(AjarFlood.GREEN_FRAME); break;
		case 10: stand = (1180, 740); faceTo = Mouth(AjarFlood.GREEN_FRAME); break;
		}
		if (mode == 10) len = AjarFlood.Setting(CVar.FindCVar("ajar_flood").GetString(), "len", 60);
		if (mode == 7) len = take + 25;
		corner = AjarFlood.Setting(CVar.FindCVar("ajar_flood").GetString(), "corner", 0);
		if (mode == 7 && corner) { stand = (32, -1468); faceTo = Mouth(AjarFlood.RED_FRAME); }      // he waits in the far corner and steps to the frame at the take
		if (mode == 8) len = 60;
	}

	void Run(PlayerPawn mo, int t)
	{
		int ft = level.maptime - leverAt;      // tics of flood
		WatchMissiles();
		if (mode == 3 || mode == 4 || mode == 7) Queue();
		if (arms && !crossing) Fight(mo, faceTo);
		else if (!crossing && mode != 8 && mo.health > 0) HoldPlace(mo);
		if (mode == 7) TakeDown(mo, ft);
		if (mode == 8) Pictures(mo, ft);
		if (mode == 9) CrossTick(mo, ft);
		if (mode == 10) GapTick();
		if (ended) return;
		if (killable && mo.health <= 0 && !deadAt)
		{
			deadAt = ft;
			Info(Report(mo));
			Info(String.Format("result mode=%d %s dead at %.1f s%s; kills %d (his %d); shots %d (through a door %d), hits %d (through %d), his damage %d; %s; damage %d (melee %d, missile %d, hitscan %d); alive %d (hall %d, cell %d), spawned %d; tic ms mean %.2f worst %.2f",
				mode, fl.Settings(), deadAt / 35., crossing ? String.Format(" (on the crossing, begun at %.1f s with health %d)", crossAt / 35., crossHealth) : "", kills, hisKills, shots, shotsThrough, hisHits, hisThroughHits, hisDamage, AmmoS(), dmg, dmgMelee, dmgMissile, dmgHitscan, fl.Alive(), InRegion(AjarFlood.HALL), InRegion(AjarFlood.CELL), fl.spawned,
				allN ? allSum / allN : 0., allMax));
			Finish();
			return;
		}
		if (ft > 0 && ft % 350 == 0) Info(Report(mo));
		if (ft >= len * 35)
		{
			Result(mo);
			Finish();
		}
	}

	void Result(PlayerPawn mo)
	{
		double mins = (level.maptime - leverAt) / 35. / 60.;
		int cellN = Count(fl.cellAt), hallN = Count(fl.hallAt);
		// the flow through RED: from the first that came into the cell to the end
		int first = 0;
		for (int i = 0; i < fl.cellAt.Size(); i++) if (fl.cellAt[i] && (!first || fl.cellAt[i] < first)) first = fl.cellAt[i];
		double flowMins = first ? (level.maptime - first) / 35. / 60. : 0;
		int firstHall = 0;
		for (int i = 0; i < fl.hallAt.Size(); i++) if (fl.hallAt[i] && (!firstHall || fl.hallAt[i] < firstHall)) firstHall = fl.hallAt[i];
		string r = String.Format("result mode=%d %s len=%d s: spawned %d, into the hall %d (%.1f a minute; the first at %.1f s), into the cell %d (%.1f a minute over the run; %.1f a minute from the first, at %.1f s); alive %d (vault %d, hall %d, cell %d); his health %d, damage %d (%.1f a minute; melee %d, missile %d, hitscan %d, other %d; from the vault %d, the hall %d, the cell %d); kills %d (his %d); infighting now %d; actors %d; tic ms mean %.2f worst %.2f (over 28 ms: %d of %d tics)",
			mode, fl.Settings(), len, fl.spawned, hallN, hallN / mins, firstHall ? (firstHall - leverAt) / 35. : -1., cellN, cellN / mins, flowMins > 0 ? cellN / flowMins : 0., first ? (first - leverAt) / 35. : -1.,
			fl.Alive(), InRegion(AjarFlood.VAULT), InRegion(AjarFlood.HALL), InRegion(AjarFlood.CELL), mo.health, dmg, dmg / mins, dmgMelee, dmgMissile, dmgHitscan, dmgOther,
			dmgFrom[1], dmgFrom[2], dmgFrom[3], kills, hisKills, Infighting(), Actors(), allN ? allSum / allN : 0., allMax, over28, allN);
		if (mode == 3 || mode == 4) r.AppendFormat("; queue at RED max %d mean %.1f, held max %d, gave up %d, still max %d; hall missiles into the cell %d", qMax, qN ? double(qSum) / qN : 0., heldMax, gaveUp, stillMax, hallMissilesInCell);
		if (arms) r.AppendFormat("; alive at the end, %s; shots %d (through a door %d), hits %d (through %d), his damage %d", AmmoS(), shots, shotsThrough, hisHits, hisThroughHits, hisDamage);
		Info(r);
		if (mode == 10)
		{
			Info(String.Format("result gap mode=10 %s: into the hall %d (%.1f a minute), the longest gap %.1f s (at %.1f s), gaps over 2 s %d, the most waiting at once %d, helped through %d",
				fl.Settings(), hallN, hallN / mins, gapMax / 35., gapMaxAt / 35., gapsOver, waitMax, fl.helped));
			Check("floodNeverStalls", gapMax <= 70, String.Format("the longest gap %d tics at %.1f s; %d over 2 s; helped %d", gapMax, gapMaxAt / 35., gapsOver, fl.helped));
		}
	}

	void Finish()
	{
		Check("ranItsLength", deadAt || arrivedAt || level.maptime - leverAt >= len * 35, String.Format("%d tics", level.maptime - leverAt));
		Done(String.Format("flood%d", mode));
		players[consoleplayer].mo.GiveInventory("FloodTestDone", 1);
	}

	override void WorldUnloaded(WorldEvent e)
	{
		if (!Testing() || !tic || ended) return;
		Check("levelEndedEarly", false, String.Format("at tic %d", tic));
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	// === MODE=10: the flow through GREEN ==========================================================================
	Array<int> seenAt;
	int lastThrough, lastHallN, waitFrom, gapMax, gapMaxAt, gapsOver, waitMax;
	bool inGap;
	void GapTick()
	{
		while (seenAt.Size() < fl.mons.Size()) seenAt.Push(level.maptime);
		int hallN = Count(fl.hallAt);
		if (hallN > lastHallN) { lastHallN = hallN; lastThrough = level.maptime; inGap = false; }
		int waiting = 0;
		for (int i = 0; i < fl.mons.Size(); i++)
		{
			Actor a = fl.mons[i];
			if (a && a.health > 0 && fl.Region(a.pos.xy) == AjarFlood.VAULT && level.maptime - seenAt[i] >= 70) waiting++;
		}
		waitMax = max(waitMax, waiting);
		if (!waiting) { waitFrom = 0; return; }
		if (!waitFrom) waitFrom = level.maptime;
		int gap = level.maptime - max(lastThrough, waitFrom);
		if (gap > gapMax) { gapMax = gap; gapMaxAt = level.maptime - leverAt; }
		if (gap > 70 && !inGap)
		{
			inGap = true;
			gapsOver++;
			if (gapsOver <= 3)
			{
				Vector2 m = Mouth(AjarFlood.GREEN_FAR);
				string who = "";
				for (int i = 0; i < fl.mons.Size(); i++)
				{
					Actor a = fl.mons[i];
					if (!a || a.health <= 0 || (a.pos.xy - m).Length() > 120) continue;
					let s = AjarSense(a.FindInventory("AjarSense"));
					who.AppendFormat(" [%s at (%.0f,%.0f) %.0f from the mouth, angle %.0f, vel %.1f, via %d, held %d, against %s]", a.GetClassName(), a.pos.x, a.pos.y, (a.pos.xy - m).Length(),
						a.angle, a.vel.xy.Length(), s && s.via ? 1 : 0, s ? s.held : 0, a.BlockingMobj ? a.BlockingMobj.GetClassName() : 'nothing');
				}
				Info(String.Format("stall at %.1f s: %d waiting, none through for 2 s; at GREEN's far side:%s", (level.maptime - leverAt) / 35., waiting, who));
			}
		}
	}

	// === MODE=7: RED taken down under pressure =====================================================================
	void TakeDown(PlayerPawn mo, int ft)
	{
		if (ft == take * 35)
		{
			if (corner) stand = BesideFrame(mo);
			PoseFacing(mo, stand, Mouth(AjarFlood.RED_FRAME));
			inCellAtTake = InRegion(AjarFlood.CELL);
			int over = 0;
			for (int i = 0; i < fl.mons.Size(); i++)
			{
				Actor a = fl.mons[i];
				if (!a || a.health <= 0) continue;
				bool on;
				double al, d, reach;
				[on, al, d, reach] = AjarFlood.Across(a, Ln(AjarFlood.RED_FRAME));
				bool on2;
				[on2, al, d, reach] = AjarFlood.Across(a, Ln(AjarFlood.RED_FAR));
				if (on || on2) over++;
			}
			PressUse(mo);
			fl.WatchRed();      // at once, as the frame comes empty (flood.zs's own tic would do it on the next)
			takenAt = ft;
			clearedAtTake = fl.cleared;
			Info(String.Format("take at %.1f s: in the cell %d (over the frame's line or the far side's %d), hall %d, vault %d; set clear %d; %s",
				ft / 35., inCellAtTake, over, InRegion(AjarFlood.HALL), InRegion(AjarFlood.VAULT), fl.cleared, DoorS(red)));
			lastCellTake = Count(fl.cellAt);
		}
		if (takenAt && ft == takenAt + 2)
		{
			Check("redTakenDown", h.carried == red && !red.frame && !F(AjarFlood.RED_FRAME).door, DoorS(red) .. "; " .. LineS(AjarFlood.RED_FRAME));
			Check("hallShutOut", !LinkedTo(AjarFlood.RED_FRAME, AjarFlood.RED_FAR) && (Ln(AjarFlood.RED_FRAME).flags & Line.ML_BLOCKING) && (Ln(AjarFlood.RED_FAR).flags & Line.ML_BLOCKING),
				LineS(AjarFlood.RED_FRAME) .. "; " .. LineS(AjarFlood.RED_FAR));
			int stuck = 0, pressed = 0;
			string which = "", whom = "";
			for (int i = 0; i < fl.mons.Size(); i++)
			{
				Actor a = fl.mons[i];
				if (!a || a.health <= 0) continue;
				bool on, on2;
				double al, d, reach;
				[on, al, d, reach] = AjarFlood.Across(a, Ln(AjarFlood.RED_FRAME));
				[on2, al, d, reach] = AjarFlood.Across(a, Ln(AjarFlood.RED_FAR));
				if (on || on2 || InWall(a)) { stuck++; which.AppendFormat(" %s %s", a.GetClassName(), Where(a)); }
				else if (Stuck(a)) { pressed++; whom.AppendFormat(" %s %s against %s", a.GetClassName(), Where(a), a.BlockingMobj ? a.BlockingMobj.GetClassName() : 'nothing'); }
			}
			Check("nothingLeftInAWall", stuck == 0, String.Format("%d:%s", stuck, which));
			Info(String.Format("against another body (not a wall): %d:%s", pressed, whom));
		}
		if (takenAt && ft == takenAt + 25 * 35 - 1)
		{
			int cellAfter = 0;
			for (int i = 0; i < fl.cellAt.Size(); i++) if (fl.cellAt[i] && fl.cellAt[i] > leverAt + takenAt + 1) cellAfter++;
			Check("noMonsterInAfter", cellAfter == 0, String.Format("%d came into the cell after the take", cellAfter));
			Check("noShotFromTheHall", dmgFromHallAfterTake == 0, String.Format("damage after the take %d, from the hall %d", dmgAfterTake, dmgFromHallAfterTake));
			int stuck = 0;
			for (int i = 0; i < fl.mons.Size(); i++) if (fl.mons[i] && fl.mons[i].health > 0 && InWall(fl.mons[i])) stuck++;
			Info(String.Format("result mode=7%s %s take at %d s: in the cell then %d, set clear %d; in the cell 25 s later %d; came in after 0+%d; damage after the take %d (from the hall %d); in a wall now %d; his health %d",
				corner ? " (from the far corner)" : "", fl.Settings(), take, inCellAtTake, clearedAtTake, InRegion(AjarFlood.CELL), cellAfter, dmgAfterTake, dmgFromHallAfterTake, stuck, mo.health));
		}
	}
	int lastCellTake, corner;
	// beside the frame, out of the opening, within reach of it: the first of these places that is free
	Vector2 BesideFrame(PlayerPawn mo)
	{
		static const double X[] = { 80, 76, 84, 72, 80, 72, 180, 176, 184 };
		static const double Y[] = { -1262, -1268, -1256, -1262, -1276, -1276, -1262, -1268, -1256 };
		Vector3 was = mo.pos;
		for (int i = 0; i < X.Size(); i++)
		{
			mo.SetOrigin((X[i], Y[i], FloorAt((X[i], Y[i]))), false);
			bool ok = mo.TestMobjLocation();
			mo.SetOrigin(was, false);
			if (ok) return (X[i], Y[i]);
		}
		return (80, -1262);
	}

	// === MODE=8: pictures (the cfg takes them at the level tics below; god mode, so no pain blend) ================
	void Pictures(PlayerPawn mo, int ft)
	{
		mo.player.cheats |= CF_GODMODE;
		// A: the vault from its west wall, by GREEN's far side, looking east: 0..17 s, what appears held still (fl.still)
		if (ft < 600)
		{
			fl.still = true;
			mo.bNoTarget = true;
			PoseFacing(mo, (2040, 112), (2320, 192));
			if (ft % 100 == 90) Info(String.Format("view A at level tic %d: the vault from its west wall; vault %d, hall %d", level.maptime, InRegion(AjarFlood.VAULT), InRegion(AjarFlood.HALL)));
		}
		else if (ft == 600)
		{
			// let them go: each after him as the spawner would have it
			fl.still = false;
			mo.bNoTarget = false;
			for (int i = 0; i < fl.mons.Size(); i++) { Actor a = fl.mons[i]; if (a && a.health > 0) { a.target = mo; if (a.SeeState) a.SetState(a.SeeState); } }
		}
		if (ft < 600) return;
		// C: the hall through RED, from the cell's door (standing there he keeps them from coming out: they wait in the hall)
		if (ft < 1300) { PoseFacing(mo, (128, -1300), Mouth(AjarFlood.RED_FRAME)); if (ft % 70 == 0) Info(String.Format("view C at level tic %d: the hall through RED from the cell's door; hall %d, queue at RED %d, cell %d", level.maptime, InRegion(AjarFlood.HALL), QueueNow(), InRegion(AjarFlood.CELL))); }
		// B: the doorway from the cell's far corner: what comes in, and the queue behind it
		else { PoseFacing(mo, (40, -1460), Mouth(AjarFlood.RED_FRAME)); if (ft % 70 == 0) Info(String.Format("view B at level tic %d: the doorway from the cell's far corner; in the cell %d, queue at RED %d", level.maptime, InRegion(AjarFlood.CELL), QueueNow())); }
	}

	// === MODE=9: the crossing ======================================================================================
	bool crossing;
	int crossAt, crossHealth, crossDmg, arrivedAt;
	void CrossTick(PlayerPawn mo, int ft)
	{
		if (!crossing && ft == crossAfter * 35 && mo.health > 0)
		{
			crossing = true;
			crossAt = ft;
			crossHealth = mo.health;
			crossDmg = dmg;
			Pose(mo, mo.pos.x, mo.pos.y, 180);
			Info(String.Format("the crossing begins at %.1f s from %s, health %d; hall %d; %s", ft / 35., Where(mo), mo.health, InRegion(AjarFlood.HALL), AmmoS()));
		}
		if (!crossing || arrivedAt) return;
		if (mo.health <= 0) return;      // (dead: Run reports it)
		// a run west along y 320 to RED's far side (its mouth y 288..352), steering back to the line
		mo.angle = VectorAngle(-200, 320 - mo.pos.y);
		Keys(RUNKEY);
		if (fl.Region(mo.pos.xy) == AjarFlood.CELL)
		{
			arrivedAt = ft;
			Keys();
			Info(String.Format("result mode=9 %s cross at %d s: in the cell alive after %.1f s, health %d (was %d), damage on the way %d; hall %d, cell %d; kills %d (his %d); %s",
				fl.Settings(), crossAfter, (arrivedAt - crossAt) / 35., mo.health, crossHealth, dmg - crossDmg, InRegion(AjarFlood.HALL), InRegion(AjarFlood.CELL), kills, hisKills, AmmoS()));
			Finish();
		}
		else if (ft - crossAt > 350)
		{
			Info(String.Format("result mode=9 %s cross at %d s: NOT in the cell after 10 s: %s, health %d (was %d)", fl.Settings(), crossAfter, Where(mo), mo.health, crossHealth));
			Finish();
		}
	}
}
