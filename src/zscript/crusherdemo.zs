// MAP26's crusher's fight played by itself (PLAN.md, "MAP26: the crusher's fight as a demo"). ajar_autotest 20 on MAP26:
// `DEMO=4 ./run.sh` to watch it, `MAP=MAP26 MODE=20 tools/smoke.sh` (tools/smoke_MAP26_20.cfg) as a test. The same kind
// of thing as MAP32's (fightdemo.zs, DEMO=3): a bot with captions, playing honestly.
//
// At tic 2 it is put into the hub with what a player can have by then (Start, below; it lies in Underhalls
// and behind the hub's plain gates NE, the launcher's hall, and SW, the armour), and after that nothing is given, set or
// done for it that a player could not do:
//  * it moves by the running keys (forward and side, the engine's own MovePlayer), takes RED, hangs it and works the
//    crusher's switch by the engine's own USE from where it stands;
//  * it turns at most TURN degrees a tic; it shoots with the real weapons, only when they are ready (as fightdemo.zs);
//  * the horde is the level's: nobody is woken, sent, moved or killed by script. Checked: `honest` (no god mode or the like).
// Ended, the level is the player's: the bot lets go (ajar_autotest 0).
class Map26Demo : EightTest
{
	const MODE = 20;
	const RUNF = 0x3200; const RUNS = 0x2800;        // the running player's keys, forward and sideways
	const TURN = 14;
	const TAG_BOX = Map26.CRUSH_TAG;
	const FIGHT = 2300;              // it ends this long after the switch at the latest
	const QUIET = 420;               // ... or when nobody has come into the box or through RED for this long (and 1200 are gone)

	bool bad, done, rockets;
	double lastCeil;
	int t, phase, phaseT, doneT;
	Array<Actor> mob, tenants;       // everybody it steers round: the horde and those behind E
	Array<Actor> horde, inBox, through, crushed;
	int switchT, backT, lastCame, firstCrush, diedT, minHp, fired, weapT;
	string cap1, cap2;
	Vector2 goal; bool going;
	bool facing; double faceAng;
	Actor aim; bool shoot; bool aimThrough; Vector2 aimAt;      // (aimThrough: seen through RED, at aimAt from here)
	Vector2 lastPos; int stuck;

