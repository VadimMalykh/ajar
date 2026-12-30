// The blank door (the blank door lab, map BLANK: tools/map_blank.py; PLAN.md, "The blank door lab"; MAP08's fitting
// shop: tools/map_hinges8.py, PLAN.md, "MAP08: the blank door in the fitting shop").
// The tests: blanktest.zs (MAP=BLANK MODE=n tools/smoke.sh).
//
// A blank door is an AjarDoor with args[1] BLANK1 (14, "BLANK I"), BLANK2 (15, "BLANK II"), BLANK3 (17, "BLANK III",
// the fitter's lab and MAP29: fitter.zs), BLANK4 (19, "BLANK IV", the fitter's lab's building site: site.zs) or BLANK5 (21,
// "BLANK V", MAP29's second blank at the site): an unpainted door, the numeral chalked on its leaf. It has no far side (args[0] 0) until it is cut:
//   B1  It leans and is picked up as any door; picked up uncut it says FIRST.
//   B2  USE at an EMPTY plain frame F with an uncut blank in the hand cuts it there: args[0] = F's line id, for good,
//       and the door stays in the hand (it does not hang in F). F is spent: a far side from now on, its line shut and
//       showing the door's back (Link, as every far side while nothing is open onto it). Refused, the door stays uncut
//       in the hand: a frame that holds a door (TAKES_EMPTY, no swap); any frame but a plain one (WILL_NOT: args[1] to
//       args[4] set, a secret way out's brass frame, a sprung frame of shut.zs).
//   B3  A spent frame is no AjarFrame any more: the frame thing is destroyed and an AjarSpentFrame stands in its place
//       with its tid, so that its mouth's Thing_Activate says SPENT and nothing else (UseFrame, the thief, the lodger,
//       anything that walks the frames) ever finds it, empty or not. A thief never picks up an uncut blank
//       (enemies.zs), so it never takes one down, hangs one or cuts one; a cut blank is to it a door like any other.
//   B4  Cut, it is a colour door whose far side is F: Hang links its frame and F both ways (FarAt gives args[0] as it
//       is: a blank is not then.zs's Placed), Unhang shuts both, and every ordinary line is said with its Label.
//   B5  A frame that paints: an AjarBlankPaint thing (map thing 20340: args[0] the frame's line id, args[1] a colour
//       1..6) beside it, and a plate on the wall (gfx_blank, AJBLKP<c>). A blank cut there takes that colour for good:
//       args[1] becomes the colour, and from then on it IS that colour's door (label, leaf, glow, back, hand picture),
//       whose far side is that frame, not 200 + colour. Unpainted it is no colour's door: AjarDoor.Colour() is 0 (until
//       2026-12-30 it read 11, the ten-year door's), so a route board's lamp stays dark for it, no ambush's colour cause
//       and no place of the jigsaw lock is its own.
//   B6  The Stray pool takes every non-Pair door whose args[0] is a line (AjarHandler.StrayPool): a cut blank's F while
//       it hangs nowhere, an uncut one never.
// Its look (ShowDoor, Back): leaning and hung AJBI / AJBJ (nailed AJBL / AJBM), its back and the hand picture AJBLK1 /
// AJBLK2, a weak neutral white glow. The hooks in ajar.zs: AjarDoor.BackTex, Label, Show; AjarHandler.UseFrame (Uses),
// TakeLeaning (FIRST), the status bar's carried door (Back); enemies.zs: the thief (Uncut, Sprite).
// Not built for (PLAN.md, "The blank door lab", B7): maps with two or three times, a blank in a lift car, the nailer.
// The fitter's rules (fitter.zs) cut a blank at a pattern too (CutAt), and refuse an uncut one at a bay (Uses).

// The mark of a frame that paints a blank cut there (B5): args[0] the frame's line id, args[1] the colour.
class AjarBlankPaint : Actor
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
}

