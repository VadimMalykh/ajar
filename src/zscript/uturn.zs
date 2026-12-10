// The return wall lab (map UTURN: tools/map_uturn.py; PLAN.md, "The return wall lab (built 2026-12-09)"): both
// leaves of a Pair in two frames side by side in one wall. Nothing here changes a door: the Pair is the Pair. This
// file has what the lab adds, and it works on map UTURN only (UturnRule is that map's handler, mapinfo.txt):
//  * UturnLever (DoomEdNum 20600, Thing_Activate from its wall): args[0] 1 opens the company's shutter (tag 2) for
//    good.
//  * The words: the first time both leaves of a Pair hang in two frames of the north wall (111 to 114).
// What a shot does through the pair is the game's rule N, in every map (ajar.zs, AjarShotWatch: "a shot that has
// been through a door spares nobody"). The lab's own form of it (a cvar and a lever, "nobody's") is gone.

class UturnLever : Actor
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

	override void Activate(Actor activator)
	{
		let r = UturnRule(EventHandler.Find("UturnRule"));
		if (r) r.Lever(args[0], activator);
	}
}

class UturnRule : EventHandler
{
	const COMPANY_TAG = 2;
	AjarHandler h;
	bool companyOpen;
	int companyAt;               // the tic the shutter was sent up (0: not yet)
	bool sideSaid;

	static bool Here() { return level.mapname ~== "UTURN"; }
	static UturnRule Get() { return UturnRule(EventHandler.Find("UturnRule")); }

	override void WorldLoaded(WorldEvent e)
	{
		if (!Here()) return;
		h = AjarHandler(EventHandler.Find("AjarHandler"));
	}

	override void WorldTick()
	{
		if (!Here()) return;
		if (!sideSaid && h) SideBySide();
	}

	void SideBySide()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
		{
			if (!d.IsPair() || !d.frame) continue;
			AjarDoor tw = d.Twin();
			if (!tw || !tw.frame || !d.args[0]) continue;
			int a = d.frame.args[0], b = tw.frame.args[0];
			if (a >= 111 && a <= 114 && b >= 111 && b <= 114)
			{
				sideSaid = true;
				h.Say("Side by side: what goes in by one leaf\ncomes out of the other, heading back.");
				return;
			}
		}
	}

	void Lever(int kind, Actor who)
	{
		if (kind == 1 && !companyOpen)
		{
			companyOpen = true;
			companyAt = level.maptime;
			level.ExecuteSpecial(11 /* Door_Open */, null, null, false, COMPANY_TAG, 32);
		}
	}
}
