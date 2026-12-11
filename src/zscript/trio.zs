// The Trio (the Trio lab, map TRIO: tools/map_trio.py; PLAN.md, "The Trio lab"; MAP13 next, if he chooses it).
// The tests: triotest.zs (MAP=TRIO MODE=n tools/smoke.sh).
//
// Three AjarDoor things with args[1] BLACK (18), args[4] 0 (no Pair), and in the map args[3] = 10 x the trio's number
// + the leaf's index (1 I, 2 II, 3 III; ajarmap.trio). At load (Load, from AjarHandler.WorldLoaded, before anything
// else looks at a door) args[3] goes into trioNo and trioIdx and is 0 from then on, as the old door's and the rusted
// leaf's flags are, so that a leaf that starts hung is not taken for a fixed doorway.
//   T1  A leaf has no far side of its own. Hung, args[0] is the line of the frame where the leaf it opens onto hangs,
//       or 0: then it is a shut door, its own face on its frame's line (as a Pair's leaf hung alone, Shut()).
//   T2  Which leaf, by the rule (AjarHandler.trioRule, from the cvar ajar_trio_rule at load): NEXT (1, rule B): each
//       leaf onto the next of I, II, III, I that hangs somewhere (two hung: a Pair; three: a ring, one way).
//       Rule B is the game's rule and the only one in play (Vadim, 2026-12-09: "B"; 2026-12-10, the lab's lever
//       taken out by the task trio-b-only): the cvar's default is 1, and nothing a player can reach changes it.
//       RING (0, rule A): I onto II, II onto III, III onto I, always; kept for the tests only, which set the cvar to
//       0 on GZDoom's command line (triotest.zs: MODES 1, 3, 4) or trioRule itself (triotest.zs SetRule, MODE 2).
//   T3  ONE WAY: Link(its frame, the target's frame) and nothing back. What the target's frame opens onto is the
//       target's own business. Every hang, take-down and swap of a leaf (Hang, Unhang) works all of them out again
//       at once (Relink; a test that sets the rule calls it too).
//   T4  Hangs in any plain frame as a Pair's leaf does; not in a far side (no frame there). Brass and `only` frames:
//       as a Pair's leaf (UseFrame's own rules: no new case). It never makes a way out: no far side, no home.
//   T5  Refused (WILL_NOT): a map with times (then.zs), with a thief. The thief takes no leaf, leaning or hung
//       (enemies.zs). Out of the Stray pool (StrayPool: a leaf's args[0] is a frame). A map with a lift (an
//       AjarLiftButton) refuses a leaf too, unless it has black frames (T7) and none of them stands in a lift car (a
//       sector with a button's tag, ajarmap.LIFT): then no leaf ever hangs in the car or opens onto it (MAP12's test
//       bay, 2026-12-11; LiftKept). Why a lift was refused (the lab, 2026-12-09): no rule of lift.zs was found that a
//       leaf breaks; the lab refused what tools/solve.py does not model, and the solver had never been run with a one-way link
//       out of or into a moving room (a frame in the car belongs to whichever landing the car stands at, and every
//       lift.zs rule for a door in a car, LiftTick, LiftOtherFloor, the brass frames' level, was written for doors
//       whose links run both ways). With every black frame off the car a leaf meets none of that.
//   T6  Monsters (enemies.zs): AjarSight.DoorImage looks through a leaf one way only (into its frame, out of its
//       target's); AjarSense.Look, when no door shows the player, takes a Way by up to three links, one way each
//       (only a monster that has been awake: a Way is no sight, and wakes nothing), and on a map with a Trio a player seen straight but on another floor (more than 24 apart) is not walked at
//       straight while such a way exists (as MAP16's dogged barons).
//   T7  Black frames (MAP13's ring; ajarmap.black_frame): a frame with args[4] BLACK_FRAME takes only the leaves whose
//       bits its args[1] has, nothing else; on a map with one a leaf hangs in no other frame (BlackRefuses, from Refuses).
//   T8  A mounted leaf (MAP12's test bay; ajarmap.trio(mounted=)): in the map args[3] + MOUNTED_LEAF. It starts hung and
//       is AjarDoor.rusted, the rule of MAP26's rusted Pair leaf: nobody takes it down or swaps it out (UseFrame says
//       Mounted() in the leaf's voice), the thief leaves it (Stuck(); it takes no leaf anyway), and it opens onto the
//       next leaf that hangs and is relinked as any leaf.
// The hooks in ajar.zs (one line each): AjarDoor.BackTex, Label, Show, Shut; AjarHandler.StrayPool, Hang, Unhang,
// SayHung, UseFrame (Refuses; a mounted leaf's words, T8), TakeLeaning (First), WorldLoaded (LoadAll, the rule), WorldTick (Unstick), the test dispatcher and the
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
	const RING = 0;            // rule A: the tests' only (T2)
	const NEXT = 1;            // rule B: the game's
	const GLOW = 0xC8C8D8;
	const GLOW_R = 48;
	const HOPS = 3;            // the most links a monster's Way takes
	const WILL_NOT = "The BLACK trio does not hang on this map.";
	const MOUNTED_LEAF = 100;  // args[3] in the map, added to 10 x trio + index: a leaf hung from the start and mounted (T8)

	clearscope static bool IsTrio(AjarDoor d) { return d && d.args[1] == BLACK; }
	clearscope static string Numeral(int i) { return i == 1 ? "I" : i == 2 ? "II" : i == 3 ? "III" : "?"; }
	clearscope static string Name(AjarDoor d) { return "BLACK " .. Numeral(d.trioIdx); }
	clearscope static string Back(AjarDoor d) { return String.Format("AJ3LF%d", clamp(d.trioIdx, 1, 3)); }

	// --- load --------------------------------------------------------------------------------------------------------
	static void Load(AjarDoor d)
	{
		if (!IsTrio(d) || d.trioIdx) return;
		int v = d.args[3];
		if (v >= MOUNTED_LEAF)
		{
			v -= MOUNTED_LEAF;
			d.rusted = d.args[2] != 0;       // (T8: only a leaf the map hangs; ajarmap.trio asserts it)
		}
		d.trioNo = v / 10;
		d.trioIdx = v % 10;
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
	// USE at a mounted leaf (T8), with empty hands or a door in them (AjarHandler.UseFrame)
	static string Mounted(AjarDoor d) { return Head(d) .. " Fitted:\nit is bolted to its frame."; }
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
		if (ThinkerIterator.Create("AjarLiftButton").Next() && !LiftKept()) return true;
		let it = ThinkerIterator.Create("AjarThief");
		Actor t;
		while (t = Actor(it.Next())) if (t.health > 0) return true;
		return false;
	}
	// T5: a map with a lift, where the Trio keeps off the car: it has a black frame, and none stands in a sector that
	// carries a lift button's tag (the car and the recesses in its walls, ajarmap.LIFT)
	static bool LiftKept()
	{
		bool any = false;
		let it = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(it.Next()))
		{
			if (!IsBlackFrame(f)) continue;
			any = true;
			let bi = ThinkerIterator.Create("AjarLiftButton");
			Actor b;
			while (b = Actor(bi.Next()))
			{
				let si = level.CreateSectorTagIterator(b.args[0]);
				int i;
				while ((i = si.Next()) >= 0) if (i == f.CurSector.Index()) return false;
			}
		}
		return any;
	}
	// AjarHandler.UseFrame: a door in the hand, and f would take it (hung, or swapped in). True: refused here.
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user)
	{
		if (WillNot(h, h.carried))
		{
			h.Say(WILL_NOT);
			return true;
		}
		return BlackRefuses(h, f);
	}

	// --- black frames (T7; MAP13's ring, ajarmap.black_frame) ------------------------------------------------------
	// A black frame (AjarFrame args[4] BLACK_FRAME) takes only the leaves whose bits its args[1] has (bit i: leaf i),
	// and no other door. On a map that has a black frame, a leaf hangs in no other frame (the lab TRIO has none: there
	// a leaf hangs in any plain frame, T4). Refused in the door's own voice, as a Pair's booth and a brass frame are.
	const BLACK_FRAME = 18;
	clearscope static bool IsBlackFrame(AjarFrame f) { return f && f.args[4] == BLACK_FRAME; }
	static bool AnyBlackFrame()
	{
		let it = ThinkerIterator.Create("AjarFrame");
		AjarFrame f;
		while (f = AjarFrame(it.Next())) if (IsBlackFrame(f)) return true;
		return false;
	}
	clearscope static bool BlackTakes(AjarFrame f, AjarDoor d) { return IsBlackFrame(f) && IsTrio(d) && (f.args[1] & (1 << d.trioIdx)) != 0; }
	// "BLACK I", "BLACK II or III", "BLACK I, II or III"
	clearscope static string BlackTakesWords(AjarFrame f)
	{
		Array<string> n;
		for (int i = 1; i <= 3; i++) if (f.args[1] & (1 << i)) n.Push(Numeral(i));
		string s = "BLACK ";
		for (int k = 0; k < n.Size(); k++) s = s .. (k == 0 ? "" : k == n.Size() - 1 ? " or " : ", ") .. n[k];
		return s;
	}
	static bool BlackRefuses(AjarHandler h, AjarFrame f)
	{
		AjarDoor d = h.carried;
		if (!d) return false;
		if (IsBlackFrame(f))
		{
			if (BlackTakes(f, d)) return false;
			h.Say("This frame takes " .. BlackTakesWords(f) .. " only.");
			return true;
		}
		if (!IsTrio(d) || !AnyBlackFrame()) return false;
		h.Say("A BLACK leaf hangs only in a black frame here.");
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
