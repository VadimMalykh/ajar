// The fought walk (PLAN.md, "The fought walk by script", at the end; task fought-walk, 2026-12-24): a map's own scripted
// walk run on skill 3 with its monsters left in, no god mode, nothing given, and this hand to fight them. A test tool:
// nothing here runs unless ajar_autotest is a fought mode (On(), below), so play never meets it.
//   MAP30 MODE 47: its walk of mode 2, from the stop to THE END (map30test.zs, then looptest.zs)
//   MAP30 MODE 48: a part of it, the theatre AFTER alone, from tunnel 1 to the foyer (task fought-stalls-step)
//   MAP17 MODE 20: its walk of mode 1, from the hall to the way out (map17.zs)
//   MAP20 MODE 64: the way of its mode 1, from the changing room to the way out, on foot and swimming (map20.zs)
//   MAP21 MODE 50: its walk of mode 1, from the hall to the way out (map21.zs)
//   MAP24 MODE 62: its walk of mode 1, from the lobby to the way out (map24.zs)
//   MAP25 MODE 68: the way of its mode 1, from the hall to the way out, every leg on foot (fought25.zs)
//   MAP28 MODE 54: its walk of mode 3, the whole level, from AFTER to the brass frame (map28test.zs, then map28depottest.zs)
//   MAP29 MODE 52: its walk of mode 6, the night, the day and home NOW (map29test.zs)
//   MAP27 MODE 56: its walk of mode 1, from the museum's way to the brass frame's mouth (map27test.zs)
//   MAP22 MODE 58: its walk of mode 1, from the square THEN to the way out (map22.zs)
//   MAP23 MODE 60: its walk of mode 1, from the yard to the way out (map23.zs); the hand spares the level's specimens (`spare`)
//   tools/fought.sh MAP30 47 <out> runs one three times and writes the tables.
//
// The hand is simple on purpose. Each tic the walk asks Holds(); while it answers true the walk waits (its clock too):
//  - a live monster in sight (Sees: a shot from where he stands would reach it, also through an open door), within
//    REACH, or farther if it has hurt him in the last HURT_TICS: he turns to the nearest (TURN degrees a tic at most)
//    and fires the best weapon he holds that has ammunition and suits the distance (Choose), by the engine's own
//    weapons: PendingWeapon to change, FireWeapon when the weapon is ready or at its A_ReFire (as fightdemo.zs).
//  - meanwhile he moves as a plain player does (Move; task fought-walk-sidestep, 2026-12-24), by the player's own controls
//    at his running speed, facing what he shoots at: away from the line of a missile that comes at him, else across it if there is time (Coming); else back
//    from what fights hand to hand (HandToHand: what only bites and a lost soul within SHY, a knight's or an imp's claw within
//    ARM); else to the side and back again, the side changed every SIDE_TICS and at once when the way is shut. Always
//    within LEASH of where the fight found him, with a straight free way back to there, never over a drop of more than a
//    step, onto a hurting floor, through a door or over a line that does something (Way). With the fist in hand he does
//    not back off. The fight over, he goes back to where it found him, then to where he left the walk. No cover sought, no
//    leaving the room, nothing done against bullets but the sidestep. So it is a floor still: a fight it wins can be won; one it loses is to be looked at.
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
// A walk may name monsters he leaves alone (`spare`, by tid; a line WOKE in the log when one of them wakes) and a part of
// the map his errands keep out of until it goes there itself (KeepOut).
//
// A row, a line of the log: FOUGHT|n|place|where|at tic|tics|health before>after(least)|armour|shells|bullets|rockets|
// cells|killed|left alive|hurt by|flags|area|still. Flags: DIED (what killed him; in sight: how many and which), LOW (under
// 25 after it), DRY (which weapons in use ran dry in it), NOTHING (nothing left to fire at what he saw), OUT (what was
// taken out). area: the caller's name for the part of the map (`area`, set before Holds), coarser or finer than the place.
// still: shells/bullets/rockets/cells as the row closed, and the weapons that could fire then. "left alive" is what he fought and what lived as the row closed: often met again a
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
		if (m == 54 && level.mapname ~== "MAP28") return true;
		if (m == 62 && level.mapname ~== "MAP24") return true;
		if (m == 64 && level.mapname ~== "MAP20") return true;
		if (m == 66 && level.mapname ~== "MAP19") return true;
		if (m == 68 && level.mapname ~== "MAP25") return true;
		return ((m == 47 || m == 48) && level.mapname ~== "MAP30") || (m == 20 && level.mapname ~== "MAP17") || (m == 50 && level.mapname ~== "MAP21")
			|| (m == 52 && level.mapname ~== "MAP29")
			|| (m == 56 && level.mapname ~== "MAP27")
			|| (m == 58 && level.mapname ~== "MAP22")
			|| (m == 60 && level.mapname ~== "MAP23");
	}
	static AjarFoughtWalk Get() { return AjarFoughtWalk(EventHandler.Find("AjarFoughtWalk")); }

	bool begun, over;
	int tic;                        // the hand's own clock: every tic asked
	string place;
	string area;                    // the part of the map, the caller's (else: the place)

	// --- the monsters ------------------------------------------------------------------------------------------------
	Array<Actor> mon;
	Array<int> hurtHimAt;           // the tic it last hurt him
	Array<int> leaveUntil;          // left alone until then
	Array<string> metAt;            // the place where he first fought it ("": never)
	Array<int> noHarm, healthWas;   // the tics he has aimed at it with its health the same
	Array<int> awakeWas;            // a spared one: awake a tic ago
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
		mon.Push(a); hurtHimAt.Push(-9999); leaveUntil.Push(0); metAt.Push(""); noHarm.Push(0); healthWas.Push(a.health); awakeWas.Push(0);
		return mon.Size() - 1;
	}
	static bool Fightable(Actor a)
	{
		return a && a.health > 0 && a.bShootable && !a.bDormant && !a.bInvulnerable && !a.bFriendly && !a.bNoBlockmap && !a.bInvisible;
	}

	// what the level means him to leave alone, by tid; the walk says which, and when no longer (MAP23's specimens): never
	// aimed at, never fired at through, not taken out; what they do to him counts as anything's
	Array<int> spare;
	bool Spared(Actor a) { return a && a.tid && spare.Find(a.tid) < spare.Size(); }
	// awake: out of its sleeping states. Not by its target: one flagged ambush that has heard a shot has him for a target
	// and sleeps on until it sees him
	static bool Awake(Actor a) { return a && a.health > 0 && !a.bDormant && !a.InStateSequence(a.CurState, a.SpawnState); }
	// a line of the log each time a spared one wakes: which, where, whom it is after, and where he was and what he was at
	void Wakings(PlayerPawn mo)
	{
		for (int i = 0; i < mon.Size(); i++)
		{
			Actor a = mon[i];
			if (!Spared(a)) continue;
			int now = Awake(a);
			if (now && !awakeWas[i]) Note(String.Format("WOKE: spared %s (tid %d) at (%.0f,%.0f), after %s, health %d of %d, %s; he at (%.0f,%.0f,%.0f), %s", a.GetClassName(), a.tid, a.pos.x, a.pos.y,
				a.target == mo ? "him" : a.target ? String.Format("a %s", a.target.GetClassName()) : "nobody", a.health, a.SpawnHealth(), mo.CheckSight(a, SF_IGNOREVISIBILITY) ? "in his sight" : "not in his sight",
				mo.pos.x, mo.pos.y, mo.pos.z, Doing(mo)));
			awakeWas[i] = now;
		}
	}
	// what he was at in the tic before, in words
	string Doing(PlayerPawn mo)
	{
		if (goal) return String.Format("fetching %s at (%.0f,%.0f)", goal.GetClassName(), goal.pos.x, goal.pos.y);
		if (held && aim) return String.Format("fighting %s at (%.0f,%.0f), %.0f from where the fight found him", aim.GetClassName(), aim.pos.x, aim.pos.y, (mo.pos.xy - stand).Length());
		if (held && offStand) return String.Format("going back to where the fight found him (%.0f,%.0f)", stand.x, stand.y);
		if (held && row) return "in a lull of a fight";
		if (held) return String.Format("going back to where he left the walk (%.0f,%.0f)%s", home.x, home.y, fetched != "" ? ", from fetching " .. fetched : "");
		return "walking the step";
	}

	// a part of the map his own errands keep out of (KeepOut, from the walk; until KeepOutOver): nothing in it is fetched, no
	// step aside or back in a fight, and no way round, goes into it. The walk's own legs are not asked; set for nothing, nothing
	// is changed. (MAP23: the guards' rooms, until the walk itself goes in)
	bool keptOut;
	Vector2 keepMin, keepMax;
	void KeepOut(double x1, double y1, double x2, double y2) { keptOut = true; keepMin = (x1, y1); keepMax = (x2, y2); }
	void KeepOutOver() { keptOut = false; }
	bool InKept(Vector2 p) { return keptOut && p.x > keepMin.x && p.x < keepMax.x && p.y > keepMin.y && p.y < keepMax.y; }
	// does the straight way from a to b go into it? (from inside it: only if it ends there too)
	bool IntoKept(Vector2 a, Vector2 b)
	{
		if (!keptOut) return false;
		if (InKept(b)) return true;
		if (InKept(a)) return false;
		double lo = 0, hi = 1;
		for (int k = 0; k < 2; k++)
		{
			double p = k ? a.y : a.x, d = (k ? b.y : b.x) - p, mn = k ? keepMin.y : keepMin.x, mx = k ? keepMax.y : keepMax.x;
			if (abs(d) < 0.001) { if (p <= mn || p >= mx) return false; continue; }
			double t1 = (mn - p) / d, t2 = (mx - p) / d;
			lo = max(lo, min(t1, t2)); hi = min(hi, max(t1, t2));
		}
		return lo < hi;
	}

	// the walk swims (MAP20's): he begins a fight afloat too, and sidesteps there, not only with a floor under him. Off, as in
	// MAP24's one swim: he swims on
	bool swims;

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
			if (t.HitType == TRACE_HitActor && t.HitActor && t.NumPortals == portals && (t.HitActor == a || (t.HitActor != mo && mon.Find(t.HitActor) < mon.Size() && !Spared(t.HitActor)))) return true;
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
	Array<Actor> seen;              // ... they, and where each is from him
	Array<double> seenAng, seenDist;
	void Look(PlayerPawn mo)
	{
		Actor was = aim;
		aim = null;
		inSight = sightHealth = 0;
		seen.Clear(); seenAng.Clear(); seenDist.Clear();
		double best = 1e9;
		for (int i = 0; i < mon.Size(); i++)
		{
			Actor a = mon[i];
			if (!Fightable(a) || Spared(a) || tic < leaveUntil[i]) continue;
			double far = tic - hurtHimAt[i] < HURT_TICS ? FAR : REACH;
			double g, p, d;
			if (!Sees(mo, a, far, g, p, d)) continue;
			inSight++;
			sightHealth += a.health;
			seen.Push(a); seenAng.Push(g); seenDist.Push(d);
			double score = a == was ? d * 0.75 : d;       // (he keeps on the one he has, unless another is much nearer)
			if (score < best) { best = score; aim = a; aimAng = g; aimPitch = p; aimDist = d; }
		}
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
	int chosenAt, shots;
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

	// --- the feet ---------------------------------------------------------------------------------------------------------
	const LEASH = 192;
	const SIDE_TICS = 35;
	const SIDE_FAR = 128;           // (the sidestep alone: so that there is room left to run from a missile)
	const SHY = 320;
	const ARM = 112;
	const RUN_FWD = 0x3200;
	const RUN_SIDE = 0x2800;
	bool hasStand;                  // `stand` is where the fight that is on found him
	bool offStand;                  // away from where the fight found him, by his own steps or a blow
	int side, sideAt, backAt;
	double farthest, dropped;       // for the end's lines: how far from there he was at most, and the greatest drop in a tic
	double floorWas;
	int ranTics, boxed, blowAt;     // tics run; tics with a missile coming and no way to run
	int byThrown, byHand, byShots;  // what hurt him, in health
	bool farNoted;
	// the lines he never goes over in a fight: a door's (any portal), and what does something when crossed
	Array<Line> crossLines, bars;
	int barsAt;
	void FindBars()
	{
		if (barsAt && tic < barsAt + 35) return;
		if (!barsAt) for (int i = 0; i < level.Lines.Size(); i++)
		{
			Line l = level.Lines[i];
			if (l.special && (l.activation & (SPAC_Cross | SPAC_AnyCross))) crossLines.Push(l);
		}
		barsAt = tic;
		bars.Copy(crossLines);
		for (int i = 0; i < level.LinePortals.Size(); i++) if (level.LinePortals[i].mOrigin) bars.Push(level.LinePortals[i].mOrigin);
		if (Breach()) bars.Push(Breach());
	}
	// MAP30's breach: past it the end begins (loop.zs, Seize), and only the walk goes there; not a door, no special
	Line Breach() { let lp = AjarLoop.Get(); return lp && !lp.seized ? lp.bLine : null; }
	// how far along from a to b (0 to 1) l is met; 1e6: not met
	static double Meets(Line l, Vector2 a, Vector2 b)
	{
		Vector2 d = b - a, q = l.v1.p - a;
		double len = max(d.Length(), 1), den = Wedge(d, l.delta);
		if (abs(den) < 0.001) return 1e6;
		double s = Wedge(q, l.delta) / den, u = Wedge(q, d) / den;
		return s > -0.01 && s <= 1 + 8 / len && u >= -0.05 && u <= 1.05 ? s : 1e6;
	}
	static double Wedge(Vector2 a, Vector2 b) { return a.x * b.y - a.y * b.x; }
	// the straight way from a to b on the floor: 0 free; 1 shut (a wall, a step up, a thing in it: he only stops there);
	// 2 not to be gone (a drop, a hurting floor, one of the bars)
	int Way(PlayerPawn mo, Vector2 a, Vector2 b, bool things)
	{
		Vector2 d = b - a;
		double len = d.Length();
		if (len < 1) return 0;
		if (IntoKept(a, b)) return 2;
		double bar = 1e6;           // how far along the first bar is
		for (int i = 0; i < bars.Size(); i++) bar = min(bar, Meets(bars[i], a, b));
		bool pick = mo.bPickup, thru = mo.bThruActors;
		mo.bPickup = false;
		mo.bThruActors = !things;
		FCheckPosition tm;
		mo.CheckPosition(a, false, tm);
		double z = tm.floorz;
		int res = 0;
		for (double s = min(12, len); !res; s = min(s + 12, len))
		{
			Vector2 p = a + d * (s / len);
			if (s >= bar * len - 8) { res = 2; break; }
			FCheckPosition tn;
			bool ok = mo.CheckPosition(p, false, tn);
			if (!ok || tn.floorz - z > 24 || tn.ceilingz - tn.floorz < mo.height) res = 1;
			else if (z - tn.floorz > 24 || level.PointInSector(p).damageamount > 0) res = 2;
			z = tn.floorz;
			if (s >= len) break;
		}
		mo.bPickup = pick;
		mo.bThruActors = thru;
		return res;
	}
	// a tic of running that way by his own controls, whichever way he faces
	void Run(PlayerPawn mo, Vector2 dir)
	{
		double g = Actor.DeltaAngle(mo.angle, VectorAngle(dir.x, dir.y));
		mo.player.cmd.forwardmove = int(RUN_FWD * cos(g));
		mo.player.cmd.sidemove = int(-RUN_SIDE * sin(g));
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
		mo.player.cmd.sidemove = 0;
		ranTics++;
	}
	bool TryRun(PlayerPawn mo, Vector2 dir, double limit = LEASH)
	{
		Vector2 at = mo.pos.xy, p = at + mo.vel.xy * 3 + dir * 40;
		double off = (p - stand).Length();
		if (off > limit && off > (at - stand).Length()) return false;
		if (Way(mo, at, p, true) || Way(mo, stand, p, false)) return false;
		Run(mo, dir);
		offStand = true;
		return true;
	}
	double comesIn;                 // the tics until the missile is there
	Vector2 runTo;                   // what Coming and HandToHand found: the way to run
	Array<Actor> shotsAt;           // the missiles in the air, not his own
	// the first missile that would hit him within a second or so: the way across its line, away from it
	bool Coming(PlayerPawn mo)
	{
		double best = 45;
		lines.Clear();
		for (int i = shotsAt.Size() - 1; i >= 0; i--)
		{
			Actor m = shotsAt[i];
			if (!m || !m.bMissile) { shotsAt.Delete(i); continue; }
			if (m.target == mo) continue;
			Vector2 rel = mo.pos.xy - m.pos.xy, v = m.vel.xy;
			double sp = v.Length();
			if (sp < 1 || rel.Length() > 1024) continue;
			v /= sp;
			double when = (rel dot v) / sp, off = Wedge(v, rel);
			double clear = m.radius + mo.radius + 12;
			if (when < 0 || when >= 45 || abs(off) > clear + 80) continue;
			if (abs(m.pos.z + m.vel.z * when - mo.pos.z - 28) > 28 + m.height + 24 || !mo.CheckSight(m, SF_IGNOREVISIBILITY)) continue;
			Vector2 n = (-v.y, v.x);        // (to the left of its flight, where off is over 0)
			if (abs(off) < 4) off = mo.vel.xy dot n;
			if (off < 0) n = -n;
			lines.Push(n.x); lines.Push(n.y);
			if (when >= best || abs(off) > clear) continue;
			best = comesIn = when;
			runTo = n;
		}
		return best < 45;
	}
	// would running that way take him into the line of a missile that is going past him?
	Array<double> lines;            // Coming's: the way out of each such line
	bool IntoOne(Vector2 dir)
	{
		for (int i = 0; i < lines.Size(); i += 2) if (dir.x * lines[i] + dir.y * lines[i + 1] < -0.3) return true;
		return false;
	}
	// what is too near him of those that fight hand to hand: the way from it
	bool HandToHand(PlayerPawn mo)
	{
		double best = 1e9;
		for (int i = 0; i < seen.Size(); i++)
		{
			Actor a = seen[i];
			if (!a) continue;
			double d = seenDist[i] - a.radius;
			bool soul = a is "LostSoul" || a.bSkullFly;
			if (!soul && !a.MeleeState) continue;
			if (d > (soul || !a.MissileState ? SHY : ARM) || d >= best) continue;
			best = d;
			runTo = (-cos(seenAng[i]), -sin(seenAng[i]));
		}
		return best < 1e9;
	}
	static Vector2 Turned(Vector2 d, double by) { return (d.x * cos(by) - d.y * sin(by), d.x * sin(by) + d.y * cos(by)); }
	void Move(PlayerPawn mo, bool fighting)
	{
		if (mo.pos.z > mo.floorz + 1 && !mo.bOnMobj && !(swims && mo.waterlevel >= 2)) return;
		FindBars();
		if (!side) { side = 1; sideAt = tic; }
		Vector2 at = mo.pos.xy;
		Vector2 dir;
		double off = (at - stand).Length();
		if (off > 24) offStand = true;
		farthest = max(farthest, off);
		if (off > LEASH + 48 && !farNoted) { farNoted = true; Note(String.Format("%.0f from where the fight found him (%.0f,%.0f), at (%.0f,%.0f,%.0f), speed (%.1f,%.1f), last hurt by %s %d tics ago", off, stand.x, stand.y, at.x, at.y, mo.pos.z, mo.vel.x, mo.vel.y, lastBlow, tic - blowAt)); }
		// his own way on would take him off the leash, over an edge or through a door: he checks himself
		double on = (at + mo.vel.xy * 4 - stand).Length();
		if (mo.vel.xy.Length() > 0.25 && ((on > LEASH && on > off) || Way(mo, at, at + mo.vel.xy * 5, false) == 2)) { offStand = true; Run(mo, -mo.vel.xy.Unit()); return; }
		// moved out of his ground by a belt or a blow: back
		if (off > LEASH + 32 || (off > 24 && Way(mo, stand, at, false))) { Run(mo, (stand - at).Unit()); return; }
		if (Coming(mo))
		{
			if (!TryRun(mo, runTo) && !TryRun(mo, Turned(runTo, 45)) && !TryRun(mo, Turned(runTo, -45)) && (comesIn < 12 || !TryRun(mo, -runTo))) boxed++;
			return;
		}
		if (!fighting) return;
		bool fist = mo.player.ReadyWeapon is "Fist" || mo.player.ReadyWeapon is "Chainsaw";
		if (!fist && HandToHand(mo))
		{
			dir = runTo;
			static const int BY[] = { 0, 45, -45, 90, -90 };
			for (int k = 0; k < 5; k++) if (TryRun(mo, Turned(dir, BY[k] * side))) return;
			return;
		}
		bool can = false;           // something in sight that shoots, throws or flies at him
		for (int i = 0; i < seen.Size() && !can; i++) can = seen[i] && seen[i].MissileState;
		if (!can || fist) return;
		if (tic - sideAt >= SIDE_TICS) { side = -side; sideAt = tic; }
		dir = (-sin(aimAng), cos(aimAng));
		if (!IntoOne(dir * side) && TryRun(mo, dir * side, SIDE_FAR)) return;
		if (!IntoOne(dir * -side) && TryRun(mo, dir * -side, SIDE_FAR)) { side = -side; sideAt = tic; }
	}
	// the fight over, or nobody in sight for the moment: back to where it found him; true there (or given up)
	bool ToStand(PlayerPawn mo)
	{
		if (!offStand) return true;
		if (!backAt) backAt = tic;
		if (Coming(mo)) { Move(mo, false); return false; }
		if (tic - backAt > 200 && !roundX.Size()) Note(String.Format("not back at where the fight found him (%.0f,%.0f), at (%.0f,%.0f,%.0f)", stand.x, stand.y, mo.pos.x, mo.pos.y, mo.pos.z));
		else if (!Step(mo, stand, 8)) return false;
		offStand = false;
		backAt = 0;
		return true;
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
		if (Breach() && Meets(Breach(), from, to) < 1e6) return false;
		if (IntoKept(from, to)) return false;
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
	string fetched;                 // the last thing he went for since he left the walk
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
		if (goal) fetched = String.Format("%s at (%.0f,%.0f)", goal.GetClassName(), goal.pos.x, goal.pos.y);
	}
	// a step toward p by the player's own controls; true there
	int slow;
	bool Step(PlayerPawn mo, Vector2 p, double tol)
	{
		Vector2 d = p - mo.pos.xy;
		double len = d.Length();
		if (len <= tol) { slow = 0; return true; }
		if (Round(mo, p)) return false;
		if (len < 48) slow++; else slow = 0;
		mo.angle = VectorAngle(d.x, d.y);
		mo.player.cmd.forwardmove = int(clamp(len * WALKKEY / 48, min(WALKKEY, WALKKEY / 6 * (1 + slow / 10.)), WALKKEY));     // (slower as he comes near; harder if that does not bring him there, against a belt)
		mo.player.cmd.sidemove = 0;
		mo.player.cmd.buttons = 0;
		mo.HandleMovement();
		mo.player.cmd.forwardmove = 0;
		return false;
	}

	// --- the way round (task fought-stalls-step) ----------------------------------------------------------------------------
	// A leg that gets nowhere: a blow has thrown him down where no straight way leads on (MAP30: off the stage or the heap
	// into the pit, whose floor lies 32 under the heap's spill), and a walk's leg, or his way back to it, runs against a wall for good. Then as a player:
	// on foot round it, on a grid of GRID units over GRID * SPAN each way, no step or drop over 24, no door, none of the bars.
	// Called each tic of a leg toward p: true, he is led round and the leg waits.
	const GRID = 16;
	const SPAN = 64;
	const STUCK = 35;
	const MOST_ROUNDS = 6;          // ... so often for one goal
	Array<double> roundX, roundY;   // the points of the way round, the next one last
	Vector2 roundTo, stuckAt;
	int stuckFor, roundTries, rounds;
	bool onRound;                   // no way round looked for now: he is on one
	bool Round(PlayerPawn mo, Vector2 p)
	{
		if (onRound) return false;
		if ((p - roundTo).Length() > 1) { roundTo = p; roundX.Clear(); roundY.Clear(); stuckFor = roundTries = 0; }
		if ((mo.pos.xy - stuckAt).Length() > 8) { stuckAt = mo.pos.xy; stuckFor = 0; }
		else if (++stuckFor >= STUCK && roundTries < MOST_ROUNDS) { stuckFor = 0; FindRound(mo, p); }
		int n = roundX.Size() - 1;
		if (n < 0) return false;
		onRound = true;
		if (Step(mo, (roundX[n], roundY[n]), 8)) { roundX.Pop(); roundY.Pop(); }
		onRound = false;
		return true;
	}
	void FindRound(PlayerPawn mo, Vector2 p)
	{
		roundX.Clear(); roundY.Clear();
		FindBars();
		if (Way(mo, mo.pos.xy, p, true) == 0) return;       // (only slow)
		roundTries++;
		string by = mo.BlockingMobj ? String.Format("%s", mo.BlockingMobj.GetClassName()) : mo.BlockingLine ? "a wall" : "nothing";
		int cells = Search(mo, p, true);
		if (!roundX.Size()) cells = Search(mo, p, false);   // (past what stands in the only way: it may go)
		if (roundX.Size()) rounds++;
		Note(String.Format("got nowhere at (%.0f,%.0f,%.0f) toward (%.0f,%.0f), against %s: %s (%d cells)", mo.pos.x, mo.pos.y, mo.pos.z, p.x, p.y, by,
			roundX.Size() ? String.Format("round it on foot, %d points", roundX.Size()) : "no way round found", cells));
	}
	int Search(PlayerPawn mo, Vector2 p, bool things)
	{
		int w = 2 * SPAN + 1, last = -1;
		Vector2 o = mo.pos.xy - (SPAN, SPAN) * GRID;
		Array<int> from, queue;     // from: the cell he came from, one up; 0 not seen
		Array<double> z;
		from.Resize(w * w); z.Resize(w * w);
		for (int i = 0; i < w * w; i++) from[i] = 0;
		Array<Line> near;
		for (int i = 0; i < bars.Size(); i++)
		{
			Vector2 a = bars[i].v1.p - mo.pos.xy, b = bars[i].v2.p - mo.pos.xy;
			double r = GRID * (SPAN + 2);
			if (min(a.x, b.x) < r && max(a.x, b.x) > -r && min(a.y, b.y) < r && max(a.y, b.y) > -r) near.Push(bars[i]);
		}
		bool pick = mo.bPickup, thru = mo.bThruActors;
		mo.bPickup = false;
		mo.bThruActors = !things;
		int first = SPAN * w + SPAN;
		from[first] = first + 1; z[first] = mo.floorz;
		queue.Push(first);
		static const int DX[] = { 1, -1, 0, 0 };
		static const int DY[] = { 0, 0, 1, -1 };
		for (int q = 0; q < queue.Size() && last < 0; q++)
		{
			int c = queue[q], cx = c % w, cy = c / w;
			Vector2 a = o + (cx, cy) * GRID;
			if ((a - p).Length() <= 48 && Way(mo, a, p, things) == 0) { last = c; break; }
			for (int k = 0; k < 4; k++)
			{
				int nx = cx + DX[k], ny = cy + DY[k], n = ny * w + nx;
				if (nx < 0 || ny < 0 || nx >= w || ny >= w || from[n]) continue;
				Vector2 b = o + (nx, ny) * GRID;
				bool shut = false;
				for (int i = 0; i < near.Size() && !shut; i++) shut = Meets(near[i], a, b) < 1e6;
				if (shut || InKept(b)) continue;
				FCheckPosition tm;
				if (!mo.CheckPosition(b, false, tm) || abs(tm.floorz - z[c]) > 24 || tm.ceilingz - tm.floorz < mo.height || level.PointInSector(b).damageamount > 0) continue;
				from[n] = c + 1; z[n] = tm.floorz;
				queue.Push(n);
			}
		}
		mo.bPickup = pick;
		mo.bThruActors = thru;
		if (last < 0) return queue.Size();
		// from him to p, cell by cell; then only the corners of it
		Array<double> px, py;
		px.Push(p.x); py.Push(p.y);
		for (int c = last; ; c = from[c] - 1)
		{
			px.Push(o.x + (c % w) * GRID); py.Push(o.y + (c / w) * GRID);
			if (c == first) break;
		}
		Array<double> cx, cy;
		for (int i = px.Size() - 1; i > 0; )
		{
			int j = max(0, i - 40);
			while (j < i - 1 && Way(mo, (px[i], py[i]), (px[j], py[j]), things)) j++;
			cx.Push(px[j]); cy.Push(py[j]);
			i = j;
		}
		for (int i = cx.Size() - 1; i >= 0; i--) { roundX.Push(cx[i]); roundY.Push(cy[i]); }
		return queue.Size();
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
			if (tic - heldAt < 35) { held = offStand = hasStand = false; Hold(mo); }
			else
			{
				Note(String.Format("thrown or carried through a door to (%.0f,%.0f): set back to (%.0f,%.0f)", mo.pos.x, mo.pos.y, stand.x, stand.y));
				mo.SetOrigin((stand, level.PointInSector(stand).floorplane.ZatPoint(stand)), false);
				mo.vel = (0, 0, 0);
				offStand = false;
			}
		}
		if (hasStand && row && (mo.pos.xy - lastAt).Length() < 64)
		{
			if (floorWas - mo.floorz > 24) Note(String.Format("off an edge in a fight: the floor %.0f, was %.0f, at (%.0f,%.0f,%.0f), speed (%.1f,%.1f), stand (%.0f,%.0f), last hurt by %s %d tics ago", mo.floorz, floorWas, mo.pos.x, mo.pos.y, mo.pos.z, mo.vel.x, mo.vel.y, stand.x, stand.y, lastBlow, tic - blowAt));
			dropped = max(dropped, floorWas - mo.floorz);
		}
		floorWas = mo.floorz;
		lastAt = mo.pos.xy;
		if (held && !goingBack && !offStand && !row) Trail(mo);
		List();
		if (spare.Size()) Wakings(mo);
		if (tic % 4 == 1) FindDoors(mo);
		Look(mo);
		Weapon w = aim ? Choose(mo) : null;
		if (aim)
		{
			if (!row) Open(mo);
			int k = Know(aim);
			if (metAt[k] == "") metAt[k] = place;
			if (engaged.Find(aim) >= engaged.Size()) engaged.Push(aim);
			if (w && (held || mo.pos.z <= mo.floorz + 1 || mo.bOnMobj || (swims && mo.waterlevel >= 2)))
			{
				Hold(mo);
				goal = null;
				// (his ground: where the fight found him, not where a lull in it did)
				if (!hasStand) { hasStand = true; offStand = false; stand = mo.pos.xy; }
				quietFor = 0;
				backAt = 0;
				Fight(mo, w);
				Move(mo, true);
				if (aim.health != healthWas[k]) { healthWas[k] = aim.health; noHarm[k] = 0; }
				else if (++noHarm[k] > GIVE_UP)
				{
					noHarm[k] = 0;
					leaveUntil[k] = tic + LEAVE;
					FLineTraceData t;
					mo.LineTrace(mo.angle, aimDist + 64, mo.pitch, 0, mo.height * 0.5 + EYEZ, data: t);
					Note(String.Format("cannot hit a %s at (%.0f,%.0f,%.0f) from (%.0f,%.0f,%.0f), %.0f off: left alone (the line meets kind %d, %s, line %d, doors passed %d, at %.0f)", aim.GetClassName(),
						aim.pos.x, aim.pos.y, aim.pos.z, mo.pos.x, mo.pos.y, mo.pos.z, aimDist, t.HitType, t.HitActor ? t.HitActor.GetClassName() : 'nobody', t.HitLine ? t.HitLine.GetID(0) : 0, t.NumPortals, t.Distance));
				}
				return true;
			}
			quietFor = 0;
			if (!w) flagNothing = true;
			if (!w && !dryNow) { dryNow = true; Note("nothing left to fire: the walk goes on"); }
		}
		else if (row)
		{
			mo.player.attackdown = false;
			if (++quietFor >= QUIET) Close(mo);
			else if (held) { ToStand(mo); return true; }
		}
		if (w) dryNow = false;
		if (held && offStand && !ToStand(mo)) { homeAt = tic; return true; }
		offStand = hasStand = false;            // (from here he goes elsewhere: the next fight finds him anew)
		// supplies, then back
		if (goal && (goal.Owner || !goal.bSpecial || goal.bDestroyed)) goal = null;
		if (goal)
		{
			onRound = true;         // (not round for supplies: what is not had on the straight way is left, as before)
			if (tic - goalAt > 200 || Step(mo, goal.pos.xy, 2)) { Try(goal); goal = null; }
			onRound = false;
			homeAt = tic;
			return true;
		}
		if (mo.pos.z <= mo.floorz + 1) LookAbout(mo);
		if (goal) { Hold(mo); detours++; return true; }
		if (held)
		{
			if (tic - homeAt > 250 && !roundX.Size()) { notHome++; Note(String.Format("not back at (%.0f,%.0f), at (%.0f,%.0f,%.0f)", home.x, home.y, mo.pos.x, mo.pos.y, mo.pos.z)); }
			else if (!Back(mo)) return true;
			held = false;
			fetched = "";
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
	// (after it) he is elsewhere: no way back to where he left the walk
	void Elsewhere() { held = offStand = hasStand = goingBack = false; goal = null; backAt = 0; roundX.Clear(); roundY.Clear(); }
	void PassOver(PlayerPawn mo) { if (passing) { passing = false; Account(mo); Close(mo); } }

	// --- the account --------------------------------------------------------------------------------------------------------
	static const string AMMO[] = { "Shell", "Clip", "RocketAmmo", "Cell" };
	bool row, dryNow, flagNothing, shotLow;
	string dryOf;                      // the weapons that ran dry in the row
	int rowNo, quietFor, hp0, ar0, hpMin, rowAt, deaths, outs;
	int spent[4], had[4], got[4], total[4], gotHp, gotAr, hadHp, hadAr;
	string rowPlace, rowArea, rowWhere, diedOf, diedSight, rowOut;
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
				if (row && w && w.AmmoType1 && w.AmmoType1.GetClassName() == AMMO[i] && n < max(1, w.AmmoUse1) && dryOf.IndexOf(w.GetClassName()) < 0)
					dryOf = dryOf .. (dryOf != "" ? ", " : "") .. w.GetClassName();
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

	// what of it he saw a tic ago, by kind
	string Sight()
	{
		Array<string> k;
		Array<int> n;
		for (int i = 0; i < seen.Size(); i++) if (seen[i]) Bump(k, n, seen[i].GetClassName(), 1);
		return String.Format("in sight %d%s", seen.Size(), k.Size() ? ": " .. Sum(k, n) : "");
	}
	// what he sees of it that he spares (`spare`), by kind
	string LetBe(PlayerPawn mo)
	{
		Array<string> k;
		Array<int> n;
		for (int i = 0; i < mon.Size(); i++) if (Spared(mon[i]) && mon[i].health > 0 && mo.CheckSight(mon[i], SF_IGNOREVISIBILITY)) Bump(k, n, mon[i].GetClassName(), 1);
		return k.Size() ? "; in sight and spared: " .. Sum(k, n) : "";
	}
	string Still(PlayerPawn mo)
	{
		string s = "";
		for (Inventory v = mo.Inv; v; v = v.Inv)
		{
			let w = Weapon(v);
			if (w && w.AmmoType1 && w.CheckAmmo(Weapon.PrimaryFire, false)) s = s .. " " .. w.GetClassName();
		}
		return String.Format("%d/%d/%d/%d%s", mo.CountInv(AMMO[0]), mo.CountInv(AMMO[1]), mo.CountInv(AMMO[2]), mo.CountInv(AMMO[3]), s != "" ? s : " nothing");
	}

	void Died(PlayerPawn mo)
	{
		if (!row) Open(mo);
		deaths++;
		hpMin = 0;
		diedOf = lastBlow != "" ? lastBlow : "nobody";
		diedSight = Sight();
		level.MakeScreenShot();
		Note(String.Format("DIED of %s at (%.0f,%.0f,%.0f); %s with %d health; weapon %s; left sh %d bu %d ro %d ce %d%s", diedOf, mo.pos.x, mo.pos.y, mo.pos.z, diedSight, sightHealth,
			mo.player.ReadyWeapon ? mo.player.ReadyWeapon.GetClassName() : 'none', had[0], had[1], had[2], had[3], LetBe(mo)));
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
				if (!Fightable(a) || Spared(a) || !(engaged.Find(a) < engaged.Size() || Sees(mo, a, REACH, g, p, d))) continue;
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
		rowArea = area != "" ? area : place;
		rowWhere = String.Format("(%.0f,%.0f,%.0f)", mo.pos.x, mo.pos.y, mo.pos.z);
		hp0 = hpMin = hadHp; ar0 = hadAr;
		for (int i = 0; i < 4; i++) spent[i] = 0;
		engaged.Clear(); killedKind.Clear(); killedN.Clear(); hurtKind.Clear(); hurtN.Clear();
		killedHis = killedOther = 0;
		farNoted = false;
		flagNothing = false; dryOf = ""; shotLow = false; diedOf = ""; rowOut = "";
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
		if (diedOf != "") f = f .. " DIED(" .. diedOf .. "; " .. diedSight .. ")";
		else if (hp1 < 25) { f = f .. " LOW"; lows++; }
		if (dryOf != "") f = f .. " DRY(" .. dryOf .. ")";
		if (flagNothing) f = f .. " NOTHING";
		if (dryOf != "" || flagNothing) drys++;
		if (rowOut != "") f = f .. " OUT(" .. rowOut .. ")";
		Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "FOUGHT|%d|%s|%s|%d|%d|%d>%d(%d)|%d>%d|%d|%d|%d|%d|%s%s|%s|%s|%s|%s|%s", rowNo, rowPlace, rowWhere, rowAt, tic - rowAt - (diedOf == "" ? quietFor : 0),
			hp0, hp1, hpMin, ar0, ArmorOf(mo), spent[0], spent[1], spent[2], spent[3], Sum(killedKind, killedN),
			killedOther ? String.Format(" (%d by others)", killedOther) : "", Sum(lk, ln), Sum(hurtKind, hurtN), f != "" ? f.Mid(1) : "-", rowArea, Still(mo));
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
		Console.Printf("FOUGHTEND spent shells %d, bullets %d, rockets %d, cells %d; got shells %d, bullets %d, rockets %d, cells %d, health %d, armour %d, by %d steps aside; not back %d times; in the fights %d tics run, %.0f at most from where one found him, no floor under him fell by more than %.0f; hurt %d by what was thrown, %d at arm's length, %d by shots and the rest; %d tics with a missile coming and no way aside",
			total[0], total[1], total[2], total[3], got[0], got[1], got[2], got[3], gotHp, gotAr, detours, notHome, ranTics, farthest, dropped, byThrown, byHand, byShots, boxed);
		if (mo) Console.Printf("FOUGHTEND in hand: health %d, armour %d, shells %d, bullets %d, rockets %d, cells %d;%s", mo.health, ArmorOf(mo), mo.CountInv("Shell"), mo.CountInv("Clip"),
			mo.CountInv("RocketAmmo"), mo.CountInv("Cell"), arms);
		CVar.FindCVar("ajar_done").SetInt(1);
	}

	// --- the engine's events -----------------------------------------------------------------------------------------------
	override void WorldThingSpawned(WorldEvent e)
	{
		if (begun && !over && e.Thing && e.Thing.bMissile) shotsAt.Push(e.Thing);
	}
	override void WorldThingDamaged(WorldEvent e)
	{
		if (!begun || over || !e.Thing) return;
		let mo = players[consoleplayer].mo;
		if (e.Thing != mo) return;
		Actor s = e.DamageSource;
		lastBlow = s == mo ? "his own shot" : s ? String.Format("%s", s.GetClassName()) : e.Inflictor ? String.Format("%s", e.Inflictor.GetClassName()) : String.Format("%s", e.DamageType);
		blowAt = tic;
		if (e.Inflictor && e.Inflictor.bMissile) byThrown += e.Damage;
		else if (s && s != mo && mo.Distance3D(s) < s.radius + 96) byHand += e.Damage;
		else byShots += e.Damage;
		if (row) Bump(hurtKind, hurtN, lastBlow, e.Damage);
		if (s && s != mo && s.bIsMonster) { int k = Know(s); hurtHimAt[k] = tic; }      // (Know may lengthen the array: the index first, or the VM stops the level)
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
