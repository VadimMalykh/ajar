// The standing doorway (the after lab AFTER: tools/map_after.py, aftertest.zs; PLAN.md, "The after lab"; for MAP25's
// machine's second mouth). AjarStanding (thing 20291; ajarthen.Times.standing): args[0] the number n of a fixed
// doorway (ajarmap.doorway: its frame 150 + n NOW, its far end 250 + n AFTER, the same mouth at two times), args[1]
// the line id of a frame whose clocked door is the flag (the lab's clock frame THEN; MAP25's machine, 170). It is the
// building's own: nobody carries it. The doorway is open exactly while the clocked door hangs in that frame: then it is
// the fixed doorway as any (its leafless door hung in its frame by ajar.zs's Hang: walked both ways, seen and shot
// through, monsters follow the player through it, AjarSense). While the flag is down it is shut: the door is taken
// down by ajar.zs's Unhang and both mouths are a dark blank face (BLANK; Link with no target: solid, nothing seen,
// walked or shot through), and USE at its frame does nothing and says nothing (Refuses, asked by UseFrame). The flag
// dropped while anything stands in either mouth (its recess or its stub, the player or anything solid or shootable,
// alive or not): it waits until both are clear, so that nothing is cut in two or shut in a wall (Held). No words.
class AjarStanding : Actor
{
	const BLANK = "AJSTAND";       // the shut face (tools/gfx.py, standing_shut)
	AjarFrame f;                   // its frame (150 + n)
	AjarDoor d;                    // its leafless door
	AjarFrame flagFrame;
	bool looked;
	int opens, shuts, waited;      // (the tests) times opened and shut, tics it waited for somebody in a mouth
	int changedAt;                 // the tic it last opened or shut
	Actor mouthSound[2];                // where its mouths are heard from
	double bx1[2], by1[2], bx2[2], by2[2];     // each mouth's box: its recess and stub
	Default { +NOBLOCKMAP +NOGRAVITY +INVISIBLE }
	States { Spawn: TNT1 A -1; Stop; }

	static AjarStanding Of(AjarFrame fr)
	{
		if (!fr) return null;
		let it = ThinkerIterator.Create("AjarStanding");
		AjarStanding s;
		while (s = AjarStanding(it.Next())) if (fr.args[0] == 150 + s.args[0]) return s;
		return null;
	}

	// AjarHandler.UseFrame asks this first: at a shut standing doorway nothing is done and nothing is said
	static bool Refuses(AjarFrame fr)
	{
		let s = Of(fr);
		return s && s.f == fr && !s.IsOpen();
	}

	bool IsOpen() { return f && d && f.door == d; }
	bool Flag() { return flagFrame && flagFrame.door && flagFrame.door.IsClocked(); }

	void Look(AjarHandler h)
	{
		looked = true;
		f = h.FindFrame(150 + args[0]);
		flagFrame = h.FindFrame(args[1]);
		let di = ThinkerIterator.Create("AjarDoor");
		AjarDoor o;
		while (o = AjarDoor(di.Next())) if (o.args[2] == 150 + args[0] && o.args[0] == 250 + args[0]) d = o;
		for (int k = 0; k < 2; k++)
		{
			Line l = h.FindLine(k ? 250 + args[0] : 150 + args[0]);
			bx1[k] = by1[k] = 1e9; bx2[k] = by2[k] = -1e9;
			if (!l) continue;
			for (int sd = 0; sd < 2; sd++)
			{
				Sector s = sd ? l.backsector : l.frontsector;
				if (!s) continue;
				for (int i = 0; i < s.lines.Size(); i++)
					for (int v = 0; v < 2; v++)
					{
						Vector2 p = v ? s.lines[i].v2.p : s.lines[i].v1.p;
						bx1[k] = min(bx1[k], p.x); by1[k] = min(by1[k], p.y); bx2[k] = max(bx2[k], p.x); by2[k] = max(by2[k], p.y);
					}
			}
			Vector2 mid = (l.v1.p + l.v2.p) / 2;
			mouthSound[k] = Actor.Spawn("AjarFireSound", (mid, l.frontsector.floorplane.ZAtPoint(mid) + 56));
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info standing doorway %d: frame %d, door %d, flag frame %d; mouths (%.0f,%.0f)-(%.0f,%.0f) and (%.0f,%.0f)-(%.0f,%.0f)",
				args[0], f ? f.args[0] : 0, d ? d.args[0] : 0, flagFrame ? flagFrame.args[0] : 0, bx1[0], by1[0], bx2[0], by2[0], bx1[1], by1[1], bx2[1], by2[1]);
	}

