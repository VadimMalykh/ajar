// The fought walk (PLAN.md, "The fought walk by script", at the end; task fought-walk, 2026-12-24): a map's own scripted
// walk run on skill 3 with its monsters left in, no god mode, nothing given, and this hand to fight them. A test tool:
// nothing here runs unless ajar_autotest is a fought mode (On(), below), so play never meets it.
//   MAP30 MODE 47: its walk of mode 2, from the stop to THE END (map30test.zs, then looptest.zs)
//   MAP17 MODE 20: its walk of mode 1, from the hall to the way out (map17.zs)
//   tools/fought.sh MAP30 47 <out> runs one three times and writes the tables.
//
// The hand is simple on purpose. Each tic the walk asks Holds(); while it answers true the walk waits (its clock too):
//  - a live monster in sight (Sees: a shot from where he stands would reach it, also through an open door), within
//    REACH, or farther if it has hurt him in the last HURT_TICS: he turns to the nearest (TURN degrees a tic at most)
//    and fires the best weapon he holds that has ammunition and suits the distance (Choose), by the engine's own
//    weapons: PendingWeapon to change, FireWeapon when the weapon is ready or at its A_ReFire (as fightdemo.zs). No
//    dodging, no retreat, no cover; moved by a belt or a blow he steps back to where he stood. So it is a floor: a fight it wins can be won; one it loses is to be looked at.
//  - none in sight for QUIET tics: the fight is over, its row written.
//  - between fights he takes what a player would step aside for: supplies he has a use for (Wants), in sight, within
//    PICK of him, on a straight free way without a drop or a step over 24 (WayTo); then back to where he left the walk.
//    ("got" in the end's lines says what he had from it all.)
//  - with nothing left to fire and nobody within a fist's reach he does not stand there: the walk goes on (DRY).
// What cannot be hit (GIVE_UP tics of fire and its health the same) is left alone for a while (LEAVE).
// Death: the engine's buddha cheat catches the blow that would kill (health 1): that is written as DIED, a picture is
// taken, health 100 given back, no armour, the ammunition as it is, and he fights on, in a new row. Killed a second time
// at the same place, the monsters he sees or fights there are taken out (OUT), so that the run comes to the rest.
// Pass(): a place that is meant to be run through (MAP30's flood, which never ends): no shot, no hold, only its row.
//
// A row, a line of the log: FOUGHT|n|place|where|at tic|tics|health before>after(least)|armour|shells|bullets|rockets|
// cells|killed|left alive|hurt by|flags. Flags: DIED (what killed him), LOW (under 25 after it), DRY (a weapon in use
// ran dry), OUT (what was taken out). "left alive" is what he fought and what lived as the row closed: often met again a
// row later; what he truly left behind him is in the end's lines, with the place where he met it.

class AjarFoughtWalk : EventHandler
{
	const REACH = 1024;
	const FAR = 2400;
	const HURT_TICS = 70;
	const QUIET = 35;
	const PICK = 512;
	const TURN = 20;
	const PITCH = 8;
	const GIVE_UP = 350;
	const LEAVE = 1050;             // ... left alone so long
	const WALKKEY = 0x1900;
	const EYEZ = 8;                 // the weapons' height over his middle (AttackZOffset)

	static bool On()
	{
		int m = CVar.GetCVar("ajar_autotest").GetInt();
		return (m == 47 && level.mapname ~== "MAP30") || (m == 20 && level.mapname ~== "MAP17");
	}
	static AjarFoughtWalk Get() { return AjarFoughtWalk(EventHandler.Find("AjarFoughtWalk")); }

	bool begun, over;
	int tic;                        // the hand's own clock: every tic asked
	string place;

