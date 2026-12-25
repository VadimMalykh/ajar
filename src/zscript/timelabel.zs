// The time label (PLAN.md, "Which time am I in: the time label on the status bar, a trial", 2026-12-20; STORY.md,
// "Open, or unsaid on purpose"). Levels 21 to 30 move the player between five times, and nothing on screen said which
// one he stands in. Vadim, 2026-12-20: "maybe some more clues about time ... player can be easily confused ... (after
// map21 of course, not before)"; to the proposal: "yes, let's try those labels, I will see if it looks and works well
// and then we decide". So, in MAP22 to MAP30 only (MAP21 the player finds out for himself), a small standing label on
// the status bar by the carried door's icon names the time the player stands in, counted from his own time, in the
// words the game already uses; it follows him every tic (AjarThen.TimeOf, then.zs). The user cvar ajar_timelabel
// (default on) turns it off, to compare.
//
// then.zs's times are slots, not the story's times: MAP27 keeps AFTER in the THEN slot and the eve in the BEFORE slot
// (tools/map_vacant.py, hinge.zs AjarHinge.AFTER, EVE), MAP28 the 13th in THEN and the held 15th in SIDE
// (tools/map_return.py). So this one table, per level, from slot to label: a level and slot it does not know shows
// nothing (and fails the test, timelabeltest.zs). A level with no time system (MAP26, AFTER throughout) has
// one entry, slot NONE. MAP29 has none either, but two times all the same: THEN, and NOW's square through door 4 (and
// the night room behind its shelter), north of Map29.NOW_Y (2026-12-23; until then one entry, "40 YEARS BACK").
//
// MAP30's end has places at several of the table's times (the capsule and the night room AFTER, the true MAP01 NOW), so
// until 2026-12-25 the label went on there; from his first step into the capsule on it shows nothing (Text).
//
// The same table names the pair of times in the clocked doors' take-down line (ajar.zs UseFrame: "Now and then, the
// frame is empty." and the ten-year door's "Then and before, ..."): in a level the table covers, the two times the
// door's leaves hung at, in words, the one nearer the player's own time first ("Thirty years on and forty years on" in
// MAP27); elsewhere the line stays as it was.

class AjarTimeLabel
{
	const NONE = -1;           // a level with no time system (no AjarThen thing)

	// The table: "MAP:slot:LABEL:words:years". LABEL for the status bar, words for a sentence (lower case), years
	// counted from NOW (negative back). Slots: then.zs T_NOW 0, T_THEN 1, T_BEFORE 2, T_AFTER 3, T_SIDE 4; NONE -1.
	// TableRow(i): row i, "" past its end (the table is local: this engine's static functions do not see a class's
	// static arrays).
	static clearscope string TableRow(int i)
	{
		static const string TABLE[] = {
			"MAP22:0:YOUR OWN TIME:your own time:0",
			"MAP22:1:40 YEARS BACK:forty years back:-40",
			"MAP23:0:YOUR OWN TIME:your own time:0",
			"MAP23:1:40 YEARS BACK:forty years back:-40",
			"MAP24:0:YOUR OWN TIME:your own time:0",
			"MAP24:1:40 YEARS BACK:forty years back:-40",
			"MAP24:2:50 YEARS BACK:fifty years back:-50",
			"MAP25:0:YOUR OWN TIME:your own time:0",
			"MAP25:1:40 YEARS BACK:forty years back:-40",
			"MAP25:3:40 YEARS ON:forty years on:40",
			"MAP26:-1:40 YEARS ON:forty years on:40",
			"MAP27:1:40 YEARS ON:forty years on:40",           // (the THEN slot: AFTER)
			"MAP27:2:30 YEARS ON:thirty years on:30",          // (the BEFORE slot: the eve)
			"MAP28:0:YOUR OWN TIME:your own time:0",
			"MAP28:1:40 YEARS BACK, THE 13TH:forty years back, the 13th:-40",
			"MAP28:4:40 YEARS BACK, THE 15TH:forty years back, the 15th:-40",     // (the SIDE slot: the held 15th)
			"MAP28:3:40 YEARS ON:forty years on:40",
			"MAP29:0:YOUR OWN TIME:your own time:0",           // (no AjarThen: SlotAt tells NOW's square by its place)
			"MAP29:1:40 YEARS BACK:forty years back:-40",
			"MAP30:0:YOUR OWN TIME:your own time:0",
			"MAP30:1:40 YEARS BACK:forty years back:-40",
			"MAP30:2:50 YEARS BACK:fifty years back:-50",
			"MAP30:3:40 YEARS ON:forty years on:40"
		};
		return i >= 0 && i < TABLE.Size() ? TABLE[i] : "";
	}

