// The Trio (the Trio lab, map TRIO: tools/map_trio.py; PLAN.md, "The Trio lab"; MAP13 next, if he chooses it).
// The tests: triotest.zs (MAP=TRIO MODE=n tools/smoke.sh).
//
// Three AjarDoor things with args[1] BLACK (18), args[4] 0 (no Pair), and in the map args[3] = 10 x the trio's number
// + the leaf's index (1 I, 2 II, 3 III; ajarmap.trio). At load (Load, from AjarHandler.WorldLoaded, before anything
// else looks at a door) args[3] goes into trioNo and trioIdx and is 0 from then on, as the old door's and the rusted
// leaf's flags are, so that a leaf that starts hung is not taken for a fixed doorway.
//   T1  A leaf has no far side of its own. Hung, args[0] is the line of the frame where the leaf it opens onto hangs,
//       or 0: then it is a shut door, its own face on its frame's line (as a Pair's leaf hung alone, Shut()).
//   T2  Which leaf, by the rule (AjarHandler.trioRule, from the cvar ajar_trio_rule at load; AjarTrioLever flips it):
//       RING (0, rule A): I onto II, II onto III, III onto I, always; NEXT (1, rule B): each leaf onto the next of
//       I, II, III, I that hangs somewhere (two hung: a Pair; three: a ring, one way).
//       Rule B is the game's rule (Vadim, 2026-12-09: "B"): the cvar's default is 1, and a level starts in it. Rule A
//       is kept for the lab's lever, as the other rule to compare, and for the tests that set the cvar to 0.
//   T3  ONE WAY: Link(its frame, the target's frame) and nothing back. What the target's frame opens onto is the
//       target's own business. Every hang, take-down and swap of a leaf (Hang, Unhang), and every flip of the rule,
//       works all of them out again at once (Relink).
//   T4  Hangs in any plain frame as a Pair's leaf does; not in a far side (no frame there). Brass and `only` frames:
//       as a Pair's leaf (UseFrame's own rules: no new case). It never makes a way out: no far side, no home.
//   T5  Refused (WILL_NOT): a map with times (then.zs), with a lift (an AjarLiftButton), with a thief. The thief takes
//       no leaf, leaning or hung (enemies.zs). Out of the Stray pool (StrayPool: a leaf's args[0] is a frame).
//   T6  Monsters (enemies.zs): AjarSight.DoorImage looks through a leaf one way only (into its frame, out of its
//       target's); AjarSense.Look, when no door shows the player, takes a Way by up to three links, one way each
//       (only a monster that has been awake: a Way is no sight, and wakes nothing), and on a map with a Trio a player seen straight but on another floor (more than 24 apart) is not walked at
//       straight while such a way exists (as MAP16's dogged barons).
// The hooks in ajar.zs (one line each): AjarDoor.BackTex, Label, Show, Shut; AjarHandler.StrayPool, Hang, Unhang,
// SayHung, UseFrame (Refuses), TakeLeaning (First), WorldLoaded (LoadAll, the rule), WorldTick (Unstick), the test dispatcher and the
// autotest's clearing of monsters (stand down for TRIO), the status bar (Back); enemies.zs: DoorImage, the thief,
// AjarSense.Look.

// A leaf's trio and index (Load), and the rule that holds (T2; a saved game keeps them).
extend class AjarDoor
{
	int trioNo, trioIdx;       // a Trio's leaf: its trio's number (1 on) and its index (1 I, 2 II, 3 III); 0: no leaf
}
extend class AjarHandler
{
	int trioRule;              // AjarTrio.RING (rule A) or NEXT (rule B)
	bool trioAny;              // a Trio on this map (LoadAll): WorldTick's Unstick
}

// Only so that the leaves' sprites are loaded.
class AjarTrioLook : Actor
{
	States
	{
	Spawn:
		AJ3I A -1;
		AJ3J A -1;
		AJ3K A -1;
		Stop;
	}
}

// The rule's lever (ajarmap: map_trio.py; DoomEdNum 20620): its line (args[0]) calls Thing_Activate on it. args[1]
// the sign's line. Pulled: the rule flips, every leaf is linked again, a line says which rule holds.
class AjarTrioLever : Actor
{
	Default
	{
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}