// What stands where a frame was, once a blank door took it for its far side (B3): its tid is the frame's (so the
// frame's mouth activates it), args[0] its line id.
class AjarSpentFrame : Actor
{
	AjarDoor owner;            // the door whose far side it is
	bool pattern;              // it was a fitter's pattern (fitter.zs), not a frame
	int bornAt;                // the tic it was made: the USE that made it does not reach it as well
	int says;                  // (the tests) how many times it has said so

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

	override void Activate(Actor activator)
	{
		if (level.maptime == bornAt) return;
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h) return;
		h.Say(AjarBlank.SpentWords(owner));
		says++;
	}
}

// Only so that the blank leaves' sprites are loaded.
class AjarBlankLook : Actor
{
	States
	{
	Spawn:
		AJBI A -1;
		AJBJ A -1;
		AJBL A -1;
		AJBM A -1;
		AJBQ A -1;
		AJBZ A -1;
		AJBV A -1;
		AJBX A -1;
		AJBS A -1;
		AJBT A -1;
		Stop;
	}
}

class AjarBlank play
{
	const BLANK1 = 14;         // AjarDoor args[1]: BLANK I
	const BLANK2 = 15;         // ... BLANK II
	const BLANK3 = 17;         // ... BLANK III (the fitter's lab, MAP29; 16 is the hatch door)
	const BLANK4 = 19;         // ... BLANK IV (the fitter's lab's building site: site.zs; 18 is the Trio's BLACK)
	const BLANK5 = 21;         // ... BLANK V (MAP29's site, beside BLANK IV; 20 is the Flip's)
	const GLOW = 0xD8D8D0;     // a weak neutral white
	const GLOW_R = 48;
	const FIRST = "A BLANK door: nobody has painted it yet.\nThe first frame it hangs in is where it opens onto, for good.";
	const TAKES_EMPTY = "A BLANK door takes an empty frame for its first.";
	const WILL_NOT = "A BLANK door will not take this frame.";

