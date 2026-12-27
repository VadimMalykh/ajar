// The bus's doorways (task bus-doorways, 2026-12-26; PLAN.md, "Look: MAP28", "The bus's doorways"): every fixed doorway's
// end in a bus's side, on every map with the bus, from the same two spots before each: straight on from about 200 before
// the bus's face, and close from one side, eye height. MODE 61 on MAP10, MAP22, MAP28, MAP29, MAP30 (tools/busdoor_shots.sh;
// the cfg is one for all: tools/smoke_BUSDOOR.cfg, a shot every 70 tics). The spots are taken from the doorway's portal
// line (its id), so nothing here changes when a map moves. Monsters are cleared first; nothing is checked.
// MODE 62 on MAP28 and MAP29 (the same cfg): the doorways with a shutter, shut as the level starts and then open (MAP28: and shut again; MAP29:
// the clocked door's leaf hung, the night's light), each also close from the other side and from along the road.

class BusDoorTest : EventHandler
{
	int tic, cur, viewN;
	bool finished;

	int Mode() { return CVar.GetCVar("ajar_autotest").GetInt(); }
	bool Shutters() { return Mode() == 62 && (level.mapname ~== "MAP28" || level.mapname ~== "MAP29"); }
	bool Testing() { return Mode() == 61 || Shutters(); }
	bool Seg(int n) { bool now = tic >= cur && tic < cur + n; cur += n; return now; }
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	void Put(Actor mo, string what, Vector2 p, double ang, double pitch)
	{
		mo.SetOrigin((p, level.PointInSector(p).floorplane.ZatPoint(p)), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		Info(String.Format("view %d @%d: %s", viewN++, tic, what));
	}

	// the doorway's end whose portal line is `id`, `deep` behind the bus's face, that face looking along `facing` (270 a
	// south face, 90 a north one): two views of 70 tics, from `far` before the face, and close from its left
	void Door(Actor mo, string what, int id, double deep, double facing, double far = 200, int views = 2)
	{
		for (int k = 0; k < views; k++)
		{
			Seg(69);
			if (!Seg(1)) continue;
			let it = level.CreateLineIdIterator(id);
			int n = it.Next();
			if (n < 0) { Info("NO LINE " .. id); viewN++; continue; }
			Vector2 mid = (level.lines[n].v1.p + level.lines[n].v2.p) / 2;
			Vector2 face = mid + Actor.AngleToVector(facing, deep);
			if (k == 0) Put(mo, what .. ", straight on", face + Actor.AngleToVector(facing, far), facing + 180, 0);
			else
			{
				Vector2 p = face + (k == 3 ? Actor.AngleToVector(facing, 150) - Actor.AngleToVector(facing + 90, 170)
				                           : Actor.AngleToVector(facing, 58) + Actor.AngleToVector(facing + 90, k == 1 ? 44 : -44));
				Vector2 d = face - Actor.AngleToVector(facing, 8) - p;
				Put(mo, what .. (k == 1 ? ", close, from the side" : k == 2 ? ", close, from the other side" : ", from along the road"), p, VectorAngle(d.x, d.y), 4);
			}
		}
	}

	void LinesRun(int minute = 12 * 60)              // MAP28: at noon lines 2 and 5 run: their blinds up
	{
		let it = ThinkerIterator.Create("NightClock");
		NightClock c;
		while (c = NightClock(it.Next())) { c.minute = minute; c.going = false; }
	}

	void ShutterViews(Actor mo, String how, int views = 4)
	{
		if (level.mapname ~== "MAP28")
		{
			Door(mo, "MAP28 THEN, LINE 2, " .. how, 200, 28, 270, 200, views);
			Door(mo, "MAP28 THEN, LINE 5, " .. how, 199, 28, 270, 200, views);
		}
		else Door(mo, "MAP29 THEN, door 4, " .. how, 253, 16, 270, 200, views);
	}

	override void WorldTick()
	{
		if (!Testing() || finished) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		if (tic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.player.health = mo.health = 1000;
			mo.bInvisible = true;
			Array<Actor> gone;
			let it = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(it.Next()))
			{
				if (!a.player && (a.bIsMonster || a.bMissile)) gone.Push(a);
			}
			if (level.mapname ~== "MAP28" && !Shutters()) LinesRun();
			for (int i = 0; i < gone.Size(); i++) gone[i].Destroy();
		}
		Console.MidPrint(smallfont, "");             // (no message over the pictures)
		cur = 2;
		Seg(156);                                    // (a blind takes about a second and a half to go up)
		if (Shutters())
		{
			ShutterViews(mo, "shut");
			Seg(20);                                 // (the last picture is taken 53 tics after its view; 210 in all: the cfg takes one every 70)
			Seg(40);
			if (Seg(1))
			{
				if (level.mapname ~== "MAP28") LinesRun();
				else { Map29.Get().OpenDoorway(); Map29.Get().ShowLeaf(); }
			}
			Seg(149);
			ShutterViews(mo, "open");
			if (level.mapname ~== "MAP28")           // ... and the blinds down again, as at the start (23.45)
			{
				Seg(60);
				if (Seg(1)) LinesRun(23 * 60 + 45);
				Seg(149);
				ShutterViews(mo, "shut again", 2);
			}
		}
		else if (level.mapname ~== "MAP28")
		{
			Door(mo, "MAP28 THEN, LINE 2 to the theatre", 200, 28, 270);
			Door(mo, "MAP28 THEN, LINE 5 to the station", 199, 28, 270);
		}
		else if (level.mapname ~== "MAP22")
		{
			Door(mo, "MAP22 THEN, bus 10 door 1 to the hotel", 151, 16, 270);
			Door(mo, "MAP22 NOW, bus 10 door 1 to the hotel", 160, 16, 270);
			Door(mo, "MAP22 THEN, bus 10 door 5 to the station", 152, 16, 270);
			Door(mo, "MAP22 NOW, bus 10 door 5 to the station", 161, 16, 270);
			Door(mo, "MAP22 THEN, bus 10 door 8 to bus 20", 154, 16, 90);
			Door(mo, "MAP22 NOW, bus 10 door 8 to bus 20", 153, 16, 90);
			Door(mo, "MAP22 THEN, bus 20 door 1 to bus 10", 254, 16, 270);
			Door(mo, "MAP22 NOW, bus 20 door 1 to bus 10", 253, 16, 270);
			Door(mo, "MAP22 THEN, bus 20 door 2 to the theatre", 156, 16, 270, 160);
			Door(mo, "MAP22 NOW, bus 20 door 2 to the theatre", 155, 16, 270, 160);
			Door(mo, "MAP22 THEN, bus 20 door 4 to the planetarium", 158, 16, 90);
			Door(mo, "MAP22 NOW, bus 20 door 4 to the planetarium", 157, 16, 90);
		}
		else if (level.mapname ~== "MAP30")
		{
			Door(mo, "MAP30 NOW, doorway 1", 151, 72, 270);
			Door(mo, "MAP30 AFTER, doorway 1", 251, 72, 270);
			Door(mo, "MAP30 NOW, doorway 2", 152, 72, 270);
			Door(mo, "MAP30 THEN, doorway 2", 252, 72, 270);
			Door(mo, "MAP30 THEN, doorway 3", 153, 72, 270);
			Door(mo, "MAP30 BEFORE, doorway 3", 253, 72, 270);
		}
		else if (level.mapname ~== "MAP10")
		{
			Door(mo, "MAP10 NOW, bus 10 door 1", 151, 16, 270);
			Door(mo, "MAP10 NOW, bus 10 door 5", 152, 16, 270);
			Door(mo, "MAP10 NOW, bus 10 door 8", 153, 16, 90);
			Door(mo, "MAP10 NOW, bus 20 door 1", 253, 16, 270);
			Door(mo, "MAP10 NOW, bus 20 door 2", 155, 16, 270, 160);
			Door(mo, "MAP10 NOW, bus 20 door 4", 154, 16, 90);
		}
		else if (level.mapname ~== "MAP29")
		{
			Door(mo, "MAP29 NOW, bus 10 door 4, the turn's", 153, 16, 270);
			Door(mo, "MAP29 THEN, bus 10 door 4, the turn's", 253, 16, 270);
		}
		Seg(69);
		if (Seg(1)) { Info("views done"); finished = true; }
	}
}
