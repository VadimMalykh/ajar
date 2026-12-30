// The hatch door (the hatch door lab, map HATCH: tools/map_hatch.py; PLAN.md, "The hatch door lab"; MAP09 next).
// The tests: hatchtest.zs (MAP=HATCH MODE=n tools/smoke.sh).
//
// An AjarDoor with args[1] HATCH (16) and args[0] its far side's line id (ajarmap.far_id(16) = 216). It is a colour door
// in every respect, except that hung it never opens as a door: only the hatch in its leaf is open, so sight, shots and
// sound pass it and no body does. No verb of its own: picked up, hung, taken down and swapped by USE as any door.
//   H1  Label "HATCH"; picked up FIRST, hung HUNG; leaning and in the hand its own leaf (AJHX, nailed AJHZ: made, not
//       used), its back AJDR16 (the shut face of its far side, which wears AJTR16 / AJTF16), in the hand AJHXHAND, a weak
//       neutral glow.
//   H2  Hung in frame F (Hang links F and its far side P both ways, as any colour door), both recesses (the 16-deep
//       sectors in front of the two portal lines) stand with their floor at floor + SILL and their ceiling at
//       floor + TOP (Raise): an opening the leaf's width and TOP - SILL high, a shelf 16 deep in it. The faces this makes
//       on the two mouths carry the leaf's strips below and above the hatch (AJHXLOW / AJHX<trim>, the front, at the
//       frame; AJHCLOW / AJHCTR16, the back, at the far side). The leaning leaf is hidden while it hangs. Taken down (by
//       anyone: Unhang) both are put back as they were (Lower: heights, textures, offsets). Instant: no mover is left.
//       Before the planes move, whatever stands over either recess is put clear into its room (Clear: along the
//       recess's normal, to the first spot it fits, in steps of 8 up to 64 past the recess); a monster with no such
//       spot is telefragged; the player is never killed by it: with no spot for him the hang is refused (IN_WAY).
//       Refused (WILL_NOT): a frame (or a far side) that is not 64 by 96, one in a lift car (a sector tag), a map with
//       times (then.zs). A thief does not hang it where it is refused (enemies.zs).
//   H3  Bodies: a step of SILL (over 24) and an opening of TOP - SILL (under 56): nothing of Doom's walks or floats in.
//       Ajar's own: the thief (52 high) and the lodger (60) do not fit either; the thief does not take a hung hatch door
//       for a way (enemies.zs), the lodger finds its frame filled, AjarSense never leads a monster through it.
//       Seen through it, a monster is not led to it (it would stand in the mouth, muted, for good) but aims through it
//       (AjarHatchEye: its chase is given a mark just inside the hatch, on the line to where the player appears through
//       it, so that Doom's own attack fires through the opening; melee is off meanwhile, so a demon stands at the hatch).
//       A USE through the hatch at its own frame or leaf is refused by reach.zs with REACH.
//   H7  Colour() is 0, no colour's door (until 2026-12-30 it read 11, the ten-year door's): a route board's lamp stays
//       dark for it, no ambush's colour cause and no place of the jigsaw lock is its own.
// The hooks in ajar.zs (one line each): AjarDoor.BackTex, Label, Show; AjarHandler.Hang (Raise), Unhang (Lower),
// UseFrame (Refuses), SayHung (HUNG), TakeLeaning (FIRST), HandsDoNotReach (REACH), the status bar (HAND);
// enemies.zs: the thief (WillNot, IsHatch, Sprite), AjarSight.ClearTo (Hung), AjarSense.Look (AjarHatchEye.Through).

// Only so that the hatch door's sprites are loaded.
class AjarHatchLook : Actor
{
	States
	{
	Spawn:
		AJHX A -1;
		AJHZ A -1;
		Stop;
	}
}

// One hung hatch door's two recesses as they were (Raise), so that Lower puts them back. k 0: its frame's, 1: its far
// side's. (A thinker: a saved game keeps it, and the sector heights and side textures are the engine's own to keep.)
class AjarHatchSet : Thinker
{
	AjarDoor door;
	int portal[2];             // the portal lines' indices
	int mouth[2];              // the mouth lines' indices (the recess's room side)
	int face[2];               // which side of the mouth faces the room
	double floor[2], ceil[2];
	string top[2], bottom[2];
	double topX[2], topY[2], botX[2], botY[2];
}

