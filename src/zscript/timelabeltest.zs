// The time label's test (timelabel.zs; PLAN.md, "Which time am I in: the time label on the status bar, a trial",
// 2026-12-20). Run with ajar_autotest 0 and ajar_timelabeltest set, the levels one after another by the cfg
// (tools/smoke_TIMELABEL_1.cfg: MAP21 to MAP30, then MAP20 and MAP31; tools/smoke.sh with MAP=MAP21 MODE=0
// CFG=smoke_TIMELABEL_1.cfg EXTRA="+set ajar_timelabeltest 1"). Each level, at its tic 20:
//   1  for every time the level has (AjarThen.Has; one, NONE, without a time system) the player is put at a spot of
//      that time (a sector of it, else the start's spot moved there) and the label's text is checked against WANT,
//      which is written here apart from the table, in the words decided; a time the level has and WANT does not name
//      fails (timeInTest), and so does a label WANT names but the table does not give. MAP21, MAP20 and MAP31: no
//      label at any time. MAP22 also checks the clocked doors' pair words (PairWords), and MAP27 the ten-year door's
//      take-down line itself (taken from its lean, hung in its frame AFTER, taken down).
//      Each level ends with "AJARTEST timeLabelDone=<map> checks=N failed=M" and ajar_done 1 for the cfg.
//   2  the look (tools/smoke_TIMELABEL_2.cfg, MAP=MAP22): the times of the level one after another, each held
//      LOOK_TICS from tic 20 for the cfg's pictures (MAP24, MAP28, MAP30: a door carried, where one leans:
//      TakeLeaning); ajar_done 1 at tic 20, from which the cfg counts.

class AjarTimeLabelTest : EventHandler
{
	const LOOK_TICS = 70;
	int tic, checks, fails;
	bool doneSaid;
	Array<int> lookSlots;
	Array<double> lookX, lookY, lookZ;      // (no array of Vector3 in this engine)

	// the pairs and their words: "MAP:a:b=Words" ("" after =: the old line)
	static const string PAIRS[] = {
		"MAP27:1:2=Thirty years on and forty years on",
		"MAP27:2:1=Thirty years on and forty years on",
		"MAP24:0:1=Your own time and forty years back",
		"MAP24:1:2=Forty years back and fifty years back",
		"MAP25:1:3=Forty years back and forty years on",
		"MAP28:4:1=Forty years back, the 13th and the 15th",
		"MAP28:4:3=Forty years back, the 15th, and forty years on",
		"MAP30:0:1=Your own time and forty years back",
		"BEFORE:1:2=",
		"MAP21:0:1="
	};

	void Check(string what, bool ok, string info = "")
	{
		checks++;
		if (!ok) fails++;
		Console.Printf("AJARTEST %s=%d%s%s", what, ok, info != "" ? "  " : "", info);
	}
	void Info(string s) { Console.Printf("AJARTEST info %s", s); }

	// what the label must say in level map at slot t; known false when WANT has no such row. WANT: "MAP:slot=LABEL"
	// (slot -1: a level with no time system; "" after =: nothing), written from the decision (Vadim, 2026-12-20), not
	// from timelabel.zs's table. (Local: this engine's static functions do not see a class's static arrays.)
	static bool, string Wanted(string map, int t)
	{
		static const string WANT[] = {
			"MAP20:-1=",
			"MAP21:0=", "MAP21:1=",
			"MAP22:0=YOUR OWN TIME", "MAP22:1=40 YEARS BACK",
			"MAP23:0=YOUR OWN TIME", "MAP23:1=40 YEARS BACK",
			"MAP24:0=YOUR OWN TIME", "MAP24:1=40 YEARS BACK", "MAP24:2=50 YEARS BACK",
			"MAP25:0=YOUR OWN TIME", "MAP25:1=40 YEARS BACK", "MAP25:3=40 YEARS ON",
			"MAP26:-1=40 YEARS ON",
			"MAP27:0=", "MAP27:1=40 YEARS ON", "MAP27:2=30 YEARS ON",      // (MAP27 has nothing NOW: map_vacant.py)
			"MAP28:0=YOUR OWN TIME", "MAP28:1=40 YEARS BACK, THE 13TH", "MAP28:3=40 YEARS ON", "MAP28:4=40 YEARS BACK, THE 15TH",
			"MAP29:0=YOUR OWN TIME", "MAP29:1=40 YEARS BACK",      // (no AjarThen: NOW's square by its place)
			"MAP30:0=YOUR OWN TIME", "MAP30:1=40 YEARS BACK", "MAP30:2=50 YEARS BACK", "MAP30:3=40 YEARS ON",
			"MAP31:-1="
		};
		string key = String.Format("%s:%d=", map.MakeUpper(), t);
		for (int i = 0; i < WANT.Size(); i++)
			if (WANT[i].IndexOf(key) == 0) return true, WANT[i].Mid(key.Length());
		return false, "";
	}
	static string SlotName(int t)
	{
		static const string SLOT_NAMES[] = { "NONE", "NOW", "THEN", "BEFORE", "AFTER", "SIDE" };
		return t >= -1 && t <= 4 ? SLOT_NAMES[t + 1] : String.Format("%d", t);
	}