	// somebody stands in a mouth: the player, or anything solid or shootable
	bool Held()
	{
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(it.Next()))
		{
			if (!(a.player || a.bSolid || a.bShootable) || a.bNoBlockmap) continue;
			for (int k = 0; k < 2; k++)
				if (a.pos.x + a.radius > bx1[k] && a.pos.x - a.radius < bx2[k] && a.pos.y + a.radius > by1[k] && a.pos.y - a.radius < by2[k]) return true;
		}
		return false;
	}

	void Open(AjarHandler h)
	{
		h.Hang(d, f);
		opens++;
		changedAt = level.maptime;
		for (int k = 0; k < 2; k++) if (mouthSound[k]) mouthSound[k].A_StartSound("doors/dr2_open", CHAN_BODY);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info standing doorway %d open at t=%d", args[0], level.maptime);
	}

	void Shut(AjarHandler h, bool quiet = false)
	{
		h.Unhang(f);                       // (the door stays "carried": nobody picks it up, no hand holds it)
		h.Link(f.args[0], 0, BLANK);
		h.Link(d.args[0], 0, BLANK);
		if (quiet) return;
		shuts++;
		changedAt = level.maptime;
		for (int k = 0; k < 2; k++) if (mouthSound[k]) mouthSound[k].A_StartSound("doors/dr2_clos", CHAN_BODY);
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info standing doorway %d shut at t=%d", args[0], level.maptime);
	}

	override void Tick()
	{
		Super.Tick();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		if (!looked)
		{
			Look(h);
			if (f && d && f.door == d && !Flag()) Shut(h, true);      // shut from the start, at once and quietly
		}
		if (!f || !d) return;
		bool want = Flag(), open = IsOpen();
		if (want && !open && !f.door) Open(h);
		else if (!want && open)
		{
			if (Held()) { waited++; return; }
			Shut(h);
		}
	}
}

