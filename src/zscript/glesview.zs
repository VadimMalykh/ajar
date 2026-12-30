// What the GLES backend draws through a door: pictures through every portal line named (PLAN.md, "The GLES doors
// viewed"; the list is tools/portalcheck.py's, the runs tools/glesview.sh, the comparison tools/glesview.py). Nothing unless
// ajar_glesview is set (a test's cvar; nothing in play sets it).
//
//   ajar_glesview   entries by "/": P, the id of a portal line: its room is looked into, through some other portal
//                   line of the map that is linked to it for the view, both ways, as a hung door links them (Link: no
//                   leaf stands in the way). What GLES can draw in front of P's room is a matter of P and of where
//                   the eye is before the opening, not of the opening's own room: so each stand is taken at the
//                   opening where the player fits there and sees it, one a door joins to P first (a frame for a far
//                   side and a far side for a frame, of P's own time), then any.
//                   P@Q: through Q only. P@Q*: through Q, with the door itself hung that joins the two (its leaf open
//                   in its frame, as in play); no such door: said, and no views.
//                   P@Q*R, P@Q*L: nine other stands, all to the right, or to the left (FANAWAY, FANSIDE)
//                   P@Q=40,60,0:300,0,-20  (and P@Q*=...): these stands (out, aside, pitch) and no others, each on the floor
//                   that is there and whether or not the opening is seen from it (from the pavement under a doorway
//                   high in a wall; from a floor 24 off the sill)
//                   move,67,c,124 (an entry of its own, before the views): sector 67's ceiling (f: floor) held at 124: a
//                   door open, a lift up, as it stands later in play
//                   water,2411,-98 (the same): the basin of tag 2411 (water.zs) held with its surface at -98
//                   lit (an entry of its own, the first): every sector at full light (the light amplifier), so that the
//                   two backends' pictures can be compared: their light differs (GLES darkens a far room more)
//
// The stands (STANDS below): out from the portal line, aside (to the right of who looks in), pitch. The monsters are gone,
// the player is a god, unseen. A line "AJARTEST glesview <n> <map> P via Q stand k ..." for each stand, two pictures
// each (AGAIN), in the pictures' order; "AJARTEST glesviewDone=1 stands=<n>" at the end, and ajar_done 1 (tools/glesview.cfg quits on it).
// A picture is taken once 3 frames were drawn since the player was put there (MakeScreenShot keeps the last one drawn).
class AjarGlesView : EventHandler
{
	const STANDS = 9;
	static const double AWAY[]   = { 166, 116, 116,  76,   76,  80, 80,  60,  60 };
	static const double ASIDE[] = {   0, 100, -100, 120, -120, 0,  0,   40, -40 };
	static const double PITCHES[] = { 0,   0,   0,   0,    0, -22, 22, -10, -10 };
	// the fan (R, L): stands to one side, the pitch 0: how far aside a thing seen from one of the stands shows
	static const double FANAWAY[] = {   40, 56, 56, 90, 90, 130, 130, 200, 200 };
	static const double FANSIDE[] = {   40, 60, 90, 60, 90,  70, 120,  90, 150 };
	const FIRST = 40;
	const HOLD = 10;            // tics at a stand at the least
	const FRAMES = 3;           // frames drawn there at the least
	const AGAIN = 9;            // tics to the same picture again: what moves by itself (an animated flat) differs between the two

	bool on, finished, lit;
	AjarHandler h;
	AjarThen when;
	Array<int> want, via;       // the entries
	Array<bool> hung;
	Array<int> fan;             // 0 the stands, 1 the fan to the right, -1 to the left, 2 its own (own)
	Array<String> own;          // the stands named with the entry, "out,aside,pitch" by ":"
	Array<int> mvSec;           // the sectors held elsewhere: which, the ceiling or the floor, where
	Array<bool> mvCeil;
	Array<double> mvTo;
	Array<int> wtTag;           // the basins held: which, their surface
	Array<double> wtTo;
	Array<int> ids, lineOf;     // every portal line: its id, its index
	int tic, e, s, shots;       // the entry, the stand
	int age, drawn, shotAt;     // since put there
	int serial;                 // the pose's number, as the drawn frames say it back
	int q;                      // the opening looked through now (an id)
	Vector2 at;
	double ang, pit;
	Actor spot;
	AjarDoor door;              // the real one hung

