// The fitter's rules (the fitter's lab, map FITTER: tools/map_fitter.py, tools/gfx_fitter.py; MAP29). The tests:
// fittertest.zs (MAP=FITTER MODE=n tools/smoke.sh); the model: tools/fitter_solve_check.py (solve.py's `patterns`,
// `only` by a cut blank's colour, `stands`). Beside the blank door's rules (blank.zs, B1 to B7):
//   R1  A PATTERN (ajarmap.pattern): a slate board set into a wall, a door's outline chalked on it, a plate beside it.
//       Its line is a far side's line (a portal emptied at load: Loaded), its mouth activates an AjarPattern (map thing
//       20560: args[0] its line id, args[1] its colour, 0 none; its tid the line id). USE with an uncut blank in hand
//       cuts the blank there as at a plain frame (AjarBlank.CutAt): the pattern is its far side for good, a spent
//       frame stands in its place (AjarSpentFrame, pattern set), the door stays in the hand; with a colour the blank
//       is that colour's door from then on (as AjarBlankPaint does), with none it stays plain (its BLANK name). USE
//       with any other door in hand: nothing but NO_HANG. With empty hands: what it is (PatternWords).
//   R2  A BAY (ajarmap.bay): an AjarFrame with args[4] BAY (12) and args[1] its colour (0: plain). It takes only the
//       door it is fitted for (Fitted: a colour door of its colour, a blank painted that colour included; for a
//       plain bay a blank cut at a plain pattern) and the level's way-out door (WayOutDoor: the door whose far side
//       the brass frame names); anything else is refused (BayWords: nothing hangs, nothing is swapped). An uncut
//       blank is not cut there (NOT_IN_A_BAY, AjarBlank.Uses).
//   R3  BLANK III (AjarBlank.BLANK3, 17): a third blank, as the first two.
//   The fitters' rack: AjarFitterStand (map thing 20561, ajarmap.stand), a door stand as night.zs's NightStand (MAP28's
//       door rest), its tid on its rail's USE: with a door in hand and the stand empty, the door leans there; with
//       empty hands it is taken; with a door in hand and the stand full, the two are swapped (the door on it is also
//       taken or swapped by USE at the door itself: FromStand, AjarHandler.TakeLeaning's hook). Any door, an uncut
//       blank too. A door on a stand leans: it opens nothing. (Not NightStand itself: AjarNight starts only once a
//       map's AjarThenHandler is ready, that is on a map with times.)
// The hooks in ajar.zs: AjarHandler.WorldLoaded (Loaded), UseFrame (Refuses), TakeLeaning (FromStand); blank.zs: Uses.

class AjarPattern : Actor
{
	int says;                  // (the tests) how many times USE has been answered here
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
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (!h || AjarFitter.NotReached(h, activator, self)) return;
		says++;
		AjarFitter.UsePattern(h, self, activator);
	}
}

class AjarFitterStand : Actor
{
	AjarDoor door;             // the door that leans on it, or null
	int leans, takes, swaps, emptyUses;     // (the tests)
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
		let h = AjarHandler(EventHandler.Find("AjarHandler"));
		if (h) AjarFitter.UseStand(h, self, activator);
	}
}

class AjarFitter play
{
	const BAY = 12;            // AjarFrame args[4] (ajarmap.BAY)
	const HOME = 190;          // the brass frame of a way out the player builds (ajarmap.HOME)
	const NO_HANG = "Nothing hangs on a pattern.";
	const NOT_IN_A_BAY = "A blank is cut at a pattern, not in a bay.";
	const STAND_EMPTY = "A fitters' stand: a door can be left on it.\nIt opens nothing.";
	static string ColourName(int c)
	{
		static const string names[] = { "", "RED", "BLUE", "GREEN", "YELLOW", "VIOLET", "PINK" };
		return names[clamp(c, 0, 6)];
	}

	static string PatternWords(int c)
	{
		if (c >= 1 && c <= 6) return String.Format("A fitter's pattern, marked %s.\nA blank is cut here.", ColourName(c));
		return "A fitter's pattern.\nA blank is cut here.";
	}
	static string BayWords(int c)
	{
		if (c >= 1 && c <= 6) return String.Format("This bay is fitted for the %s door.", ColourName(c));
		return "This bay is fitted for a plain door.";
	}

	clearscope static bool IsBay(AjarFrame f) { return f && f.args[4] == BAY; }

	// What a door is fitted to: its colour (1..6) for a colour door, a blank painted at a pattern or a paint plate
	// included; 0 for a blank cut at a pattern of no colour; -1 for anything else (an uncut blank, one cut at a plain
	// frame, a Stray door, a Pair's leaf, the clocked door, the hatch door ...)
	static int Fitted(AjarDoor d)
	{
		if (!d || d.IsPair() || d.IsOld()) return -1;
		if (AjarBlank.IsBlank(d))
		{
			if (AjarBlank.Uncut(d)) return -1;
			let s = AjarBlank.Spent(d.args[0]);
			return s && s.pattern ? 0 : -1;
		}
		return d.args[1] >= 1 && d.args[1] <= 6 ? d.args[1] : -1;
	}

	// The level's way-out door: the one whose far side the brass frame names (ajarmap.way_home)
	static bool WayOutDoor(AjarHandler h, AjarDoor d)
	{
		let g = h.FindFrame(HOME);
		// (5: a plain frame for one door, no way out: MAP29's since 2026-12-23, RED's; its way out is another frame, and
		// its bay takes its own door alone)
		return d && g && g.args[1] && g.args[4] != 4 && g.args[4] != 5 && !d.IsPair() && d.args[0] == g.args[1];
	}