// The wind AFTER under the open sky (PLAN.md, "MAP25: AFTER's music, the wind and the machine's hum (built
// 2026-12-03)"). One per level with AFTER where some sector AFTER has a sky ceiling (skyflatnum: on MAP25 88 sectors
// with the classic package: the spine over C to F, the breach's apron and its rubble, every place open to the sky NOW
// (the court among them) and Entryway's sky AFTER) at the first tic, as the map was built: made by AjarThenHandler.Setup; none elsewhere (the after lab has no sky). It plays
// ajar/wind (tools/sfx.py wind_after: filtered noise, slow swells, an 8 s loop) on its own channel of its own thing,
// heard as all round (ATTN_NONE), at the volume of the player's place: FULL while he stands AFTER in a sky sector,
// falling as the square of 1 - d / FADE with his distance d from the nearest edge of one (a side not sky: an opening
// or a wall), nothing from FADE on; always nothing NOW, THEN and BEFORE. Stopped while nothing. Its state is this
// thing's own (kept in a savegame), and the sound is asked for on every tic it should be heard (CHANF_LOOPING holds
// NOSTOP: one that plays is not started again), so a load brings it back as it was saved.
class AjarSkyWind : Actor
{
	const FADE = 512;
	const FULL = 0.6;
	const SLOT = CHAN_BODY;        // (its own thing: nothing else is played on it)
	AjarThen when;
	Array<bool> sky;               // by sector index: a sky sector AFTER
	Array<int> edge;               // the lines of sky sectors AFTER that have no sky sector on their other side
	double bx1, by1, bx2, by2;     // the edges' box
	int skySectors;
	bool on;                       // the wind is heard
	double volume;                 // its volume now (0: silent)
	double dist;                   // the player's distance from the sky (0 under it, -1 not AFTER)
	int starts;                    // (the tests) times it began to be heard
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +INVISIBLE +DONTSPLASH +NOTONAUTOMAP Radius 1; Height 2; }
	States { Spawn: TNT1 A -1; Stop; }

	static AjarSkyWind Get() { return AjarSkyWind(ThinkerIterator.Create("AjarSkyWind").Next()); }

	static bool After(AjarThen when, Sector s)
	{
		if (!s.lines.Size()) return false;
		for (int i = 0; i < s.lines.Size(); i++) if (when.TimeOf(s.lines[i].v1.p) != AjarThen.T_AFTER) return false;
		return true;
	}

	static void Make(AjarThen when)
	{
		if (Get()) return;
		Array<bool> isSky;
		int n = 0;
		for (int i = 0; i < level.sectors.Size(); i++)
		{
			Sector s = level.sectors[i];
			bool k = s.GetTexture(Sector.ceiling) == skyflatnum && After(when, s);
			isSky.Push(k);
			if (k) n++;
		}
		if (!n) return;
		let w = AjarSkyWind(Actor.Spawn("AjarSkyWind", when.pos));
		w.when = when;
		w.sky.Move(isSky);
		w.skySectors = n;
		w.bx1 = w.by1 = 1e9; w.bx2 = w.by2 = -1e9;
		for (int i = 0; i < level.lines.Size(); i++)
		{
			Line l = level.lines[i];
			bool f = l.frontsector && w.sky[l.frontsector.Index()], b = l.backsector && w.sky[l.backsector.Index()];
			if (f == b) continue;
			w.edge.Push(i);
			w.bx1 = min(w.bx1, min(l.v1.p.x, l.v2.p.x)); w.by1 = min(w.by1, min(l.v1.p.y, l.v2.p.y));
			w.bx2 = max(w.bx2, max(l.v1.p.x, l.v2.p.x)); w.by2 = max(w.by2, max(l.v1.p.y, l.v2.p.y));
		}
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the wind AFTER: %d sky sectors, %d edges, (%.0f,%.0f)-(%.0f,%.0f)", n, w.edge.Size(), w.bx1, w.by1, w.bx2, w.by2);
	}

	// the distance from p (in sector s) to the sky AFTER: 0 in a sky sector, else to the nearest edge (FADE or more
	// counts as FADE)
	double SkyDist(Vector2 p, Sector s)
	{
		if (s && sky[s.Index()]) return 0;
		if (p.x < bx1 - FADE || p.x > bx2 + FADE || p.y < by1 - FADE || p.y > by2 + FADE) return FADE;
		double best = FADE;
		for (int i = 0; i < edge.Size(); i++)
		{
			Line l = level.lines[edge[i]];
			Vector2 a = l.v1.p, d = l.v2.p - a;
			double l2 = d dot d;
			double t = l2 > 0 ? clamp(((p - a) dot d) / l2, 0., 1.) : 0.;
			best = min(best, (p - (a + d * t)).Length());
		}
		return best;
	}

	// the volume at p in s for a player at time t
	double VolumeAt(Vector2 p, Sector s, int t)
	{
		if (t != AjarThen.T_AFTER) return 0;
		double f = 1 - SkyDist(p, s) / FADE;
		return f > 0 ? FULL * f * f : 0;
	}

	override void Tick()
	{
		Super.Tick();
		let mo = players[consoleplayer].mo;
		if (!mo || !when) return;
		int t = when.TimeOf(mo.pos.xy);
		dist = t == AjarThen.T_AFTER ? SkyDist(mo.pos.xy, mo.CurSector) : -1;
		volume = VolumeAt(mo.pos.xy, mo.CurSector, t);
		if (volume > 0)
		{
			if (!on) starts++;
			on = true;
			A_StartSound("ajar/wind", SLOT, CHANF_LOOPING, volume, ATTN_NONE);
			A_SoundVolume(SLOT, volume);
		}
		else if (on)
		{
			on = false;
			A_StopSound(SLOT);
		}
	}
}

