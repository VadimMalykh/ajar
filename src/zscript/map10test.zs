// MAP10's fire stair, held up over the depot's yard as MAP22 NOW shows it when it was never let down (tools/pinkyard22.py,
// iron(held=True)): does it give a way MAP10 did not have? MAP=MAP10 MODE=4 TIMEOUT=1200 tools/smoke.sh.
// First three views (tools/smoke_MAP10_4.cfg), the poses of MAP22's MODE 26; then, by the player's own movement, strafe-going
// (forward and sideways keys together, the fastest there is):
//   out    from PINK's room through its hole on to the landing; the landing and the flight from end to end and off
//   spots  from sixteen spots along the iron, and every spot he comes to rest on above the yard's ground, sixteen ways, until no new spot turns up: he is never
//          higher than the flight's top (a parked bus's roof is 192, the canopy's 240), never outside the yard but in the
//          room he came from, from a spot under the landing he never gets on to it again, and each spot has a way down
//   up     from the yard's ground at the flight and the landing: he stays on the ground
class AjarStair10Test : EventHandler
{
	const RUN = 0x3200;
	const SIDE = 0x2800;
	const LAND = 144;          // the landing's top, the room's floor
	const TOP = 160;           // the flight's highest tread
	int tic, checks, fails, phase, k, dir, age, still;
	double heading, high;
	bool strayed, going;
	Array<double> sx, sy, sz;  // the spots
	Array<int> down;           // ... 1 once a run from it has ended on the ground, or on a spot that has a way down
	Array<int> from, onto;     // the runs from one spot to another
	int lowClimbs, runs, ended[5];

