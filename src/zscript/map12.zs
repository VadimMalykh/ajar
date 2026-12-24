// MAP12 "Going Up" (tools/map_institute2.py): the walkthrough for
// MAP=MAP12 tools/smoke.sh (run it with EXTRA=-nomonsters): RED in the hall's
// frame and the car sent up, the leaf in the car's frame, the booth's top
// button, key 1, key 2 by GREEN, VIOLET out of the store by RED, and from
// the car by the booth to the top and the night room. There (since
// 2026-12-10 the brass frame takes any door): RED, fetched by script from
// the store's frame for VIOLET, hangs in the brass frame and makes no way
// out; VIOLET, fetched back the same way, swapped in for it makes it.
// Since 2026-12-11 the night room's door has a third lock: on the first
// floor, with empty hands after the leaf is hung in the car, the walk goes
// through the test bay for key 3 (BayWalk, BAY_LEN tics put in at BAY_AT).
extend class AjarHandler
{
	const BAY_AT = 84;
	const BAY_LEN = 196;

	bool InTestBay(Actor mo) { return mo.pos.z == 192 && InBox(mo, -800, 624, -416, 944); }
	bool InSample(Actor mo) { return InBox(mo, -800, 960, -560, 1216); }

	// The test bay as the solver's bay puzzle solves it (map_institute2.BAY_PUZZLE): in by the squeeze; through I to
	// the sample room, leaf III; through II back to the bay; down into the pit, III hung in 113, YELLOW; through III to
	// the bay, through I to the sample room, YELLOW in 114, through it to the strongroom, key 3, back; through II to the
	// pit; up the steps and out by the hole; out by the squeeze. b: tics since BAY_AT.
	void BayWalk(Actor mo, int b)
	{
		AjarDoor three;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (AjarTrio.IsTrio(d) && d.trioIdx == 3) three = d;
		bool yellow = carried && carried.args[1] == 4;
		if (b == 0) Pose(mo, -560, 560, 192, 90);
		Forward(mo, b, 0, 12);
		if (b == 14) Check("bayInBySqueeze", InTestBay(mo) && !carried);
		if (b == 15) Pose(mo, -752, 848, 192, 180);
		Forward(mo, b, 15, 10);
		if (b == 27) Check("bayThroughIToSampleRoom", InSample(mo));
		if (b == 28) three.Used(mo);
		if (b == 29) { Check("bayTookLeafIII", carried == three); Pose(mo, -720, 1168, 192, 90); }
		Forward(mo, b, 29, 10);
		if (b == 41) Check("bayThroughIIToBay", InTestBay(mo) && carried == three);
		if (b == 42) Pose(mo, -480, 808, 192, 0);
		Forward(mo, b, 42, 14);
		if (b == 70) Check("bayDownIntoPit", mo.pos.z == 96 && InBox(mo, -416, 704, -192, 944));
		if (b == 71) { Pose(mo, -240, 808, 96, 0); FindFrame(113).Activate(mo); }
		if (b == 72) { Check("bayLeafIIIIn113", three.frame == FindFrame(113) && !carried); Take(mo, 4); }
		if (b == 73) Check("bayTookYellow", yellow);
		if (b == 74) Pose(mo, -240, 808, 96, 0);
		Forward(mo, b, 74, 10);
		if (b == 86) Check("bayThroughIIIToBay", InTestBay(mo) && yellow);
		if (b == 87) Pose(mo, -752, 848, 192, 180);
		Forward(mo, b, 87, 10);
		if (b == 99) Check("bayThroughIToSampleAgain", InSample(mo) && yellow);
		if (b == 100) { Pose(mo, -752, 1072, 192, 180); FindFrame(114).Activate(mo); }
		if (b == 101) Check("bayYellowIn114", !carried && FindFrame(114).door && FindFrame(114).door.args[1] == 4);
		Forward(mo, b, 101, 16);
		if (b == 119) Check("bayKey3", Has(mo, 3) && InBox(mo, -544, 960, -416, 1120));
		if (b == 120) Pose(mo, -480, 1072, 192, 90);
		Forward(mo, b, 120, 10);
		if (b == 132) Check("bayBackToSampleRoom", InSample(mo));
		if (b == 133) Pose(mo, -720, 1168, 192, 90);
		Forward(mo, b, 133, 10);
		if (b == 145) Check("bayThroughIIToPit", mo.pos.z == 96 && InBox(mo, -416, 704, -192, 944));
		if (b == 146) Pose(mo, -240, 656, 96, 180);
		Forward(mo, b, 146, 24);
		if (b == 172) Check("bayUpAndOutByTheHole", InTestBay(mo));
		if (b == 173) Pose(mo, -560, 700, 192, 270);
		Forward(mo, b, 173, 18);
		if (b == 193) Check("bayOutBySqueeze", mo.pos.z == 192 && mo.pos.y < 608 && Has(mo, 3));
		if (b == BAY_LEN - 1) Pose(mo, 48, -48, 192, 0);         // back in the car, as the walk left it
	}

	void Press(int tid, Actor mo)
	{
		let it = level.CreateActorIterator(tid);
		Actor b = it.Next();
		if (b) b.Activate(mo);
	}

	bool InLift(Actor mo) { return InBox(mo, -96, -96, 96, 96); }
	bool InBooth(Actor mo) { return mo.pos.z == 192 && InBox(mo, -1216, 160, -1040, 352); }

	// MODE 2: the store's hole and steps, on foot with empty hands: out of the
	// store and up, and from the top down and in (2026-11-23: mapcheck's LINTEL
	// said the hole's ceiling shut both; the walkthrough never walked them).
	// The monsters are taken out first (a mode from 2 on keeps them): they came
	// at him and stood in the walk's way, or he landed on one's head.
	void StoreHoleScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE;
		if (t == 5)
		{
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster) a.Destroy();
		}
		if (t == 10) Pose(mo, 584, -400, -64, 90);
		Forward(mo, t, 10, 40);
		if (t == 60) { Console.Printf("AJARTEST info out: player (%.1f, %.1f, %.1f)", mo.pos.x, mo.pos.y, mo.pos.z); Check("outOfTheStoreByTheHole", mo.pos.z == 0 && mo.pos.y > -208); }
		if (t == 62) Pose(mo, 584, -176, 0, 270);
		Forward(mo, t, 62, 40);
		if (t == 112) { Console.Printf("AJARTEST info in: player (%.1f, %.1f, %.1f)", mo.pos.x, mo.pos.y, mo.pos.z); Check("intoTheStoreByTheHole", mo.pos.z == -64 && mo.pos.y < -288); }
	}

	void GoingUpScript(Actor mo, int t)
	{
		mo.player.cheats |= CF_GODMODE;
		if (t >= BAY_AT && t < BAY_AT + BAY_LEN) { BayWalk(mo, t - BAY_AT); return; }
		if (t >= BAY_AT + BAY_LEN) t -= BAY_LEN;
		AjarDoor a = LabLeaf(8, 0), b = LabLeaf(8, 1);
		AjarFrame booth = FindFrame(106), inCar = FindFrame(110);
		AjarDoor hung = booth.door == a ? a : b, free = hung == a ? b : a;
		bool violet = carried && carried.args[1] == 5, red = carried && carried.args[1] == 1;
		if (t == 10) Check("leafHangsInBooth", booth.door && booth.door.IsPair() && booth.door.Shut());
		// RED in the hall's frame, the car sent to the first floor, and through RED
		if (t == 20) { Take(mo, 1); Pose(mo, -400, -480, 0, 180); FindFrame(101).Activate(mo); Check("redHung", !carried && FindFrame(101).door != null); }
		if (t == 22) { Press(712, mo); Check("hallSendsCarUp", LiftMoving()); }
		Forward(mo, t, 24, 12);
		if (t == 80) Check("inCarOnFirst", InLift(mo) && mo.pos.z == 192 && LiftAt() == 192);
		// the leaf in the car's frame: the booth opens onto the car
		if (t == 82) { free.Used(mo); Pose(mo, 48, -48, 192, 0); inCar.Activate(mo); Check("leafInCar", !carried && free.frame == inCar && free.args[0] == 106 && !hung.Shut()); }
		Forward(mo, t, 86, 12);
		if (t == 100) Check("inBooth", InBooth(mo));
		if (t == 102) { Press(717, mo); Check("boothSendsCarToTop", LiftMoving()); }
		if (t == 104) Pose(mo, -1150, 256, 192, 180);
		Forward(mo, t, 104, 14);
		if (t == 160) Check("inCarAtTop", InLift(mo) && mo.pos.z == 384 && LiftAt() == 384);
		if (t == 160) Pose(mo, 0, 60, 384, 90);
		Forward(mo, t, 160, 30);
		if (t == 195) Check("onTop", mo.pos.z == 384 && mo.pos.y > 128);
		if (t == 196) Pose(mo, 720, 864, 384, 0);
		Forward(mo, t, 196, 6);
		if (t == 205) Check("key1", Has(mo, 1));
		// down by the booth to the first floor, for GREEN
		if (t == 207) Pose(mo, 0, 200, 384, 270);
		Forward(mo, t, 207, 22);
		if (t == 232) Pose(mo, 48, -48, 384, 0);
		Forward(mo, t, 232, 12);
		if (t == 246) { Check("inBoothAgain", InBooth(mo)); Press(716, mo); }
		if (t == 248) Pose(mo, -1150, 256, 192, 180);
		Forward(mo, t, 248, 14);
		if (t == 300) { Check("carBackOnFirst", InLift(mo) && mo.pos.z == 192 && !LiftMoving()); Take(mo, 3); }
		// from the car by RED's far side to the hall, GREEN in hand
		if (t == 302) Pose(mo, 48, 48, 192, 0);
		Forward(mo, t, 302, 12);
		if (t == 316) Check("inHallWithGreen", mo.pos.z == 0 && InBox(mo, -448, -832, 448, -128) && carried && carried.args[1] == 3);
		if (t == 318) { Pose(mo, -400, -480, 0, 180); FindFrame(101).Activate(mo); }
		if (t == 319) Check("swappedRedForGreen", red && FindFrame(101).door.args[1] == 3);
		Forward(mo, t, 320, 12);
		if (t == 334) Check("inBatteryRoom", InBox(mo, -1600, -640, -1216, -256));
		if (t == 335) Pose(mo, -1530, -300, 0, 180);
		Forward(mo, t, 335, 6);
		if (t == 345) Check("key2", Has(mo, 2) && red);
		if (t == 347) Pose(mo, -1280, -448, 0, 0);
		Forward(mo, t, 347, 12);
		// the store: lock 1, the drop, RED in a frame down there, VIOLET
		if (t == 363) { Check("backInHall", InBox(mo, -448, -832, 448, -128)); Pose(mo, 400, -480, 0, 0); FindLine(302).Activate(mo, 0, SPAC_Use); }
		if (t == 400) Check("lock1Open", RoomOpen(302));
		Forward(mo, t, 400, 22);
		if (t == 430) Check("downInStoreWithRed", mo.pos.z == -64 && red);
		if (t == 432) { Pose(mo, 848, -608, -64, 0); FindFrame(107).Activate(mo); Check("redHungInStore", !carried && FindFrame(107).door != null); }
		if (t == 434) Take(mo, 5);
		if (t == 435) Check("tookViolet", violet);
		Forward(mo, t, 436, 12);
		if (t == 450) Check("fromStoreIntoCar", InLift(mo) && mo.pos.z == 192 && violet);
		// by the leaf to the booth; its frame takes no VIOLET; the top button; back
		if (t == 452) Pose(mo, 48, -48, 192, 0);
		Forward(mo, t, 452, 12);
		if (t == 466) { booth.Activate(mo); Check("boothFrameTakesALeafOnly", InBooth(mo) && violet && booth.door == hung); Press(717, mo); }
		if (t == 468) Pose(mo, -1150, 256, 192, 180);
		Forward(mo, t, 468, 14);
		if (t == 525) Check("atTopWithViolet", InLift(mo) && mo.pos.z == 384 && violet);
		if (t == 526) Pose(mo, 400, 860, 384, 90);
		if (t == 527) FindLine(301).Activate(mo, 0, SPAC_Use);
		if (t == 570) Check("locks123Open", RoomOpen(301));
		Forward(mo, t, 570, 14);
		// the brass frame takes any door (2026-12-10): RED (swapped by script, from afar, for VIOLET in the store's
		// frame 107) hangs there and is no way out; VIOLET (taken back the same way) swapped in for it is
		if (t == 586) { Pose(mo, 520, 1120, 384, 0); FindFrame(107).Activate(mo); }
		if (t == 587) { Check("redFetchedForTheBrassFrame", red && FindFrame(107).door && FindFrame(107).door.args[1] == 5); FindFrame(190).Activate(mo); }
		if (t == 588) { Check("brassFrameTakesRedNoWayOut", !carried && FindFrame(190).door && FindFrame(190).door.args[1] == 1 && !wayOutBuilt); FindFrame(107).Activate(mo); }
		if (t == 589) { Check("violetFetchedBack", violet && !FindFrame(107).door); FindFrame(190).Activate(mo); }
		if (t == 590) Check("wayOutBuilt", wayOutBuilt && red && FindFrame(190).door && FindFrame(190).door.args[1] == 5);
		Forward(mo, t, 596, 12);
	}
}
