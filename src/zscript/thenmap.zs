// One time on the automap: the checks (PLAN.md, "One time on the automap"; the rule is then.zs's,
// AjarThenHandler.ShowTime). The THEN lab's MODE=8 (thentest.zs) and the three times lab's MODE=10
// (beforetest.zs) count with AjarMapCount; MODE=40 below is the same check on any level with an AjarThen thing
// (MAP21 to MAP25: tools/smoke_MAPnn_40.cfg), with nothing of the level's own: AjarThenMapCheck is in the
// gameinfo's AddEventHandlers and does nothing unless ajar_autotest is 40 and the level has an AjarThen.

class AjarMapCount play
{
	static string Name(int t) { return t == 0 ? "NOW" : t == 1 ? "THEN" : t == 2 ? "BEFORE" : t == 3 ? "AFTER" : "?"; }

	// the lines whose two ends lie at time t: all of them, or (drawable) those without ML_DONTDRAW
	static int Lines(AjarThen w, int t, bool drawable = false)
	{
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (w.TimeOf(l.v1.p) != t || w.TimeOf(l.v2.p) != t) continue;
			if (!drawable || !(l.flags & Line.ML_DONTDRAW)) n++;
		}
		return n;
	}

	// the sectors at time t (AjarThenHandler.SectorTime): all, or (shown) those without SECMF_HIDDEN
	static int Sectors(AjarThen w, int t, bool shown = false)
	{
		int n = 0;
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			if (AjarThenHandler.SectorTime(w, s) != t) continue;
			if (!shown || !(s.MoreFlags & Sector.SECMF_HIDDEN)) n++;
		}
		return n;
	}

	// the lines at time t that have been seen (ML_MAPPED)
	static int Mapped(AjarThen w, int t)
	{
		int n = 0;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (w.TimeOf(l.v1.p) == t && w.TimeOf(l.v2.p) == t && (l.flags & Line.ML_MAPPED)) n++;
		}
		return n;
	}

	// "NOW lines 812/812 sectors 120/120, THEN lines 0/812 sectors 0/120": drawable of all, per time
	static string Counts(AjarThen w)
	{
		string s = "";
		for (int t = 0; t < 4; t++)
			if (w.Has(t)) s = s .. String.Format("%s%s lines %d/%d sectors %d/%d", t ? ", " : "", Name(t), Lines(w, t, true), Lines(w, t), Sectors(w, t, true), Sectors(w, t));
		return s;
	}

	// Only time t is drawn: every line at t is drawable but those in `kept` (hidden by the map), no line at any other
	// time is; and so for sectors on the textured automap (secKept: SECMF_HIDDEN by the map).
	static bool OnlyTime(AjarThen w, int t, out Array<int> kept, out Array<int> secKept)
	{
		for (int u = 0; u < 4; u++)
		{
			if (!w.Has(u)) continue;
			int lines = Lines(w, u, true), sectors = Sectors(w, u, true);
			if (u == t && (lines != Lines(w, u) - kept[u] || sectors != Sectors(w, u) - secKept[u])) return false;
			if (u != t && (lines != 0 || sectors != 0)) return false;
		}
		return true;
	}

	// per time, the lines and sectors hidden before the handler's first tic (by the map; or by a test, before it)
	static void Kept(AjarThen w, out Array<int> kept, out Array<int> secKept)
	{
		kept.Clear(); secKept.Clear();
		for (int t = 0; t < 4; t++) { kept.Push(0); secKept.Push(0); }
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			int t = w.TimeOf(l.v1.p);
			if (t == w.TimeOf(l.v2.p) && (l.flags & Line.ML_DONTDRAW)) kept[t]++;
		}
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			int t = AjarThenHandler.SectorTime(w, level.sectors[i]);
			if (t >= 0 && (level.sectors[i].MoreFlags & Sector.SECMF_HIDDEN)) secKept[t]++;
		}
	}

	// the lying keys (no owner) per time (then.zs KeysByTime): "keys NOW 2 (2 special), THEN 1 (0 special)"
	static string KeyCounts(AjarThen w)
	{
		string s = "keys";
		for (int t = 0; t < 4; t++)
		{
			if (!w.Has(t)) continue;
			int n = 0, sp = 0;
			let it = ThinkerIterator.Create("Key");
			Inventory k;
			while (k = Inventory(it.Next())) if (!k.Owner && w.TimeOf(k.pos.xy) == t) { n++; if (k.bSpecial) sp++; }
			s = s .. String.Format("%s %s %d (%d special)", t ? "," : "", Name(t), n, sp);
		}
		return s;
	}

	// no lying key at a time other than t has the pick-up flag (the automap would draw it with am_showkeys_always)
	static bool KeysOnly(AjarThen w, int t)
	{
		let it = ThinkerIterator.Create("Key");
		Inventory k;
		while (k = Inventory(it.Next())) if (!k.Owner && k.bSpecial && w.TimeOf(k.pos.xy) != t) return false;
		return true;
	}

	// the middle of the box of all the level's lines
	static Vector2 Middle()
	{
		double x1 = 1e9, y1 = 1e9, x2 = -1e9, y2 = -1e9;
		for (int i = 0; i < level.vertexes.Size(); i++)
		{
			Vector2 p = level.vertexes[i].p;
			x1 = min(x1, p.x); y1 = min(y1, p.y); x2 = max(x2, p.x); y2 = max(y2, p.y);
		}
		return ((x1 + x2) / 2, (y1 + y2) / 2);
	}

	// the box of the lines at time t ("x1..x2, y1..y2")
	static string Box(AjarThen w, int t)
	{
		double x1 = 1e9, y1 = 1e9, x2 = -1e9, y2 = -1e9;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			if (w.TimeOf(l.v1.p) != t || w.TimeOf(l.v2.p) != t) continue;
			x1 = min(x1, min(l.v1.p.x, l.v2.p.x)); y1 = min(y1, min(l.v1.p.y, l.v2.p.y));
			x2 = max(x2, max(l.v1.p.x, l.v2.p.x)); y2 = max(y2, max(l.v1.p.y, l.v2.p.y));
		}
		return String.Format("x %.0f..%.0f, y %.0f..%.0f", x1, x2, y1, y2);
	}
}