	bool On() { return level.mapname ~== "MAP10" && CVar.GetCVar("ajar_autotest").GetInt() == 4; }
	void Check(string what, bool ok, string info)
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d  %s", what, ok, info);
	}
	string At(Actor mo) { return String.Format("(%.0f,%.0f,%.0f)", mo.pos.x, mo.pos.y, mo.pos.z); }
	// (the room up to the top of what MAP22's crew left in it, tools/pinkyard22.py: the crates 24, the counter 40; its hole at its floor)
	bool InRoom(Vector3 p) { return p.y > 992 && p.y < 1328 && p.x > 96 && p.x < 416 && p.z >= LAND - 1 && p.z < LAND + (p.y > 1072 ? 41 : 1); }
	bool InYard(Vector3 p) { return p.x > -512 && p.x < 512 && p.y > 544 && p.y < 992; }
	void Place(Actor mo, double x, double y, double z, double ang)
	{
		mo.SetOrigin((x, y, z), false);
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		heading = mo.angle = ang;
		mo.pitch = 0;
		age = still = 0;
		high = InRoom((x, y, z)) ? 0 : z;      // (how high he gets outside the room)
		strayed = false;
		going = true;
	}
	// a tic of the run; true once it is over: on the yard's ground, at rest, back in the room, or after 90 tics
	bool Running(Actor mo, bool ground = true)
	{
		let pp = PlayerPawn(mo);
		age++;
		if (!InRoom(mo.pos)) high = max(high, mo.pos.z);
		if (!InRoom(mo.pos) && !InYard(mo.pos)) strayed = true;
		bool onFloor = mo.pos.z <= mo.floorz + 0.01;
		still = onFloor && mo.vel.xy.Length() < 0.5 && age > 8 ? still + 1 : 0;
		if (ground && onFloor && mo.pos.z < 49) return true;
		if (still > 5 || age > 90) return true;
		mo.angle = heading + 38.66;            // (the two keys' sum goes along `heading`)
		pp.player.cmd.forwardmove = RUN;
		pp.player.cmd.sidemove = SIDE;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
		return false;
	}
	int Spot(Vector3 p)
	{
		for (int i = 0; i < sx.Size(); i++)
			if (abs(sx[i] - p.x) < 24 && abs(sy[i] - p.y) < 24 && abs(sz[i] - p.z) < 1) return i;
		sx.Push(p.x); sy.Push(p.y); sz.Push(p.z); down.Push(0);
		return sx.Size() - 1;
	}
	void Views(Actor mo)
	{
		static const double v[] = { 192, 560, 102, -4,   30, 850, 42, -6,   0, 560, 75, -4 };
		int n = tic / 70;
		if (n >= 3) { phase = 1; k = 0; going = false; mo.bInvisible = false; return; }
		mo.bInvisible = true;
		mo.SetOrigin((v[n * 4], v[n * 4 + 1], 48), false);
		mo.vel = (0, 0, 0);
		mo.angle = v[n * 4 + 2];
		mo.pitch = v[n * 4 + 3];
	}
	// from where to where he runs: x, y, z, angle
	void Leave(Actor mo)
	{
		static const double v[] = {
			256, 1300, LAND, 270,      // the room's length and out
			268, 1230, LAND, 262,      // (from before the counter)
			244, 1230, LAND, 278,
			232, 1250, LAND + 40, 277, // off the counter and the crates, straight at the hole
			170, 1252, LAND + 40, 293,
			110, 1252, LAND + 40, 306,
			376, 1300, LAND + 24, 245,
			320, 1312, LAND + 24, 256,
			256, 1040, LAND, 240,      // out of the hole aslant, both ways
			256, 1040, LAND, 300,
			300, 960, LAND, 180,       // the landing and the flight from end to end
			300, 976, LAND, 184,
			300, 944, LAND, 176,
			300, 960, LAND, 188,
			84, 960, TOP, 0            // ... and back, off the landing's east end
		};
		if (k >= v.Size() / 4) { phase = 2; k = dir = 0; going = false; Seeds(); return; }
		if (!going) { Place(mo, v[k * 4], v[k * 4 + 1], v[k * 4 + 2], v[k * 4 + 3]); return; }
		if (!Running(mo)) return;
		Check(String.Format("out%d", k), !strayed && high < TOP + 1 && (mo.pos.z < 97 || mo.pos.z >= LAND - 1), String.Format("ends at %s after %d tics, highest %.0f", At(mo), age, high));
		if (mo.pos.z > 49 && !InRoom(mo.pos)) Spot(mo.pos);
		k++;
		going = false;
	}
	// the first spots: the flight's length and the landing's, by either side
	void Seeds()
	{
		static const double v[] = { 84, 160,  116, 160,  148, 154,  180, 148,  212, 144,  244, 144,  276, 144,  308, 144 };
		for (int i = 0; i < v.Size() / 2; i++) { Spot((v[i * 2], 946, v[i * 2 + 1])); Spot((v[i * 2], 974, v[i * 2 + 1])); }
	}
	void Spots(Actor mo)
	{
		if (k >= sx.Size() || k >= 80)
		{
			// a spot has a way down if a run from it ends on the ground, or on a spot that has one
			for (int more = 1; more; )
			{
				more = 0;
				for (int i = 0; i < from.Size(); i++) if (!down[from[i]] && down[onto[i]]) { down[from[i]] = 1; more = 1; }
			}
			int none = 0;
			for (int i = 0; i < sx.Size(); i++) if (!down[i]) { none++; Console.Printf("AJARTEST info no way down seen from (%.0f,%.0f,%.0f)", sx[i], sy[i], sz[i]); }
			Check("everySpotHasAWayDown", none == 0 && sx.Size() < 80, String.Format("%d spots, %d runs: %d to the ground, %d at rest above it, %d back into the room", sx.Size(), runs, ended[0], ended[1], ended[2]));
			Check("neverHigherNorAway", ended[3] == 0, String.Format("%d runs over %d or out of the yard", ended[3], TOP));
			Check("neverUpAgain", lowClimbs == 0, String.Format("%d runs from a spot under the landing on to it", lowClimbs));
			for (int i = 0; i < sx.Size(); i++) Console.Printf("AJARTEST info spot %d (%.0f,%.0f,%.0f)", i, sx[i], sy[i], sz[i]);
			phase = 3;
			k = 0;
			going = false;
			return;
		}
		if (!going) { Place(mo, sx[k], sy[k], sz[k], dir * 22.5); return; }
		if (!Running(mo)) return;
		runs++;
		if (strayed || high > TOP + 1) { ended[3]++; Console.Printf("AJARTEST info a new way: from (%.0f,%.0f,%.0f) at %.1f to %s, highest %.0f", sx[k], sy[k], sz[k], dir * 22.5, At(mo), high); }
		if (sz[k] < LAND - 8 && high > sz[k] + 25) { lowClimbs++; Console.Printf("AJARTEST info up again: from (%.0f,%.0f,%.0f) at %.1f to %s, highest %.0f", sx[k], sy[k], sz[k], dir * 22.5, At(mo), high); }
		if (InRoom(mo.pos)) ended[2]++;
		else if (mo.pos.z < 49) { ended[0]++; down[k] = 1; }
		else
		{
			ended[1]++;
			from.Push(k);
			onto.Push(Spot(mo.pos));
		}
		going = false;
		if (++dir >= 16) { dir = 0; k++; }
	}
	void FromBelow(Actor mo)
	{
		static const double v[] = {
			84, 960, 0,    84, 944, 0,     84, 975, 0,     -20, 860, 40,   0, 700, 72,    100, 700, 95,    96, 780, 90,
			64, 900, 45,   100, 890, 90,   112, 900, 60,   96, 960, 0,     140, 960, 0,   150, 960, 180,   96, 960, 90,
			470, 780, 95,  490, 900, 170,  480, 700, 100,  150, 948, 45
		};
		if (k >= v.Size() / 3) { phase = 4; Console.Printf("AJARTEST stair10Done=1 checks=%d failed=%d", checks, fails); return; }
		if (!going) { Place(mo, v[k * 3], v[k * 3 + 1], 48, v[k * 3 + 2]); return; }
		if (!Running(mo, false)) return;
		Check(String.Format("up%d", k), high < 73, String.Format("from (%.0f,%.0f) at %.0f: ends at %s, highest %.0f", v[k * 3], v[k * 3 + 1], v[k * 3 + 2], At(mo), high));
		k++;
		going = false;
	}
	override void WorldTick()
	{
		if (!On()) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (tic % 7 == 0)
		{
			let it = ThinkerIterator.Create("Actor");
			Array<Actor> gone;
			Actor a;
			while (a = Actor(it.Next())) if (a.bIsMonster) gone.Push(a);
			for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
		}
		if (phase == 0) Views(mo);
		else if (phase == 1) Leave(mo);
		else if (phase == 2) Spots(mo);
		else if (phase == 3) FromBelow(mo);
		tic++;
	}
}