	bool On() { return CVar.GetCVar("ajar_autotest").GetInt() == MODE && level.mapname ~== "MAP26"; }
	void Log(string s) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info [%d] %s", t, s); }
	void Result(string what, bool ok, string s = "") { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST %s=%d  %s", what, ok, s); }
	void Say(string a, string b = "")
	{
		if (a == cap1 && b == cap2) return;
		if (a != cap1) Log("caption: " .. a .. " / " .. b);
		cap1 = a; cap2 = b;
	}
	override void RenderOverlay(RenderEvent e)
	{
		if (cap1 == "" || !(level.mapname ~== "MAP26")) return;
		int y = (cap2 != "" ? 332 : 346) - AjarStatusBar.StripHeight(400);          // (over the status bar, and over Doom's strip when it shows)
		Screen.Dim("black", 0.6, 0, int(Screen.GetHeight() * (y - 6) / 400.), Screen.GetWidth(), int(Screen.GetHeight() * (cap2 != "" ? 34 : 20) / 400.));
		Screen.DrawText(SmallFont, Font.CR_GOLD, 320 - SmallFont.StringWidth(cap1) / 2, y, cap1, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
		if (cap2 != "") Screen.DrawText(SmallFont, Font.CR_WHITE, 320 - SmallFont.StringWidth(cap2) / 2, y + 14, cap2, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400);
	}

	override void WorldThingDamaged(WorldEvent e)
	{
		if (!On() || !e.Thing) return;
		if (e.DamageType == 'Crush' && e.Thing.health <= 0 && horde.Find(e.Thing) < horde.Size() && crushed.Find(e.Thing) == crushed.Size())
		{
			crushed.Push(e.Thing);
			if (!firstCrush) firstCrush = t;
		}
	}

	void To(int p, PlayerPawn mo)
	{
		phase = p; phaseT = t; going = false; facing = false; aim = null; shoot = false;
		Log(String.Format("phase %d: health %d armour %d shells %d bullets %d cells %d; %s", p, mo.health, mo.CountInv("BasicArmor"), mo.CountInv("Shell"), mo.CountInv("Clip"), mo.CountInv("Cell"), Where(mo)));
	}
	int Since() { return t - phaseT; }
	void Go(double x, double y) { goal = (x, y); going = true; }
	bool There(PlayerPawn mo, double x, double y, double near = 20) { return (mo.pos.xy - (x, y)).Length() < near; }
	void Face(double ang) { facing = true; faceAng = ang; }

	// --- the hands ---------------------------------------------------------------------------------------------
	State Refire(Weapon w)
	{
		State st = w.GetAtkState(false), ready = w.GetReadyState();
		for (int n = 0; st && n < 40; n++) { if (st.NextState == ready) return st; st = st.NextState; }
		return null;
	}
	// behind E is the lion's cage, which a shot at its front (x 2432, y 2496..2560) opens: an arch-vile. The bot holds its
	// fire while E is no portal yet and its aim goes that way
	bool CageShot(PlayerPawn mo)
	{
		if (red.frame || PieceOf(mo) != 1 || cos(mo.angle) < 0.05) return false;
		double k = tan(mo.angle), y1 = mo.pos.y + k * (2248 - mo.pos.x), y2 = mo.pos.y + k * (2432 - mo.pos.x);
		return y1 > 2500 && y1 < 2684 && y2 > 2440 && y2 < 2620;
	}
	Weapon Has(PlayerPawn mo, class<Weapon> cls)
	{
		let w = Weapon(mo.FindInventory(cls));
		return w && w.CheckAmmo(Weapon.PrimaryFire, false) ? w : null;
	}
	void Choose(PlayerPawn mo, Actor a)
	{
		let p = mo.player;
		if (p.PendingWeapon != WP_NOCHANGE) return;
		if (t - weapT < 50 && p.ReadyWeapon && p.ReadyWeapon.CheckAmmo(Weapon.PrimaryFire, false)) return;     // (no dithering)
		Weapon w = Has(mo, "SuperShotgun");
		// (from the press's first way up on: rockets, for all that come, then the plasma rifle, which is also for what is near;
		// before and after that the super shotgun. One weapon for the moment, not one for each: a change costs a second)
		if (phase == 10 && t - switchT > 700)
		{
			bool near = !aimThrough && mo.Distance2D(a) < 150;
			if (Has(mo, "RocketLauncher") && !near) w = Has(mo, "RocketLauncher");
			else if (Has(mo, "PlasmaRifle")) w = Has(mo, "PlasmaRifle");
		}
		if (phase < 6 && Has(mo, "Shotgun")) w = Has(mo, "Shotgun");      // (E's own tenants are small)
		if (!w) w = Has(mo, "PlasmaRifle");
		if (!w) w = Has(mo, "Chaingun");
		if (!w) w = Has(mo, "Shotgun");
		if (!w) w = Has(mo, "Pistol");
		if (w && p.ReadyWeapon != w) { p.PendingWeapon = w; weapT = t; }
	}
	void Trigger(PlayerPawn mo)
	{
		let p = mo.player;
		let w = p.ReadyWeapon;
		if (!w || !shoot || !aim || aim.health <= 0 || p.PendingWeapon != WP_NOCHANGE) { p.attackdown = false; return; }
		Vector2 to = AimXY() - mo.pos.xy;
		double dist = to.Length();
		if (abs(Actor.DeltaAngle(mo.angle, VectorAngle(to.x, to.y))) > max(3., atan2(aim.radius * 0.8, max(dist, 1)))) return;
		if (CageShot(mo)) return;
		if (w is "RocketLauncher")       // not into what stands before it
		{
			for (int k = -1; k <= 1; k++)
			{
				FLineTraceData ld;
				mo.LineTrace(mo.angle + k * 5, 200, mo.pitch, 0, mo.height * 0.5 + mo.AttackZOffset, data: ld);
				if (ld.HitType != TRACE_HitNone && ld.Distance < 145) return;
			}
		}
		let psp = p.GetPSprite(PSP_WEAPON);
		if (!psp) return;
		bool ready = (p.WeaponState & WF_WEAPONREADY) && w.InStateSequence(psp.CurState, w.GetReadyState());
		State rf = Refire(w);
		bool refire = rf && psp.CurState == rf && psp.Tics == rf.Tics;
		if (!ready && !refire) return;
		if (refire) p.refire++;
		p.attackdown = true;
		mo.FireWeapon(null);
		fired++;
	}
	Actor aimWas; Vector2 aimVel, aimLast;       // how the one aimed at walks, evened out (Doom's walk is a step every few tics)
	void AimWalk()
	{
		if (!aim) return;
		if (aim != aimWas) { aimWas = aim; aimVel = (0, 0); }
		else if ((aim.pos.xy - aimLast).Length() < 40) aimVel = aimVel * 0.88 + (aim.pos.xy - aimLast) * 0.12;
		aimLast = aim.pos.xy;
	}
	Vector2 AimXY()
	{
		if (aimThrough) return aimAt;
		// (what flies is aimed where it will be)
		let w = players[consoleplayer].ReadyWeapon;
		double v = w is "RocketLauncher" ? 20 : w is "PlasmaRifle" ? 25 : 0;
		return aim.pos.xy + (v ? aimVel * min(12, (aim.pos.xy - players[consoleplayer].mo.pos.xy).Length() / v) * 0.6 : (0, 0));
	}
	// In the hub's fight: of sixteen ways to step (and none) the one that keeps best off what is near, out of what flies,
	// inside the hub and out of RED's way out
	int lastStep;
	Vector2 Step(PlayerPawn mo)
	{
		Vector2 here = mo.pos.xy, best = (0, 0), c = (2016, 2592);
		double bs = 1e9;
		int bi = -1;
		Array<Actor> mon, shot;
		let it = BlockThingsIterator.Create(mo, 480);
		while (it.Next())
		{
			Actor a = it.thing;
			if (!a) continue;
			if (a.bIsMonster && a.health > 0 && PieceOf(a) == 1) mon.Push(a);
			else if (a.bMissile && a.target != mo) shot.Push(a);
		}
		for (int i = -1; i < 16; i++)
		{
			Vector2 d = i < 0 ? (0, 0) : Actor.AngleToVector(i * 22.5, 1);
			Vector2 p = here + d * 64;
			double k = 0;
			for (int j = 0; j < shot.Size(); j++)
				for (int n = 1; n <= 24; n++)
				{
					if ((shot[j].pos.xy + shot[j].vel.xy * n - here - d * min(n * 11, 96)).Length() < shot[j].radius + 28) { k += 70 - n * 2; break; }
				}
			for (int j = 0; j < mon.Size(); j++)
			{
				double dd = (p - mon[j].pos.xy).Length() - mon[j].radius - 16;
				if (dd < 110) k += (110 - dd) * 0.9;
				k += 1500 / max(dd, 20);
			}
			double off = (p - c).Length();
			if (off > 172) k += (off - 172) * 2.5;
			if (p.x > 2080 && abs(p.y - 2592) < 100) k += 40;
			if (!mon.Size()) k += (p - (1900, 2592)).Length() * 0.3;
			if (i >= 0) k += 3;
			if (i >= 0 && lastStep >= 0) k -= 6 * cos((i - lastStep) * 22.5);
			if (k < bs) { bs = k; best = d; bi = i; }
		}
		lastStep = bi;
		return best;
	}
	void Body(PlayerPawn mo)
	{
		if (mo.health <= 0) return;
		Vector2 here = mo.pos.xy, want = (0, 0);
		AimWalk();
		if (phase == 10) { going = false; want = Step(mo); }
		else if (going)
		{
			Vector2 d = goal - here;
			double len = d.Length();
			if (len > 6) want = d / len * (phase == 6 && wayAt < 4 || phase == 7 || phase == 9 ? 1 : min(1, len / 60 + 0.1));
		}
		// round what stands in the way: off anybody near, and to the side of them
		for (int i = 0; phase != 10 && i < mob.Size(); i++)
		{
			Actor a = mob[i];
			if (!a || a.health <= 0) continue;
			Vector2 d = here - a.pos.xy;
			double len = d.Length(), keep = a.radius + 16 + 40;
			if (len >= keep || len < 0.1) continue;
			d /= len;
			want += d * (keep - len) / keep * 1.5;
			if (want dot d < 0 || stuck > 6) want += (-d.y, d.x) * (((goal - here) dot (-d.y, d.x)) < 0 ? -0.6 : 0.6);
		}
		// step aside from what flies at it
		let it = BlockThingsIterator.Create(mo, 420);
		while (phase != 10 && it.Next())
		{
			Actor s = it.thing;
			if (!s || !s.bMissile || s.target == mo) continue;
			Vector2 p = s.pos.xy - here, v = s.vel.xy - mo.vel.xy;
			double vv = v dot v;
			if (vv < 1) continue;
			double tt0 = -(p dot v) / vv;
			if (tt0 < 0 || tt0 > 30) continue;
			Vector2 c = p + v * tt0;
			double miss = c.Length(), r = s.radius + 30;
			if (miss > r) continue;
			want += (miss > 1 ? -c / miss : (-v.y, v.x).Unit()) * (r - miss) / r * 1.6;
		}
		double wl = want.Length();
		if (wl > 1) want /= wl;
		stuck = going && wl > 0.3 && (here - lastPos).Length() < 0.5 ? stuck + 1 : 0;
		lastPos = here;
		// where to look
		double ang = mo.angle, pit = 0;
		if (aim && aim.health > 0)
		{
			{ Vector2 at = AimXY() - here; ang = VectorAngle(at.x, at.y); }
			double eye = mo.pos.z + mo.height * 0.5 + mo.AttackZOffset;
			pit = -atan2(aim.pos.z - (aimThrough ? -512 : 0) + aim.height * 0.5 - eye, max(1, (AimXY() - here).Length()));
		}
		else if (facing) ang = faceAng;
		else if (wl > 0.1) ang = VectorAngle(want.x, want.y);
		mo.angle += clamp(Actor.DeltaAngle(mo.angle, ang), -TURN, TURN);
		mo.pitch += clamp(pit - mo.pitch, -6, 6);
		// the keys for that way, facing this one (as the test's Drive; what the person at the keys does goes on beside it)
		if (want.Length() > 0.05)
		{
			let p = mo.player;
			int f0 = p.cmd.forwardmove, s0 = p.cmd.sidemove, y0 = p.cmd.yaw;
			double a = VectorAngle(want.x, want.y) - mo.angle, l = min(1, want.Length());
			p.cmd.forwardmove = int(clamp(cos(a) * l * RUNF, -RUNF, RUNF));
			p.cmd.sidemove = int(clamp(-sin(a) * l * RUNF, -RUNS, RUNS));
			p.cmd.yaw = 0;
			mo.HandleMovement();
			p.cmd.forwardmove = f0; p.cmd.sidemove = s0; p.cmd.yaw = y0;
		}
		Trigger(mo);
	}

	// --- the eyes ------------------------------------------------------------------------------------------------
	Actor Target(PlayerPawn mo, double range)
	{
		Actor best = null;
		double bs = 1e9;
		let it = BlockThingsIterator.Create(mo, range);
		while (it.Next())
		{
			Actor a = it.thing;
			if (!a || !a.bIsMonster || a.health <= 0 || PieceOf(a) != PieceOf(mo)) continue;
			double d = mo.Distance2D(a);
			if (d > range || !mo.CheckSight(a, SF_IGNOREVISIBILITY)) continue;
			d *= (a == aim ? 0.7 : 1) * (1 + abs(Actor.DeltaAngle(mo.angle, mo.AngleTo(a))) / 360);
			if (d < bs) { bs = d; best = a; }
		}
		return best;
	}
	void FightNear(PlayerPawn mo, double range)
	{
		aimThrough = false;
		aim = Target(mo, range);
		shoot = aim != null;
		if (aim) Choose(mo, aim);
	}
	// nobody here: one seen through RED, coming (it does not shoot while it makes for a door: enemies.zs, Mute)
	void FightThrough(PlayerPawn mo, double range)
	{
		double bs = range;
		for (int k = 0; k < horde.Size(); k++)
		{
			Actor a = horde[k];
			if (!a || a.health <= 0 || PieceOf(a) != 2) continue;
			bool seen; Vector2 img; Line src;
			[seen, img, src] = AjarSight.DoorImage(mo, a);
			double d = (img - mo.pos.xy).Length();
			if (a is "HellKnight") d *= 0.7;         // (those first: the rest is quickly shot)
			if (!seen || d >= bs) continue;
			bs = d; aim = a; aimAt = img; aimThrough = true;
		}
		shoot = aim != null;
		if (aim) Choose(mo, aim);
	}
	int Living(out Array<Actor> list) { int n = 0; for (int i = 0; i < list.Size(); i++) if (list[i] && list[i].health > 0) n++; return n; }
	void Track()
	{
		Sector box = Tagged(TAG_BOX);
		for (int k = 0; k < horde.Size(); k++)
		{
			Actor a = horde[k];
			if (!a || a.health <= 0) continue;
			if (a.CurSector == box && inBox.Find(a) == inBox.Size()) { inBox.Push(a); lastCame = t; }
			if (PieceOf(a) == 1 && through.Find(a) == through.Size()) { through.Push(a); lastCame = t; }
		}
	}
	int Alive1() { int n = 0; for (int k = 0; k < through.Size(); k++) if (through[k] && through[k].health > 0) n++; return n; }
	string Counts() { return String.Format("Into the box: %d.  Crushed: %d.  Came through RED: %d.", inBox.Size(), crushed.Size(), through.Size()); }

	void Start(PlayerPawn mo)
	{
		Pose(mo, 2016, 2560, 90);
		static const class<Inventory> items[] = { "RedCard", "Shotgun", "SuperShotgun", "RocketLauncher", "BlueArmor" };
		for (int i = 0; i < items.Size(); i++) mo.GiveInventory(items[i], 1);
		mo.SetInventory("Shell", 50);
		mo.SetInventory("RocketAmmo", 14);       // (what lies in NE's hall)
		mo.player.PendingWeapon = Weapon(mo.FindInventory("SuperShotgun"));
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == 1) red = d;
		let ti = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(ti.Next())) if (a.bIsMonster && a.health > 0 && PieceOf(a) == 2) { horde.Push(a); mob.Push(a); }
		ti.Reinit();
		while (a = Actor(ti.Next())) if (a.bIsMonster && a.health > 0 && a.pos.x > 2256 && a.pos.x < 2432 && a.pos.y > 2368 && a.pos.y < 2688) { tenants.Push(a); mob.Push(a); }
		minHp = mo.health;
		Log(String.Format("skill %d, the horde %d", G_SkillPropertyInt(SKILLP_ACSReturn), horde.Size()));
	}