// MODE=40 on a level with an AjarThen thing (MAP21 .. MAP25): only the player's time is drawable at the start; the
// player put at the same spot at each other time, and back; then the automap shots (tools/smoke_MAPnn_40.cfg opens
// the map at about tic 112 with the player at the middle of the level's box, zoomed out as far as it goes, the
// map not following the player, and shoots at about 165 + 70 n):
// the start, then the same spot at each other time; on MAP25 also the theatre and the machine hall. A level with a time
// AFTER (args[4] 1: MAP25 since its second half, 2026-12-03) has it among its times here, after the others (one more
// shot: tools/smoke_MAP25_40.cfg); every other level is as before. At each of these (2026-12-03, then.zs KeysByTime)
// also: no lying key at a time not shown has the pick-up flag (the keys counted by time).
class AjarThenMapCheck : EventHandler
{
	const MODE = 40;
	int tic, checks, fails;
	Array<int> kept, secKept;
	Vector3 start;
	double startAngle;
	AjarThenHandler th;

	bool Testing() { return CVar.GetCVar("ajar_autotest").GetInt() == MODE && AjarThen.Find() != null; }
	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame || !Testing()) return;
		AjarMapCount.Kept(AjarThen.Find(), kept, secKept);      // before AjarThenHandler's first tic: the map's own
	}

	void Pose(Actor mo, Vector2 p, double ang)
	{
		mo.SetOrigin((p, level.PointInSector(p).floorplane.ZatPoint(p)), false);
		mo.angle = ang;
		mo.vel = (0, 0, 0);
		mo.ClearInterpolation();
	}

	string Name(int t) { return AjarMapCount.Name(t); }

	// MAP25's places besides the copies (tools/map_opendoor*.py): the theatre (MAP03 moved east by 10240), the
	// machine hall at its two times
	static const double placeX[] = { 10040, 1152, 7296, -4992 };
	static const double placeY[] = { 1352, 1728, 1728, 1728 };
	static const string placeName[] = { "the theatre's foyer", "the machine hall NOW", "the machine hall THEN", "the machine hall AFTER" };
	Array<int> ts;                 // the level's times: NOW, THEN (BEFORE), and AFTER if it has it

	override void WorldTick()
	{
		if (!Testing()) return;
		let mo = players[consoleplayer].mo;
		th = AjarThenHandler.Get();
		if (!mo || !th || !th.ready) return;
		tic++;
		let w = th.when;
		if (!ts.Size())
		{
			for (int t = 0; t < w.Times(); t++) ts.Push(t);
			if (w.HasAfter()) ts.Push(AjarThen.T_AFTER);
		}
		int n = ts.Size();
		bool m25 = level.mapname ~== "MAP25";
		int places = w.HasAfter() ? 4 : 3;
		if (tic == 1)
		{
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			start = mo.pos;
			startAngle = mo.angle;
			Vector2 off = w.Off();
			Info(String.Format("%s: AjarThen at (%.0f,%.0f), shift (%.0f,%.0f), %d times; player at (%.0f,%.0f) %s",
				level.mapname, w.pos.x, w.pos.y, off.x, off.y, n, mo.pos.x, mo.pos.y, Name(w.TimeOf(mo.pos.xy))));
			for (int k = 0; k < n; k++) Info(String.Format("%s's lines: %s; hidden by the map: %d lines, %d sectors", Name(ts[k]), AjarMapCount.Box(w, ts[k]), kept[ts[k]], secKept[ts[k]]));
			Info(String.Format("lines across times %d, sectors across times %d (left alone)", th.lineCross, th.secCross));
			if (m25) for (int i = 0; i < places; i++) Info(String.Format("%s (%.0f,%.0f) is %s", placeName[i], placeX[i], placeY[i], Name(w.TimeOf((placeX[i], placeY[i])))));
		}
		int t0 = w.TimeOf(start.xy);
		int i0 = ts.Find(t0);
		if (tic == 3)
		{
			Check("startOnlyPlayersTime", AjarMapCount.OnlyTime(w, t0, kept, secKept), Name(t0) .. ": " .. AjarMapCount.Counts(w));
			Check("startKeysOnlyPlayersTime", AjarMapCount.KeysOnly(w, t0), Name(t0) .. ": " .. AjarMapCount.KeyCounts(w));
			if (th.lineCross || th.secCross) Info(String.Format("across times: %d lines, %d sectors", th.lineCross, th.secCross));
		}
		// the same spot at each other time, by script, and back
		for (int k = 1; k < n; k++)
		{
			int u = ts[(i0 + k) % n];
			if (tic == 3 + 6 * k) Pose(mo, w.At(start.xy, u), startAngle);
			if (tic == 6 + 6 * k) Check(String.Format("at%sOnly%s", Name(u), Name(u)), w.TimeOf(mo.pos.xy) == u && AjarMapCount.OnlyTime(w, u, kept, secKept), AjarMapCount.Counts(w));
			if (tic == 6 + 6 * k) Check(String.Format("at%sKeysOnly%s", Name(u), Name(u)), w.TimeOf(mo.pos.xy) == u && AjarMapCount.KeysOnly(w, u), AjarMapCount.KeyCounts(w));
		}
		if (tic == 3 + 6 * n) Pose(mo, start.xy, startAngle);
		if (tic == 6 + 6 * n) Check("backOnlyStartsTime", AjarMapCount.OnlyTime(w, t0, kept, secKept), AjarMapCount.Counts(w));
		if (tic == 6 + 6 * n) Check("backKeysOnlyStartsTime", AjarMapCount.KeysOnly(w, t0), AjarMapCount.KeyCounts(w));
		// MAP25's places: which time each is, and what is drawable standing there
		if (m25)
			for (int i = 0; i < places; i++)
			{
				if (tic == 50 + 6 * i) Pose(mo, (placeX[i], placeY[i]), 90);
				if (tic == 53 + 6 * i) Info(String.Format("standing in %s: %s; %s; %s", placeName[i], Name(w.TimeOf(mo.pos.xy)), AjarMapCount.Counts(w), AjarMapCount.KeyCounts(w)));
			}
		// the shots: the map opened (by the cfg) on the middle of the level, then the player at each time
		if (tic == 90)
		{
			level.allmap = true;           // the computer map: every line of the time shown, seen or not
			Pose(mo, AjarMapCount.Middle(), startAngle);
			Info(String.Format("the middle at t=%d: (%.0f,%.0f) %s", level.maptime, mo.pos.x, mo.pos.y, Name(w.TimeOf(mo.pos.xy))));
		}
		int shots = n + (m25 ? 1 : 0);
		for (int k = 0; k < shots; k++)
		{
			if (tic != 140 + 70 * k) continue;
			if (k < n) Pose(mo, w.At(start.xy, ts[k]), startAngle);
			else Pose(mo, (placeX[0], placeY[0]), 90);
			Info(String.Format("shot %d (at about %d): %s, standing (%.0f,%.0f) %s", k, 165 + 70 * k, k < n ? "the start's spot" : placeName[0], mo.pos.x, mo.pos.y, Name(w.TimeOf(mo.pos.xy))));
		}
		for (int k = 0; k < shots; k++)
			if (tic == 160 + 70 * k)
			{
				int t = w.TimeOf(mo.pos.xy);
				Check(String.Format("shot%dOnly%s", k, Name(t)), AjarMapCount.OnlyTime(w, t, kept, secKept), AjarMapCount.Counts(w));
				Check(String.Format("shot%dKeysOnly%s", k, Name(t)), AjarMapCount.KeysOnly(w, t), AjarMapCount.KeyCounts(w));
			}
		if (tic == 140 + 70 * shots) Pose(mo, start.xy, startAngle);
		if (tic == 145 + 70 * shots) Console.Printf("AJARTEST mapTimesDone=1 checks=%d failed=%d", checks, fails);
	}
}
