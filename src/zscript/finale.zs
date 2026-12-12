// The closing sequence after THE END (task map30-finale, 2026-12-12; PLAN.md, "MAP30's end: the time door's trap,
// MAP01's piece from the capsule, theme 45 with the closing pictures and titles"). Vadim: "on game over (when I exit
// into room again) can we start theme 45? Also can we at that point make some final splash (maybe showing some places
// from the game) and titles while theme 45 is playing?" (The brief named this file end.zs; that name is the end room
// lab's, so it is finale.zs.)
//
// loop.zs's End() holds everything (the level frozen, he totally frozen) and starts it (AjarFinale.Start); AjarLoop
// ticks it and draws it in its RenderOverlay. In order:
//  - theme 45 (END_MUSIC, Paradox Engine, Twin Guitars) at once, played once, not looped;
//  - THE END in gold over the held hall for END_HOLD, then the picture fades to black (TO_BLACK);
//  - the pictures (PICS, below: places from the game in the game's order, src/graphics/AJENDnn.jpg, taken by
//    tools/end_shots.sh), full screen, each fading in, held with a slow push-in (its scale from 1 to PUSH), fading out
//    into the next, PIC apart; under each its level's name as src/mapinfo.txt names the map; the last, the title's
//    cell, holds to the end of the music with the game's title (the menu's logo, AJLOGO) over it, then fades to black;
//  - the cards (CARDS, below) over the pictures, one at a time, each over the pictures CARD_FROM .. + CARD_LEN;
//  - skipping: from the second picture on, USE or fire shows "press again to skip" for SKIP_TICS; a second press
//    within them ends it;
//  - at its end (the music's length, MUSIC_TICS, or skipped) Tick says so, and AjarLoop leaves the level (MAP30's next
//    is EndTitle: the engine's title, the title map; LOOP's is LOOP).
// The tests run it short (AjarLoop.finaleShort, given to Start as `brief`): every time a tenth.

class AjarFinale play
{
	// --- the words and the pictures: the tables ----------------------------------------------------------------------
	// The pictures, in the game's order (MAP31 where MAP10's secret way leads, before MAP11): the graphic (src/graphics/,
	// taken by tools/end_shots.sh, whose list says what each shows), the map whose name is written under it ("": none).
	static const string PICS[] = {
		"AJEND01", "AJEND02", "AJEND03", "AJEND04", "AJEND05", "AJEND06", "AJEND07", "AJEND08", "AJEND09", "AJEND10",
		"AJEND11", "AJEND12", "AJEND13", "AJEND14", "AJEND15", "AJEND16", "AJEND17", "AJEND18", "AJEND19", "AJEND20" };
	static const string PIC_MAPS[] = {
		"MAP01", "MAP02", "MAP03", "MAP05", "MAP06", "MAP08", "MAP31", "MAP11", "MAP13", "MAP15",
		"MAP17", "MAP18", "MAP20", "MAP22", "MAP23", "MAP24", "MAP28", "MAP29", "MAP30", "" };
	// The cards: up to three lines of heading (CARD_HEAD, "|" between lines), then up to two columns of smaller lines
	// (CARD_LEFT, CARD_RIGHT, "|" between lines; "" none); each over CARD_LEN pictures from picture CARD_FROM (0 the
	// first). Vadim's words of 2026-12-12 (PLAN.md): the title, the thanks read as one sentence, the bus's source, the
	// idea and development, THE END. The names: the id Software staff on Doom II's own credits screen (the IWAD's
	// CREDIT lump; Bobby Prince as it writes him, Robert Prince), and Tom Hall and Donna Jackson, on neither id screen,
	// by Vadim's word (2026-12-12: "yes, add them too"). Veddge: as Wikipedia's MyHouse.wad page spells it.
	static const string CARD_HEAD[] = {
		"AJAR",
		"With thanks to the original DOOM team|at id Software",
		"to the GZDoom developers and community,|who keep it running",
		"to Veddge,|whose MyHouse.wad|was the inspiration",
		"and to the whole Doom community,|for more than thirty years|of interest and passion",
		"The bus that is a door to anywhere",
		"Idea and development",
		"THE END" };
	static const string CARD_LEFT[] = {
		"",
		"John Carmack|John Romero|Dave Taylor|Adrian Carmack|Kevin Cloud|Tom Hall",
		"",
		"",
		"",
		"after the Soviet film «Гостья из будущего»|(Guest from the Future, 1985)",
		"Claude and Vadim Malykh",
		"" };
	static const string CARD_RIGHT[] = {
		"",
		"Sandy Petersen|American McGee|Jay Wilbur|Shawn Green|Robert Prince|Donna Jackson",
		"",
		"",
		"",
		"",
		"",
		"" };
	static const int CARD_FROM[] = { 0, 2, 5, 7, 9, 11, 14, 17 };
	static const int CARD_LEN[] = { 2, 3, 2, 2, 2, 2, 2, 2 };