	override void WorldUnloaded(WorldEvent e) { if (On()) CVar.FindCVar("ajar_autotest").SetInt(0); }
	override void WorldTick()
	{
		if (done && cap1 != "" && level.maptime > doneT + 700) cap1 = "";
		if (done || !On()) return;
		let mo = PlayerPawn(players[consoleplayer].mo);
		if (!mo) return;
		if (level.totaltime > level.maptime + 10) return;      // the level again
		t++;
		if (mo.player.cheats & (CF_GODMODE | CF_GODMODE2 | CF_BUDDHA | CF_BUDDHA2 | CF_NOCLIP | CF_NOCLIP2 | CF_NOTARGET) || mo.bInvulnerable
			|| mo.FindInventory("PowerInvulnerable")) bad = true;
		if (t == 1) h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (t == 2) { Start(mo); To(1, mo); }
		if (t < 3) return;
		Track();
		minHp = min(minHp, mo.health);
		if (mo.health <= 0)
		{
			if (!diedT) { diedT = t; Log("died in phase " .. phase .. ", " .. Where(mo)); }
			Say("The bot died here. What the press did until then:", Counts());
			if (t > diedT + 35) End(mo);
			return;
		}
		Plan(mo);
		if (done) return;
		Body(mo);
		if (t % 35 == 0) Log(String.Format("phase %d (%.0f,%.0f) hp %d ar %d sh %d ce %d rk %d; %s ceiling %.0f; alive %d, in the hub %d; aim %s, fired %d", phase, mo.pos.x, mo.pos.y, mo.health, mo.CountInv("BasicArmor"),
			mo.CountInv("Shell"), mo.CountInv("Cell"), mo.CountInv("RocketAmmo"), Counts(), CZ(Tagged(TAG_BOX)), LivingHorde(), Alive1(), (aim ? "" .. aim.GetClassName() : "-") .. (aimThrough ? " through" : "") .. " " .. (mo.player.ReadyWeapon ? "" .. mo.player.ReadyWeapon.GetClassName() : "-"), fired));
	}
	int LivingHorde() { int n = 0; for (int k = 0; k < horde.Size(); k++) if (horde[k] && horde[k].health > 0) n++; return n; }

