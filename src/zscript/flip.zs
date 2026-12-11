// The Flip as an ordinary door (the lab FLIP: tools/map_flip.py; PLAN.md, "The Flip as an ordinary door: the lab FLIP
// (built 2026-12-11)"; MAP14's room next, "The Flip in MAP14: the room in the fitters' store"). The tests: fliptest.zs
// (MAP=FLIP MODE=n tools/smoke.sh).
//
// The flip lab's rule (hinge.zs, the wide Flip of HINGE and MAP27: one global state, AjarHinge.flipNext) on an ordinary
// AjarDoor, 64 wide, with its state in its own saved fields, so that a map may one day have two.
//   F1  An AjarDoor with args[1] FLIP (20) and two far sides, each a far side of a colour that has no door of its own
//       on the map (ajarmap.flip): in the map args[0] its first side's line (far_id(colour_a)), args[3] its second's.
//       At load (Load, from AjarHandler.WorldLoaded, before anything else looks at a door) they go into flipA and
//       flipB, args[3] is 0 from then on, and flipNext is 1 (the first side). It never starts hung.
//       It has a next side. Every hang, plain or a swap (Hang, from AjarHandler.Hang before it asks where the door
//       opens), makes it open onto the next side (args[0] that side's line, as a colour door's is its far side) and
//       the other becomes next. Taken down, nothing changes (args[0] stays the side it last opened onto); while it
//       hangs, nothing changes.
//   F2  Its look (gfx_hinge.py make_flip, FLIP64): leaning and in the hand the leaf halved, YELLOW on the hinge side
//       and PINK on the knob side, a brass pointer on the half that comes next (AJFF: YELLOW next, AJFL: PINK next);
//       hung, the leaf in the colour of the side it opens onto with a tab of the other at the top of the hinge edge
//       and the Flip's glyph (AJFY onto YELLOW, AJFZ onto PINK). Its lines (SaysHung, First) are the flip lab's with
//       the colours' names; the rest the game's own ("You unhinge the FLIP door.").
//   F3  The side it does not open onto, and both while it hangs nowhere, show the Flip shut in that side's colour, a
//       wall: the first at load by AjarHandler.WorldLoaded as any door's own far side, the second by Load; then
//       Unhang walls the side it opened onto (Link(args[0], 0, BackTex)), as any door's far side. AJFS5 (YELLOW),
//       AJFS6 (PINK): the hung leaf, 64 by 96, as a colour door's AJDRn.
//   F4  It never makes a way out (no single home): hung in a brass way-out frame it is a door like any other there
//       (ComeHome wants the frame's args[1], a far side, to be the door's args[0]: never one of the Flip's here).
//       Out of the Stray pool (StrayPool; neither side is a place a Stray door opens onto).
//   F5  Refused in its own voice (WILL_NOT, as the Trio's): a map with times (then.zs), a map with a live thief. The
//       nailer is out of the game (2026-11-28: no class), so nothing in the game is refused for it; the solver
//       refuses it (solve.py).
//   F6  Monsters treat it as any hung door: its frame's line is linked onto the side it opens onto, both ways
//       (AjarHandler.Hang's two Links), and AjarSight.DoorImage, AjarSense and the shots read args[0] as for any door.
// The hooks in ajar.zs (one line each): AjarDoor.BackTex, Label, Show; AjarHandler.StrayPool, Hang, SayHung, UseFrame
// (Refuses), TakeLeaning (First), WorldLoaded (LoadAll), the test dispatcher and the autotest's clearing of monsters
// (stand down for FLIP), the status bar (Hand).
// What is shared with hinge.zs: the drawing (tools/gfx_hinge.py: make_flip, flip_leaf, flip_hung, flip_glyph with a
// set of its own, FLIP64) and the words; nothing of its state or its code, which is the wide door's (its numbering by
// far side line, its AFTER, its one global): the wide Flip is not touched.

extend class AjarDoor
{
	int flipA, flipB;          // a Flip (args[1] AjarFlip.FLIP): its two far sides' line ids, A its first (0: no Flip)
	int flipNext;              // ... the side it opens onto when next hung: 1 A, 2 B
	int flipSide;              // ... the side it opened onto at its last hang (0: never hung)
	int flipHangs;             // ... its hangs (the tests)
}

// Only so that the Flip's sprites are loaded.
class AjarFlipLook : Actor
{
	States
	{
	Spawn:
		AJFF A -1;
		AJFL A -1;
		AJFY A -1;
		AJFZ A -1;
		Stop;
	}
}

class AjarFlip play
{
	const FLIP = 20;           // AjarDoor args[1] (ajarmap.FLIP)
	const GLOW_R = 80;         // as a colour door's
	const WILL_NOT = "The FLIP door does not hang on this map.";