	override void PostBeginPlay()
	{
		Super.PostBeginPlay();
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) AjarTrio.ShowRule(h);
	}

	override void Activate(Actor activator)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		AjarTrio.Flip(h);
		if (activator) activator.A_StartSound("switches/normbutn", CHAN_AUTO);
	}
}

// A point that looks for a way on (AjarTrio.Way): where a monster would stand, 48 in front of a frame it came out of.
class AjarTrioProbe : Actor
{
	Default
	{
		Radius 16;
		Height 56;
		+NOBLOCKMAP +NOGRAVITY +INVISIBLE +NOTARGET +DONTSPLASH
	}
	States
	{
	Spawn:
		TNT1 A -1;
		Stop;
	}
}

class AjarTrio play
{
	const BLACK = 18;     // (17 is BLANK III, blank.zs)
	const RING = 0;
	const NEXT = 1;
	const GLOW = 0xC8C8D8;
	const GLOW_R = 48;
	const HOPS = 3;            // the most links a monster's Way takes
	const WILL_NOT = "The BLACK trio does not hang on this map.";
	const RULE_A = "RULE A: I onto II, II onto III, III onto I.";
	const RULE_B = "RULE B: each leaf onto the next that hangs.";

	clearscope static bool IsTrio(AjarDoor d) { return d && d.args[1] == BLACK; }
	clearscope static string Numeral(int i) { return i == 1 ? "I" : i == 2 ? "II" : i == 3 ? "III" : "?"; }
	clearscope static string Name(AjarDoor d) { return "BLACK " .. Numeral(d.trioIdx); }
	clearscope static string Back(AjarDoor d) { return String.Format("AJ3LF%d", clamp(d.trioIdx, 1, 3)); }