// The mark a monster that sees the player through a hatch aims at (AjarHatchEye): shootable for Doom's chase, harmless.
class AjarHatchAim : Actor
{
	Default
	{
		Radius 4;
		Height 56;
		Health 1000;
		+NOBLOCKMAP +NOGRAVITY +SHOOTABLE +NODAMAGE +NOTARGET +NOINTERACTION
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

// A monster that sees the player through a hung hatch door (AjarSense.Look, Through): its chase is after an
// AjarHatchAim standing just inside the hatch on the line to where the player appears, so Doom's own attack fires
// through the opening and its walk brings it to the hatch, where one with no missile attack stops (no melee meanwhile). Let go when the player
// is seen straight, after 2 seconds without a sight of him through the hatch, or when the hatch door comes down.
class AjarHatchEye : Inventory
{
	Actor aim;
	int src;                   // the hatch's portal line on its side (index)
	Vector2 img;               // where the player appears through it
	int till;
	double ownRange;
	double ownSpeed;
	bool on, held;
	int fired;                 // (the tests) attacks started while aiming

	Default
	{
		+INVENTORY.UNDROPPABLE +INVENTORY.UNTOSSABLE
		Inventory.MaxAmount 1;
	}

	// AjarSense.Look: q seen through the door line l at img. Through a hung hatch: aimed at, never led. True: done here.
	static bool Through(AjarSense s, bool seen, Line l, Vector2 img, Actor q)
	{
		if (!seen || !AjarHatch.HatchLine(l) || !s.owner || !q) return false;
		Actor m = s.owner;
		let e = AjarHatchEye(m.FindInventory("AjarHatchEye"));
		if (!e)
		{
			m.GiveInventoryType("AjarHatchEye");
			e = AjarHatchEye(m.FindInventory("AjarHatchEye"));
			if (!e) return false;
		}
		bool idle = !m.target;
		s.via = null;
		s.Unmute();
		e.TakeAim(l, img);
		if (idle && m.SeeState)
		{
			m.A_StartSound(m.SeeSound, CHAN_VOICE);
			m.SetState(m.SeeState);
		}
		return true;
	}

	void TakeAim(Line l, Vector2 at)
	{
		src = l.Index();
		img = at;
		till = level.time + 70;
		if (!aim) aim = Actor.Spawn("AjarHatchAim", owner.pos);
		if (!on)
		{
			on = true;
			ownRange = owner.meleerange;
		}
		owner.meleerange = -10000;          // nothing to bite through a hatch
		Place();
		owner.target = aim;
	}

	// The mark: 2 short of the portal line, on the line from the monster to the image, at the height that keeps the
	// monster's aim (feet to feet, as Doom's SpawnMissile) on the image.
	bool Place()
	{
		Line l = level.lines[src];
		double at;
		if (!AjarSight.Crosses(l, owner.pos.xy, img, 0, at)) return false;
		Vector2 d = img - owner.pos.xy;
		double len = d.Length();
		if (len < 1) return false;
		double t = clamp(at - 2 / len, 0, 1);
		Vector2 p = owner.pos.xy + d * t;
		let pp = players[consoleplayer].mo;
		// (the player's height as seen through the portal: its two recesses' floors differ by what its floors do,
		// MAP09's 110 at 0 and 216 at -128; the lab's are level)
		Line dl = l.getPortalDestination();
		double dz = dl && l.frontsector && dl.frontsector ? l.frontsector.CenterFloor() - dl.frontsector.CenterFloor() : 0;
		double imgZ = pp ? pp.pos.z + dz : owner.pos.z;
		aim.SetOrigin((p, owner.pos.z + (imgZ - owner.pos.z) * t), false);
		return true;
	}

	void Stand(bool on)
	{
		if (on == held || !owner) return;
		held = on;
		if (on) { ownSpeed = owner.speed; owner.speed = 0; }
		else owner.speed = ownSpeed;
	}

	void Release()
	{
		if (!on) return;
		on = false;
		Stand(false);
		if (owner)
		{
			owner.meleerange = ownRange;
			if (owner.target == aim) owner.target = players[consoleplayer].mo;
		}
		if (aim) aim.Destroy();
		aim = null;
	}

	override void DoEffect()
	{
		Super.DoEffect();
		if (!on) return;
		let p = players[consoleplayer].mo;
		if (!owner || owner.health <= 0 || !p || p.health <= 0 || owner.target != aim || level.time > till || owner.CheckSight(p))
		{
			Release();
			return;
		}
		if ((level.time + owner.SpawnTime) % 4 == 0)
		{
			bool seen;
			Vector2 at;
			Line l;
			[seen, at, l] = AjarSight.DoorImage(owner, p);
			if (seen && AjarHatch.HatchLine(l)) { src = l.Index(); img = at; till = level.time + 70; }
		}
		if (!AjarHatch.HatchLine(level.lines[src]) || !Place()) { Release(); return; }
		owner.meleerange = -10000;
		// a monster with no missile attack (the demon), at the hatch's mouth (as near the mark as its box lets it come),
		// stands there. (Not one that shoots: at speed 0 Doom's chase keeps it from firing, its movecount never 0.)
		Stand(!owner.MissileState && (owner.pos.xy - aim.pos.xy).Length() <= owner.radius + 16 + 8);
		if (owner.MissileState && owner.InStateSequence(owner.CurState, owner.MissileState) && owner.tics == owner.CurState.tics) fired++;
	}

	override void OnDestroy()
	{
		if (aim) aim.Destroy();
		Super.OnDestroy();
	}
}

class AjarHatch play
{
	const HATCH = 16;          // AjarDoor args[1]
	const SILL = 28;           // hung, both recesses' floor this much over their room's (over 24: nothing steps up)
	const TOP = 76;            // and their ceiling (TOP - SILL under 56: no Doom body fits)
	const GLOW = 0xD0C0A0;     // a weak neutral glow
	const GLOW_R = 48;
	const HAND = "AJHXHAND";
	const BACK = "AJDR16";
	const FIRST = "The HATCH door: its leaf is fastened, only the hatch opens.\nSight, shots and sound pass. Nobody walks through.";
	const HUNG = "The HATCH door: its hatch opens where it always opens.";
	const WILL_NOT = "The HATCH door will not take this frame.";
	const IN_WAY = "Something stands in the HATCH door's far side.";
	const REACH = "Your hands do not reach through the hatch.";

	clearscope static bool IsHatch(AjarDoor d) { return d && d.args[1] == HATCH; }
	static int Sprite(AjarDoor d) { return Actor.GetSpriteIndex(d.nailer ? 'AJHZ' : 'AJHX'); }

	// AjarDoor.Show: leaning, its leaf; hung, nothing (the hatch is drawn by its frame's own faces: Raise)
	static void ShowDoor(AjarDoor d)
	{
		if (d.frame || d.nailer == d)
		{
			d.Hide();
			// hung, the leaf is shut in its frame: it stands (unseen) on the frame's line, where a press that comes
			// through the hatch from the far side meets it first (and reach.zs refuses it with REACH)
			let h = AjarHandler(EventHandler.Find("AjarHandler"));
			Line l = d.frame && h ? h.FindLine(d.frame.args[0]) : null;
			if (l)
			{
				Vector2 m = (l.v1.p + l.v2.p) / 2 + Normal(l);
				d.SetOrigin((m, l.frontsector.floorplane.ZatPoint(m)), false);
				d.angle = VectorAngle(l.delta.x, l.delta.y) + 90;
			}
			return;
		}
		d.Scale = (1, 1);
		d.sprite = Sprite(d);
		d.bInvisible = false;
		d.A_AttachLight('glow', DynamicLight.PointLight, GLOW, GLOW_R, GLOW_R, 0, (0, 0, 56));
		d.glowR = GLOW_R;
	}

	static AjarHatchSet SetOf(AjarDoor d)
	{
		let it = ThinkerIterator.Create("AjarHatchSet", Thinker.STAT_DEFAULT);
		AjarHatchSet s;
		while (s = AjarHatchSet(it.Next())) if (s.door == d) return s;
		return null;
	}

	// Is l one of the two portal lines of a hung (raised) hatch door?
	static bool HatchLine(Line l)
	{
		if (!l) return false;
		let it = ThinkerIterator.Create("AjarHatchSet", Thinker.STAT_DEFAULT);
		AjarHatchSet s;
		while (s = AjarHatchSet(it.Next())) if (s.door && (s.portal[0] == l.Index() || s.portal[1] == l.Index())) return true;
		return false;
	}

	// Is the hatch door d hung, its recesses raised?
	clearscope static bool Raised(AjarDoor d)
	{
		if (!IsHatch(d) || !d.frame) return false;
		let it = ThinkerIterator.Create("AjarHatchSet", Thinker.STAT_DEFAULT);
		AjarHatchSet s;
		while (s = AjarHatchSet(it.Next())) if (s.door == d) return true;
		return false;
	}

	// The recess in front of portal line `id` (its front sector) and its mouth: the two-sided line of the recess
	// parallel to the portal line that is not the stub's. Its room side: the side whose sector is not the recess.
	static Sector, Line, int Recess(AjarHandler h, int id)
	{
		Line pl = h.FindLine(id);
		if (!pl || !pl.frontsector) return null, null, 0;
		Sector r = pl.frontsector, stub = pl.backsector;
		Vector2 u = pl.delta.Unit();
		for (int i = 0; i < r.lines.Size(); i++)
		{
			Line l = r.lines[i];
			if (l == pl || !l.backsector || l.frontsector == stub || l.backsector == stub) continue;
			if (abs(l.delta.Unit() dot u) < 0.999) continue;
			return r, l, l.frontsector == r ? 1 : 0;
		}
		return r, null, 0;
	}

	// A recess this door can be hung over: 64 wide, 96 high, in no lift car, with one mouth.
	static bool Fits(AjarHandler h, int id)
	{
		Line pl = h.FindLine(id);
		Sector r;
		Line mouth;
		int rs;
		[r, mouth, rs] = Recess(h, id);
		if (!pl || !r || !mouth) return false;
		if (abs(pl.delta.Length() - 64) > 0.5 || abs(mouth.delta.Length() - 64) > 0.5) return false;
		if (abs(r.CenterCeiling() - r.CenterFloor() - 96) > 0.5) return false;
		for (int i = 0; i < r.CountTags(); i++) if (r.GetTag(i)) return false;     // a lift car's (ajarmap.LIFT): it rides
		return true;
	}

	// The hatch door d will not hang in f: its frame or its far side not as Fits wants, or a map with times.
	static bool WillNot(AjarHandler h, AjarDoor d, AjarFrame f)
	{
		return IsHatch(d) && f && (AjarThen.Find() || !Fits(h, f.args[0]) || !Fits(h, d.args[0]));
	}

	// AjarHandler.UseFrame: the hatch door in the hand, and f would take it (hung, or swapped in). True: refused here.
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user)
	{
		AjarDoor d = h.carried;
		if (!IsHatch(d)) return false;
		if (WillNot(h, d, f)) { h.Say(WILL_NOT); return true; }
		if (!Clear(h, f.args[0], true) || !Clear(h, d.args[0], true)) { h.Say(IN_WAY); return true; }
		return false;
	}

	// --- the recess's room: whatever stands over it is put clear ----------------------------------------------------
	// The recess of portal line pl, `depth` deep (to its mouth): across 0 at the portal line, growing into the room.
	// (Normal: the portal line's front, its recess, then the room. Not an out Vector2: the VM has none.)
	static Vector2 Normal(Line pl) { Vector2 u = pl.delta.Unit(); return (u.y, -u.x); }     // the right: the front
	static double, double Across(Line pl, Vector2 p)
	{
		Vector2 w = p - pl.v1.p;
		return w dot Normal(pl), w dot pl.delta.Unit();
	}

	static bool Over(Actor a, Line pl, double depth)
	{
		double across, along;
		[across, along] = Across(pl, a.pos.xy);
		Vector2 u = pl.delta.Unit();
		double r = a.radius * (abs(u.x) + abs(u.y));         // the box, seen across the line
		return across > -r && across < depth + r && along > -r && along < pl.delta.Length() + r;
	}

	// Everything solid that stands over the recess of portal line `id` is put into its room (dry: only whether the
	// player could be). False: the player could not be.
	static bool Clear(AjarHandler h, int id, bool dry)
	{
		Line pl = h.FindLine(id);
		Sector r;
		Line mouth;
		int rs;
		[r, mouth, rs] = Recess(h, id);
		if (!pl || !mouth) return true;
		Vector2 n = Normal(pl);
		double depth, along;
		[depth, along] = Across(pl, mouth.v1.p);
		bool ok = true;
		let it = ThinkerIterator.Create("Actor");
		Actor a;
		Array<Actor> over;
		while (a = Actor(it.Next()))
		{
			if (!(a.bSolid || a.player) || a.bNoBlockmap || a.health <= 0 || a is "AjarDoor") continue;
			if (Over(a, pl, depth)) over.Push(a);
		}
		for (int i = 0; i < over.Size(); i++)
		{
			a = over[i];
			double across;
			[across, along] = Across(pl, a.pos.xy);
			Vector2 u = pl.delta.Unit();
			double rr = a.radius * (abs(u.x) + abs(u.y));
			Vector3 was = a.pos;
			bool placed = false;
			for (int k = 0; k <= 8 && !placed; k++)
			{
				Vector2 p = a.pos.xy + n * (depth + rr + 1 - across + 8 * k);
				if (a.CheckPosition(p))
				{
					placed = true;
					if (!dry) a.SetOrigin((p, a.pos.z), false);
				}
			}
			if (dry) { if (!placed && a.player) ok = false; continue; }
			if (placed)
			{
				a.vel.xy = (0, 0);
				a.ClearInterpolation();
				Info(String.Format("put clear: %s from (%.1f,%.1f) to (%.1f,%.1f)", a.GetClassName(), was.x, was.y, a.pos.x, a.pos.y));
			}
			else if (!a.player)
			{
				Info(String.Format("no room: %s at (%.1f,%.1f) telefragged", a.GetClassName(), a.pos.x, a.pos.y));
				a.DamageMobj(null, null, 1000000, 'Telefrag');
			}
			else ok = false;
		}
		return ok;
	}

	static void Info(string s) { if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info hatch %s", s); }

	// --- the two recesses raised and put back --------------------------------------------------------------------
	static void Planes(Sector r, double fz, double cz)
	{
		double f = r.CenterFloor(), c = r.CenterCeiling();
		if (cz > c) r.MoveCeiling(cz - c + 1, r.ceilingplane.PointToDist(r.centerspot, cz), -1, 1, false);
		if (fz != f) r.MoveFloor(abs(fz - f) + 1, r.floorplane.PointToDist(r.centerspot, fz), -1, fz > f ? 1 : -1, false, true);
		if (cz < c) r.MoveCeiling(c - cz + 1, r.ceilingplane.PointToDist(r.centerspot, cz), -1, -1, false);
	}

	static TextureID Tex(string name) { return TexMan.CheckForTexture(name, TexMan.Type_Any); }

	// AjarHandler.Hang (d already linked and in f): the hatch only is open.
	static void Raise(AjarHandler h, AjarDoor d, AjarFrame f)
	{
		if (!IsHatch(d) || SetOf(d)) return;
		if (WillNot(h, d, f))
		{
			// (UseFrame refuses this, and the thief does not try: a script's hang. Not left open as a door: shut)
			Info(String.Format("will not take frame %d: hung shut", f.args[0]));
			h.Link(f.args[0], 0, BACK);
			h.Link(d.args[0], 0, BACK);
			return;
		}
		Clear(h, f.args[0], false);
		Clear(h, d.args[0], false);
		let s = new("AjarHatchSet");
		s.door = d;
		for (int k = 0; k < 2; k++)
		{
			int id = k ? d.args[0] : f.args[0];
			Sector r;
			Line mouth;
			int rs;
			[r, mouth, rs] = Recess(h, id);
			s.portal[k] = h.FindLine(id).Index();
			s.mouth[k] = mouth.Index();
			s.face[k] = rs;
			s.floor[k] = r.CenterFloor();
			s.ceil[k] = r.CenterCeiling();
			Side sd = mouth.sidedef[rs];
			s.top[k] = TexMan.GetName(sd.GetTexture(Side.top));
			s.bottom[k] = TexMan.GetName(sd.GetTexture(Side.bottom));
			s.topX[k] = sd.GetTextureXOffset(Side.top);
			s.topY[k] = sd.GetTextureYOffset(Side.top);
			s.botX[k] = sd.GetTextureXOffset(Side.bottom);
			s.botY[k] = sd.GetTextureYOffset(Side.bottom);
			// the room's floor: the recess's own, as built (level with its room)
			Planes(r, s.floor[k] + SILL, s.floor[k] + TOP);
			string up = (k ? "AJHC" : "AJHX") .. s.top[k].MakeUpper().Mid(2);
			if (!Tex(up).IsValid()) up = k ? "AJHCTR16" : "AJHXTRIM";
			sd.SetTexture(Side.top, Tex(up));
			sd.SetTexture(Side.bottom, Tex(k ? "AJHCLOW" : "AJHXLOW"));
			for (int part = Side.top; part <= Side.bottom; part += 2)
			{
				sd.SetTextureXOffset(part, 0);
				sd.SetTextureYOffset(part, 0);
			}
			Info(String.Format("raised %d: floor %.0f ceiling %.0f, mouth %s / %s (was %s / %s)", id, r.CenterFloor(), r.CenterCeiling(),
				up, k ? "AJHCLOW" : "AJHXLOW", s.top[k], s.bottom[k]));
		}
	}

	// AjarHandler.Unhang (d still in its frame): both recesses as they were.
	static void Lower(AjarHandler h, AjarDoor d)
	{
		let s = SetOf(d);
		if (!s) return;
		for (int k = 0; k < 2; k++)
		{
			Line pl = level.lines[s.portal[k]];
			Sector r = pl.frontsector;
			Planes(r, s.floor[k], s.ceil[k]);
			Side sd = level.lines[s.mouth[k]].sidedef[s.face[k]];
			sd.SetTexture(Side.top, Tex(s.top[k]));
			sd.SetTexture(Side.bottom, Tex(s.bottom[k]));
			sd.SetTextureXOffset(Side.top, s.topX[k]);
			sd.SetTextureYOffset(Side.top, s.topY[k]);
			sd.SetTextureXOffset(Side.bottom, s.botX[k]);
			sd.SetTextureYOffset(Side.bottom, s.botY[k]);
		}
		Info(String.Format("lowered: floors %.0f, %.0f", level.lines[s.portal[0]].frontsector.CenterFloor(), level.lines[s.portal[1]].frontsector.CenterFloor()));
		s.Destroy();
	}

	// AjarHandler.HandsDoNotReach: the first portal along a refused press is a hung hatch's: its own words.
	static bool ThroughHatch(AjarHandler h, Actor user)
	{
		let pp = PlayerPawn(user);
		if (!pp) return false;
		Vector2 from = user.pos.xy, dir = Actor.AngleToVector(user.angle);
		double range = pp.UseRange + 1, best = range + 1;
		Line first;
		let it = BlockLinesIterator.CreateFromPos((from + dir * range / 2, user.pos.z), user.height, range / 2 + 1);
		while (it.Next())
		{
			Line w = it.CurLine;
			if (!w.isLinePortal()) continue;
			double t = AjarLeafRoom.RayHit(from, dir, w.v1.p, w.v2.p);
			if (t >= 0 && t < best) { best = t; first = w; }
		}
		return HatchLine(first);
	}
}
