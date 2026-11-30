// Mirrors (the test map MIR, tools/map_mirror.py), for MAP15.
// MAP=MIR MODE=n tools/smoke.sh: 1 shots at a mirror and the door only a
// mirror shows, 2 a monster only a mirror shows, 3 the lodger and a Pair,
// 4 a mirror in a room of goes (GlassGoesScript, AjarTimeHandler).

// An imp that is drawn only in mirrors. Everything else about it is an imp.
class AjarUnseenImp : DoomImp
{
	Default
	{
		+ONLYVISIBLEINMIRRORS
	}
}

// ajarmap.unseen: args[0], args[1] = half the box's size along x and y.
class AjarUnseen : Actor
{
	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

extend class AjarHandler
{
	// Monsters that only a mirror shows (ajarmap.unseen): those that stand in
	// the marker's box when the level begins, while they are alive and in
	// that box. One that walks out of the room with the mirrors is seen like
	// any other, and unseen again if it goes back. Since 2026-11-19 also one
	// an ambush brings into that box (AmbushTick: MAP15's gallery, RED's).
	Array<Actor> unseenOnes;
	Array<Actor> unseenMarks;

	void UnseenInit()
	{
		let mi = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(mi.Next())) UnseenJoin(a);
	}

	// Is the monster a in a marker's box? Then it is one of the unseen.
	bool UnseenJoin(Actor a)
	{
		if (!a || !a.bIsMonster) return false;
		let marks = ThinkerIterator.Create("AjarUnseen");
		Actor u;
		while (u = Actor(marks.Next()))
			if (abs(a.pos.x - u.pos.x) < u.args[0] && abs(a.pos.y - u.pos.y) < u.args[1])
			{
				a.bOnlyVisibleInMirrors = true;
				unseenOnes.Push(a);
				unseenMarks.Push(u);
				return true;
			}
		return false;
	}

	bool unseenTold;

	void UnseenTick()
	{
		if (level.maptime % 4) return;
		// the first time the player stands in such a room with any of them alive
		let mo = players[consoleplayer].mo;
		for (int i = 0; mo && !unseenTold && i < unseenOnes.Size(); i++)
		{
			Actor a = unseenOnes[i], u = unseenMarks[i];
			if (a && u && a.health > 0 && abs(mo.pos.x - u.pos.x) < u.args[0] && abs(mo.pos.y - u.pos.y) < u.args[1])
			{
				unseenTold = true;
				Say("This room is not as empty as it looks.\nThe glass shows who is here.");
			}
		}
		for (int i = 0; i < unseenOnes.Size(); i++)
		{
			Actor a = unseenOnes[i], u = unseenMarks[i];
			if (!a || !u) continue;
			a.bOnlyVisibleInMirrors = a.health > 0 && abs(a.pos.x - u.pos.x) < u.args[0] && abs(a.pos.y - u.pos.y) < u.args[1];
		}
	}

	override void WorldThingDied(WorldEvent e)
	{
		if (e.Thing) e.Thing.bOnlyVisibleInMirrors = false;
	}

	Actor glassBall;
	bool ballCameBack, lodgerOut, lodgerBack, outAlone, outJoined;
	int impWas, phase, phaseTic;

	void GlassShot(string name, int t) { Console.Printf("AJARTEST shot %s t=%d", name, t); }