	// between RED's side of the box and the switch by the passage behind the crusher's stairs (64 wide, y 2524..2588): the
	// stairs stand between it and the horde
	static const double WX[] = { 4470, 4570, 4850, 5050, 5088 };
	static const double WY[] = { 2660, 2556, 2556, 2430, 2300 };
	int wayAt;
	void Way(PlayerPawn mo, bool back)
	{
		if (Since() <= 1) wayAt = back ? 3 : 0;
		if (There(mo, WX[wayAt], WY[wayAt], wayAt == 4 ? 10 : 26)) wayAt = clamp(wayAt + (back ? -1 : 1), 0, 4);
		Go(WX[wayAt], WY[wayAt]);
	}
	void Plan(PlayerPawn mo)
	{
		int pc = PieceOf(mo);
		Map26 lv = Map26.Get();
		if (phase == 1)
		{
			Say("MAP26, the crusher's fight. The way here is left out:", "the red card, Underhalls' guns, the launcher behind NE, the armour behind SW.");
			Face(90);
			if (Since() > 150) To(2, mo);
		}
		else if (phase == 2)      // E's own tenants: opened, and shot from the hub's middle as they come
		{
			Say("First the east gate's own tenants, so that the gate is free.");
			bool shut = GateOpen(E) < 1;
			if (shut && !Living(tenants)) { To(3, mo); return; }
			if (shut && Since() % 175 < 60)
			{
				Go(2190, 2592); Face(0);
				if (There(mo, 2190, 2592, 14) && Since() % 10 == 0) PressUse(mo);
			}
			else
			{
				Go(2085, 2775);            // (from the north: a shot straight in would hit the cage at the back, CageShot)
				if (!Living(tenants) && Since() > 60) { To(3, mo); return; }
				FightNear(mo, 700);
				if (!aim) Face(VectorAngle(2248 - mo.pos.x, 2592 - mo.pos.y));
			}
		}
		else if (phase == 3)      // N, a plain gate: open it, in to RED, take it
		{
			Say("RED leans behind the north gate. Take it.");
			Face(90);
			if (GateOpen(N) > 100)
			{
				Go(2016, 2880);
				if (There(mo, 2016, 2880, 14) && Since() % 10 == 0) PressUse(mo);
			}
			else
			{
				Go(2016, 2770);
				if (There(mo, 2016, 2770, 14) && Since() % 20 == 0 && GateOpen(N) < 1) PressUse(mo);
			}
			if (h.carried == red) To(4, mo);
		}
		else if (phase == 4)      // which gate: looking at SE (blue), then at E
		{
			if (mo.pos.y > 2700) Go(2016, 2660); else { Go(2070, 2530); Face(Since() < 230 ? 315 : 0); }
			if (Since() < 230) Say("Which gate? Not one with coloured jambs (west, north-west, south-east).", "A key gate is yours alone: nothing follows you through a door hung there.");
			else Say("The east gate is a plain one: what chases you follows you through a door hung there.", "For the press that is what you want. RED goes there.");
			if (Since() > 420) To(5, mo);
		}
		else if (phase == 5)
		{
			Go(2190, 2592); Face(0);
			if (There(mo, 2190, 2592, 14) && Since() % 10 == 0) PressUse(mo);
			if (red.frame && red.frame.args[0] == E) To(6, mo);
		}
		else if (phase == 6)      // through RED, the box, the hall, the switch
		{
			Say("Through RED: this is the crusher's box. The horde is penned up across the hall.", "Behind the stairs, out of their sight, to the switch in the hall's east wall.");
			if (pc == 1) { Go(2400, 2592); wayAt = 0; }
			else Way(mo, false);
			if (pc == 2 && There(mo, 5088, 2300, 24))
			{
				Face(0);
				if (abs(Actor.DeltaAngle(mo.angle, 0)) < 5) PressUse(mo);
				if (lv.presses) { switchT = lastCame = t; To(7, mo); }
			}
		}
		else if (phase == 7)      // back behind the stairs into the box
		{
			Say("The switch starts the press and opens the pen: they all come out after you.", "Back the way you came, before the press is down.");
			Way(mo, true);
			if (mo.CurSector == Tagged(TAG_BOX) && mo.pos.x < 4540) To(8, mo);
		}
		else if (phase == 8)      // there, under the press while it is high, till they have seen it and are near
		{
			if (Since() > 5) Say("Wait here till they have seen you and come. The press is still high.", "Then through RED, with them at your heels.");
			Go(4470, 2620); Face(270);
			FightNear(mo, 1200);
			double near = 1e9;
			for (int k = 0; k < horde.Size(); k++) if (horde[k] && horde[k].health > 0) near = min(near, mo.Distance2D(horde[k]));
			if (near < 260 || t - switchT > 220 || mo.health < 50) { Log(String.Format("off through RED, %d after the switch, the nearest %.0f away", t - switchT, near)); To(9, mo); }
		}
		else if (phase == 9)      // through the box and RED
		{
			Say("Through RED, with them at your heels.");
			if (pc == 2) Go(4440, abs(mo.pos.x - 4440) > 40 && mo.pos.y < 2680 ? 2690 : 2800);
			else { backT = t; Log(String.Format("through RED %d tics after the switch, health %d", t - switchT, mo.health)); To(10, mo); }
		}
		else if (phase == 10)     // the hub's side held
		{
			if (t - switchT < 800 || !Has(mo, "RocketLauncher") && !rockets) Say("Hold this side, back from the door. They follow through the box, and the press comes down on them.", Counts());
			else
			{
				rockets = true;
				if (CZ(Tagged(TAG_BOX)) < lastCeil) Say("Down it comes again, on those who still follow.", Counts());
				else Say("The press goes up and the rest come. Rockets through RED, into the crowd.", Counts());
			}
			lastCeil = CZ(Tagged(TAG_BOX));
			FightNear(mo, 600);             // (where it stands: Step)
			if (!aim) FightThrough(mo, 520);
			if (!aim) Face(0);
			if (t - switchT > FIGHT || (t - switchT > 1200 && t - lastCame > QUIET && !Alive1())) End(mo);
		}
	}

	void End(PlayerPawn mo)
	{
		done = true; doneT = level.maptime;
		mo.player.attackdown = false;
		if (mo.health > 0)
			Say("That is the play. The press runs on until its switch is used again. The game is yours now.", Counts() .. String.Format("  Left of %d: %d.", horde.Size(), LivingHorde()));
		Result("honest", !bad);
		Result("lived", mo.health > 0, String.Format("health %d (at the least %d)", mo.health, minHp));
		Result("backThroughRed", backT > 0, String.Format("%d tics after the switch", backT ? backT - switchT : -1));
		Result("crushedSome", crushed.Size() > 0, String.Format("of the horde (%d): %d into the box, %d crushed (the first %d tics after the switch), %d through RED; %d alive; %d tics after the switch",
			horde.Size(), inBox.Size(), crushed.Size(), firstCrush ? firstCrush - switchT : -1, through.Size(), LivingHorde(), t - switchT));
		CVar.FindCVar("ajar_autotest").SetInt(0);
	}
}