	// --- the monsters ------------------------------------------------------------------------------------------------
	Array<Actor> mon;
	Array<int> hurtHimAt;           // the tic it last hurt him
	Array<int> leaveUntil;          // left alone until then
	Array<string> metAt;            // the place where he first fought it ("": never)
	int listAt;
	void List()
	{
		if (mon.Size() && tic < listAt + 35) return;
		listAt = tic;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster && a.health > 0 && !a.bFriendly) Know(a);
	}
	int Know(Actor a)
	{
		int i = mon.Find(a);
		if (i < mon.Size()) return i;
		mon.Push(a); hurtHimAt.Push(-9999); leaveUntil.Push(0); metAt.Push("");
		return mon.Size() - 1;
	}
	static bool Fightable(Actor a)
	{
		return a && a.health > 0 && a.bShootable && !a.bDormant && !a.bInvulnerable && !a.bFriendly && !a.bNoBlockmap && !a.bInvisible;
	}

	// --- the eyes ----------------------------------------------------------------------------------------------------
	// would a shot from where he stands at p (where the monster is, or seems to be through a door) hit a?
	bool Hits(PlayerPawn mo, Actor a, Vector3 p, int portals, out double ang, out double pitch, out double dist)
	{
		double ez = mo.height * 0.5 + EYEZ;
		Vector3 eye = mo.pos + (0, 0, ez);
		Vector2 d = p.xy - eye.xy;
		Vector2 n = d.Length() > 1 ? d.Unit() : (1, 0);
		// its middle, then either side of it, then its head
		for (int k = 0; k < 4; k++)
		{
			Vector2 at = p.xy;
			if (k == 1 || k == 2) at += (-n.y, n.x) * a.radius * (k == 1 ? 0.7 : -0.7);
			double z = p.z + a.height * (k == 3 ? 0.85 : 0.5);
			Vector2 q = at - eye.xy;
			double len = max(1, q.Length());
			ang = VectorAngle(q.x, q.y);
			pitch = -atan2(z - eye.z, len);
			dist = len;
			FLineTraceData t;
			mo.LineTrace(ang, len + a.radius + 48, pitch, 0, ez, data: t);
			if (t.HitType == TRACE_HitActor && t.HitActor && t.NumPortals == portals && (t.HitActor == a || (t.HitActor != mo && mon.Find(t.HitActor) < mon.Size()))) return true;
		}
		return false;
	}
	bool Sees(PlayerPawn mo, Actor a, double far, out double ang, out double pitch, out double dist)
	{
		double d = (a.pos.xy - mo.pos.xy).Length();
		if (d <= far && mo.CheckSight(a, SF_IGNOREVISIBILITY) && Hits(mo, a, a.pos, 0, ang, pitch, dist)) return true;
		// through an open door: where it seems to stand beyond it
		for (int k = 0; k < doors.Size(); k++)
		{
			int i = doors[k];
			Line src = level.LinePortals[i].mOrigin, dst = level.LinePortals[i].mDestination;
			if (!src || !dst || (a.pos.xy - (dst.v1.p + dst.delta / 2)).Length() > far) continue;
			if (level.PointOnLineSide(a.pos.xy, dst) != 0) continue;
			Vector2 q = AjarPassDouble.Back(i, a.pos.xy);
			if ((q - mo.pos.xy).Length() > far) continue;
			if (Hits(mo, a, (q, a.pos.z - AjarPassDouble.Lift(i)), 1, ang, pitch, dist)) return true;
		}
		return false;
	}
	// the open doors near him that he stands before
	Array<int> doors;
	void FindDoors(PlayerPawn mo)
	{
		doors.Clear();
		for (int i = 0; i < level.LinePortals.Size(); i++)
		{
			if (!AjarPassDouble.Passable(i)) continue;
			Line src = level.LinePortals[i].mOrigin;
			if ((mo.pos.xy - (src.v1.p + src.delta / 2)).Length() > REACH || level.PointOnLineSide(mo.pos.xy, src) != 0) continue;
			doors.Push(i);
		}
	}

	Actor aim;
	double aimAng, aimPitch, aimDist;
	int inSight, sightHealth;       // how many he sees within REACH, and their health in all
	void Look(PlayerPawn mo)
	{
		Actor was = aim;
		aim = null;
		inSight = sightHealth = 0;
		double best = 1e9;
		for (int i = 0; i < mon.Size(); i++)
		{
			Actor a = mon[i];
			if (!Fightable(a) || tic < leaveUntil[i]) continue;
			double far = tic - hurtHimAt[i] < HURT_TICS ? FAR : REACH;
			double g, p, d;
			if (!Sees(mo, a, far, g, p, d)) continue;
			inSight++;
			sightHealth += a.health;
			double score = a == was ? d * 0.75 : d;       // (he keeps on the one he has, unless another is much nearer)
			if (score < best) { best = score; aim = a; aimAng = g; aimPitch = p; aimDist = d; }
		}
		if (aim != was) { firedAt = tic; aimHealth = aim ? aim.health : 0; }
	}

	// --- the hands: which weapon, the trigger (fightdemo.zs's) ---------------------------------------------------------
	Weapon Has(PlayerPawn mo, class<Weapon> cls)
	{
		let w = Weapon(mo.FindInventory(cls));
		return w && w.CheckAmmo(Weapon.PrimaryFire, false) ? w : null;
	}
	Weapon First(PlayerPawn mo, string names)
	{
		Array<string> n;
		names.Split(n, " ");
		for (int i = 0; i < n.Size(); i++)
		{
			class<Weapon> cls = n[i];
			let w = cls ? Has(mo, cls) : null;
			if (w) return w;
		}
		return null;
	}
	// the plain habits: no rocket nearer than 256; the super shotgun close, the shotgun to the middle distance, bullets
	// far; the heavy arms for what is heavy; the BFG for a crowd of it; the fist when nothing else is left
	Weapon Choose(PlayerPawn mo)
	{
		int hp = aim.SpawnHealth();
		double d = aimDist - aim.radius;
		Weapon w;
		if (sightHealth >= 1500 && d > 128 && d < 900) w = First(mo, "BFG9000");
		if (w) return w;
		if (hp >= 300)
		{
			if (d >= 256) w = First(mo, "RocketLauncher PlasmaRifle");
			else w = First(mo, "PlasmaRifle");
			if (!w && d < 450) w = First(mo, "SuperShotgun");
			if (!w) w = First(mo, "Chaingun Shotgun SuperShotgun Pistol");
		}
		else if (d < 250 && hp >= 60) w = First(mo, "SuperShotgun Shotgun Chaingun Pistol PlasmaRifle");
		else if (d < 600) w = First(mo, "Shotgun Chaingun SuperShotgun Pistol PlasmaRifle");
		else w = First(mo, "Chaingun Shotgun Pistol PlasmaRifle SuperShotgun");
		if (!w && d >= 256) w = First(mo, "RocketLauncher");
		if (!w && d < 48) w = First(mo, "Chainsaw Fist");
		return w;
	}
	State Refire(Weapon w)          // where A_ReFire is: the last state of the Fire sequence
	{
		State st = w.GetAtkState(false), ready = w.GetReadyState();
		for (int n = 0; st && n < 40; n++)
		{
			if (st.NextState == ready) return st;
			st = st.NextState;
		}
		return null;
	}
	int chosenAt, firedAt, aimHealth, shots;
	void Fight(PlayerPawn mo, Weapon want)
	{
		let p = mo.player;
		mo.angle += clamp(Actor.DeltaAngle(mo.angle, aimAng), -TURN, TURN);
		mo.pitch += clamp(aimPitch - mo.pitch, -PITCH, PITCH);
		// (a weapon with nothing left is changed at once, one that suits less only after a second)
		if (want != p.ReadyWeapon && want != p.PendingWeapon && (tic - chosenAt > 35 || !p.ReadyWeapon || !p.ReadyWeapon.CheckAmmo(Weapon.PrimaryFire, false)
			|| (p.ReadyWeapon is "RocketLauncher" && aimDist < 256) || p.ReadyWeapon is "Fist"))
		{
			p.PendingWeapon = want;
			chosenAt = tic;
		}
		let w = p.ReadyWeapon;
		if (!w || p.PendingWeapon != WP_NOCHANGE) { p.attackdown = false; return; }
		double tol = max(2., atan2(aim.radius * 0.7, max(aimDist, 1)));
		if (abs(Actor.DeltaAngle(mo.angle, aimAng)) > tol || abs(mo.pitch - aimPitch) > 6) return;
		if (w is "RocketLauncher")
		{
			FLineTraceData ld;
			mo.LineTrace(mo.angle, 256, mo.pitch, 0, mo.height * 0.5 + EYEZ, data: ld);
			if (ld.HitType != TRACE_HitNone && ld.Distance < 200) return;
		}
		let psp = p.GetPSprite(PSP_WEAPON);
		if (!psp) return;
		bool ready = (p.WeaponState & WF_WEAPONREADY) && w.InStateSequence(psp.CurState, w.GetReadyState());
		State rf = Refire(w);
		bool again = rf && psp.CurState == rf && psp.Tics == rf.Tics;
		if (!ready && !again) return;
		if (again) p.refire++;
		p.attackdown = true;
		mo.FireWeapon(null);
		shots++;
	}

	// --- what lies about ------------------------------------------------------------------------------------------------
	Array<Actor> attempts;             // no way there, or not to be had
	Array<int> attemptAt;
	bool Tried(Actor a) { int i = attempts.Find(a); return i < attempts.Size() && tic - attemptAt[i] < 700; }
	void Try(Actor a) { int i = attempts.Find(a); if (i < attempts.Size()) attemptAt[i] = tic; else { attempts.Push(a); attemptAt.Push(tic); } }
	bool Room(PlayerPawn mo, class<Inventory> cls)
	{
		if (!cls) return false;
		let a = mo.FindInventory(cls);
		return !a || a.Amount < a.MaxAmount;
	}
	bool Wants(PlayerPawn mo, Inventory it)
	{
		if (it is "Weapon")
		{
			let w = Weapon(it);
			return !mo.FindInventory(w.GetClass()) || (w.AmmoType1 && Room(mo, w.AmmoType1));
		}
		if (it is "BackpackItem") return true;
		if (it is "Ammo") return Room(mo, Ammo(it).GetParentAmmo());
		if (it is "Health")
		{
			let hl = Health(it);
			if (hl.MaxAmount > 100) return mo.health < (hl.Amount > 1 ? 150 : 200) && (hl.Amount > 1 || mo.Distance2D(it) < 192);
			return mo.health <= 100 - min(hl.Amount, 25);
		}
		let ar = mo.FindInventory("BasicArmor");
		int have = ar ? ar.Amount : 0;
		if (it is "BasicArmorPickup") return have < BasicArmorPickup(it).SaveAmount;
		if (it is "BasicArmorBonus") return have < 200 && mo.Distance2D(it) < 192;
		if (it.GetClassName() == 'Berserk') return mo.health <= 75 || !mo.FindInventory("PowerStrength");
		return it.GetClassName() == 'Megasphere';
	}
	// a straight free way from him to it on the floor, and back: no step or drop over 24, no wall, no thing in it
	bool WayTo(PlayerPawn mo, Vector2 to)
	{
		Vector2 from = mo.pos.xy, d = to - from;
		double len = d.Length();
		if (len < 1) return true;
		FLineTraceData t;
		mo.LineTrace(VectorAngle(d.x, d.y), len, 0, TRF_THRUACTORS | TRF_BLOCKSELF, 28, data: t);
		if (t.NumPortals || (t.HitType == TRACE_HitWall && t.Distance < len - 4)) return false;
		bool pick = mo.bPickup, ok = true;
		mo.bPickup = false;          // (CheckPosition would pick things up along it)
		double z = mo.floorz;
		for (double s = 12; ok; s += 12)
		{
			Vector2 p = from + d * (min(s, len) / len);
			FCheckPosition tm;
			ok = mo.CheckPosition(p, false, tm) && abs(tm.floorz - z) <= 24 && tm.ceilingz - tm.floorz >= mo.height && level.PointInSector(p).damageamount <= 0;
			z = tm.floorz;
			if (s >= len) break;
		}
		mo.bPickup = pick;
		return ok;
	}
	Inventory goal;
	int goalAt, looked, detours;
	void LookAbout(PlayerPawn mo)
	{
		if (tic < looked + 8) return;
		looked = tic;
		let it = BlockThingsIterator.Create(mo, PICK);
		double best = PICK;
		Array<Inventory> all;
		while (it.Next())
		{
			let v = Inventory(it.thing);
			if (!v || v.Owner || !v.bSpecial || v.bInvisible || all.Find(v) < all.Size()) continue;
			all.Push(v);
			double d = mo.Distance2D(v);
			if (d >= best || abs(v.pos.z - mo.pos.z) > 128 || Tried(v) || !Wants(mo, v)) continue;
			if (held && (v.pos.xy - home).Length() > PICK) continue;
			if (!mo.CheckSight(v, SF_IGNOREVISIBILITY) || !WayTo(mo, v.pos.xy)) continue;
			best = d;
			goal = v;
			goalAt = tic;
		}
	}
	// a step toward p by the player's own controls; true there
	int slow;
	bool Step(PlayerPawn mo, Vector2 p, double tol)
	{
		Vector2 d = p - mo.pos.xy;
		double len = d.Length();
		if (len <= tol) { slow = 0; return true; }
		if (len < 48) slow++; else slow = 0;
		mo.angle = VectorAngle(d.x, d.y);
		mo.player.cmd.forwardmove = int(clamp(len * WALKKEY / 48, min(WALKKEY, WALKKEY / 6 * (1 + slow / 10.)), WALKKEY));     // (slower as he comes near; harder if that does not bring him there, against a belt)
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
		return false;
	}

	// --- the walk's hold: where he left it --------------------------------------------------------------------------------
	bool held;
	Vector2 home;
	double homeAng, homePitch;
	int homeAt, heldAt, notHome;
	Vector2 lastAt, stand;
	void Hold(PlayerPawn mo)
	{
		homeAt = tic;
		goingBack = false;
		if (held) return;
		held = true;
		stand = mo.pos.xy;
		heldAt = tic;
		home = mo.pos.xy; homeAng = mo.angle; homePitch = mo.pitch;
		trailX.Clear(); trailY.Clear();
	}
	// the way he came since, a point every 24 units: the way back where the straight one is not free (a thrust, a chain
	// of things picked up)
	Array<double> trailX, trailY;
	void Trail(PlayerPawn mo)
	{
		int n = trailX.Size();
		Vector2 last = n ? (trailX[n - 1], trailY[n - 1]) : home;
		if ((mo.pos.xy - last).Length() >= 24) { trailX.Push(mo.pos.x); trailY.Push(mo.pos.y); }
	}
	bool goingBack, straight;
	bool Back(PlayerPawn mo)
	{
		if (!goingBack) { goingBack = true; straight = WayTo(mo, home); }
		if (straight || !trailX.Size()) return Step(mo, home, tic - homeAt > 100 ? 12 : 5);
		int n = trailX.Size() - 1;
		if (Step(mo, (trailX[n], trailY[n]), 12)) { trailX.Pop(); trailY.Pop(); homeAt = tic; if (n % 4 == 0) straight = WayTo(mo, home); }
		return false;
	}

	// called by the walk at the head of each of its tics: true, it waits
	bool Holds(PlayerPawn mo, string where)
	{
		if (!begun) Begin(mo);
		if (over || !mo) return false;
		tic++;
		place = where;
		Account(mo);
		if (mo.health <= 0) { Finish(mo, "dead for good"); return true; }
		if (held && (mo.pos.xy - lastAt).Length() > 64)
		{
			// through a door while the walk waits: carried on by his own pace, that is where the walk goes on; thrown
			// through it by a blow later, he is set back before it
			if (tic - heldAt < 35) { held = false; Hold(mo); }
			else
			{
				Note(String.Format("thrown or carried through a door to (%.0f,%.0f): set back to (%.0f,%.0f)", mo.pos.x, mo.pos.y, stand.x, stand.y));
				mo.SetOrigin((stand, level.PointInSector(stand).floorplane.ZatPoint(stand)), false);
				mo.vel = (0, 0, 0);
			}
		}
		lastAt = mo.pos.xy;
		if (held && !goingBack) Trail(mo);
		List();
		if (tic % 4 == 1) FindDoors(mo);
		Look(mo);
		Weapon w = aim ? Choose(mo) : null;
		if (aim)
		{
			if (!row) { Open(mo); stand = mo.pos.xy; }
			int k = Know(aim);
			if (metAt[k] == "") metAt[k] = place;
			if (engaged.Find(aim) >= engaged.Size()) engaged.Push(aim);
			if (w && (held || mo.pos.z <= mo.floorz + 1 || mo.bOnMobj))
			{
				Hold(mo);
				goal = null;
				// he stands his ground: a belt under him or a blow moves him, he steps back to where the fight found him
				if (quietFor) { stand = mo.pos.xy; quietFor = 0; }
				if ((mo.pos.xy - stand).Length() > 24)
				{
					double g = mo.angle;
					Step(mo, stand, 8);
					mo.angle = g;
				}
				Fight(mo, w);
				if (aim.health != aimHealth) { aimHealth = aim.health; firedAt = tic; }
				else if (tic - firedAt > GIVE_UP)
				{
					leaveUntil[Know(aim)] = tic + LEAVE;
					FLineTraceData t;
					mo.LineTrace(mo.angle, aimDist + 64, mo.pitch, 0, mo.height * 0.5 + EYEZ, data: t);
					Note(String.Format("cannot hit a %s at (%.0f,%.0f,%.0f) from (%.0f,%.0f,%.0f), %.0f off: left alone (the line meets kind %d, %s, line %d, doors passed %d, at %.0f)", aim.GetClassName(),
						aim.pos.x, aim.pos.y, aim.pos.z, mo.pos.x, mo.pos.y, mo.pos.z, aimDist, t.HitType, t.HitActor ? t.HitActor.GetClassName() : 'nobody', t.HitLine ? t.HitLine.GetID(0) : 0, t.NumPortals, t.Distance));
				}
				return true;
			}
			quietFor = 0;
			if (!w && !dryNow) { dryNow = true; Note("nothing left to fire: the walk goes on"); flagDry = true; }
		}
		else if (row)
		{
			mo.player.attackdown = false;
			if (++quietFor >= QUIET) Close(mo);
			else if (held) return true;
		}
		if (w) dryNow = false;
		// supplies, then back
		if (goal && (goal.Owner || !goal.bSpecial || goal.bDestroyed)) goal = null;
		if (goal)
		{
			if (tic - goalAt > 200 || Step(mo, goal.pos.xy, 2)) { Try(goal); goal = null; }
			homeAt = tic;
			return true;
		}
		if (mo.pos.z <= mo.floorz + 1) LookAbout(mo);
		if (goal) { Hold(mo); detours++; return true; }
		if (held)
		{
			if (tic - homeAt > 250) { notHome++; Note(String.Format("not back at (%.0f,%.0f), at (%.0f,%.0f,%.0f)", home.x, home.y, mo.pos.x, mo.pos.y, mo.pos.z)); }
			else if (!Back(mo)) return true;
			held = false;
			mo.angle = homeAng; mo.pitch = homePitch;
		}
		return false;
	}

	// a place to be run through: its row from the first call to PassOver
	bool passing;
	void Pass(PlayerPawn mo, string where)
	{
		if (!begun || over) return;
		tic++;
		if (!passing) { if (row) Close(mo); place = where; Open(mo); passing = true; }
		Account(mo);
		List();
		if (tic % 4 == 1) FindDoors(mo);
	}
	void PassOver(PlayerPawn mo) { if (passing) { passing = false; Account(mo); Close(mo); } }

	// --- the account --------------------------------------------------------------------------------------------------------
	static const string AMMO[] = { "Shell", "Clip", "RocketAmmo", "Cell" };
	bool row, dryNow, flagDry, shotLow;
	int rowNo, quietFor, hp0, ar0, hpMin, rowAt, deaths, outs;
	int spent[4], had[4], got[4], total[4], gotHp, gotAr, hadHp, hadAr;
	string rowPlace, rowWhere, diedOf, rowOut;
	Array<Actor> engaged;
	Array<string> killedKind, hurtKind;
	Array<int> killedN, hurtN;
	int killedHis, killedOther, allHis, allOther, lows, drys;
	Array<string> placesDied;
	string lastBlow;

	int ArmorOf(Actor mo) { let a = mo.FindInventory("BasicArmor"); return a ? a.Amount : 0; }
	string Note(string s) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "FOUGHTNOTE [%d] %s: %s", tic, place, s); return s; }
	static void Bump(Array<string> k, Array<int> n, string what, int by)
	{
		int i = k.Find(what);
		if (i < k.Size()) n[i] += by;
		else { k.Push(what); n.Push(by); }
	}
	static string Sum(Array<string> k, Array<int> n)
	{
		string s = "";
		for (int i = 0; i < k.Size(); i++) s.AppendFormat("%s%d %s", s != "" ? ", " : "", n[i], k[i]);
		return s != "" ? s : "-";
	}

	void Begin(PlayerPawn mo)
	{
		if (!mo) return;
		begun = true;
		mo.player.cheats &= ~(CF_GODMODE | CF_NOTARGET | CF_GODMODE2);
		mo.player.cheats |= CF_BUDDHA;          // (death is caught and written: above)
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.keepAmbushers = true;
		for (int i = 0; i < 4; i++) had[i] = mo.CountInv(AMMO[i]);
		hadHp = mo.health; hadAr = ArmorOf(mo);
		string arms = "";
		for (Inventory v = mo.Inv; v; v = v.Inv) if (v is "Weapon") arms = arms .. " " .. v.GetClassName();
		Console.Printf("FOUGHTSTART %s skill %d: health %d, armour %d, shells %d, bullets %d, rockets %d, cells %d;%s; %d monsters", level.mapname, skill + 1, mo.health, hadAr,
			had[0], had[1], had[2], had[3], arms, level.total_monsters);
	}

	// every tic: what was spent and got; a death
	void Account(PlayerPawn mo)
	{
		for (int i = 0; i < 4; i++)
		{
			int n = mo.CountInv(AMMO[i]);
			if (n < had[i])
			{
				total[i] += had[i] - n;
				if (row) spent[i] += had[i] - n;
				let w = mo.player.ReadyWeapon;
				if (row && w && w.AmmoType1 && w.AmmoType1.GetClassName() == AMMO[i] && n < max(1, w.AmmoUse1)) { flagDry = true; }
			}
			else if (n > had[i]) got[i] += n - had[i];
			had[i] = n;
		}
		if (mo.health > hadHp) gotHp += mo.health - hadHp;
		if (ArmorOf(mo) > hadAr) gotAr += ArmorOf(mo) - hadAr;
		if (row) hpMin = min(hpMin, mo.health);
		if (row && mo.health > 1 && mo.health < 25 && !shotLow) { shotLow = true; level.MakeScreenShot(); Note(String.Format("picture: health %d", mo.health)); }
		if (mo.health == 1 && hadHp > 1) Died(mo);
		hadHp = mo.health; hadAr = ArmorOf(mo);
	}

	void Died(PlayerPawn mo)
	{
		if (!row) Open(mo);
		deaths++;
		hpMin = 0;
		diedOf = lastBlow != "" ? lastBlow : "nobody";
		level.MakeScreenShot();
		Note(String.Format("DIED of %s at (%.0f,%.0f,%.0f); in sight %d with %d health; weapon %s; left sh %d bu %d ro %d ce %d", diedOf, mo.pos.x, mo.pos.y, mo.pos.z, inSight, sightHealth,
			mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none', had[0], had[1], had[2], had[3]));
		bool second = placesDied.Find(rowPlace) < placesDied.Size();
		placesDied.Push(rowPlace);
		if (second)
		{
			// killed here before: those he sees and those of this fight, out
			int n = 0;
			for (int i = 0; i < mon.Size(); i++)
			{
				Actor a = mon[i];
				double g, p, d;
				if (!Fightable(a) || !(engaged.Find(a) < engaged.Size() || Sees(mo, a, REACH, g, p, d))) continue;
				Bump(outKind, outN, a.GetClassName(), 1);
				a.ClearCounters();
				a.Destroy();
				n++;
			}
			outs += n;
			rowOut = Sum(outKind, outN);
			outKind.Clear(); outN.Clear();
		}
		Close(mo);
		mo.health = mo.player.health = 100;
		let ar = mo.FindInventory("BasicArmor");
		if (ar) ar.Amount = 0;
	}
	Array<string> outKind;
	Array<int> outN;

	void Open(PlayerPawn mo)
	{
		row = true;
		rowNo++;
		rowAt = tic; quietFor = 0;
		rowPlace = place;
		rowWhere = String.Format("(%.0f,%.0f,%.0f)", mo.pos.x, mo.pos.y, mo.pos.z);
		hp0 = hpMin = hadHp; ar0 = hadAr;
		for (int i = 0; i < 4; i++) spent[i] = 0;
		engaged.Clear(); killedKind.Clear(); killedN.Clear(); hurtKind.Clear(); hurtN.Clear();
		killedHis = killedOther = 0;
		flagDry = false; shotLow = false; diedOf = ""; rowOut = "";
	}
	void Close(PlayerPawn mo)
	{
		if (!row) return;
		row = false;
		Array<string> lk;
		Array<int> ln;
		for (int i = 0; i < engaged.Size(); i++) if (engaged[i] && engaged[i].health > 0) { Bump(lk, ln, engaged[i].GetClassName(), 1); }
		string f = "";
		int hp1 = diedOf != "" ? 0 : mo.health;
		if (diedOf != "") f = f .. " DIED(" .. diedOf .. ")";
		else if (hp1 < 25) { f = f .. " LOW"; lows++; }
		if (flagDry) { f = f .. " DRY"; drys++; }
		if (rowOut != "") f = f .. " OUT(" .. rowOut .. ")";
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "FOUGHT|%d|%s|%s|%d|%d|%d>%d(%d)|%d>%d|%d|%d|%d|%d|%s%s|%s|%s|%s", rowNo, rowPlace, rowWhere, rowAt, tic - rowAt - (diedOf == "" ? quietFor : 0),
			hp0, hp1, hpMin, ar0, ArmorOf(mo), spent[0], spent[1], spent[2], spent[3], Sum(killedKind, killedN),
			killedOther ? String.Format(" (%d by others)", killedOther) : "", Sum(lk, ln), Sum(hurtKind, hurtN), f != "" ? f.Mid(1) : "-");
	}

	void Finish(PlayerPawn mo, string why)
	{
		if (!begun || over) return;
		if (row) Close(mo);
		over = true;
		int left = 0, never = 0;
		string s = "";
		for (int i = 0; i < mon.Size(); i++)
		{
			Actor a = mon[i];
			if (!a || a.health <= 0) continue;
			if (metAt[i] == "") { never++; continue; }
			left++;
			if (left <= 24) s.AppendFormat(" %s (%.0f,%.0f)%s, met at %s;", a.GetClassName(), a.pos.x, a.pos.y, a.bDormant ? " away" : "", metAt[i]);
		}
		string arms = "";
		for (Inventory v = mo ? mo.Inv : null; v; v = v.Inv) if (v is "Weapon") arms = arms .. " " .. v.GetClassName();
		Console.Printf("FOUGHTEND %s: %s after %d tics; %d fights, died %d times, low %d, dry %d, taken out %d", level.mapname, why, tic, rowNo, deaths, lows, drys, outs);
		Console.Printf("FOUGHTEND killed %d (%d by him, %d by others); alive and never met %d; met and left alive %d:%s", allHis + allOther, allHis, allOther, never, left, s != "" ? s : " none");
		Console.Printf("FOUGHTEND spent shells %d, bullets %d, rockets %d, cells %d; got shells %d, bullets %d, rockets %d, cells %d, health %d, armour %d, by %d steps aside; not back %d times",
			total[0], total[1], total[2], total[3], got[0], got[1], got[2], got[3], gotHp, gotAr, detours, notHome);
		if (mo) Console.Printf("FOUGHTEND in hand: health %d, armour %d, shells %d, bullets %d, rockets %d, cells %d;%s", mo.health, ArmorOf(mo), mo.CountInv("Shell"), mo.CountInv("Clip"),
			mo.CountInv("RocketAmmo"), mo.CountInv("Cell"), arms);
		CVar.FindCVar("ajar_done").SetInt(1);
	}

	// --- the engine's events -----------------------------------------------------------------------------------------------
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!begun || over || !e.Thing) return;
		let mo = players[consoleplayer].mo;
		if (e.Thing != mo) return;
		Actor s = e.DamageSource;
		lastBlow = s == mo ? "his own shot" : s ? String.Format("%s", s.GetClassName()) : e.Inflictor ? String.Format("%s", e.Inflictor.GetClassName()) : String.Format("%s", e.DamageType);
		if (row) Bump(hurtKind, hurtN, lastBlow, e.Damage);
		if (s && s != mo && s.bIsMonster) hurtHimAt[Know(s)] = tic;
	}
	override void WorldThingDied(WorldEvent e)
	{
		if (!begun || over || !e.Thing || !e.Thing.bIsMonster) return;
		bool his = e.Thing.target == players[consoleplayer].mo;      // (the engine sets a dead thing's target to its killer)
		if (his) { allHis++; killedHis++; } else { allOther++; killedOther++; }
		if (row) Bump(killedKind, killedN, e.Thing.GetClassName(), 1);
	}
	override void WorldUnloaded(WorldEvent e)
	{
		if (begun && !over) Finish(PlayerPawn(players[consoleplayer].mo), String.Format("the level left for %s", e.NextMap));
	}
}