	override void WorldLoaded(WorldEvent ev)
	{
		if (ev.IsSaveGame) return;
		string v = CVar.FindCVar("ajar_glesview").GetString();
		if (v == "") return;
		Array<String> parts;
		v.Split(parts, "/", TOK_SKIPEMPTY);
		for (int i = 0; i < parts.Size(); i++)
		{
			if (parts[i] == "lit") { lit = true; continue; }
			if (parts[i].Left(5) == "move,")
			{
				Array<String> v;
				parts[i].Split(v, ",");
				mvSec.Push(v[1].ToInt());
				mvCeil.Push(v[2] == "c");
				mvTo.Push(v[3].ToDouble());
				continue;
			}
			if (parts[i].Left(6) == "water,")
			{
				Array<String> v;
				parts[i].Split(v, ",");
				wtTag.Push(v[1].ToInt());
				wtTo.Push(v[2].ToDouble());
				continue;
			}
			int eq = parts[i].IndexOf("=");
			own.Push(eq >= 0 ? parts[i].Mid(eq + 1) : "");
			if (eq >= 0) parts[i].Truncate(eq);
			bool real = parts[i].IndexOf("*") >= 0;
			parts[i].Replace("*", "");
			fan.Push(eq >= 0 ? 2 : parts[i].IndexOf("R") >= 0 ? 1 : parts[i].IndexOf("L") >= 0 ? -1 : 0);
			parts[i].Replace("R", "");
			parts[i].Replace("L", "");
			Array<String> pq;
			parts[i].Split(pq, "@");
			want.Push(pq[0].ToInt());
			via.Push(pq.Size() > 1 ? pq[1].ToInt() : 0);
			hung.Push(real);
		}
		on = want.Size() > 0;
	}

	override void RenderOverlay(RenderEvent ev)
	{
		if (on && !finished) EventHandler.SendNetworkEvent("ajarglesview", serial);
	}
	override void NetworkProcess(ConsoleEvent ev)
	{
		if (on && ev.Name == "ajarglesview" && ev.Args[0] == serial) drawn++;
	}

	Vector2 N(Line l) { Vector2 d = l.delta.Unit(); return (d.y, -d.x); }
	Vector2 Mid(Line l) { return l.v1.p + l.delta / 2; }
	int TimeAt(Line l) { return when ? when.TimeOf(l.v1.p) : 0; }
	double Sill(Line l) { Vector2 p = Mid(l) + N(l) * 2; return level.PointInSector(p).floorplane.ZatPoint(p); }

	void FindPortals()
	{
		for (int id = 1; id < 10000; id++)
		{
			let it = level.CreateLineIdIterator(id);
			int i;
			while ((i = it.Next()) >= 0) if (level.lines[i].special == 156 && ids.Find(id) == ids.Size()) { ids.Push(id); lineOf.Push(i); }
		}
	}

	// how many stands entry i has
	int HowMany(int i)
	{
		if (fan[i] != 2) return STANDS;
		Array<String> o;
		own[i].Split(o, ":", TOK_SKIPEMPTY);
		return o.Size();
	}