	// the table's row for level map, slot t: its fields, or none (an empty array)
	static clearscope void Row(string map, int t, out Array<String> f)
	{
		f.Clear();
		string key = String.Format("%s:%d:", map.MakeUpper(), t);
		string r;
		for (int i = 0; (r = TableRow(i)) != ""; i++)
		{
			if (r.IndexOf(key) != 0) continue;
			r.Split(f, ":");
			return;
		}
	}
	// does the table know level map at all?
	static clearscope bool Covers(string map)
	{
		string key = map.MakeUpper() .. ":";
		string r;
		for (int i = 0; (r = TableRow(i)) != ""; i++) if (r.IndexOf(key) == 0) return true;
		return false;
	}
	static clearscope string Label(string map, int t) { Array<String> f; Row(map, t, f); return f.Size() == 5 ? f[2] : ""; }
	static clearscope string Words(string map, int t) { Array<String> f; Row(map, t, f); return f.Size() == 5 ? f[3] : ""; }
	static clearscope int Years(string map, int t) { Array<String> f; Row(map, t, f); return f.Size() == 5 ? f[4].ToInt() : 0; }
	// the row's place in the table (-1: none): two times of the same years are in the table in the world's order
	static clearscope int RowAt(string map, int t)
	{
		string key = String.Format("%s:%d:", map.MakeUpper(), t);
		string r;
		for (int i = 0; (r = TableRow(i)) != ""; i++) if (r.IndexOf(key) == 0) return i;
		return -1;
	}

	// the slot the spot p is at in this level: NONE without a time system (MAP29: by its place)
	static clearscope int SlotAt(Vector2 p)
	{
		if (level.mapname ~== "MAP29") return p.y > Map29.NOW_Y ? AjarThen.T_NOW : AjarThen.T_THEN;
		let w = AjarThen(ThinkerIterator.Create("AjarThen").Next());
		return w ? w.TimeOf(p) : NONE;
	}
	// what the label says for a player at mo ("": none, out of MAP22..MAP30 or a slot the table does not know)
	static clearscope string Text(Actor mo)
	{
		if (!mo) return "";
		// MAP30: from the time capsule on the time is not known, so nothing is said, wherever he goes (loop.zs noTime)
		let end = AjarLoop(EventHandler.Find("AjarLoop"));
		if (end && end.noTime) return "";
		return Label(level.mapname, SlotAt(mo.pos.xy));
	}

	// The pair of times a clocked door hung at (slots a and b), in words for its take-down line, the one nearer the
	// player's own time first (on a tie the earlier, by the years and then by the table's order), the first word capital; two of the same years with a day each
	// share the years: "Forty years back, the 13th and the 15th". "": the table does not know them (the old line then).
	static clearscope string PairWords(string map, int a, int b)
	{
		string wa = Words(map, a), wb = Words(map, b);
		if (wa == "" || wb == "" || a == b) return "";
		int ya = Years(map, a), yb = Years(map, b);
		if (abs(yb) < abs(ya) || (abs(yb) == abs(ya) && (yb < ya || (yb == ya && RowAt(map, b) < RowAt(map, a))))) { string s = wa; wa = wb; wb = s; }
		string pair;
		int ca = wa.IndexOf(", "), cb = wb.IndexOf(", ");
		if (ca > 0 && cb > 0 && wa.Left(ca) == wb.Left(cb)) pair = wa .. " and " .. wb.Mid(cb + 2);
		else pair = wa .. (ca > 0 ? ", and " : " and ") .. wb;
		return pair.Left(1).MakeUpper() .. pair.Mid(1);
	}

	// the status bar's label (AjarStatusBar.Draw): small, upper case, quiet, right-aligned left of the carried door's
	// icon (which takes x -104..-8 from the right edge), `foot` over the screen's foot as the door is
	// (AjarStatusBar.Foot)
	static ui void Draw(BaseStatusBar sb, HUDFont fnt, PlayerInfo pl, double foot)
	{
		if (!pl || !pl.mo) return;
		let cv = CVar.FindCVar("ajar_timelabel");      // (this machine's own value, at once: the player's copy of a user cvar
		                                               // comes a few tics later by the net, and the HUD is this machine's)
		if (cv && !cv.GetBool()) return;
		string s = Text(pl.mo);
		if (s == "") return;
		sb.DrawString(fnt, s, (-112, -16 - foot), BaseStatusBar.DI_SCREEN_RIGHT_BOTTOM | BaseStatusBar.DI_TEXT_ALIGN_RIGHT, Font.CR_GRAY, 0.8);
	}
}