// What was killed NOW lies AFTER as old remains (MAP25 only: ledger25.zs AjarLedger.WordsTick calls Update each time the
// player's time becomes AFTER, and on a load with him AFTER; PLAN.md, "MAP25: AFTER's music, the wind and the
// machine's hum (built 2026-12-03)"). For every monster lying dead NOW (a corpse: bCorpse, health 0 or less) without
// remains, its own last frame (the end of the state it is in) at the same spot AFTER (AjarThen.At), on the floor AFTER,
// in AjarDustAfter (src/trnslate.txt: darker than then.zs's old corpses, grey-brown, no blood left); none where that
// spot is not AFTER's, is out of the level, has no room (16 under the ceiling), or stands higher than a step (24) over
// the floor the corpse lies on NOW (a heap of rubble), or where the body's half-width round it reaches another such
// place (a wall). Remains of a monster gone, alive again (an arch-vile) or no longer NOW go at the same update.
// Nothing else: not solid, not shootable, no tid, not a monster, counted by nothing, moved by nothing; a monster
// that dies AFTER lies as it fell, and nothing of this is THEN or NOW.
class AjarAfterRemains : Actor
{
	const STEP = 24;
	const ROOM = 16;
	Actor who;                     // the monster lying dead NOW
	Default { +NOBLOCKMAP +NOGRAVITY +NOINTERACTION +DONTSPLASH +NOTONAUTOMAP Radius 1; Height 2; }
	States
	{
	Spawn:
		TNT1 A 0;
	Keep:
		#### # -1;
		Stop;
	}

	static bool Dead(Actor a) { return a && (a.bIsMonster || a.bCountKill) && a.bCorpse && a.health <= 0 && !a.player; }

	// is q AFTER, in the level, with room, and not over the floor fz by more than a step?
	static bool Fits(AjarThen when, Vector2 q, double fz)
	{
		if (when.TimeOf(q) != AjarThen.T_AFTER) return false;
		Sector s = level.PointInSector(q);
		double f = s.floorplane.ZAtPoint(q), c = s.ceilingplane.ZAtPoint(q);
		return level.IsPointInLevel((q, f + 1)) && c - f >= ROOM && f <= fz + STEP;
	}

	static AjarAfterRemains Make(AjarThen when, Actor a)
	{
		State s = a.CurState;
		for (int k = 0; s && s.Tics != -1 && k < 64; k++) s = s.NextState;
		if (!s) return null;
		Vector2 p = when.At(a.pos.xy, AjarThen.T_AFTER);
		if (!Fits(when, p, a.floorz)) return null;
		double fz = level.PointInSector(p).floorplane.ZAtPoint(p);
		double r = min(a.radius / 2, 16);
		for (int k = 0; k < 4; k++) if (!Fits(when, p + ((k & 1) ? r : -r, (k & 2) ? r : -r), fz)) return null;
		let c = AjarAfterRemains(Actor.Spawn("AjarAfterRemains", (p, fz)));
		if (!c) return null;
		c.sprite = s.sprite;
		c.frame = s.Frame;
		c.angle = a.angle;
		c.scale = a.scale;
		c.who = a;
		c.A_SetTranslation('AjarDustAfter');
		return c;
	}

	// brings the remains AFTER up to date with the dead NOW; returns how many there are
	static int Update(AjarThen when)
	{
		if (!when) return 0;
		Array<Actor> have;
		Array<AjarAfterRemains> drop;
		let it = ThinkerIterator.Create("AjarAfterRemains");
		AjarAfterRemains r;
		while (r = AjarAfterRemains(it.Next()))
		{
			if (!Dead(r.who) || when.TimeOf(r.who.pos.xy) != AjarThen.T_NOW) drop.Push(r);
			else have.Push(r.who);
		}
		for (int i = 0; i < drop.Size(); i++) drop[i].Destroy();
		Array<Actor> dead;
		let mi = ThinkerIterator.Create("Actor");
		Actor a;
		while (a = Actor(mi.Next())) if (Dead(a) && when.TimeOf(a.pos.xy) == AjarThen.T_NOW && have.Find(a) == have.Size()) dead.Push(a);
		int n = have.Size();
		for (int i = 0; i < dead.Size(); i++) if (Make(when, dead[i])) n++;
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the remains AFTER: %d (%d gone, %d dead NOW new)", n, drop.Size(), dead.Size());
		return n;
	}
}
