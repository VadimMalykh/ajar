// The end room (map END, tools/map_end.py end_room(); PLAN.md, "The end, as to be built (map END ...)" and "The end
// room lab (built 2026-12-09)"). The tests: endtest.zs. No goes, one time: the slow hall (slow.zs) with a Cyberdemon
// and a Revenant caged, three latches (spec.zs: AjarBlast with user_kinds and user_time, the blast plate made general;
// their lamps AjarBlastLamp) and one door.
//
// Map contract (editor numbers 20460..20469 are this room's):
//  * AjarEndDoor (20460), the way out D: args[0] its door sector's tag, args[1] how high it opens; user_latcha,
//    user_latchb, user_latchc the tags of its three latches (AjarBlast). Stand it in the room just before the door
//    (it is what a USE at the door meets). It opens when all three latches are blown at one time, and then stays
//    open; used while shut it says what holds it.
//  * AjarBlastLamp (20461, spec.zs): a latch's lamp (args[0] the latch's tag, args[1] 1, 2, 3 its letter A, B, C),
//    over the latch's plate and over D.
//  * AjarEndCyber (20464): Doom's Cyberdemon that fires whenever it has him in sight and is free to (no random
//    skipped beats), standing where it is put (speed 0).
//  * AjarEndMark (20463): a latch's letter painted large on a wall (a wall sprite, its bottom at the thing's height):
//    args[0] 0, 1, 2 the letter A, B, C; 3 an arrow pointing right (as the wall is seen); args[1] its size in
//    percent (0: 100; 100 is 50 across).
//  * AjarEndRevenant (20462): Doom's revenant whose every missile follows (AjarEndTracer), standing where it is put
//    (speed 0): caged behind a screen, it turns, sees down its slot and fires; with steps it could not take in its
//    cage it would never fire (A_Chase, as the specimen's cyberdemon: spec.zs).

class AjarEndRevenant : Revenant
{
	Default { Speed 0; }
	States
	{
	Missile:                    // Doom's, but its missile is AjarEndTracer (one that always follows)
		SKEL J 0 BRIGHT A_FaceTarget;
		SKEL J 10 BRIGHT A_FaceTarget;
		SKEL K 10 A_EndSkelMissile;
		SKEL K 10 A_FaceTarget;
		Goto See;
	}
	// Doom's A_SkelMissile with AjarEndTracer
	void A_EndSkelMissile()
	{
		if (target == null) return;
		A_FaceTarget();
		AddZ(16);
		Actor missile = SpawnMissile(target, "AjarEndTracer");
		AddZ(-16);
		if (missile != null)
		{
			missile.SetOrigin(missile.Vec3Offset(missile.Vel.X, missile.Vel.Y, 0.), false);
			missile.tracer = target;
		}
	}
}

// The end Revenant's missile: Doom's tracer (its speed, turn, smoke, damage, its first tics made random) that always
// follows. Doom's turns (and smokes) only on its calls of A_Tracer that fall on a tic that is a multiple of 4: with
// its calls 2 tics apart, a missile whose calls fall on even tics turns on every other call, one whose calls fall on
// odd tics never, by the tic it was fired on. This one turns on every other call by its own count of calls (the
// first, the third, ...), whatever the tic: the path of Doom's that follows. Its calls are made on its own tics, so
// in the slow zone (which slows it as any missile) it turns on the same steps of its path as at full speed.
class AjarEndTracer : RevenantTracer
{
	int calls;
	States
	{
	Spawn:
		FATB AB 2 BRIGHT A_EndTracer;
		Loop;
	}
	void A_EndTracer()
	{
		if (calls++ % 2) return;
		// the rest Doom's A_Tracer
		SpawnPuff("BulletPuff", pos, angle, angle, 3);
		Actor smoke = Spawn("RevenantTracerSmoke", Vec3Offset(-Vel.X, -Vel.Y, 0.), ALLOW_REPLACE);
		if (smoke != null)
		{
			smoke.Vel.Z = 1.;
			smoke.tics -= random[Tracer](0, 3);
			if (smoke.tics < 1) smoke.tics = 1;
		}
		A_Tracer2(16.875);
	}
}