	// --- the timing, in tics (full; the tests a tenth) ---------------------------------------------------------------
	const END_MUSIC = "AJM_ENE2";       // theme 45, Paradox Engine, Twin Guitars (the end titles' since 2026-11-28)
	const MUSIC_TICS = 4627;            // its length: 76 bars at 138 a minute, 132.2 s (tools/music.py engine_epic_twin)
	const END_HOLD = 140;               // THE END over the held hall
	const TO_BLACK = 35;                // then to black
	const PIC = 210;                    // a picture's time, from its fade-in to the next one's
	const FADE = 35;                    // a fade (in, and out into the next)
	const LAST_FADE = 70;               // the last picture to black at the end of the music
	const CARD_FADE = 35;
	const SKIP_TICS = 70;               // "press again to skip" shown this long
	const PUSH = 1.06;                  // the push-in: a picture's scale at its end

	string music;                       // what Start asked for (the tests: the runs have no sound)
	int t;                              // tics since Start
	bool brief;                         // a tenth of every time (the tests)
	bool over, skipped;
	int skipAsk;                        // the tic "press again to skip" was shown (-1: not shown)
	int lastButtons;
	// the order the tests read: every picture's first tic and every card's
	Array<int> picShownAt, cardShownAt;

	static AjarFinale Start(bool brief = false)
	{
		let f = new("AjarFinale");
		f.brief = brief;
		f.music = END_MUSIC;
		f.skipAsk = -1;
		f.Init();
		S_ChangeMusic(f.music, 0, false, true);
		if (CVar.GetCVar("ajar_autotest").GetInt())
			Console.Printf("AJARTEST info the closing sequence begins at %d: music %s, %s", level.maptime, f.music, f.brief ? "short" : "full");
		return f;
	}

	// (the tables are read by instance methods: a static function does not see a class's static arrays)
	void Init()
	{
		for (int i = 0; i < PICS.Size(); i++) picShownAt.Push(-1);
		for (int i = 0; i < CARD_HEAD.Size(); i++) cardShownAt.Push(-1);
	}
	clearscope int PicCount() { return PICS.Size(); }
	clearscope string PicName(int i) { return PICS[i]; }
	clearscope string PicMap(int i) { return PIC_MAPS[i]; }
	clearscope int PicMapCount() { return PIC_MAPS.Size(); }
	clearscope int CardCount() { return CARD_HEAD.Size(); }
	clearscope string CardHead(int i) { return CARD_HEAD[i]; }
	clearscope int CardFrom(int i) { return CARD_FROM[i]; }
	clearscope int CardLen(int i) { return CARD_LEN[i]; }

