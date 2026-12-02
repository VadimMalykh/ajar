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