	void GlassScript(Actor mo, int t, int mode)
	{
		if (mode == 1)
		{
			mo.player.cheats |= CF_GODMODE;
			let sensor = AjarTarget(OptOne("AjarTarget"));
			let em = AjarEmitter(OptOne("AjarEmitter"));
			AjarDoor d = DoorOf(3);
			// a bullet along the line the beam will take
			if (t == 20) Pose(mo, 200, 157.9, 0, 153);
			if (t == 22) mo.LineAttack(mo.angle, 4096, 0, 10, 'Hitscan', "BulletPuff");
			if (t == 24) Check("bulletComesBackOffMirror", sensor.told != 0);
			// one of Doom's missiles
			if (t == 26)
			{
				Pose(mo, 320, 600, 0, 225);
				glassBall = Actor.Spawn("PlasmaBall", (382, 65, 40));
				glassBall.target = em;
				glassBall.Vel3DFromAngle(25, 153, 0);
			}
			if (glassBall && glassBall.vel.x > 1) ballCameBack = true;
			if (t == 80) Check("plasmaComesBackOffMirror", ballCameBack);
			// the beam
			if (t == 82) { em.Activate(mo); GlassShot("beam_toMirror", t); }
			if (t > 82 && t < 140 && t % 4 == 0)
			{
				Actor beam = OptOne("AjarBeam");
				if (beam) Console.Printf("AJARTEST beam t=%d at (%.0f,%.0f,%.0f)", t, beam.pos.x, beam.pos.y, beam.pos.z);
			}
			if (t == 150) Check("beamOffMirrorOnSensor", sensor.done);
			// the door only the mirror shows
			if (t == 152) { Check("doorUnseen", d && d.bOnlyVisibleInMirrors && !d.bInvisible); Pose(mo, 320, 420, 0, 0); GlassShot("door_direct", t); }
			if (t == 230) { Pose(mo, 330, 300, 0, 180); GlassShot("door_inMirror", t); }
			if (t == 310) { Pose(mo, 470, 420, 0, 0); d.Used(mo); Check("doorTakenByFeel", carried == d); }
			if (t == 312) { Pose(mo, 320, 590, 0, 90); FindFrame(101).Activate(mo); Check("doorHung", !carried && FindFrame(101).door == d); }
			if (t == 314) { Check("onceTakenItIsSeen", !d.bOnlyVisibleInMirrors); Pose(mo, 320, 400, 0, 90); GlassShot("door_hung", t); }
			Forward(mo, t, 390, 40);
			if (t == 435) Check("throughItToItsFarSide", mo.pos.y > 1000 && mo.pos.x < 256);
		}
		if (mode == 2)
		{
			let imp = OptOne("AjarUnseenImp");
			if (t == 20) { Pose(mo, 2300, 192, 0, 180); GlassShot("imp_inMirror", t); Check("impUnseen", imp && imp.bOnlyVisibleInMirrors); }
			if (t == 21) Check("impBlocks", !mo.CheckPosition(imp.pos.xy));
			if (t == 60) { impWas = imp.health; mo.angle = mo.AngleTo(imp); mo.LineAttack(mo.angle, 4096, 0, 10, 'Hitscan', "BulletPuff"); }
			if (t == 62) Check("bulletHitsUnseenImp", imp.health < impWas);
			if (t == 64) { mo.angle = 180; }
			if (t % 35 == 0 && imp) Console.Printf("AJARTEST imp at (%.0f,%.0f) health=%d player=%d", imp.pos.x, imp.pos.y, imp.health, mo.health);
			if (t == 500) Check("unseenImpHurtsPlayer", mo.health < 100);
		}
		if (mode == 3)
		{
			AjarDoor a = LabLeaf(8, 0), b = LabLeaf(8, 1);
			if (t == 40) { Pose(mo, 4256, 192, 0, 90); lodger = AjarLodger(Actor.Spawn("AjarLodger", (4256, 300, 0))); }
			if (!lodger) return;
			if (t % 35 == 0) Console.Printf("AJARTEST lodger pos=(%d,%d) inside=%d phase=%d player=%d", lodger.pos.x, lodger.pos.y, lodger.inside, phase, mo.health);
			if (phase) mo.player.cheats |= CF_GODMODE;
			if (!lodger.inside) lodgerOut = true;
			if (phase == 0 && lodgerOut && lodger.inside)
			{
				// it has been out and gone back: one leaf alone in 111, BLUE in 112
				Check("lodgerComesOutOfEmptyFrame", true);
				a.Used(mo); FindFrame(111).Activate(mo);
				Take(mo, 2); FindFrame(112).Activate(mo);
				Check("leafHungAloneIsShut", a.Shut() && !carried);
				phase = 1; phaseTic = t;
			}
			if (t == 1500 && phase == 0) Check("lodgerComesOutOfEmptyFrame", false);
			if (phase == 1 && !lodger.inside) outAlone = true;
			if (phase == 1 && t == phaseTic + 500)
			{
				Check("leafHungAlonePlugsItsFrame", !outAlone);
				// the twin in place of BLUE: the Pair joined, 111 onto 112
				b.Used(mo); FindFrame(112).Activate(mo);
				Check("pairJoined", !a.Shut() && !b.Shut() && FindFrame(112).door == b);
				Pose(mo, 4256, 192, 0, 0); GlassShot("pair_joined", t);
				phase = 2; phaseTic = t;
			}
			if (phase == 2 && !lodger.inside) outJoined = true;
			if (phase == 2 && t == phaseTic + 500) Check("joinedPairPlugsBothFrames", !outJoined);
		}
	}
}

