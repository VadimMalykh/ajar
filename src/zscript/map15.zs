// MAP15 "On Reflection" (tools/map_institute5.py): the walkthrough for
// MAP=MAP15 tools/smoke.sh: the target only the glass shows, RED in 103 and
// a leaf in 101, its twin in the darkroom, the emitter (sensor B), RED's
// ambush unseen in the gallery and the leaf's seen in the hall; PINK, the
// door only the glass shows, and its far side; BLUE and through it to the
// periscope room, the twin in 104, the emitter (sensor C); keys 1 and 2,
// VIOLET and the night room.
// MAP=MAP15 MODE=3 tools/smoke.sh: the secret way out. RED in 103, PINK in
// 101, the emitter: the beam goes into PINK and out of its far side onto
// sensor D, which opens the steel door north of the periscope room. BLUE in
// 102, PINK down and carried through BLUE and that door, hung in the brass
// frame: the secret way out, the plain one untouched; out by it to MAP32.
// (2026-12-11) The night room's brass frame takes any door (plain brass), and
// VIOLET's far side is behind a pane of glass in the room's west mouth: MODE 1
// hangs BLUE in the brass frame (no way out) and swaps VIOLET in for it (the
// way out). MAP=MAP15 MODE=4 tools/smoke.sh: the pane (OnReflectionPane below).
extend class AjarHandler
{
	AjarTarget TargetTagged(int tag)
	{
		let ti = ThinkerIterator.Create("AjarTarget");
		AjarTarget x;
		while (x = AjarTarget(ti.Next())) if (x.args[0] == tag) return x;
		return null;
	}

	void OnReflectionScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE;
		AjarDoor a = LabLeaf(8, 0), b = LabLeaf(8, 1), pink = DoorOf(6);
		AjarTarget shot = TargetTagged(1), sensorB = TargetTagged(2), sensorC = TargetTagged(3);
		bool violet = carried && carried.args[1] == 5;
		// the target on the hall's north wall, which only the mirror shows
		if (t == 10) Check("allShut", !RoomOpen(311) && !RoomOpen(312) && !RoomOpen(313));
		if (t == 12) Check("targetUnseen", shot.bOnlyVisibleInMirrors);
		if (t == 20) Pose(mo, 240, 560, 0, 90);
		if (t == 24) mo.LineAttack(mo.angle, 4096, 0, 10, 'Hitscan', "BulletPuff");
		if (t == 26) Check("targetInTheGlassShot", shot.done && !shot.bOnlyVisibleInMirrors);
		if (t == 60) Check("galleryOpen", RoomOpen(311));
		if (t == 64) Pose(mo, 128, 600, 0, 90);
		Forward(mo, t, 64, 34);
		if (t == 100) Check("inGallery", InBox(mo, -448, 816, 704, 1264));
		// RED in 103, a leaf in 101, its twin in the darkroom, the emitter
		// (each carried for a few tics, long enough to set off its ambush: AmbushTick looks every 5)
		if (t == 102) { Take(mo, 1); Pose(mo, 384, 590, 0, 90); }
		if (t == 108) { FindFrame(103).Activate(mo); Check("redHung", !carried && FindFrame(103).door != null); }
		if (t == 109) { a.Used(mo); Pose(mo, 60, 320, 0, 180); }
		if (t == 115) FindFrame(101).Activate(mo);
		if (t == 116) { b.Used(mo); Pose(mo, -650, 128, 0, 180); FindFrame(106).Activate(mo); Check("pairJoined", !carried && !a.Shut() && !b.Shut()); }
		if (t == 118) { Press(721, mo); Pose(mo, 600, 60, 0, 90); }
		if (t > 118 && t < 330 && t % 10 == 0)
		{
			Actor beam = OptOne("AjarBeam");
			if (beam) Console.Printf("AJARTEST beam t=%d at (%.0f,%.0f,%.0f)", t, beam.pos.x, beam.pos.y, beam.pos.z);
		}
		if (t == 330) Check("beamOnSensorB", sensorB.done && !sensorC.done);
		if (t == 360) Check("firstCellOpen", RoomOpen(312) && !RoomOpen(313) && !RoomOpen(314));
		// RED's ambush came into the gallery: unseen; the leaf's into the hall: seen
		if (t == 361) Check("redAmbushUnseen", ambushHid[11] > 0 && !ambushShown[11]);
		if (t == 361) Check("leafAmbushSeen", ambushShown[18] > 0 && !ambushHid[18]);
		// the door only the glass shows, and where it leads
		if (t == 362) { Check("pinkUnseen", pink.bOnlyVisibleInMirrors && !pink.bInvisible); Pose(mo, 600, 900, 0, 270); pink.Used(mo); Check("pinkTakenByFeel", carried == pink); }
		if (t == 364) { Pose(mo, 320, 870, 0, 270); FindFrame(105).Activate(mo); Check("pinkHung", !carried && FindFrame(105).door == pink); }
		Forward(mo, t, 364, 20);
		if (t == 390) Check("inTheSecretRoom", InBox(mo, 1536, 900, 1856, 1156));
		// key 1 and BLUE out of the first cell; through BLUE to the periscope room
		if (t == 392) Pose(mo, -340, 1790, 0, 270);
		Forward(mo, t, 392, 7);
		if (t == 402) Check("key1", Has(mo, 1));
		if (t == 404) { Take(mo, 2); Pose(mo, 708, 320, 0, 0); FindFrame(102).Activate(mo); Check("blueHung", !carried && FindFrame(102).door != null); }
		if (t == 406) Pose(mo, 650, 320, 0, 0);
		Forward(mo, t, 406, 24);
		if (t == 434) Check("inThePeriscopeRoom", InBox(mo, 1536, 0, 2176, 640));
		// the twin out of the darkroom and into 104
		if (t == 436) { Pose(mo, -650, 128, 0, 180); FindFrame(106).Activate(mo); Check("twinTakenDown", carried == b); }
		if (t == 438) { Pose(mo, 1590, 576, 0, 180); FindFrame(104).Activate(mo); Check("twinIn104", !carried && !a.Shut() && !b.Shut()); }
		if (t == 440) { Press(721, mo); Pose(mo, 1800, 200, 0, 90); }
		if (t > 440 && t < 700 && t % 10 == 0)
		{
			Actor beam = OptOne("AjarBeam");
			if (beam) Console.Printf("AJARTEST beam t=%d at (%.0f,%.0f,%.0f)", t, beam.pos.x, beam.pos.y, beam.pos.z);
		}
		if (t == 700) Check("beamOnSensorC", sensorC.done);
		if (t == 730) Check("secondCellOpen", RoomOpen(313));
		// sensor C's ambushes come when the walker is back in the room: the
		// periscope room's (it stands there) seen, the gallery's unseen
		if (t == 731) Check("lateAmbushWaits", !ambushHid[23]);
		if (t == 790) Check("periAmbushSeen", ambushShown[23] > 0 && !ambushHid[23]);
		if (t == 791) Pose(mo, 128, 900, 0, 90);
		if (t == 850) Check("galleryAmbushUnseen", ambushHid[23] > 0);
		int u = t - 120;
		// key 2, VIOLET
		if (u == 732) Pose(mo, 840, 1790, 0, 270);
		Forward(mo, u, 732, 7);
		if (u == 742) Check("key2", Has(mo, 2));
		if (u == 744) { Take(mo, 5); Check("tookViolet", carried && carried.args[1] == 5); }
		// the door with locks 1 and 2, and the night room
		if (u == 746) { Pose(mo, 730, 128, 0, 0); FindLine(301).Activate(mo, 0, SPAC_Use); }
		if (u == 786) Check("locks1And2Open", RoomOpen(301));
		Forward(mo, u, 786, 16);
		if (u == 804) Check("pastTheLocks", mo.pos.x > 784 && violet);
		// the brass frame takes any door (2026-12-11): BLUE (swapped by script, from afar, for VIOLET in 102) hangs there
		// and is no way out; VIOLET (taken back the same way) swapped in for it is. Five tics between two uses
		if (u == 807) { Pose(mo, 1066, -64, 0, 0); FindFrame(102).Activate(mo); }
		if (u == 808) Check("blueFetchedForTheBrassFrame", carried && carried.args[1] == 2 && FindFrame(102).door && FindFrame(102).door.args[1] == 5);
		if (u == 812) FindFrame(190).Activate(mo);
		if (u == 813) Check("brassFrameTakesBlueNoWayOut", !carried && FindFrame(190).door && FindFrame(190).door.args[1] == 2 && !wayOutBuilt && !secretOutBuilt);
		if (u == 817) FindFrame(102).Activate(mo);
		if (u == 818) Check("violetFetchedBack", violet && !FindFrame(102).door);
		if (u == 822) FindFrame(190).Activate(mo);
		if (u == 823) Check("wayOutBuilt", wayOutBuilt && !secretOutBuilt && carried && carried.args[1] == 2 && FindFrame(190).door && FindFrame(190).door.args[1] == 5);
		Forward(mo, u, 826, 12);
	}

	// MAP=MAP15 MODE=4 tools/smoke.sh (2026-12-11; PLAN.md, "The way out's brass frame with a pane: MAP15 and MAP24"):
	// the pane of glass in the night room's west mouth (x 784, y -96..-32; VIOLET's far side's portal 16 behind it).
	// VIOLET hung in 103: through it into the recess behind the pane; walked at straight and aslant, and run at from
	// the hall through VIOLET, nobody passes; the brass frame is seen through it; a bullet and a rocket do not pass;
	// back through VIOLET. A demon and VIOLET: whether a monster after the player comes through VIOLET into the recess
	// behind him, what it does there, whether he gets out past it, and a demon pushed into VIOLET alone; whether it is
	// ever in the room. Then the views (tools/smoke_MAP15_4.cfg: a shot 20 tics into each 40 from 1040).
	// Every monster of the level is taken away at every tic (the demon and the zombie are the test's own).
	double orPaneMax, orPuffX, orRocketX;
	Actor orDemon, orZombie, orRocket;
	int orZombie0, orIn, orRoom, orMelee, orBack;
	string orPuff;
	bool OrKeep(Actor a) { return a == orDemon || a == orZombie; }
	void OrClear()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
			if (a.bIsMonster && a.health > 0 && !OrKeep(a)) { a.ClearCounters(); a.Destroy(); }
	}
	bool OrInRecess(Actor a) { return a && a.pos.x > 700 && a.pos.x < 784 && abs(a.pos.y + 64) < 64; }
	bool OrInRoom(Actor a) { return a && InBox(a, 784, -192, 1104, 64); }
	bool OrInHall(Actor a) { return a && InBox(a, 0, 0, 768, 640); }
	void OrCheck(string what, bool ok, string info) { Check(what, ok); Console.Printf("AJARTEST info %s: %s", what, info); }
	string OrAt(Actor a) { return a ? String.Format("%s at (%.1f,%.1f,%.1f)", a.GetClassName(), a.pos.x, a.pos.y, a.pos.z) : "none"; }
	void OrTrack(Actor mo) { if (mo.pos.x > 600 && mo.pos.x < 900 && abs(mo.pos.y + 64) < 128) orPaneMax = max(orPaneMax, mo.pos.x); }
	string OrPaneSaid() { return String.Format("the furthest east behind the pane 784 %+.1f", orPaneMax - 784); }
	void OrDemonTick(Actor mo, int t, string phase)
	{
		if (!orDemon) return;
		if (OrInRecess(orDemon)) orIn++;
		if (OrInRoom(orDemon)) orRoom++;
		if (orDemon.InStateSequence(orDemon.CurState, orDemon.ResolveState("Melee"))) orMelee++;
		if (t % 30 == 0)
			Console.Printf("AJARTEST info %s t=%d: the demon %s, health %d, target %s, %.0f from the player (%s); in the recess %d tics, in the room %d, in its melee %d",
				phase, t, OrAt(orDemon), orDemon.health, orDemon.target == mo ? "the player" : "other", orDemon.Distance2D(mo), OrAt(mo), orIn, orRoom, orMelee);
	}
	void OrPushDemon(Actor mo)
	{
		if (!orDemon) { orDemon = Actor.Spawn("Demon", (384, 600, 0)); }
		orDemon.SetOrigin((384, 600, 0), false);
		orDemon.angle = 90;
		orDemon.target = mo;
		orDemon.vel = (0, 12, 0);
		orIn = orRoom = orMelee = 0;
	}

	void OnReflectionPane(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE;
		OrClear();
		AjarDoor violet = DoorOf(5), blue = DoorOf(2);
		AjarFrame brass = FindFrame(190), f103 = FindFrame(103);
		if (t == 2) { Check("brassFrameEmpty", brass && !brass.door && !wayOutBuilt); Take(mo, 5); }
		if (t == 4) { Pose(mo, 384, 590, 0, 90); f103.Activate(mo); Check("violetHungIn103", !carried && f103.door == violet); }
		// through VIOLET: the recess behind the pane, and a walk straight on at the pane stops there
		if (t == 6) { Pose(mo, 384, 540, 0, 90); orPaneMax = -99999; }
		Forward(mo, t, 6, 40);
		if (t > 6 && t < 160) OrTrack(mo);
		if (t == 50) OrCheck("throughVioletIntoTheRecessBehindThePane", OrInRecess(mo) && orPaneMax < 784, OrAt(mo) .. "; " .. OrPaneSaid());
		if (t == 52) mo.angle = 30;
		Forward(mo, t, 52, 30);
		if (t == 84) OrCheck("thePaneStopsAWalkAslant", OrInRecess(mo) && orPaneMax < 784, OrAt(mo) .. "; " .. OrPaneSaid());
		// a run from the hall, through VIOLET, at the pane
		if (t == 86) Pose(mo, 384, 400, 0, 90);
		if (t > 86 && t <= 116) mo.vel.xy = (cos(mo.angle), sin(mo.angle)) * 16;
		if (t == 118) OrCheck("thePaneStopsARun", OrInRecess(mo) && orPaneMax < 784, OrAt(mo) .. "; " .. OrPaneSaid());
		// what is seen through it, and what a shot does: a zombie 200 into the room, a bullet and a rocket at it
		if (t == 120)
		{
			bool fr = brass && mo.CheckSight(brass, SF_IGNOREVISIBILITY);
			OrCheck("theBrassFrameIsSeenThroughThePane", fr, OrAt(mo) .. String.Format("; the brass frame at (%.0f,%.0f)", brass.pos.x, brass.pos.y));
			orZombie = Actor.Spawn("ZombieMan", (984, mo.pos.y, 0));
			orZombie.angle = 180;
			orZombie0 = orZombie.health;
			mo.angle = 0; mo.pitch = 0;
			Actor puff = mo.LineAttack(0, 1024, 0, 50, 'Hitscan', "BulletPuff", LAF_NORANDOMPUFFZ);
			orPuff = puff ? OrAt(puff) : "none (it hit nothing, or the zombie)";
			orPuffX = puff ? puff.pos.x : 99999;
		}
		if (t == 122) OrCheck("aShotDoesNotPassThePane", orZombie && orZombie.health == orZombie0 && orPuffX < 785, String.Format("the zombie %s, health %d of %d; the bullet's puff %s", OrAt(orZombie), orZombie ? orZombie.health : 0, orZombie0, orPuff));
		if (t == 124) { orRocket = mo.SpawnPlayerMissile("Rocket", 0); orRocketX = -99999; }
		if (t > 124 && t < 160 && orRocket) orRocketX = max(orRocketX, orRocket.pos.x);
		if (t == 160)
		{
			OrCheck("aRocketDoesNotPassThePane", orZombie && orZombie.health == orZombie0 && orRocketX < 785, String.Format("the zombie %s, health %d of %d; %s", OrAt(orZombie), orZombie ? orZombie.health : 0, orZombie0,
				orRocketX < -9999 ? "the rocket burst at once, at the pane (SpawnPlayerMissile gave none back: it hit the glass on its first move)" : String.Format("the rocket got as far east as %.1f", orRocketX)));
			if (orZombie) { orZombie.ClearCounters(); orZombie.Destroy(); }
		}
		// back through VIOLET, turned round
		if (t == 162) mo.angle = 180;
		Forward(mo, t, 162, 30);
		if (t == 196) OrCheck("backThroughVioletIntoTheHall", OrInHall(mo) && !OrInRecess(mo), OrAt(mo));
		// a demon and VIOLET in 103. (a) The demon in the hall after the player, who walks through VIOLET into the recess
		// (AjarSense: a monster after the player makes for the door he went through); then the player walks back out
		if (t == 200) { Pose(mo, 384, 400, 0, 90); orDemon = Actor.Spawn("Demon", (230, 260, 0)); orDemon.angle = 60; orDemon.target = mo; orDemon.SetState(orDemon.SeeState); orIn = orRoom = orMelee = 0; }
		Forward(mo, t, 210, 40);
		if (t > 200 && t <= 510) OrDemonTick(mo, t, "(a) after him, he in the recess");
		if (t == 252) OrCheck("throughVioletWithADemonAfterHim", OrInRecess(mo), OrAt(mo));
		if (t == 510)
		{
			OrCheck("aDemonAfterHimNeverInTheNightRoom", orRoom == 0 && !OrInRoom(mo), String.Format("%d tics in the recess, %d in the room; the player %s", orIn, orRoom, OrAt(mo)));
			Console.Printf("AJARTEST info (a) the demon after him came through VIOLET into the recess: %s (%d tics there, %d in its melee); now %s", orIn > 0 ? "yes" : "no", orIn, orMelee, OrAt(orDemon));
		}
		if (t == 512) mo.angle = 180;
		Forward(mo, t, 512, 30);
		if (t > 512 && t <= 690) OrDemonTick(mo, t, "(a) he walks back out");
		if (t == 546) OrCheck("backOutThroughVioletPastTheDemon", OrInHall(mo), OrAt(mo) .. "; the demon " .. OrAt(orDemon));
		if (t == 690) OrCheck("aDemonAfterHimStillNeverInTheNightRoom", orRoom == 0, String.Format("in the room %d tics; the demon now %s", orRoom, OrAt(orDemon)));
		// (b) the player in the hall, the demon pushed into VIOLET in 103 alone (as if it had come through on its own way)
		if (t == 700) { Pose(mo, 384, 200, 0, 90); OrPushDemon(mo); }
		if (t > 700 && t <= 716 && orDemon && !OrInRecess(orDemon)) orDemon.vel.xy = (0, 12);
		if (t > 700 && t <= 900) OrDemonTick(mo, t, "(b) pushed in, the player in the hall");
		if (t == 901)
		{
			OrCheck("aDemonPushedThroughVioletNeverInTheNightRoom", orRoom == 0, String.Format("%d tics in the recess, %d in the room; now %s", orIn, orRoom, OrAt(orDemon)));
			Console.Printf("AJARTEST info (b) the demon pushed into VIOLET came out in the recess: %s (%d tics there); at the end %s", orIn > 0 ? "yes" : "no", orIn, OrInHall(orDemon) ? "back in the hall" : OrInRecess(orDemon) ? "still in the recess" : "elsewhere: " .. OrAt(orDemon));
		}
		// (c) the demon still in the recess, the player walks at VIOLET in 103: what he meets
		if (t == 902) { Pose(mo, 384, 540, 0, 90); orMelee = 0; }
		Forward(mo, t, 902, 40);
		if (t > 902 && t <= 990) OrDemonTick(mo, t, "(c) he walks into VIOLET, the demon in the recess");
		if (t == 990)
		{
			OrCheck("aDemonInTheRecessNeverInTheNightRoom", orRoom == 0 && !OrInRoom(mo), String.Format("the demon %s; the player %s", OrAt(orDemon), OrAt(mo)));
			Console.Printf("AJARTEST info (c) the player walking into VIOLET with the demon in the recess: he is %s; the demon %s, %d tics in its melee", OrInRecess(mo) ? "in the recess" : OrInHall(mo) ? "still in the hall" : "elsewhere", OrAt(orDemon), orMelee);
			if (orDemon) { orDemon.ClearCounters(); orDemon.Destroy(); }
		}
		// the views (40 tics each from 1040; the shot 20 tics in)
		if (t == 1000) { Pose(mo, 384, 590, 0, 90); f103.Activate(mo); }
		if (t == 1002) Check("violetTakenDownFrom103", carried == violet && !f103.door);
		if (t == 1040) Console.Printf("AJARTEST view 0: the night room from its door, looking west: the pane in the west mouth, VIOLET's far side behind it");
		if (t >= 1040 && t < 1080) { Pose(mo, 944, 56, 0, 215); mo.pitch = 0; }
		if (t == 1080) Console.Printf("AJARTEST view 1: close in front of the pane, looking west: VIOLET's far side behind it, shut");
		if (t >= 1080 && t < 1120) { Pose(mo, 830, -64, 0, 180); mo.pitch = 0; }
		if (t == 1120) Console.Printf("AJARTEST view 2: from the west end, the plain brass frame, empty");
		if (t >= 1120 && t < 1160) Pose(mo, 830, -64, 0, 0);
		if (t == 1156) { Pose(mo, 384, 590, 0, 90); f103.Activate(mo); }
		if (t == 1160) Console.Printf("AJARTEST view 3: from the recess behind the pane (VIOLET in 103): the room through the glass");
		if (t >= 1160 && t < 1200) Pose(mo, 778, -64, 0, 0);
		if (t == 1196) Take(mo, 2);
		if (t == 1198) { brass.Activate(mo); Check("viewBlueInTheBrassFrame", brass.door == blue && !carried && !wayOutBuilt); }
		if (t == 1200) Console.Printf("AJARTEST view 4: BLUE hung in the brass frame: no way out");
		if (t >= 1200 && t < 1240) Pose(mo, 860, -64, 0, 0);
		if (t == 1234) { Pose(mo, 384, 590, 0, 90); f103.Activate(mo); }
		if (t == 1238) { brass.Activate(mo); Check("viewVioletSwappedInTheWayOut", brass.door == violet && carried == blue && wayOutBuilt); }
		if (t == 1240) Console.Printf("AJARTEST view 5: VIOLET swapped in: the way out made, looking east into it");
		if (t >= 1240 && t < 1280) Pose(mo, 860, -64, 0, 0);
		if (t == 1280) Console.Printf("AJARTEST view 6: the way out made, from the door, looking east: VIOLET in the plain brass frame");
		if (t >= 1280 && t < 1320) { Pose(mo, 944, 56, 0, 323); mo.pitch = 0; }
		if (t == 1320) Console.Printf("AJARTEST view 7: the way out made, close in front of the pane, looking west");
		if (t >= 1320 && t < 1360) { Pose(mo, 830, -64, 0, 180); mo.pitch = 0; }
		if (t == 1360) Console.Printf("AJARTEST onReflectionPaneDone=1 checks=%d failed=%d", checkCount, checkFails);
	}

	// MAP=MAP15 MODE=3 tools/smoke.sh: the secret way out (see the top).
	void OnReflectionSecret(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE;
		AjarDoor pink = DoorOf(6);
		AjarTarget sensorB = TargetTagged(2), sensorC = TargetTagged(3), sensorD = TargetTagged(4);
		if (t == 10) Check("secretShut", !RoomOpen(314) && sensorD && sensorD.args[1] && !sensorD.done);
		// RED in 103, PINK in 101, the emitter
		if (t == 12) { Take(mo, 1); Pose(mo, 384, 590, 0, 90); FindFrame(103).Activate(mo); Check("redHung", !carried && FindFrame(103).door != null); }
		if (t == 14) { Take(mo, 6); Pose(mo, 60, 320, 0, 180); FindFrame(101).Activate(mo); Check("pinkIn101", !carried && FindFrame(101).door == pink); }
		if (t == 15)
		{
			// the lab and the hall are fought through first: nothing stands in the beam's way
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
				if (a.bIsMonster && a.health > 0 && (InBox(a, -448, 1440, 1216, 1696) || InBox(a, 0, 0, 768, 640))) a.DamageMobj(null, null, a.health, 'None');
		}
		if (t == 16) { Press(721, mo); Pose(mo, 600, 60, 0, 90); }
		if (t > 16 && t < 250 && t % 10 == 0)
		{
			Actor beam = OptOne("AjarBeam");
			if (beam) Console.Printf("AJARTEST beam t=%d at (%.0f,%.0f,%.0f)", t, beam.pos.x, beam.pos.y, beam.pos.z);
		}
		if (t == 250) Check("beamOnSensorD", sensorD.done && !sensorB.done && !sensorC.done);
		if (t == 280) Check("secretDoorOpen", RoomOpen(314) && !RoomOpen(312) && !RoomOpen(313));
		// BLUE in 102, PINK down, and through BLUE with it
		if (t == 282) { Take(mo, 2); Pose(mo, 708, 320, 0, 0); FindFrame(102).Activate(mo); Check("blueHung", !carried && FindFrame(102).door != null); }
		if (t == 284) { Pose(mo, 60, 320, 0, 180); FindFrame(101).Activate(mo); Check("pinkTakenDown", carried == pink); }
		if (t == 286) Pose(mo, 650, 320, 0, 0);
		Forward(mo, t, 286, 24);
		if (t == 314) Check("inThePeriscopeRoomWithPink", InBox(mo, 1536, 0, 2176, 640) && carried == pink);
		// north through the steel door, on foot, into the secret room
		if (t == 316) Pose(mo, 1696, 600, 0, 90);
		Forward(mo, t, 316, 45);
		if (t == 366) Check("inTheSecretRoomOnFoot", InBox(mo, 1536, 900, 1856, 1156) && carried == pink);
		// PINK in the brass frame: the secret way out, and the plain one as it was
		if (t == 368) { Pose(mo, 1800, 1028, 0, 0); FindFrame(193).Activate(mo); }
		if (t == 369) Check("secretWayOutBuilt", secretOutBuilt && !carried && pink.nailer == pink && FindFrame(193).door == pink);
		if (t == 369) Check("plainWayOutUntouched", !wayOutBuilt && !FindFrame(190).door && FindLine(590).special == 0 && FindLine(591).special == 244);
		Forward(mo, t, 370, 12);                    // and out: the level ends (outBySecretWayOut)
	}

	// MAP15's tour of what is its own: MAP=MAP15 MODE=2 tools/smoke.sh.
	void OnReflectionViews()
	{
		static const double v[] = {
			120, 560, 0, 315, 0,    // the hall: the mirror aslant, and in it the target on the north wall
			60, 320, 0, 0, 0,    // the hall from frame 101: the mirror shows frame 103
			128, 870, 0, 80, 0,    // the gallery: nobody, and the glass full of them
			600, 1000, 0, 90, 0,    // the gallery: PINK behind you, in the glass
			600, 1100, 0, 270, 0,    // the gallery: where PINK is, seen directly
			1600, 320, 0, 0, 0,    // the periscope room: its two mirrors
			1700, 576, 0, 0, 0,    // the periscope room: the way the beam goes
			1696, 420, 0, 90, 0,    // the periscope room: the steel door north, to the secret room
			1600, 1028, 0, 0, 0    // the secret room: the brass frame for PINK, sensor D in its recess
		};
		for (int k = 0; k < v.Size(); k++) tourViews.Push(v[k]);
	}
}