	// may the player stand at stand k of opening l, and see into it?
	bool Fits(Actor mo, Line l, int k)
	{
		Vector2 n = N(l);
		Vector2 look = -n;
		Vector2 right = (look.y, -look.x);
		double off, side, tilt = fan[e] ? 0 : PITCHES[k];
		bool any = fan[e] == 2;
		if (any)
		{
			Array<String> o, v;
			own[e].Split(o, ":", TOK_SKIPEMPTY);
			o[k].Split(v, ",");
			off = v[0].ToDouble();
			side = v[1].ToDouble();
			tilt = v[2].ToDouble();
		}
		else { off = fan[e] ? FANAWAY[k] : AWAY[k]; side = fan[e] ? fan[e] * FANSIDE[k] : ASIDE[k]; }
		Vector2 p = Mid(l) + n * off + right * side;
		Sector sc = level.PointInSector(p);
		double f = sc.floorplane.ZatPoint(p), c = sc.ceilingplane.ZatPoint(p);
		if ((!any && abs(f - Sill(l)) > 24) || c - f < mo.height) return false;
		mo.SetOrigin((p, f), false);
		mo.vel = (0, 0, 0);
		if (!mo.TestMobjLocation()) return false;
		Vector2 m = Mid(l) + n * 10;
		if (!spot) spot = Actor.Spawn("MapSpot", (m, f + 40));
		spot.SetOrigin((m, Sill(l) + 40), false);
		if (!any && !mo.CheckSight(spot, SF_IGNOREVISIBILITY | SF_IGNOREWATERBOUNDARY)) return false;
		at = p;
		Vector2 to = Mid(l) - p;
		ang = VectorAngle(to.x, to.y);
		pit = tilt;
		return true;
	}

	// the opening for entry e's stand s: its id, or 0
	int Opening(Actor mo)
	{
		Line p = h.FindLine(want[e]);
		if (via[e]) return Fits(mo, h.FindLine(via[e]), s) ? via[e] : 0;
		bool pf = h.FindFrame(want[e]) != null;
		for (int pass = 0; pass < 3; pass++)
			for (int i = 0; i < ids.Size(); i++)
			{
				if (ids[i] == want[e]) continue;
				Line l = level.lines[lineOf[i]];
				if (l == p || abs(l.delta.Length() - p.delta.Length()) > 8) continue;
				bool other = (h.FindFrame(ids[i]) != null) != pf, same = TimeAt(l) == TimeAt(p);
				if ((pass < 2 && !same) || (pass < 1 && !other)) continue;
				if (Fits(mo, l, s)) return ids[i];
			}
		return 0;
	}

	void Joined(int a, int b) { h.Link(a, b, ""); h.Link(b, a, ""); }

	// the door that joins P and Q, hung in the one of them that is a frame
	bool HangReal()
	{
		for (int turn = 0; turn < 2; turn++)
		{
			AjarFrame f = h.FindFrame(turn ? want[e] : via[e]);
			int far = turn ? via[e] : want[e];
			if (!f) continue;
			if (f.door && f.door.args[0] == far) { door = f.door; door.Show(); return true; }
			let di = ThinkerIterator.Create("AjarDoor");
			AjarDoor d;
			while (d = AjarDoor(di.Next()))
			{
				if (d.IsShadow() || d.IsPair() || d.args[1] < 1 || (h.FarAt(d, f) != far && !AjarHinge.IsHinge(d))) continue;
				for (int again = 0; again < 2; again++)        // (twice: MAP27's Flip opens onto its other side each time)
				{
					if (d.frame) h.Unhang(d.frame);
					if (f.door) h.Unhang(f);
					h.carried = null;
					h.Hang(d, f);
					if (d.args[0] == far) break;
				}
				if (d.args[0] != far) { h.Unhang(f); h.carried = null; continue; }
				door = d;
				return true;
			}
		}
		return false;
	}