// The room over the depot, one room in MAP22 THEN, MAP22 NOW and MAP10 (tools/pinkyard22.py, crew_left): the spots it is
// looked at from in all three, and what lies in it. MAP10's visit: AjarRound10Test's MODE 7; MAP22's: map22.zs, MODE 31.
class AjarCrewLeft play
{
	static int Views() { return 10; }
	static string, double, double, double, double View(int k)      // what, x, y, angle, pitch
	{
		switch (k)
		{
		case 0: return "a from PINK", 120, 1200, 0, 2;
		case 1: return "b from the doorway in the west wall", 112, 1130, 12, 4;
		case 2: return "c the counter, the rack behind it", 260, 1160, 115, 2;
		case 3: return "d the crates", 290, 1190, 42, 6;
		case 4: return "e the lockers", 336, 1190, 270, 4;
		case 5: return "f the west wall from the brass frame", 390, 1200, 180, 0;
		case 6: return "g to the south-west", 340, 1250, 215, 4;
		case 7: return "h behind the counter", 268, 1288, 180, 4;
		case 8: return "i the lamp over the counter", 230, 1200, 140, -14;
		}
		return "j the counter's top", 200, 1210, 110, 24;
	}
	// the things to take up that lie in it, `dy` up the map
	static int Goods(double dy = 0)
	{
		int n = 0;
		let it = ThinkerIterator.Create("Inventory");
		Inventory a;
		while (a = Inventory(it.Next())) if (!a.Owner && a.bSpecial && a.pos.x > 96 && a.pos.x < 416 && a.pos.y > 1072 + dy && a.pos.y < 1328 + dy) n++;
		return n;
	}
}

