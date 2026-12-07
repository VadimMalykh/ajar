// MAP28 "Return to Depot", stage 2: the hill (tools/map_return_hill.py; PLAN.md, "MAP28, stage 2: the hill, as built").
// The tests: map28hilltest.zs. Everything else of part 2 is the night lab's (night.zs: the stop's clock, PORTERS' line,
// the deck and its fall) and the then lab's (then.zs: causes, the locked doors' words).
//
// The cave's bolt (Map28Bolt, DoomEdNum 20387, THEN in the transit house; tid 2905): MAP07's lever of the cave, on the
// house's west wall, THEN draws the bolt of the cave door in the ravine, at both times (its sectors, tagged 2905, are
// raised as a long cause's: then.zs). Down only, as MAP07's (Door_Open): pulled again, it does nothing.

class Map28Bolt : AjarThenCause
{
	int refused;               // (the tests) pulls after the first
	override int Settings() { return 2; }
	override void Activate(Actor activator)
	{
		let th = AjarThenHandler.Get();
		if (!th) return;
		if (setting == 0) { th.SetCause(self, 1, activator); return; }
		refused++;
		if (activator) activator.A_StartSound("*usefail", CHAN_AUTO);
	}
}