	// no leaf before an opening looked through: the doors that hang from the start among them (the real one, P@Q*, stays)
	void NoLeaves()
	{
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(di.Next())) d.Hide();
	}

	void Moved()
	{
		for (int i = 0; i < wtTag.Size(); i++)
		{
			let wh = AjarWaterHandler.Get();
			let b = wh ? wh.BasinOfTag(wtTag[i]) : null;
			if (!b) continue;
			if (tic == FIRST - 1) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info glesview %s basin %d held at %.0f, floor %.0f", level.mapname, wtTag[i], wtTo[i], b.floorZ);
			b.w = wtTo[i];
			b.held = true;
		}
		for (int i = 0; i < mvSec.Size(); i++)
		{
			Sector s = level.sectors[mvSec[i]];
			double z = mvTo[i], now = mvCeil[i] ? s.ceilingplane.ZatPoint(s.centerspot) : s.floorplane.ZatPoint(s.centerspot);
			if (abs(z - now) < 0.01) continue;
			if (mvCeil[i]) s.MoveCeiling(abs(z - now) + 1, s.ceilingplane.PointToDist(s.centerspot, z), -1, z > now ? 1 : -1, false);
			else s.MoveFloor(abs(z - now) + 1, s.floorplane.PointToDist(s.centerspot, z), -1, z > now ? 1 : -1, false);
			if (tic == 1) Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info glesview %s sector %d %s %.0f -> %.0f", level.mapname, mvSec[i], mvCeil[i] ? "ceiling" : "floor", now, z);
		}
	}

	void NextStand() { if (++s == HowMany(e)) { s = 0; e++; } age = 0; }

	override void WorldTick()
	{
		if (!on || finished) return;
		let mo = players[consoleplayer].mo;
		if (!mo) return;
		tic++;
		Console.MidPrint(smallfont, " ");
		mo.vel = (0, 0, 0);
		Moved();
		if (tic == 1)
		{
			h = AjarHandler(EventHandler.Find("AjarHandler"));
			when = AjarThen.Find();
			mo.player.cheats |= CF_GODMODE | CF_NOTARGET;
			mo.bInvisible = true;
			let mi = ThinkerIterator.Create("Actor");
			Actor a;
			while (a = Actor(mi.Next())) if (a.bIsMonster) a.Destroy();
			if (lit)
			{
				mo.GiveInventory("PowerLightAmp", 1);
				let li = Powerup(mo.FindInventory("PowerLightAmp"));
				if (li) li.EffectTics = 0x7fffffff;
			}
			FindPortals();
			return;
		}
		if (tic < FIRST) return;
		if (age == 0)
		{
			// the next picture's place
			for (;;)
			{
				if (e == want.Size())
				{
					finished = true;
					Console.Printf("AJARTEST glesviewDone=1 stands=%d", shots);
					CVar.FindCVar("ajar_done").SetInt(1);
					return;
				}
				if (!h.FindLine(want[e])) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info glesview %s %d: no such line", level.mapname, want[e]); e++; s = 0; continue; }
				if (s == 0 && hung[e] && !HangReal()) { Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info glesview %s %d@%d: no door joins them", level.mapname, want[e], via[e]); e++; continue; }
				q = Opening(mo);
				if (q) break;
				Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST info glesview %s %d stand %d: no opening to stand before", level.mapname, want[e], s);
				if (++s == HowMany(e)) { s = 0; e++; }
			}
			if (!hung[e]) { NoLeaves(); Joined(q, want[e]); }
			serial++;
			drawn = 0;
			shotAt = 0;
		}
		age++;
		mo.SetOrigin((at, level.PointInSector(at).floorplane.ZatPoint(at)), false);
		mo.angle = ang;
		mo.pitch = pit;
		mo.player.viewheight = mo.player.mo.ViewHeight;
		mo.player.deltaviewheight = 0;
		mo.ClearInterpolation();
		if (!hung[e]) NoLeaves();                 // (a door may show itself again: its level's clock, a plate)
		if (!shotAt && age >= HOLD && drawn >= FRAMES)
		{
			level.MakeScreenShot();
			shotAt = age;
			Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARTEST glesview %d %s %d via %d stand %d (%.0f,%.0f) angle %.0f pitch %.0f t=%d drawn=%d%s", shots, level.mapname, want[e], q, s,
				at.x, at.y, ang, pit, level.maptime, drawn, hung[e] ? " door " .. door.Label() : "");
			shots++;
		}
		else if (shotAt && age == shotAt + AGAIN) level.MakeScreenShot();
		else if (shotAt && age >= shotAt + AGAIN + 2)
		{
			if (!hung[e]) { h.Link(q, 0, h.FRAME_TEX); h.Link(want[e], 0, h.FRAME_TEX); }
			NextStand();
		}
	}
}