	static bool Fits(AjarHandler h, AjarDoor d, AjarFrame f) { return Fitted(d) == f.args[1] || WayOutDoor(h, d); }

	// AjarHandler.UseFrame, after AjarBlank.Uses: a bay refuses a door it is not fitted for. True: refused here.
	static bool Refuses(AjarHandler h, AjarFrame f)
	{
		if (!IsBay(f) || !h.carried || Fits(h, h.carried, f)) return false;
		h.Say(BayWords(f.args[1]));
		return true;
	}

	// R1: USE at a pattern
	static void UsePattern(AjarHandler h, AjarPattern p, Actor user)
	{
		AjarDoor d = h.carried;
		if (!d) h.Say(PatternWords(p.args[1]));
		else if (!AjarBlank.Uncut(d)) h.Say(NO_HANG);
		else AjarBlank.CutAt(h, d, p, p.args[0], clamp(p.args[1], 0, 6), user, true);
	}

	// AjarHandler.WorldLoaded: every pattern's line a wall with its outline (the portal authored to a dummy target)
	static void Loaded(AjarHandler h)
	{
		let it = ThinkerIterator.Create("AjarPattern");
		AjarPattern p;
		while (p = AjarPattern(it.Next())) h.Link(p.args[0], 0, String.Format("AJPN%d", clamp(p.args[1], 0, 6)));
	}

	// A real press that came to the pattern through an opening (reach.zs, as AjarHandler.HandsDoNotReach for a frame):
	// refused, and said so at most once every 3 seconds.
	static bool NotReached(AjarHandler h, Actor user, AjarPattern p)
	{
		if (h.reachOff || !AjarHandler.RealPress(user)) return false;
		Vector2 from = user.pos.xy, dir = Actor.AngleToVector(user.angle);
		double range = PlayerPawn(user).UseRange + 1;
		Array<int> own;
		let li = level.CreateLineIdIterator(p.args[0]);
		int i;
		while ((i = li.Next()) >= 0) own.Push(i);
		double at = -1;
		let it = BlockLinesIterator.CreateFromPos((from + dir * range / 2, user.pos.z), user.height, range / 2 + 1);
		while (it.Next())
		{
			Line w = it.CurLine;
			bool mine = (w.special == 130 && p.tid && w.args[0] == p.tid) || own.Find(w.Index()) < own.Size();
			if (!mine) continue;
			if (own.Find(w.Index()) == own.Size()) own.Push(w.Index());
			double t = AjarLeafRoom.RayHit(from, dir, w.v1.p, w.v2.p);
			if (t >= 0 && t <= range && (at < 0 || t < at)) at = t;
		}
		if (at >= 0 && at < h.FirstPortal(user, from, dir, range, own)) return false;
		if (!h.reachSaid || level.time + 1 - h.reachSaid >= 105)
		{
			h.reachSaid = level.time + 1;
			h.Say("Your hands do not reach through a doorway.\nStep through first.");
		}
		return true;
	}

	// --- the stand ----------------------------------------------------------------------------------------------------
	static string Called(AjarDoor d) { return "the " .. d.Label() .. " door"; }

	// The stand door d leans on, or null (a stand whose door has gone by other ways is empty again)
	static AjarFitterStand StandOf(AjarDoor d)
	{
		let it = ThinkerIterator.Create("AjarFitterStand");
		AjarFitterStand s;
		AjarFitterStand found = null;
		while (s = AjarFitterStand(it.Next()))
		{
			if (s.door && (s.door.carried || s.door.frame || (s.door.pos.xy - s.pos.xy).Length() > 1)) s.door = null;
			if (d && s.door == d) found = s;
		}
		return found;
	}

	// the hook in AjarHandler.TakeLeaning: USE at a door on a stand is USE at the stand
	static bool FromStand(AjarHandler h, AjarDoor d, Actor user)
	{
		let s = StandOf(d);
		if (!s) return false;
		UseStand(h, s, user);
		return true;
	}

	static void Lean(AjarFitterStand s, AjarDoor d)
	{
		d.carried = false;
		d.frame = null;
		Vector2 p = s.pos.xy;
		d.SetOrigin((p, level.PointInSector(p).floorplane.ZAtPoint(p)), false);
		d.angle = s.angle;
		d.Show();
		s.door = d;
	}

	static void Take(AjarHandler h, AjarFitterStand s)
	{
		let d = s.door;
		s.door = null;
		d.carried = true;
		d.Hide();
		h.carried = d;
	}

	static void UseStand(AjarHandler h, AjarFitterStand s, Actor user)
	{
		StandOf(null);                                  // (forget a door gone by other ways)
		if (h.carried && !s.door)
		{
			let d = h.carried;
			h.carried = null;
			Lean(s, d);
			s.leans++;
			h.PlaySet(user);
			h.Say("You lean " .. Called(d) .. " on the stand.\nThere it opens nothing.");
		}
		else if (h.carried && s.door)
		{
			let old = h.carried;
			let d = s.door;
			Take(h, s);
			Lean(s, old);
			s.swaps++;
			h.PlaySwap(user);
			h.Say("You leave " .. Called(old) .. " on the stand\nand take " .. Called(d) .. ".");
		}
		else if (s.door)
		{
			let d = s.door;
			Take(h, s);
			s.takes++;
			h.PlayTake(user);
			h.Say("You take " .. Called(d) .. " off the stand.");
		}
		else
		{
			s.emptyUses++;
			h.Say(STAND_EMPTY);
		}
		if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info stand %d used at t=%d: holds %s, hands %s", s.tid, level.maptime,
			s.door ? Called(s.door) : "nothing", h.carried ? Called(h.carried) : "empty");
	}
}