	// a time, full or a tenth
	clearscope int Tm(int full) { return brief ? max(2, full / 10) : full; }
	clearscope int PicsAt() { return Tm(END_HOLD) + Tm(TO_BLACK); }
	clearscope int PicAt(int i) { return PicsAt() + i * Tm(PIC); }
	clearscope int Length() { return Tm(MUSIC_TICS); }
	clearscope int PicIndex(int tt)
	{
		if (tt < PicsAt()) return -1;
		return min((tt - PicsAt()) / Tm(PIC), PICS.Size() - 1);
	}
	clearscope int CardIndex(int tt)
	{
		for (int i = 0; i < CARD_HEAD.Size(); i++)
			if (tt >= PicAt(CARD_FROM[i]) && (tt < PicAt(CARD_FROM[i] + CARD_LEN[i]) || CARD_FROM[i] + CARD_LEN[i] >= PICS.Size()) && tt < Length()) return i;
		return -1;
	}
	clearscope static string LevelName(string map)
	{
		if (map == "") return "";
		let li = LevelInfo.FindLevelInfo(map);
		return li ? li.LevelName : "";
	}

	// a press of USE or fire (the tests call it by hand)
	void Press()
	{
		if (over || t < PicAt(1)) return;
		if (skipAsk >= 0 && t - skipAsk <= Tm(SKIP_TICS))
		{
			skipped = true;
			over = true;
			if (CVar.GetCVar("ajar_autotest").GetInt()) Console.Printf("AJARTEST info the closing sequence skipped at its tic %d", t);
			return;
		}
		skipAsk = t;
	}

	// a tic; true once it is over
	bool Tick(PlayerInfo p)
	{
		if (over) return true;
		int b = p ? p.cmd.buttons : 0;
		if ((b & ~lastButtons) & (BT_USE | BT_ATTACK)) Press();
		lastButtons = b;
		if (over) return true;
		int i = PicIndex(t);
		if (i >= 0 && picShownAt[i] < 0) picShownAt[i] = t;
		int c = CardIndex(t);
		if (c >= 0 && cardShownAt[c] < 0) cardShownAt[c] = t;
		if (++t >= Length()) over = true;
		return over;
	}

	// --- drawn ---------------------------------------------------------------------------------------------------------
	// a picture full screen (covering it, centred; a picture is 16:10), at alpha a and scale s
	ui static void Picture(string name, double a, double s)
	{
		if (a <= 0) return;
		TextureID tex = TexMan.CheckForTexture(name, TexMan.Type_Any);
		if (!tex.IsValid()) return;
		Vector2 size = TexMan.GetScaledSize(tex);
		double w = Screen.GetWidth(), h = Screen.GetHeight();
		double k = max(w / size.x, h / size.y) * s;
		double dw = size.x * k, dh = size.y * k;
		Screen.DrawTexture(tex, false, (w - dw) / 2, (h - dh) / 2, DTA_DestWidthF, dw, DTA_DestHeightF, dh, DTA_Alpha, a,
			DTA_ClipLeft, 0, DTA_ClipTop, 0, DTA_ClipRight, int(w), DTA_ClipBottom, int(h));
	}
	ui static double Ramp(double x) { return clamp(x, 0., 1.); }
	// a line of text centred at x on a virtual screen vw by vh
	ui static void Line(Font fnt, int colour, string s, double x, double y, double a, int vw, int vh)
	{
		if (s == "" || a <= 0) return;
		Screen.DrawText(fnt, colour, x - fnt.StringWidth(s) / 2., y, s, DTA_VirtualWidth, vw, DTA_VirtualHeight, vh, DTA_KeepRatio, true, DTA_Alpha, a);
	}
	ui static int Lines(string s, out Array<String> into)
	{
		into.Clear();
		if (s != "") s.Split(into, "|");
		return into.Size();
	}