// MODE=4: a mirror in a room of goes (room 4 of MIR; PLAN.md, "A mirror in a
// room of goes"), for MAP32 room 1's secret, "the glass shows later". The
// ORANGE leaf only the glass shows, the sprung frame (141, ORANGE only) and
// its plate, the cache 96 up with the twin hung in its frame (142), a
// megasphere and the drop back. Four goes and two begin anews.
extend class AjarTimeHandler
{
	const GX = 6000;            // room 4's west wall (tools/map_mirror.py)
	const CACHE_Z = 96;
	const PLATE_OFF = 300;      // the self on the plate steps off at this tic of its go
	AjarDoor ggA, ggB;          // the leaf only the glass shows, its twin in the cache
	int ggStep;
	bool ggParadoxTold;

	bool InCache(Actor a)
	{
		return a && a.pos.x > GX + 400 && a.pos.x < GX + 640 && a.pos.y > 528 && a.pos.y < 790 && abs(a.pos.z - CACHE_Z) < 1;
	}

	int MegaInCache()
	{
		int n = 0;
		let it = ThinkerIterator.Create("Megasphere");
		Actor s;
		while (s = Actor(it.Next())) if (s.pos.x > GX + 400 && s.pos.x < GX + 640 && s.pos.y > 528 && s.pos.y < 790) n++;
		return n;
	}

	bool LeansUnseen(AjarDoor a)
	{
		return a && !a.frame && !a.carried && Near(a, GX + 520, 300) && a.args[3] == 2 && a.bOnlyVisibleInMirrors && !a.bInvisible;
	}

	void GlassGoesScript(PlayerPawn mo)
	{
		int t = testTic++;
		mo.player.cheats |= CF_GODMODE;
		let h = Doors();
		AjarFrame fs = h.FindFrame(141), fc = h.FindFrame(142);
		Line ls = h.FindLine(141), lc = h.FindLine(142);
		AjarPlate p = h.PlateFor(fs);
		if (t == 0)
		{
			let it = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(it.Next())) if (d.IsPair() && d.args[1] == 9) { if (d.args[2]) ggB = d; else ggA = d; }
		}
		AjarDoor a = ggA, b = ggB;
		if (!a || !b || !fs || !fc || !p) { if (t == 3) Check("labThere4", false); return; }
		int g = goes ? takes.Size() : 0, o = ot;
		if (t % 35 == 0) Console.Printf("AJARTEST t=%d pos=(%d,%d,%d) goes=%d go=%d ot=%d at=%d selves=%d carried=%s plate=%d leaf=%s%s unseen=%d inv=%d mega=%d health=%d step=%d",
			t, mo.pos.x, mo.pos.y, mo.pos.z, goes, g, o, at, GhostsHere(), h.carried ? h.carried.Label() : "-", p.pressed,
			a.frame ? "hung" : a.carried ? "carried" : "leans", a.Shut() ? "(shut)" : "", a.bOnlyVisibleInMirrors, a.bInvisible, MegaInCache(), mo.health, ggStep);
		if (paradox && !ggParadoxTold) { ggParadoxTold = true; Check("noParadox4", false); }
		if (t == 2) Go(mo, GX + 420, 100, 0, 90);          // into the hall: the room of goes begins

		// --- the first go, then forgotten: the leaf as the room shows it; hung with no plate held ---
		if (ggStep == 0 && g == 1)
		{
			if (o == 3)
			{
				Check("goesBegun4", phase == LIVE && at == 0 && !p.pressed && !fs.door && fc.door == b);
				Check("leafLeansUnseen4", LeansUnseen(a) && a.IsPair());
				Check("twinHangsShutInCache4", b.frame == fc && b.Shut() && b.bInvisible && !b.args[0]);
				AjarDoor green = Door32(3);         // room 1's GREEN, a plain door only the glass shows
				Check("leafAsAnUnseenDoor4", green && green.bOnlyVisibleInMirrors && a.bSolid == green.bSolid && a.bShootable == green.bShootable
					&& a.bInvisible == green.bInvisible && a.bOnlyVisibleInMirrors == green.bOnlyVisibleInMirrors && !a.bSolid && !a.bShootable);
				Go(mo, GX + 420, 300, 0, 0);
			}
			if (o == 4)
			{
				FLineTraceData ld;
				mo.LineTrace(0, 400, 0, 0, 32, data: ld);
				Check("leafStopsNoShotNoWalker4", ld.HitType == TRACE_HitWall && ld.HitLocation.x > GX + 600 && mo.CheckPosition(a.pos.xy));
			}
			if (o == 6) { Go(mo, GX + 470, 300, 0, 0); a.Used(mo); }
			if (o == 7) Check("unseenLeafTaken4", h.carried == a && a.carried && a.bInvisible && a.args[3] == 0);
			if (o == 8) { Go(mo, GX + 192, 462, 0, 90); fs.Activate(mo); }
			if (o == 10)
			{
				Console.Printf("AJARTEST info no plate: leaf frame=%d carried=%d args0=%d twin args0=%d inv=%d l141=%x l142=%x",
					a.frame ? a.frame.args[0] : 0, a.carried, a.args[0], b.args[0], a.bInvisible, ls.flags, lc.flags);
				Check("hungInShutFrame4", a.frame == fs && !h.carried && a.args[0] == 142 && b.args[0] == 141 && a.bInvisible
					&& (ls.flags & Line.ML_BLOCKING) && (ls.flags & Line.ML_BLOCKSIGHT) && (lc.flags & Line.ML_BLOCKING) && (lc.flags & Line.ML_BLOCKSIGHT));
			}
			if (o > 10 && o <= 30) Walk(mo, (0, 8));
			if (o == 32) Check("shutWithoutThePlate4", mo.pos.y < 528 && mo.pos.y > 400 && mo.pos.z < 1);
			if (o == 33) Go(mo, GX + 192, 200, 0, 90);
			if (o == 36) Check("opensWithThePlate4", p.pressed && !(ls.flags & Line.ML_BLOCKING) && !(lc.flags & Line.ML_BLOCKING) && !a.bInvisible && !a.bOnlyVisibleInMirrors);
			if (o == 38) Go(mo, GX + 96, -300, 0, 90);     // into the box: the next go
		}
		if (ggStep == 0 && g == 2)
		{
			if (o == 1)
			{
				Console.Printf("AJARTEST info next go: leaf frame=%d carried=%d at=(%d,%d) args3=%d mirrorsOnly=%d inv=%d",
					a.frame ? a.frame.args[0] : 0, a.carried, a.pos.x, a.pos.y, a.args[3], a.bOnlyVisibleInMirrors, a.bInvisible);
				Check("leafLeansAgainNextGo4", !a.frame && !a.carried && Near(a, GX + 520, 300) && !fs.door && b.frame == fc && b.Shut() && at == 1);
				Check("leafUnseenAgainNextGo4", LeansUnseen(a));
			}
			if (o == 2)
			{
				AjarAnew w = AjarAnew(ThinkerIterator.Create("AjarAnew").Next());
				if (w) w.Used(mo);
				ggStep = 1;
			}
		}

		// --- go 1: on the plate, out by the time door ---
		if (ggStep == 1 && g == 1)
		{
			if (o == 1) Check("forgottenAtOnce4", !GhostsHere() && takes.Size() == 1 && at == 1 && LeansUnseen(a) && b.frame == fc && b.Shut() && !fs.door && !h.carried);
			if (o == 3) Go(mo, GX + 96, -260, 0, 90);
			if (o > 3 && o <= 14) Walk(mo, (0, 8));
			if (o == 16) { Check("outOfTheBox4", at == 0 && InHall(mo)); Go(mo, GX + 192, 200, 0, 0); }
			if (o == PLATE_OFF) Go(mo, GX + 96, 40, 0, 270);
			if (o > PLATE_OFF && o < PLATE_OFF + 25) Walk(mo, (0, -8));
		}
		// --- go 2: the earlier self holds the plate; the leaf by the glass, hung, through, the cache, the drop ---
		if (ggStep == 1 && g == 2)
		{
			if (o == 1) { Check("secondGoInTheBox4", at == 1 && InBox(mo) && GhostsHere() == 1); Go(mo, GX + 30, -300, 0, 0); }
			if (o == 18) Go(mo, GX + 96, -260, 0, 90);
			if (o > 18 && o <= 29) Walk(mo, (0, 8));
			if (o == 32)
			{
				Go(mo, GX + 420, 260, 0, 180);
				Console.Printf("AJARTEST shot mirror_go2 t=%d maptime=%d", t, level.maptime);
			}
			if (o == 40)
			{
				AjarGhost e = ghosts.Size() ? ghosts[0] : null;
				Check("earlierSelfOnThePlate4", at == 0 && p.pressed && e && (e.pos.xy - p.pos.xy).Length() < 4 && LeansUnseen(a));
			}
			if (o == 100) { Go(mo, GX + 470, 300, 0, 0); a.Used(mo); }
			if (o == 101) Check("unseenLeafTakenGo2_4", h.carried == a && a.args[3] == 0);
			if (o == 102) { Go(mo, GX + 192, 462, 0, 90); fs.Activate(mo); }
			if (o == 103)
				Check("pairJoinedAndHeld4", a.frame == fs && a.args[0] == 142 && b.args[0] == 141 && p.pressed && !(ls.flags & Line.ML_BLOCKING)
					&& !(lc.flags & Line.ML_BLOCKING) && !a.bInvisible && !a.bOnlyVisibleInMirrors && !b.Shut());
			if (o > 103 && o <= 116) Walk(mo, (0, 8));
			if (o == 124)
			{
				Console.Printf("AJARTEST info through: pos=(%.1f,%.1f,%.1f) health=%d armor=%d mega=%d", mo.pos.x, mo.pos.y, mo.pos.z, mo.health, mo.CountInv("BasicArmor"), MegaInCache());
				Check("throughIntoTheCache4", InCache(mo) && at == 0 && goes && takes.Size() == 2);
				Check("megasphereTaken4", mo.health >= 200 && !MegaInCache());
			}
			if (o == 126) Go(mo, GX + 440, 600, CACHE_Z, 270);
			if (o == PLATE_OFF + 6)
				Check("shutWithMeInTheCache4", !p.pressed && (ls.flags & Line.ML_BLOCKING) && (lc.flags & Line.ML_BLOCKING) && a.bInvisible && a.frame == fs
					&& InCache(mo) && mo.TestMobjLocation() && mo.health > 0);
			if (o == 330) Go(mo, GX + 528, 580, CACHE_Z, 270);
			if (o > 330 && o <= 345) Walk(mo, (0, -8));
			if (o == 360) Check("dropBackIntoTheHall4", mo.pos.y < 512 && mo.pos.z < 1 && InHall(mo) && at == 0 && goes && takes.Size() == 2 && mo.health > 0);
			if (o > 361 && o <= 380) Walk(mo, (0, 8));
			if (o == 382) Check("dropCannotBeClimbed4", mo.pos.y < 512 && mo.pos.y > 400 && mo.pos.z < 1);
			if (o == 385) Go(mo, GX + 96, 40, 0, 270);
			if (o > 385 && o < 410) Walk(mo, (0, -8));
		}
		// --- go 3: the second self takes the unseen leaf and hangs it again; this one in the cache's doorway ---
		if (ggStep == 1 && g == 3)
		{
			if (o == 1)
			{
				Console.Printf("AJARTEST info go 3: megaspheres in the cache=%d", MegaInCache());
				Check("megasphereNotBackNextGo4", !MegaInCache());
				Check("twoSelves4", GhostsHere() == 2);
				Go(mo, GX + 160, -360, 0, 90);
			}
			if (o == 99) Check("leafUnseenUntilTaken4", LeansUnseen(a) && !fs.door);
			if (o == 102)
			{
				int ai = dDoor.Find(a);
				Check("earlierSelfTakesTheUnseenLeaf4", a.carried && !h.carried && a.bInvisible && ai < dHold.Size() && dHold[ai] == 1 && a.args[3] == 0
					&& logs.Size() > 1 && !logs[1].broken.Size());
			}
			if (o == 104)
				Check("earlierSelfHangsItAgain4", a.frame == fs && a.args[0] == 142 && p.pressed && !(ls.flags & Line.ML_BLOCKING) && !a.bInvisible
					&& !a.bOnlyVisibleInMirrors && !logs[1].broken.Size());
			if (o == 290) Go(mo, GX + 512, 774, CACHE_Z, 270);     // in the cache's doorway, 10 short of its line
			if (o == PLATE_OFF - 2) Check("inTheDoorwayOpen4", !(lc.flags & Line.ML_BLOCKING) && abs(mo.pos.y - 774) < 1);
			if (o == PLATE_OFF + 6)
			{
				Console.Printf("AJARTEST info doorway: pos=(%.1f,%.1f,%.1f) l142=%x", mo.pos.x, mo.pos.y, mo.pos.z, lc.flags);
				Check("clearOfTheCacheDoorway4", (lc.flags & Line.ML_BLOCKING) && abs(mo.pos.y - 758) < 2 && InCache(mo) && mo.TestMobjLocation() && mo.health > 0);
			}
			if (o == 420) Go(mo, GX + 528, 580, CACHE_Z, 270);
			if (o > 420 && o <= 435) Walk(mo, (0, -8));
			if (o == 450) Check("dropBackGo3_4", mo.pos.y < 512 && mo.pos.z < 1 && InHall(mo) && at == 0 && !GhostsHere());
			if (o == 455) Go(mo, GX + 96, 40, 0, 270);
			if (o > 455 && o < 480) Walk(mo, (0, -8));
		}
		// --- go 4: begin anew; then as at the first entry ---
		if (ggStep == 1 && g == 4 && o == 2)
		{
			Console.Printf("AJARTEST info go 4: megaspheres in the cache=%d", MegaInCache());
			AjarAnew w = AjarAnew(ThinkerIterator.Create("AjarAnew").Next());
			if (w) w.Used(mo);
			ggStep = 2;
		}
		if (ggStep == 2 && g == 1 && o == 2)
		{
			Console.Printf("AJARTEST info after begin anew: megaspheres in the cache=%d", MegaInCache());
			Check("forgottenAtTheEnd4", !GhostsHere() && takes.Size() == 1 && at == 1 && LeansUnseen(a) && b.frame == fc && b.Shut() && b.bInvisible
				&& !fs.door && !h.carried && (ls.flags & Line.ML_BLOCKING));
			Check("megasphereNotBackAfterAnew4", !MegaInCache());
			Check("noParadox4", !paradoxes);
			ggStep = 3;
		}
	}
}
