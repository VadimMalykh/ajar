// MAP28's look board (task map28-board; PLAN.md, "Look: MAP28 (started 2026-12-26)"): the five places that have looks
// (tools/look28.py), each from a few spots a player stands at, eye height, THEN and NOW from the same spots where a place
// has both times. MAP=MAP28 MODE=18 tools/smoke.sh (tools/smoke_MAP28_18.cfg shoots at 70 n); tools/board28_shots.sh
// makes the board's pictures of it. A view's name begins with its group, its time and its number in the group
// ("cellar THEN 3: ..."). Every monster is cleared first; nothing is checked. Only the engine's and the level's common
// classes, so that it runs on another build's package too (this file, its include and its mapinfo line put in).
// Part 1's and 2's coordinates are NOW's, THEN y + 4096; the lane's are part 3's own, y + 1024.

class Map28LookTest : EventHandler
{
	const T = 4096;
	const DY = 1024;
	int tic, cur, viewN;
	bool finished;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 18 && level.mapname ~== "MAP28"; }
	bool Seg(int n) { bool now = tic >= cur && tic < cur + n; cur += n; return now; }
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	// a view of 70 tics
	void V(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		Seg(69);
		if (!Seg(1)) return;
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Info(String.Format("view %d @%d: %s", viewN++, tic, what));
	}

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		tic++;
		if (tic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.player.health = mo.health = 1000;
			mo.bInvisible = true;
			Array<Actor> gone;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		}
		Console.MidPrint(smallfont, "");             // (no message over the pictures)
		cur = 2;
		Seg(16);
		V(mo, "road THEN 1: from its mouth at the ravine, along the first leg", 836, 2478 + T, 2);
		V(mo, "road THEN 2: at the bend, up the long leg", 1122, 2496 + T, 91);
		V(mo, "road THEN 3: the long leg's middle, the hoist's landing on the left, the gate", 1128, 2850 + T, 100);
		V(mo, "road THEN 4: the walkway's wall close", 1106, 2700 + T, 38);
		V(mo, "road THEN 5: from the second bend, back down the long leg", 1124, 3500 + T, 268);
		V(mo, "road THEN 6: the last leg, toward the lane", 1170, 3506 + T, 0);
		for (int k = 0; k < 2; k++)
		{
			double y = k ? 0 : T;
			string w = k ? "NOW" : "THEN";
			V(mo, String.Format("cellar %s 1: from under the sill, over the racks", w), 912, 3170 + y, 200);
			V(mo, String.Format("cellar %s 2: from the far end, to the way out", w), 640, 3250 + y, 10);
			V(mo, String.Format("cellar %s 3: from the way out, along the north wall", w), 930, 3320 + y, 200);
			V(mo, String.Format("cellar %s 4: the vault from the middle", w), 800, 3250 + y, 180, -30);
			V(mo, String.Format("cellar %s 5: the hoist's bay from the cellar", w), 906, 3230 + y, 268, -8);
			if (k) V(mo, "cellar NOW 6: from the fall's foot", 1000, 3228, 190);
			else
			{
				V(mo, "cellar THEN 6: the ramp from its foot", 992, 3164 + T, 90, -12);
				V(mo, "cellar THEN 7: the hoist's landing", 1030, 3010 + T, 150, 6);
				V(mo, "cellar THEN 8: through the grille down the shaft", 832, 2984 + T, 90, 34);
			}
		}
		for (int k = 0; k < 2; k++)
		{
			double y = (k ? 0 : T) + DY;
			string w = k ? "NOW" : "THEN";
			V(mo, String.Format("lane %s 1: from the hoist, along it", w), 1484, 2420 + y, 0, -6);
			V(mo, String.Format("lane %s 2: from the halt, back along it", w), 2190, 2400 + y, 180, -6);
			V(mo, String.Format("lane %s 3: the north wall", w), 1800, 2290 + y, 62, -14);
			V(mo, String.Format("lane %s 4: the south wall", w), 1560, 2500 + y, 296, -14);
			V(mo, String.Format("lane %s 5: the loading door", w), 1960, 2440 + y, 66, -22);
			V(mo, String.Format("lane %s 6: the hoist's wall", w), 1660, 2400 + y, 168, -8);
		}
		V(mo, "way THEN 1: from the south end", -256, 3318 + T, 90);
		V(mo, "way THEN 2: from the back door", -256, 3598 + T, 270);
		V(mo, "way THEN 3: a window on the east side", -272, 3420 + T, 25);
		V(mo, "way THEN 4: a window on the west side, close", -248, 3344 + T, 180);
		V(mo, "way THEN 5: along the west side", -214, 3330 + T, 118);
		for (int k = 0; k < 2; k++)
		{
			double y = k ? 0 : T;
			string w = k ? "NOW" : "THEN";
			V(mo, String.Format("store %s 1: from the door", w), -784, 2628 + y, 90);
			V(mo, String.Format("store %s 2: from the middle", w), -790, 2700 + y, 82, 4);
			V(mo, String.Format("store %s 3: the west side", w), -716, 2656 + y, 156, 6);
			V(mo, String.Format("store %s 4: the east side", w), -790, 2716 + y, 338, 8);
		}
		Seg(69);
		if (Seg(1)) { Info("views done"); finished = true; }
	}
}
