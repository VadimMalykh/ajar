// What is left THEN for NOW (MAP22's first-aid posts: PLAN.md, "MAP22: the second version of the peace: the depot's
// gate and the first-aid posts"; tools/map_dayreturn.py, POSTS). A post is a niche with a roll shutter, a long cause
// of two settings (then.zs, AjarThenCause): 0 the first aid left out (the shutter up THEN), 1 put away (down THEN).
// NOW the niche is always open: its shutter has rusted away.
//
// AjarKept (thing 20270, placed THEN in a post's niche; args[0] its post's cause, args[1] what it is: 1 a medikit,
// 2 a stimpack) is one thing at two times: the pick-up THEN at its own spot, and the same pick-up NOW at the same
// spot less the shift (AjarThen.Now). While neither is taken, the one THEN lies there only in setting 0 and the one
// NOW only in setting 1, each once the cause's sectors stand where the setting puts them (AjarThenCause.arrived).
// A copy that is not there is not in the world at all (removed, and made again when it is to be there): a hidden
// thing would still be under the shutter as it comes down, and a lowering ceiling destroys a pick-up it meets
// (measured, MODE=9, 2026-12-01: two to three of a post's four THEN). Once one is taken, the other is removed for
// good. The lines said at every change: map22.zs, AjarDayReturn.
class AjarKept : Actor
{
	const MEDIKIT = 1;
	const STIMPACK = 2;
	Inventory thenOne;         // the pick-up THEN, at this spot, while it is there
	Inventory nowOne;          // ... and NOW, at the same spot
	bool thenShown, nowShown;
	Vector3 nowPos;
	bool gone;                 // one of the two taken: the other removed
	int takenAt;               // the time it was taken at (AjarThen.T_NOW, T_THEN); -1 not taken
	AjarThenCause cause;
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE +DONTSPLASH +NOTONAUTOMAP }
	States { Spawn: TNT1 A -1; Stop; }

	class<Inventory> Kind() { return args[1] == STIMPACK ? "Stimpack" : "Medikit"; }

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		takenAt = -1;
		let w = AjarThen.Find();
		Vector2 p = w ? w.Now(pos.xy) : pos.xy;
		nowPos = (p, level.PointInSector(p).floorplane.ZatPoint(p));
		Set(AjarThen.T_THEN, true);              // (until the cause is read: as at the start, left out)
	}

	// i still lies where it was put: not destroyed, not owned, and not in its last tic after a pick-up
	// (Inventory.GoAwayAndDie clears bSpecial and holds it one tic)
	static bool Lying(Inventory i) { return i && !i.bDestroyed && !i.Owner && i.bSpecial; }

	void Set(int t, bool there)
	{
		bool shown = t == AjarThen.T_NOW ? nowShown : thenShown;
		if (there == shown) return;
		if (t == AjarThen.T_NOW)
		{
			if (there) nowOne = Inventory(Spawn(Kind(), nowPos));
			else if (Lying(nowOne)) nowOne.Destroy();
			nowShown = there;
		}
		else
		{
			if (there) thenOne = Inventory(Spawn(Kind(), pos));
			else if (Lying(thenOne)) thenOne.Destroy();
			thenShown = there;
		}
	}

	// Is it there, to be taken, at time t?
	bool ThereAt(int t) { return !gone && (t == AjarThen.T_NOW ? nowShown && Lying(nowOne) : thenShown && Lying(thenOne)); }

	override void Tick()
	{
		if (gone) return;
		if (!cause)
		{
			let th = AjarThenHandler.Get();
			if (th && th.ready) cause = th.FindCause(args[0]);
		}
		// (a copy that is no longer to be there goes first, and its going is not a taking: a shutter that comes down
		// at once, AjarThenHandler.Snap in the tests' views, has destroyed the pick-ups under it by now, and that
		// read as "taken THEN": MODE=10, 2026-12-01, two to three of a post's four gone from the pictures)
		bool wantT = cause ? cause.setting == 0 && cause.arrived : true;
		bool wantN = cause ? cause.setting == 1 && cause.arrived : false;
		if (!wantT) Set(AjarThen.T_THEN, false);
		if (!wantN) Set(AjarThen.T_NOW, false);
		bool takenT = thenShown && !Lying(thenOne), takenN = nowShown && !Lying(nowOne);
		if (takenT || takenN)
		{
			gone = true;
			takenAt = takenN ? AjarThen.T_NOW : AjarThen.T_THEN;
			if (Lying(thenOne)) thenOne.Destroy();
			if (Lying(nowOne)) nowOne.Destroy();
			thenShown = nowShown = false;
			if (CVar.GetCVar("ajar_autotest").GetInt())
				Console.Printf("AJARTEST info kept thing (cause %d, kind %d) taken %s at t=%d", args[0], args[1], takenAt == AjarThen.T_NOW ? "NOW" : "THEN", level.maptime);
			return;
		}
		Set(AjarThen.T_THEN, wantT);
		Set(AjarThen.T_NOW, wantN);
	}

	// What is left in post `tid` (the things not taken)
	static int LeftIn(int tid)
	{
		int n = 0;
		let it = ThinkerIterator.Create("AjarKept");
		AjarKept k;
		while (k = AjarKept(it.Next())) if (k.args[0] == tid && !k.gone) n++;
		return n;
	}
}
