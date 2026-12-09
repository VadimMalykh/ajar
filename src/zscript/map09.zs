// MAP09 "Putting You Through": the fuse store and the stores counter (tools/map_hinges9.py; PLAN.md, "MAP09: the
// hatch door in the fuse store"). Here: their part of the scripted walk (MODE 1, PuttingThroughScript in ajar.zs). Their
// own tests are map09test.zs (MODE 4).
//
// The stores counter: x 544..672, y -528..-304, off the switchroom's south wall by the squeeze at x 584..632; frame 110
// in its west wall (y -432..-368); the HATCH door leans at (568, -480). The fuse store: x 1520..1712, y 736..928, floor
// -128, beyond the battery room's east wall; its steel gate (sector tag 407) at y 832..896 in that wall, the pane
// (AJPANE) at y 752..816, the bolt (AjarTarget, tag 407, no blast) at (1536, 820), the HATCH door's far side 216 in its
// east wall (y 788..852); key 3 at (1616, 860).

extend class AjarHandler
{
	const STORE_AT = 300;      // the tic of PuttingThroughScript at which the walk goes to the fuse store
	const STORE_TICS = 130;    // and how long it is there: the rest of the walk is that much later
	const HATCH_DOOR = 16;     // AjarHatch.HATCH
	const FUSE_GATE = 407;     // the fuse store's gate and its bolt

	static bool InCounter(Vector2 p) { return p.x > 544 && p.x < 672 && p.y > -528 && p.y < -304; }
	static bool InFuseStore(Vector2 p) { return p.x > 1520 && p.x < 1712 && p.y > 736 && p.y < 928; }

	AjarDoor HatchDoor()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (AjarHatch.IsHatch(d)) return d;
		return null;
	}

	AjarTarget FuseBolt()
	{
		let ti = ThinkerIterator.Create("AjarTarget");
		AjarTarget t;
		while (t = AjarTarget(ti.Next())) if (t.args[0] == FUSE_GATE) return t;
		return null;
	}

	// the gate's opening (0 shut)
	double FuseGateGap()
	{
		let it = level.CreateSectorTagIterator(FUSE_GATE);
		int i = it.Next();
		if (i < 0) return -1;
		Sector s = level.sectors[i];
		return s.CenterCeiling() - s.CenterFloor();
	}

	// MODE 1: into the stores counter by its hole, the HATCH door taken and hung in 110, the bolt shot through the
	// hatch (the gate opens), out by the hole with empty hands, through the gate to key 3 and back. `u` counts from
	// STORE_AT.
	void FuseStoreWalk(Actor mo, int u)
	{
		string have = carried ? carried.Label() : "-";
		AjarDoor d = HatchDoor();
		if (u == 0) Pose(mo, 608, -240, 0, 270);
		Forward(mo, u, 0, 12);
		if (u == 16) Check("intoTheStoresCounter", InCounter(mo.pos.xy) && have == "-");
		if (u == 18) Take(mo, HATCH_DOOR);
		if (u == 21) Check("hatchTaken", d && carried == d && have == "HATCH");
		if (u == 23) { Pose(mo, 608, -400, 0, 180); FindFrame(110).Activate(mo); }
		if (u == 26) Check("hatchHungIn110", d && d.frame == FindFrame(110) && !carried && AjarHatch.Raised(d));
		// the bolt, shot through the hatch: the gate opens
		if (u == 28) mo.LineAttack(mo.angle, 8192, 0, 10, 'Hitscan', "BulletPuff");
		if (u == 60) { let b = FuseBolt(); Check("boltShotThroughTheHatch", b && b.done && FuseGateGap() > 100); }
		// out by the hole: the door stays hung
		if (u == 62) Pose(mo, 608, -360, 0, 90);
		Forward(mo, u, 62, 12);
		if (u == 78) Check("outOfTheStoresCounter", mo.pos.y > -288 && have == "-" && d && d.frame == FindFrame(110));
		// the battery room, through the open gate: key 3, and back out
		if (u == 80) Pose(mo, 1440, 864, -128, 0);
		Forward(mo, u, 80, 22);
		if (u == 106) Check("haveKey3InTheFuseStore", Has(mo, 3) && InFuseStore(mo.pos.xy));
		if (u == 108) Pose(mo, 1600, 864, -128, 180);
		Forward(mo, u, 108, 14);
		if (u == 126) Check("backThroughTheGate", mo.pos.x < 1504 && mo.pos.z == -128);
	}
}
