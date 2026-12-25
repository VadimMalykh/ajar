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
	bool InRoom(Vector3 p) { return p.y > 992 && p.y < 1328 && p.x > 96 && p.x < 416 && p.z >= LAND - 1 && p.z < LAND + 1; }
	bool InYard(Vector3 p) { return p.x > -512 && p.x < 512 && p.y > 544 && p.y < 992; }
	void Place(Actor mo, double x, double y, double z, double ang)
	{
		mo.SetOrigin((x, y, z), false);
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
		heading = mo.angle = ang;
		mo.pitch = 0;
		age = still = 0;
		high = z;
		strayed = false;
		going = true;
	}
	// a tic of the run; true once it is over: on the yard's ground, at rest, back in the room, or after 90 tics
	bool Running(Actor mo, bool ground = true)
	{
		let pp = PlayerPawn(mo);
		age++;
		high = max(high, mo.pos.z);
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
			256, 1300, LAND, 262,
			256, 1300, LAND, 278,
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