	clearscope static bool IsBlank(AjarDoor d) { return d && (d.args[1] == BLANK1 || d.args[1] == BLANK2 || d.args[1] == BLANK3 || d.args[1] == BLANK4 || d.args[1] == BLANK5); }
	clearscope static bool Uncut(AjarDoor d) { return IsBlank(d) && !d.args[0]; }
	clearscope static int Num(AjarDoor d) { return d && d.args[1] == BLANK5 ? 5 : d && d.args[1] == BLANK4 ? 4 : d && d.args[1] == BLANK3 ? 3 : d && d.args[1] == BLANK2 ? 2 : 1; }
	// "BLANK I", "BLANK II", "BLANK III", "BLANK IV", "BLANK V"; in a level with one blank door alone, "BLANK" (MAP08)
	clearscope static string Name(AjarDoor d)
	{
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h && h.blanks == 1) return "BLANK";
		return Num(d) == 5 ? "BLANK V" : Num(d) == 4 ? "BLANK IV" : Num(d) == 3 ? "BLANK III" : Num(d) == 2 ? "BLANK II" : "BLANK I";
	}
	clearscope static string Back(AjarDoor d) { return String.Format("AJBLK%d", Num(d)); }
	static int Sprite(AjarDoor d)
	{
		static const name spr[] = { 'AJBI', 'AJBJ', 'AJBQ', 'AJBV', 'AJBS' };
		static const name nailedSpr[] = { 'AJBL', 'AJBM', 'AJBZ', 'AJBX', 'AJBT' };
		return Actor.GetSpriteIndex(d.nailer ? nailedSpr[Num(d) - 1] : spr[Num(d) - 1]);
	}
	static string SpentWords(AjarDoor d)
	{
		return String.Format("This frame is the %s door's far side now.\nA far side takes no door.", d ? d.Label() : "BLANK");
	}

	// AjarDoor.Show
	static void ShowDoor(AjarDoor d)
	{
		if (d.nailer == d) { d.Hide(); return; }       // (as a fixed doorway is: not a blank's lot, kept as Show has it)
		if (!d.frame) d.Scale = (1, 1);                 // leaning as it always was (hung: leaf.zs to the opening)
		d.sprite = Sprite(d);
		d.bInvisible = false;
		d.A_AttachLight('glow', DynamicLight.PointLight, GLOW, GLOW_R, GLOW_R, 0, (0, 0, 56));
		d.glowR = GLOW_R;
	}

	// The colour a blank cut at frame line id takes (B5), or 0.
	static int PaintOf(int id)
	{
		let it = ThinkerIterator.Create("AjarBlankPaint");
		Actor p;
		while (p = Actor(it.Next())) if (p.args[0] == id && p.args[1] >= 1 && p.args[1] <= 6) return p.args[1];
		return 0;
	}

	// A plain frame: nothing of a way out, a chain, a pair home, a Pair's booth, a barred archive, a sprung frame.
	static bool Plain(AjarHandler h, AjarFrame f)
	{
		return !f.args[1] && !f.args[2] && !f.args[3] && !f.args[4] && !AjarHandler.SecretFrame(f) && !h.PlateFor(f);
	}

	// AjarHandler.UseFrame, first of all: an uncut blank in the hand is cut at f, or refused. True: done here.
	static bool Uses(AjarHandler h, AjarFrame f, Actor user)
	{
		AjarDoor d = h.carried;
		if (!Uncut(d)) return false;
		if (AjarFitter.IsBay(f)) h.Say(AjarFitter.NOT_IN_A_BAY);     // a bay: no blank is cut there (fitter.zs)
		else if (f.door) h.Say(TAKES_EMPTY);
		else if (!Plain(h, f)) h.Say(WILL_NOT);
		else Cut(h, d, f, user);
		return true;
	}

	// B2: f becomes d's far side for good, and d stays in the hand.
	static void Cut(AjarHandler h, AjarDoor d, AjarFrame f, Actor user)
	{
		CutAt(h, d, f, f.args[0], PaintOf(f.args[0]), user, false);
	}

	// ... and at a frame or a fitter's pattern (fitter.zs): `mark` (the frame, the pattern) gives way to a spent frame
	// with its tid; `colour` the paint the blank takes (0: none)
	static void CutAt(AjarHandler h, AjarDoor d, Actor mark, int id, int colour, Actor user, bool pattern)
	{
		string was = d.Label();
		d.args[0] = id;
		if (colour) d.args[1] = colour;                 // B5: from now on the door of that colour
		h.Link(id, 0, d.BackTex());                      // a far side that nothing is open onto: shut, the door's back
		let s = AjarSpentFrame(Actor.Spawn("AjarSpentFrame", mark.pos));
		if (s)
		{
			s.owner = d;
			s.bornAt = level.maptime;
			s.angle = mark.angle;
			s.args[0] = id;
			s.pattern = pattern;
			s.ChangeTid(mark.tid);
		}
		mark.Destroy();
		h.PlaySet(user);
		if (pattern && colour) h.Say(String.Format("The %s door is cut at this pattern, and takes its colour:\nit is the %s door now, and opens onto here for good.", was, d.Label()));
		else if (pattern) h.Say(String.Format("The %s door is cut at this pattern, for good.\nHung in any frame, it opens onto here.", was));
		else if (colour) h.Say(String.Format("The %s door takes this frame, and its colour:\nit is the %s door now, and opens onto here for good.", was, d.Label()));
		else h.Say(String.Format("The %s door takes this frame for its far side, for good.\nHung in any other frame, it opens onto here.", was));
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info blank cut: %s at %d, now %s (args %d %d)", was, id, d.Label(), d.args[0], d.args[1]);
	}

	// The spent frame that stands where frame line id was, or null.
	static AjarSpentFrame Spent(int id)
	{
		let it = ThinkerIterator.Create("AjarSpentFrame");
		AjarSpentFrame s;
		while (s = AjarSpentFrame(it.Next())) if (s.args[0] == id) return s;
		return null;
	}
}