	ui void Draw(RenderEvent e, string caption)
	{
		double tt = t + e.FracTic;
		double w = Screen.GetWidth(), h = Screen.GetHeight();
		Font big = Font.GetFont("AjarCell");
		if (!big) big = BigFont;
		int ivory = Font.FindFontColor("AjarCellIvory");
		// THE END over the held hall, then to black
		double black = Ramp((tt - Tm(END_HOLD)) / Tm(TO_BLACK));
		if (tt < PicsAt())
		{
			if (caption != "")
				Screen.DrawText(BigFont, Font.CR_GOLD, 320 - BigFont.StringWidth(caption) / 2, 360, caption, DTA_VirtualWidth, 640, DTA_VirtualHeight, 400, DTA_Alpha, 1 - black);
			if (black > 0) Screen.Dim(0, black, 0, 0, int(w), int(h));
			return;
		}
		Screen.Dim(0, 1.0, 0, 0, int(w), int(h));
		// the pictures: the one before still under the one fading in
		int n = PICS.Size();
		int i = PicIndex(int(tt));
		for (int k = max(0, i - 1); k <= i; k++)
		{
			double from = PicAt(k);
			double life = k == n - 1 ? Length() - from : Tm(PIC) + Tm(FADE);
			double a = Ramp((tt - from) / Tm(FADE));
			if (k == n - 1) a *= 1 - Ramp((tt - (Length() - Tm(LAST_FADE))) / Tm(LAST_FADE));
			double s = 1 + (PUSH - 1) * Ramp((tt - from) / life);
			Picture(PICS[k], a, s);
		}
		// under it its level's name, low on the screen, quiet
		double pa = Ramp((tt - PicAt(i)) / Tm(FADE)) * (1 - Ramp((tt - PicAt(i) - Tm(PIC) + Tm(FADE)) / Tm(FADE)));
		if (i == n - 1) pa = 0;
		Line(SmallFont, Font.CR_GRAY, LevelName(PIC_MAPS[i]), 320, 380, pa * 0.85, 640, 400);
		// the title over the last picture
		if (i == n - 1)
		{
			double la = Ramp((tt - PicAt(i) - Tm(FADE)) / Tm(FADE)) * (1 - Ramp((tt - (Length() - Tm(LAST_FADE))) / Tm(LAST_FADE)));
			TextureID logo = TexMan.CheckForTexture("AJLOGO", TexMan.Type_Any);
			if (logo.IsValid())
			{
				Vector2 ls = TexMan.GetScaledSize(logo);
				double k = 1.0;         // as the menu has it, over the wall above the door
				Screen.DrawTexture(logo, false, 160 - ls.x * k / 2, 46 - ls.y * k / 2, DTA_VirtualWidth, 320, DTA_VirtualHeight, 200, DTA_KeepRatio, true,
					DTA_DestWidthF, ls.x * k, DTA_DestHeightF, ls.y * k, DTA_Alpha, la);
			}
			else Line(big, ivory, "AJAR", 320, 260, la, 640, 400);
		}
		// the card
		int c = CardIndex(int(tt));
		if (c >= 0)
		{
			double from = PicAt(CARD_FROM[c]);
			double to = CARD_FROM[c] + CARD_LEN[c] >= n ? Length() : PicAt(CARD_FROM[c] + CARD_LEN[c]);
			double ca = Ramp((tt - from - Tm(FADE)) / Tm(CARD_FADE)) * (1 - Ramp((tt - (to - Tm(CARD_FADE))) / Tm(CARD_FADE)));
			if (c == CARD_HEAD.Size() - 1 && i == n - 1) ca = 0;      // (THE END gives way to the title)
			Array<String> head, left, right;
			int nh = Lines(CARD_HEAD[c], head), nl = Lines(CARD_LEFT[c], left), nr = Lines(CARD_RIGHT[c], right);
			int rows = max(nl, nr);
			// low on the screen: the heading's lines, then the names in one or two columns
			double lineH = big.GetHeight() + 3, nameH = SmallFont.GetHeight() + 3;
			double y = 400 - 40 - nh * lineH - (rows ? rows * nameH + 6 : 0);
			// a dark band under the words, so that they read over a light picture too
			double top = (y - 10) / 400. * h;
			if (ca > 0) Screen.Dim(0, 0.45 * ca, 0, int(top), int(w), int(h - top));
			for (int j = 0; j < nh; j++) Line(big, ivory, head[j], 320, y + j * lineH, ca, 640, 400);
			y += nh * lineH + 6;
			for (int j = 0; j < rows; j++)
			{
				if (nr)
				{
					if (j < nl) Line(SmallFont, Font.CR_WHITE, left[j], 320 - 90, y + j * nameH, ca, 640, 400);
					if (j < nr) Line(SmallFont, Font.CR_WHITE, right[j], 320 + 90, y + j * nameH, ca, 640, 400);
				}
				else Line(SmallFont, Font.CR_WHITE, left[j], 320, y + j * nameH, ca, 640, 400);
			}
		}
		if (skipAsk >= 0 && tt - skipAsk <= Tm(SKIP_TICS) && !over)
			Line(SmallFont, Font.CR_DARKGRAY, "press again to skip", 320, 12, 0.8, 640, 400);
	}
}