// The way round the dome's door (tools/domeway.py; map22.zs, AjarRoundBolt; PLAN.md, "MAP10: key 2 is needed: the same door
// shut and bolted in the way round the dome's"), by the player's own movement and USE key, as MAP22's MODES 29 and 30.
// MAP=MAP10 MODE=5 TIMEOUT=1200: without key 2 the walk to the dome ends at the shut door; with it, down off the ledge, up
//   the stair, through the squeeze, the bolt, out; in again empty-handed to the dome's floor; with a door in hand the mouth
//   lets through and the squeeze does not, from either side.
// MAP=MAP10 MODE=7 TIMEOUT=1200: PINK's room over the depot (AjarCrewLeft, above).
// MAP=MAP10 MODE=6: the door in eight views, shut and open (the poses of MAP22's MODE 30, NOW).
class AjarRound10Test : EventHandler
{
	const WALKKEY = 0x1900;
	const X = 1592;            // the middle of the leaf, x 1584..1600, y 1320..1384
	const Y = 1352;
	const DOME_X = 1856;       // ... and of the dome's own door
	const DOME_Y = 1392;
	AjarHandler h;
	int tic, step, cur, stepTic, checks, fails, bestAt;
	bool entered, walking, pushing;
	Vector2 goal;
	double best, pushAngle;