	// the slots the level has: NOW..SIDE as AjarThen.Has says, or NONE
	static void Slots(AjarThen w, out Array<int> ts)
	{
		ts.Clear();
		if (!w && level.mapname ~== "MAP29") { ts.Push(AjarThen.T_NOW); ts.Push(AjarThen.T_THEN); return; }
		if (!w) { ts.Push(AjarTimeLabel.NONE); return; }
		for (int t = AjarThen.T_NOW; t <= AjarThen.T_SIDE; t++) if (w.Has(t)) ts.Push(t);
	}

	// a spot to stand at time t: the middle of the roomiest sector of that time a player fits in (the floor safe), else none (false)
	static bool, Vector3 SpotAt(AjarThen w, int t)
	{
		double best = 0;
		Vector3 at = (0, 0, 0);
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			Vector2 c = s.centerspot;
			if (level.PointInSector(c) != s) continue;
			if (w && w.TimeOf(c) != t) continue;
			if (!w && AjarTimeLabel.SlotAt(c) != t) continue;
			double fz = s.floorplane.ZAtPoint(c), cz = s.ceilingplane.ZAtPoint(c);
			if (cz - fz < 72 || s.damageamount > 0) continue;
			double x1 = 1e9, y1 = 1e9, x2 = -1e9, y2 = -1e9;
			for (int k = 0; k < s.lines.Size(); k++)
			{
				Line l = s.lines[k];
				x1 = min(x1, min(l.v1.p.x, l.v2.p.x)); y1 = min(y1, min(l.v1.p.y, l.v2.p.y));
				x2 = max(x2, max(l.v1.p.x, l.v2.p.x)); y2 = max(y2, max(l.v1.p.y, l.v2.p.y));
			}
			double room = min(x2 - x1, y2 - y1);       // the narrower way across: a room, not a long corridor
			if (room > best && room < 2048) { best = room; at = (c.x, c.y, fz); }
		}
		return best > 0, at;
	}

	void Put(Actor mo, Vector3 p)
	{
		mo.SetOrigin(p, false);
		mo.vel = (0, 0, 0);
	}

	override void WorldTick()
	{
		int mode = CVar.GetCVar("ajar_timelabeltest").GetInt();
		let mo = players[consoleplayer].mo;
		if (!mode || !mo) return;
		tic++;
		if (mode == 1 && tic == 20) RunChecks(mo);
		if (mode == 2) Look(mo);
	}

	void Done()
	{
		if (doneSaid) return;
		doneSaid = true;
		Console.Printf("AJARTEST timeLabelDone=%s checks=%d failed=%d", level.mapname, checks, fails);
		CVar.FindCVar("ajar_done").SetInt(1);
	}

	void RunChecks(Actor mo)
	{
		string map = level.mapname.MakeUpper();
		let w = AjarThen.Find();
		mo.bInvulnerable = true;
		Vector3 start = mo.pos;
		Array<int> ts;
		Slots(w, ts);
		bool covered = AjarTimeLabel.Covers(map);
		Info(String.Format("%s: %d times; the table %s it", map, ts.Size(), covered ? "covers" : "does not cover"));
		for (int i = 0; i < ts.Size(); i++)
		{
			int t = ts[i];
			bool known;
			string wanted;
			[known, wanted] = Wanted(map, t);
			string tn = String.Format("%s_%s", map, SlotName(t));
			Check("timeInTest_" .. tn, known, known ? "" : "a time the level has that the test does not name");
			if (!known) continue;
			bool found;
			Vector3 p;
			[found, p] = SpotAt(w, t);
			if (!found) p = w ? (w.At(w.Now(start.xy), t), start.z) : start;
			Put(mo, p);
			int at = w ? w.TimeOf(mo.pos.xy) : AjarTimeLabel.SlotAt(mo.pos.xy);
			string got = AjarTimeLabel.Text(mo);
			Check("label_" .. tn, at == t && got == wanted, String.Format("at %s (%.0f,%.0f%s), said \"%s\", wanted \"%s\"",
				SlotName(at), mo.pos.x, mo.pos.y, found ? "" : ", no sector of it", got, wanted));
			// a level the table covers names every time it has, and nothing out of MAP22..MAP30
			bool entry = AjarTimeLabel.Label(map, t) != "" || wanted == "";
			if (covered) Check("tableHasEntry_" .. tn, entry, entry ? "" : "the table has no entry for this time");
		}
		Put(mo, start);
		if (map == "MAP22") PairChecks();
		if (map == "MAP27") TakeDownCheck(mo);
		Done();
	}

	// the clocked doors' take-down line's pair of times (timelabel.zs PairWords)
	void PairChecks()
	{
		for (int i = 0; i < PAIRS.Size(); i++)
		{
			Array<String> f, g;
			PAIRS[i].Split(f, "=");
			f[0].Split(g, ":");
			string got = AjarTimeLabel.PairWords(g[0], g[1].ToInt(), g[2].ToInt());
			string wanted = f.Size() > 1 ? f[1] : "";
			Check(String.Format("pair_%s_%s_%s", g[0], g[1], g[2]), got == wanted, String.Format("said \"%s\", wanted \"%s\"", got, wanted));
		}
	}

	// MAP27: the ten-year door taken from its lean, hung in its frame AFTER (121) and taken down again: its line names
	// the eve and AFTER
	void TakeDownCheck(Actor mo)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		AjarDoor ten;
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) if (d.args[1] == AjarDoor.TENYEAR && !d.IsShadow()) ten = d;
		AjarFrame f = h ? h.FindFrame(AjarHinge.TEN_A) : null;
		if (!h || !ten || !f) { Check("tenYearTakeDown", false, "no ten-year door or no frame 121"); return; }
		AjarDoor keep = h.carried;
		h.carried = null;
		if (ten.frame) h.Unhang(ten.frame);
		ten.carried = true; ten.Hide(); h.carried = ten;
		h.UseFrame(f, mo);
		bool hung = ten.frame == f || (ten.Twin() && ten.Twin().frame == f);
		h.UseFrame(f, mo);
		Check("tenYearTakeDown", hung && h.carried == ten && h.said == "You take down the ten-year door.\nThirty years on and forty years on, the frame is empty.",
			String.Format("hung %d; said \"%s\"", hung, h.said));
		h.carried = keep;
	}

	// mode 2: each time of the level held LOOK_TICS for the cfg's pictures
	void Look(Actor mo)
	{
		let w = AjarThen.Find();
		if (tic == 10)
		{
			mo.bInvulnerable = true;
			Array<int> ts;
			Slots(w, ts);
			for (int i = 0; i < ts.Size(); i++)
			{
				bool found;
				Vector3 p;
				[found, p] = SpotAt(w, ts[i]);
				if (!found && w) continue;     // (a time with no room: MAP27 NOW)
				if (!found) p = mo.pos;
				lookSlots.Push(ts[i]);
				lookX.Push(p.x); lookY.Push(p.y); lookZ.Push(p.z);
			}
			// a door in the hand where one leans (the label beside the door's icon)
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			string map = level.mapname.MakeUpper();
			if (h && !h.carried && (map == "MAP24" || map == "MAP28" || map == "MAP30"))
			{
				let di = ThinkerIterator.Create("AjarDoor");
				AjarDoor d;
				while (d = AjarDoor(di.Next()))
					if (!d.frame && !d.carried && !d.IsShadow() && !d.bInvisible) { h.TakeLeaning(d, mo); break; }
			}
			Info(String.Format("%s: look at %d times, carried %s", map, lookSlots.Size(), h && h.carried ? h.carried.Label() : "-"));
		}
		if (tic < 20) return;
		if (tic == 20) CVar.FindCVar("ajar_done").SetInt(1);     // (the cfg's pictures count from here: at 35 tics in each hold)
		int k = (tic - 20) / LOOK_TICS;
		if (k >= lookSlots.Size()) { Done(); return; }
		if ((tic - 20) % LOOK_TICS == 0)
		{
			Put(mo, (lookX[k], lookY[k], lookZ[k]));
			Info(String.Format("%s look %d: %s at (%.0f,%.0f), label \"%s\"", level.mapname, k, SlotName(lookSlots[k]), mo.pos.x, mo.pos.y, AjarTimeLabel.Text(mo)));
		}
	}
}