// The pictures' camera (tools/end_shots.sh): with ajar_endshot set to camera places, "x,y,angle,pitch[,z]" each,
// "/" between (z the eye's height over the world's 0; without it 41 over the floor there), the view is a camera that
// stands at the first from the level's start, at the next HOLD tics later, and so on (from FIRST on; the shots are
// taken by the run's cfg in the middle of each), and he is invisible, not a target and not to be hurt. Unset (as in
// play) it does nothing. Named in gameinfo's AddEventHandlers, so that it stands on every map.
class AjarEndShot : EventHandler
{
	const FIRST = 35;
	const HOLD = 70;
	bool on;
	Array<double> xs, ys, angs, pits, zs;     // zs: -1e9 for 41 over the floor
	int at;
	AjarTitleCamera cam;

	override void WorldLoaded(WorldEvent e)
	{
		if (e.IsSaveGame) return;
		let cv = CVar.FindCVar("ajar_endshot");
		string s = cv ? cv.GetString() : "";
		if (s == "") return;
		Array<String> places;
		s.Split(places, "/", TOK_SKIPEMPTY);
		for (int i = 0; i < places.Size(); i++)
		{
			Array<String> v;
			places[i].Split(v, ",");
			if (v.Size() < 4) continue;
			xs.Push(v[0].ToDouble()); ys.Push(v[1].ToDouble()); angs.Push(v[2].ToDouble()); pits.Push(v[3].ToDouble());
			zs.Push(v.Size() >= 5 ? v[4].ToDouble() : -1e9);
		}
		on = xs.Size() > 0;
		at = -1;
	}

	override void WorldTick()
	{
		if (!on) return;
		int k = clamp((level.maptime - FIRST) / HOLD, 0, xs.Size() - 1);
		if (!cam || k != at)
		{
			at = k;
			Vector3 p = (xs[k], ys[k], zs[k]);
			if (zs[k] < -1e8) p.z = level.PointInSector(p.xy).floorplane.ZAtPoint(p.xy) + 41;
			if (cam) cam.Destroy();
			cam = AjarTitleCamera(Actor.Spawn("AjarTitleCamera", p));
			if (!cam) { on = false; return; }
			cam.angle = angs[k];
			cam.pitch = pits[k];
			Console.PrintfEx(PRINT_HIGH | PRINT_NONOTIFY, "AJARSHOT %d at tic %d: (%.1f, %.1f, %.1f) facing %.1f, pitch %.1f", k, level.maptime, p.x, p.y, p.z, angs[k], pits[k]);
		}
		Console.MidPrint(SmallFont, "");     // no level's opening words in the picture
		for (int i = 0; i < MAXPLAYERS; i++)
		{
			if (!playeringame[i] || !players[i].mo) continue;
			players[i].camera = cam;
			players[i].cheats |= CF_NOTARGET | CF_GODMODE;
			players[i].mo.bInvisible = true;
		}
	}
}
