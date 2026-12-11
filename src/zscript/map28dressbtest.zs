// MAP28: the dressing of the goods cellar and the exit (task map28-dress-b; PLAN.md, "MAP28: the dressing of the goods
// cellar and the exit (built 2026-12-11)"). MAP=MAP28 MODE=28 tools/smoke.sh (tools/smoke_MAP28_28.cfg shoots at 70 n):
// the views of the eight items from fixed spots, THEN and NOW from the same spots where a place has both times, the
// bodies also from a slant. Every monster is cleared first (the views are of the place); nothing is checked. This
// handler uses nothing but the engine's and the level's common classes, so that it runs on main's package as well
// (the "before" pictures: the package with this file, its include and its mapinfo line swapped in).
// NOW's coordinates; THEN y + 4096.

class Map28DressBTest : EventHandler
{
	const T = 4096;
	const SX5 = 5376;                  // MAP05's station: its (0, 0) in NOW's coordinates (map28depottest.zs)
	const SY5 = 1728;
	const TX3 = 4224;                  // MAP03's theatre: its (0, 0) in NOW's coordinates
	const TY3 = 832;
	const D2X = 1984;                  // the bus's doors 2, 4, 5: their middles (the south face, y 1728)
	const D4X = 2240;
	const D5X = 2368;
	int tic, cur, viewN;
	bool finished;
	Map28Hoist hoist;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 28 && level.mapname ~== "MAP28"; }
	bool Seg(int n) { bool now = tic >= cur && tic < cur + n; cur += n; return now; }
	bool At() { return Seg(1); }
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	Vector2 S(double x, double y) { return (SX5 + x, SY5 + y + T); }
	Vector2 Thr(double x, double y) { return (TX3 + x, TY3 + y + T); }

	void View(Actor mo, string what, Vector2 p, double ang, double pitch = 0, double z = -99999)
	{
		mo.SetOrigin((p.x, p.y, z > -99998 ? z : FloorAt(p)), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Info(String.Format("view %d @%d: %s", viewN++, tic, what));
	}
	void ClearMonsters()
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile)) gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		let th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		tic++;
		if (tic == 1)
		{
			let hi = ThinkerIterator.Create("Map28Hoist");
			hoist = Map28Hoist(hi.Next());
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.player.health = mo.health = 1000;
			mo.bInvisible = true;
		}
		cur = 2;
		if (finished) return;
		Views(mo);
	}

	// the eight items, each from its spots (a view a slot of 70 tics)
	void Views(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) { ClearMonsters(); Info("the dressing's views"); }
		// 1. the goods cellar, THEN and NOW from the same spots
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar THEN: from the access, south-west over the racks and crates", (912, 3170 + T), 200);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: from the access, south-west over the racks and crates", (912, 3170), 200);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar THEN: from the west end, east to the access and the ramp's foot", (640, 3250 + T), 10);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: from the west end, east to the access and the fall's foot", (640, 3250), 10);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar THEN: from the north-east, the racks along the north wall (slant)", (930, 3320 + T), 200);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: from the north-east, the racks along the north wall (slant)", (930, 3320), 200);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar THEN: from the south-west corner, north-east (slant)", (636, 3170 + T), 40);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: from the south-west corner, north-east (slant)", (636, 3170), 40);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar THEN: the middle, looking up west (the vault)", (800, 3250 + T), 180, -30);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: the middle, looking up west (the vault)", (800, 3250), 180, -30);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: from the fall's foot, west (the fight's ground)", (1000, 3228), 190);
		// 2. the hoist's car at home from the landing THEN (the car home, then up)
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car home: through the grille down the shaft", (832, 2984 + T), 90, 40);
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car home: from the landing at the mouth, the car below", (972, 3060 + T), 180, 30);
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car home: the mouth from the landing's middle", (1030, 3010 + T), 150, 12);
		if (Seg(69)) {}
		if (At()) { if (hoist) hoist.Send(-128); View(mo, "2 hoist THEN: the car on its way up (no shot)", (1030, 3010 + T), 150, 12); }
		if (Seg(69)) {}
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car up: through the grille", (832, 2984 + T), 90, 20);
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car up: the mouth from the landing's middle", (1030, 3010 + T), 150, 0);
		if (Seg(69)) {}
		if (At()) { if (hoist) hoist.Send(-256); View(mo, "2 hoist THEN: the car sent home (no shot)", (1030, 3010 + T), 150, 0); }
		if (Seg(69)) {}
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car home again: from the cellar under the sill", (912, 3180 + T), 270, 0);
		// 3. the ramp's steps THEN
		if (Seg(69)) {}
		if (At()) View(mo, "3 ramp THEN: from its foot, up the steps", (992, 3164 + T), 90, -12);
		if (Seg(69)) {}
		if (At()) View(mo, "3 ramp THEN: on the second step, up", (992, 3236 + T), 90, -6);
		if (Seg(69)) {}
		if (At()) View(mo, "3 ramp THEN: from its head, down the steps", (992, 3400 + T), 270, 14);
		// 4. the line office THEN
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: from its door, north-east", (2712, 1470 + T), 25);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: from GREEN's far side, west", (2970, 1520 + T), 180);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: from the north-east corner, south-west (slant)", (2960, 1580 + T), 220);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: from the south-west corner, north-east (slant)", (2720, 1452 + T), 40);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: from the north-west corner, south-east (slant)", (2720, 1588 + T), 320);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: the master clock and its winder", (2816, 1500 + T), 90);
		// 5. the station THEN, where fight 3 is
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: the concourse from line 5's mouth", S(384, 60), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: line 5's mouth from the concourse", S(384, 360), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: platform 1 and the tracks from the concourse", S(470, 700), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: the concourse from the turnstile, south", S(250, 900), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: platform 1 east", S(700, 420), 0);
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: the far platform from platform 1", S(1100, 450), 90);
		// 6. LINE 2's mouth in the theatre's foyer THEN
		if (Seg(69)) {}
		if (At()) View(mo, "6 foyer THEN: LINE 2's mouth and the auditorium's doors", Thr(-100, 1360), 280);
		if (Seg(69)) {}
		if (At()) View(mo, "6 foyer THEN: LINE 2's mouth close", Thr(-224, 1150), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "6 foyer THEN: LINE 2's mouth from a slant", Thr(-130, 1120), 220);
		if (Seg(69)) {}
		if (At()) View(mo, "6 foyer THEN: the auditorium's doors close (the house's own doorway)", Thr(128, 1150), 270);
		// 7. the bus's plates, THEN
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: door 2 from 64 away", (D2X, 1664 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: door 5 from 64 away", (D5X, 1664 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: door 4 from 64 away", (D4X, 1664 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: doors 2 to 5 from across the square", (2176, 1380 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: door 2 close, standing at it", (D2X, 1700 + T), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: the bus's doors from a slant, west", (1860, 1560 + T), 50);
		// 8. the shelter's timetable THEN
		if (Seg(69)) {}
		if (At()) View(mo, "8 timetable THEN: close", (2656, 1606 + T), 270, -10);
		if (Seg(69)) {}
		if (At()) View(mo, "8 timetable THEN: from the shelter", (2600, 1620 + T), 300);
		// the dressing's own (after the before pictures' 46): bodies from a slant, the new things close
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: the fallen bay and its heap, looking up west", (740, 3244), 180, -25);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: the heap from the south-east (slant)", (770, 3180), 140);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: the toppled rack in the water (slant)", (900, 3210), 125);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar THEN: the same spot (slant)", (900, 3210 + T), 125);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: the desk, chair and cabinet (slant)", (2830, 1500 + T), 50);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: the west wall: radiator, key board, coat (slant)", (2790, 1520 + T), 160);
		if (Seg(69)) {}
		if (At()) View(mo, "4 office THEN: the desk from the front", (2900, 1520 + T), 90, 15);
		if (Seg(69)) {}
		if (At()) View(mo, "2 hoist THEN, car home: through the grille from its east end", (866, 2990 + T), 110, 45);
		if (Seg(69)) {}
		if (At()) View(mo, "5 station THEN: the concourse from frame 131 (where he fights)", S(256, 60), 90);
		if (Seg(69)) {}
		if (At()) View(mo, "7 plates THEN: door 7 on the north face from 64 away", (2340, 1936 + T), 270);
		if (Seg(69)) {}
		if (At()) View(mo, "1 cellar NOW: the heap from the north-east (slant)", (736, 3298), 218);
		if (Seg(69)) {}
		if (At()) { Info("views done"); finished = true; }
	}
}