// Doom's Cyberdemon that fires on time: whenever it has him in sight and is free to. Doom's skips beats twice over:
// its chance to fire falls with distance (MinMissileChance 160: a random number against the distance), and after
// each volley and each turn it walks movecount steps (random, 0..15) before it may fire again. Here the chance is
// always (MinMissileChance 0) and movecount is cleared before each chase. What it fires, how it aims, its volley of
// three and its pauses stay Doom's (the Missile and Pain states the Cyberdemon's own, copied so that they come back to this
// See; the See state as Doom's, every frame a chase): unslowed a rocket every 24 tics, between volleys 24 as well; slowed (factor 4) one every 96. Speed 0: it is
// caged and stands where it is put (the sight lines of map_end.py are asserted from every place in its cage).
class AjarEndCyber : Cyberdemon
{
	Default { Speed 0; MinMissileChance 0; }
	States
	{
	See:
		CYBR A 3 A_EndChase;
		CYBR ABBCC 3 A_EndChase;
		CYBR D 3 A_EndChase;
		CYBR D 3 A_EndChase;
		Loop;
	Missile:                    // the Cyberdemon's own, copied so that its Goto See comes back to this See
		CYBR E 6 A_FaceTarget;
		CYBR F 12 A_CyberAttack;
		CYBR E 12 A_FaceTarget;
		CYBR F 12 A_CyberAttack;
		CYBR E 12 A_FaceTarget;
		CYBR F 12 A_CyberAttack;
		Goto See;
	Pain:
		CYBR G 10 A_Pain;
		Goto See;
	}
	void A_EndChase()
	{
		movecount = 0;
		A_Chase();
	}
}

class AjarEndDoor : AjarShutter
{
	int user_latcha, user_latchb, user_latchc;     // its latches' tags
	bool unlatched;             // all three were blown at one time: open for good
	int openedAt;               // (the tests) the tic it began to open
	int refusals;               // (the tests) times it was used while shut
	Array<AjarBlast> latches;

	Default { -NOBLOCKMAP Radius 64; Height 128; }

	void FindLatches()
	{
		if (latches.Size()) return;
		let it = ThinkerIterator.Create("AjarBlast");
		AjarBlast b;
		Array<AjarBlast> all;
		while (b = AjarBlast(it.Next())) all.Push(b);
		for (int k = 0; k < 3; k++)
		{
			int tag = k == 0 ? user_latcha : k == 1 ? user_latchb : user_latchc;
			for (int i = 0; i < all.Size(); i++) if (all[i].args[0] == tag) latches.Push(all[i]);
		}
	}
	int Blown()
	{
		FindLatches();
		int n = 0;
		// a latch that set itself again this very tic counts: it was blown at the end of the last, when the watch
		// (AjarBlastWatch, after every actor) blew the third; else the door, ticking before the watch and, by the
		// order of thinkers, after a latch's own tick, misses a third blast made in the last tic of another's time
		for (int i = 0; i < latches.Size(); i++) if (latches[i] && (latches[i].blown || latches[i].setAt == level.maptime + 1)) n++;
		return n;
	}

	override bool Wants()
	{
		if (!unlatched && latches.Size() == 3 && Blown() == 3)
		{
			unlatched = true;
			openedAt = level.maptime;
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the door %d opens at t=%d: its three latches blown", args[0], level.maptime);
		}
		return unlatched;
	}

	override void Tick()
	{
		FindLatches();
		Super.Tick();
	}

	static string Number(int n)
	{
		static const string words[] = { "no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
			"ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty" };
		if (n >= 0 && n <= 20) return words[n];
		if (n > 20 && n < 30) return "twenty-" .. words[n - 20];
		return String.Format("%d", n);
	}
	string Words()
	{
		FindLatches();
		int t = latches.Size() ? latches[0].user_time : 0;
		return String.Format("Three latches hold this door.\nEach lets go for %s seconds after a blast.", Number(int(t / 35. + 0.5)));
	}

	override bool Used(Actor user)
	{
		if (unlatched || !user || !user.player) return false;
		refusals++;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) h.Say(Words());
		else Console.MidPrint(smallfont, Words());
		user.A_StartSound("*usefail", CHAN_VOICE);
		return true;
	}
}

// A latch's letter painted on a wall, or an arrow (args[0]: 0 A, 1 B, 2 C, 3 the arrow; args[1] its size in percent;
// tools/gfx_end.py).
class AjarEndMark : Actor
{
	Default { Radius 8; Height 16; +NOGRAVITY +WALLSPRITE +NOBLOCKMAP +DONTTHRUST +NOTELEPORT +NOINTERACTION }
	States
	{
	Spawn:
		AJEK A -1;           // (AJEK: AJEM is the optics emitter's lamp)
		Stop;
	Marks:                      // only so that these are loaded
		AJEK ABCD -1;
		Stop;
	}
	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		frame = clamp(args[0], 0, 3);
		if (args[1] > 0) A_SetScale(args[1] / 100.);
	}
}