	// --- load --------------------------------------------------------------------------------------------------------
	static void Load(AjarDoor d)
	{
		if (!IsTrio(d) || d.trioIdx) return;
		d.trioNo = d.args[3] / 10;
		d.trioIdx = d.args[3] % 10;
		d.args[3] = 0;
	}
	static bool LoadAll()
	{
		bool any = false;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) { Load(d); if (IsTrio(d)) any = true; }
		return any;
	}
	// Is there a Trio on this map? (enemies.zs asks it four times a second for each monster: a level's doors are few)
	static bool Any()
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (IsTrio(d)) return true;
		return false;
	}

	// --- the rule ----------------------------------------------------------------------------------------------------
	static AjarDoor Leaf(AjarDoor d, int idx)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor o;
		while (o = AjarDoor(it.Next())) if (IsTrio(o) && o.trioNo == d.trioNo && o.trioIdx == idx) return o;
		return null;
	}
	// The index of the leaf after d's: I, II, III, I.
	clearscope static int NextIdx(int i) { return i % 3 + 1; }
	// The leaf hung d opens onto under the rule, or null: shut (or d hangs nowhere).
	static AjarDoor Target(AjarHandler h, AjarDoor d)
	{
		if (!IsTrio(d) || !d.frame) return null;
		int i = d.trioIdx;
		for (int k = 0; k < 2; k++)
		{
			i = NextIdx(i);
			AjarDoor o = Leaf(d, i);
			if (o && o != d && o.frame) return o;
			if (h.trioRule == RING) break;
		}
		return null;
	}
	// Every leaf's link worked out again (T2, T3): its frame's line onto its target's frame, one way, or shut.
	static void Relink(AjarHandler h)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
		{
			if (!IsTrio(d)) continue;
			if (!d.frame) { d.args[0] = 0; continue; }
			AjarDoor t = Target(h, d);
			d.args[0] = t ? t.frame.args[0] : 0;
			h.Link(d.frame.args[0], d.args[0], d.BackTex());
			d.Show();
		}
	}

	// AjarHandler.Hang and Unhang: a leaf (true: done here).
	static bool Hang(AjarHandler h, AjarDoor d, AjarFrame f)
	{
		if (!IsTrio(d)) return false;
		d.frame = f;
		d.carried = false;
		f.door = d;
		d.args[0] = 0;
		h.PoseLeaf(d, f);
		Relink(h);
		h.ChainUpdate();
		return true;
	}
	static AjarDoor Unhang(AjarHandler h, AjarFrame f)
	{
		AjarDoor d = f.door;
		h.Link(f.args[0], 0, AjarHandler.FRAME_TEX);
		f.door = null;
		d.frame = null;
		d.carried = true;
		d.args[0] = 0;
		d.Hide();
		Relink(h);
		h.ChainUpdate();
		return d;
	}

	// The lever: the other rule.
	static void Flip(AjarHandler h)
	{
		h.trioRule = h.trioRule == RING ? NEXT : RING;
		Relink(h);
		ShowRule(h);
		h.Say(h.trioRule == RING ? RULE_A : RULE_B);
	}
	// The lever's and the sign's pictures (the hall's side of the loft's face) as the rule is.
	static void ShowRule(AjarHandler h)
	{
		let it = ThinkerIterator.Create("AjarTrioLever");
		Actor lv;
		while (lv = Actor(it.Next()))
		{
			SetLower(h.FindLine(lv.args[0]), h.trioRule == RING ? "AJTRLV0" : "AJTRLV1");
			SetLower(h.FindLine(lv.args[1]), h.trioRule == RING ? "AJTRSA" : "AJTRSB");
		}
	}
	static void SetLower(Line l, string tex)
	{
		if (!l || !l.backsector) return;
		// the side whose sector's floor is the lower: the hall's
		int s = l.frontsector.CenterFloor() < l.backsector.CenterFloor() ? 0 : 1;
		l.sidedef[s].SetTexture(Side.bottom, TexMan.CheckForTexture(tex, TexMan.Type_Any));
	}

	// AjarHandler.WorldTick, on a map with a Trio: one who comes out of a shut leaf's frame (another leaf opens onto it)
	// is let out by the engine onto the frame's line, its box across that line, which is walled: stuck there for good.
	// It is set clear, its box just in front of the line (the measure: the Trio lab, MODE=5, the trap).
	static void Unstick(AjarHandler h)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next()))
		{
			if (!IsTrio(d) || !d.frame || d.args[0]) continue;
			Line l = h.FindLine(d.frame.args[0]);
			if (!l) continue;
			Vector2 mid = (l.v1.p + l.v2.p) / 2;
			Vector2 along = l.delta.Unit();
			Vector2 n = (along.y, -along.x);
			double half = l.delta.Length() / 2;
			let bi = BlockThingsIterator.CreateFromPos(mid.x, mid.y, 0, 0, half + 64, false);
			while (bi.Next())
			{
				Actor a = bi.thing;
				if (!a || !(a.player || a.bIsMonster) || a.health <= 0) continue;
				Vector2 off = a.pos.xy - mid;
				double ahead = off dot n;
				double across = off dot along;
				if (ahead < -1 || ahead > a.radius - 0.5 || abs(across) > half) continue;
				a.SetOrigin((mid + along * across + n * (a.radius + 1), a.pos.z), true);
			}
		}
	}

	// --- the leaf's look and words -----------------------------------------------------------------------------------
	static void ShowDoor(AjarDoor d)
	{
		if (d.Shut()) { d.Hide(); return; }      // its face on its frame's line (Relink's Link)
		static const name spr[] = { 'AJ3I', 'AJ3I', 'AJ3J', 'AJ3K' };
		if (!d.frame) d.Scale = (1, 1);
		d.sprite = Actor.GetSpriteIndex(spr[clamp(d.trioIdx, 0, 3)]);
		d.bInvisible = false;
		d.bOnlyVisibleInMirrors = false;
		d.A_AttachLight('glow', DynamicLight.PointLight, GLOW, GLOW_R, GLOW_R, 0, (0, 0, 56));
		d.glowR = GLOW_R;
	}

	static string Head(AjarDoor d) { return "Leaf " .. Numeral(d.trioIdx) .. " of the BLACK trio."; }
	// Picked up, and hung where it opens.
	static string First(AjarHandler h, AjarDoor d)
	{
		if (h.trioRule == RING) return Head(d) .. " It opens onto leaf " .. Numeral(NextIdx(d.trioIdx)) .. ",\nwherever that hangs.";
		return Head(d) .. " It opens onto the next\nleaf of the three that hangs.";
	}
	static string Hung(AjarHandler h, AjarDoor d)
	{
		if (d.args[0])
		{
			if (h.trioRule == RING) return First(h, d);
			AjarDoor t = Target(h, d);
			return First(h, d) .. (t ? " Now: leaf " .. Numeral(t.trioIdx) .. "." : "");
		}
		if (h.trioRule == RING) return Head(d) .. " It stays shut\nuntil leaf " .. Numeral(NextIdx(d.trioIdx)) .. " hangs in a frame somewhere.";
		return Head(d) .. " It stays shut\nuntil another leaf of the three hangs somewhere.";
	}
	// AjarHandler.SayHung (true: said here).
	static bool SaysHung(AjarHandler h, AjarDoor d, AjarDoor old)
	{
		if (!IsTrio(d)) return false;
		h.Say((old ? "You swap the " .. old.Label() .. " door for " .. d.Label() .. ".\n" : "") .. Hung(h, d));
		return true;
	}

	// --- refusals (T5) -----------------------------------------------------------------------------------------------
	static bool WillNot(AjarHandler h, AjarDoor d)
	{
		if (!IsTrio(d)) return false;
		if (AjarThen.Find()) return true;
		if (ThinkerIterator.Create("AjarLiftButton").Next()) return true;
		let it = ThinkerIterator.Create("AjarThief");
		Actor t;
		while (t = Actor(it.Next())) if (t.health > 0) return true;
		return false;
	}
	// AjarHandler.UseFrame: a leaf in the hand, and f would take it (hung, or swapped in). True: refused here.
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user)
	{
		if (!WillNot(h, h.carried)) return false;
		h.Say(WILL_NOT);
		return true;
	}

	// --- monsters (T6) -----------------------------------------------------------------------------------------------
	// AjarSense.Look, when no door shows `who` its quarry q: a way by Trio links, one way each, up to HOPS of them.
	// Found when, out of the last link (48 in front of the frame it comes out of), q is in sight on a floor within 24
	// of q's. Returns the first link's frame line and where, beyond it, the far end appears (as DoorImage's image).
	static bool, Vector2, Line Way(Actor who, Actor q)
	{
		Vector2 img;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h || !who || !q) return false, img, null;
		Array<AjarDoor> hung;
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) if (IsTrio(d) && d.frame && d.args[0]) hung.Push(d);
		if (!hung.Size()) return false, img, null;
		let probe = Actor.Spawn("AjarTrioProbe", who.pos);
		if (!probe) return false, img, null;
		probe.A_SetSize(who.radius, who.height);
		for (int k = 0; k < hung.Size(); k++)
		{
			Line a = h.FindLine(hung[k].frame.args[0]);
			Line b = h.FindLine(hung[k].args[0]);
			if (!a || !b) continue;
			double ang;
			img = AjarSight.ImageThrough(a, b, Front(b, 64));
			if (!AjarSight.ClearTo(who, a, img, 2, ang)) continue;
			if (Reaches(h, probe, b, q, hung, 1)) { probe.Destroy(); return true, img, a; }
		}
		probe.Destroy();
		return false, img, null;
	}
	static Vector2 Front(Line l, double dist)
	{
		Vector2 n = (l.delta.y, -l.delta.x);
		return (l.v1.p + l.v2.p) / 2 + n.Unit() * dist;
	}
	static bool Reaches(AjarHandler h, Actor probe, Line exit, Actor q, Array<AjarDoor> hung, int depth)
	{
		Vector2 e = Front(exit, 48);
		double z = level.PointInSector(e).floorplane.ZAtPoint(e);
		probe.SetOrigin((e, z), false);
		if (abs(q.floorz - z) <= 24 && probe.CheckSight(q, SF_IGNOREVISIBILITY)) return true;
		if (depth >= HOPS) return false;
		for (int k = 0; k < hung.Size(); k++)
		{
			Line c = h.FindLine(hung[k].frame.args[0]);
			Line d = h.FindLine(hung[k].args[0]);
			if (!c || !d) continue;
			double ang;
			probe.SetOrigin((e, z), false);
			if (!AjarSight.ClearTo(probe, c, AjarSight.ImageThrough(c, d, Front(d, 64)), 2, ang)) continue;
			if (Reaches(h, probe, d, q, hung, depth + 1)) return true;
		}
		return false;
	}
}
