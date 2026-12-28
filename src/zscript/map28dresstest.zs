// MAP28's dressing of parts 1 to 3 (PLAN.md, "MAP28: the dressing of parts 1 to 3"): MODE 17, views only, the same
// spots before and after (tools/smoke_MAP28_17.cfg and tools/smoke_MAP22_17.cfg shoot at 70 n). MAP=MAP28 MODE=17
// tools/smoke.sh; MAP=MAP22 MODE=17 the same for MAP22's corner. The items: 1 the hall and the covered way on the 13th,
// 2 the ravine's walls THEN, 3 the wreck THEN and NOW, 4 the east steps NOW, 5 the back lane THEN, 6 the door rests
// (the 13th's and the 15th's in the wing's corridor, the yard's THEN, MAP22's corner), 7 the low road's mouth NOW under
// the slide (2026-12-18). Nothing is checked but that nobody gets among the legs of MAP22's rest (NobodyAmongTheLegs,
// 2026-12-28): each view's line says what it is meant to show. NOW's coordinates; THEN y + 4096, the 15th y + 8192 (MAP22:
// THEN y + 12288).

class Map28DressTest : EventHandler
{
	const OFF = 4096;
	const SY = 8192;
	const OFF22 = 12288;
	int tic, cur, viewN;
	bool finished;
	AjarHandler h;
	AjarThenHandler th;
	AjarNight nh;
	AjarDoor clocked;
	NightStand stand13, stand15, standYard;
	NightFelled felled;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == 17 && (level.mapname ~== "MAP28" || level.mapname ~== "MAP22"); }
	bool Seg(int n)
	{
		bool now = tic >= cur && tic < cur + n;
		cur += n;
		return now;
	}
	bool At() { return Seg(1); }
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }
	double FloorAt(Vector2 p) { return level.PointInSector(p).floorplane.ZatPoint(p); }
	// a view: at p on the floor there, facing ang, pitched (down is +)
	void View(Actor mo, string what, Vector2 p, double ang, double pitch = 0)
	{
		mo.SetOrigin((p.x, p.y, FloorAt(p)), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Info(String.Format("view %d: %s", viewN++, what));
	}
	// a slot of 70 tics: its view posed at its first tic, shot by the cfg 54 tics on
	bool Slot() { if (Seg(69)) {} return At(); }
	Vector2 HL(double x, double y, double dy) { return (-128 + x, 3584 + y + dy); }

	override void WorldUnloaded(WorldEvent e)
	{
		if (Testing()) CVar.FindCVar("ajar_autotest").SetInt(0);
	}

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		th = AjarThenHandler.Get();
		if (!th || !th.ready) return;
		bool m28 = level.mapname ~== "MAP28";
		if (m28)
		{
			nh = AjarNight.Get();
			if (!nh || !nh.ready) return;
		}
		tic++;
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next())) if (!d.IsShadow() && d.IsClocked()) clocked = d;
			if (m28)
			{
				for (int i = 0; i < nh.stands.Size(); i++)
				{
					let s = nh.stands[i];
					if (s.tid == 2891) stand13 = s;
					if (s.tid == 2890) stand15 = s;
					if (s.tid == 2959) standYard = s;
				}
				felled = NightFelled(th.FindCause(2910));
			}
			mo.bInvisible = true;
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			// every monster out of the way: the views are of the places
			Array<Actor> gone;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next())) if (!a.player && (a.bIsMonster || a.bMissile)) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
			Info(String.Format("dress: clocked %d stands %d %d %d felled %d", clocked != null, stand13 != null, stand15 != null,
				standYard != null, felled != null));
		}
		cur = 2;
		if (finished) return;
		if (m28) Views28(mo); else Views22(mo);
	}

	void Done() { if (!finished) Console.Printf("AJARTEST dressDone=1 views=%d", viewN); finished = true; }

	void Views28(Actor mo)
	{
		if (Seg(15)) {}
		// --- 1: the hall on the 13th, the corridor, the covered way to the north door (the 15th as it was) ------------
		if (At()) View(mo, "1 the 13th's hall from its west doorway, east to the machine", HL(40, 384, OFF), 0, 0);
		if (Slot()) View(mo, "1 the 13th's hall from its south-east corner (MODE 6's view 18)", HL(760, 120, OFF), 140, 0);
		if (Slot()) View(mo, "1 the 13th's hall from its north-east corner, south-west", HL(900, 700, OFF), 225, 0);
		if (Slot()) View(mo, "1 the 13th's hall from its north-west corner, south-east", HL(110, 700, OFF), 320, 0);
		if (Slot()) View(mo, "1 the 13th's hall from the dais, north to the machine's shutter", HL(512, 60, OFF), 90, -4);
		if (Slot()) View(mo, "1 the 15th's hall from its south-east corner (as it was)", HL(760, 120, SY), 140, 0);
		if (Slot()) View(mo, "1 the corridor west of the hall on the 13th", (-150, 3968 + OFF), 180, 0);
		if (Slot()) View(mo, "1 the covered way from its far (north) end: the north door at its end", (-256, 3606 + OFF), 270, 0);
		if (Slot()) View(mo, "1 the covered way from the back door's mouth", (-272, 3700 + OFF), 270, 0);
		if (Slot()) View(mo, "1 the covered way's end close: the north door", (-256, 3400 + OFF), 270, 0);
		// --- 6: the door rests in the wing's corridor, empty, then the clocked door on the 13th's -----------------------
		if (Slot()) View(mo, "6 the 13th's rest, empty, from the corridor", (1280, 4400 + OFF), 90, 0);
		if (Slot()) View(mo, "6 the 13th's rest, empty, from a slant of 40 degrees", (1203, 4484 + OFF), 50, 8);
		if (Slot()) View(mo, "6 the 15th's rest, empty, from the corridor", (1280, 4400 + SY), 90, 0);
		if (Slot()) View(mo, "6 the 15th's rest, empty, from a slant of 40 degrees, the other side", (1357, 4484 + SY), 130, 8);
		if (Slot())
		{
			if (clocked && clocked.frame) { h.carried = null; h.UseFrame(clocked.frame, mo); }
			if (stand13 && h.carried) nh.UseStand(stand13, mo);
			h.carried = null;
			View(mo, "6 the 13th's rest with the clocked door on it", (1280, 4440 + OFF), 90, 0);
		}
		if (Slot()) View(mo, "6 the 13th's rest with the door, from a slant of 40 degrees", (1203, 4484 + OFF), 50, 8);
		// --- 2: the ravine's walls THEN, from the south bank and from the knoll (the bridge standing) -------------------
		if (Slot()) View(mo, "2 THEN the far wall from the south bank's west part", (-600, 2380 + OFF), 60, 10);
		if (Slot()) View(mo, "2 THEN the far wall from the south bank, west of the deck", (-250, 2380 + OFF), 90, 10);
		if (Slot()) View(mo, "2 THEN the far wall from the south bank, east of the deck", (420, 2380 + OFF), 100, 10);
		if (Slot()) View(mo, "2 THEN the far wall from the south bank's east end, back west", (700, 2380 + OFF), 135, 10);
		if (Slot()) View(mo, "2 THEN the south wall from the knoll's west part", (-350, 2610 + OFF), 280, 14);
		if (Slot()) View(mo, "2 THEN the south wall from the knoll's east part", (330, 2610 + OFF), 250, 14);
		if (Slot()) View(mo, "2 THEN along the ravine from its west end, east", (-700, 2500 + OFF), 8, 0);
		// --- 3: the bridge blown (the wreck is shot four slots on), meanwhile 4: the east steps NOW --------------------
		if (Slot())
		{
			if (felled) felled.Activate(mo);
			View(mo, "3 THEN the charges going off, from the hillside", (160, 2250 + OFF), 90, 10);
		}
		if (Slot()) View(mo, "4 NOW the east steps from the ravine's floor (MODE 8's view)", (470, 2585), 318, -6);
		if (Slot()) View(mo, "4 NOW the east steps from the floor by the pool", (380, 2540), 340, 0);
		if (Slot()) View(mo, "4 NOW the east steps from the hillside above, down them", (600, 2370), 45, 35);
		if (Slot()) View(mo, "4 NOW the east steps from a slant of 40 degrees", (500, 2560), 320, 4);
		if (Slot()) View(mo, "3 the wreck THEN from the hillside (MODE 8's view)", (160, 2380 + OFF), 90, 30);
		if (Slot()) View(mo, "3 the wreck NOW from the hillside", (160, 2380), 90, 30);
		if (Slot()) View(mo, "3 the wreck THEN from the ravine's west half", (-60, 2500 + OFF), 0, 8);
		if (Slot()) View(mo, "3 the wreck NOW from the ravine's west half", (-60, 2500), 0, 8);
		if (Slot()) View(mo, "3 the wreck THEN from the ravine's east half", (330, 2440 + OFF), 165, 12);
		if (Slot()) View(mo, "3 the wreck NOW from the ravine's east half", (330, 2440), 165, 12);
		if (Slot()) View(mo, "3 the wreck THEN from the knoll, a slant of 40 degrees", (240, 2606 + OFF), 225, 35);
		if (Slot()) View(mo, "3 the wreck NOW from the knoll, a slant of 40 degrees", (240, 2606), 225, 35);
		if (Slot()) View(mo, "3 the wreck THEN close, from the hillside over its south end: the scorch", (150, 2386 + OFF), 85, 50);
		if (Slot()) View(mo, "3 the wreck NOW close, from the hillside over its south end", (150, 2386), 85, 50);
		if (Slot()) View(mo, "2 THEN the far wall from the south bank by the wreck, after the blast", (40, 2380 + OFF), 80, 12);
		// --- 5: the back lane THEN ----------------------------------------------------------------------------------
		if (Slot()) View(mo, "5 THEN the back lane from the drop's landing, east (MODE 11's view)", (1470, 3520 + OFF), 0, 0);
		if (Slot()) View(mo, "5 THEN the back lane from the bay's mouth, west (MODE 11's view)", (2216, 3376 + OFF), 180, 0);
		if (Slot()) View(mo, "5 THEN the back lane from the shop's door, north (MODE 11's view)", (1904, 3256 + OFF), 90, 0);
		if (Slot()) View(mo, "5 THEN the back lane's north wall", (1700, 3400 + OFF), 80, 0);
		if (Slot()) View(mo, "5 THEN the back lane's south wall", (2000, 3440 + OFF), 260, 0);
		if (Slot()) View(mo, "5 THEN the back lane from its east end, south-west", (2180, 3560 + OFF), 200, 0);
		// --- 6: the yard's stand THEN, empty, then with the clocked door -------------------------------------------------
		if (Slot()) View(mo, "6 THEN the yard's stand, empty (MODE 11's view)", (2260, 2688 + OFF), 0, 0);
		if (Slot()) View(mo, "6 THEN the yard's stand, empty, from a slant of 40 degrees", (2330, 2668 + OFF), 40, 6);
		if (Slot())
		{
			if (stand13 && stand13.door) { h.carried = null; nh.UseStand(stand13, mo); }
			if (standYard && h.carried) nh.UseStand(standYard, mo);
			h.carried = null;
			View(mo, "6 THEN the yard's stand with the clocked door on it", (2290, 2688 + OFF), 0, 0);
		}
		if (Slot()) View(mo, "6 THEN the yard's stand with the door, from a slant of 40 degrees", (2330, 2668 + OFF), 40, 6);
		if (Slot()) View(mo, "6 THEN the yard's stand with the door, from the pocket's east end", (2600, 2690 + OFF), 165, 4);
		// --- 7: the low road's mouth NOW, forty years on, under the slide the path goes up (Vadim's note of 2026-12-18):
		// from MAP07's note's spot, NOW and THEN; close NOW
		if (Slot()) View(mo, "7 NOW the ravine's east end from the floor: the mouth fallen in, the path over the slide", (470, 2540), 0, 0);
		if (Slot()) View(mo, "7 THEN the ravine's east end from the same spot: the low road's mouth", (470, 2540 + OFF), 0, 0);
		if (Slot()) View(mo, "7 NOW the mouth close: the north jamb, the fill, the plate hanging, the heap", (650, 2540), 5, -8);
		if (Slot()) Done();
	}

	// MAP22's rest stands in the open, and its sawhorses' legs are no bodies (tools/dress28.py, rest): he, 32 wide, fits
	// nowhere where he would touch one of them (x within 26 of the rail's ends, from the rail's face at y 977 to the wall)
	void NobodyAmongTheLegs(Actor mo)
	{
		mo.SetOrigin((256, OFF22 + 945, 48), false);
		int tried, among, free;
		for (int x = 160; x <= 352; x += 2) for (int y = 940; y <= 990; y++)
		{
			bool fits = mo.CheckMove((x, OFF22 + y), PCM_DROPOFF);
			bool legs = y + 16 > 977 && ((x + 16 > 193 && x - 16 < 219) || (x + 16 > 293 && x - 16 < 319));
			tried++;
			if (fits && legs) among++;
			if (fits && !legs) free++;
		}
		Console.Printf("AJARTEST restLegsOutOfReach=%d of %d spots among the legs %d, free before the rest %d", among == 0 && free > 500, tried, among, free);
	}

	void Views22(Actor mo)
	{
		if (Seg(15)) {}
		if (At()) NobodyAmongTheLegs(mo);
		if (At()) View(mo, "6 MAP22 THEN the fitters' stand from the west, along the wall", (104, OFF22 + 950), 8, -4);
		if (Slot()) View(mo, "6 MAP22 THEN the fitters' stand from inside the pocket", (150, OFF22 + 940), 22, -8);
		if (Slot()) View(mo, "6 MAP22 THEN the fitters' stand from the front, off the bus's roof", (256, OFF22 + 922), 90, 50);
		if (Slot()) View(mo, "6 MAP22 THEN the fitters' stand from a slant of 40 degrees", (150, OFF22 + 936), 35, 6);
		if (Slot()) View(mo, "6 MAP22 THEN the fitters' stand from the pocket's east end, back west", (330, OFF22 + 945), 160, 0);
		if (Slot()) Done();
	}
}