	clearscope static bool IsFlip(AjarDoor d) { return d && d.args[1] == FLIP; }
	// side k's line id (1 A, 2 B), its colour (far_id: 200 + colour), its name
	clearscope static int Far(AjarDoor d, int k) { return k == 2 ? d.flipB : d.flipA; }
	clearscope static int Colour(AjarDoor d, int k) { return clamp(Far(d, k) - 200, 1, 6); }
	clearscope static string Name(AjarDoor d, int k) { return AjarDoor.names[Colour(d, k)]; }
	clearscope static int Next(AjarDoor d) { return d.flipNext == 2 ? 2 : 1; }
	// the side args[0] names: hung, the one it opens onto; else the one it last opened onto (A before the first hang)
	clearscope static int Side(AjarDoor d) { return d.flipB && d.args[0] == d.flipB ? 2 : 1; }
	// the Flip shut in side k's colour (gfx_hinge.py FLIP64: AJFS5 the first side's, AJFS6 the second's)
	clearscope static string ShutTex(int k) { return k == 2 ? "AJFS6" : "AJFS5"; }
	clearscope static string Back(AjarDoor d) { return ShutTex(Side(d)); }
	// in the hand: the leaf as it leans, the pointer on the side that comes next
	clearscope static string Hand(AjarDoor d) { return Next(d) == 2 ? "AJFLA0" : "AJFFA0"; }

	// --- load (F1, F3) ---------------------------------------------------------------------------------------------
	static void Load(AjarHandler h, AjarDoor d)
	{
		if (!IsFlip(d) || d.flipA) return;
		d.flipA = d.args[0];
		d.flipB = d.args[3];
		d.args[3] = 0;
		d.flipNext = 1;
		h.Link(d.flipB, 0, ShutTex(2));           // its second side: the Flip shut in its colour (the first: WorldLoaded's)
	}
	static void LoadAll(AjarHandler h)
	{
		let it = ThinkerIterator.Create("AjarDoor");
		AjarDoor d;
		while (d = AjarDoor(it.Next())) Load(h, d);
	}

	// --- the rule (F1) ---------------------------------------------------------------------------------------------
	// AjarHandler.Hang, before it asks where the door opens (FarAt: on a map with one time, args[0]): it turns
	static void Hang(AjarDoor d)
	{
		if (!IsFlip(d)) return;
		int k = Next(d);
		d.args[0] = Far(d, k);
		d.flipSide = k;
		d.flipNext = 3 - k;
		d.flipHangs++;
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info flip hung: opens onto %s, next %s (hang %d)", Name(d, k), Name(d, 3 - k), d.flipHangs);
	}

	// --- its look and words (F2) -----------------------------------------------------------------------------------
	static void ShowDoor(AjarDoor d)
	{
		int k = d.frame ? Side(d) : Next(d);
		if (!d.frame) d.Scale = (1, 1);           // leaning: the ordinary leaf at its own size (hung: leaf.zs to the opening)
		d.sprite = Actor.GetSpriteIndex(d.frame ? (k == 2 ? 'AJFZ' : 'AJFY') : (k == 2 ? 'AJFL' : 'AJFF'));
		d.bInvisible = false;
		d.bOnlyVisibleInMirrors = false;
		// it glows as a colour door does: hung, in the colour it opens onto; leaning, in the colour that comes next
		d.A_AttachLight('glow', DynamicLight.PointLight, AjarDoor.glow[Colour(d, k)], GLOW_R, GLOW_R, 0, (0, 0, 56));
		d.glowR = GLOW_R;
	}
	static string First(AjarDoor d)
	{
		return String.Format("The FLIP door. Hung, it opens onto %s or %s:\neach time it is hung again, onto the other.", Name(d, 1), Name(d, 2));
	}
	// AjarHandler.SayHung (true: said here)
	static bool SaysHung(AjarHandler h, AjarDoor d, AjarDoor old)
	{
		if (!IsFlip(d)) return false;
		int k = Side(d);
		string now = Name(d, k), nxt = Name(d, 3 - k);
		if (old) h.Say(String.Format("You swap the %s door for the FLIP one.\nIt opens onto %s; hung again, onto %s.", old.Label(), now, nxt));
		else h.Say(String.Format("The FLIP door opens onto %s.\nHung again, it will open onto %s.", now, nxt));
		return true;
	}

	// --- refusals (F5) ---------------------------------------------------------------------------------------------
	static bool WillNot(AjarDoor d)
	{
		if (!IsFlip(d)) return false;
		if (AjarThen.Find()) return true;
		let it = ThinkerIterator.Create("AjarThief");
		Actor t;
		while (t = Actor(it.Next())) if (t.health > 0) return true;
		return false;
	}
	// AjarHandler.UseFrame: the Flip in the hand, and f would take it (hung, or swapped in). True: refused here.
	static bool Refuses(AjarHandler h, AjarFrame f, Actor user)
	{
		if (!h.carried || !WillNot(h.carried)) return false;
		h.Say(WILL_NOT);
		return true;
	}
}