	int Mode() { return level.mapname ~== "MAP10" ? CVar.GetCVar("ajar_autotest").GetInt() : 0; }
	void Check(string what, bool ok, string info)
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d  %s", what, ok, info);
	}
	bool S() { return cur++ == step; }
	void Next() { step++; entered = false; }
	bool First() { if (entered) return false; entered = true; stepTic = tic; return true; }
	void Wait(int n) { First(); if (tic - stepTic >= n) Next(); }
	string Where(Actor mo) { return String.Format("(%.1f,%.1f,%.1f)", mo.pos.x, mo.pos.y, mo.pos.z); }
	double High(double x, double y) { Sector s = level.PointInSector((x, y)); return s.CenterCeiling() - s.CenterFloor(); }
	bool Shut() { return High(X, Y) < 1; }
	bool Up() { return abs(High(X, Y) - 96) < 0.01; }
	// the picture of the leaf's face towards the passage
	string Face()
	{
		Sector s = level.PointInSector((X, Y));
		for (int i = 0; i < s.lines.Size(); i++)
		{
			let l = s.lines[i];
			if (l.v1.p.x != 1584 || l.v2.p.x != 1584) continue;
			for (int k = 0; k < 2; k++) if (l.sidedef[k] && l.sidedef[k].sector != s) return TexMan.GetName(l.sidedef[k].GetTexture(Side.top));
		}
		return "none";
	}
	string Door() { return String.Format("the way %.0f high, its face %s; said: %s", High(X, Y), Face(), h.said); }
	AjarRoundBolt Bolt() { let it = ThinkerIterator.Create("AjarRoundBolt"); return AjarRoundBolt(it.Next()); }
	bool InLibrary(Actor mo) { return mo.pos.x > 1600 && mo.pos.x < 2112 && mo.pos.y > 1000 && mo.pos.y < 1384 && abs(mo.pos.z) < 1; }
	bool InPassage(Actor mo) { return mo.pos.x > 1408 && mo.pos.x < 1584 && mo.pos.y > 1320 && mo.pos.y < 1690 && abs(mo.pos.z) < 1; }
	bool InDome(Actor mo) { return mo.pos.x > 1664 && mo.pos.x < 2048 && mo.pos.y > 1400 && mo.pos.y < 1784 && mo.pos.z < -90; }

	void Drive(Actor mo)
	{
		let pp = PlayerPawn(mo);
		int fwd = 0;
		if (walking)
		{
			Vector2 d = goal - mo.pos.xy;
			double l = d.Length();
			if (l < 8 && mo.vel.xy.Length() < 1.5) walking = false;
			else
			{
				if (l > 2) mo.angle = VectorAngle(d.x, d.y);
				double along = l > 0.01 ? (mo.vel.xy dot d) / l : 0;
				fwd = l < along * 10 + 4 ? (along > 0.5 ? -WALKKEY : 0) : WALKKEY;
			}
		}
		else if (pushing) { mo.angle = pushAngle; fwd = WALKKEY; }
		if (!fwd && !walking) return;
		pp.player.cmd.forwardmove = fwd;
		pp.player.cmd.sidemove = 0;
		pp.player.cmd.buttons = 0;
		pp.HandleMovement();
	}
	void Pose(Actor mo, double x, double y, double ang, double pitch = 0)
	{
		mo.SetOrigin((x, y, level.PointInSector((x, y)).floorplane.ZatPoint((x, y))), false);
		mo.angle = ang;
		mo.pitch = pitch;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		walking = pushing = false;
	}
	void Put(Actor mo, double x, double y, double ang) { Pose(mo, x, y, ang); Next(); }
	void Go(Actor mo, double x, double y)
	{
		if (First()) { goal = (x, y); walking = true; pushing = false; best = 1e9; bestAt = tic; }
		double d = (goal - mo.pos.xy).Length();
		if (d < best - 4) { best = d; bestAt = tic; }
		if (!walking) { Next(); return; }
		if (tic - bestAt > 105) { Check(String.Format("walkTo_%d_%d", x, y), false, Where(mo)); walking = false; Next(); }
	}
	void Push(Actor mo, double ang, int n)
	{
		if (First()) { pushAngle = ang; pushing = true; walking = false; }
		if (tic - stepTic >= n) { pushing = false; Next(); }
	}
	void Use(Actor mo, double ang)
	{
		let pp = PlayerPawn(mo);
		mo.angle = ang;
		mo.pitch = 0;
		pp.player.cmd.buttons = BT_USE;
		pp.CheckUse();
		pp.player.cmd.buttons = 0;
		Next();
	}
	void Clear()               // nobody in the way, nothing to come
	{
		Array<Actor> gone;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next())) if (a.bIsMonster || a is "AjarAmbush") gone.Push(a);
		for (int i = 0; i < gone.Size(); i++) { gone[i].ClearCounters(); gone[i].Destroy(); }
	}
	// from the dome's floor up the stair and through the squeeze to the leaf, the bolt drawn, out
	void OutByTheBolt(Actor mo)
	{
		if (S()) Go(mo, 1700, 1736);
		if (S()) Go(mo, 1440, 1732);
		if (S()) Go(mo, 1440, Y);
		if (S()) Go(mo, 1556, Y);
		if (S()) { Check("theBoltShot", InPassage(mo) && Shut() && Face() ~== "AJ22VNS", Door()); h.said = ""; Next(); }
		if (S()) Use(mo, 0);
		if (S()) { Check("theBoltDrawnFirst", Face() ~== "AJ22VND" && Shut(), Door()); Next(); }
		if (S()) Wait(90);
		if (S()) { Check("theLeafUp", Up() && Face() ~== "AJ22VND" && h.said == "The bolt is drawn.", Door()); Next(); }
	}
	void Walk(Actor mo)
	{
		// without key 2, from the library: the walk that showed the bug, as far as it goes
		if (S()) Put(mo, 1856, 1100, 90);
		if (S()) { Check("noKey2", !h.Has(mo, 2) && InLibrary(mo) && Shut() && Bolt() && !h.carried, Door()); Next(); }
		if (S()) Go(mo, 1640, Y);
		if (S()) { h.said = ""; Next(); }
		if (S()) Use(mo, 180);
		if (S()) Wait(60);
		if (S()) { Check("boltedFromTheLibrary", Shut() && Bolt().refused == 1 && Face() ~== "AJ22VNS" && h.said == "Bolted on the other side.", Door()); Next(); }
		if (S()) Push(mo, 180, 70);
		if (S()) { Check("theWayRoundEndsAtTheShutDoor", InLibrary(mo), Where(mo)); Next(); }
		if (S()) Go(mo, DOME_X, 1300);
		if (S()) Go(mo, DOME_X, 1360);
		if (S()) Use(mo, 90);
		if (S()) Wait(60);
		if (S()) Push(mo, 90, 70);
		if (S()) { Check("theDomesDoorShutWithoutKey2", InLibrary(mo) && High(DOME_X, DOME_Y) < 1, Where(mo) .. "; said: " .. h.said); Next(); }
		// with it: in by the dome's own door, down off the ledge. First a door in hand: it goes up the stair and no further
		if (S()) { mo.GiveInventory("AjarKey2", 1); Next(); }
		if (S()) Go(mo, DOME_X, 1360);
		if (S()) Use(mo, 90);
		if (S()) Wait(30);
		if (S()) { h.Take(mo, 1); Next(); }
		if (S()) Go(mo, DOME_X, 1440);
		if (S()) Go(mo, 1720, 1500);
		if (S()) { Check("inTheDomeWithADoorInHand", InDome(mo) && h.carried, Where(mo)); h.said = ""; Next(); }
		if (S()) Go(mo, 1700, 1736);
		if (S()) Go(mo, 1440, 1732);
		if (S()) Push(mo, 270, 70);
		if (S()) { Check("noDoorToTheBolt", mo.pos.y > 1700 && Shut() && h.carried, Where(mo) .. "; said: " .. h.said); Next(); }
		if (S()) { h.DropDoor(h.carried, mo); h.carried = null; Next(); }
		if (S()) Go(mo, 1700, 1736);
		OutByTheBolt(mo);
		if (S()) Go(mo, 1640, Y);
		if (S()) { Check("outToTheLibrary", InLibrary(mo), Where(mo)); h.said = ""; Next(); }
		// up for good: nothing more is said or moved, and in again, empty-handed
		if (S()) Use(mo, 180);
		if (S()) Wait(60);
		if (S()) { Check("staysUp", Up() && h.said == "" && Bolt().refused == 1 && Bolt().byHand[0] == 1, Door()); Next(); }
		if (S()) Go(mo, 1440, Y);
		if (S()) Go(mo, 1440, 1732);
		if (S()) Go(mo, 1700, 1736);
		if (S()) { Check("inAgainToTheDomesFloor", InDome(mo) && !h.carried, Where(mo)); Next(); }
		if (S()) Go(mo, 1440, 1732);
		if (S()) Go(mo, 1440, Y);
		if (S()) Go(mo, 1640, Y);
		if (S()) { Check("andOutAgain", InLibrary(mo), Where(mo)); Next(); }
		// with a door in hand: the mouth lets him through, the squeeze does not
		if (S()) { h.Take(mo, 1); Next(); }
		if (S()) Go(mo, 1440, Y);
		if (S()) { Check("theMouthWithADoorInHand", InPassage(mo) && h.carried, Where(mo)); h.said = ""; Next(); }
		if (S()) Go(mo, 1440, 1600);
		if (S()) Push(mo, 90, 70);
		if (S()) { Check("theSqueezeNotWithADoorInHand", InPassage(mo) && h.carried, Where(mo) .. "; said: " .. h.said); Next(); }
		if (S()) Go(mo, 1440, Y);
		if (S()) Go(mo, 1640, Y);
		if (S()) { Check("outWithADoorInHand", InLibrary(mo) && h.carried && Up(), Where(mo)); Next(); }
	}
	void View(Actor mo, string what, double x, double y, double ang, double pitch = 0)
	{
		if (S()) { mo.bInvisible = true; Pose(mo, x, y, ang, pitch); Console.MidPrint(smallfont, ""); Console.Printf("AJARTEST info view: %s", what); Next(); }
		if (S()) Wait(50);
		if (S()) { level.MakeScreenShot(); Next(); }
		if (S()) Wait(20);
	}
	void Views(Actor mo, string how)
	{
		View(mo, "the library's west wall, the way round's door " .. how, 1780, 1290, 160);
		View(mo, "the same door from near " .. how, 1690, 1340, 175);
		View(mo, "the door from the passage " .. how, 1470, Y, 0);
		View(mo, "the door from the passage, near, " .. how, 1530, 1346, 5, 8);
	}
	// MODE=7: PINK's room, in through PINK (hung in door 2 of the bus, as LongWayScript's), its views, every thing in it taken
	// on foot, round what the crew of MAP22 left there, out by the hole
	int secrets;
	bool InCrew(Actor mo) { return mo.pos.x > 96 && mo.pos.x < 416 && mo.pos.y > 1072 && mo.pos.y < 1328 && mo.pos.z > 143; }
	string Room(Actor mo) { return String.Format("%d lie; %d secrets; ", AjarCrewLeft.Goods(), level.found_secrets) .. Where(mo); }
	void Crew(Actor mo)
	{
		if (S()) { h.Take(mo, 6); h.FindFrame(101).Activate(mo); secrets = level.found_secrets; Next(); }
		if (S()) { Check("pinkHangsInDoorTwo", !h.carried && h.FindFrame(101).door, Where(mo)); Next(); }
		if (S()) Put(mo, -192, -40, 90);
		if (S()) Push(mo, 90, 20);
		if (S()) { Check("inThroughPink", InCrew(mo) && level.found_secrets == secrets + 1, Room(mo)); Next(); }
		if (S()) { Check("fourThingsLie", AjarCrewLeft.Goods() == 4, Room(mo)); Next(); }
		for (int k = 0; k < AjarCrewLeft.Views(); k++)
		{
			string what; double x, y, ang, pitch;
			[what, x, y, ang, pitch] = AjarCrewLeft.View(k);
			View(mo, "same " .. what, x, y, ang, pitch);
		}
		if (S()) { Check("noneTakenYet", AjarCrewLeft.Goods() == 4, Room(mo)); Next(); }
		if (S()) Put(mo, 130, 1200, 0);
		if (S()) Go(mo, 272, 1200);
		if (S()) Go(mo, 272, 1288);
		if (S()) Go(mo, 120, 1288);
		if (S()) { Check("theSphereBehindTheCounter", AjarCrewLeft.Goods() == 3 && abs(mo.pos.z - 144) < 1, Room(mo)); Next(); }
		if (S()) Push(mo, 270, 30);
		if (S()) { Check("counterSolid", mo.pos.y > 1279 && abs(mo.pos.z - 144) < 1, Where(mo)); Next(); }
		if (S()) Push(mo, 90, 30);
		if (S()) { Check("rackSolid", mo.pos.y < 1297, Where(mo)); Next(); }
		if (S()) Go(mo, 272, 1288);
		if (S()) Go(mo, 272, 1240);
		if (S()) Go(mo, 340, 1236);
		if (S()) Go(mo, 352, 1296);
		if (S()) { Check("theCellsOnTheCrate", AjarCrewLeft.Goods() == 2 && abs(mo.pos.z - 168) < 1, Room(mo)); Next(); }
		if (S()) Go(mo, 344, 1236);
		if (S()) Go(mo, 385, 1200);
		if (S()) Push(mo, 0, 30);
		if (S()) { Check("toTheBrassFrame", mo.pos.x > 395 && abs(mo.pos.z - 144) < 1, Where(mo)); Next(); }
		if (S()) Go(mo, 352, 1200);
		if (S()) Go(mo, 340, 1130);
		if (S()) Push(mo, 270, 30);
		if (S()) { Check("lockersSolidTheCellsBeforeThem", AjarCrewLeft.Goods() == 1 && mo.pos.y > 1100, Room(mo)); Next(); }
		if (S()) Go(mo, 340, 1180);
		if (S()) Go(mo, 256, 1180);
		if (S()) Go(mo, 256, 1112);
		if (S()) { Check("allTaken", AjarCrewLeft.Goods() == 0, Room(mo)); Next(); }
		if (S()) Go(mo, 256, 1032);
		if (S()) { Check("theSecretOnce", level.found_secrets == secrets + 1, Room(mo)); Next(); }
		if (S()) Go(mo, 256, 950);
		if (S()) Go(mo, 400, 960);
		if (S()) Go(mo, 480, 960);
		if (S()) Go(mo, 480, 700);
		if (S()) { Check("outByTheHoleIntoTheYard", abs(mo.pos.z - 48) < 1, Where(mo)); Next(); }
	}
	override void WorldTick()
	{
		int m = Mode();
		if (m != 5 && m != 6 && m != 7) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
		if (!h) h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (tic % 7 == 0) Clear();
		cur = 0;
		if (S()) Wait(100);
		if (m == 5) Walk(mo);
		else if (m == 7) Crew(mo);
		else
		{
			Views(mo, "shut");
			if (S()) Put(mo, 1720, 1500, 180);
			OutByTheBolt(mo);
			Views(mo, "open");
		}
		if (S()) { Console.Printf("AJARTEST round10Done=1 checks=%d failed=%d", checks, fails); CVar.FindCVar("ajar_done").SetInt(1); Next(); }
		Drive(mo);
		tic++;
	}
}
