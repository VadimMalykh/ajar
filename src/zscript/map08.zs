// MAP08 "Closing Time": the fitting shop (tools/map_hinges8.py; PLAN.md, "MAP08: the blank door in the fitting shop").
// Here: its part of the scripted walk (MODE 1, ClosingTimeScript in ajar.zs) and of the tour (MODE 2). Its own tests are
// map08test.zs (MODE 3).
//
// The shop: x -1040..-528, y 1136..1904, west of the showroom, entered by the squeeze at x -528..-512, y 1296..1344.
// Benches (32 high) x -664..-632 (joined north), -800..-768 (south), -936..-904 (north); aisles 104 wide. Frame 111
// on the north wall at x -616..-552, the lever (line 312) on the east wall at y 1824..1888; frame 112 on the north
// wall at x -1000..-936; the grille (sector tag 603, its mouth line 311) on the west wall at y 1832..1896, the key
// cage x -1152..-1056, y 1760..1904 behind it, key 4 at (-1104, 1832); the BLANK door leans at (-612, 1320).

extend class AjarHandler
{
	const SHOP_AT = 555;       // the tic of ClosingTimeScript at which the walk goes into the fitting shop
	const SHOP_TICS = 620;     // and how long it is there: the rest of the walk is that much later
	const BLANK_DOOR = 14;     // the fitting shop's blank door (AjarBlank.BLANK1)

	AjarDoor BlankDoor()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (AjarBlank.IsBlank(d)) return d;
		return null;
	}

	bool GrilleOpen() { return RoomOpen(311); }

	// No Stray door opens onto the fitting shop's two frames (StrayPool). The blank door's rule B6 would put its cut
	// frame in the pool while it hangs nowhere, that is, while the player carries it in the shop: a Stray door left
	// hanging elsewhere could then open onto the shop, the BLANK door be carried out through it, and key 4 be out of
	// reach for good (the shop is entered with a door no other way, and only the BLANK door hung between the shop's
	// two frames beats the grille). The shop is sealed for doors, and that holds for luck too.
	// MAP09 the same for the stores counter and the fuse store (tools/map_hinges9.py; PLAN.md, "MAP09: the hatch door in
	// the fuse store"): no Stray door hangs in the counter's frame 110, and the HATCH door's far side (216, in the fuse
	// store, which is bolted inside) is never in the pool while the door hangs nowhere. Otherwise a Stray door would
	// open onto the store, and key 3 be had without the HATCH door.
	bool SealedPlace(int id)
	{
		return (level.mapname ~== "MAP08" && (id == 111 || id == 112)) || (level.mapname ~== "MAP09" && (id == 110 || id == 216));
	}

	void PressUseNow(Actor mo)
	{
		let pp = PlayerPawn(mo);
		if (!pp) return;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
	}

	// MODE 1: through the squeeze, the BLANK door taken, cut at 111, carried round the benches to 112 and hung
	// there; back to the lever through it, the lever, through it again and under the grille: key 4; pushed out of
	// the cage, back through the door and out by the squeeze with empty hands. `u` counts from SHOP_AT.
	void FittingShopWalk(Actor mo, int u)
	{
		string have = carried ? carried.Label() : "-";
		AjarDoor b = BlankDoor();
		if (u == 0) Pose(mo, -480, 1320, 0, 180);
		Forward(mo, u, 0, 10);
		if (u == 20) Check("intoTheFittingShop", mo.pos.x < -528 && mo.pos.x > -632 && have == "-");
		if (u == 22) Take(mo, BLANK_DOOR);
		if (u == 25) Check("blankTaken", b && carried == b && AjarBlank.Uncut(b) && have == "BLANK");
		if (u == 27) { Pose(mo, -584, 1872, 0, 90); FindFrame(111).Activate(mo); }
		if (u == 30) Check("blankCutAt111", b && b.args[0] == 111 && carried == b && !FindFrame(111) && AjarBlank.Spent(111));
		// round the benches with it: down the first aisle, up the second, down the third, up the fourth
		if (u == 32) Pose(mo, -580, 1860, 0, 270);
		Forward(mo, u, 32, 82);
		if (u == 117) Check("blankDownTheFirstAisle", mo.pos.y < 1230 && mo.pos.x > -632 && have == "BLANK");
		if (u == 118) Pose(mo, -716, 1176, 0, 90);
		Forward(mo, u, 118, 82);
		if (u == 203) Check("blankUpTheSecondAisle", mo.pos.y > 1800 && mo.pos.x > -768 && mo.pos.x < -664 && have == "BLANK");
		if (u == 204) Pose(mo, -852, 1864, 0, 270);
		Forward(mo, u, 204, 82);
		if (u == 289) Check("blankDownTheThirdAisle", mo.pos.y < 1230 && mo.pos.x > -904 && mo.pos.x < -800 && have == "BLANK");
		if (u == 290) Pose(mo, -968, 1176, 0, 90);
		Forward(mo, u, 290, 80);
		if (u == 379) Check("blankUpTheFourthAisle", mo.pos.y > 1800 && mo.pos.x > -1040 && mo.pos.x < -936 && have == "BLANK");
		if (u == 380) FindFrame(112).Activate(mo);
		if (u == 383) Check("blankHungIn112", b && b.frame == FindFrame(112) && !carried);
		// back to the lever through it: 112 opens onto 111, by the lever
		if (u == 385) Pose(mo, -968, 1860, 0, 90);
		Forward(mo, u, 385, 10);
		if (u == 400) Check("throughBlankToTheLever", mo.pos.x > -632 && mo.pos.x < -528 && mo.pos.y > 1700);
		if (u == 402) { Pose(mo, -552, 1856, 0, 0); FindLine(312).Activate(mo, 0, SPAC_Use); }
		if (u == 404) Check("shopLeverLeavesTheDockShut", ShutterTimeOf(SHUTTER_TAG) < 0 && !RoomOpen(310));
		if (u == 416) Check("leverSendsGrilleUp", GrilleOpen() && ShutterTimeOf(GRILLE_TAG) > 90 && ShutterTimeOf(GRILLE_TAG) <= 117 && shutterLeft == ShutterTimeOf(GRILLE_TAG) && ShutterTimeOf(SHUTTER_TAG) < 0 && !RoomOpen(310));
		// through the door again, and under the grille to key 4
		if (u == 405) Pose(mo, -584, 1856, 0, 90);
		Forward(mo, u, 405, 12);
		if (u == 419) Check("throughBlankTo112", mo.pos.x > -1040 && mo.pos.x < -936 && mo.pos.y > 1800);
		if (u == 420) mo.angle = VectorAngle(-1104 - mo.pos.x, 1848 - mo.pos.y);
		Forward(mo, u, 420, 22);
		if (u == 445) Check("underTheGrilleInTime", mo.pos.x < -1056 && Has(mo, 4));
		if (u == 446) Check("haveKey4InTheCage", Has(mo, 4));
		if (u == 545) Check("grilleCameDown", !GrilleOpen() && ShutterTimeOf(GRILLE_TAG) < 0);
		// out of the cage: the grille pushed up from inside
		if (u == 550) { Pose(mo, -1080, 1864, 0, 0); PressUseNow(mo); }
		Forward(mo, u, 565, 12);
		if (u == 580) Check("pushedOutOfTheCage", mo.pos.x > -1040 && mo.pos.x < -936);
		// through the door to the first aisle, and out by the squeeze
		if (u == 583) Pose(mo, -968, 1860, 0, 90);
		Forward(mo, u, 583, 12);
		if (u == 598) Check("backThroughBlank", mo.pos.x > -632);
		if (u == 600) Pose(mo, -560, 1320, 0, 0);
		Forward(mo, u, 600, 10);
		if (u == 615) Check("outOfTheFittingShop", mo.pos.x > -512 && have == "-" && b && b.frame == FindFrame(112));
	}

	// MODE 2: the fitting shop's views, after the rest of the tour; the grille is sent up for the one that shows it so
	int shopView;
	void ClosingTimeViews5()
	{
		shopView = tourViews.Size() / 5;
		static const double v[] = {
			-540, 1460, 0, 225, 0,         // from the way in: the BLANK door leaning, the benches beyond
			-600, 1660, 0, 60, 0,          // the first aisle's end: the lever and frame 111
			-552, 1856, 0, 186, 0,         // from the lever, across the benches: the grille, the bars, frame 112
			-990, 1792, 0, 180, 0,         // the key cage through its bars: key 4
			-985, 1864, 0, 180, 0,         // the grille up (the lever is pulled for this view)
			-340, 1320, 0, 180, -6         // from the showroom: the squeeze, its plate
		};
		for (int k = 0; k < v.Size(); k++) tourViews.Push(v[k]);
	}

	void ClosingTimeTour(Actor mo, int t)
	{
		if (shopView && t == 40 * (shopView + 4) + 1) FindLine(312).Activate(mo, 0, SPAC_Use);
	}
}
